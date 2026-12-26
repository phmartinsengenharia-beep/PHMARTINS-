#!/usr/bin/env python3
"""CONFERENCIA INDEPENDENTE (revisor != autor) - piloto escada ficticio PHM.

Este script NAO importa escada.py. Recomputa por conta manual declarada abaixo
e compara com saidas/resultado.json. Resultado binario: exit 0 = APROVADO no
modelo ficticio; exit 1 = REPROVADO. Aprovar aqui NAO libera fabricacao.
"""
import json, math, os, sys

# ---- CONTA MANUAL DECLARADA (oraculo, feita a mao a partir da entrada ficticia) ----
# H=2890; espelho alvo 170 -> n=2890/170=17 espelhos; e=2890/17=170
# Blondel declarado 2e+p=630 -> p=630-340=290; pisos=17-1=16
# projecao=16*290=4640 <= vao 5100 -> sem patamar; sobra=5100-4640=460
# angulo=atan(170/290)=30,38 graus
# diagonal longarina=sqrt(4640^2+2890^2)=sqrt(21529600+8352100)=sqrt(29881700)=5466,42
# corte longarina=ceil(5466,42)+200 margem=5667; corrimao=ceil(5466,42)+300=5767
# montantes=ceil(4640/1500)+1=4+1=5; suportes=2*16=32; area degraus=16*1,10*0,29=5,104 m2
# barras 6000/kerf3: U: 2x5667 -> 2 barras. Tubo: 3x5767 (3 barras) + 5x1100=5500 (1) -> 4.
# Cantoneira: max/barra=20 (20*290+19*3=5857; 21 pecas=6150>6000) -> 32 pecas = 2 barras. Total 8.
ESPERADO = {"n_espelhos": 17, "espelho_mm": 170.0, "piso_mm": 290.0, "blondel_mm": 630.0,
            "n_degraus": 16, "projecao_mm": 4640.0, "sobra_vao_mm": 460.0, "angulo_graus": 30.38,
            "diagonal_mm": 5466.42, "longarina_corte_mm": 5667, "corrimao_mm": 5767,
            "montantes": 5, "suportes": 32, "area_degraus_m2": 5.104,
            "barras_U": 2, "barras_tubo": 4, "barras_cantoneira": 2, "barras_total": 8,
            "orcamento_total_brl": 0.0}

