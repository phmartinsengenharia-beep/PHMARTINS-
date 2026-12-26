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
