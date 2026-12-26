# SPEC — Viga Mista v0 (seção transformada elástica)

Frente de Engenharia PHM · diretor Paulo · 25/12/2026 · dados fictícios · pt-BR

> ⚠️ **Análise preliminar/cross-check, conferir com responsável técnico.**
> Não é laudo, projeto aprovado nem responsabilidade técnica. PHM-001:
> nenhuma ferramenta gratuita dimensiona auditavelmente NBR 8800/6118 —
> nosso ganho é análise independente/cross-check, e é só isso que isto faz.

## Hipóteses declaradas (todas simplificadas)
- Interação **total** aço–concreto (conectores suficientes — não verificados aqui).
- Concreto **não fissurado**, comportamento elástico linear dos dois materiais.
- Largura efetiva simplificada: `b_ef = min(espaçamento, vão/4)` (viga interna).
  **Não** é a regra completa da NBR 8800 (que considera posição, bordas, etc.).
- Razão modular `n = E_aço/E_conc`; concreto vira aço equivalente com
  largura `b_tr = b_ef/n`, mesma altura da laje.
- Viga biapoiada, carga uniforme `w` (declarada por quem usa, **incluindo**
  peso próprio estimado): `M = w·L²/8`, flecha `δ = 5·w·L⁴/(384·E_aço·I_tr)`.
- Frequência do piso: `f = (π/2)·sqrt(E_aço·I_tr/(m·L⁴))`, massa linear `m`
  declarada por quem usa (laje + aço + revestimento + parcela de uso).
- Sem fluência/retração (longo prazo pediria n maior), sem fase construtiva
  (aço isolado antes da cura), sem armadura da laje, sem flambagem, sem
  verificação de conectores/cisalhamento horizontal, sem fadiga.

## Fórmulas
```
n = Ea/Ec        b_tr = b_ef/n        A_c,tr = b_tr·h
ȳ = (Aa·d/2 + A_c,tr·(d+h/2)) / (Aa + A_c,tr)      [da face inferior do aço]
I_tr = Ia + Aa·(ȳ−d/2)² + b_tr·h³/12 + A_c,tr·(d+h/2−ȳ)²
σ_aço = M·y/I_tr        σ_conc = M·y/(n·I_tr)       [y = distância à LN]
δ = 5·w·L⁴/(384·Ea·I_tr)        f = (π/2)·sqrt(Ea·I_tr/(m·L⁴))
```
Unidades: cm/cm²/cm⁴ na seção; m, kN/m, kg/m no vão; GPa nos módulos;
saídas em MPa, mm, Hz. Conversões no código: 1 cm⁴ = 10⁻⁸ m⁴;
1 kN/cm² = 10 MPa; 1 GPa = 10⁹ Pa.

## Oráculo manual (exemplo principal fictício — conferido ao dígito)
Perfil fictício: Aa=50 cm², d=40 cm, Ia=15.000 cm⁴. Laje h=10 cm.
Vão L=8 m, espaçamento 2,4 m → b_ef=min(2,4; 8/4=2,0)=2,0 m=200 cm.
Ea=200 GPa, Ec=20 GPa (fictício simplificado) → **n=10**.
w=25 kN/m (inclui peso próprio, hipótese), m=800 kg/m (hipótese).

1. b_tr = 200/10 = **20 cm**; A_c,tr = 20×10 = **200 cm²**.
2. ȳ = (50×20 + 200×45)/(50+200) = (1.000+9.000)/250 = **40,0 cm**
   (linha neutra exatamente na interface aço–laje; altura total 50 cm).
3. I_tr = 15.000 + 50×(40−20)² + 20×10³/12 + 200×(45−40)²
   = 15.000 + 20.000 + 1.666,7 + 5.000 = **41.666,7 cm⁴** (=4,1667×10⁻⁴ m⁴).
4. M = 25×8²/8 = **200 kN·m** = 20.000 kN·cm.
5. σ_aço inferior = 20.000×40/41.666,7 = 19,2 kN/cm² = **192,0 MPa**.
   σ_aço superior = 0 MPa (fibra na linha neutra — consequência do exemplo).
   σ_conc topo = 20.000×10/(10×41.666,7) = 0,48 kN/cm² = **4,8 MPa**.
6. Flecha: Ea·I_tr = 200×10⁹ × 4,1667×10⁻⁴ = 8,333×10⁷ N·m².
   δ = 5×25.000×8⁴/(384×8,333×10⁷) = 5,12×10⁸/3,20×10¹⁰ = 0,0160 m
   = **16,0 mm = L/500** (limites de referência: L/250=32,0 mm; L/350=22,9 mm).
7. Frequência: m·L⁴ = 800×4.096 = 3.276.800; Ea·I_tr/(m·L⁴) =
   8,333×10⁷/3,2768×10⁶ = 25,431; sqrt = 5,043; f = 1,5708×5,043
   = **7,92 Hz** — abaixo dos 8 Hz de referência p/ atividade rítmica
   repetitiva (academia) do verificador de vibração v0: **flecha passa
   folgada, vibração é quem manda conferir**. É triagem, não veredito.

## Limites honestos
Elástico ≠ resistente último; não verifica conectores, cisalhamento,
flambagem lateral, fase construtiva, fluência, fissuração, continuidade,
vibração por aceleração/conforto. σ comparado a fy é leitura de quem usa —
o programa não aprova nada. Entradas ≤0/não finitas/booleanas ou Ec≥Ea →
`ValueError`. Alertas de plausibilidade (unidade errada, LN na laje,
flecha >L/100, f>50 Hz) nunca aprovam: mandam conferir.

## Gates
G0 spec · G1 oráculo acima · G2 `rodar_testes.py` verde (só stdlib) ·
G3 revisão/autocrítica em REVISAO.md · G4 aceite do diretor/resp. técnico
