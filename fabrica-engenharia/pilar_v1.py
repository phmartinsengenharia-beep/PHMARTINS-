"""Pilar de aço v1 — flexo-compressão simplificada e flambagem local (Q),
verificação preliminar/cross-check. NÃO é projeto aprovado, NÃO é laudo e
NÃO transfere responsabilidade técnica. Dados do exemplo são fictícios.

Evolui o pilar_aco.py (que tinha Q=1 e só compressão centrada): aqui entram
Q calculado de mesa/alma, os dois eixos, amplificação B1 simplificada e a
equação de interação declarada abaixo.

SIMPLIFICAÇÕES E COEFICIENTES DECLARADOS (conferir sempre o texto vigente da
NBR 8800 antes de qualquer uso real; as fórmulas de Q seguem a estrutura
clássica Q = Qs*Qa tipo AISC/NBR, declaradas aqui, sem pretensão de reproduzir
cláusulas):
- Flambagem local Q = Qs * Qa:
  * Mesa (elemento não enrijecido): lambda_f = bf/(2*tf).
    lambda_f <= 0,56*sqrt(E/fy): Qs = 1.
    0,56*sqrt(E/fy) < lambda_f <= 1,03*sqrt(E/fy):
        Qs = 1,415 - 0,74*lambda_f*sqrt(fy/E).
    lambda_f > 1,03*sqrt(E/fy): Qs = 0,69*E/(fy*lambda_f^2).
  * Alma (elemento enrijecido), largura efetiva simplificada sem iteração
    de tensão: lambda_w = h_alma/tw; limite = 1,49*sqrt(E/fy).
    lambda_w <= limite: Qa = 1. Acima: be/h = limite/lambda_w (aproximação
    declarada) e A_ef = A - (h_alma*tw)*(1 - be/h); Qa = A_ef/A.
- Compressão: Ne = pi^2*E*I/(KL)^2 por eixo (I = A*r^2), governa o menor Ne.
  N_pl = Q*A*fy; lambda0 = sqrt(N_pl/Ne). Curva declarada (como no
  pilar_aco.py): chi = 0,658^(lambda0^2) se lambda0 <= 1,5, senão
  chi = 0,877/lambda0^2. Nc_Rd = chi*N_pl/1,10 (gamma_a1 = 1,10).
  Sem flambagem por torção/flexo-torção; KL informado por eixo pelo usuário.
  Esbeltez KL/r > 200 gera alerta de triagem (limite usual a conferir).
- Flexão: Mx_Rd = Zx*fy/1,10 e My_Rd = Zy*fy/1,10 (plástico, sem redução por
  FLT/FLM de flexão e sem efeito de Q sobre o momento — simplificação
  declarada; pressupõe travamento lateral adequado, a verificar à parte).
- Amplificação de 2ª ordem simplificada por plano: B1 = 1/(1 - N_Sd/Ne_plano),
  com Cm = 1 (conservador declarado), sem B2 (deslocabilidade lateral do
  pórtico fora do âmbito). Mx_amp = B1x*Mx_Sd; My_amp = B1y*My_Sd.
  Se N_Sd >= Ne de algum plano, o modelo perde sentido e a função erra.
- Interação flexo-compressão declarada (forma clássica NBR 8800/AISC H1):
    se N_Sd/Nc_Rd >= 0,2:
        util = N_Sd/Nc_Rd + (8/9)*(Mx_amp/Mx_Rd + My_amp/My_Rd)
    senão:
        util = N_Sd/(2*Nc_Rd) + (Mx_amp/Mx_Rd + My_amp/My_Rd)
  util <= 1 é apenas triagem preliminar, não aprovação de projeto.
"""
import math

AVISO = ("Verificação preliminar/cross-check. Não é projeto aprovado nem laudo; "
         "não substitui projeto estrutural com responsabilidade técnica.")


