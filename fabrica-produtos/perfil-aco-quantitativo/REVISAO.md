# REVISÃO / autocrítica — Perfil de Aço / Quantitativo v0

Análise preliminar/cross-check, conferir com responsável técnico.

## Ataques executados e resultado
1. **Contador de testes inflado**: a descoberta por prefixo "t" contava
   a função importada `tabela()` como teste (16/16 falso). Corrigido
   p/ regex `t\d+_.*` nos 3 produtos; contagem real abaixo.
2. **Tabela inconsistente**: massa e Wx derivados de A/Ix/d no código,
   e teste t01 exige designação ≈ massa (±1 kg/m) — tabela fictícia
   não pode se contradizer. Continua fictícia: conferir em catálogo
   Gerdau/Açominas/ArcelorMittal antes de uso real.
3. **γ < 1** (segurança negativa) → `ValueError` (t11). Perfil
   desconhecido → erro listando a tabela (t10). Quantidade fracionária/
   zero, perda >100%/negativa/bool → `ValueError` (t12).
4. **w_serviço > w_cálculo** (troca provável) → alerta, não silêncio (t13).
5. **Vão absurdo 10²⁰⁰ m**: `OverflowError` cru → encapsulado em
   `ValueError` de unidades (t16).
6. **Recomendação impossível** retorna `None`, não força o maior perfil
   (t07) — quem chama é obrigado a tratar.
7. **Sanidade física**: dobrar vão ×16 na flecha (L⁴, t14); exemplo
   mostra flecha governando sobre tensão (t03/t04) — se um dia σ
   "passar" e δ reprovar sem destaque, é regressão.
8. **Oráculo** M/σ/δ/quantitativo conferido à mão no SPEC (t02–t08).

## Limites que continuam (não escondidos)
Sem FLT/FLM/FLA, cisalhamento, torção, fadiga: σ elástica ok ≠ viga
aprovada — viga longa sem travamento lateral pode flambar muito antes
de σ atingir fy/γ. γ=1,10 único é simplificação declarada. Peso próprio
não é somado automaticamente ao w (declarado no SPEC; iteração é de
quem usa — perfil recomendado mais pesado muda o w). Perda % do
quantitativo é hipótese, não norma; kg/m² só das vigas da grelha.
