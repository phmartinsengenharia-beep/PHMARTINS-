# Arquiteta IA v0 — Claude Code
- Antes de qualquer cálculo: `python3 -m arquiteta_ia.selftest` verde, senão pare.
- Ferramentas: `arquiteta_ia.nucleo.chamar(...)`; lista em `listar()`.
  Não reimplemente conta existente nem invente dado ausente.
- Spec → oráculo manual → código → evals com piso (`python3 testes/evals.py`)
  → revisão autor≠revisor. Mudança sem teste não promove.
- Conferência é declarada (informado × limite informado). Nunca projeto,
  aprovação, ART/RRT ou responsabilidade técnica.
- `dado-rachel/` separada e vazia na v0; sem dado de cliente/credencial no repo.
  API só com ARQUITETA_IA_TOKEN no ambiente, só localhost.
