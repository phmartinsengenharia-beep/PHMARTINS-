# Universidade PHM — Macrolote 01 — Relatório ao SCC/MEC
Curso: Pensando como um Programador (usando Python e IA) — Asimov, trilha Aplicações Inteligentes com IA.
Progresso na plataforma: 9/26 aulas (34%). Player travado em 0:00 nas aulas desta sessão: conteúdo lido via legendas amostradas, poster, estrutura e quizzes — nenhuma aula declarada assistida integralmente.

## Percorrido neste lote
Dicionários/JSON (5:36, quiz 5/5), For Loops (14:29, quiz 5/5), While (3:35, quiz 5/5), Funções (12:48, quiz 5/5), POO (16:22, poster/legenda, quiz pendente), Trabalhando com bibliotecas (13:16), Acessando e modificando arquivos (8:48).

## Descobertas → utilidade PHM
- Dicionário/JSON: formato de lead, payload API/MCP, memória de agente; .get seguro.
- For/enumerate/append/continue: processar filas e resultados de API.
- While com teto: polling/retry sem travar.
- Função pura com contrato: base de ferramenta de agente/MCP testável.
- POO: modelar Lead/Agente/Conversa com estado.
- Bibliotecas padrão (json/datetime/pathlib): não reinventar; conferir origem/licença.
- Arquivos/JSONL: persistência simples, auditoria, troca entre plataformas. Método: gerar com IA, exigir explicação, testar antes de usar.

## Produção testada
`phm-macrolote-01-esqueleto-leads.py`: lead-dicionário, classificação por função (fronteira 69/70/71), fila com for/enumerate, retry while com teto, persistência JSONL com releitura. Todos os testes passaram com dados fictícios.

## Próximo lote (em execução)
Quiz POO, Teste Final módulo 2, módulo 3 restante e curso 04 Coder Toolbox, filtro R11/PHM.
# Universidade PHM — Macrolote 02 — Relatório ao SCC/MEC
Fechamento curso Pensando como um Programador (quiz POO 5/5, Teste Final 10/10, módulo 3 percorrido; progresso oficial 11/26, só avaliações — vídeos não marcados, player travado) e avanço no Coder Toolbox (quizzes 5/5 x3, Teste Final 10/10; 4/20).

## Descobertas → PHM
- Harness ≠ modelo: entorno (contexto/ferramentas/memória) decide o agente; comparar plataformas com mesmo prompt com/sem arquivos.
- Erro invisível é o perigoso: script R11 precisa assert/validação de saída, não só "rodou".
- Segredos em .env/variáveis do provedor, nunca no código/Git; fail-fast na subida.
- API = função remota com contrato (rota, método, JSON, status); backend esconde chave do frontend; testar com curl antes da tela; endpoint de IA precisa auth + limite de uso.
- Senha = hash irreversível; JWT identifica logado; checklist pré-deploy.
- Token com módulo secrets, não random.

## Produção testada
`phm-macrolote-02-testes.py`: primos com assert, fail-fast de segredo, token único. Todos passaram.

## Pendências
MCP/memória de agentes/automação em profundidade não estão no Coder Toolbox; buscar nos próximos cursos da trilha com filtro R11/PHM. Vídeos longos a assistir quando player funcionar.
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
# Universidade PHM — Macrolote 05 — Agno e WhatsApp
Player travado: estrutura/posters/comentários lidos, nenhuma aula assistida nem marcada, quizzes não respondidos por honestidade.

## Descobertas → PHM
- Memória: separar usuário, sessão e fatos duráveis, com expiração e esquecimento; API da aula pode estar defasada — fixar versão e conferir doc oficial antes de codar.
- Ferramenta é fonte de verdade: modelo não pode "consertar" número/preço/prazo retornado; auditar chamada.
- RAG só com citação, limiar, "não sei" abaixo do limiar e perguntas douradas de teste.
- Protótipo pode usar AgentOS; produto exposto exige gateway próprio com auth, limite, logs sem dados pessoais, timeout.
- WhatsApp via WAHA é risco operacional/compliance: produção prefere API oficial; normalizar telefone, deduplicar por ID, ignorar status/grupo.
- Webhook valida e enfileira rápido; fila processa com retry, idempotência, debounce e fila morta.
- Cache semântico só para FAQ público estável, limiar alto, TTL curto, medir falso-hit.
# Universidade PHM — Macrolote 06 — CrewAI, APIs e FastAPI
75 aulas mapeadas por estrutura/posters/comentários; nenhum vídeo assistido, nenhum quiz respondido.

## Descobertas → PHM
- Multiagente útil = agente (papel) + tarefa (entrega verificável) + ferramenta permitida + processo. Sem critério de aceite, vira agente genérico.
- Observabilidade é o módulo mais transferível: sem registro de chamadas/custo/erro, multiagente é caixa-preta.
- Agente que executa código exige isolamento antes de qualquer ferramenta de escrita.
- HTTP é contrato: método + status + parâmetros. Tratar 400/401/429 separadamente; validar status antes de ler JSON; chave em .env, nunca compartilhada.
- FastAPI + validação de entrada é a ponte para expor agente PHM como API própria testável.
- Critério R11: padrão só entra no PHM depois de teste local passar (payload válido, inválido e sem autenticação).
# Universidade PHM — Macrolote 07 — Atendimento humanizado e LangChain
Estrutura/posters/comentários lidos; nenhum vídeo assistido, nada marcado, nenhum quiz respondido.

## Descobertas → PHM
- Memória é estado externo ao modelo, isolada por contato; protótipo volátil, produção exige persistência com retenção/LGPD decididos.
- WAHA é via não oficial com risco de banimento: só protótipo/piloto inbound com número separado; produção séria = API oficial.
- Handoff humano é estado da conversa: bot escala e cala, humano assume, retorno só por comando ou timeout. Gatilhos: fora do escopo, desconto/prazo não autorizado, cobrança/insatisfação, dúvida repetida.
- FAQ curada antes de RAG; RAG só com volume que justifique, fonte citada e "não sei" fora da base.
- Secretária: olhar a agenda antes de prometer, confirmar antes de marcar.
- Identidade/verificação fora do LLM: código validado no backend, modelo só recebe verificado/não.
- Ferramentas auditáveis com teto de passos; fora do escopo termina em escalação, não em loop.
# Universidade PHM — Macrolote 08 — RAG e varredura final
Player não reproduzido: estrutura/posters/comentários lidos, nada assistido/marcado, nenhum quiz respondido.

## RAG
Não há curso com o título "Sistemas de Busca Inteligente" no catálogo acessível; RAG mora no LangChain 1.0 (módulo 3), no projeto Docstóteles e nas aulas de atendimento/Agno.
- Decisão central não é o banco vetorial: é pipeline de atualização/invalidação e avaliação de recuperação.
- Base pequena e estável = FAQ no contexto vence RAG; corpus grande/mutável/com citação = RAG.
- Busca como ferramenta chamável com citação de fonte e log de consultas sem resultado.
- Material pode estar defasado (imports LangChain v1, notebooks relatados ausentes): conferir versão antes de praticar.

## Lacunas da formação (PHM cobre por conta própria)
- Memória de agentes de longo prazo, esquecimento e privacidade: sem curso dedicado.
- Testes/avaliação de agentes e RAG: sem curso na formação — trilha própria de evals necessária.
- Automação/n8n fora do núcleo: útil como integração, risco de cola frágil sem testes/logs.

## Restante prioritário
MCPs na prática (curso separado, 18 aulas), Coder Toolbox completo, Sistemas Agênticos LangChain; assistir de fato as aulas críticas quando o player funcionar.
