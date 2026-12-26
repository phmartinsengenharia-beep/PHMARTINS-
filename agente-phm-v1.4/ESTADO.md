# ESTADO — Agente PHM v1.4 (retomada)
until: 2027-01-31
Atualizado: 2026-12-26 · Origem: v1.3 intacta + Escritório LOPO+PHM +
Detalhador arquitetura integrados (módulos copiados, sem dependência externa).

## O que a v1.4 acrescenta
- 8 ferramentas novas, 33 no total: quantitativo_acabamentos,
  cronograma_fisico_financeiro, medicao_obra, ata_reuniao,
  checklist_compatibilizacao, papeis_escritorio (consulta dos 5 papéis),
  lista_esquadrias, quadro_acabamentos.
- Oráculos fictícios de origem + recusas no selftest (blocos 580/1045,
  curva 26,67/83,33/100%, medição líquido 285, esquadrias 4,08 m²,
  quadro blocos 579).
- Exclusão declarada: FilaTrabalho (estado) fora do núcleo; módulo copiado.

## Como retomar / provar integridade
1. `python3 -m agente_phm.selftest` → deve terminar "Íntegro".
2. Chamar pelo núcleo: `chamar('medicao_obra', {...})` — validação + aviso.

## Lacunas herdadas (continuam, nada maquiado)
IC-07 não validado · REV02 sem reteste · engenharia sem norma completa/
2ª ordem completa — verificação preliminar, nunca laudo/ART/projeto aprovado.
Quantitativos/cronograma/medição são estimativa/planejamento preliminares
declarados; conferir em obra, preços a cotar (zerados), assinatura humana.

## Travas
Custo zero nesta frente; nada contratado/publicado/enviado/apagado pelo
agente; sem dado de cliente nem credencial neste pacote. Publicação em
GitHub/Drive só por ordem do diretor, registrada fora do pacote.
