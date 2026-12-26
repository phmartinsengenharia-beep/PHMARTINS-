"""Ligação parafusada v0 — cisalhamento do parafuso + esmagamento da
chapa, modelo simplificado declarado (cross-check PHM).

Análise preliminar/cross-check, conferir com responsável técnico.
NÃO é laudo, projeto aprovado nem responsabilidade técnica.
Hipóteses e oráculo manual: SPEC.md. Só biblioteca padrão."""
import math

AVISO = ("Análise preliminar/cross-check (cisalhamento + esmagamento "
         "simplificados). Conferir com responsável técnico. Não é laudo "
         "nem projeto aprovado.")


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


def _inteiro_positivo(v, campo):
    if isinstance(v, bool):
        raise ValueError(f"{campo} deve ser inteiro > 0: {v!r}")
    try:
        if int(v) != v or v <= 0:
            raise ValueError
    except (TypeError, ValueError):
        raise ValueError(f"{campo} deve ser inteiro > 0: {v!r}")
    return int(v)


def area_parafuso_mm2(d_mm):
    d = _positivo(d_mm, "d_mm")
    return math.pi * d ** 2 / 4.0


def _resistencia_impl(d_mm, fu_parafuso_MPa, t_chapa_mm,
                            fu_chapa_MPa, planos_cisalhamento=1,
                            gamma=1.35):
    """Modelo simplificado DECLARADO (não é transcrição da NBR 8800):
    cisalhamento  F_Rd = planos x 0,40.fu_parafuso.A / gamma
    esmagamento   F_Rd = 2,4.d.t.fu_chapa / gamma   (por chapa crítica)
    Área bruta do fuste (rosca fora do plano de corte — hipótese).
    Retorna as duas resistências [kN] e qual governa."""
    d = _positivo(d_mm, "d_mm")
    fu_p = _positivo(fu_parafuso_MPa, "fu_parafuso_MPa")
    t = _positivo(t_chapa_mm, "t_chapa_mm")
    fu_c = _positivo(fu_chapa_MPa, "fu_chapa_MPa")
    planos = _inteiro_positivo(planos_cisalhamento, "planos_cisalhamento")
    g = _positivo(gamma, "gamma")
    if g < 1.0:
        raise ValueError("gamma deve ser >= 1,0 (coeficiente de segurança)")

    A = area_parafuso_mm2(d)                       # mm²
    # MPa = N/mm²; MPa x mm² = N; /1000 = kN
    F_cis_kN = planos * 0.40 * fu_p * A / g / 1000.0
    F_esm_kN = 2.4 * d * t * fu_c / g / 1000.0
    governa = "cisalhamento" if F_cis_kN <= F_esm_kN else "esmagamento"

    alertas = []
    if not (10 <= d <= 40):
        alertas.append("d fora da faixa típica (10–40 mm) — confira se "
                       "está em mm, não em cm/polegada.")
    if t / d < 0.3:
        alertas.append("Chapa fina em relação ao parafuso (t/d < 0,3): "
                       "esmagamento/rasgamento tendem a governar; conferir.")
    if fu_p < fu_c:
        alertas.append("fu do parafuso < fu da chapa: incomum — confira "
                       "os materiais declarados.")

    return {"d_mm": d, "area_mm2": A, "planos_cisalhamento": planos,
            "F_Rd_cisalhamento_kN": F_cis_kN,
            "F_Rd_esmagamento_kN": F_esm_kN,
            "F_Rd_por_parafuso_kN": min(F_cis_kN, F_esm_kN),
            "governa": governa, "alertas": alertas, "aviso": AVISO}


def dimensionar(Vd_kN, d_mm, fu_parafuso_MPa, t_chapa_mm, fu_chapa_MPa,
                planos_cisalhamento=1, gamma=1.35):
    """Nº de parafusos p/ esforço de cálculo Vd (cisalhamento puro,
    distribuição uniforme suposta — sem excentricidade/momento)."""
    Vd = _positivo(Vd_kN, "Vd_kN")
    r = resistencia_por_parafuso(d_mm, fu_parafuso_MPa, t_chapa_mm,
                                 fu_chapa_MPa, planos_cisalhamento, gamma)
    F = r["F_Rd_por_parafuso_kN"]
    n = math.ceil(Vd / F)
    r.update({"Vd_kN": Vd, "n_parafusos": n,
              "capacidade_grupo_kN": n * F,
              "utilizacao": Vd / (n * F)})
    if n == 1:
        r["alertas"].append("1 parafuso só: ligação sem redundância — "
                            "na prática usam-se no mínimo 2; conferir.")
    return r


def resistencia_por_parafuso(*args, **kwargs):
    try:
        return _resistencia_impl(*args, **kwargs)
    except OverflowError:
        raise ValueError("Resultado fora da faixa calculável — confira as unidades de entrada")

if __name__ == "__main__":
    # Exemplo principal fictício do SPEC (oráculo manual).
    r = dimensionar(Vd_kN=250, d_mm=19, fu_parafuso_MPa=825,
                    t_chapa_mm=9.5, fu_chapa_MPa=400)
    print(f"A={r['area_mm2']:.1f} mm2 | cisalhamento="
          f"{r['F_Rd_cisalhamento_kN']:.1f} kN | esmagamento="
          f"{r['F_Rd_esmagamento_kN']:.1f} kN | governa={r['governa']} | "
          f"n={r['n_parafusos']} parafusos | capacidade="
          f"{r['capacidade_grupo_kN']:.1f} kN | utilizacao="
          f"{r['utilizacao']:.3f}")
    print(AVISO)
