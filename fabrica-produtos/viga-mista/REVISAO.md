# REVISÃO / autocrítica — Viga Mista v0 (tentando quebrar)

Análise preliminar/cross-check, conferir com responsável técnico.

## Ataques executados e resultado
1. **Ia em m⁴ em vez de cm⁴** (1,5×10⁻⁴ em vez de 15.000): a 1ª versão
   **passava sem alerta** — a laje dominava I_tr e escondia o erro.
   Corrigido: checagem de raio de giração √(Ia/Aa) ∈ [0,2·d, 0,6·d]
   (perfil I típico ≈0,35–0,45·d); fora disso, alerta de unidade.
   Teste t16 trava a regressão.
2. **Zeros/negativos/bool/NaN/inf/texto/None** em qualquer campo →
   `ValueError` (t13/t14). Ec ≥ Ea → `ValueError` (t15).
3. **Vão absurdo 10²⁰⁰ m**: escapava `OverflowError` cru. Corrigido:
   encapsulado em `ValueError` com mensagem de unidades (t18).
4. **w absurdo (10³⁰⁰ kN/m)**: não aprova em silêncio — alerta
   "flecha > L/100, confira unidades". Número continua absurdo, mas
   rotulado; quem lê o alerta não usa. Aceito p/ v0.
5. **Aço leve / LN dentro da laje**: alerta de concreto tracionado /
   modelo não fissurado superestimando rigidez (t12).
6. **Sanidade física**: dobrar w dobra σ e δ (t09); quadruplicar m
   corta f pela metade (t10); laje →0 devolve Ia isolado (t11).
7. **Oráculo**: I_tr, ȳ, σ, δ, f conferidos à mão no SPEC ao dígito
   (t03–t08). Exemplo montado p/ LN na interface — σ_aço superior = 0
   é artefato do exemplo, declarado no SPEC, não propriedade geral.

## Limites que continuam (não escondidos)
Interação total suposta sem verificar conectores; sem fluência (n de
longo prazo maior → I_tr menor, flecha maior); sem fase construtiva;
b_ef simplificada ≠ regra completa NBR 8800; elástico ≠ ruptura;
f é triagem de 1 viga isolada, sem aceleração/conforto. Ec=20 GPa do
exemplo é hipótese fictícia — Ec real depende do fck e da norma.
