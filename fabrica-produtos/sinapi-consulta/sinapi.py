"""Consulta SINAPI PHM v0 — cliente próprio SINPRES + fallback fictício.

Sem rede por padrão. Preço real só via API pública SINPRES (terceiro, sem
vínculo oficial com Caixa/IBGE); fallback é tabela FICTÍCIA rotulada.
Só stdlib. Cross-check de referência, nunca preço oficial/laudo.
"""
import json
import re
import unicodedata
import urllib.parse
import urllib.request
from decimal import Decimal

BASE = "https://api.sinpres.com.br"
UFS = set("AC AL AM AP BA CE DF ES GO MA MG MS MT PA PB PE PI PR RJ RN RO RR RS SC SE SP TO".split())

# Tabela FICTÍCIA de demonstração — códigos e preços inventados, NÃO são SINAPI.
TABELA_FICTICIA = [
    {"codigo": "FICT-001", "descricao": "PERFIL FICTICIO U 100X50 (DEMONSTRACAO)",
     "unidade": "KG", "preco_centavos": 999},
    {"codigo": "FICT-002", "descricao": "CHAPA FICTICIA 6,35MM (DEMONSTRACAO)",
     "unidade": "KG", "preco_centavos": 888},
    {"codigo": "FICT-003", "descricao": "PARAFUSO FICTICIO M16 (DEMONSTRACAO)",
     "unidade": "UN", "preco_centavos": 777},
    {"codigo": "FICT-004", "descricao": "TINTA FICTICIA EPOXI (DEMONSTRACAO)",
     "unidade": "L", "preco_centavos": None},
]

AVISO_FICTICIO = ("FONTE OFFLINE FICTICIA: codigos e precos inventados para "
                  "demonstracao, NAO sao SINAPI. Consulte a tabela oficial "
                  "da Caixa ou a API para preco de referencia real.")
AVISO_SINPRES = ("Fonte: SINPRES (terceiro, sem vinculo oficial com Caixa/IBGE). "
                 "Confira UF, mes de referencia e regime; preco sem BDI nao "
                 "substitui cotacao nem responsavel tecnico.")


def _normalizar(texto):
    sem_acento = unicodedata.normalize("NFKD", texto)
    return "".join(c for c in sem_acento if not unicodedata.combining(c)).lower()


def _validar(termo, uf, mes, limite):
    if not isinstance(termo, str) or not termo.strip():
        raise ValueError("termo de busca vazio")
    if uf not in UFS:
        raise ValueError(f"UF invalida: {uf!r}")
    if mes is not None:
        if not isinstance(mes, str) or not re.fullmatch(r"\d{4}-(0[1-9]|1[0-2])", mes):
            raise ValueError(f"mes invalido (esperado AAAA-MM): {mes!r}")
    if isinstance(limite, bool) or not isinstance(limite, int) or not 1 <= limite <= 100:
        raise ValueError("limite deve ser inteiro entre 1 e 100")


def _offline(termo, uf, mes, limite, motivo):
    alvo = _normalizar(termo.strip())
    itens = []
    for reg in TABELA_FICTICIA:
        if alvo in _normalizar(reg["descricao"]):
            centavos = reg["preco_centavos"]
            itens.append({
                "codigo": reg["codigo"], "descricao": reg["descricao"],
                "unidade": reg["unidade"],
                "preco_reais": None if centavos is None else Decimal(centavos) / 100,
                "uf": uf, "mes": mes, "ficticio": True,
            })
    return {"fonte": "offline_ficticio",
            "aviso": f"{motivo} {AVISO_FICTICIO}",
            "itens": itens[:limite]}


def _transporte_padrao(url):
    # Host fixo: a URL e montada aqui dentro, nunca vem do usuario.
    if not url.startswith(BASE + "/"):
        raise ValueError("URL fora da base permitida")
    req = urllib.request.Request(url, headers={"Accept": "application/json",
                                                "User-Agent": "PHM-sinapi-v0"})
    with urllib.request.urlopen(req, timeout=10) as resp:  # noqa: S310 (https fixo)
        return json.loads(resp.read().decode("utf-8"))


def _da_api(dados, uf, mes, limite):
    if not isinstance(dados, dict) or not isinstance(dados.get("data"), list):
        raise ValueError("resposta da API em formato inesperado")
    itens = []
    for reg in dados["data"][:limite]:
        if not isinstance(reg, dict):
            continue
        centavos = reg.get("unitPrice")
        preco = None
        if isinstance(centavos, int) and not isinstance(centavos, bool) and centavos >= 0:
            preco = Decimal(centavos) / 100
        itens.append({
            "codigo": str(reg.get("code", "")),
            "descricao": str(reg.get("description", "")),
            "unidade": str(reg.get("unit", "")),
            "preco_reais": preco,
            "uf": str(reg.get("stateCode", uf)),
            "mes": reg.get("referenceMonth", mes),
            "ficticio": False,
        })
    return {"fonte": "sinpres", "aviso": AVISO_SINPRES, "itens": itens}


def buscar_insumos(termo, uf="RJ", mes=None, desonerado=False, limite=10,
                   usar_rede=False, transporte=None):
    """Busca insumos. Rede só com usar_rede=True; falha cai p/ fictício rotulado."""
    _validar(termo, uf, mes, limite)
    if not usar_rede and transporte is None:
        return _offline(termo, uf, mes, limite, "Rede nao acionada (padrao v0).")
    params = {"search": termo.strip(), "state": uf, "limit": limite,
              "is_desonerated": str(bool(desonerado)).lower()}
    if mes:
        params["month"] = mes
    url = (BASE + "/api/v1/sectors/civil-construction/items?"
           + urllib.parse.urlencode(params))
    try:
        dados = (transporte or _transporte_padrao)(url)
        return _da_api(dados, uf, mes, limite)
    except Exception as exc:  # rede/HTTP/JSON/formato: fallback, nunca preco inventado
        return _offline(termo, uf, mes, limite,
                        f"Falha na consulta online ({type(exc).__name__}).")
