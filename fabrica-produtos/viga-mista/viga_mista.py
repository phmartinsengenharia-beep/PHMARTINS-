"""Viga mista aço+concreto v0 — seção transformada elástica (cross-check PHM).

Análise preliminar/cross-check, conferir com responsável técnico.
NÃO é laudo, projeto aprovado nem responsabilidade técnica.
Hipóteses e oráculo manual: SPEC.md. Só biblioteca padrão.
Unidades estão no nome de cada variável (cm, m, kN, MPa, GPa)."""
import math

AVISO = ("Análise preliminar/cross-check (seção transformada elástica, "
         "interação total suposta). Conferir com responsável técnico. "
         "Não é laudo nem projeto aprovado.")


def _positivo(v, campo):
    if isinstance(v, bool) or v is None:
        raise ValueError(f"{campo} inválido: {v!r}")
    try:
        x = float(v)
    except (TypeError, ValueError):
        raise ValueError(f"{campo} inválido: {v!r}")
    if not math.isfinite(x) or x <= 0:
        raise ValueError(f"{campo} deve ser número finito > 0: {v!r}")
    return x


def largura_efetiva_simplificada_m(vao_m, espacamento_m):
    """b_ef simplificada DECLARADA (não é a regra completa da NBR 8800):
    b_ef = min(espaçamento entre vigas, vão/4) para viga interna."""
    L = _positivo(vao_m, "vao_m")
    s = _positivo(espacamento_m, "espacamento_m")
    return min(s, L / 4.0)


