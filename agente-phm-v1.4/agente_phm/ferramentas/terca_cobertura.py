"""Terça metálica de cobertura — flexão oblíqua simplificada + tirante.

Verificação PRELIMINAR / cross-check, com dados fictícios no exemplo.
NÃO é laudo, NÃO é projeto aprovado e NÃO assume responsabilidade técnica.

Modelo declarado:
  - Terça biapoiada no vão L entre pórticos, espaçamento s, telhado inclinado
    de alfa. Alma do perfil suposta PERPENDICULAR ao plano da cobertura
    (montagem usual declarada; se a alma for vertical, os eixos mudam).
  - Carga vertical já combinada/fatorada por quem chama: w_v = q*s (kN/m).
    Componentes: w_perp = w_v*cos(alfa) (normal à cobertura, flexão no eixo
    forte, vão L) e w_par = w_v*sin(alfa) (paralela à cobertura, flexão no
    eixo fraco, vão L_y = L/(n_tirantes+1), trechos supostos biapoiados).
  - Mx = w_perp*L^2/8;  My = w_par*L_y^2/8.
    Mx_Rd = Wx*fy/gamma_a1;  My_Rd = Wy*fy/gamma_a1 (módulos ELÁSTICOS).
  - Interação LINEAR simplificada: Mx/Mx_Rd + My/My_Rd <= 1. Não é a
    interação completa da NBR 8800.
  - Flecha de serviço por componente (5*w*L^4/384EI em cada eixo) e
    resultante vetorial, comparada a L/divisor declarado (padrão L/200).
  - Tirante (barra redonda): força de cálculo = reação dos dois trechos do
    eixo fraco no apoio do tirante, N_Sd = w_par_Sd*L_y (modelo biapoiado
    declarado). N_Rd = A*fy_tirante/gamma_a1 (seção bruta; rosca NÃO
    verificada). Rigidez declarada: k = E*A/L_tirante e alongamento de
    serviço delta = N_serv*L_tirante/(E*A).

Simplificações declaradas (não verificadas aqui):
  - Sem flambagem lateral com torção (FLT) — a contenção pela telha/fixação
    NÃO é comprovada; sem flambagem local, cisalhamento, torção por
    excentricidade da telha, nem efeito de sucção de vento/inversão de
    esforços (tirante só trabalha tracionado).
  - Sem combinações de ações (peso, sobrecarga, vento, manutenção): q_Sd e
    q_serv entram prontos. Peso próprio da terça só se embutido em q.
  - Ancoragem do tirante na cumeeira/terça de topo, furos, rosca, porcas e
    contraventamento do plano da cobertura não verificados.
  - Continuidade real da terça (traspasse/luva) ignorada: biapoiada.

Unidades: m, graus, kN/m2, cm3, cm4, MPa, GPa, mm, kN.
"""
import math

AVISO = ("Verificação preliminar/cross-check com dados fictícios. "
         "Não é laudo, não é projeto aprovado, sem responsabilidade técnica.")

SIMPLIFICACOES = [
    "Alma perpendicular à cobertura; componentes w*cos(alfa) no eixo forte e w*sin(alfa) no eixo fraco",
    "Interação linear Mx/Mx_Rd + My/My_Rd com módulos elásticos; sem FLT/flambagem local/cisalhamento/torção",
    "Contenção lateral pela telha não comprovada; sucção de vento e inversão no tirante não verificadas",
    "Cargas já combinadas/fatoradas por quem chama; terça biapoiada, sem continuidade/traspasse",
    "Tirante: seção bruta, sem rosca/furo/ancoragem; rigidez axial k=EA/L declarada",
]

