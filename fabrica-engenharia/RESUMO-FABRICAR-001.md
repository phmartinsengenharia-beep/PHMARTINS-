# Fábrica PHM — lote "deixar de brincadeira e fabricar" (25/12/2026)
Verificação preliminar/cross-check, dados fictícios. Nunca laudo/ART/projeto aprovado.

## Agente PHM v1.1 — 22 ferramentas chamáveis validadas
8 originais + 8 integradas (pórtico, mezanino, escada, terça, base, ligação,
deck, quantitativo) + 6 novas abaixo. Selftest ampliado: 22 casos contra
oráculo + 4 recusas, íntegro; teste API OK. Zip agente-phm-v1.1.zip no Drive.

## Engenharia nova (caso fictício → resultado, oráculo manual, utilização)
- contraventamento_x: painel 6x4, V=100 → N_diag 120,19 kN (=100·7,211/6), util 0,383, KL/r 240≤300.
- trelica_plana: triangular L=8 h=2 P=100 → banzo +100 kN (=PL/4h), diagonais −111,80, resíduo 0.
- muro_arrimo: H=3 B=1,8 φ=30° → Pa 27,0 kN/m, q_max 122/q_min 22 kPa, util 0,625 (deslizamento).
- reservatorio_metalico: D=6 H=4 → V 113,1 m³, T 117,72 kN/m, mínima 5 mm governa, aço ≈6.215 kg, util 0,833.
- plataforma_guarda_corpo: viga L=4 w=10 → M 20 kN·m; montante M 1,2375 kN·m; util geral 0,638.
- ponte_rolante: 2 rodas P=100 a=2 L=10 → M_max 405 kN·m (=P(2L−a)²/8L), c/ impacto 506,25, util momento 0,807 (I=150.000 cm⁴; flecha reprova com I pequeno — declarado).

## Caso integrado galpão 20x40 (caso_integrado_galpao.py, testes OK)
Pórtico util pilar dir 0,902, desloc. lateral 42,3 mm; reações 111+129=240 kN
(=w·L, fecha); terça vão 5 m interação 0,518; contraventamento painel 5x6
V=H=30 → N 46,86 kN util 0,149; base N=129 kN q_max 0,43 MPa; sapata
0,85x0,85 m pressão 178,5 kPa util 0,893 (σ_adm fictício 200, sondagem
obrigatória); quantitativo 19.953,3 kg = 24,94 kg/m², 9 pórticos;
orçamento preço 0 a cotar, total R$ 0,00 declarado.

## Lacunas p/ projeto
Norma completa vigente e combinações, 2ª ordem/estabilidade, FLT/local,
ligações detalhadas, fadiga (ponte rolante), água/drenagem (muro), flambagem
de tanque, sondagem/fundações, executivo + ART do responsável técnico.
