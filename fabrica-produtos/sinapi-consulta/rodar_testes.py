"""Testes sem pytest e sem rede: transporte falso injetado."""
from decimal import Decimal

from sinapi import buscar_insumos

total = 0


def ok(cond, nome):
    global total
    assert cond, f"FALHOU: {nome}"
    total += 1


def erro(fn, nome):
    global total
    try:
        fn()
    except ValueError:
        total += 1
        return
    raise AssertionError(f"FALHOU (sem ValueError): {nome}")


# Oraculo 1: offline padrao, tudo ficticio rotulado
r = buscar_insumos("perfil")
ok(r["fonte"] == "offline_ficticio", "fonte offline")
ok(len(r["itens"]) == 1 and r["itens"][0]["ficticio"] is True, "item ficticio")
ok("FICTICIA" in r["aviso"] and "NAO sao SINAPI" in r["aviso"], "aviso claro")
ok(r["itens"][0]["preco_reais"] == Decimal("9.99"), "preco ficticio 999 centavos")
r = buscar_insumos("tinta")
ok(r["itens"][0]["preco_reais"] is None, "sem preco -> None, nunca 0 inventado")
r = buscar_insumos("inexistente-xyz")
ok(r["itens"] == [], "sem match offline -> lista vazia")

# Oraculo 2: transporte falso no formato documentado da SINPRES
def falso(url):
    assert url.startswith("https://api.sinpres.com.br/api/v1/")
    assert "state=RJ" in url
    return {"data": [{"code": 9856, "description": "TUBO PVC (exemplo doc)",
                      "unit": "M", "stateCode": "RJ",
                      "referenceMonth": "2026-08", "unitPrice": 1047},
                     {"code": 1, "description": "SEM PRECO", "unit": "UN",
                      "stateCode": "RJ", "referenceMonth": "2026-08",
                      "unitPrice": None}],
            "meta": {"total": 2}}


r = buscar_insumos("tubo pvc", transporte=falso)
ok(r["fonte"] == "sinpres", "fonte sinpres")
ok(r["itens"][0]["preco_reais"] == Decimal("10.47"), "1047 centavos = R$ 10,47")
ok(r["itens"][0]["ficticio"] is False and r["itens"][0]["mes"] == "2026-08",
   "rotulo real com mes")
ok(r["itens"][1]["preco_reais"] is None, "unitPrice null -> None")
ok("sem vinculo oficial" in r["aviso"], "aviso de terceiro")

# Oraculo 3: falha de rede/formato -> fallback ficticio, sem propagar
def quebra(url):
    raise ConnectionError("sem rede")


r = buscar_insumos("chapa", transporte=quebra)
ok(r["fonte"] == "offline_ficticio" and r["itens"], "fallback em falha de rede")
ok("Falha na consulta online" in r["aviso"], "motivo do fallback no aviso")
r = buscar_insumos("chapa", transporte=lambda url: {"lixo": True})
ok(r["fonte"] == "offline_ficticio", "fallback em JSON inesperado")
r = buscar_insumos("chapa", transporte=lambda url: {"data": [{"unitPrice": -5},
                                                             "nao-dict"]})
ok(r["itens"][0]["preco_reais"] is None and len(r["itens"]) == 1,
   "preco negativo vira None; item nao-dict ignorado")

# Oraculo 4: validacao
erro(lambda: buscar_insumos(""), "termo vazio")
erro(lambda: buscar_insumos("x", uf="XX"), "UF invalida")
erro(lambda: buscar_insumos("x", uf="rj"), "UF minuscula rejeitada")
erro(lambda: buscar_insumos("x", mes="2026-13"), "mes 13")
erro(lambda: buscar_insumos("x", mes="08/2026"), "mes formato errado")
erro(lambda: buscar_insumos("x", limite=0), "limite 0")
erro(lambda: buscar_insumos("x", limite=True), "limite bool")

print(f"sinapi-consulta: {total}/{total} testes passaram")
