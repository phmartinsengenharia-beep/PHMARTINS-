# Universidade PHM — Macrolote 03 — Mapa da trilha e prioridades
Formação Engenheiro de Agentes de IA: 43h58, 5 trilhas, 30 cursos. Player travado: nenhuma aula assistida integralmente neste lote; avanço por ementas, posters, legendas amostradas e estrutura.

## Trilhas
1. Time de Agentes no Claude (4 cursos, 2h52) — inclui Skills, Conectores, Tarefas Agendadas, Projetos/contexto persistente, SubAgents.
2. Agentes Pessoais com Hermes (3 cursos, 3h35) — inclui aula-chave MCPs (30 min), canais, Skills/Cron.
3. Agentes de Atendimento Humanizados (4 cursos, 2h58) — WhatsApp, memória do agente, RAG/FAQ, handoff humano, secretária que agenda.
4. Aplicações Inteligentes com IA (7 cursos, 10h16, 18%) — Coder Toolbox feito, LangChain, interfaces (escaneadas, baixa prioridade).
5. Aplicações AI com Python (12 cursos, 26h51) — Agno (memória/RAG/deploy), APIs, FastAPI, CrewAI multiagentes, WhatsApp com Agno (webhook/filas/cache).

## Descobertas → PHM
- MCP como padrão agente↔serviços com OAuth e escopo mínimo; protótipo somente-leitura primeiro.
- Memória em camadas: sessão ≠ usuário ≠ conhecimento/RAG; isolamento por contato; memória volátil é armadilha — persistência + retenção.
- Automação agendada + skills versionadas com log e pausa.
- Webhook + fila: entrada desacoplada, idempotência, sem perda.
- Cache semântico com limiar e invalidação.
- Agente como API validada (FastAPI/Pydantic), observável.
- Multiagentes com papéis, artefato versionado e critério de aceite.
- Handoff humano com contexto resumido.

## Próxima ordem
Aulas curtas críticas (~31 min) quando player funcionar; MCPs Hermes; Agno memória/RAG/deploy; WhatsApp webhook/filas; CrewAI; APIs/FastAPI completos; secretária que agenda; interfaces por último.
