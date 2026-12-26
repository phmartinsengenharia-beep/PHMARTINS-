"""Perfil de aço / quantitativo v0 — verificação elástica simplificada
de flexão + flecha e quantitativo de grelha (cross-check PHM).

Análise preliminar/cross-check, conferir com responsável técnico.
NÃO é laudo, projeto aprovado nem responsabilidade técnica.
Tabela de perfis FICTÍCIA-mas-realista: conferir sempre no catálogo
vigente do fabricante (Gerdau/Açominas/ArcelorMittal) antes de qualquer
uso. Hipóteses e oráculo manual: SPEC.md. Só biblioteca padrão."""
import math

AVISO = ("Análise preliminar/cross-check (flexão elástica simplificada, "
         "sem flambagem). Conferir com responsável técnico e com o "
         "catálogo vigente do fabricante. Não é laudo nem projeto aprovado.")

# nome: (d_cm, A_cm2, Ix_cm4) — valores fictícios-mas-realistas, a conferir
# em catálogo. Massa e Wx são DERIVADOS (consistência interna garantida):
# massa = A x 0,785 kg/m (7850 kg/m3); Wx = 2.Ix/d.
_TABELA = {
    "W200x26": (20.6, 33.1, 3800),
    "W250x32": (25.7, 41.3, 5700),
    "W310x39": (31.0, 49.7, 8500),
    "W360x51": (35.5, 64.9, 14100),
    "W410x60": (40.6, 76.4, 21600),
    "W460x74": (45.9, 94.3, 33400),
    "W530x92": (52.5, 117.7, 55200),
}
RHO_ACO_KG_M3 = 7850.0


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


def perfil(nome):
    if nome not in _TABELA:
        raise ValueError(f"Perfil desconhecido: {nome!r} "
                         f"(tabela v0: {sorted(_TABELA)})")
    d, A, Ix = _TABELA[nome]
    return {"nome": nome, "d_cm": d, "A_cm2": A, "Ix_cm4": Ix,
            "massa_kg_m": A * RHO_ACO_KG_M3 * 1e-4, "Wx_cm3": 2 * Ix / d}


def tabela():
    return [perfil(n) for n in _TABELA]


def _verificar_impl(nome, vao_m, w_calculo_kN_m, w_servico_kN_m,
              fy_MPa=345.0, gamma=1.10, E_GPa=200.0):
    """Flexão elástica: sigma = M/Wx vs fy/gamma (gamma DECLARADO,
    simplificado). Flecha elástica biapoiada carga uniforme com w de
    serviço, comparada a L/250 e L/350. w deve incluir peso próprio.
    NÃO verifica flambagem (FLT/FLM/FLA), cisalhamento nem ligações."""
    p = perfil(nome)
    L = _positivo(vao_m, "vao_m")
    wd = _positivo(w_calculo_kN_m, "w_calculo_kN_m")
    ws = _positivo(w_servico_kN_m, "w_servico_kN_m")
    fy = _positivo(fy_MPa, "fy_MPa")
    g = _positivo(gamma, "gamma")
    E = _positivo(E_GPa, "E_GPa") * 1e9
    if g < 1.0:
        raise ValueError("gamma deve ser >= 1,0 (coeficiente de segurança)")

    M_kNm = wd * L ** 2 / 8.0
    sigma_MPa = M_kNm * 100.0 / p["Wx_cm3"] * 10.0  # kN/cm2 -> MPa
    sigma_adm_MPa = fy / g
    flecha_mm = (5.0 * ws * 1000.0 * L ** 4
                 / (384.0 * E * p["Ix_cm4"] * 1e-8) * 1000.0)

    alertas = []
    if ws > wd:
        alertas.append("w_servico > w_calculo: confira se não trocou "
                       "as cargas (serviço costuma ser menor).")
    if L / (p["d_cm"] / 100.0) > 30:
        alertas.append("Vão/altura > 30: esbeltez alta p/ viga de piso — "
                       "flecha/vibração tendem a governar; conferir.")
    if flecha_mm > L * 1000.0 / 100.0:
        alertas.append("Flecha > L/100: implausível — confira unidades.")

    return {
        "perfil": p, "vao_m": L, "M_kNm": M_kNm,
        "sigma_MPa": sigma_MPa, "sigma_admissivel_MPa": sigma_adm_MPa,
        "utilizacao_flexao": sigma_MPa / sigma_adm_MPa,
        "passa_flexao": sigma_MPa <= sigma_adm_MPa,
        "flecha_mm": flecha_mm,
        "limite_L_250_mm": L * 1000.0 / 250.0,
        "limite_L_350_mm": L * 1000.0 / 350.0,
        "passa_L_250": flecha_mm <= L * 1000.0 / 250.0,
        "passa_L_350": flecha_mm <= L * 1000.0 / 350.0,
        "alertas": alertas, "aviso": AVISO,
    }


