"""Viga mista v2 — verificação preliminar/cross-check. NÃO é projeto aprovado,
NÃO é laudo e NÃO transfere responsabilidade técnica. Dados do exemplo são fictícios.

Novidades vs v1: FLT e FLM preliminares declaradas, interação parcial de
conectores e fluência simplificada por módulo efetivo.

SIMPLIFICAÇÕES E COEFICIENTES DECLARADOS (conferir sempre o texto vigente das
normas aplicáveis, ex. NBR 8800 / NBR 6118, antes de qualquer uso real):
- Flexão composta: bloco plástico de concreto 0,85*fck, sem armadura da laje,
  gamma de flexão 1,10 (como na v1). Interação total: C = min(fy*A_aço,
  0,85*fck*b_ef*h_laje).
- Interação parcial: grau eta (0 < eta <= 1) informado pelo usuário.
  Momento resistente por interpolação linear declarada entre o perfil isolado
  (M_a = min(Mp, M_n,FLM)) e a interação total (M_total):
      M_Rk(eta) = M_a + eta*(M_total - M_a).
  É aproximação preliminar; não substitui o equilíbrio da seção com linha
  neutra no perfil, nem os limites normativos de grau mínimo de interação.
  eta < 0,5 gera alerta (fora do âmbito pretendido desta triagem).
- Conectores (stud): Qn = min(0,5*A_sc*sqrt(fck*Ec), A_sc*fu_stud), gamma 1,25.
  Número por metade do vão = teto(eta*C / (Qn/1,25)); total = 2x (simetria e
  momento máximo no meio do vão declarados). eta_realizado usa a resistência
  de cálculo dos studs efetivamente arredondados para cima.
- FLM (flambagem local da mesa), perfil isolado: lambda_f = bf/(2*tf);
  lambda_p = 0,38*sqrt(E/fy); lambda_r = 1,00*sqrt(E/fy); Mr = 0,7*fy*Sx.
  lambda <= lambda_p: M_n = Mp. Entre: interpolação linear Mp -> Mr.
  lambda > lambda_r: M_n = Sx*0,69*E/lambda_f^2 (kc = 1 declarado).
- FLT (flambagem lateral com torção), fase de construção com perfil isolado
  (antes de a laje travar a mesa superior; momento positivo final pressupõe
  mesa superior travada pela laje — momento negativo NÃO é verificado):
  Lp = 1,76*ry*sqrt(E/fy); Lr = pi*ry*sqrt(E/(0,7*fy)) (fórmula simplificada
  declarada, sem J/Cw/rts da formulação completa).
  Lb <= Lp: M_n = Mp. Lp < Lb <= Lr: Cb*[Mp - (Mp-Mr)*(Lb-Lp)/(Lr-Lp)],
  limitado a Mp. Lb > Lr: M_n = Cb*pi^2*E*Sx/(Lb/ry)^2, limitado a Mp
  (ignora o termo de torção de Saint-Venant/empenamento: simplificação
  declarada, a conferir). M_Rd = M_n/1,10 nos dois casos.
- Fluência simplificada: módulo efetivo Ec,ef = Ec/(1+phi), com
  Ec = 5600*sqrt(fck) MPa e phi informado (fictício no exemplo). Coeficiente
  modular de longa duração n_LT = n*(1+phi). Flecha permanente sustentada com
  a inércia transformada de longa duração; flecha variável de curta duração
  com a inércia transformada imediata. Sem retração, sem fissuração, sem
  efeito da interação parcial na rigidez (flecha pode ser subestimada).
- Cisalhamento do perfil como na v1: V_Rd = 0,6*fy*d*tw/1,10.
- Limite de flecha L/350 é apenas referência declarada de triagem.
"""
import math

AVISO = ("Verificação preliminar/cross-check. Não é projeto aprovado nem laudo; "
         "não substitui projeto estrutural com responsabilidade técnica.")


