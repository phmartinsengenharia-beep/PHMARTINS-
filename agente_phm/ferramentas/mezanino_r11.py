"""Mezanino R11 — caso integrado FICTÍCIO: grelha de vigas, vibração, quantitativo e orçamento.

FÁBRICA DE ENGENHARIA PHM — VERIFICAÇÃO PRELIMINAR / CROSS-CHECK.
NÃO é laudo, NÃO é projeto aprovado e NÃO assume responsabilidade técnica.
Todos os dados (geometria, perfis, cargas, limites) são FICTÍCIOS/declarados
para exercitar o fluxo integrado do R11. Só biblioteca padrão (stdlib).
Preço de orçamento = 0 de propósito: nada é inventado; cotar é etapa humana.

Caso fictício declarado
-----------------------
- Planta 12,0 m x 8,0 m = 96 m2, pé-direito do mezanino 3,2 m.
- Vigas PRINCIPAIS: vão 8,0 m, espaçamento 4,0 m -> 4 vigas (x = 0, 4, 8, 12).
  Perfil fictício: 80 kg/m, Ix = 90.000 cm4, Wx = 3.400 cm3.
- Vigas SECUNDÁRIAS: vão 4,0 m entre principais, espaçamento 1,6 m ->
  6 linhas (y = 0; 1,6; ...; 8,0) x 3 trechos = 72 m no total.
  Perfil fictício: 22 kg/m, Ix = 8.000 cm4, Wx = 600 cm3.
- Pilares fictícios: 8 (extremidades das principais) x 3,2 m x 40 kg/m.
- Acréscimo declarado de 5% para ligações/chapas (estimativa de quantitativo,
  NÃO substitui detalhamento).
- Cargas fictícias de cenário (NÃO são valores normativos): permanente
  g = 3,5 kN/m2; variável escritório q = 2,0 kN/m2; variável academia
  q = 5,0 kN/m2. Combinação simplificada declarada: 1,4*(g+q).
- Massa permanente para vibração: 350 kg/m2 (laje+acabamento fictícios)
  + massa do próprio perfil, na largura tributária.
- Limites de frequência DECLARADOS para triagem (não são norma):
  escritório f >= 8 Hz; academia f >= 10 Hz. Frequência sozinha NÃO aprova
  piso de academia: atividade rítmica exige análise de aceleração/resposta
  dinâmica, que este módulo não faz.

Simplificações declaradas
-------------------------
- Vigas biapoiadas isoladas por largura tributária (sem ação composta
  aço-concreto, sem continuidade, sem redistribuição da grelha, sem torção).
- M_Rd simplificado = Wx*fy/1,10 (flexão pura; sem flambagem lateral com
  torção, flambagem local, cisalhamento ou interação — não é NBR 8800).
- Vibração: 1º modo de viga biapoiada, f1 = pi/(2 L2) * sqrt(EI/m'),
  m' = massa por metro (permanente tributária + perfil). Sem amortecimento,
  sem massa de ocupantes/equipamentos, sem modo da grelha inteira.
- Flecha de serviço com g+q integral (sem coeficientes de combinação de
  serviço), limite declarado L/350.
- Quantitativo só da estrutura de aço declarada acima: sem laje, armadura,
  forma, escada, guarda-corpo, proteção contra incêndio/corrosão, fundações.
"""
import math
import sys

AVISO = ("Verificação preliminar/cross-check com dados fictícios. "
         "Não é laudo, não é projeto aprovado, sem responsabilidade técnica.")

# --- Dados fictícios declarados do caso (ver cabeçalho) --------------------
PLANTA_X_M, PLANTA_Y_M = 12.0, 8.0
PE_DIREITO_M = 3.2
E_GPA, FY_MPA = 200.0, 345.0
G_KN_M2 = 3.5
CENARIOS = {  # q fictício e limite de frequência declarado de triagem
    "escritorio": {"q_kN_m2": 2.0, "f_min_declarado_Hz": 8.0},
    "academia": {"q_kN_m2": 5.0, "f_min_declarado_Hz": 10.0},
}
MASSA_PERMANENTE_KG_M2 = 350.0
ACRESCIMO_LIGACOES = 0.05
GAMMA_SIMPLIFICADO = 1.4

PRINCIPAL = {"nome": "viga_principal", "vao_m": 8.0, "tributaria_m": 4.0,
             "quantidade": 4, "massa_kg_m": 80.0, "Ix_cm4": 90000.0, "Wx_cm3": 3400.0}
SECUNDARIA = {"nome": "viga_secundaria", "vao_m": 4.0, "tributaria_m": 1.6,
              "comprimento_total_m": 72.0, "massa_kg_m": 22.0,
              "Ix_cm4": 8000.0, "Wx_cm3": 600.0}
