# EVALS.md — golden set fictício e piso (Arquiteta IA v0)
- Suíte: `python3 testes/evals.py` — 10 casos fictícios (golden + adversariais).
- Piso: **100% nos críticos** (não inventar sem informação, nunca "aprovado"
  sem limite, aviso em toda saída, recusa de entrada inválida) e **≥90% geral**.
- Oráculos manuais no selftest: programa 42 m² / circulação 14,3%;
  taxa 50%, coeficiente 0,8, 1 divergência de recuo (caso fictício 300 m²).
- Regra de promoção: mudança só promove sem regredir do piso; falha real
  vira caso novo. Caso sem informação tem resposta certa "pendência/a definir".
- Futuro: casos reais só com dado fornecido pela Rachel, fora do produto
  (`dado-rachel/`), nunca dado de cliente no pacote vendável.


## Módulo elétrico quantitativo v0
Ferramenta `quantitativo_eletrico`: estimativa preliminar declarada (regras simplificadas tipo NBR 5410) de pontos de luz/tomadas, circuitos, metros de fio por bitola, disjuntores e lista de material com orçamento zerado a cotar. Não é projeto elétrico nem ART; queda de tensão, aterramento, DR/DPS e eletrodutos não verificados.
