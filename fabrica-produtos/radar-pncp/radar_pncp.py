"""Radar PNCP PHM v0 — cliente somente leitura da API pública de consultas
do PNCP (sem cadastro/chave). Filtro por palavra é local, em objetoCompra,
porque a API não tem parâmetro de texto. Ver SPEC.md. Só stdlib."""
import argparse
import json
import sys
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from datetime import date, timedelta

BASE = "https://pncp.gov.br/api/consulta/v1/contratacoes/publicacao"
UFS = {"AC", "AL", "AP", "AM", "BA", "CE", "DF", "ES", "GO", "MA", "MT",
       "MS", "MG", "PA", "PB", "PR", "PE", "PI", "RJ", "RN", "RS", "RO",
       "RR", "SC", "SP", "SE", "TO"}
MODALIDADES_PADRAO = (4, 5, 6, 8)  # concorrência el./pres., pregão el., dispensa
JANELA_MAX_DIAS = 30


class RadarError(RuntimeError):
    """Erro da API/transporte (sem retry automático)."""


def _normalizar(texto):
    sem_acento = unicodedata.normalize("NFKD", str(texto).lower())
    return "".join(c for c in sem_acento if not unicodedata.combining(c))


def validar_uf(uf):
    if uf is None:
        return None
    if not isinstance(uf, str) or uf.strip().upper() not in UFS:
        raise ValueError(f"UF inválida: {uf!r} (use uma das 27 siglas)")
    return uf.strip().upper()


def _data(valor, campo):
    if isinstance(valor, date):
        return valor
    if isinstance(valor, str):
        texto = valor.strip().replace("-", "")
        if len(texto) == 8 and texto.isdigit():
            try:
                return date(int(texto[:4]), int(texto[4:6]), int(texto[6:]))
            except ValueError:
                pass
    raise ValueError(f"{campo} inválida: {valor!r} (use AAAA-MM-DD)")


def dividir_janelas(inicial, final, max_dias=JANELA_MAX_DIAS):
    if final < inicial:
        raise ValueError("Data final anterior à inicial")
    janelas, atual = [], inicial
    while atual <= final:
        fim = min(atual + timedelta(days=max_dias - 1), final)
        janelas.append((atual, fim))
        atual = fim + timedelta(days=1)
    return janelas


def montar_url(data_inicial, data_final, modalidade, uf=None, pagina=1,
               tamanho_pagina=50):
    if isinstance(modalidade, bool) or not isinstance(modalidade, int) \
            or modalidade <= 0:
        raise ValueError(f"Modalidade inválida: {modalidade!r}")
    if not (10 <= tamanho_pagina <= 50):
        raise ValueError("tamanho_pagina deve ficar entre 10 e 50 (API)")
    if pagina < 1:
        raise ValueError("pagina deve ser >= 1")
    params = {
        "dataInicial": data_inicial.strftime("%Y%m%d"),
        "dataFinal": data_final.strftime("%Y%m%d"),
        "codigoModalidadeContratacao": modalidade,
        "pagina": pagina,
        "tamanhoPagina": tamanho_pagina,
    }
    uf = validar_uf(uf)
    if uf:
        params["uf"] = uf
    return BASE + "?" + urllib.parse.urlencode(params)


