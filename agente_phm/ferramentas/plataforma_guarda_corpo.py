"""Plataforma + guarda-corpo — verificação preliminar/cross-check.

NÃO é laudo, ART, projeto aprovado nem responsabilidade técnica. Dados fictícios.

Modelo declarado:
- viga da plataforma biapoiada, vão L, carga uniforme w já majorada (kN/m):
  M = w*L^2/8, V = w*L/2, flecha delta = 5*w*L^4/(384*E*I) com E = 200 GPa
  declarado e limite de flecha declarado L/250 (conferir no projeto);
- montante do guarda-corpo engastado na base (idealização declarada), altura h,
  carga linear horizontal q declarada no topo (kN/m, padrão de exemplo 0,75 —
  conferir a norma de guarda-corpo aplicável ao uso) e espaçamento s entre
  montantes: força no topo F = q*s, momento na base M = q*s*h;
- resistência à flexão simplificada M_Rd = W*fy/gamma_a1 (gamma_a1=1,10),
  W requerido = M*gamma_a1/fy; sem flambagem lateral/local (declarado);
- utilização geral = max(util_viga, util_montante, util_flecha).

Simplificações/faltas para projeto: não verifica chapa/piso da plataforma
(xadrez/grade), vigas secundárias, ligações e chumbadores da base do montante
(engaste real é o ponto crítico), travessa intermediária e rodapé do
guarda-corpo, cargas concentradas/impacto/equipamento, vibração, corrosão,
nem combinações de ações. w e q devem vir já majorados/definidos de fora.
"""
import sys

AVISO = "Verificação preliminar/cross-check. Não é projeto aprovado nem laudo."


def verificar(L_m, w_kN_m, W_viga_cm3, I_viga_cm4, W_montante_cm3,
              q_horizontal_kN_m=0.75, s_montantes_m=1.5, h_guarda_m=1.1,
              fy_MPa=345.0, gamma_a1=1.10, E_MPa=200000.0,
              limite_flecha_divisor=250.0):
    """Viga da plataforma (M, flecha) + montante do guarda-corpo (M=q*s*h)."""
    for nome, v in dict(L_m=L_m, w_kN_m=w_kN_m, W_viga_cm3=W_viga_cm3,
                        I_viga_cm4=I_viga_cm4, W_montante_cm3=W_montante_cm3,
                        q_horizontal_kN_m=q_horizontal_kN_m,
                        s_montantes_m=s_montantes_m, h_guarda_m=h_guarda_m,
                        fy_MPa=fy_MPa, gamma_a1=gamma_a1, E_MPa=E_MPa,
                        limite_flecha_divisor=limite_flecha_divisor).items():
        if v is None or float(v) <= 0:
            raise ValueError(f"{nome} deve ser > 0")

    fy_kN_cm2 = fy_MPa * 0.1  # 1 MPa = 0,1 kN/cm2
    # --- viga da plataforma ---
    M_viga_kNm = w_kN_m * L_m ** 2 / 8
    V_viga_kN = w_kN_m * L_m / 2
    # E[kN/m2] = E_MPa*1000; I[m4] = I_cm4*1e-8
    EI_kNm2 = E_MPa * 1000.0 * I_viga_cm4 * 1e-8
    flecha_mm = 5 * w_kN_m * L_m ** 4 / (384 * EI_kNm2) * 1000.0
    flecha_limite_mm = L_m * 1000.0 / limite_flecha_divisor
    W_req_viga = M_viga_kNm * 100.0 * gamma_a1 / fy_kN_cm2  # kNm -> kNcm
    M_Rd_viga = W_viga_cm3 * fy_kN_cm2 / gamma_a1 / 100.0   # kNcm -> kNm
    # --- montante do guarda-corpo ---
    F_topo_kN = q_horizontal_kN_m * s_montantes_m
    M_mont_kNm = q_horizontal_kN_m * s_montantes_m * h_guarda_m
    W_req_mont = M_mont_kNm * 100.0 * gamma_a1 / fy_kN_cm2
    M_Rd_mont = W_montante_cm3 * fy_kN_cm2 / gamma_a1 / 100.0

    util_viga = M_viga_kNm / M_Rd_viga
    util_mont = M_mont_kNm / M_Rd_mont
    util_flecha = flecha_mm / flecha_limite_mm
    return {
        "L_m": L_m, "w_kN_m": w_kN_m,
        "M_viga_kNm": round(M_viga_kNm, 3),
        "V_viga_kN": round(V_viga_kN, 3),
        "W_req_viga_cm3": round(W_req_viga, 2),
        "W_viga_cm3": W_viga_cm3,
        "M_Rd_viga_kNm": round(M_Rd_viga, 3),
        "utilizacao_viga": round(util_viga, 3),
        "flecha_mm": round(flecha_mm, 2),
        "flecha_limite_mm": round(flecha_limite_mm, 2),
        "utilizacao_flecha": round(util_flecha, 3),
        "q_horizontal_declarado_kN_m": q_horizontal_kN_m,
        "s_montantes_m": s_montantes_m, "h_guarda_m": h_guarda_m,
        "F_topo_montante_kN": round(F_topo_kN, 3),
        "M_montante_kNm": round(M_mont_kNm, 4),
        "W_req_montante_cm3": round(W_req_mont, 3),
        "W_montante_cm3": W_montante_cm3,
        "M_Rd_montante_kNm": round(M_Rd_mont, 3),
        "utilizacao_montante": round(util_mont, 3),
        "fy_MPa": fy_MPa, "gamma_a1": gamma_a1,
        "utilizacao": round(max(util_viga, util_mont, util_flecha), 3),
        "aviso": AVISO,
    }


