"""Reservatório metálico cilíndrico — verificação preliminar/cross-check.

NÃO é laudo, ART, projeto aprovado nem responsabilidade técnica. Dados fictícios.

Modelo declarado:
- cilindro vertical de diâmetro D e altura de líquido H (costado de espessura
  única, sem virolas escalonadas); volume V = pi*(D/2)^2*H;
- pressão hidrostática na base p = gamma_liquido*H (gamma declarado, padrão
  água 9,81 kN/m3); tensão circunferencial (anel) por metro de altura na base
  T = p*r (kN/m) — fórmula de membrana de cilindro fino;
- espessura requerida por membrana t_req = T/(fy/gamma_aco) + sobreespessura
  de corrosão declarada; espessura governante = max(t_req, t_minima declarada,
  padrão 5 mm — conferir mínimo aplicável: diâmetro, norma, corrosão);
- tensão circunferencial com a espessura adotada sigma = T/t_adotada;
- peso de aço estimado: (área do costado pi*D*H + fundo pi*r^2 + teto pi*r^2)
  * t_adotada * 7850 kg/m3 — mesma espessura nos três, sem reforços, bocais,
  escada, anel de rigidez nem perda de corte/solda (declarado);
- utilização = t_governante/t_adotada.

Simplificações/faltas para projeto: não verifica flambagem do costado
(vento/vácuo), vento/sismo no tanque cheio/vazio, fundação/anel de concreto,
teto (estrutura, carga de manutenção/chuva), fundo (apoio, recalque),
soldas/juntas, bocais e reforços, corrosão real do líquido, fadiga de
enchimento, transbordamento/respiro, nem normas de tanque (API/NBR) e
combinações de ações. Na prática a espessura mínima e a corrosão costumam
governar em tanque pequeno — é o que o caso fictício mostra.
"""
import math
import sys

AVISO = "Verificação preliminar/cross-check. Não é projeto aprovado nem laudo."


def verificar(D_m, H_m, t_adotada_mm=None, fy_MPa=250.0, gamma_aco=1.10,
              gamma_liquido_kN_m3=9.81, t_minima_mm=5.0,
              sobreespessura_corrosao_mm=0.0, rho_aco_kg_m3=7850.0):
    """Volume, pressão na base, T=p*r, espessura requerida/mínima e peso estimado."""
    for nome, v in dict(D_m=D_m, H_m=H_m, fy_MPa=fy_MPa, gamma_aco=gamma_aco,
                        gamma_liquido_kN_m3=gamma_liquido_kN_m3,
                        t_minima_mm=t_minima_mm, rho_aco_kg_m3=rho_aco_kg_m3).items():
        if v is None or float(v) <= 0:
            raise ValueError(f"{nome} deve ser > 0")
    if t_adotada_mm is not None and t_adotada_mm <= 0:
        raise ValueError("t_adotada_mm deve ser > 0")
    if sobreespessura_corrosao_mm < 0:
        raise ValueError("sobreespessura_corrosao_mm deve ser >= 0")

    r_m = D_m / 2
    volume_m3 = math.pi * r_m ** 2 * H_m
    p_base_kPa = gamma_liquido_kN_m3 * H_m            # kN/m2
    T_kN_m = p_base_kPa * r_m                         # força de anel por m de altura
    # fy[MPa]=1000 kN/m2 por MPa; t[m] = T / (fy*1000/gamma)
    t_req_mm = T_kN_m / (fy_MPa * 1000.0 / gamma_aco) * 1000.0 \
        + sobreespessura_corrosao_mm
    t_governante_mm = max(t_req_mm, t_minima_mm)
    if t_adotada_mm is None:
        t_adotada_mm = t_governante_mm
    sigma_MPa = T_kN_m / (t_adotada_mm / 1000.0) / 1000.0  # kN/m2 -> MPa
    area_costado = math.pi * D_m * H_m
    area_fundo = area_teto = math.pi * r_m ** 2
    peso_kg = (area_costado + area_fundo + area_teto) \
        * (t_adotada_mm / 1000.0) * rho_aco_kg_m3
    return {
        "D_m": D_m, "H_m": H_m,
        "volume_m3": round(volume_m3, 3),
        "pressao_base_kPa": round(p_base_kPa, 2),
        "T_circunferencial_kN_m": round(T_kN_m, 2),
        "fy_MPa": fy_MPa, "gamma_aco": gamma_aco,
        "t_requerida_membrana_mm": round(t_req_mm, 3),
        "t_minima_declarada_mm": t_minima_mm,
        "t_governante_mm": round(t_governante_mm, 3),
        "governa": "mínima declarada" if t_minima_mm >= t_req_mm else "membrana",
        "t_adotada_mm": t_adotada_mm,
        "sigma_circunferencial_MPa": round(sigma_MPa, 2),
        "area_costado_m2": round(area_costado, 3),
        "area_fundo_m2": round(area_fundo, 3),
        "area_teto_m2": round(area_teto, 3),
        "peso_aco_estimado_kg": round(peso_kg, 1),
        "utilizacao": round(t_governante_mm / t_adotada_mm, 3),
        "aviso": AVISO,
    }


