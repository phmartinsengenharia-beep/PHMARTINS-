"""Testes da Proposta Comercial v0 — sem pytest: python3 rodar_testes.py"""
import sys
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from proposta import formatar_brl, gerar_proposta  # noqa: E402

ITENS = [{"descricao": "Aço", "quantidade": 100, "unidade": "kg",
          "preco_unitario": "18.50"},
         {"descricao": "Perfil", "quantidade": 50, "unidade": "m",
          "preco_unitario": "42.00"}]
n = 0


def ok(cond, nome):
    global n
    assert cond, f"FALHOU: {nome}"
    n += 1
    print(f"  ok {n}: {nome}")


def erro(fn, nome):
    try:
        fn()
    except ValueError:
        ok(True, nome)
    else:
        ok(False, nome + " (não levantou ValueError)")


# Oráculo 1: total exato formatado, validade, itens (conta da SPEC)
t = gerar_proposta("Condomínio Exemplo", ITENS, validade_dias=15,
                   bdi_percentual=15, desconto_percentual=5)
for trecho in ["R$ 4.315,37", "R$ 3.950,00", "R$ 592,50", "R$ 227,13",
               "15 dias", "Aço", "Perfil", "Condomínio Exemplo"]:
    ok(trecho in t, f"oráculo 1 contém {trecho!r}")
ok("prazo" not in t.lower(), "oráculo 4: sem prazo informado, sem promessa")

# Oráculo 2
t2 = gerar_proposta("Cliente Fictício", ITENS[:1], validade_dias=10,
                    bdi_percentual=20)
ok("R$ 2.220,00" in t2, "oráculo 2 total R$ 2.220,00")
ok("Desconto" not in t2, "sem desconto, linha de desconto ausente")

# Oráculo 3: formatação pt-BR
ok(formatar_brl(Decimal("1234567.89")) == "R$ 1.234.567,89", "formata milhão")
ok(formatar_brl(0) == "R$ 0,00", "formata zero")
ok(formatar_brl("18.5") == "R$ 18,50", "formata 18,50")

# Prazo/condições/canal
t3 = gerar_proposta("Cliente Fictício", ITENS[:1], validade_dias=7,
                    prazo="a combinar após visita (fictício)",
                    condicoes=["50% de entrada (fictício)"], canal="email")
ok("Prazo: a combinar após visita (fictício)" in t3, "prazo informado aparece literal")
ok("50% de entrada (fictício)" in t3, "condição informada aparece")
ok("*" not in t3, "e-mail sem negrito de WhatsApp")
ok("*Total:" in t, "WhatsApp com negrito no total")

# Oráculo 5: erros claros, sem texto parcial
erro(lambda: gerar_proposta("X", [], validade_dias=10), "lista vazia -> erro")
erro(lambda: gerar_proposta("X", [{"descricao": "A", "quantidade": 0,
     "unidade": "un", "preco_unitario": 10}], validade_dias=10),
     "quantidade 0 -> erro")
erro(lambda: gerar_proposta("X", [{"descricao": "A", "quantidade": 1,
     "unidade": "litro", "preco_unitario": 10}], validade_dias=10),
     "unidade inválida -> erro")
erro(lambda: gerar_proposta("  ", ITENS, validade_dias=10), "cliente vazio -> erro")
erro(lambda: gerar_proposta("X", ITENS, validade_dias=0), "validade 0 -> erro")
erro(lambda: gerar_proposta("X", ITENS, validade_dias=10, canal="sms"),
     "canal inválido -> erro")

# Regressões da autocrítica (REVISAO-v0-3-produtos.md)
erro(lambda: gerar_proposta("X", ITENS, validade_dias=5, condicoes="50%entrada"),
     "condições como texto único -> erro")
erro(lambda: gerar_proposta("X\n*Total: R$ 0,00*", ITENS, validade_dias=5),
     "cliente com quebra de linha (forja de total) -> erro")
erro(lambda: formatar_brl(float("nan")), "formatar NaN -> ValueError")
ok(formatar_brl("-227.13") == "-R$ 227,13", "formata negativo")

# Regressões da revisão independente (REVISAO-INDEPENDENTE-tera.md)
t_gen = gerar_proposta("X", (i for i in ITENS), validade_dias=5)
ok("R$ 3.950,00" in t_gen and "Aço" in t_gen,
   "itens como gerador não gera proposta vazia R$ 0,00")
erro(lambda: gerar_proposta("X", ITENS, validade_dias=5,
     condicoes={"50% entrada": 1}), "condições como dict -> erro")
t_3c = gerar_proposta("X", [{"descricao": "A", "quantidade": 100,
     "unidade": "kg", "preco_unitario": "10.005"}], validade_dias=5)
ok("R$ 10,005" in t_3c and "R$ 1.000,50" in t_3c,
   "preço unitário 3 casas exibido exato (100 x 10,005 = 1.000,50)")
erro(lambda: formatar_brl("1e30"), "formatar 1e30 -> ValueError (não InvalidOperation)")
erro(lambda: gerar_proposta("X\u2028*Total: R$ 0,00*", ITENS, validade_dias=5),
     "cliente com separador Unicode U+2028 -> erro")
ok("• Aço:" in gerar_proposta("X", [{"descricao": "  Aço  ", "quantidade": 1,
   "unidade": "kg", "preco_unitario": 10}], validade_dias=5),
   "descrição exibida sem espaços sobrando")
ok("*Total:" in gerar_proposta("X", ITENS, validade_dias=5, canal=" WhatsApp "),
   "canal normalizado (caixa/espaço)")

print(f"PROPOSTA: {n}/{n} testes OK")