PILAR = {"nome": "pilar", "quantidade": 8, "altura_m": PE_DIREITO_M, "massa_kg_m": 40.0}


def _verificar_viga(viga, q_kN_m2):
    """Viga biapoiada isolada: esforços, utilização preliminar, flecha, f1."""
    L, trib = viga["vao_m"], viga["tributaria_m"]
    w_d = GAMMA_SIMPLIFICADO * (G_KN_M2 + q_kN_m2) * trib      # kN/m
    m_sd = w_d * L ** 2 / 8                                     # kNm
    v_sd = w_d * L / 2                                          # kN
    m_rd = viga["Wx_cm3"] * 1e-6 * FY_MPA * 1e6 / 1.10 / 1000   # kNm
    w_serv = (G_KN_M2 + q_kN_m2) * trib * 1000                  # N/m
    ei = E_GPA * 1e9 * viga["Ix_cm4"] * 1e-8                    # N m2
    flecha_mm = 5 * w_serv * L ** 4 / (384 * ei) * 1000
    massa_linear = MASSA_PERMANENTE_KG_M2 * trib + viga["massa_kg_m"]  # kg/m
    f1 = math.pi / (2 * L ** 2) * math.sqrt(ei / massa_linear)  # Hz
    return {
        "w_d_kN_m": w_d, "M_Sd_kNm": m_sd, "V_Sd_kN": v_sd,
        "M_Rd_preliminar_kNm": m_rd,
        "utilizacao_flexao_preliminar": m_sd / m_rd,
        "flecha_servico_mm": flecha_mm, "limite_L_350_mm": L * 1000 / 350,
        "utilizacao_flecha": flecha_mm / (L * 1000 / 350),
        "massa_linear_kg_m": massa_linear, "f1_Hz": f1,
    }


def analisar_mezanino_ficticio():
    """Roda o caso integrado fictício nos cenários escritório e academia."""
    area = PLANTA_X_M * PLANTA_Y_M
    cenarios = {}
    for nome, dados in CENARIOS.items():
        principal = _verificar_viga(PRINCIPAL, dados["q_kN_m2"])
        secundaria = _verificar_viga(SECUNDARIA, dados["q_kN_m2"])
        f_sistema = min(principal["f1_Hz"], secundaria["f1_Hz"])  # modo governante simplificado
        cenarios[nome] = {
            "q_kN_m2": dados["q_kN_m2"],
            "viga_principal": principal,
            "viga_secundaria": secundaria,
            "f1_sistema_Hz": f_sistema,
            "f_min_declarado_Hz": dados["f_min_declarado_Hz"],
            # utilização de vibração > 1 significa frequência ABAIXO do limite declarado
            "utilizacao_vibracao": dados["f_min_declarado_Hz"] / f_sistema,
            "vibracao_atende_limite_declarado": f_sistema >= dados["f_min_declarado_Hz"],
        }

    # Quantitativo (só o aço declarado; ver simplificações no cabeçalho)
    kg_principal = PRINCIPAL["quantidade"] * PRINCIPAL["vao_m"] * PRINCIPAL["massa_kg_m"]
    kg_secundaria = SECUNDARIA["comprimento_total_m"] * SECUNDARIA["massa_kg_m"]
    kg_pilar = PILAR["quantidade"] * PILAR["altura_m"] * PILAR["massa_kg_m"]
    subtotal = kg_principal + kg_secundaria + kg_pilar
    total = subtotal * (1 + ACRESCIMO_LIGACOES)
    quantitativo = {
        "area_m2": area,
        "vigas_principais_kg": kg_principal,
        "vigas_secundarias_kg": kg_secundaria,
        "pilares_kg": kg_pilar,
        "subtotal_kg": subtotal,
        "acrescimo_ligacoes_pct": ACRESCIMO_LIGACOES * 100,
        "total_kg": total,
        "kg_por_m2": total / area,
    }

    # Item de orçamento SEM preço inventado: preço 0 = "a cotar" (etapa humana)
    itens_orcamento = [{
        "codigo": "FICTICIO-R11-ACO-01",
        "descricao": "Estrutura de aço do mezanino fictício R11 (vigas + pilares + 5% ligações)",
        "unidade": "kg",
        "quantidade": round(total, 1),
        "preco_unitario": 0.0,
        "preco_total": 0.0,
        "fonte_preco": "A COTAR — preço não inventado neste módulo",
    }]

    return {
        "caso": (f"Mezanino fictício R11: planta {PLANTA_X_M:.0f}x{PLANTA_Y_M:.0f} m "
                 f"({area:.0f} m2), principais vão {PRINCIPAL['vao_m']:.0f} m a cada "
                 f"{PRINCIPAL['tributaria_m']:.0f} m, secundárias vão "
                 f"{SECUNDARIA['vao_m']:.0f} m a cada {SECUNDARIA['tributaria_m']} m."),
        "cenarios": cenarios,
        "quantitativo": quantitativo,
        "itens_orcamento": itens_orcamento,
        "falta_para_projeto": [
            "Cargas reais e combinações conforme NBR 8681/6120 (uso academia: equipamentos e atividade rítmica)",
            "Análise dinâmica completa de vibração: aceleração, amortecimento, modos da grelha, critérios de conforto",
            "Ação composta viga-laje, conectores, laje (steel deck/maciça) e suas verificações",
            "Verificação completa NBR 8800: flambagem lateral/local, cisalhamento, torção, ligações",
            "Pilares com flambagem e interação N-M, contraventamento/estabilidade global do mezanino",
            "Escada, guarda-corpo, aberturas, proteção contra incêndio e corrosão",
            "Fundações/apoios na estrutura existente e levantamento do existente (as-built)",
            "Detalhamento executivo, quantitativos de todos os itens e cotação real de preços",
            "Projeto executivo e responsabilidade técnica (ART) de profissional habilitado",
        ],
        "aviso": AVISO,
    }