def _positivo(nome, valor):
    if valor is None or float(valor) <= 0:
        raise ValueError(f"{nome} deve ser > 0")
    return float(valor)


def _inercia_transformada(A_cm2, d_cm, Ix_cm4, h_laje_cm, b_ef_cm, n_mod):
    """Seção transformada concreto->aço equivalente (como na v1)."""
    b_tr = b_ef_cm / n_mod
    A_c = b_tr * h_laje_cm
    y_bar = (A_c * h_laje_cm / 2 + A_cm2 * (h_laje_cm + d_cm / 2)) / (A_c + A_cm2)
    I_tr = (b_tr * h_laje_cm ** 3 / 12 + A_c * (y_bar - h_laje_cm / 2) ** 2
            + Ix_cm4 + A_cm2 * (h_laje_cm + d_cm / 2 - y_bar) ** 2)
    return I_tr


def _flecha_mm(w_kN_m, vao_m, E_GPa, I_cm4):
    return 5 * (w_kN_m * 1000) * vao_m ** 4 / (384 * E_GPa * 1e9 * I_cm4 * 1e-8) * 1000


def verificar(A_cm2, d_cm, Ix_cm4, tw_cm, bf_cm, tf_cm, ry_cm, Zx_cm3,
              fy_MPa, h_laje_cm, b_ef_cm, fck_MPa, vao_m, w_kN_m, *,
              eta_interacao, Lb_construcao_m, w_construcao_kN_m,
              w_perm_serv_kN_m, w_var_serv_kN_m,
              Cb=1.0, phi_fluencia=2.0, d_stud_mm=19, fu_stud_MPa=415,
              E_GPa=200):
    """Triagem preliminar de viga mista. Unidades: cm, MPa, m, kN, kN/m.

    w_kN_m: carga de cálculo final; w_construcao_kN_m: carga de cálculo na fase
    de construção (perfil isolado, para FLT/FLM); w_perm_serv/w_var_serv:
    parcelas de serviço permanente sustentada e variável (para fluência).
    """
    for nome, valor in dict(A=A_cm2, d=d_cm, Ix=Ix_cm4, tw=tw_cm, bf=bf_cm,
                            tf=tf_cm, ry=ry_cm, Zx=Zx_cm3, fy=fy_MPa,
                            h_laje=h_laje_cm, b_ef=b_ef_cm, fck=fck_MPa,
                            vao=vao_m, w=w_kN_m, Lb=Lb_construcao_m,
                            w_construcao=w_construcao_kN_m, Cb=Cb).items():
        _positivo(nome, valor)
    if not (0 < eta_interacao <= 1):
        raise ValueError("eta_interacao deve estar em (0, 1]")
    if phi_fluencia < 0:
        raise ValueError("phi_fluencia deve ser >= 0")
    if w_perm_serv_kN_m < 0 or w_var_serv_kN_m < 0:
        raise ValueError("cargas de serviço devem ser >= 0")
    alertas = []
    if eta_interacao < 0.5:
        alertas.append("eta < 0,5: fora do âmbito pretendido desta triagem; "
                       "conferir grau mínimo de interação na norma vigente.")
    if Cb > 3.0:
        alertas.append("Cb > 3,0: valor incomum; conferir o cálculo de Cb.")

    E_MPa = E_GPa * 1000
    Sx_cm3 = 2 * Ix_cm4 / d_cm
    Mp_kNm = Zx_cm3 * fy_MPa / 1000
    Mr_kNm = 0.7 * fy_MPa * Sx_cm3 / 1000
    M_Sd_construcao = w_construcao_kN_m * vao_m ** 2 / 8

    # --- FLM preliminar (perfil isolado) ---
    lam_f = bf_cm / (2 * tf_cm)
    lam_p = 0.38 * math.sqrt(E_MPa / fy_MPa)
    lam_r = 1.00 * math.sqrt(E_MPa / fy_MPa)
    if lam_f <= lam_p:
        Mn_flm, regime_flm = Mp_kNm, "mesa compacta (lambda <= lambda_p)"
    elif lam_f <= lam_r:
        Mn_flm = Mp_kNm - (Mp_kNm - Mr_kNm) * (lam_f - lam_p) / (lam_r - lam_p)
        regime_flm = "mesa não compacta (lambda_p < lambda <= lambda_r)"
    else:
        Mn_flm = min(Mp_kNm, Sx_cm3 * 0.69 * E_MPa / lam_f ** 2 / 1000)
        regime_flm = "mesa esbelta (lambda > lambda_r)"
    MRd_flm = Mn_flm / 1.10

    # --- FLT preliminar (construção, perfil isolado) ---
    Lp_m = 1.76 * ry_cm * math.sqrt(E_MPa / fy_MPa) / 100
    Lr_m = math.pi * ry_cm * math.sqrt(E_MPa / (0.7 * fy_MPa)) / 100
    Lb = Lb_construcao_m
    if Lb <= Lp_m:
        Mn_flt, regime_flt = Mp_kNm, "Lb <= Lp (sem redução por FLT)"
    elif Lb <= Lr_m:
        Mn_flt = min(Mp_kNm, Cb * (Mp_kNm - (Mp_kNm - Mr_kNm)
                                   * (Lb - Lp_m) / (Lr_m - Lp_m)))
        regime_flt = "Lp < Lb <= Lr (interpolação inelástica declarada)"
    else:
        Mn_flt = min(Mp_kNm, Cb * math.pi ** 2 * E_MPa * Sx_cm3
                     / (Lb * 100 / ry_cm) ** 2 / 1000)
        regime_flt = "Lb > Lr (elástica simplificada, sem J/Cw)"
    MRd_flt = Mn_flt / 1.10

    # --- Flexão composta com interação parcial ---
    T_kN = fy_MPa * A_cm2 * 0.1
    Cmax_kN = 0.85 * fck_MPa * b_ef_cm * h_laje_cm * 0.1
    C_kN = min(T_kN, Cmax_kN)
    a_cm = C_kN / (0.85 * fck_MPa * b_ef_cm * 0.1)
    z_cm = h_laje_cm - a_cm / 2 + d_cm / 2
    M_total_Rk = C_kN * z_cm / 100
    M_a_Rk = min(Mp_kNm, Mn_flm)
    M_parcial_Rk = M_a_Rk + eta_interacao * (M_total_Rk - M_a_Rk)
    M_Rd = M_parcial_Rk / 1.10
    M_Sd = w_kN_m * vao_m ** 2 / 8

    # --- Conectores para o grau eta pedido ---
    Ec_MPa = 5600 * math.sqrt(fck_MPa)
    A_sc_mm2 = math.pi * d_stud_mm ** 2 / 4
    Qn_kN = min(0.5 * A_sc_mm2 * math.sqrt(fck_MPa * Ec_MPa),
                A_sc_mm2 * fu_stud_MPa) / 1000
    n_studs_meio = math.ceil(eta_interacao * C_kN / (Qn_kN / 1.25))
    eta_realizado = n_studs_meio * (Qn_kN / 1.25) / C_kN

    # --- Fluência simplificada (módulo efetivo) e flechas ---
    n_mod = E_MPa / Ec_MPa
    Ec_ef_MPa = Ec_MPa / (1 + phi_fluencia)
    n_LT = n_mod * (1 + phi_fluencia)
    I_curta = _inercia_transformada(A_cm2, d_cm, Ix_cm4, h_laje_cm, b_ef_cm, n_mod)
    I_longa = _inercia_transformada(A_cm2, d_cm, Ix_cm4, h_laje_cm, b_ef_cm, n_LT)
    flecha_imediata = _flecha_mm(w_perm_serv_kN_m + w_var_serv_kN_m,
                                 vao_m, E_GPa, I_curta)
    flecha_longa = (_flecha_mm(w_perm_serv_kN_m, vao_m, E_GPa, I_longa)
                    + _flecha_mm(w_var_serv_kN_m, vao_m, E_GPa, I_curta))
    limite_flecha = vao_m * 1000 / 350

    # --- Cisalhamento do perfil (como na v1) ---
    V_Rd = 0.6 * fy_MPa * (d_cm * tw_cm) * 0.1 / 1.10
    V_Sd = w_kN_m * vao_m / 2

    util_flexao = M_Sd / M_Rd
    util_flt = M_Sd_construcao / MRd_flt
    util_flm = M_Sd_construcao / MRd_flm
    util_cis = V_Sd / V_Rd
    util_flecha = flecha_longa / limite_flecha
    return {
        "M_Rd_parcial_kNm": round(M_Rd, 1), "M_Sd_kNm": round(M_Sd, 1),
        "util_flexao_parcial": round(util_flexao, 3),
        "eta_interacao": eta_interacao,
        "eta_realizado_design": round(eta_realizado, 3),
        "M_total_Rk_kNm": round(M_total_Rk, 1), "M_a_Rk_kNm": round(M_a_Rk, 1),
        "Qn_stud_kN": round(Qn_kN, 1),
        "n_studs_por_meio_vao": n_studs_meio, "n_studs_total": 2 * n_studs_meio,
        "lambda_mesa": round(lam_f, 2), "lambda_p_mesa": round(lam_p, 2),
        "regime_FLM": regime_flm, "M_Rd_FLM_kNm": round(MRd_flm, 1),
        "util_FLM_construcao": round(util_flm, 3),
        "Lp_m": round(Lp_m, 2), "Lr_m": round(Lr_m, 2),
        "regime_FLT": regime_flt, "M_Rd_FLT_kNm": round(MRd_flt, 1),
        "M_Sd_construcao_kNm": round(M_Sd_construcao, 1),
        "util_FLT_construcao": round(util_flt, 3),
        "Ec_MPa": round(Ec_MPa), "Ec_efetivo_MPa": round(Ec_ef_MPa),
        "phi_fluencia": phi_fluencia,
        "n_modular_curta": round(n_mod, 2), "n_modular_longa": round(n_LT, 2),
        "I_curta_cm4": round(I_curta), "I_longa_cm4": round(I_longa),
        "flecha_imediata_mm": round(flecha_imediata, 2),
        "flecha_longa_duracao_mm": round(flecha_longa, 2),
        "limite_L_350_mm": round(limite_flecha, 2),
        "util_flecha_longa": round(util_flecha, 3),
        "V_Rd_kN": round(V_Rd, 1), "V_Sd_kN": round(V_Sd, 1),
        "util_cisalhamento": round(util_cis, 3),
        "passa_preliminar": all(u <= 1 for u in
                                (util_flexao, util_flt, util_flm,
                                 util_cis, util_flecha)),
        "alertas": alertas, "aviso": AVISO,
    }


if __name__ == "__main__":
    # Caso FICTÍCIO (mesma base da v1): perfil aprox. W310x38,7 com
    # bf=16,5 cm, tf=0,97 cm, ry=3,9 cm, Zx=630 cm3 (valores fictícios de
    # triagem); laje 12 cm, b_ef=200 cm, fck=30 MPa, vão 8 m, w=25 kN/m;
    # eta=0,75; construção com Lb=2,0 m e w_construcao=8 kN/m;
    # serviço: permanente sustentada 12 + variável 6 kN/m; phi=2,0.
    resultado = verificar(
        49.7, 31.0, 8510, 0.67, 16.5, 0.97, 3.9, 630,
        345, 12, 200, 30, 8, 25,
        eta_interacao=0.75, Lb_construcao_m=2.0, w_construcao_kN_m=8,
        w_perm_serv_kN_m=12, w_var_serv_kN_m=6, phi_fluencia=2.0)
    for chave, valor in resultado.items():
        print(f"{chave}: {valor}")