def rodar_testes():
    """Oráculos manuais independentes (contas à mão nos comentários)."""
    # Caso fictício: L=4 m, w=10 kN/m, W_viga=100 cm3, I=2000 cm4,
    # q=0,75 kN/m (declarado), s=1,5 m, h=1,1 m, W_mont=20 cm3, fy=345 (34,5 kN/cm2).
    # Viga: M = 10*4^2/8 = 20 kN·m; V = 10*4/2 = 20 kN.
    # W_req = 20*100*1,10/34,5 = 63,77 cm3; M_Rd = 100*34,5/1,10/100 = 31,36 kN·m;
    # utilização viga = 20/31,36 = 0,638.
    # Flecha: EI = 200e6 kN/m2 * 2000e-8 m4 = 4000 kN·m2;
    # delta = 5*10*4^4/(384*4000) = 12800/1536000 = 0,00833 m = 8,33 mm;
    # limite L/250 = 16 mm; utilização flecha = 0,521.
    # Montante: F = 0,75*1,5 = 1,125 kN; M = 0,75*1,5*1,1 = 1,2375 kN·m;
    # W_req = 1,2375*100*1,10/34,5 = 3,946 cm3;
    # M_Rd = 20*34,5/1,10/100 = 6,273 kN·m; utilização = 1,2375/6,273 = 0,197.
    # Utilização geral = max(0,638; 0,521; 0,197) = 0,638.
    r = verificar(L_m=4, w_kN_m=10, W_viga_cm3=100, I_viga_cm4=2000,
                  W_montante_cm3=20)
    assert abs(r["M_viga_kNm"] - 20) <= 0.001, r
    assert abs(r["V_viga_kN"] - 20) <= 0.001, r
    assert abs(r["W_req_viga_cm3"] - 63.77) <= 0.01, r
    assert abs(r["M_Rd_viga_kNm"] - 31.36) <= 0.01, r
    assert abs(r["utilizacao_viga"] - 0.638) <= 0.001, r
    assert abs(r["flecha_mm"] - 8.33) <= 0.01, r
    assert abs(r["utilizacao_flecha"] - 0.521) <= 0.001, r
    assert abs(r["M_montante_kNm"] - 1.2375) <= 0.0001, r
    assert abs(r["W_req_montante_cm3"] - 3.946) <= 0.001, r
    assert abs(r["utilizacao_montante"] - 0.197) <= 0.001, r
    assert abs(r["utilizacao"] - 0.638) <= 0.001, r
    print("OK plataforma+guarda-corpo caso fictício:", r)

    # Honestidade: I=1000 cm4 -> flecha dobra p/ 16,67 mm > 16 mm (util. 1,042),
    # reprova na flecha mesmo com a viga ok em resistência.
    r2 = verificar(L_m=4, w_kN_m=10, W_viga_cm3=100, I_viga_cm4=1000,
                   W_montante_cm3=20)
    assert abs(r2["flecha_mm"] - 16.67) <= 0.01, r2
    assert abs(r2["utilizacao_flecha"] - 1.042) <= 0.001, r2
    assert r2["utilizacao"] > 1, r2
    print("OK plataforma flecha reprova com I=1000 cm4:", r2["flecha_mm"], "mm")

    for kwargs in [dict(L_m=0, w_kN_m=10, W_viga_cm3=100, I_viga_cm4=2000,
                        W_montante_cm3=20),
                   dict(L_m=4, w_kN_m=-10, W_viga_cm3=100, I_viga_cm4=2000,
                        W_montante_cm3=20)]:
        try:
            verificar(**kwargs)
            raise AssertionError(f"entrada inválida deveria errar: {kwargs}")
        except ValueError:
            pass
    print("OK plataforma entradas inválidas erram")
    print("plataforma_guarda_corpo: todos os oráculos conferem")


testar = rodar_testes

if __name__ == "__main__":
    rodar_testes() if "--teste" in sys.argv or len(sys.argv) == 1 else None