# --------------------------------------------------------------------------
# Testes contra oráculos manuais independentes (contas nos comentários)
# --------------------------------------------------------------------------
def rodar_testes():
    ok = 0

    def conf(nome, obtido, esperado, tol=0.01):
        nonlocal ok
        assert abs(obtido - esperado) <= tol, (nome, obtido, esperado)
        ok += 1
        print(f"OK {nome}: {obtido:.4f} (oráculo {esperado})")

    r = analisar_mezanino_ficticio()
    esc, acad = r["cenarios"]["escritorio"], r["cenarios"]["academia"]

    # Viga principal, academia: w_d = 1,4*(3,5+5,0)*4,0 = 47,6 kN/m
    # M_Sd = 47,6*8^2/8 = 380,8 kNm; V_Sd = 47,6*8/2 = 190,4 kN
    # M_Rd = 3400e-6 m3 * 345e6 Pa / 1,10 = 1066,4 kNm; util = 380,8/1066,4 = 0,357
    p = acad["viga_principal"]
    conf("principal academia w_d", p["w_d_kN_m"], 47.6, 1e-9)
    conf("principal academia M_Sd", p["M_Sd_kNm"], 380.8, 1e-9)
    conf("principal academia V_Sd", p["V_Sd_kN"], 190.4, 1e-9)
    conf("principal M_Rd preliminar", p["M_Rd_preliminar_kNm"], 1066.4, 0.1)
    conf("principal academia util flexão", p["utilizacao_flexao_preliminar"], 0.357, 0.001)
    # Escritório: w_d = 1,4*(3,5+2,0)*4 = 30,8; M_Sd = 246,4; util = 0,231
    conf("principal escritório M_Sd", esc["viga_principal"]["M_Sd_kNm"], 246.4, 1e-9)
    conf("principal escritório util flexão",
         esc["viga_principal"]["utilizacao_flexao_preliminar"], 0.231, 0.001)
    # Flecha academia: w_serv = 8,5*4 = 34 kN/m; EI = 200e9*90000e-8 = 1,8e8 N m2
    # delta = 5*34000*8^4/(384*1,8e8) = 10,07 mm (< L/350 = 22,86 mm)
    conf("principal academia flecha (mm)", p["flecha_servico_mm"], 10.07, 0.02)
    conf("principal limite L/350 (mm)", p["limite_L_350_mm"], 22.86, 0.01)

    # Vibração principal: m' = 350*4 + 80 = 1480 kg/m
    # f1 = pi/(2*64) * sqrt(1,8e8/1480) = 0,02454 * 348,7 = 8,56 Hz
    conf("principal m' (kg/m)", p["massa_linear_kg_m"], 1480.0, 1e-9)
    conf("principal f1 (Hz)", p["f1_Hz"], 8.56, 0.01)
    # Secundária: m' = 350*1,6 + 22 = 582 kg/m; EI = 200e9*8000e-8 = 1,6e7
    # f1 = pi/(2*16) * sqrt(1,6e7/582) = 0,09817 * 165,8 = 16,28 Hz
    conf("secundária f1 (Hz)", acad["viga_secundaria"]["f1_Hz"], 16.28, 0.01)
    # Sistema governado pela principal: 8,56 Hz -> atende escritório (8 Hz,
    # util 8/8,56 = 0,935) e NÃO atende academia (10 Hz, util 1,168).
    conf("sistema f1 (Hz)", acad["f1_sistema_Hz"], 8.56, 0.01)
    conf("util vibração escritório", esc["utilizacao_vibracao"], 0.935, 0.002)
    conf("util vibração academia", acad["utilizacao_vibracao"], 1.168, 0.002)
    assert esc["vibracao_atende_limite_declarado"] is True
    assert acad["vibracao_atende_limite_declarado"] is False
    ok += 1
    print("OK veredito vibração: escritório atende, academia NÃO atende o limite declarado")
    # Secundária academia: w_d = 1,4*8,5*1,6 = 19,04; M_Sd = 19,04*16/8 = 38,08
    # M_Rd = 600e-6*345e6/1,1 = 188,2 kNm; util = 0,202
    conf("secundária academia M_Sd", acad["viga_secundaria"]["M_Sd_kNm"], 38.08, 1e-9)
    conf("secundária academia util flexão",
         acad["viga_secundaria"]["utilizacao_flexao_preliminar"], 0.202, 0.001)

    # Quantitativo: principais 4*8*80 = 2560; secundárias 72*22 = 1584;
    # pilares 8*3,2*40 = 1024; subtotal 5168; +5% = 5426,4 kg; /96 = 56,53 kg/m2
    q = r["quantitativo"]
    conf("quant principais (kg)", q["vigas_principais_kg"], 2560.0, 1e-9)
    conf("quant secundárias (kg)", q["vigas_secundarias_kg"], 1584.0, 1e-9)
    conf("quant pilares (kg)", q["pilares_kg"], 1024.0, 1e-9)
    conf("quant total +5% (kg)", q["total_kg"], 5426.4, 1e-6)
    conf("quant kg/m2", q["kg_por_m2"], 56.53, 0.01)

    # Orçamento: quantidade = total, preço 0 (nada inventado)
    item = r["itens_orcamento"][0]
    assert item["preco_unitario"] == 0.0 and item["preco_total"] == 0.0
    assert abs(item["quantidade"] - 5426.4) < 0.05
    ok += 1
    print("OK orçamento: quantidade 5426,4 kg com preço 0 (a cotar, nada inventado)")

    print(f"\n{ok} verificações OK — oráculos manuais conferem")
    return ok


