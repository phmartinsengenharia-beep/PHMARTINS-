"""Testes sem pytest. Entradas ficticias."""
from rdo import gerar_rdo, validar

total = 0


def ok(cond, nome):
    global total
    assert cond, f"FALHOU: {nome}"
    total += 1


BASE = {
    "obra": "Galpao Ficticio Alfa",
    "data": "2026-12-25",
    "clima": {"manha": "ensolarado", "tarde": "nublado"},
    "equipe": [{"funcao": "Montador", "quantidade": 4},
               {"funcao": "Soldador", "quantidade": 2},
               {"funcao": "Ajudante", "quantidade": 3}],
    "atividades": ["Icamento de tesouras T1-T3", "Torque dos parafusos do eixo A"],
    "ocorrencias": ["Entrega de chapas atrasou 1h"],
    "responsavel": "Eng. Ficticio",
}

# Oraculo 1: completo
md = gerar_rdo(BASE)
ok("# RDO — Galpao Ficticio Alfa — 25/12/2026" in md, "titulo com data BR")
ok("**Equipe total:** 9 pessoa(s)" in md, "total somado 4+2+3=9")
ok("| Soldador | 2 |" in md, "tabela de equipe")
ok("1. Icamento de tesouras T1-T3" in md, "atividades numeradas")
ok("- Entrega de chapas atrasou 1h" in md, "ocorrencia listada")
ok("Equipamentos" not in md and "Observacoes" not in md,
   "opcional ausente nao e inventado")
ok(gerar_rdo(BASE) == md, "deterministico")

# Opcionais presentes aparecem
md2 = gerar_rdo({**BASE, "equipamentos": ["Guindaste ficticio 30t"],
                 "observacoes": "Amanha: eixo B."})
ok("## Equipamentos" in md2 and "Guindaste ficticio 30t" in md2, "equipamentos")
ok("Amanha: eixo B." in md2, "observacoes")

# Oraculo 3: ocorrencias vazias
md3 = gerar_rdo({**BASE, "ocorrencias": []})
ok("Sem ocorrencias registradas." in md3, "sem ocorrencias")

# Oraculo 2: varios erros de uma vez
ruim = {**BASE, "clima": {"manha": "neve", "tarde": "nublado"}, "equipe": []}
del ruim["obra"]
erros = validar(ruim)
ok(len(erros) == 3, f"3 erros de uma vez: {erros}")
try:
    gerar_rdo(ruim)
    raise AssertionError("FALHOU: gerar_rdo aceitou entrada invalida")
except ValueError as exc:
    ok("obra" in str(exc) and "clima" in str(exc), "ValueError lista erros")

# Validacoes pontuais
ok(validar({**BASE, "data": "2026-02-30"}), "data inexistente")
ok(validar({**BASE, "data": "25/12/2026"}), "data formato errado")
ok(validar({**BASE, "equipe": [{"funcao": "X", "quantidade": 0}]}), "qtd zero")
ok(validar({**BASE, "equipe": [{"funcao": "X", "quantidade": True}]}), "qtd bool")
ok(validar({**BASE, "atividades": []}), "atividades vazias")
ok(validar({**BASE, "atividades": ["  "]}), "atividade em branco")
ok(validar({**BASE, "clima": {"manha": "chuva"}}), "clima sem tarde")
ok(validar({**BASE, "campo_typo": 1}), "campo desconhecido")
ok(validar("nao-dict"), "entrada nao-dict")
ok(validar(BASE) == [], "base valida sem erros")

# Oraculo 4: injecao de markdown escapada
md4 = gerar_rdo({**BASE, "atividades": ["Corte | solda\n# Secao falsa"]})
ok("\\|" in md4, "pipe escapado")
ok("\n# Secao falsa" not in md4, "sem secao injetada")
md5 = gerar_rdo({**BASE, "obra": "# Titulo falso"})
ok("# RDO — \\# Titulo falso" in md5, "hash inicial escapado")

print(f"rdo-digital: {total}/{total} testes passaram")
