# Universidade PHM — Macrolote 11 — Build an MCP server + Claude Code
Claude Academy oficial, texto público de 34/34 aulas lido; vídeos não assistidos integralmente; quizzes/badge bloqueados por login.

## Descobertas → PHM
- MCP só se justifica com reuso por vários clientes/usuários ou acesso governado; script único pede API direta/CLI, mais simples e auditável.
- Ferramenta desenhada por tarefa do usuário, não espelho da API; descrição diz quando usar e quando NÃO usar.
- Erro acionável sem vazar segredo; escrita com resultado incerto nunca repetir automaticamente.
- Testar no Inspector antes de conectar cliente; registrar versão negociada.
- Configuração compartilhada de MCP é código executável: revisar como código, segredo fora, cada um com sua chave.
- Remoto exige autenticação por usuário, TLS, registro, limite e dono operacional.
- Fluxo explorar→planejar→codar→registrar com verificação; modo planejamento não é caixa de areia.
- Arquivo de regras curto e verificável; procedimento vira skill; automação determinística vira hook — e hook não substitui permissão nem revisão.
- Automação sem supervisão exige escopo mínimo, teto de custo e verificação independente antes de aceitar.
- Fixar versão do SDK testada, nunca "mais recente" flutuante; promover por teste.
