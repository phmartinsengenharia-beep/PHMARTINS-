"""Escada metálica reta — geometria, degrau, longarina e vibração simples.

Verificação PRELIMINAR / cross-check, com dados fictícios no exemplo.
NÃO é laudo, NÃO é projeto aprovado e NÃO assume responsabilidade técnica.

O que faz (modelo declarado):
  1) Geometria: n_espelhos = round(desnível / espelho_alvo); espelho real
     e = desnível/n; piso p obtido da relação de Blondel 2e + p = alvo
     (padrão 0,63 m, faixa usual de conforto 0,62–0,64 m — referência de
     triagem, não dispensa norma de acessibilidade/rota de fuga aplicável).
  2) Degrau: viga biapoiada no vão = largura da escada, duas hipóteses em
     envelope (vale a maior): carga distribuída q_Sd*piso e carga
     concentrada P_Sd no meio do vão. M_Rd elástico = W*fy/gamma_a1.
  3) Longarina (2 unidades): carga vertical por metro horizontal dividida
     por 2; momento M = w_h*L_h^2/8 (projeção horizontal); flecha pela
     componente normal ao eixo inclinado, w_n = w_serv*cos^2(teta),
     delta_normal = 5*w_n*L_inc^4/(384*E*I), delta_vertical =
     delta_normal/cos(teta). M_Rd elástico = W*fy/gamma_a1.
  4) Vibração simples declarada: 1ª frequência de viga biapoiada
     f1 = (pi/2)*sqrt(E*I/(m'*L_inc^4)), m' = massa por metro inclinado de
     UMA longarina (inclui parcela de degraus). É triagem grosseira:
     não modela pessoas andando, amortecimento, guarda-corpo nem apoio real.

Simplificações declaradas (não verificadas aqui):
  - Sem flambagem local/lateral (FLT/FLM/FLA), sem cisalhamento, sem
    ligações/soldas/parafusos, sem apoio/ancoragem, sem guarda-corpo e
    corrimão, sem chapa de piso antiderrapante nem fadiga.
  - Cargas q_Sd/q_serv/P_Sd já combinadas e fatoradas por quem chama;
    o módulo não monta combinações de ações.
  - Peso próprio só entra se estiver embutido nas cargas/massa informadas.
  - Lance único reto, sem patamar, sem viga de borda, apoios ideais.

Unidades: m, kN, kN/m2, cm3, cm4, MPa, GPa, kg/m, Hz.
"""
import math

AVISO = ("Verificação preliminar/cross-check com dados fictícios. "
         "Não é laudo, não é projeto aprovado, sem responsabilidade técnica.")

SIMPLIFICACOES = [
    "Blondel apenas como triagem de conforto (2e+p); acessibilidade, fuga e guarda-corpo não verificados",
    "Degrau e longarina biapoiados ideais; M_Rd elástico W*fy/gamma, sem flambagem local/lateral nem cisalhamento",
    "Cargas já combinadas/fatoradas por quem chama; peso próprio só se embutido nas cargas/massa informadas",
    "Vibração = f1 de viga biapoiada com massa distribuída declarada; sem pedestres, amortecimento ou medição",
    "Ligações, soldas, apoios, ancoragens e fadiga não verificados",
]

FALTA_PARA_PROJETO = [
    "Levantamento real (desnível, largura livre, apoios) e normas aplicáveis (acessibilidade, fuga, guarda-corpo)",
    "Combinações de ações e cargas reais (uso, multidão, manutenção) conforme NBR 6120/8800",
    "Perfil real de catálogo com FLT/FLM/FLA, cisalhamento e interação completa (NBR 8800)",
    "Ligações degrau-longarina, solda/parafuso, chapas de apoio e ancoragem na estrutura existente",
    "Vibração com critério de conforto do uso e, se crítico, modelo dinâmico/medição",
    "Detalhamento, fabricação, proteção anticorrosiva e ART do responsável técnico",
]


def _positivo(nome, valor):
    if valor is None or float(valor) <= 0:
        raise ValueError(f"{nome} deve ser > 0")


