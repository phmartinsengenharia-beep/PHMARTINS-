# Universidade PHM — Macrolote 15: Coder Toolbox + Sistemas Agênticos com LangChain (Asimov)

**Data:** 25/12/2026 · **Honestidade:** nenhuma aula assistida integralmente — player não avançava confiável; amostragem por legendas/quadros/comentários. Progresso inalterado (Coder 4/20 só quizzes; LangChain 0/12). Marcação automática de uma aula foi desfeita na hora. Nada baixado/instalado/comprado, nenhum quiz respondido.

## Descobertas PHM

1. **Modelo ≠ harness:** trocar modelo não conserta memória, ferramenta ou contexto mal desenhados.
2. **Memória é custo e persistência:** histórico reenviado a cada turno encarece; sem banco, some ao reiniciar. Definir por agente o que persiste, onde e por quanto tempo.
3. **Ferramenta/MCP é contrato:** nome, descrição e argumentos tipados decidem o acerto; execução e permissão ficam no harness, nunca no modelo.
4. **Teto de gasto por chave** e modelo barato para tarefa simples, forte só onde paga.
5. **Ambiente isolado por projeto, segredo fora do código/versionamento**, teste de fumaça do endpoint antes da interface.
6. **Documentação viva via MCP** para o agente não inventar nome de modelo/API.

## Exemplo testável sugerido

Agente PHM mínimo com 1 ferramenta de leitura, memória persistida por conversa, teto de gasto e registro de chamadas; teste em 3 perguntas (exige ferramenta / não exige / após reiniciar), medindo custo.

## Vale 20 minutos do diretor

LangChain Modelo+Harness (9:06) + Custo dos modelos (6:42); outro bloco: Coder Git (20:37).

## Pendências do diretor

LangChain pronto × harness próprio no R11; política de memória/custo; executar o exemplo; assistir às aulas bloqueadas quando o player permitir.
