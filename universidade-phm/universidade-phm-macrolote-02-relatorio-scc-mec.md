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
