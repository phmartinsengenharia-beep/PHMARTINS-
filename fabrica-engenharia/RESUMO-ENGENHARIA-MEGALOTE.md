# Engenharia PHM — megalote 25/12/2026 (números e oráculos, sem burocracia)

Verificação preliminar/cross-check apenas. Nada aqui é laudo, projeto aprovado ou responsabilidade técnica.
Casos fictícios; simplificações declaradas no cabeçalho de cada .py. Testes: `python3 rodar_testes.py` → 39 verificações OK.

| Módulo | Caso fictício | Resultado | Oráculo manual | Utilização |
|---|---|---|---|---|
| viga_mista_v1.py | W310x38,7 + laje 12cm, vão 8m, w=25kN/m | M_Rd 402,5 kN·m; I_comp 33.168 cm⁴; flecha composta 14,47mm (serviço 18kN/m) vs L/350=22,86; 37 studs Ø19; V_Rd 390,9kN | T=1714,7kN, z=25,82cm; Ec=30.672MPa, n=6,52; Qn=117,7kN | flexão 0,497; cisalhamento 0,256 |
| pilar_aco.py | A=49,7cm², r=4cm, KL=4m, N=600kN | Nc,Rd 750,0 kN (χ=0,481, λ0=1,322) | Ne=981kN; χ=0,658^1,748 | 0,800 |
| ligacao_chapa_extremidade.py | M=200kN·m, z=0,28m, 6×M20 A325 tração | Ft,Rd 144,0 kN/parafuso | T=714,3kN; Ft,Sd=119,0 | tração 0,827; interação 0,71 (4 parafusos: 1,24 reprova) |
| laje_steel_deck.py | h=12cm, As=8cm²/m, w=8kN/m² | M_Rd 15,3 kN·m/m; vão governante 3,0m (L/h=25) | T=224kN/m, a=0,88cm; L_res=3,91m | serviço governa |
| quantitativo_galpao.py | 20×40m, pórticos 5m, h=6/8m | 19.953 kg total; 24,94 kg/m² | pilares 4.860 + vigas 6.976 + terças 3.840 + travessas 1.920, ×1,05×1,08 | item p/ calculadora, preço 0 (diretor preenche) |
| corte_otimo.py | 7 peças somando 32,1m | 3 barras 12m, perda 3,879m, 89,2% | 36−32,1−kerf 0,021 | heurística, não ótimo global |
| vento_galpao.py | V0=40, S2=0,9 | q=0,794 kN/m²; parede 133,5kN; cobertura −444,9kN | Vk=36; q=0,613·36² | Cp genéricos declarados |
| sapata_isolada.py | N=750kN, σ_adm=200kPa fictício | B=1,95m; pressão 197,2kPa; h=0,50m; As≈6,56cm² | A=3,75m²; M=115,5kN·m | pressão 0,986 |

## O que falta pra virar ferramenta de projeto (por módulo)
- Viga mista: FLT/FLM/FLA, interação parcial, fluência/retração, armadura da laje, fadiga, vibração acoplada.
- Pilar: flambagem local (Q), flexo-compressão, eixos combinados, imperfeições de pórtico (2ª ordem).
- Ligação: efeito alavanca, chapa, solda, alma/mesa do pilar, enrijecedores.
- Deck: tabela do fabricante, fase construtiva, cisalhamento longitudinal, fissuração.
- Galpão/quantitativo: análise estrutural do pórtico, ligações reais, lista de fabricação.
- Corte: ótimo global/estoque de retalhos, múltiplos perfis.
- Vento: coeficientes NBR 6123 completos por geometria, pressão interna, combinações.
- Sapata: sondagem real, punção, recalque, momento, armadura detalhada.
