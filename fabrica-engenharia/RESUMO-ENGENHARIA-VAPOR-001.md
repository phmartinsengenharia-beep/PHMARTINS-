# Fábrica de Engenharia PHM — lote a todo vapor 001 (25/12/2026)
Verificação preliminar/cross-check apenas. Nunca laudo, projeto aprovado ou responsabilidade técnica. Casos fictícios, simplificações declaradas em cada .py. Testes reexecutados: 33+35+51+28+24 verificações + solda/base oráculos OK.

| Módulo | Caso fictício | Resultado | Utilização |
|---|---|---|---|
| viga_mista_v2.py | W310+laje12, vão8m, η=0,75, φ=2 | M_Rd parcial 351,2 kN·m; flecha longa 16,98 mm; 28 studs Ø19 | flexão 0,569; FLT 0,349; FLM 0,324; flecha 0,743 |
| pilar_v1.py | soldado fictício, N=750 kN, Mx=110, My=15 | Q=0,930; Nc_Rd=1793 kN | interação 0,875 |
| portico_galpao.py | galpão 20×6 m, w=12 kN/m, H=30 kN | M viga −159,6/+350,4/−339,6 kN·m; equilíbrio resíduo ~0 | pilar direito 0,902 (alerta) |
| mezanino_r11.py | 12×8 m academia/escritório | f1=8,56 Hz; 5.426,4 kg; 56,53 kg/m²; orçamento R$ 0 a cotar | escritório atende; academia NÃO (vibração governa) |
| escada_metalica.py | desnível 3,15 m, largura 1,20 m | 18×17,5 cm, piso 28 cm, f1=7,12 Hz | máx 0,924 (flecha) |
| terca_cobertura.py | vão 6 m, incl. 15°, 1 tirante Ø12 | interação oblíqua; sem tirante reprova 1,284 | 0,746 |
| solda_filete.py | perna 6 mm E70, F=180 kN | Rd=9,145 kN/cm; L nec. 19,68 cm | 0,820 |
| base_pilar.py | placa 50×60, N=600 kN, M=180 kN·m | q_max=11,82 MPa; T=54,5 kN/chumbador; t≈27,5 mm | concreto 0,779; chumbador 0,781 |

Falta pra projeto (resumo): formulação normativa completa vigente NBR 8800/6118/6120/6123/8681, 2ª ordem/estabilidade, FLT completa, ligações detalhadas, dinâmica de piso completa, fundações/sondagem, executivo + ART do responsável técnico.
