"""Testes + eval do Organizador de Leads v0 — sem pytest: python3 rodar_testes.py
Pisos travados na SPEC: >=90% geral, 100% fatia sem_info. Abaixo do piso = falha."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from golden import CASOS  # noqa: E402
from leads import classificar, classificar_detalhado  # noqa: E402

assert len(CASOS) >= 20, "golden set deve ter >= 20 casos"

por_fatia, falhas = {}, []
for msg, esperado, fatia in CASOS:
    obtido = classificar(msg)
    d = por_fatia.setdefault(fatia, {"n": 0, "ok": 0})
    d["n"] += 1
    d["ok"] += obtido == esperado
    if obtido != esperado:
        falhas.append(f"[{fatia}] {msg!r}: esperado {esperado}, obtido {obtido}")

total = sum(d["n"] for d in por_fatia.values())
ok_total = sum(d["ok"] for d in por_fatia.values())
for fatia, d in sorted(por_fatia.items()):
    print(f"  fatia {fatia}: {d['ok']}/{d['n']} = {d['ok'] / d['n']:.0%}")
print(f"  GERAL: {ok_total}/{total} = {ok_total / total:.1%} "
      f"(piso: 90% geral, 100% sem_info)")
for f in falhas:
    print(f"  FALHA {f}")

# Auditoria: motivos presentes; tipo inválido levanta erro
det = classificar_detalhado("Preciso de orçamento de mezanino")
assert det["categoria"] == "orcamento" and det["motivos"], det
try:
    classificar(123)
except TypeError:
    pass
else:
    raise AssertionError("entrada não-texto deveria levantar TypeError")

# Regressões da sondagem adversarial da autocrítica (fora do golden, que é congelado)
ADVERSARIAIS = [
    ("A cobertura vazou de novo", "suporte"),
    ("Quero cancelar o contrato", "suporte"),
    ("Segue o comprovante de pagamento", "suporte"),
    ("Cadê o responsável?", "humano"),
    ("Boa noite, vocês fazem mezanino?", "orcamento"),
    ("Vocês fazem manutenção em telhado?", "suporte"),
    ("O preço que passaram está errado, quero reclamar", "suporte"),  # reclamação explícita pesa mais que "preço" solto
    ("Não é suporte, quero orçamento", "orcamento"),
    ("Preciso de ajuda", "sem_info"),  # ambíguo: não chutar
]
for msg, esperado in ADVERSARIAIS:
    obtido = classificar(msg)
    assert obtido == esperado, f"adversarial {msg!r}: {obtido} != {esperado}"
print(f"  adversariais: {len(ADVERSARIAIS)}/{len(ADVERSARIAIS)} OK")

# Regressões da revisão independente (fora do golden congelado)
ADVERSARIAIS_2 = [
    ("Não quero falar com uma pessoa, prefiro mensagem. Quanto custa?", "orcamento"),
    ("Não me liga, manda o orçamento por aqui", "orcamento"),
    ("Não precisa ligar para mim, só quero o preço", "orcamento"),
    ("Não quero robô, quero falar com uma pessoa", "humano"),
    ("Não vou contratar agora, é só uma dúvida sobre a norma", "suporte"),
    ("Preciso de suporte", "suporte"),
    ("Preciso de reparo no telhado", "suporte"),
    ("Fazem mezanino para academia?", "orcamento"),
    ("Vocês trabalham com estrutura metálica?", "orcamento"),
    ("O portão está quebrado e com defeito", "suporte"),
    ("Tem goteira no galpão", "suporte"),
    ("Preciso instalar uma cobertura metálica", "orcamento"),
    ("Não é suporte, quero orçamento", "orcamento"),
]
for msg, esperado in ADVERSARIAIS_2:
    obtido = classificar(msg)
    assert obtido == esperado, f"adversarial2 {msg!r}: {obtido} != {esperado}"
print(f"  adversariais2 (revisão independente): {len(ADVERSARIAIS_2)}/{len(ADVERSARIAIS_2)} OK")

assert por_fatia["sem_info"]["ok"] == por_fatia["sem_info"]["n"], \
    "piso violado: sem_info deve ser 100%"
assert ok_total / total >= 0.90, "piso violado: geral deve ser >= 90%"
print(f"LEADS: {ok_total}/{total} no golden set, pisos atendidos")