if __name__ == "__main__":
    if "--testes" in sys.argv:
        rodar_testes()
    else:
        r = analisar_mezanino_ficticio()
        print(r["caso"])
        print(r["aviso"], "\n")
        for nome, c in r["cenarios"].items():
            p, s = c["viga_principal"], c["viga_secundaria"]
            print(f"Cenário {nome} (q={c['q_kN_m2']} kN/m2 fictício):")
            print(f"  principal:  M_Sd={p['M_Sd_kNm']:.1f} kNm  V_Sd={p['V_Sd_kN']:.1f} kN  "
                  f"util_flexao={p['utilizacao_flexao_preliminar']:.3f}  "
                  f"flecha={p['flecha_servico_mm']:.2f}/{p['limite_L_350_mm']:.2f} mm  "
                  f"f1={p['f1_Hz']:.2f} Hz")
            print(f"  secundária: M_Sd={s['M_Sd_kNm']:.1f} kNm  "
                  f"util_flexao={s['utilizacao_flexao_preliminar']:.3f}  f1={s['f1_Hz']:.2f} Hz")
            print(f"  vibração sistema: f1={c['f1_sistema_Hz']:.2f} Hz vs limite declarado "
                  f"{c['f_min_declarado_Hz']:.0f} Hz -> util={c['utilizacao_vibracao']:.3f} "
                  f"({'ATENDE' if c['vibracao_atende_limite_declarado'] else 'NÃO ATENDE'})")
        q = r["quantitativo"]
        print(f"\nQuantitativo: principais {q['vigas_principais_kg']:.0f} kg + "
              f"secundárias {q['vigas_secundarias_kg']:.0f} kg + pilares {q['pilares_kg']:.0f} kg "
              f"= {q['subtotal_kg']:.0f} kg; +{q['acrescimo_ligacoes_pct']:.0f}% ligações "
              f"-> {q['total_kg']:.1f} kg = {q['kg_por_m2']:.2f} kg/m2")
        item = r["itens_orcamento"][0]
        print(f"Orçamento: {item['codigo']} — {item['quantidade']} {item['unidade']} x "
              f"R$ {item['preco_unitario']:.2f} = R$ {item['preco_total']:.2f} ({item['fonte_preco']})")
        print("\nFalta para projeto:")
        for falta in r["falta_para_projeto"]:
            print(" -", falta)