def verificar(desnivel_m, largura_m, q_Sd_kN_m2, q_serv_kN_m2, P_conc_Sd_kN,
              W_degrau_cm3, W_longarina_cm3, I_longarina_cm4, fy_MPa,
              massa_longarina_kg_m, espelho_alvo_m=0.175, blondel_alvo_m=0.63,
              gamma_a1=1.10, E_GPa=200.0, f_min_Hz=5.0, limite_flecha_divisor=300):
    """Retorna dict com geometria/degrau/longarina/vibração e utilizações."""
    for nome, v in dict(desnivel=desnivel_m, largura=largura_m, q_Sd=q_Sd_kN_m2,
                        q_serv=q_serv_kN_m2, P_conc=P_conc_Sd_kN,
                        W_degrau=W_degrau_cm3, W_longarina=W_longarina_cm3,
                        I_longarina=I_longarina_cm4, fy=fy_MPa,
                        massa=massa_longarina_kg_m, espelho_alvo=espelho_alvo_m,
                        blondel_alvo=blondel_alvo_m, gamma_a1=gamma_a1,
                        E=E_GPa, f_min=f_min_Hz,
                        limite_flecha_divisor=limite_flecha_divisor).items():
        _positivo(nome, v)

    # --- 1) Geometria -------------------------------------------------------
    n_espelhos = max(2, round(desnivel_m / espelho_alvo_m))
    espelho = desnivel_m / n_espelhos
    piso = blondel_alvo_m - 2 * espelho
    if piso <= 0:
        raise ValueError("piso de Blondel <= 0: espelho alto demais para o alvo")
    n_pisos = n_espelhos - 1
    comp_horizontal = n_pisos * piso
    comp_inclinado = math.hypot(desnivel_m, comp_horizontal)
    teta = math.atan2(espelho, piso)
    blondel = 2 * espelho + piso

    # --- 2) Degrau (envelope distribuída x concentrada) ---------------------
    w_degrau = q_Sd_kN_m2 * piso                      # kN/m ao longo da largura
    M_dist = w_degrau * largura_m ** 2 / 8
    M_conc = P_conc_Sd_kN * largura_m / 4
    M_degrau_Sd = max(M_dist, M_conc)
    # W[cm3]*fy[MPa]: 1 cm3=1e-6 m3, 1 MPa=1e6 Pa -> W*fy em N*m -> /1000 = kN*m
    M_degrau_Rd = W_degrau_cm3 * fy_MPa / 1000 / gamma_a1
    util_degrau = M_degrau_Sd / M_degrau_Rd

    # --- 3) Longarina (2 unidades) ------------------------------------------
    w_h_Sd = q_Sd_kN_m2 * largura_m / 2               # kN/m horizontal, por longarina
    M_long_Sd = w_h_Sd * comp_horizontal ** 2 / 8
    M_long_Rd = W_longarina_cm3 * fy_MPa / 1000 / gamma_a1
    util_long_flexao = M_long_Sd / M_long_Rd

    w_h_serv = q_serv_kN_m2 * largura_m / 2
    w_normal_serv = w_h_serv * math.cos(teta) ** 2    # kN/m inclinado, normal ao eixo
    E_Pa, I_m4 = E_GPa * 1e9, I_longarina_cm4 * 1e-8
    flecha_normal_mm = (5 * w_normal_serv * 1000 * comp_inclinado ** 4
                        / (384 * E_Pa * I_m4) * 1000)
    flecha_vertical_mm = flecha_normal_mm / math.cos(teta)
    limite_flecha_mm = comp_inclinado * 1000 / limite_flecha_divisor
    util_flecha = flecha_vertical_mm / limite_flecha_mm

    # --- 4) Vibração simples declarada ---------------------------------------
    f1_Hz = (math.pi / 2) * math.sqrt(E_Pa * I_m4
                                      / (massa_longarina_kg_m * comp_inclinado ** 4))
    util_vibracao = f_min_Hz / f1_Hz  # <1 quando f1 acima do mínimo declarado

    return {
        "geometria": {
            "n_espelhos": n_espelhos, "espelho_m": round(espelho, 4),
            "n_pisos": n_pisos, "piso_m": round(piso, 4),
            "blondel_2e_mais_p_m": round(blondel, 4),
            "blondel_na_faixa_062_064": 0.62 <= blondel <= 0.64,
            "angulo_graus": round(math.degrees(teta), 2),
            "comp_horizontal_m": round(comp_horizontal, 3),
            "comp_inclinado_m": round(comp_inclinado, 3),
        },
        "degrau": {
            "w_dist_kN_m": round(w_degrau, 3),
            "M_dist_kNm": round(M_dist, 3), "M_conc_kNm": round(M_conc, 3),
            "hipotese_governante": "concentrada" if M_conc >= M_dist else "distribuida",
            "M_Sd_kNm": round(M_degrau_Sd, 3), "M_Rd_kNm": round(M_degrau_Rd, 3),
            "utilizacao": round(util_degrau, 3),
        },
        "longarina": {
            "w_h_Sd_kN_m_por_longarina": round(w_h_Sd, 3),
            "M_Sd_kNm": round(M_long_Sd, 3), "M_Rd_kNm": round(M_long_Rd, 3),
            "util_flexao": round(util_long_flexao, 3),
            "flecha_vertical_mm": round(flecha_vertical_mm, 2),
            "limite_flecha_mm": round(limite_flecha_mm, 2),
            "util_flecha": round(util_flecha, 3),
        },
        "vibracao": {
            "f1_Hz": round(f1_Hz, 2), "f_min_declarado_Hz": f_min_Hz,
            "utilizacao_fmin_sobre_f1": round(util_vibracao, 3),
            "nota": "triagem grosseira de viga biapoiada; não é critério de conforto comprovado",
        },
        "utilizacao_maxima": round(max(util_degrau, util_long_flexao,
                                       util_flecha, util_vibracao), 3),
        "simplificacoes": SIMPLIFICACOES,
        "falta_para_projeto": FALTA_PARA_PROJETO,
        "aviso": AVISO,
    }


if __name__ == "__main__":
    # Caso FICTÍCIO: desnível 3,15 m, largura 1,20 m, q_Sd=4,2 e q_serv=3,0 kN/m2
    # (já combinadas, declaradas), P_conc=1,4 kN, degrau W=4 cm3, longarina
    # W=60 cm3 / I=600 cm4, fy=250 MPa, massa 55 kg/m por longarina.
    import pprint
    pprint.pprint(verificar(3.15, 1.20, 4.2, 3.0, 1.4, 4, 60, 600, 250, 55))
