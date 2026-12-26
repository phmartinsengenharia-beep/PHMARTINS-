# Universidade PHM — Macrolote 16: Evals, Platform 101, Tool use, Contexto (Claude Academy)

**Data:** 25/12/2026 · 31 aulas percorridas sem login/compra/download. **Honestidade:** nenhum vídeo assistido integralmente neste lote (amostras curtas); texto lido/percorrido conforme registro; quiz de evals bloqueado por login.

## Descobertas PHM

- **Eval mínimo antes de modelo caro:** conjunto pequeno representativo, critério verificável, grader por código quando possível, iterar prompt/contexto antes de upgrade; medir **custo por acerto**.
- **Eval em produção:** CI bloqueia regressão, batch varre barato fora do caminho crítico, drift monitorado.
- **Citação ≠ sustentação:** auditar afirmação↔trecho (groundedness). Citações incompatíveis com structured outputs — decisão arquitetural.
- **Custo de ferramenta:** histórico e resultados reenviados explodem tokens; resultado enxuto, agregação fora do contexto, cache de prefixo estável, contar cache read/write.
- **Contexto:** prefixo imutável + cauda volátil; instruções/fatos críticos fora do resumo; mudar ferramentas invalida cache.
- **Descrição de ferramenta é interface:** nome, quando usar/não usar, parâmetros e exemplos como código revisável; strict reduz chamada inválida, com limites próprios.
- **Memória de agente é superfície de segurança:** validar caminho, isolar usuário, erro sem vazar caminho real.
- **Lacuna:** sem aula completa de erros/rate limits/retry — PHM define padrão próprio (macrolote 13).

## Exemplo testável sugerido

Eval RAG-custo v0: 30 perguntas anonimizadas, 3 braços (modelo menor top-5 / prompt iterado top-3 / modelo maior), medir acerto, groundedness, tokens com cache, latência e custo por resposta correta; gate em CI (10) + batch noturno (30).

## Vale 20 minutos do diretor

Tool use 8 (custo de workflows com ferramentas); depois takeaways de Evals 4 e Contexto 3.

## Pendências

Contexto 5–10 (miolo custo/cache) no próximo lote; validar modelos/preços datados antes de decidir; aprovar dataset/critério do eval.
