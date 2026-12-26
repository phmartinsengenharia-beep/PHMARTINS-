# SPEC — Corte Ótimo de Perfis PHM v0 (bin packing 1D)

Diretor: Paulo (autorização nível Adm, 25/12/2026). Dados fictícios. pt-BR.
Código próprio, só stdlib, sem PackingSolver nem pacote de terceiro.
Apoio de produção/cross-check — não substitui plano de corte do responsável.

## Problema
Dado o comprimento da barra comercial e a lista de peças, agrupar as peças
no menor número de barras (minimizar desperdício), com largura de corte
(kerf) e classificação do retalho.

## API do produto
`planejar_cortes(barra_mm, pecas, kerf_mm=0, retalho_minimo_mm=0) -> dict`
- Tudo em **mm inteiros** (sem float: sem erro de arredondamento).
- `pecas`: lista de dicts `{nome, comprimento_mm, quantidade}`.
- Regra do kerf (travada): cada peça consome `comprimento + kerf` da barra
  (um corte por peça). Ex.: barra 6000, kerf 3 → duas peças de 2997 cabem
  (2×3000=6000); duas de 3000 não cabem (6006 > 6000).
- Retorno: `{barras: [{pecas: [nomes], sobra_mm, retalho: "aproveitavel"|"sucata"}],
  total_barras, desperdicio_mm, aproveitamento_percentual, otimo: bool}`.
  Sobra >= `retalho_minimo_mm` (e > 0) → aproveitável; senão sucata.
  `desperdicio_mm` = soma das sobras classificadas sucata.
- Algoritmo: busca exata (branch-and-bound, poda por simetria e volume)
  até 24 peças expandidas → `otimo=True` garantido. Acima disso, melhor de
  First-Fit/Best-Fit Decreasing; `otimo=True` só se atingir o limite
  inferior de volume (prova), senão `otimo=False` declarado.
  (Revisão 25/12: 40 peças aleatórias travavam a busca >60s; limite
  reduzido com base em medição — 24 peças ≈ 2,3s no pior caso medido.)
- Validação: barra > 0; peça > 0 e `comprimento + kerf <= barra`;
  quantidade inteira > 0 (bool rejeitado); nome não vazio; kerf >= 0;
  lista vazia → plano vazio (0 barras), não erro.

## Oráculo (manual, conferível)
1. Barra 6000; 3000×2, 2000×2, 1000×2 → total 12000 → **2 barras**, sobra 0,
   aproveitamento 100%.
2. Barra 100; 60,60,50,50,40,40 → **3 barras** (60+40, 60+40, 50+50).
3. Barra 6000, kerf 3; 2997×2 → 1 barra, sobra 0. 3000×2 → 2 barras.
4. Peça maior que a barra → `ValueError`. Quantidade 0 → `ValueError`.
5. Conferência independente: força bruta ingênua em casos pequenos
   aleatórios (semente fixa) tem de dar o mesmo nº de barras.

## Fora do escopo v0
Corte 2D/chapa, ângulos, emendas, estoque de retalhos entre obras, custo.

## Gates
G0 spec · G1 oráculo acima · G2 `rodar_testes.py` verde sem pytest ·
G3 só stdlib · G4 revisão (autocrítica documentada) · G5 aceite do diretor

## Revisão (autocrítica documentada, 25/12/2026 — autor = revisor)
DEFEITO ACHADO E CORRIGIDO: busca exata com 40 peças aleatórias (1500–4500mm,
barra 6000) travou >60s. Correções: incumbente Best-Fit, poda por volume,
prova de ótimo pelo limite inferior e limite exato reduzido p/ 24 peças
(pior caso medido ≈2,3s; 28 peças ≈29,6s). Acima disso heurística com
`otimo=False`, salvo prova por volume. Conferência por força bruta
independente em 30 casos aleatórios pequenos: mesmo nº de barras.
