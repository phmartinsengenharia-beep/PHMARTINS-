"""Solda de filete — resistência preliminar/cross-check (NBR 8800 simplificada e declarada).

NÃO é laudo, projeto aprovado nem responsabilidade técnica. Dados de exemplo fictícios.

Modelo declarado (só metal da solda, filete a 90°):
- garganta efetiva a = 0,7071 * perna;
- eletrodo declarado: E70XX, fw = 485 MPa (resistência do metal da solda);
- força resistente de cálculo por cm: Rd/cm = 0,6 * fw * a * 1 cm / gamma_w2,
  com gamma_w2 = 1,35 (ruptura do metal da solda);
- comprimento informado já é o efetivo (sem desconto de crateras/início-fim).

Simplificações/faltas para projeto: não verifica metal-base (cisalhamento/escoamento
da chapa), perna mínima/máxima x espessuras, comprimento mínimo/efetivo, excentricidade
do grupo de soldas, direção da força (sem ganho por transversalidade), fadiga,
pré-aquecimento/WPS/qualificação, inspeção nem combinações de ações. F_Sd deve vir
já majorado de fora.
"""
import math
import sys

AVISO = "Verificação preliminar/cross-check. Não é projeto aprovado nem laudo."


def verificar(perna_mm, F_Sd_kN, n_linhas=2, L_adotado_por_linha_cm=None,
              fw_MPa=485.0, eletrodo="E70XX", gamma_w2=1.35):
    """Retorna garganta, Rd por cm e comprimento necessário para a força fictícia F_Sd."""
    for nome, v in dict(perna_mm=perna_mm, F_Sd_kN=F_Sd_kN, fw_MPa=fw_MPa,
                        gamma_w2=gamma_w2).items():
        if v is None or float(v) <= 0:
            raise ValueError(f"{nome} deve ser > 0")
    if int(n_linhas) != n_linhas or n_linhas < 1:
        raise ValueError("n_linhas deve ser inteiro >= 1")
    if L_adotado_por_linha_cm is not None and L_adotado_por_linha_cm <= 0:
        raise ValueError("L_adotado_por_linha_cm deve ser > 0")

    garganta_mm = 0.70710678 * perna_mm
    # fw[MPa] * a[cm] * 1[cm] * 0,1 -> kN (1 MPa = 0,1 kN/cm2)
    Rd_por_cm = 0.6 * fw_MPa * (garganta_mm / 10.0) * 0.1 / gamma_w2
    L_total_nec = F_Sd_kN / Rd_por_cm
    resultado = {
        "eletrodo_declarado": eletrodo,
        "fw_MPa": fw_MPa,
        "gamma_w2": gamma_w2,
        "perna_mm": perna_mm,
        "garganta_mm": round(garganta_mm, 3),
        "Rd_kN_por_cm": round(Rd_por_cm, 3),
        "F_Sd_kN": F_Sd_kN,
        "n_linhas": int(n_linhas),
        "L_necessario_total_cm": round(L_total_nec, 2),
        "L_necessario_por_linha_cm": round(L_total_nec / n_linhas, 2),
        "aviso": AVISO,
    }
    if L_adotado_por_linha_cm is not None:
        Rd_total = Rd_por_cm * L_adotado_por_linha_cm * n_linhas
        resultado.update({
            "L_adotado_por_linha_cm": L_adotado_por_linha_cm,
            "Rd_total_kN": round(Rd_total, 1),
            "utilizacao": round(F_Sd_kN / Rd_total, 3),
        })
    return resultado


def testar():
    """Oráculo manual independente (contas à mão nos comentários)."""
    # Caso fictício: perna 6 mm -> a = 0,7071*6 = 4,243 mm = 0,4243 cm.
    # Rd/cm = 0,6*485*0,4243*0,1/1,35 = 12,35/1,35 = 9,14 kN/cm.
    # F_Sd = 180 kN -> L_total = 180/9,14 = 19,68 cm; 2 linhas -> 9,84 cm/linha.
    # Adotado 12 cm/linha: Rd = 9,14*24 = 219,5 kN; utilização = 180/219,5 = 0,820.
    r = verificar(6, 180, n_linhas=2, L_adotado_por_linha_cm=12)
    assert abs(r["garganta_mm"] - 4.243) <= 0.001, r
    assert abs(r["Rd_kN_por_cm"] - 9.14) <= 0.01, r
    assert abs(r["L_necessario_total_cm"] - 19.68) <= 0.02, r
    assert abs(r["L_necessario_por_linha_cm"] - 9.84) <= 0.01, r
    assert abs(r["Rd_total_kN"] - 219.5) <= 0.2, r
    assert abs(r["utilizacao"] - 0.820) <= 0.002, r
    print("OK solda caso fictício:", r)

    # Perna 8 mm: a = 5,657 mm; Rd/cm = 0,6*485*0,5657*0,1/1,35 = 12,19 kN/cm.
    r2 = verificar(8, 100, n_linhas=1)
    assert abs(r2["garganta_mm"] - 5.657) <= 0.001, r2
    assert abs(r2["Rd_kN_por_cm"] - 12.19) <= 0.01, r2
    print("OK solda perna 8 mm:", r2)

    # Honestidade: comprimento curto reprova (utilização > 1).
    assert verificar(6, 180, n_linhas=2, L_adotado_por_linha_cm=8)["utilizacao"] > 1.2
    print("OK solda curta reprova (utilização > 1,2)")

    try:
        verificar(0, 180)
        raise AssertionError("perna zero deveria errar")
    except ValueError:
        print("OK solda perna zero erra")
    print("solda_filete: todos os oráculos conferem")


if __name__ == "__main__":
    if "--teste" in sys.argv:
        testar()
    else:
        # Caso fictício: perna 6 mm, E70XX, F_Sd = 180 kN, 2 linhas de 12 cm.
        print(verificar(6, 180, n_linhas=2, L_adotado_por_linha_cm=12))
