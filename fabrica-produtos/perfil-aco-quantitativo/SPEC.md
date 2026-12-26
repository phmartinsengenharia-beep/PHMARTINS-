# SPEC — Perfil de Aço / Quantitativo v0

Frente de Engenharia PHM · diretor Paulo · 25/12/2026 · dados fictícios · pt-BR

> ⚠️ **Análise preliminar/cross-check, conferir com responsável técnico.**
> Não é laudo, projeto aprovado nem responsabilidade técnica.

## Tabela de perfis (fictícia-mas-realista — CONFERIR em catálogo)
Valores embutidos são plausíveis para perfis I/H comerciais, mas **não são
transcrição de catálogo**: antes de qualquer uso real, conferir d/A/Ix no
catálogo vigente do fabricante (Gerdau, Açominas/ArcelorMittal etc.).
Massa e Wx são derivados no código (consistência interna):
massa = A×0,785 kg/m (ρ=7.850 kg/m³); Wx = 2·Ix/d.

| perfil | d (cm) | A (cm²) | Ix (cm⁴) | massa (kg/m) | Wx (cm³) |
|---|---|---|---|---|---|
| W200x26 | 20,6 | 33,1 | 3.800 | 26,0 | 368,9 |
| W250x32 | 25,7 | 41,3 | 5.700 | 32,4 | 443,6 |
| W310x39 | 31,0 | 49,7 | 8.500 | 39,0 | 548,4 |
| W360x51 | 35,5 | 64,9 | 14.100 | 50,9 | 794,4 |
| W410x60 | 40,6 | 76,4 | 21.600 | 60,0 | 1.064,0 |
| W460x74 | 45,9 | 94,3 | 33.400 | 74,0 | 1.455,3 |
| W530x92 | 52,5 | 117,7 | 55.200 | 92,4 | 2.102,9 |

## Hipóteses declaradas
- Viga biapoiada, carga uniforme. **w de cálculo** (flexão) e **w de serviço**
  (flecha) são entradas separadas e explícitas — sem coeficiente escondido;
  ambas devem incluir peso próprio estimado por quem usa.
- Flexão **elástica simplificada**: σ = M/Wx, M = w_d·L²/8, comparada a
  fy/γ com fy=345 MPa e γ=1,10 **declarados** (γ é simplificação única,
  não o conjunto de coeficientes da NBR 8800).
- Flecha δ = 5·w_s·L⁴/(384·E·Ix), E=200 GPa, comparada a L/250 e L/350
  (referências usuais de piso; o limite aplicável é decisão do projeto).
- Quantitativo: Σ massa×qtd×comprimento, mais perda % **declarada**
  (cortes/ligações/solda — hipótese, não norma); kg/m² se área informada.
- **Fora**: flambagem lateral com torção (FLT), flambagem local (FLM/FLA),
  cisalhamento, torção, fadiga, ação composta com laje (ver viga-mista),
  ligações (ver ligacao-parafusada), vibração (ver vibracao-piso).
  σ elástica passando **não** significa viga aprovada.

## Oráculo manual (exemplo principal fictício — conferido ao dígito)
Vão L=8 m, w_d=28 kN/m, w_s=20 kN/m, fy=345 MPa, γ=1,10. Perfil W410x60.

1. M = 28×8²/8 = **224 kN·m** = 22.400 kN·cm.
2. Wx = 2×21.600/40,6 = **1.064,0 cm³**.
3. σ = 22.400/1.064,0 = 21,05 kN/cm² = **210,5 MPa**.
   σ_adm = 345/1,10 = **313,6 MPa** → utilização **0,671** (passa folgado).
4. Flecha: E·Ix = 200×10⁹ × 21.600×10⁻⁸ = 4,32×10⁷ N·m².
   δ = 5×20.000×8⁴/(384×4,32×10⁷) = 4,096×10⁸/1,659×10¹⁰ = **24,7 mm**.
   L/250 = 32,0 mm (**passa**); L/350 = 22,9 mm (**não passa**).
   → **A flecha governa, não a tensão** — lição clássica de piso de academia.
5. Recomendação (menor massa com flexão + L/350): **W460x74**
   (δ = 5×20.000×4.096/(384×200×10⁹×33.400×10⁻⁸) = **16,0 mm**; σ≈154 MPa).
   O W360x51 nem L/250 passa (δ=37,8 mm) apesar de σ≈282 MPa < 313,6.
6. Quantitativo da grelha fictícia (planta 12×8 m = 96 m²):
   principais 3× W460x74×8 m: 74,03×24 = **1.776,6 kg**;
   secundárias 9× W310x39×6 m: 39,01×54 = **2.106,8 kg**;
   total **3.883,4 kg**; +10% perda declarada = **4.271,7 kg**
   = **44,5 kg/m²** de piso (só vigas da grelha; sem pilares/ligações
   além da perda %, sem laje/armadura).

## Limites honestos
Tabela a conferir em catálogo; γ único simplificado; sem flambagem nem
cisalhamento — perfil "recomendado" é candidato a cross-check, não escolha
de projeto. `recomendar` retorna `None` se nada passa (não força).
Entradas inválidas (≤0, bool, NaN, γ<1, perfil desconhecido, qtd não
inteira) → `ValueError`. Alertas: w_s>w_d, vão/altura>30, flecha>L/100.

## Gates
G0 spec · G1 oráculo acima · G2 `rodar_testes.py` verde (só stdlib) ·
G3 revisão/autocrítica em REVISAO.md · G4 aceite do diretor/resp. técnico
