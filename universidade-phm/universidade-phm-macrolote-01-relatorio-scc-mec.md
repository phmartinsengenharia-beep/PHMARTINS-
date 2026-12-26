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
