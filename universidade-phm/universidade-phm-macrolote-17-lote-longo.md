# Universidade PHM — Macrolote 17: lote longo Claude Academy (contexto, subagentes, MCP, Claude Code, skills, evals)

**Data:** 25/12/2026 · Ordem: prosseguir direto o mais longe possível sem parar. Sem login/compra/download/execução; quizzes pulados por exigirem login.
**Honestidade:** vídeos marcados assistidos integralmente quando reproduzidos do início ao fim com atenção exclusiva; outros reproduzidos em paralelo com leitura de texto/transcrição (sem atenção exclusiva); cursos só de texto lidos integralmente. Texto prevalece sobre vídeo.

## Cobertura

- Give Claude the right context 5–10 e 11: lidas (só texto).
- Introduction to subagents: 3 vídeos assistidos integralmente + 1 aula de texto.
- Build an MCP server (13): só texto, todas lidas.
- Claude Code 101 (12) e In action (9): vídeos assistidos/reproduzidos + texto.
- Agent skills (6) e Evals (4): vídeos assistidos/reproduzidos + texto.
- Pulados com motivo: Building with the Claude API e Bedrock (duplicam custo/cache/batch), SDLC playbook (processo), Managed Agents/Cowork/verticais (fora do recorte).

## Descobertas PHM

- **Custo é decisão prévia:** contar tokens e precificar antes de enviar; cache só reaproveita prefixo idêntico com TTL curto — estável primeiro, volátil por último, medir hit.
- **Batch metade do preço** para o que ninguém espera (evals em massa, mineração noturna); checar retenção antes de dado sensível.
- **Tokens do agente** vão para resultados de ferramentas e histórico relido: cortar saída e isolar exploração rende mais que encurtar prompt.
- **Decisão importante vai para arquivo**, não para resumo de compaction; validar caminho de memória contra fuga de pasta.
- **Subagente vale pelo isolamento**, não pela "expertise"; descrição controla delegação; formato de saída com obstáculos cria ponto de parada; ferramentas mínimas.
- **MCP:** nem tudo merece MCP; ferramenta pela tarefa do usuário; descrição é a interface; erro acionável; testar no Inspector antes de conectar.
- **Claude Code:** CLAUDE.md curto e podado; regra que sempre tem que acontecer vai para hook; review em contexto limpo com verificação de falso positivo; confiança sem supervisão vem de evidência reproduzível; plugin roda com privilégio do usuário — ler antes de instalar.
- **Avaliação (mais acionável):** piso de acurácia por tipo de caso antes de escolher modelo; custo por tarefa correta, não por token; corrigir prompt lendo falhas agrupadas antes de subir de modelo; rodar 2+ vezes; smoke em PR, suíte em batch, amostragem noturna com alerta em queda real; falha real vira caso novo.

## Exemplo testável (1 semana, sem custo novo)

Eval mínimo de tarefa PHM real com 50 casos (30 típicos, 10 difíceis, 10 sem informação = null), piso 90% geral e 100% nos null, modelo barato × maior, 2 rodadas, custo por tarefa correta; corrigir só o prompt e rerodar.

## Vale 20 minutos do diretor

Evals 1 + 4; In action 3 + 8 (verificação/confiança); Subagents 3; MCP 2 + 5 (texto); Contexto 9.