FALTA_PARA_PROJETO = [
    "Ações reais e combinações (NBR 6120/6123/8800): peso, sobrecarga, vento pressão/sucção, manutenção",
    "Perfil real de catálogo (U enrijecido etc.) com FLT, flambagem local/distorcional e contenção da telha",
    "Fixação telha-terça, excentricidades/torção, furos e ligações terça-pórtico (clipes/cantoneiras)",
    "Tirantes: rosca, ancoragem na cumeeira, diâmetro mínimo construtivo e contraventamento do plano",
    "Flecha com limite do sistema de cobertura e drenagem (empoçamento) se aplicável",
    "Detalhamento, fabricação/montagem, proteção anticorrosiva e ART do responsável técnico",
]


def _positivo(nome, valor):
    if valor is None or float(valor) <= 0:
        raise ValueError(f"{nome} deve ser > 0")


def verificar(vao_m, espacamento_m, inclinacao_graus, q_Sd_kN_m2, q_serv_kN_m2,
              Wx_cm3, Wy_cm3, Ix_cm4, Iy_cm4, fy_MPa,
              n_tirantes=1, d_tirante_mm=12.0, L_tirante_m=3.6,
              fy_tirante_MPa=250.0, gamma_a1=1.10, E_GPa=200.0,
              limite_flecha_divisor=200):
    """Retorna dict com componentes, flexão oblíqua, flecha e tirante."""
    for nome, v in dict(vao=vao_m, espacamento=espacamento_m, q_Sd=q_Sd_kN_m2,
                        q_serv=q_serv_kN_m2, Wx=Wx_cm3, Wy=Wy_cm3, Ix=Ix_cm4,
                        Iy=Iy_cm4, fy=fy_MPa, d_tirante=d_tirante_mm,
                        L_tirante=L_tirante_m, fy_tirante=fy_tirante_MPa,
                        gamma_a1=gamma_a1, E=E_GPa,
                        limite_flecha_divisor=limite_flecha_divisor).items():
        _positivo(nome, v)
    if not (0 <= inclinacao_graus < 60):
        raise ValueError("inclinacao_graus deve estar em [0, 60)")
    if int(n_tirantes) != n_tirantes or n_tirantes < 0:
        raise ValueError("n_tirantes deve ser inteiro >= 0")
    n_tirantes = int(n_tirantes)

    alfa = math.radians(inclinacao_graus)
    L_y = vao_m / (n_tirantes + 1)

    # --- Componentes e momentos de cálculo -----------------------------------
    w_v_Sd = q_Sd_kN_m2 * espacamento_m
    w_perp_Sd, w_par_Sd = w_v_Sd * math.cos(alfa), w_v_Sd * math.sin(alfa)
    Mx_Sd = w_perp_Sd * vao_m ** 2 / 8
    My_Sd = w_par_Sd * L_y ** 2 / 8
    My_sem_tirante = w_par_Sd * vao_m ** 2 / 8
    # W[cm3]*fy[MPa]/1000 = kN*m (1 cm3=1e-6 m3; 1 MPa=1e6 Pa)
    Mx_Rd = Wx_cm3 * fy_MPa / 1000 / gamma_a1
    My_Rd = Wy_cm3 * fy_MPa / 1000 / gamma_a1
    util_x, util_y = Mx_Sd / Mx_Rd, My_Sd / My_Rd
    interacao = util_x + util_y
    interacao_sem_tirante = util_x + My_sem_tirante / My_Rd

    # --- Flecha de serviço por componente -------------------------------------
    w_v_serv = q_serv_kN_m2 * espacamento_m
    w_perp_serv, w_par_serv = w_v_serv * math.cos(alfa), w_v_serv * math.sin(alfa)
    E_Pa = E_GPa * 1e9
    flecha_perp_mm = (5 * w_perp_serv * 1000 * vao_m ** 4
                      / (384 * E_Pa * Ix_cm4 * 1e-8) * 1000)
    flecha_par_mm = (5 * w_par_serv * 1000 * L_y ** 4
                     / (384 * E_Pa * Iy_cm4 * 1e-8) * 1000)
    flecha_resultante_mm = math.hypot(flecha_perp_mm, flecha_par_mm)
    limite_flecha_mm = vao_m * 1000 / limite_flecha_divisor
    util_flecha = flecha_resultante_mm / limite_flecha_mm

    # --- Tirante: força, resistência (seção bruta) e rigidez declarada --------
    # Reação dos dois trechos biapoiados do eixo fraco: 2*(w_par*L_y/2).
    N_tirante_Sd = w_par_Sd * L_y if n_tirantes > 0 else 0.0
    N_tirante_serv = w_par_serv * L_y if n_tirantes > 0 else 0.0
    A_tirante_mm2 = math.pi * d_tirante_mm ** 2 / 4
    N_tirante_Rd = A_tirante_mm2 * fy_tirante_MPa / gamma_a1 / 1000  # kN
    util_tirante = N_tirante_Sd / N_tirante_Rd if n_tirantes > 0 else 0.0
    rigidez_kN_mm = E_Pa * A_tirante_mm2 * 1e-6 / L_tirante_m / 1e6
    alongamento_serv_mm = (N_tirante_serv * 1000 * L_tirante_m
                           / (E_Pa * A_tirante_mm2 * 1e-6) * 1000)

    return {
        "componentes": {
            "w_vertical_Sd_kN_m": round(w_v_Sd, 3),
            "w_perp_Sd_kN_m_eixo_forte": round(w_perp_Sd, 3),
            "w_par_Sd_kN_m_eixo_fraco": round(w_par_Sd, 3),
            "vao_eixo_fraco_Ly_m": round(L_y, 3),
        },
        "flexao_obliqua": {
            "Mx_Sd_kNm": round(Mx_Sd, 3), "Mx_Rd_kNm": round(Mx_Rd, 3),
            "util_x": round(util_x, 3),
            "My_Sd_kNm": round(My_Sd, 3), "My_Rd_kNm": round(My_Rd, 3),
            "util_y": round(util_y, 3),
            "interacao_linear": round(interacao, 3),
            "interacao_sem_tirante": round(interacao_sem_tirante, 3),
        },
        "flecha": {
            "perp_mm": round(flecha_perp_mm, 2), "par_mm": round(flecha_par_mm, 2),
            "resultante_mm": round(flecha_resultante_mm, 2),
            "limite_mm": round(limite_flecha_mm, 2),
            "utilizacao": round(util_flecha, 3),
        },
        "tirante": {
            "n_tirantes": n_tirantes, "d_mm": d_tirante_mm,
            "A_mm2": round(A_tirante_mm2, 1),
            "N_Sd_kN": round(N_tirante_Sd, 3), "N_Rd_secao_bruta_kN": round(N_tirante_Rd, 2),
            "utilizacao": round(util_tirante, 3),
            "rigidez_k_kN_mm": round(rigidez_kN_mm, 2),
            "alongamento_serv_mm": round(alongamento_serv_mm, 3),
            "nota": "força baixa é típica; diâmetro mínimo/rigidez/ancoragem costumam governar (não comprovados)",
        },
        "utilizacao_maxima": round(max(interacao, util_flecha, util_tirante), 3),
        "simplificacoes": SIMPLIFICACOES,
        "falta_para_projeto": FALTA_PARA_PROJETO,
        "aviso": AVISO,
    }


if __name__ == "__main__":
    # Caso FICTÍCIO: vão 6,0 m, espaçamento 1,8 m, inclinação 15 graus,
    # q_Sd=1,40 e q_serv=1,00 kN/m2 (já combinadas, declaradas), perfil
    # fictício Wx=85/Wy=18 cm3, Ix=850/Iy=90 cm4, fy=250 MPa, 1 tirante
    # central d=12 mm com L_tirante=3,6 m.
    import pprint
    pprint.pprint(verificar(6.0, 1.8, 15, 1.40, 1.00, 85, 18, 850, 90, 250))
