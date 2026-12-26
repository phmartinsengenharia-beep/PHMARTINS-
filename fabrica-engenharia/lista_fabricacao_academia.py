"""Lista de fabricacao PRELIMINAR - Academia opcao B otimizada (steel deck).

PRELIMINAR DECLARADO: NUNCA lista liberada para fabricacao, laudo ou ART.
Sem geometria real, sem tabela de fabricante, sem sondagem. Caso hipotetico
na ordem da Academia (667,95 m2), hipoteses declaradas abaixo.

Fontes locais lidas antes de calcular:
- RESUMO-OTIMIZACAO-PERFIS-OPCAO-B.md / otimizacao_perfis_opcao_b.py
  (otimo generico W200x22,2-gen bf165 tf6 tw4,5; total relatado 14.832 kg
  = 22,21 kg/m2; quantitativo: 9 linhas x 30,5 m de secundarias +
  7 transversais x 21,9 m x 22,5 kg/m + aco do deck As=8 cm2/m, +8%
  ligacoes declarado; sem pilares, sem perda de corte, studs fora do peso)
- RESUMO-ACADEMIA-STEEL-DECK.md / caso_academia_steel_deck.py
  (planta hipotetica 21,9 x 30,5 m; vao verificado da secundaria 4,575 m;
  espacamento entre secundarias 2,7375 m = 21,9/8; 16 studs/viga no otimo)
- corte_otimo.py (heuristica best-fit decreasing, kerf declarado 3 mm)
- quantitativo_galpao.py (convencao da fabrica: estimativa preliminar,
  preco 0 = a cotar, nada inventado)

HIPOTESE DE SEGMENTACAO (declarada, nao e geometria de obra):
peca secundaria = vao verificado 4,575 m; peca transversal = espacamento
entre secundarias 2,7375 m. As quantidades saem do comprimento total do
quantitativo (274,5/4,575 = 60; 153,3/2,7375 = 56), preservando kg e
kg/m2 relatados. DIVERGENCIA GEOMETRICA DA FONTE, declarada e nao
corrigida em silencio: 30,5/4,575 = 6,667 vaos por linha (nao inteiro);
com 7 transversais o vao montavel seria 30,5/6 = 5,083 m (+11,1% sobre o
verificado); para vao <= 4,575 m seriam 8 transversais (vao 4,357 m) e o
total subiria para 15.364 kg = 23,00 kg/m2. Logo esta lista e por
EQUIVALENCIA DE COMPRIMENTO do quantitativo, nao layout montavel: layout,
apoios/pilares, emendas e ligacoes precisam ser definidos e reverificados
pelo responsavel antes de qualquer fabricacao.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import corte_otimo

AVISO = ("PRELIMINAR - nao liberado para fabricacao, nao e laudo/ART/projeto. "
         "Sem geometria real/tabela de fabricante/sondagem.")

# --- Dados da fonte (nao inventados) ---
LARGURA_M, COMPRIMENTO_M = 21.9, 30.5
AREA_M2 = LARGURA_M * COMPRIMENTO_M                    # 667,95 m2
N_LINHAS_SEC, N_TRANSVERSAIS = 9, 7
VAO_SEC_VERIFICADO_M = 4.575
ESPACAMENTO_SEC_M = LARGURA_M / 8                      # 2,7375 m
# Otimo generico: d=20 cm, bf=16,5 cm, tf=6 mm, tw=4,5 mm (3 retangulos)
A_SEC_CM2 = 2 * 16.5 * 0.6 + (20.0 - 2 * 0.6) * 0.45   # 28,26 cm2
MASSA_SEC_KG_M = A_SEC_CM2 * 0.785                     # 22,1841 (designacao 22,2)
MASSA_TRANSV_KG_M = 22.5                               # W200x22,5, geometria nao informada
AS_DECK_CM2_M = 8.0
PCT_LIGACOES = 8.0
STUDS_POR_PECA_SEC = 16                                # otimo B, por viga/vao
KERF_M = 0.003
BARRAS_M = (12.0, 6.0)


def lista_pecas():
    """Marcas preliminares por equivalencia de comprimento (ver docstring)."""
    comp_sec_total = N_LINHAS_SEC * COMPRIMENTO_M      # 274,5 m
    comp_transv_total = N_TRANSVERSAIS * LARGURA_M     # 153,3 m
    qtd_sec = round(comp_sec_total / VAO_SEC_VERIFICADO_M)   # 60
    qtd_transv = round(comp_transv_total / ESPACAMENTO_SEC_M)  # 56
    kg_deck = AS_DECK_CM2_M * 1e-4 * 7850 * AREA_M2
    pecas = [
        {"marca": "VS-01", "descricao": "Viga secundaria mista (vao verificado)",
         "perfil": "W200x22,2-gen bf165 tf6 tw4,5 (generico, nao comercial)",
         "comprimento_m": VAO_SEC_VERIFICADO_M, "quantidade": qtd_sec,
         "massa_kg_m": MASSA_SEC_KG_M},
        {"marca": "VT-01", "descricao": "Viga transversal (trecho entre secundarias)",
         "perfil": "W200x22,5 (geometria nao informada na fonte)",
         "comprimento_m": ESPACAMENTO_SEC_M, "quantidade": qtd_transv,
         "massa_kg_m": MASSA_TRANSV_KG_M},
    ]
    for p in pecas:
        p["peso_unitario_kg"] = p["comprimento_m"] * p["massa_kg_m"]
        p["peso_total_kg"] = p["peso_unitario_kg"] * p["quantidade"]
        p["comprimento_total_m"] = p["comprimento_m"] * p["quantidade"]
    conjuntos = [
        {"marca": "DECK-01", "descricao": "Aco do steel deck (conjunto, sem pecas)",
         "perfil": "deck h=15 cm, As=8 cm2/m (tabela do fabricante pendente)",
         "comprimento_m": None, "quantidade": 1, "area_m2": AREA_M2,
         "peso_unitario_kg": kg_deck, "peso_total_kg": kg_deck},
    ]
    subtotal = sum(p["peso_total_kg"] for p in pecas) + kg_deck
    ligacoes = subtotal * PCT_LIGACOES / 100.0
    conjuntos.append(
        {"marca": "LIG-01", "descricao": "Ligacoes (verba declarada +8%, sem pecas)",
         "perfil": "chapas/parafusos/soldas a detalhar", "comprimento_m": None,
         "quantidade": 1, "peso_unitario_kg": ligacoes, "peso_total_kg": ligacoes})
    acessorios = [
        {"marca": "ST-01", "descricao": "Stud D19 (16/peca secundaria; fora do peso, como na fonte)",
         "perfil": "stud O19", "comprimento_m": None,
         "quantidade": qtd_sec * STUDS_POR_PECA_SEC, "peso_total_kg": 0.0},
    ]
    total = subtotal + ligacoes
    return {"pecas": pecas, "conjuntos": conjuntos, "acessorios": acessorios,
            "subtotal_kg": subtotal, "ligacoes_kg": ligacoes,
            "total_kg": total, "kg_m2": total / AREA_M2}


def _max_pecas_por_barra(comp_peca_m, barra_m, kerf_m=KERF_M):
    n = 0
    while (n + 1) * comp_peca_m + (n + 1) * kerf_m <= barra_m + 1e-9:
        n += 1
    return n


def plano_corte(peca, barras_m=BARRAS_M):
    """Corte por perfil (perfis distintos nao se misturam na mesma barra).

    Pecas uniformes: o otimo e provado por limite inferior - no maximo
    k pecas/barra => pelo menos ceil(qtd/k) barras; o plano atinge esse
    numero. Conferido contra a heuristica de corte_otimo.py.
    Criterio de escolha entre 12 m e 6 m: menor comprimento comprado;
    empate -> menos barras (menos manuseio/emendas potenciais).
    """
    comp, qtd = peca["comprimento_m"], peca["quantidade"]
    opcoes = []
    for barra in barras_m:
        k = _max_pecas_por_barra(comp, barra)
        if k == 0:
            continue
        n_barras = math.ceil(qtd / k)
        comprado_m = n_barras * barra
        pecas_m = comp * qtd
        kerf_total_m = KERF_M * qtd
        sobra_m = comprado_m - pecas_m - kerf_total_m
        heur = corte_otimo.cortar([comp] * qtd, barras_m=(barra,), kerf_m=KERF_M)
        opcoes.append({
            "marca": peca["marca"], "barra_m": barra, "pecas_por_barra_max": k,
            "n_barras": n_barras, "limite_inferior_barras": n_barras,
            "comprado_m": comprado_m, "pecas_m": pecas_m,
            "kerf_m": kerf_total_m, "sobra_m": sobra_m,
            "sobra_por_barra_m": sobra_m / n_barras,
            "aproveitamento_pct": 100.0 * pecas_m / comprado_m,
            "perda_pct": 100.0 * (comprado_m - pecas_m) / comprado_m,
            "comprado_kg": comprado_m * peca["massa_kg_m"],
            "sobra_kerf_kg": (comprado_m - pecas_m) * peca["massa_kg_m"],
            "n_barras_heuristica_corte_otimo": heur["n_barras"],
        })
    if not opcoes:
        raise ValueError("Nenhuma barra comercial comporta a peca")
    escolhido = min(opcoes, key=lambda o: (o["comprado_m"], o["n_barras"]))
    return {"opcoes": opcoes, "escolhido": escolhido}


def sensibilidades():
    """Reconciliacoes possiveis da divergencia - NENHUMA adotada na lista."""
    lista = lista_pecas()
    kg_sec = lista["pecas"][0]["peso_total_kg"]
    kg_deck = lista["conjuntos"][0]["peso_total_kg"]
    # (a) 8 transversais: vao 30,5/7=4,357 m <= verificado; total sobe.
    total_8 = (kg_sec + 8 * LARGURA_M * MASSA_TRANSV_KG_M + kg_deck) * 1.08
    # (b) 7 transversais montavel: vao 30,5/6=5,083 m > verificado (reverificar).
    vao_7 = COMPRIMENTO_M / (N_TRANSVERSAIS - 1)
    # (c) massa nominal 22,2 em vez da exata 22,1841.
    total_nominal = (9 * 30.5 * 22.2 + 7 * 21.9 * 22.5 + kg_deck) * 1.08
    # (d) SE o responsavel confirmasse o MESMO perfil comercial p/ VS e VT
    # (geometria da VT nao informada - nao adotado), corte misto em 12 m:
    # programacao dinamica exata sobre os padroes viaveis (a VS, b VT).
    padroes = [(a, b) for a in range(3) for b in range(5)
               if (a or b) and a * VAO_SEC_VERIFICADO_M + b * ESPACAMENTO_SEC_M
               + (a + b) * KERF_M <= 12.0 + 1e-9]
    INF = float("inf")
    dp = [[INF] * 57 for _ in range(61)]
    dp[0][0] = 0
    for a in range(61):
        for b in range(57):
            if dp[a][b] == INF:
                continue
            for pa, pb in padroes:
                na, nb = min(60, a + pa), min(56, b + pb)
                dp[na][nb] = min(dp[na][nb], dp[a][b] + 1)
    return {
        "vao_montavel_7_transversais_m": vao_7,
        "excesso_vao_pct": 100.0 * (vao_7 / VAO_SEC_VERIFICADO_M - 1),
        "total_8_transversais_kg": total_8,
        "kg_m2_8_transversais": total_8 / AREA_M2,
        "total_massa_nominal_22_2_kg": total_nominal,
        "barras_12m_corte_misto_se_perfil_unico": dp[60][56],
        "padrao_misto_exemplo": "28x(2 VS+1 VT) + 4x(1 VS+2 VT) + 5x(4 VT) = 37 barras",
    }


def rodar():
    lista = lista_pecas()
    planos = [plano_corte(p) for p in lista["pecas"]]
    esc = [pl["escolhido"] for pl in planos]
    compra_perfis_kg = sum(e["comprado_kg"] for e in esc)
    # Equivalente de compra preliminar: perfis comprados (com sobra de corte)
    # + aco do deck (sem perda/overlap, pendente) + verba de ligacoes da fonte.
    compra_equiv_kg = (compra_perfis_kg + lista["conjuntos"][0]["peso_total_kg"]
                       + lista["ligacoes_kg"])
    return {"aviso": AVISO, "area_m2": AREA_M2, "lista": lista, "planos": planos,
            "barras_escolhidas_total": sum(e["n_barras"] for e in esc),
            "comprado_perfis_m": sum(e["comprado_m"] for e in esc),
            "pecas_perfis_m": sum(e["pecas_m"] for e in esc),
            "sobra_total_m": sum(e["sobra_m"] for e in esc),
            "kerf_total_m": sum(e["kerf_m"] for e in esc),
            "aproveitamento_perfis_pct":
                100.0 * sum(e["pecas_m"] for e in esc) / sum(e["comprado_m"] for e in esc),
            "compra_perfis_kg": compra_perfis_kg,
            "compra_equivalente_kg": compra_equiv_kg,
            "compra_equivalente_kg_m2": compra_equiv_kg / AREA_M2,
            "sensibilidades": sensibilidades(),
            "orcamento": "a cotar: kg x R$ 0,00 = R$ 0,00 (nada inventado)"}


def testes():
    """Oraculo manual (contas a mao nos comentarios)."""
    n = [0]

    def conf(nome, obtido, esperado, tol=1e-6):
        assert abs(obtido - esperado) <= tol, f"{nome}: {obtido} != {esperado}"
        n[0] += 1

    r = rodar()
    vs, vt = r["lista"]["pecas"]
    # Area 21,9x30,5=667,95; A=2*16,5*0,6+18,8*0,45=19,8+8,46=28,26;
    # massa=28,26*0,785=22,1841 kg/m.
    conf("area", AREA_M2, 667.95)
    conf("A sec", A_SEC_CM2, 28.26)
    conf("massa sec", MASSA_SEC_KG_M, 22.1841)
    # Comprimentos do quantitativo: 9x30,5=274,5 m; 7x21,9=153,3 m.
    conf("comp total VS", vs["comprimento_total_m"], 274.5)
    conf("comp total VT", vt["comprimento_total_m"], 153.3)
    # Pecas: 274,5/4,575=60; 153,3/2,7375=56.
    conf("qtd VS", vs["quantidade"], 60)
    conf("qtd VT", vt["quantidade"], 56)
    # Peso unitario VS=4,575*22,1841=101,4923 kg; VT=2,7375*22,5=61,5938 kg.
    conf("unit VS", vs["peso_unitario_kg"], 101.4923, 1e-3)
    conf("unit VT", vt["peso_unitario_kg"], 61.5938, 1e-3)
    # Totais: VS=274,5*22,1841=6.089,54; VT=153,3*22,5=3.449,25;
    # deck=8e-4*7850*667,95=4.194,73; subtotal=13.733,51; +8%=1.098,68;
    # total=14.832,19 kg; /667,95=22,2055 -> 22,21 kg/m2 (relatado confere).
    conf("kg VS", vs["peso_total_kg"], 6089.54, 0.01)
    conf("kg VT", vt["peso_total_kg"], 3449.25)
    conf("kg deck", r["lista"]["conjuntos"][0]["peso_total_kg"], 4194.73, 0.01)
    conf("subtotal", r["lista"]["subtotal_kg"], 13733.51, 0.01)
    conf("ligacoes 8%", r["lista"]["ligacoes_kg"], 1098.68, 0.01)
    conf("total kg", r["lista"]["total_kg"], 14832.19, 0.01)
    conf("kg/m2", r["lista"]["kg_m2"], 22.2055, 1e-3)
    assert round(r["lista"]["kg_m2"], 2) == 22.21
    n[0] += 1
    # Studs: 60 pecas x 16 = 960 (fora do peso, como na fonte).
    conf("studs", r["lista"]["acessorios"][0]["quantidade"], 960)
    # Corte VS 12 m: max 2/barra (3x4,575=13,725>12) -> >=30 barras, atinge 30.
    # Comprado 360 m; pecas 274,5; kerf 60x0,003=0,18; sobra 85,32 m;
    # aproveitamento 274,5/360=76,25%.
    esc_vs = r["planos"][0]["escolhido"]
    conf("VS barra escolhida", esc_vs["barra_m"], 12.0)
    conf("VS barras", esc_vs["n_barras"], 30)
    conf("VS comprado m", esc_vs["comprado_m"], 360.0)
    conf("VS sobra m", esc_vs["sobra_m"], 85.32, 1e-9)
    conf("VS aproveitamento %", esc_vs["aproveitamento_pct"], 76.25)
    # Corte VT 12 m: max 4/barra (5x2,7375=13,6875>12) -> >=14 barras, atinge 14.
    # Comprado 168 m; pecas 153,3; kerf 0,168; sobra 14,532 m; aprov. 91,25%.
    esc_vt = r["planos"][1]["escolhido"]
    conf("VT barras", esc_vt["n_barras"], 14)
    conf("VT sobra m", esc_vt["sobra_m"], 14.532, 1e-9)
    conf("VT aproveitamento %", esc_vt["aproveitamento_pct"], 91.25)
    # Barras de 6 m: mesmo comprimento comprado (VS 60x6=360; VT 28x6=168),
    # mais barras -> 12 m vence no desempate declarado.
    for plano in r["planos"]:
        o6 = [o for o in plano["opcoes"] if o["barra_m"] == 6.0][0]
        conf(f"{plano['escolhido']['marca']} 6m mesmo comprado",
             o6["comprado_m"], plano["escolhido"]["comprado_m"])
        assert o6["n_barras"] > plano["escolhido"]["n_barras"]
        n[0] += 1
    # Heuristica da fabrica (corte_otimo) concorda com o otimo provado.
    for plano in r["planos"]:
        for o in plano["opcoes"]:
            conf("heuristica = otimo", o["n_barras_heuristica_corte_otimo"],
                 o["n_barras"])
    # Balanco de massa/comprimento: comprado = pecas + kerf + sobra.
    conf("balanco m", r["comprado_perfis_m"],
         r["pecas_perfis_m"] + r["kerf_total_m"] + r["sobra_total_m"], 1e-9)
    conf("barras total", r["barras_escolhidas_total"], 44)
    conf("aproveitamento perfis %", r["aproveitamento_perfis_pct"],
         100.0 * 427.8 / 528.0, 1e-9)
    # Compra perfis: 360x22,1841 + 168x22,5 = 7.986,28+3.780 = 11.766,28 kg.
    conf("compra perfis kg", r["compra_perfis_kg"], 11766.28, 0.01)
    # Equivalente de compra: 11.766,28+4.194,73+1.098,68 = 17.059,68 kg
    # = 25,54 kg/m2 (distinto do peso liquido 22,21; sobra pode ser estoque).
    conf("compra equiv kg", r["compra_equivalente_kg"], 17059.68, 0.01)
    conf("compra equiv kg/m2", r["compra_equivalente_kg_m2"], 25.54, 0.01)
    # Divergencia: 30,5/4,575=6,667 nao inteiro; vao c/ 7 transversais
    # 30,5/6=5,0833 m (+11,11%); c/ 8 transversais total 15.364,36 kg
    # = 23,00 kg/m2; massa nominal 22,2 -> 14.836,91 kg (+4,71 kg).
    assert abs(30.5 / 4.575 - round(30.5 / 4.575)) > 0.1
    n[0] += 1
    s = r["sensibilidades"]
    conf("vao 7 transversais", s["vao_montavel_7_transversais_m"], 5.08333, 1e-4)
    conf("excesso vao %", s["excesso_vao_pct"], 11.11, 0.01)
    conf("total 8 transversais", s["total_8_transversais_kg"], 15364.36, 0.01)
    conf("kg/m2 8 transversais", s["kg_m2_8_transversais"], 23.00, 0.01)
    conf("total nominal 22,2", s["total_massa_nominal_22_2_kg"], 14836.91, 0.01)
    # Corte misto hipotetico (perfil unico NAO adotado): otimo exato DP = 37
    # barras; padrao manual 28x(2+1)+4x(1+2)+5x(0+4): VS=56+4=60, VT=28+8+20=56.
    conf("corte misto hipotetico barras",
         s["barras_12m_corte_misto_se_perfil_unico"], 37)
    assert 28 * 2 + 4 * 1 == 60 and 28 * 1 + 4 * 2 + 5 * 4 == 56
    n[0] += 1
    print(f"testes OK: {n[0]} verificacoes contra oraculo manual")
    return n[0]


if __name__ == "__main__":
    import sys as _sys
    if "--testes" in _sys.argv:
        testes()
    else:
        r = rodar()
        print(r["aviso"])
        print(f"area hipotetica {r['area_m2']:.2f} m2 | opcao B otimizada")
        for p in r["lista"]["pecas"] + r["lista"]["conjuntos"]:
            comp = f"{p['comprimento_m']:.4f} m" if p["comprimento_m"] else "conjunto"
            print(f"{p['marca']} | {p['perfil']} | {comp} | qtd {p['quantidade']} | "
                  f"unit {p['peso_unitario_kg']:.2f} kg | total {p['peso_total_kg']:.2f} kg")
        for a in r["lista"]["acessorios"]:
            print(f"{a['marca']} | {a['descricao']} | qtd {a['quantidade']} | peso fora do total")
        print(f"TOTAL LIQUIDO {r['lista']['total_kg']:.2f} kg = "
              f"{r['lista']['kg_m2']:.4f} kg/m2 (relatado 14.832 kg / 22,21 kg/m2: confere)")
        for plano in r["planos"]:
            for o in plano["opcoes"]:
                print(f"corte {o['marca']} barra {o['barra_m']:.0f} m: {o['n_barras']} barras "
                      f"(max {o['pecas_por_barra_max']}/barra, otimo provado), comprado "
                      f"{o['comprado_m']:.1f} m, sobra {o['sobra_m']:.3f} m, kerf {o['kerf_m']:.3f} m, "
                      f"aproveitamento {o['aproveitamento_pct']:.2f}%")
        print(f"ESCOLHIDO 12 m: {r['barras_escolhidas_total']} barras, comprado "
              f"{r['comprado_perfis_m']:.1f} m, pecas {r['pecas_perfis_m']:.1f} m, sobra "
              f"{r['sobra_total_m']:.3f} m, aproveitamento {r['aproveitamento_perfis_pct']:.2f}%")
        print(f"compra perfis {r['compra_perfis_kg']:.2f} kg; equivalente de compra "
              f"{r['compra_equivalente_kg']:.2f} kg = {r['compra_equivalente_kg_m2']:.2f} kg/m2 "
              f"(deck sem perda/overlap; sobra pode virar estoque)")
        s = r["sensibilidades"]
        print(f"DIVERGENCIA: vao montavel c/ 7 transversais {s['vao_montavel_7_transversais_m']:.4f} m "
              f"(+{s['excesso_vao_pct']:.2f}% vs verificado 4,575 m); c/ 8 transversais "
              f"{s['total_8_transversais_kg']:.2f} kg = {s['kg_m2_8_transversais']:.2f} kg/m2")
        print(f"sensibilidade nao adotada: perfil unico VS=VT cortaria em "
              f"{s['barras_12m_corte_misto_se_perfil_unico']} barras de 12 m (vs 44 separados)")
        print(r["orcamento"])
        print(r["aviso"])
