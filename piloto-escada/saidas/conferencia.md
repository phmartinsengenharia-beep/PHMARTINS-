# Conferencia independente — piloto escada FICTICIO (revisor != autor)

Conta manual declarada no cabecalho de `conferencia_independente.py` (sem importar `escada.py`).

| verificacao | obtido | esperado manual | resultado |
|---|---|---|---|
| 01_n_espelhos | 17 | 17 | OK |
| 02_espelho_mm | 170.0 | 170.0 | OK |
| 03_piso_mm_blondel | 290.0 | 290.0 | OK |
| 04_blondel_2e_mais_p | 630.0 | 630.0 | OK |
| 05_n_degraus_pisos | 16 | 16 | OK |
| 06_projecao_horizontal_mm | 4640.0 | 4640.0 | OK |
| 07_sobra_vao_mm | 460.0 | 460.0 | OK |
| 08_cabe_no_vao_sem_patamar | True | True | OK |
| 09_angulo_graus | 30.38 | 30.38 | OK |
| 10_diagonal_longarina_mm | 5466.42 | 5466.42 | OK |
| 11_longarina_corte_L1_mm | 5667 | 5667 | OK |
| 12_longarina_qtd | 2 | 2 | OK |
| 13_corrimao_C1_mm | 5767 | 5767 | OK |
| 14_montantes_qtd | 5 | 5 | OK |
| 15_suportes_S1_qtd | 32 | 32 | OK |
| 16_degraus_chapa_qtd | 16 | 16 | OK |
| 17_area_degraus_m2 | 5.104 | 5.104 | OK |
| 18_barras_perfil_U | 2 | 2 | OK |
| 19_barras_tubo | 4 | 4 | OK |
| 20_barras_cantoneira | 2 | 2 | OK |
| 21_barras_total | 8 | 8 | OK |
| 22_nenhuma_peca_maior_que_barra | True | True | OK |
| 23_orcamento_total_zerado_a_cotar | 0.0 | 0.0 | OK |
| 24_todos_precos_zerados | True | True | OK |
| 25_svg_declarado_ficticio_nao_fabricar | True | True | OK |
| 26_liberacao_aguardando_nada_liberado | True | True | OK |

**Resultado binario: APROVADO_MODELO_FICTICIO** — nao libera fabricacao.