def transporte_http(url, timeout=30):
    """GET somente leitura, só pncp.gov.br. Devolve (status, corpo_bytes)."""
    partes = urllib.parse.urlparse(url)
    if partes.scheme != "https" or partes.hostname != "pncp.gov.br":
        raise RadarError(f"URL fora do permitido (só https://pncp.gov.br): {url}")
    req = urllib.request.Request(
        url, method="GET",
        headers={"Accept": "application/json",
                 "User-Agent": "PHM-Radar-PNCP-v0 (consulta publica, somente leitura)"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.status, resp.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read()
    except (urllib.error.URLError, TimeoutError, OSError) as e:
        raise RadarError(f"Falha de rede ao consultar o PNCP: {e}")


def buscar_pagina(data_inicial, data_final, modalidade, uf=None, pagina=1,
                  tamanho_pagina=50, transporte=None):
    """Uma página da API -> (registros, total_paginas). 204 = página vazia."""
    url = montar_url(data_inicial, data_final, modalidade, uf, pagina,
                     tamanho_pagina)
    status, corpo = (transporte or transporte_http)(url)
    if status == 204 or not corpo:
        return [], 0
    if status != 200:
        raise RadarError(f"PNCP respondeu HTTP {status} em {url} "
                         "(sem retry automático)")
    try:
        dados = json.loads(corpo)
    except (ValueError, TypeError):
        raise RadarError("PNCP devolveu corpo que não é JSON")
    if isinstance(dados, list):
        return dados, 1
    if not isinstance(dados, dict):
        raise RadarError("Formato inesperado da resposta do PNCP")
    registros = dados.get("data") or []
    if not isinstance(registros, list):
        raise RadarError("Campo 'data' da resposta não é lista")
    total_paginas = dados.get("totalPaginas")
    if not isinstance(total_paginas, int) or total_paginas < 0:
        total_paginas = 1 if registros else 0
    return registros, total_paginas


def casa_palavras(registro, palavras):
    if not palavras:
        return True
    objeto = _normalizar(registro.get("objetoCompra") or "")
    return any(_normalizar(p) in objeto for p in palavras if str(p).strip())


def extrair_resumo(registro):
    orgao = registro.get("orgaoEntidade") or {}
    unidade = registro.get("unidadeOrgao") or {}
    return {
        "numero_controle_pncp": registro.get("numeroControlePNCP"),
        "objeto": registro.get("objetoCompra"),
        "orgao": orgao.get("razaoSocial") if isinstance(orgao, dict) else None,
        "municipio": unidade.get("municipioNome") if isinstance(unidade, dict) else None,
        "uf": unidade.get("ufSigla") if isinstance(unidade, dict) else None,
        "modalidade": registro.get("modalidadeNome"),
        "valor_total_estimado": registro.get("valorTotalEstimado"),
        "data_publicacao": registro.get("dataPublicacaoPncp"),
        "data_encerramento_proposta": registro.get("dataEncerramentoProposta"),
        "link_sistema_origem": registro.get("linkSistemaOrigem"),
        # usuarioNome existe na API e NÃO é extraído (dado pessoal desnecessário)
    }


def buscar_radar(palavras=None, uf=None, data_inicial=None, data_final=None,
                 modalidades=MODALIDADES_PADRAO,
                 max_paginas_por_modalidade=5, tamanho_pagina=50,
                 transporte=None):
    """Varre publicações no recorte e filtra por palavra localmente.
    Devolve {resultados, chamadas, paginas_lidas, truncado}."""
    uf = validar_uf(uf)
    final = _data(data_final, "Data final") if data_final else date.today()
    inicial = (_data(data_inicial, "Data inicial") if data_inicial
               else final - timedelta(days=6))
    if max_paginas_por_modalidade < 1:
        raise ValueError("max_paginas_por_modalidade deve ser >= 1")
    palavras = [str(p).strip() for p in (palavras or []) if str(p).strip()]
    modalidades = tuple(modalidades)
    if not modalidades:
        raise ValueError("Informe ao menos uma modalidade")

    resultados, vistos = [], set()
    chamadas = paginas_lidas = 0
    truncado = False
    for ini, fim in dividir_janelas(inicial, final):
        for modalidade in modalidades:
            pagina = 1
            while True:
                registros, total_paginas = buscar_pagina(
                    ini, fim, modalidade, uf, pagina, tamanho_pagina,
                    transporte)
                chamadas += 1
                paginas_lidas += 1
                for registro in registros:
                    if not isinstance(registro, dict):
                        continue
                    chave = registro.get("numeroControlePNCP")
                    if chave is not None and chave in vistos:
                        continue
                    if chave is not None:
                        vistos.add(chave)
                    if casa_palavras(registro, palavras):
                        resultados.append(extrair_resumo(registro))
                if pagina >= total_paginas or not registros:
                    break
                if pagina >= max_paginas_por_modalidade:
                    truncado = True
                    break
                pagina += 1
    return {"resultados": resultados, "chamadas": chamadas,
            "paginas_lidas": paginas_lidas, "truncado": truncado,
            "uf": uf, "palavras": palavras,
            "data_inicial": inicial.isoformat(),
            "data_final": final.isoformat()}


def main(argv=None):
    ap = argparse.ArgumentParser(
        description="Radar PNCP v0 — editais por palavra/UF (somente leitura)")
    ap.add_argument("--uf", help="sigla da UF (ex.: RJ, SP)")
    ap.add_argument("--dias", type=int, default=7,
                    help="janela de publicação em dias (padrão 7)")
    ap.add_argument("--palavra", action="append", default=[],
                    help="palavra/frase no objeto (repita p/ várias)")
    ap.add_argument("--modalidade", action="append", type=int, default=[],
                    help="código de modalidade (repita; padrão 4,5,6,8)")
    ap.add_argument("--max-paginas", type=int, default=5)
    ap.add_argument("--json", action="store_true", help="saída em JSON")
    args = ap.parse_args(argv)
    if args.dias < 1:
        ap.error("--dias deve ser >= 1")
    final = date.today()
    r = buscar_radar(palavras=args.palavra, uf=args.uf,
                     data_inicial=final - timedelta(days=args.dias - 1),
                     data_final=final,
                     modalidades=tuple(args.modalidade) or MODALIDADES_PADRAO,
                     max_paginas_por_modalidade=args.max_paginas)
    if args.json:
        print(json.dumps(r, ensure_ascii=False, indent=2))
        return 0
    print(f"Radar PNCP {r['data_inicial']} a {r['data_final']}"
          f"{' UF=' + r['uf'] if r['uf'] else ''} "
          f"palavras={r['palavras'] or '(todas)'}: "
          f"{len(r['resultados'])} resultado(s), {r['chamadas']} chamada(s)"
          f"{', TRUNCADO (aumente --max-paginas)' if r['truncado'] else ''}")
    for item in r["resultados"]:
        print(f"- [{item['modalidade']}] {item['objeto']}")
        print(f"  {item['orgao']} — {item['municipio']}/{item['uf']} | "
              f"valor estimado: {item['valor_total_estimado']} | "
              f"propostas até: {item['data_encerramento_proposta']} | "
              f"controle PNCP: {item['numero_controle_pncp']}")
    print("Confira prazo/documentos no edital (Lei 14.133/2021). "
          "Nada foi enviado ou inscrito.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
