# HANDOFF — Galpão fictício GF-01 (exemplo preenchido, tudo fictício)
until: 2027-01-31
Atualizado: 2026-12-25 por Agente PHM · Para: quem retomar a frente GF-01

## Estado em 3 linhas
- Pré-dimensionamento fictício do pórtico (vão 20 m) conferido no selftest.
- Quantitativo fictício fechou em 24,94 kg/m2; falta terça e contraventamento.
- Nada aqui é projeto real: verificação preliminar, nunca laudo/ART.

## Decisões travadas (não reabrir sem o diretor)
- Vão livre de 20 m sem pilar intermediário — exigência fictícia do exemplo.
- Cross-check sempre em ferramenta do núcleo, nunca conta solta no chat.

## Feito com evidência (arquivo/teste, não declaração)
- Pórtico fictício → `python3 -m agente_phm.selftest` (utilização 0,902).
- Quantitativo fictício → mesmo selftest (19.953 kg com acréscimos).

## Pendências e bloqueios
- Terça de cobertura do GF-01 — dono: Agente PHM · depende de: espaçamento.
- Contraventamento em X — dono: Agente PHM · depende de: vento fictício.

## Próximo passo único
1. Rodar `chamar('terca_cobertura', {...})` com vão 6 m fictício e registrar
   a utilização neste HANDOFF, renovando o `until:`.

## Ponteiros
- `agente_phm/ferramentas/` — módulos e simplificações declaradas.
- `FERRAMENTAS.md` — inventário e limites de cada ferramenta.
- `ESTADO.md` — estado do pacote Agente PHM v1.3.

## Travas que continuam valendo
Nada contratar/publicar/enviar/apagar sem ordem expressa; engenharia =
verificação preliminar, nunca laudo/ART; credencial só no cofre.