def calcular_Q(bf_cm, tf_cm, h_alma_cm, tw_cm, A_cm2, fy_MPa, E_GPa=200):
    """Fator de flambagem local Q = Qs*Qa com as simplificações declaradas."""
    for nome, valor in dict(bf=bf_cm, tf=tf_cm, h_alma=h_alma_cm, tw=tw_cm,
                            A=A_cm2, fy=fy_MPa).items():
        if valor is None or float(valor) <= 0:
            raise ValueError(f"{nome} deve ser > 0")
    E_MPa = E_GPa * 1000
    raiz = math.sqrt(E_MPa / fy_MPa)

    lam_f = bf_cm / (2 * tf_cm)
    lim_f1, lim_f2 = 0.56 * raiz, 1.03 * raiz
    if lam_f <= lim_f1:
        Qs, regime_mesa = 1.0, "mesa compacta p/ compressão (Qs=1)"
    elif lam_f <= lim_f2:
        Qs = 1.415 - 0.74 * lam_f * math.sqrt(fy_MPa / E_MPa)
        regime_mesa = "mesa não compacta (Qs pela reta declarada)"
    else:
        Qs = 0.69 * E_MPa / (fy_MPa * lam_f ** 2)
        regime_mesa = "mesa esbelta (Qs pela hipérbole declarada)"
    Qs = min(Qs, 1.0)

    lam_w = h_alma_cm / tw_cm
    lim_w = 1.49 * raiz
    if lam_w <= lim_w:
        Qa, A_ef = 1.0, A_cm2
        regime_alma = "alma compacta p/ compressão (Qa=1)"
    else:
        be_sobre_h = lim_w / lam_w
        A_ef = A_cm2 - (h_alma_cm * tw_cm) * (1 - be_sobre_h)
        if A_ef <= 0:
            raise ValueError("área efetiva <= 0: alma esbelta demais para "
                             "esta simplificação declarada")
        Qa = A_ef / A_cm2
        regime_alma = "alma esbelta (Qa por largura efetiva simplificada)"

    return {"lambda_mesa": round(lam_f, 2), "limite_mesa_Qs1": round(lim_f1, 2),
            "Qs": round(Qs, 3), "regime_mesa": regime_mesa,
            "lambda_alma": round(lam_w, 2), "limite_alma_Qa1": round(lim_w, 2),
            "Qa": round(Qa, 3), "A_efetiva_cm2": round(A_ef, 1),
            "regime_alma": regime_alma, "Q": round(Qs * Qa, 3),
            "_Q_exato": Qs * Qa}


