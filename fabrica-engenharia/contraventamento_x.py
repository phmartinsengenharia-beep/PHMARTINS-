"""Contraventamento em X — diagonal tracionada, verificação preliminar/cross-check.

NÃO é laudo, ART, projeto aprovado nem responsabilidade técnica. Dados fictícios.

Modelo declarado:
- painel retangular b (largura) x h (altura); cortante de cálculo V_Sd já majorado;
- só a diagonal tracionada do X resiste (a comprimida é ignorada — hipótese comum
  em contraventamento esbelto, mas deve ser confirmada no projeto);
- equilíbrio horizontal: N_diag * (b / L_diag) = V_Sd  ->  N = V_Sd * L_diag / b;
- resistência à tração (escoamento da seção bruta): N_t,Rd = A * fy / gamma_a1,
  gamma_a1 = 1,10 declarado; área requerida A_req = N * gamma_a1 / fy;
- esbeltez KL/r com K = 1,0 declarado e limite declarado de 300 para barra
  tracionada (conferir o limite aplicável no projeto — barra principal/secundária).

Simplificações/faltas para projeto: não verifica ruptura da seção líquida
(furos/roscas), ligações (parafusos, solda, chapa de ligação/gusset, excentricidade),
flambagem da diagonal comprimida se ela for contada, inversão de vento/sismo,
rigidez do painel (deslocamento), montantes/vigas do pórtico, fadiga nem
combinações de ações. V_Sd deve vir já majorado de fora.
"""
import math
import sys

AVISO = "Verificação preliminar/cross-check. Não é projeto aprovado nem laudo."


def verificar(b_m, h_m, V_Sd_kN, A_cm2, r_cm, fy_MPa=345.0,
              gamma_a1=1.10, K=1.0, limite_esbeltez=300.0):
    """Diagonal tracionada do X: força, área requerida, utilização e esbeltez KL/r."""
    for nome, v in dict(b_m=b_m, h_m=h_m, V_Sd_kN=V_Sd_kN, A_cm2=A_cm2, r_cm=r_cm,
                        fy_MPa=fy_MPa, gamma_a1=gamma_a1, K=K,
                        limite_esbeltez=limite_esbeltez).items():
        if v is None or float(v) <= 0:
            raise ValueError(f"{nome} deve ser > 0")

    L_diag_m = math.hypot(b_m, h_m)
    N_diag_kN = V_Sd_kN * L_diag_m / b_m
    # fy[MPa] * 0,1 = fy em kN/cm2 (1 MPa = 0,1 kN/cm2)
    fy_kN_cm2 = fy_MPa * 0.1
    A_req_cm2 = N_diag_kN * gamma_a1 / fy_kN_cm2
    N_t_Rd_kN = A_cm2 * fy_kN_cm2 / gamma_a1
    esbeltez = K * L_diag_m * 100.0 / r_cm  # L em cm / r em cm
    return {
        "b_m": b_m, "h_m": h_m, "V_Sd_kN": V_Sd_kN,
        "L_diag_m": round(L_diag_m, 4),
        "angulo_diag_graus": round(math.degrees(math.atan2(h_m, b_m)), 2),
        "N_diag_kN": round(N_diag_kN, 2),
        "fy_MPa": fy_MPa, "gamma_a1": gamma_a1,
        "A_cm2": A_cm2, "A_req_cm2": round(A_req_cm2, 3),
        "N_t_Rd_kN": round(N_t_Rd_kN, 2),
        "utilizacao": round(N_diag_kN / N_t_Rd_kN, 3),
        "K": K, "r_cm": r_cm,
        "esbeltez_KL_r": round(esbeltez, 1),
        "limite_esbeltez_declarado": limite_esbeltez,
        "esbeltez_ok": esbeltez <= limite_esbeltez,
        "aviso": AVISO,
    }


def rodar_testes():
    """Oráculos manuais independentes (contas à mão nos comentários)."""
    # Caso fictício: b=6 m, h=4 m, V_Sd=100 kN, A=10 cm2, r=3 cm, fy=345 MPa.
    # L_diag = sqrt(6^2+4^2) = sqrt(52) = 7,2111 m.
    # N = V*L/b = 100*7,2111/6 = 120,19 kN.
    # fy = 34,5 kN/cm2; N_t,Rd = 10*34,5/1,10 = 313,64 kN; utilização = 120,19/313,64 = 0,383.
    # A_req = 120,19*1,10/34,5 = 3,832 cm2. KL/r = 721,11/3 = 240,4 <= 300 (ok).
    r = verificar(6, 4, 100, A_cm2=10, r_cm=3)
    assert abs(r["L_diag_m"] - 7.2111) <= 0.001, r
    assert abs(r["N_diag_kN"] - 120.19) <= 0.01, r
    assert abs(r["N_t_Rd_kN"] - 313.64) <= 0.01, r
    assert abs(r["utilizacao"] - 0.383) <= 0.001, r
    assert abs(r["A_req_cm2"] - 3.832) <= 0.001, r
    assert abs(r["esbeltez_KL_r"] - 240.4) <= 0.1, r
    assert r["esbeltez_ok"] is True, r
    print("OK contraventamento X caso fictício:", r)

    # Honestidade 1: r=2 cm -> KL/r = 721,11/2 = 360,6 > 300: esbeltez reprova
    # mesmo com utilização de força baixa.
    r2 = verificar(6, 4, 100, A_cm2=10, r_cm=2)
    assert abs(r2["esbeltez_KL_r"] - 360.6) <= 0.1 and r2["esbeltez_ok"] is False, r2
    print("OK contraventamento esbeltez reprova com r=2 cm:", r2["esbeltez_KL_r"])

    # Honestidade 2: painel quadrado b=h=5, V=200 -> L=7,0711, N=200*7,0711/5=282,84 kN;
    # A=5 cm2 -> N_t,Rd=5*34,5/1,1=156,82 kN; utilização=1,804 > 1 (reprova).
    r3 = verificar(5, 5, 200, A_cm2=5, r_cm=3)
    assert abs(r3["N_diag_kN"] - 282.84) <= 0.01, r3
    assert abs(r3["utilizacao"] - 1.804) <= 0.001, r3
    print("OK contraventamento fraco reprova (utilização 1,804)")

    for args in [(0, 4, 100, 10, 3), (6, 4, -100, 10, 3), (6, 4, 100, 0, 3)]:
        try:
            verificar(*args)
            raise AssertionError(f"entrada inválida deveria errar: {args}")
        except ValueError:
            pass
    print("OK contraventamento entradas inválidas erram")
    print("contraventamento_x: todos os oráculos conferem")


testar = rodar_testes

if __name__ == "__main__":
    rodar_testes() if "--teste" in sys.argv or len(sys.argv) == 1 else None