def main():
    base = os.path.dirname(os.path.abspath(__file__))
    dados = json.load(open(os.path.join(base, "saidas", "resultado.json"), encoding="utf-8"))
    r, pecas, corte, orc = dados["resultado"], dados["lista_corte"], dados["corte_otimo"], dados["orcamento"]
    por_marca = {p["marca"]: p for p in pecas}
    svg_txt = open(os.path.join(base, "saidas", "croqui.svg"), encoding="utf-8").read()
    lib = open(os.path.join(base, "LIBERACAO_AGUARDANDO_ASSINATURA.md"), encoding="utf-8").read()
    checks = []
    def chk(nome, obtido, esperado, tol=0.01):
        ok = abs(float(obtido) - float(esperado)) <= tol
        checks.append({"verificacao": nome, "obtido": obtido, "esperado_manual": esperado,
                       "resultado": "OK" if ok else "FALHA"})
    def chk_bool(nome, cond):
        checks.append({"verificacao": nome, "obtido": bool(cond), "esperado_manual": True,
                       "resultado": "OK" if cond else "FALHA"})
    chk("01_n_espelhos", r["n_espelhos"], ESPERADO["n_espelhos"], 0)
    chk("02_espelho_mm", r["espelho_mm"], ESPERADO["espelho_mm"])
    chk("03_piso_mm_blondel", r["piso_mm"], ESPERADO["piso_mm"])
    chk("04_blondel_2e_mais_p", r["conferencia_blondel_mm"], ESPERADO["blondel_mm"])
    chk("05_n_degraus_pisos", r["n_degraus_pisos"], ESPERADO["n_degraus"], 0)
    chk("06_projecao_horizontal_mm", r["projecao_horizontal_mm"], ESPERADO["projecao_mm"])
    chk("07_sobra_vao_mm", r["sobra_vao_mm"], ESPERADO["sobra_vao_mm"])
    chk_bool("08_cabe_no_vao_sem_patamar", r["cabe_no_vao"] and not r["patamar_necessario"])
    chk("09_angulo_graus", r["angulo_graus"], ESPERADO["angulo_graus"], 0.01)
    chk("10_diagonal_longarina_mm", r["longarinas"][0]["diagonal_bruta_mm"], ESPERADO["diagonal_mm"], 0.02)
    chk("11_longarina_corte_L1_mm", por_marca["L1"]["comprimento_mm"], ESPERADO["longarina_corte_mm"], 0)
    chk("12_longarina_qtd", por_marca["L1"]["quantidade"], 2, 0)
    chk("13_corrimao_C1_mm", por_marca["C1"]["comprimento_mm"], ESPERADO["corrimao_mm"], 0)
    chk("14_montantes_qtd", por_marca["M1"]["quantidade"], ESPERADO["montantes"], 0)
    chk("15_suportes_S1_qtd", por_marca["S1"]["quantidade"], ESPERADO["suportes"], 0)
    chk("16_degraus_chapa_qtd", por_marca["CH-D"]["quantidade"], ESPERADO["n_degraus"], 0)
    chk("17_area_degraus_m2", r["area_degraus_m2"], ESPERADO["area_degraus_m2"], 0.001)
    chk("18_barras_perfil_U", corte["U generico"]["n_barras"], ESPERADO["barras_U"], 0)
    chk("19_barras_tubo", corte["tubo generico"]["n_barras"], ESPERADO["barras_tubo"], 0)
    chk("20_barras_cantoneira", corte["cantoneira generica"]["n_barras"], ESPERADO["barras_cantoneira"], 0)
    chk("21_barras_total", sum(v["n_barras"] for v in corte.values()), ESPERADO["barras_total"], 0)
    chk_bool("22_nenhuma_peca_maior_que_barra",
             all(p["comprimento_mm"] <= 6000 for p in pecas if p["linear"]))
    chk("23_orcamento_total_zerado_a_cotar", orc["total_brl"], ESPERADO["orcamento_total_brl"], 0)
    chk_bool("24_todos_precos_zerados", all(i["preco_unitario_brl"] == 0 for i in orc["itens"]))
    chk_bool("25_svg_declarado_ficticio_nao_fabricar", "FICTICIO" in svg_txt and "NAO FABRICAR" in svg_txt)
    chk_bool("26_liberacao_aguardando_nada_liberado",
             "AGUARDANDO ASSINATURA" in lib and "NADA LIBERADO" in lib and lib.count("PENDENTE") >= 4)
    aprovado = all(c["resultado"] == "OK" for c in checks)
    rel = {"revisor": "conferencia_independente.py (nao importa escada.py; conta manual declarada no cabecalho)",
           "caso": r["caso"], "verificacoes": checks,
           "resultado_binario": "APROVADO_MODELO_FICTICIO" if aprovado else "REPROVADO",
           "ressalva": "Aprovacao vale so para o modelo ficticio. NAO libera fabricacao."}
    json.dump(rel, open(os.path.join(base, "saidas", "conferencia.json"), "w", encoding="utf-8"),
              indent=2, ensure_ascii=False)
    with open(os.path.join(base, "saidas", "conferencia.md"), "w", encoding="utf-8") as f:
        f.write("# Conferencia independente — piloto escada FICTICIO (revisor != autor)\n\n")
        f.write("Conta manual declarada no cabecalho de `conferencia_independente.py` (sem importar `escada.py`).\n\n")
        f.write("| verificacao | obtido | esperado manual | resultado |\n|---|---|---|---|\n")
        for c in checks:
            f.write(f"| {c['verificacao']} | {c['obtido']} | {c['esperado_manual']} | {c['resultado']} |\n")
        f.write(f"\n**Resultado binario: {rel['resultado_binario']}** — nao libera fabricacao.\n")
    print(f"{rel['resultado_binario']} ({sum(c['resultado']=='OK' for c in checks)}/{len(checks)} verificacoes)")
    return 0 if aprovado else 1

if __name__ == "__main__":
    sys.exit(main())
