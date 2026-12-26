# REVISÃO / autocrítica — Ligação Parafusada v0

Análise preliminar/cross-check, conferir com responsável técnico.

## Ataques executados e resultado
1. **d em cm em vez de mm** (1,9 em vez de 19): alerta de faixa típica
   10–40 mm (t11). Sem o alerta, a resistência cairia 100× em silêncio.
2. **Fronteira exata de n**: Vd = 3×F exato → n=3, utilização 1,000
   (t07); +1 kN → n=4 (t08). Sem erro de teto/float na fronteira.
3. **Planos fracionários/zero/bool, γ<1, Vd≤0, NaN/inf/texto** →
   `ValueError` (t10).
4. **d absurdo 10²⁰⁰ mm**: `OverflowError` cru → `ValueError` de
   unidades (t15).
5. **Materiais trocados** (fu parafuso < fu chapa) → alerta (t13).
   **n=1** → alerta de redundância (t12). Chapa fina t/d<0,3 → alerta
   de rasgamento provável.
6. **Troca de governo**: cisalhamento duplo faz o esmagamento governar
   (oráculo 2, t05); chapa metade da espessura idem (t06) — o `min()`
   não é decorativo.
7. **Oráculos** A/F_cis/F_esm/n/utilização conferidos à mão (t01–t05).

## Limites que continuam (não escondidos)
Coeficientes 0,40 / 2,4 / γ=1,35 são hipóteses simplificadas declaradas,
não transcrição auditada da NBR 8800. Área bruta supõe rosca fora do
plano de corte. Sem excentricidade do grupo (ligação real de viga tem
momento), rasgamento/distâncias de borda, ruptura em bloco, seção
líquida, atrito/protensão, prying, fadiga. n daqui é piso de triagem:
detalhamento real quase sempre pede mais parafusos e verificações.
