# EVALS.md — golden set e pisos
## Princípio
Benchmark público não é aceite. Aceite = golden set próprio + custo por tarefa correta.
Teste gerado olhando o código espelha o bug: oráculo antes do código.
## Suítes existentes (dados fictícios)
- Triagem: 12 casos, piso 90% geral / 100% sem-informação; resultado 12/12.
- Engenharia: oráculos manuais por módulo (ex.: viga mista M_Rd 402,5 kN·m,
  utilização 0,497; mezanino f1 8,56 Hz reprova academia). Suítes reexecutadas
  nos lotes de 25/12/2026 (centenas de verificações verdes relatadas pela fábrica).
- Leads: golden + adversariais como trava de regressão, não acurácia de campo.
## Regra de promoção
Mudança só promove se nenhuma fatia regredir além do piso; falha real vira caso novo.
Caso sem informação tem resposta certa "unknown" — não inventar intenção.

## v1.3 — linter de memória (Radar lote 010)
Casos fictícios no selftest: until vencido/ausente/inválido, credencial
aparente (atribuição e prefixo, valor omitido), HANDOFF grande, memória
> 200 linhas, placeholder aceito e arquivos do pacote aprovados.
Piso: 100% — é trava determinística, não modelo.
