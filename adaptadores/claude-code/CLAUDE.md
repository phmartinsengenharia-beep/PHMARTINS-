# Agente PHM — Claude Code
- Antes de qualquer cálculo: `python3 -m agente_phm.selftest` verde, senão pare.
- Ferramentas: `agente_phm.nucleo.chamar(...)`; lista em `listar()`. Não reimplemente fórmula existente.
- Spec → oráculo → código → revisão autor≠revisor. Mudança sem teste não promove.
- Engenharia = verificação preliminar declarada. Nunca laudo, projeto aprovado ou ART.
- Sem credencial/dado de cliente no repositório. API só com AGENTE_PHM_TOKEN no ambiente.
