"""Testes do Radar PNCP v0 — SEM rede (mock fictício): python3 rodar_testes.py"""
import json
import sys
import urllib.parse
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from radar_pncp import (RadarError, buscar_pagina, buscar_radar,  # noqa: E402
                        casa_palavras, dividir_janelas, montar_url,
                        transporte_http)

n = 0


def ok(cond, nome):
    global n
    assert cond, f"FALHOU: {nome}"
    n += 1
    print(f"  ok {n}: {nome}")


def erro(fn, nome, tipo=ValueError):
    try:
        fn()
    except tipo:
        ok(True, nome)
    else:
        ok(False, nome + f" (não levantou {tipo.__name__})")


def registro(controle, objeto):
    return {"numeroControlePNCP": controle, "objetoCompra": objeto,
            "orgaoEntidade": {"razaoSocial": "Órgão Exemplo (fictício)"},
            "unidadeOrgao": {"ufSigla": "RJ", "municipioNome": "Exemplo"},
            "modalidadeNome": "Concorrência - Eletrônica",
            "valorTotalEstimado": 100000.0,
            "dataPublicacaoPncp": "2026-12-20T00:00:00",
            "dataEncerramentoProposta": "2027-01-10T00:00:00"}


# URL e validação (antes de qualquer rede)
url = montar_url(date(2026, 12, 18), date(2026, 12, 25), 4, uf="rj", pagina=2)
q = urllib.parse.parse_qs(urllib.parse.urlparse(url).query)
ok(q["dataInicial"] == ["20261218"] and q["dataFinal"] == ["20261225"]
   and q["codigoModalidadeContratacao"] == ["4"] and q["uf"] == ["RJ"]
   and q["pagina"] == ["2"] and q["tamanhoPagina"] == ["50"],
   "URL com parâmetros da API (yyyyMMdd, modalidade, UF maiúscula)")
erro(lambda: montar_url(date(2026, 1, 1), date(2026, 1, 2), 4, uf="XX"),
     "UF inválida -> erro")
erro(lambda: montar_url(date(2026, 1, 1), date(2026, 1, 2), 4, tamanho_pagina=5),
     "tamanhoPagina < 10 -> erro")
erro(lambda: buscar_radar(data_inicial="2026-12-25", data_final="2026-12-18"),
     "data final anterior -> erro")
erro(lambda: transporte_http("https://exemplo.com/api"), "host fora da lista -> erro",
     RadarError)

# Janelas de até 30 dias
j = dividir_janelas(date(2026, 1, 1), date(2026, 3, 15))
ok(len(j) == 3 and j[0] == (date(2026, 1, 1), date(2026, 1, 30))
   and j[-1][1] == date(2026, 3, 15), "período longo dividido em janelas <= 30d")

# Filtro local por palavra (acento/caixa/frase)
ok(casa_palavras(registro("1", "Estrutura Metálica para galpão"),
                 ["estrutura metalica"]), "frase sem acento casa objeto com acento")
ok(not casa_palavras(registro("2", "Compra de merenda escolar"),
                     ["mezanino", "cobertura"]), "sem palavra -> fora")
ok(casa_palavras(registro("3", "Qualquer objeto"), []), "sem palavras -> tudo")

# Mock paginado: 2 páginas, duplicado entre modalidades, filtro aplicado
PAGINAS = {
    1: [registro("A", "Mezanino metálico (fictício)"),
        registro("B", "Merenda escolar (fictício)")],
    2: [registro("C", "Cobertura metálica (fictício)")],
}
chamadas_mock = []


def mock(url):
    chamadas_mock.append(url)
    pagina = int(urllib.parse.parse_qs(
        urllib.parse.urlparse(url).query)["pagina"][0])
    corpo = {"data": PAGINAS.get(pagina, []), "totalPaginas": 2,
             "totalRegistros": 3}
    return 200, json.dumps(corpo).encode()


r = buscar_radar(palavras=["mezanino", "cobertura"], uf="RJ",
                 data_inicial="2026-12-18", data_final="2026-12-25",
                 modalidades=(4, 8), transporte=mock)
ok([x["numero_controle_pncp"] for x in r["resultados"]] == ["A", "C"],
   "filtro + dedup entre modalidades (A e C, B fora)")
ok(r["chamadas"] == 4 and not r["truncado"],
   "2 modalidades x 2 páginas = 4 chamadas, sem truncar")
ok(r["resultados"][0]["orgao"].startswith("Órgão Exemplo")
   and r["resultados"][0]["uf"] == "RJ", "resumo extraído (órgão/UF)")

# Teto de páginas avisa truncamento (não finge que viu tudo)
r2 = buscar_radar(uf="RJ", data_inicial="2026-12-18", data_final="2026-12-25",
                  modalidades=(4,), max_paginas_por_modalidade=1,
                  transporte=mock)
ok(r2["truncado"] and r2["chamadas"] == 1, "teto de páginas -> truncado=true")

# 204 = vazio; HTTP 429 = erro sem retry (1 chamada só)
regs, total = buscar_pagina(date(2026, 12, 18), date(2026, 12, 25), 4,
                            transporte=lambda url: (204, b""))
ok(regs == [] and total == 0, "HTTP 204 -> página vazia")
contador = {"n": 0}


def mock_429(url):
    contador["n"] += 1
    return 429, b"rate limit"


erro(lambda: buscar_pagina(date(2026, 12, 18), date(2026, 12, 25), 4,
                           transporte=mock_429),
     "HTTP 429 -> RadarError", RadarError)
ok(contador["n"] == 1, "sem retry automático em 429 (1 chamada)")
erro(lambda: buscar_pagina(date(2026, 12, 18), date(2026, 12, 25), 4,
                           transporte=lambda url: (200, b"nao-json")),
     "corpo não-JSON -> RadarError", RadarError)

print(f"RADAR-PNCP: {n}/{n} testes OK (mock, sem rede)")
