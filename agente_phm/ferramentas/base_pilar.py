"""Placa base + chumbadores — preliminar/cross-check por equilíbrio declarado.

NÃO é laudo, projeto aprovado nem responsabilidade técnica. Dados de exemplo fictícios.
N_Sd (compressão, >= 0) e M_Sd devem vir já majorados de fora.

Equilíbrio declarado (placa rígida, momento num só eixo, L = lado na direção do momento):
- excentricidade e = M_Sd/N_Sd; braço z = distância entre as duas linhas de chumbadores;
- e <= L/6: contato total, pressão linear q = N/(B*L) +/- M/W, W = B*L^2/6;
- L/6 < e e sem tração nos chumbadores: contato parcial triangular sem ancoragem,
  comprimento de contato x = 3*(L/2 - e), q_max = 2*N/(B*x);
- tração nos chumbadores quando o binário entre linhas vence a compressão:
  T_total = M_Sd/z - N_Sd/2 > 0; resultante de compressão C = N_Sd + T_total atuando
  na linha comprimida, bloco triangular com x = 3*(L/2 - z/2) e q_max = 2*C/(B*x).
  (Os três regimes são contínuos nas transições e = L/6 e T_total = 0.)
- limite preliminar de pressão no concreto: 0,85*fcd, fcd = fck/1,4 (sem ganho
  por área de apoio A2/A1, sem confinamento, graute não verificado);
- espessura só ordem de grandeza: balanço c informado como viga em balanço sob q_max,
  momento plástico da chapa: t = c*sqrt(2*q_max*gamma_a1/fy), gamma_a1 = 1,10;
- resistência do chumbador só do aço, tipo parafuso: Rd = 0,75*A*fu/gamma_a2,
  gamma_a2 = 1,35, fu declarado.

Faltas para projeto: arrancamento/cone do concreto, embutimento, distâncias de borda,
cisalhamento e atrito, flexão biaxial, rigidez real da placa/enrijecedores, solda
pilar-placa, nivelamento/graute, fadiga, combinações e detalhamento executivo.
"""
import math
import sys

AVISO = "Verificação preliminar/cross-check. Não é projeto aprovado nem laudo."


def verificar(B_cm, L_cm, N_Sd_kN, M_Sd_kNm, z_cm, balanco_c_cm,
              fck_MPa=25.0, fy_placa_MPa=345.0, n_chumbadores_tracionados=2,
              d_chumbador_mm=20.0, fu_chumbador_MPa=400.0):
    for nome, v in dict(B_cm=B_cm, L_cm=L_cm, z_cm=z_cm, balanco_c_cm=balanco_c_cm,
                        fck_MPa=fck_MPa, fy_placa_MPa=fy_placa_MPa,
                        d_chumbador_mm=d_chumbador_mm,
                        fu_chumbador_MPa=fu_chumbador_MPa).items():
        if v is None or float(v) <= 0:
            raise ValueError(f"{nome} deve ser > 0")
    if N_Sd_kN < 0 or M_Sd_kNm < 0:
        raise ValueError("N_Sd_kN (compressão) e M_Sd_kNm devem ser >= 0")
    if N_Sd_kN == 0 and M_Sd_kNm == 0:
        raise ValueError("N_Sd e M_Sd não podem ser ambos zero")
    if z_cm >= L_cm:
        raise ValueError("z_cm (entre linhas de chumbadores) deve ser < L_cm")
    if int(n_chumbadores_tracionados) != n_chumbadores_tracionados \
            or n_chumbadores_tracionados < 1:
        raise ValueError("n_chumbadores_tracionados deve ser inteiro >= 1")

    M_kNcm = M_Sd_kNm * 100.0
    T_total = max(0.0, M_kNcm / z_cm - N_Sd_kN / 2.0)  # binário entre linhas
    e_cm = M_kNcm / N_Sd_kN if N_Sd_kN > 0 else math.inf

    if T_total > 0:
        regime = "contato parcial com tração nos chumbadores"
        C_kN = N_Sd_kN + T_total
        x_cm = 3.0 * (L_cm / 2.0 - z_cm / 2.0)
        q_max = 2.0 * C_kN / (B_cm * x_cm)      # kN/cm2
        q_min = 0.0
    elif e_cm <= L_cm / 6.0:
        regime = "contato total (pressão linear)"
        C_kN, x_cm = N_Sd_kN, L_cm
        q_media = N_Sd_kN / (B_cm * L_cm)
        q_flexao = M_kNcm / (B_cm * L_cm ** 2 / 6.0)
        q_max, q_min = q_media + q_flexao, q_media - q_flexao
    else:
        regime = "contato parcial triangular sem tração nos chumbadores"
        C_kN = N_Sd_kN
        x_cm = 3.0 * (L_cm / 2.0 - e_cm)
        if x_cm <= 0:
            raise ValueError("resultante fora da placa: rever geometria/ancoragem")
        q_max, q_min = 2.0 * N_Sd_kN / (B_cm * x_cm), 0.0

    q_max_MPa = q_max * 10.0                    # 1 kN/cm2 = 10 MPa
    q_limite_MPa = 0.85 * fck_MPa / 1.4
    t_cm = balanco_c_cm * math.sqrt(2.0 * q_max_MPa * 1.10 / fy_placa_MPa)
    A_chumb_cm2 = math.pi * (d_chumbador_mm / 10.0) ** 2 / 4.0
    Rd_chumb_kN = 0.75 * A_chumb_cm2 * fu_chumbador_MPa * 0.1 / 1.35
    T_por_chumbador = T_total / n_chumbadores_tracionados

    return {
        "regime": regime,
        "e_cm": None if math.isinf(e_cm) else round(e_cm, 2),
        "q_max_MPa": round(q_max_MPa, 2),
        "q_min_MPa": round(q_min * 10.0, 2),
        "q_limite_concreto_MPa": round(q_limite_MPa, 2),
        "utilizacao_concreto": round(q_max_MPa / q_limite_MPa, 3),
        "comprimento_contato_cm": round(x_cm, 2),
        "C_compressao_kN": round(C_kN, 1),
        "T_total_chumbadores_kN": round(T_total, 1),
        "T_por_chumbador_kN": round(T_por_chumbador, 1),
        "Rd_chumbador_aco_kN": round(Rd_chumb_kN, 1),
        "utilizacao_chumbador_aco": round(T_por_chumbador / Rd_chumb_kN, 3),
        "espessura_ordem_grandeza_mm": round(t_cm * 10.0, 1),
        "aviso": AVISO,
    }


