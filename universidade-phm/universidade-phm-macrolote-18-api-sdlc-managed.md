# Universidade PHM — Macrolote 18: API, SDLC e Managed Agents (Claude Academy)

**Data:** 25/12/2026 · Sem login/compra/download/execução/quiz. **Honestidade:** nenhuma aula assistida integralmente em vídeo neste lote; texto lido/amostrado conforme registro. Curso antigo de API está aposentando — substitutos prevalecem.

## Descobertas PHM

- **Avaliação:** 20–50 casos reais, grader por campo (código onde há resposta certa; juiz só onde há julgamento, com saída "unknown" e validação manual do juiz); iterar prompt antes de trocar modelo; medir por fatia com holdout intocado; CI com limiar, batch ~50% mais barato, drift por amostragem.
- **Ferramentas/estruturada:** strict tool use com schema do mesmo validador do runtime; checar stop_reason antes de parsear; schema não garante verdade. Prefill antigo está obsoleto (erro em modelos 4.6+) — não ensinar no PHM.
- **Custo:** cache de prefixo estável, busca de ferramenta sob demanda em catálogo grande, filtrar resultado antes do contexto; medir cache read × creation.
- **SDLC:** skill é consultiva, hook é determinístico — instrução não é gate; mesmo script de verificação em CI; feedback executável antes de revisão humana; autor ≠ revisor, humano decide merge; métrica é defeito escapado, não só velocidade.
- **Managed Agents:** agente versionado/imutável, sessão como log retomável, permissão por ferramenta (sempre permitir × sempre perguntar); beta — não fundar o R11 nisso ainda.
- **Lacunas declaradas:** erros/rate limits sem aula dedicada na Academy; Managed Agents sem memória/rubrica/custo no material.

## Exemplo testável

Eval mínimo R11: 30 casos reais, grader por campo, baseline × uma variável de prompt, comparação por fatia e holdout de 10, custo por caso registrado.

## Vale 20 minutos do diretor

Evals in production; Hooks as approval gates + AI in the PR review loop; What are managed agents? (decidir se beta entra).