def verificar(A_cm2, rx_cm, ry_cm, KLx_m, KLy_m, bf_cm, tf_cm, h_alma_cm,
              tw_cm, Zx_cm3, Zy_cm3, fy_MPa, N_Sd_kN, Mx_Sd_kNm,
              My_Sd_kNm=0.0, E_GPa=200):
    """Triagem preliminar de flexo-compressão. Unidades: cm, m, MPa, kN, kN·m."""
    for nome, valor in dict(A=A_cm2, rx=rx_cm, ry=ry_cm, KLx=KLx_m, KLy=KLy_m,
                            Zx=Zx_cm3, Zy=Zy_cm3, fy=fy_MPa).items():
        if valor is None or float(valor) <= 0:
            raise ValueError(f"{nome} deve ser > 0")
    if N_Sd_kN < 0 or Mx_Sd_kNm < 0 or My_Sd_kNm < 0:
        raise ValueError("N_Sd, Mx_Sd e My_Sd devem ser >= 0 (módulos)")

    q = calcular_Q(bf_cm, tf_cm, h_alma_cm, tw_cm, A_cm2, fy_MPa, E_GPa)
    Q = q.pop("_Q_exato")  # cálculo interno sem arredondamento; exibição arredonda

    def _Ne(r_cm, KL_m):
        I_cm4 = A_cm2 * r_cm ** 2
        return math.pi ** 2 * (E_GPa * 1e9) * (I_cm4 * 1e-8) / KL_m ** 2 / 1000

    Ne_x, Ne_y = _Ne(rx_cm, KLx_m), _Ne(ry_cm, KLy_m)
    Ne = min(Ne_x, Ne_y)
    if N_Sd_kN >= Ne_x or N_Sd_kN >= Ne_y:
        raise ValueError("N_Sd >= Ne em algum plano: instabilidade elástica; "
                         "amplificação B1 sem sentido nesta triagem")
    N_pl = Q * A_cm2 * fy_MPa * 0.1
    lam0 = math.sqrt(N_pl / Ne)
    chi = 0.658 ** (lam0 ** 2) if lam0 <= 1.5 else 0.877 / lam0 ** 2
    Nc_Rd = chi * N_pl / 1.10

    Mx_Rd = Zx_cm3 * fy_MPa / 1000 / 1.10
    My_Rd = Zy_cm3 * fy_MPa / 1000 / 1.10
    B1x = 1 / (1 - N_Sd_kN / Ne_x)
    B1y = 1 / (1 - N_Sd_kN / Ne_y)
    Mx_amp, My_amp = B1x * Mx_Sd_kNm, B1y * My_Sd_kNm

    razao_N = N_Sd_kN / Nc_Rd
    soma_M = Mx_amp / Mx_Rd + My_amp / My_Rd
    if razao_N >= 0.2:
        util, ramo = razao_N + 8 / 9 * soma_M, "N/Nc >= 0,2"
    else:
        util, ramo = razao_N / 2 + soma_M, "N/Nc < 0,2"

    esb_x, esb_y = KLx_m * 100 / rx_cm, KLy_m * 100 / ry_cm
    alertas = []
    if max(esb_x, esb_y) > 200:
        alertas.append("KL/r > 200: conferir limite de esbeltez na norma vigente.")
    if Q < 1:
        alertas.append("Q < 1: há redução por flambagem local nesta triagem.")

    return {**q,
            "Ne_x_kN": round(Ne_x, 1), "Ne_y_kN": round(Ne_y, 1),
            "eixo_governante": "x" if Ne_x <= Ne_y else "y",
            "esbeltez_x": round(esb_x, 1), "esbeltez_y": round(esb_y, 1),
            "N_pl_Q_kN": round(N_pl, 1), "lambda0": round(lam0, 3),
            "chi": round(chi, 3), "Nc_Rd_kN": round(Nc_Rd, 1),
            "N_Sd_kN": N_Sd_kN, "razao_N_Nc": round(razao_N, 3),
            "Mx_Rd_kNm": round(Mx_Rd, 1), "My_Rd_kNm": round(My_Rd, 1),
            "B1x": round(B1x, 3), "B1y": round(B1y, 3),
            "Mx_amplificado_kNm": round(Mx_amp, 1),
            "My_amplificado_kNm": round(My_amp, 1),
            "ramo_interacao": ramo,
            "utilizacao_interacao": round(util, 3),
            "passa_preliminar": util <= 1,
            "alertas": alertas, "aviso": AVISO}


if __name__ == "__main__":
    # Caso FICTÍCIO: perfil soldado fictício coerente aprox. — mesas
    # 30x0,95 cm, alma 28x0,8 cm => A=79,4 cm2, rx=13,0 cm, ry=7,34 cm,
    # Zx=982 cm3, Zy=432 cm3 (valores fictícios de triagem); fy=345 MPa;
    # KLx=KLy=4,5 m; N_Sd=750 kN, Mx_Sd=110 kN·m, My_Sd=15 kN·m.
    resultado = verificar(79.4, 13.0, 7.34, 4.5, 4.5, 30.0, 0.95, 28.0, 0.8,
                          982, 432, 345, 750, 110, My_Sd_kNm=15)
    for chave, valor in resultado.items():
        print(f"{chave}: {valor}")
