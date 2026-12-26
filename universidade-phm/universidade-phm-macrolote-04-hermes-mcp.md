# Universidade PHM — Macrolote 04 — Hermes, MCP e Claude Avançado
Player travado: aulas lidas/amostradas (posters, legendas, comentários de instrutores), nenhuma assistida integralmente nem marcada concluída (uma marcação automática foi revertida).

## Descobertas → PHM
- Arquitetura em camadas auditáveis: identidade (SOUL), memória, skills, canais, cron, MCP — não prompt monolítico. SOUL ≠ perfil do usuário.
- Skills portáveis em formato SKILL.md entre agentes; importador Claude Code→Hermes existe (inventário antes de migrar).
- Home channel: destino único de cron/alertas entre plataformas.
- Gateway sempre ativo: automação crítica exige hospedagem contínua (VPS), não notebook.
- Reusar skill antes de criar; especializar por finalidade.
- MCP = OAuth + escopo mínimo + conta dedicada; agente também pode expor API chamável por outras ferramentas.
- Backup de agente contém segredos: tratar como cofre, cifrar, nunca versionar.
- Conector é "mão" em SaaS: confirmar antes de escrever.
- Automação agendada com permissão graduada por risco.
- Contexto persistente com RAG automático perto do limite: testar recuperação.
- Multiagente custa muito mais tokens: só para tarefa decomponível/paralela; sequencial = agente único.

## Decisões futuras do diretor
Home channel oficial; hospedagem 24h; conta dedicada MCP/Gmail; política de backup cifrado.