def rodar_testes():
    """Oráculos manuais independentes (contas à mão nos comentários)."""
    # Caso fictício: D=6 m (r=3), H=4 m, água 9,81 kN/m3, fy=250, gamma=1,10,
    # t_min=5 mm, t_adotada=6 mm.
    # V = pi*3^2*4 = 113,097 m3. p_base = 9,81*4 = 39,24 kPa.
    # T = p*r = 39,24*3 = 117,72 kN/m.
    # t_req = 117,72/(250000/1,10) = 117,72/227272 = 0,000518 m = 0,518 mm
    # -> governa a mínima de 5 mm; utilização = 5/6 = 0,833.
    # sigma = 117,72/0,006 = 19620 kN/m2 = 19,62 MPa.
    # Áreas: costado pi*6*4=75,398; fundo=teto=pi*9=28,274; total 131,947 m2.
    # Peso = 131,947*0,006*7850 = 6214,7 kg.
    r = verificar(D_m=6, H_m=4, t_adotada_mm=6)
    assert abs(r["volume_m3"] - 113.097) <= 0.001, r
    assert abs(r["pressao_base_kPa"] - 39.24) <= 0.01, r
    assert abs(r["T_circunferencial_kN_m"] - 117.72) <= 0.01, r
    assert abs(r["t_requerida_membrana_mm"] - 0.518) <= 0.001, r
    assert r["governa"] == "mínima declarada" and r["t_governante_mm"] == 5.0, r
    assert abs(r["sigma_circunferencial_MPa"] - 19.62) <= 0.01, r
    assert abs(r["peso_aco_estimado_kg"] - 6214.7) <= 0.5, r
    assert abs(r["utilizacao"] - 0.833) <= 0.001, r
    print("OK reservatório caso fictício:", r)

    # Segundo oráculo — tanque grande onde a membrana governa:
    # D=30 m (r=15), H=12 m: p=9,81*12=117,72 kPa; T=117,72*15=1765,8 kN/m;
    # t_req=1765,8/227272=0,007770 m=7,770 mm > 5 mm -> governa membrana.
    # Com t_adotada=4 mm: utilização=7,770/4=1,942 > 1 (reprova).
    r2 = verificar(D_m=30, H_m=12, t_adotada_mm=4)
    assert abs(r2["T_circunferencial_kN_m"] - 1765.8) <= 0.1, r2
    assert abs(r2["t_requerida_membrana_mm"] - 7.770) <= 0.001, r2
    assert r2["governa"] == "membrana", r2
    assert abs(r2["utilizacao"] - 1.942) <= 0.001, r2
    print("OK reservatório grande membrana governa e t=4 mm reprova:", r2)

    for kwargs in [dict(D_m=0, H_m=4), dict(D_m=6, H_m=-1),
                   dict(D_m=6, H_m=4, t_adotada_mm=0)]:
        try:
            verificar(**kwargs)
            raise AssertionError(f"entrada inválida deveria errar: {kwargs}")
        except ValueError:
            pass
    print("OK reservatório entradas inválidas erram")
    print("reservatorio_metalico: todos os oráculos conferem")


testar = rodar_testes

if __name__ == "__main__":
    rodar_testes() if "--teste" in sys.argv or len(sys.argv) == 1 else None