def recomendar(vao_m, w_calculo_kN_m, w_servico_kN_m, limite_flecha=350,
               **kw):
    """Menor massa da tabela que passa flexão E flecha L/limite.
    Retorna None se nenhum passa (não força escolha)."""
    if limite_flecha not in (250, 350):
        raise ValueError("limite_flecha deve ser 250 ou 350")
    chave = f"passa_L_{limite_flecha}"
    for p in sorted(tabela(), key=lambda x: x["massa_kg_m"]):
        r = verificar(p["nome"], vao_m, w_calculo_kN_m, w_servico_kN_m, **kw)
        if r["passa_flexao"] and r[chave]:
            return r
    return None


def quantitativo(itens, perda_percentual=10.0, area_piso_m2=None):
    """itens: lista de (nome_perfil, quantidade, comprimento_m).
    perda_percentual DECLARADA (cortes, chapas de ligação, solda) —
    hipótese de quem usa, não norma. Retorna kg por item e total."""
    perda = _positivo(perda_percentual, "perda_percentual") \
        if perda_percentual != 0 else 0.0
    if perda > 100:
        raise ValueError("perda_percentual > 100% — confira")
    if not itens:
        raise ValueError("itens vazio")
    linhas, total = [], 0.0
    for nome, qtd, comp_m in itens:
        p = perfil(nome)
        if isinstance(qtd, bool) or int(qtd) != qtd or qtd <= 0:
            raise ValueError(f"quantidade deve ser inteiro > 0: {qtd!r}")
        comp = _positivo(comp_m, "comprimento_m")
        kg = p["massa_kg_m"] * int(qtd) * comp
        linhas.append({"perfil": nome, "quantidade": int(qtd),
                       "comprimento_m": comp,
                       "massa_kg_m": p["massa_kg_m"], "kg": kg})
        total += kg
    total_com_perda = total * (1 + perda / 100.0)
    r = {"linhas": linhas, "total_kg": total,
         "perda_percentual": perda, "total_com_perda_kg": total_com_perda,
         "aviso": AVISO}
    if area_piso_m2 is not None:
        area = _positivo(area_piso_m2, "area_piso_m2")
        r["area_piso_m2"] = area
        r["kg_por_m2_com_perda"] = total_com_perda / area
    return r


def verificar(*args, **kwargs):
    try:
        return _verificar_impl(*args, **kwargs)
    except OverflowError:
        raise ValueError("Resultado fora da faixa calculável — confira as unidades de entrada")

if __name__ == "__main__":
    # Exemplo principal fictício do SPEC (oráculo manual).
    r = verificar("W410x60", vao_m=8, w_calculo_kN_m=28, w_servico_kN_m=20)
    print(f"{r['perfil']['nome']}: M={r['M_kNm']:.1f} kN.m "
          f"sigma={r['sigma_MPa']:.1f} MPa (adm {r['sigma_admissivel_MPa']:.1f}, "
          f"util. {r['utilizacao_flexao']:.3f}) flecha={r['flecha_mm']:.1f} mm "
          f"L/250={r['limite_L_250_mm']:.1f} L/350={r['limite_L_350_mm']:.1f}")
    rec = recomendar(8, 28, 20, limite_flecha=350)
    print("Recomendado (flexao + L/350):", rec["perfil"]["nome"],
          f"flecha={rec['flecha_mm']:.1f} mm")
    q = quantitativo([("W460x74", 3, 8), ("W310x39", 9, 6)],
                     perda_percentual=10, area_piso_m2=96)
    print(f"Quantitativo: {q['total_kg']:.1f} kg +10% = "
          f"{q['total_com_perda_kg']:.1f} kg = {q['kg_por_m2_com_perda']:.1f} kg/m2")
    print(AVISO)
