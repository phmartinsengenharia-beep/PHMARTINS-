"""Testes do pilar_v1 contra oráculo manual independente. Sem pytest:
rodar com `python3 test_pilar_v1.py` nesta pasta.

ORÁCULO MANUAL (caso fictício principal; contas feitas fora do módulo):
Perfil soldado fictício: mesas 30x0,95 cm, alma 28x0,8 cm =>
A = 2*28,5 + 22,4 = 79,4 cm2; rx=13,0 cm; ry=7,34 cm; Zx=982; Zy=432 cm3;
fy=345 MPa; KLx=KLy=4,5 m; N_Sd=750 kN; Mx_Sd=110; My_Sd=15 kN·m.
- Q: lambda_f = 30/(2*0,95) = 15,79. sqrt(E/fy) = sqrt(200000/345) = 24,08.
  Limites mesa: 0,56*24,08 = 13,48 e 1,03*24,08 = 24,80 => ramo intermediário:
  Qs = 1,415 - 0,74*15,79*sqrt(345/200000) = 1,415 - 0,485 = 0,930.
  lambda_w = 28/0,8 = 35,0; limite alma = 1,49*24,08 = 35,88 => Qa = 1.
  Q = 0,930.
- Ne_x = pi^2*200e9*(79,4*13,0^2 e-8)/4,5^2 = 13080 kN.
  Ne_y = pi^2*200e9*(79,4*7,34^2 e-8)/4,5^2 = 4170 kN (governa, eixo y).
- N_pl = 0,930*79,4*345*0,1 = 2547 kN (com Q exato 0,9297: 2546,8).
  lambda0 = sqrt(2546,8/4170) = 0,782. chi = 0,658^(0,782^2) = 0,774.
  Nc_Rd = 0,774*2546,8/1,10 = 1793 kN. N_Sd/Nc_Rd = 750/1793 = 0,418.
  (Sem Q, Q=1: Nc_Rd seria 1892 kN — a flambagem local custa ~5%.)
- Mx_Rd = 982*345/1000/1,10 = 308,0 kN·m. My_Rd = 432*345/1000/1,10 = 135,5.
- B1x = 1/(1-750/13080) = 1,061 => Mx_amp = 116,7; razão = 116,7/308 = 0,379.
  B1y = 1/(1-750/4170) = 1,219 => My_amp = 18,3; razão = 18,3/135,5 = 0,135.
- Interação (N/Nc=0,418 >= 0,2):
  util = 0,418 + (8/9)*(0,379+0,135) = 0,418 + 0,457 = 0,875. Passa (triagem).
- Alma esbelta (unidade de Q): h=60, tw=0,8 => lambda_w=75;
  be/h = 35,88/75 = 0,478; A_ef = 79,4 - 48*(1-0,478) = 54,4 cm2;
  Qa = 54,4/79,4 = 0,685; Q = 0,930*0,685 = 0,637.
- Ramo baixo N_Sd=200: N/Nc = 0,112 < 0,2; B1x=1,016; B1y=1,050;
  util = 0,112/2 + (1,016*110/308 + 1,050*15/135,5) = 0,056+0,479 = 0,535.
"""
from pilar_v1 import calcular_Q, verificar

ok = 0


def conf(nome, obtido, esperado, tol=0.01):
    global ok
    assert abs(obtido - esperado) <= tol, (nome, obtido, esperado)
    ok += 1
    print(f"OK {nome}: {obtido} (oráculo {esperado})")


