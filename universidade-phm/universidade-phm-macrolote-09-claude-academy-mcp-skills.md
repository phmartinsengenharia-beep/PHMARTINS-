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
