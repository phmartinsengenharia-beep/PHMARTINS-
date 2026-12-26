# Universidade PHM — Macrolote 09 — Claude Academy: MCP, Skills, Subagentes
Fonte oficial academy.claude.com, sem login. Texto das aulas lido; vídeos não assistidos integralmente; quiz/badge bloqueados por conta.

## Síntese PHM
- MCP = onde a capacidade mora: servidor reutilizável; tools (ação), resources (leitura por endereço), prompts (modelo reutilizável). Cliente descobre capacidades ao conectar.
- Skill = como fazer: procedimento carregado sob demanda; a descrição é o gatilho e deve dizer o que faz e quando usar, com frases reais.
- Subagente = quem executa isolado: devolve só o resumo, protege a conversa principal. Regra: se o trabalho intermediário não importa, delegue; se importa, faça na principal.
- Arquivo de contexto permanente só com o sempre-válido; garantia automática não depende do modelo lembrar.
- Armadilha de versão: curso de MCP será aposentado, substituto "Build an MCP server"; declarar versão do SDK em todo material PHM.

## Exemplo testável
Servidor MCP mínimo de documentos (1 ferramenta, 1 recurso, 1 prompt) validado antes de conectar + skill de revisão rodando isolada somente-leitura. Aceite: dispara nas frases certas, não dispara fora de escopo, conversa principal recebe só o relatório.
# Universidade PHM — Macrolote 10 — Asimov: MCPs na prática
18 aulas percorridas; player travado, vídeos lidos por estrutura/poster/comentários, 3 aulas em texto lidas integralmente. Nada marcado por nós (2 aulas de texto marcadas automaticamente pela plataforma).

## Descobertas → PHM
- MCP padroniza descoberta e chamada de ferramentas entre plataformas: um servidor PHM, vários clientes, sem reescrever integração.
- Começar local e somente-leitura para dado sensível; remoto só com autenticação — curso aprofunda pouco segurança/deploy, lacuna crítica.
- Cliente próprio dá controle de custo, registro e aprovação humana antes de ação com efeito.
- Ferramenta bem descrita (tipos + descrição clara) reduz chamada errada e facilita auditoria.
- Resources para catálogo somente-leitura, prompts para relatório padronizado, tools só para ação/busca.
- Regra PHM proposta: somente-leitura por padrão, lista permitida de ferramentas, segredos fora do código, registro de chamadas, escrita sempre com aprovação humana.

## Protótipo testável proposto
Servidor local somente-leitura de busca em índice permitido + catálogo + prompt de relatório, conectado a dois clientes diferentes sem mudar o servidor.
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
