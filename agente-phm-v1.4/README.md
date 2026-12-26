# Agente PHM v1.4 — multiplataforma (produto do diretor Paulo)
Núcleo executável + adaptadores reais. Plataforma é tomada; o núcleo é do diretor.
Engenharia = verificação preliminar/cross-check. Nunca laudo, projeto aprovado ou ART.

## Como rodar (iniciante, qualquer computador com Python 3)
1. Descompacte o zip e entre na pasta `agente-phm-v1.4`.
2. Prove que está íntegro: `python3 -m agente_phm.selftest` → deve terminar "Íntegro".
3. Calcule pelo Python:
   `python3 -c "from agente_phm.nucleo import chamar; print(chamar('pilar_aco', {'A_cm2':49.7,'r_cm':4.0,'KL_m':4.0,'fy_MPa':345,'N_Sd_kN':600}))"`

## Em cada plataforma
- **Muse/Mestre**: use `adaptadores/muse/SKILL.md` como instruções da skill.
- **Claude Code**: copie `adaptadores/claude-code/CLAUDE.md` para a raiz do projeto.
- **Abacus (Espelho)**: cole `adaptadores/abacus/INSTRUCOES-ESPELHO.md` nas instruções do agente.
- **API local autenticada**: `AGENTE_PHM_TOKEN=<seu-token> python3 adaptadores/api/servidor.py`
  Sem token o servidor recusa subir (corrige a lacuna "API sem autenticação").
  Teste: `python3 testes/teste_api.py` (token fictício, sem dado real).

## Ferramentas (16 chamáveis pelo núcleo; oráculo fictício conferido no selftest)
v1: viga_mista · pilar_aco · solda_filete · sapata_isolada · vento_galpao ·
corte_otimo · orcamento · vibracao_piso.
v1.2 (integradas da Fábrica PHM/engenharia): portico_galpao (caso fictício
vão 20 m) · mezanino_r11 (caso integrado fictício 12x8 m) · escada_metalica ·
terca_cobertura · base_pilar · ligacao_chapa_extremidade · laje_steel_deck ·
quantitativo_galpao — validação de entrada e aviso em toda saída.
Exemplo: `chamar('quantitativo_galpao', {...})` ou `chamar('mezanino_r11', {})`
(casos fictícios declarados; verificação preliminar, nunca laudo/ART).

## Lacunas restantes — demonstração, nada como pronto
IC-07 não validado · REV02 sem reteste · ZIPs/DOCX do Espelho não copiados ·
ESPELHO-06/07 ausentes no fechamento da v0 · 3D Oficina com 2 defeitos graves (REV03) ·
engenharia sem norma completa/2ª ordem/dinâmica com aceleração — falta pra projeto.
Sem dado de cliente nem credencial neste pacote.


## v1.2 (25/12/2026) — pendências pré-ART Academia, triagem
- `piso_flutuante_academia`: frequência + aceleração; expõe que manta acústica comum (f0~50 Hz) NÃO isola vibração estrutural de ~7 Hz; isolar exige sistema massa-mola f0<=~3,5 Hz.
- `pdelta_vento_portico`: theta/B2 de pavimento ligando vento e deslocamento lateral; classificação de triagem declarada.
Total: 24 ferramentas chamáveis validadas. Verificação preliminar, nunca laudo/ART/projeto aprovado.

## v1.3 (25/12/2026) — Radar lote 010: memória com validade + HANDOFF enxuto
- Nova ferramenta chamável `linter_memoria` (25 no total): checa `until:`
  vencido/ausente/inválido, credencial aparente (valor nunca devolvido) e
  tamanho (HANDOFF < 1.500 tokens estimados; memória <= 200 linhas).
  Exemplo: `chamar('linter_memoria', {'texto': conteudo, 'tipo': 'handoff'})`
  → exigir `ok: true` antes de entregar/retomar um HANDOFF.
- `HANDOFF-TEMPLATE.md` (enxuto) + `HANDOFF-EXEMPLO.md` (fictício, aprovado
  no próprio linter pelo selftest) + `ESTADO.md` de retomada, todos com
  `until:` declarado. Linter reimplementado próprio PHM (o do Radar 010 era
  teste descrito no lote, sem arquivo) — heurística, não prova ausência de
  segredo; estimativa de tokens declarada no módulo.

## v1.4 (26/12/2026) — Escritório LOPO+PHM + Detalhador arquitetura
- 8 ferramentas novas (33 no total), módulos copiados para
  `agente_phm/ferramentas/` (pacote independente, zero dependência externa;
  `quadro_acabamentos` passou a importar o quantitativo interno):
  `quantitativo_acabamentos` · `cronograma_fisico_financeiro` · `medicao_obra`
  · `ata_reuniao` · `checklist_compatibilizacao` · `papeis_escritorio`
  (consulta somente-leitura dos 5 papéis-agente) · `lista_esquadrias` ·
  `quadro_acabamentos`.
- Oráculos fictícios de origem no selftest (blocos 580/1045, cronograma
  26,67/83,33/100%, medição líquido 285, esquadrias vão 4,08 m²/dobradiças
  15, quadro blocos 579) + recusas de entrada inválida por ferramenta.
- Exclusão declarada: `FilaTrabalho` (classe com estado em `papeis.py`) não é
  ferramenta do núcleo — fila com estado não é chamável stateless validado;
  o módulo vai copiado e a consulta de papéis é a ferramenta.
- Estimativa/planejamento preliminar declarados; nada é projeto, laudo,
  compromisso contratual ou ART/RRT. Assinatura humana.
