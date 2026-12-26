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
## v1.4 — escritório + detalhador arquitetura
Oráculos fictícios de origem reexecutados via núcleo no selftest:
acabamentos blocos 580 (sala) e 1045/parede 83,6 m²/tinta 23,12 L
(sala+cozinha); cronograma curva 26,67/83,33/100,00%; medição bruto 300,
líquido 285, acumulado 85%; ata 2 decisões/1 pendência; compatibilização
12/12 e bloqueio com reprovado+não respondido; papéis 5 + trava
autor≠revisor; esquadrias vão 4,08 m², vidro 2,04 m², dobradiças 15;
quadro 4 'a definir', blocos 579. Recusas: vão absurdo, soma ≠100%,
anterior>executado, ata sem título/texto, resposta inválida, quantidade
bool/tipo inválido, cômodo sem nome, papel inexistente. Piso: 100%.
