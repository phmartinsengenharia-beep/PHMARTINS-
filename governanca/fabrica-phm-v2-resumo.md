# Fábrica de Software PHM v2 — resumo (25/12/2026)

Diretor: Paulo. Mestre lidera. 3 produtos novos, código próprio, só Python
stdlib, dados fictícios, nada instalado/contratado. Padrão spec→código→
oráculo→revisão (autocrítica documentada em cada SPEC; autor = revisor
nesta rodada). Engenharia = cross-check, nunca laudo.

## Produtos (em `fabrica-phm/`)
1. **sinapi-consulta/** — cliente próprio da API pública SINPRES + fallback
   offline com tabela FICTÍCIA rotulada. Rede desligada por padrão.
2. **corte-otimo/** — bin packing 1D exato (≤24 peças ou prova por limite
   de volume; acima, heurística declarada `otimo=False`), kerf e retalho.
3. **rdo-digital/** — RDO em markdown validado (obra, data, clima, equipe
   com total calculado, atividades, ocorrências), escape anti-injeção.

## Testes reais (sem pytest, `python3 rodar_testes.py` em cada pasta)
- sinapi-consulta: **22/22** (transporte falso, sem rede)
- corte-otimo: **49/49** (inclui 30 casos conferidos por força bruta)
- rdo-digital: **25/25**
- Total v2: **96/96**

## Achado SINAPI (investigação web, nada instalado)
- Caixa/IBGE não tem API oficial: relatórios mensais ZIP/XLSX/PDF — fonte
  para processo/auditoria.
- **SINPRES**: API REST pública e gratuita, sem autenticação (100 req/min
  por IP), insumos/composições por UF/mês/regime, preço em centavos,
  `previousCode`. Terceiro, sem vínculo oficial; licença do código não
  verificada (não copiar); sem SLA e mês pode estar defasado (Radar 007:
  2026-08 em dez/2026). Serve p/ consulta rápida/cross-check.
- **sinapi-mcp**: MIT, projeto pequeno (1 mantenedor, poucas stars), baixa
  da fonte oficial p/ SQLite local. Não instalado; investigar código e
  pedir autorização do diretor antes (pendência do Radar 007).
- Nenhum preço SINAPI real foi inventado: o fallback é fictício e rotulado
  em todo retorno; preço real só vem da API com fonte/UF/mês.

## Revisão — defeito achado e corrigido
Corte exato com 40 peças aleatórias travava >60s. Correções: incumbente
Best-Fit, poda por volume, prova pelo limite inferior, limite exato de
24 peças (pior caso medido ≈2,3s). SINAPI e RDO resistiram às tentativas
de quebra (injeção de URL/markdown, tipos errados, JSON inesperado).

## Pendências
- Diretor: autorizar (ou não) investigar/instalar sinapi-mcp no Claude Code.
- Testar SINAPI ao vivo (1 consulta real) e conferir frescor do mês.
- Validar oráculos com casos reais do diretor (corte e RDO) p/ v0.1.
- Revisão independente (autor ≠ revisor) quando houver segundo contexto.