def _analisar_impl(A_aco_cm2, d_aco_cm, I_aco_cm4, h_laje_cm, b_ef_cm,
             E_aco_GPa, E_conc_GPa, vao_m, w_kN_m, m_kg_m):
    """Seção transformada (concreto -> aço equivalente, b_tr = b_ef/n,
    n = E_aco/E_conc), tensões elásticas sob M = w·L²/8 (biapoiada, carga
    uniforme), flecha 5·w·L⁴/(384·E·I_tr) e f = (π/2)·sqrt(E·I_tr/(m·L⁴)).
    w e m são declarados por quem usa (incluir peso próprio no w)."""
    Aa = _positivo(A_aco_cm2, "A_aco_cm2")
    d = _positivo(d_aco_cm, "d_aco_cm")
    Ia = _positivo(I_aco_cm4, "I_aco_cm4")
    h = _positivo(h_laje_cm, "h_laje_cm")
    b_ef = _positivo(b_ef_cm, "b_ef_cm")
    Ea = _positivo(E_aco_GPa, "E_aco_GPa")
    Ec = _positivo(E_conc_GPa, "E_conc_GPa")
    L = _positivo(vao_m, "vao_m")
    w = _positivo(w_kN_m, "w_kN_m")
    m = _positivo(m_kg_m, "m_kg_m")
    if Ec >= Ea:
        raise ValueError("E_conc_GPa deve ser < E_aco_GPa (n = Ea/Ec > 1)")

    n = Ea / Ec
    b_tr = b_ef / n                       # cm, largura transformada
    A_c_tr = b_tr * h                     # cm²
    y_aco = d / 2.0                       # cm da face inferior do aço
    y_conc = d + h / 2.0                  # cm da face inferior do aço
    y_bar = (Aa * y_aco + A_c_tr * y_conc) / (Aa + A_c_tr)  # linha neutra
    altura_total = d + h
    I_tr = (Ia + Aa * (y_bar - y_aco) ** 2
            + b_tr * h ** 3 / 12.0 + A_c_tr * (y_conc - y_bar) ** 2)  # cm⁴

    M_kNm = w * L ** 2 / 8.0
    M_kNcm = M_kNm * 100.0
    # σ = M·y/I  [kN/cm²] -> MPa multiplica por 10 (1 kN/cm² = 10 MPa)
    sigma_aco_inf_MPa = M_kNcm * y_bar / I_tr * 10.0
    sigma_aco_sup_MPa = M_kNcm * abs(d - y_bar) / I_tr * 10.0
    # concreto: tensão real = tensão da seção transformada / n
    sigma_conc_topo_MPa = M_kNcm * (altura_total - y_bar) / I_tr * 10.0 / n

    E_Pa = Ea * 1e9
    I_m4 = I_tr * 1e-8                    # 1 cm⁴ = 1e-8 m⁴
    flecha_mm = 5.0 * (w * 1000.0) * L ** 4 / (384.0 * E_Pa * I_m4) * 1000.0
    f_hz = (math.pi / 2.0) * math.sqrt(E_Pa * I_m4 / (m * L ** 4))

    alertas = []
    if y_bar > d:
        alertas.append("Linha neutra dentro da laje: parte do concreto "
                       "abaixo dela traciona — modelo não fissurado "
                       "superestima rigidez; conferir.")
    if not (5 <= d <= 120 and 5 <= h <= 40):
        alertas.append("d ou h fora da faixa típica (d 5–120 cm, h 5–40 cm) "
                       "— confira se estão em cm, não em mm/m.")
    # raio de giração do perfil ~0,35–0,45·d num I típico; fora de
    # 0,2–0,6·d é quase certamente unidade errada (ex.: Ia em m⁴)
    if not (0.2 <= math.sqrt(Ia / Aa) / d <= 0.6):
        alertas.append("Ia incompatível com Aa e d (raio de giração fora "
                       "de 0,2–0,6·d) — confira se Ia está em cm⁴, "
                       "não em m⁴.")
    if not (100 <= I_tr <= 1e6):
        alertas.append("I_tr fora da faixa típica (100–1e6 cm⁴) — confira "
                       "unidades (cm⁴, não m⁴).")
    if flecha_mm > L * 1000.0 / 100.0:
        alertas.append("Flecha > L/100: implausível p/ piso — confira w, "
                       "vão e unidades antes de usar.")
    if f_hz > 50:
        alertas.append(f"f={f_hz:.1f} Hz implausível p/ piso — provável "
                       "erro de unidade; não usar.")

    for nome, valor in [("I_tr", I_tr), ("flecha", flecha_mm), ("f", f_hz)]:
        if not math.isfinite(valor):
            raise ValueError(f"{nome} fora da faixa calculável — confira "
                             "as unidades de entrada")

    return {
        "n_Ea_sobre_Ec": n,
        "b_transformada_cm": b_tr,
        "A_conc_transformada_cm2": A_c_tr,
        "y_linha_neutra_da_base_cm": y_bar,
        "altura_total_cm": altura_total,
        "I_transformada_cm4": I_tr,
        "I_transformada_m4": I_m4,
        "M_kNm": M_kNm,
        "sigma_aco_fibra_inferior_MPa": sigma_aco_inf_MPa,
        "sigma_aco_fibra_superior_MPa": sigma_aco_sup_MPa,
        "sigma_conc_topo_MPa": sigma_conc_topo_MPa,
        "flecha_mm": flecha_mm,
        "flecha_L_sobre": (L * 1000.0 / flecha_mm) if flecha_mm else None,
        "limite_L_250_mm": L * 1000.0 / 250.0,
        "limite_L_350_mm": L * 1000.0 / 350.0,
        "f_natural_Hz": f_hz,
        "alertas": alertas,
        "aviso": AVISO,
    }


def analisar(*args, **kwargs):
    try:
        return _analisar_impl(*args, **kwargs)
    except OverflowError:
        raise ValueError("Resultado fora da faixa calculável — confira as unidades de entrada")

if __name__ == "__main__":
    # Exemplo principal fictício do SPEC (oráculo manual).
    b_ef = largura_efetiva_simplificada_m(8.0, 2.4) * 100  # 200 cm
    r = analisar(A_aco_cm2=50, d_aco_cm=40, I_aco_cm4=15000, h_laje_cm=10,
                 b_ef_cm=b_ef, E_aco_GPa=200, E_conc_GPa=20, vao_m=8,
                 w_kN_m=25, m_kg_m=800)
    for k, v in r.items():
        print(k, "=", v)