ARGS = (79.4, 13.0, 7.34, 4.5, 4.5, 30.0, 0.95, 28.0, 0.8, 982, 432, 345)
r = verificar(*ARGS, 750, 110, My_Sd_kNm=15)
conf("lambda mesa", r["lambda_mesa"], 15.79, 0.01)
conf("limite mesa Qs=1", r["limite_mesa_Qs1"], 13.48, 0.01)
conf("Qs", r["Qs"], 0.930, 0.001)
conf("lambda alma", r["lambda_alma"], 35.0, 0.01)
conf("limite alma Qa=1", r["limite_alma_Qa1"], 35.88, 0.02)  # 1,49*24,077=35,875
conf("Qa", r["Qa"], 1.0, 0.001)
conf("Q", r["Q"], 0.930, 0.001)
conf("Ne_x", r["Ne_x_kN"], 13080, 2)
conf("Ne_y", r["Ne_y_kN"], 4170, 2)
assert r["eixo_governante"] == "y"
ok += 1
print("OK eixo governante: y")
conf("N_pl com Q", r["N_pl_Q_kN"], 2546.8, 0.5)
conf("lambda0", r["lambda0"], 0.782, 0.001)
conf("chi", r["chi"], 0.774, 0.001)
conf("Nc_Rd", r["Nc_Rd_kN"], 1793.0, 1.0)
conf("razão N/Nc", r["razao_N_Nc"], 0.418, 0.001)
conf("Mx_Rd", r["Mx_Rd_kNm"], 308.0, 0.2)
conf("My_Rd", r["My_Rd_kNm"], 135.5, 0.2)
conf("B1x", r["B1x"], 1.061, 0.001)
conf("B1y", r["B1y"], 1.219, 0.001)
conf("Mx amplificado", r["Mx_amplificado_kNm"], 116.7, 0.2)
conf("My amplificado", r["My_amplificado_kNm"], 18.3, 0.2)
conf("utilização interação", r["utilizacao_interacao"], 0.875, 0.002)
assert r["passa_preliminar"] is True and r["ramo_interacao"] == "N/Nc >= 0,2"
ok += 1
print("OK caso principal passa na triagem, ramo N/Nc >= 0,2")

# Compressão centrada pura deve cair na razão N/Nc do ramo baixo:
# N=750, M=0 => util = 0,418 + 0 = 0,418
r0 = verificar(*ARGS, 750, 0)
conf("só compressão util=N/Nc", r0["utilizacao_interacao"], 0.418, 0.001)

# Ramo baixo (oráculo acima): N=200 => util 0,535
r1 = verificar(*ARGS, 200, 110, My_Sd_kNm=15)
conf("ramo baixo util", r1["utilizacao_interacao"], 0.535, 0.002)
assert r1["ramo_interacao"] == "N/Nc < 0,2"
ok += 1
print("OK ramo N/Nc < 0,2 acionado")

# Dobrar Mx reprova (honestidade): util ~0,418+(8/9)*(0,758+0,135)=1,212
r2 = verificar(*ARGS, 750, 220, My_Sd_kNm=15)
conf("Mx dobrado util", r2["utilizacao_interacao"], 1.212, 0.003)
assert r2["passa_preliminar"] is False
ok += 1
print("OK Mx dobrado reprova na triagem")

# Unidade de Q: alma esbelta (oráculo acima) e mesa compacta Qs=1
q = calcular_Q(30.0, 0.95, 60.0, 0.8, 79.4, 345)
conf("alma esbelta Qa", q["Qa"], 0.685, 0.001)
conf("alma esbelta A_ef", q["A_efetiva_cm2"], 54.4, 0.2)
conf("alma esbelta Q", q["Q"], 0.637, 0.001)
q2 = calcular_Q(20.0, 1.0, 28.0, 0.8, 79.4, 345)  # lambda_f=10 < 13,48
conf("mesa compacta Qs", q2["Qs"], 1.0, 0.001)
conf("mesa+alma compactas Q", q2["Q"], 1.0, 0.001)

# Validações: N_Sd >= Ne_y (4170) e entrada negativa
for args in [(5000, 110), (-10, 110)]:
    try:
        verificar(*ARGS, *args)
        raise SystemExit(f"deveria errar: {args}")
    except ValueError:
        ok += 1
        print(f"OK validação rejeita N_Sd={args[0]}")

print(f"\n{ok} verificações OK — oráculos do pilar v1 conferem")
