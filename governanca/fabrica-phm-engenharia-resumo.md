# Fábrica PHM — Engenharia v0: 3 produtos de cálculo (resumo)

Frente de Engenharia PHM · diretor Paulo · 25/12/2026 · dados fictícios · pt-BR
Ordem: "PRODUZA ENGENHARIA NÃO BUROCRACIA" — cálculo, oráculo manual, teste.

> ⚠️ **Tudo aqui é análise preliminar/cross-check, conferir com responsável
> técnico.** Nada é laudo, projeto aprovado nem responsabilidade técnica.
> PHM-001: nenhuma ferramenta gratuita dimensiona auditavelmente
> NBR 8800/6118; nosso ganho é análise independente/cross-check.

Padrão de cada produto: `SPEC.md` (hipóteses, fórmulas, oráculo manual
passo a passo) → código Python só-stdlib → `rodar_testes.py` com asserts
contra o oráculo → `REVISAO.md` (autocrítica tentando quebrar).
Local: `~/workspace/your_files/fabrica-phm/{viga-mista,perfil-aco-quantitativo,ligacao-parafusada}/`

## 1. Viga mista v0 — seção transformada elástica (18/18 testes)
Exemplo fictício: perfil Aa=50 cm², d=40 cm, Ia=15.000 cm⁴; laje h=10 cm;
vão 8 m, espaçamento 2,4 m → b_ef=min(2,4; 8/4)=2,0 m (simplificação
declarada); Ea=200 GPa, Ec=20 GPa → n=10; w=25 kN/m; m=800 kg/m.
- b_tr=20 cm; A_c,tr=200 cm²; linha neutra a 40,0 cm da base (na interface)
- **I_tr = 41.666,7 cm⁴** (4,1667×10⁻⁴ m⁴)
- M=200 kN·m → **σ_aço inferior = 192,0 MPa**; σ_conc topo = 4,8 MPa
- **Flecha = 16,0 mm = L/500** (L/350 = 22,9 mm: passa folgada)
- **f natural = 7,92 Hz** — abaixo dos 8 Hz de referência p/ academia
  repetitiva: flecha passa, vibração manda conferir (triagem, não veredito)
Limites: interação total suposta sem verificar conectores; sem fluência,
fase construtiva, fissuração; b_ef simplificada ≠ regra completa NBR 8800.

## 2. Perfil de aço / quantitativo v0 (16/16 testes)
Tabela embutida de 7 perfis I/H fictícios-mas-realistas (W200x26 a W530x92;
massa/Wx derivados de A/Ix/d) — **conferir em catálogo Gerdau/Açominas/
ArcelorMittal antes de uso real**. Flexão elástica σ=M/Wx vs fy/γ
(fy=345 MPa, γ=1,10 declarados) + flecha L/250 e L/350 + quantitativo.
Exemplo fictício: vão 8 m, w_d=28 kN/m, w_s=20 kN/m, W410x60:
- M=224 kN·m; **σ=210,5 MPa** vs 313,6 admissível (utilização 0,671)
- **Flecha=24,7 mm**: passa L/250 (32,0 mm), **não passa L/350 (22,9 mm)**
  → a flecha governa, não a tensão
- Menor perfil p/ flexão+L/350: **W460x74** (flecha 16,0 mm)
- Grelha fictícia 12×8 m: 3×W460x74×8 m + 9×W310x39×6 m =
  **3.883,4 kg**; +10% perda declarada = **4.271,7 kg = 44,5 kg/m²**
Limites: sem flambagem (FLT/FLM/FLA), cisalhamento, torção, fadiga;
γ único simplificado; peso próprio não somado ao w automaticamente.

## 3. Ligação parafusada v0 (15/15 testes)
Modelo simplificado declarado: F_Rd,cis = planos×0,40·fu·A/γ;
F_Rd,esm = 2,4·d·t·fu,chapa/γ; γ=1,35 (hipóteses, não transcrição normativa).
Exemplo fictício: d=19 mm, fu,parafuso=825 MPa, chapa t=9,5 mm,
fu,chapa=400 MPa, 1 plano, Vd=250 kN:
- A=283,5 mm²; **cisalhamento=69,3 kN/parafuso**;
  esmagamento=128,4 kN/parafuso → governa o cisalhamento
- **n=4 parafusos**; capacidade 277,2 kN; utilização 0,902
- Cisalhamento duplo: esmagamento passa a governar (128,4 < 138,6 kN), n=2
Limites: sem excentricidade do grupo, rasgamento/bordas, ruptura em bloco,
seção líquida, atrito/protensão; área bruta supõe rosca fora do plano.

## Revisão (o que a autocrítica achou e corrigiu)
- Ia em m⁴ passava sem alerta na viga mista (laje escondia o erro) →
  checagem de raio de giração adicionada, com teste de regressão.
- Contador de testes contava função importada como teste → corrigido;
  contagens reais: **18 + 16 + 15 = 49 testes, todos verdes**.
- Overflow com vão/diâmetro absurdos escapava cru → `ValueError` de unidades.
- Zeros, negativos, bool, NaN, γ<1, perfil desconhecido, quantidade
  fracionária → `ValueError`; unidade errada plausível → alerta explícito,
  nunca aprovação silenciosa.

## Próximos passos sugeridos (decisão do diretor/resp. técnico)
Conectores da viga mista (cisalhamento horizontal), FLT simplificado,
fase construtiva, tabela de perfis conferida em catálogo, e rodar os 3
em cima de um caso R11 real como cross-check do cálculo oficial.