def testar():
    """Oráculo manual independente (contas à mão nos comentários)."""
    # Caso fictício: placa 50x60 cm, N=600 kN, M=180 kN.m, z=44 cm, balanço c=10 cm,
    # fck=25, fy=345, 2 chumbadores tracionados d=20 mm, fu=400 MPa.
    # e = 18000/600 = 30 cm > L/6 = 10. T = 18000/44 - 600/2 = 409,1-300 = 109,1 kN
    # (54,5 kN/chumbador). C = 709,1 kN. x = 3*(30-22) = 24 cm.
    # q_max = 2*709,1/(50*24) = 1,182 kN/cm2 = 11,82 MPa.
    # Limite = 0,85*25/1,4 = 15,18 MPa -> utilização 11,82/15,18 = 0,779.
    # t = 10*sqrt(2*11,82*1,1/345) = 10*0,2745 = 2,75 cm = 27,5 mm.
    # Rd chumbador = 0,75*3,142*40/1,35 = 69,8 kN -> utilização 54,5/69,8 = 0,781.
    r = verificar(50, 60, 600, 180, 44, 10)
    assert r["regime"].startswith("contato parcial com tração"), r
    assert abs(r["T_total_chumbadores_kN"] - 109.1) <= 0.1, r
    assert abs(r["T_por_chumbador_kN"] - 54.5) <= 0.1, r
    assert abs(r["q_max_MPa"] - 11.82) <= 0.02, r
    assert abs(r["utilizacao_concreto"] - 0.779) <= 0.002, r
    assert abs(r["espessura_ordem_grandeza_mm"] - 27.5) <= 0.2, r
    assert abs(r["Rd_chumbador_aco_kN"] - 69.8) <= 0.1, r
    assert abs(r["utilizacao_chumbador_aco"] - 0.781) <= 0.002, r
    print("OK base caso fictício:", r)

    # Contato total: N=600, M=30 -> e=5 <= 10; q = 600/3000 +/- 3000/30000
    # = 0,20 +/- 0,10 kN/cm2 -> q_max=3,0 MPa, q_min=1,0 MPa, T=0.
    r2 = verificar(50, 60, 600, 30, 44, 10)
    assert abs(r2["q_max_MPa"] - 3.0) <= 0.01 and abs(r2["q_min_MPa"] - 1.0) <= 0.01, r2
    assert r2["T_total_chumbadores_kN"] == 0.0, r2
    print("OK base contato total:", r2)

    # Parcial sem tração: N=600, M=90 -> e=15; T_binário=9000/44-300<0;
    # x=3*(30-15)=45 cm; q_max=2*600/(50*45)=0,533 kN/cm2=5,33 MPa.
    r3 = verificar(50, 60, 600, 90, 44, 10)
    assert abs(r3["comprimento_contato_cm"] - 45.0) <= 0.01, r3
    assert abs(r3["q_max_MPa"] - 5.33) <= 0.01 and r3["T_total_chumbadores_kN"] == 0.0, r3
    print("OK base parcial sem tração:", r3)

    # Honestidade: momento dobrado reprova chumbador (utilização > 1).
    assert verificar(50, 60, 600, 360, 44, 10)["utilizacao_chumbador_aco"] > 1.5
    print("OK base momento dobrado reprova chumbador")
    try:
        verificar(50, 60, 600, 180, 60, 10)
        raise AssertionError("z >= L deveria errar")
    except ValueError:
        print("OK base z >= L erra")
    print("base_pilar: todos os oráculos conferem")


if __name__ == "__main__":
    if "--teste" in sys.argv:
        testar()
    else:
        # Caso fictício descrito em testar().
        print(verificar(50, 60, 600, 180, 44, 10))
