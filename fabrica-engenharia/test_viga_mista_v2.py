"""Testes da viga_mista_v2 contra oráculo manual independente. Sem pytest:
rodar com `python3 test_viga_mista_v2.py` nesta pasta.

ORÁCULO MANUAL (caso fictício principal; contas feitas fora do módulo):
Perfil fictício: A=49,7 cm2, d=31 cm, Ix=8510 cm4, tw=0,67, bf=16,5, tf=0,97,
ry=3,9 cm, Zx=630 cm3, fy=345 MPa. Laje h=12, b_ef=200 cm, fck=30, vão 8 m.
- Sx = 2*8510/31 = 549,0 cm3. Mp = 630*345/1000 = 217,35 kN·m.
  Mr = 0,7*345*549,0/1000 = 132,6 kN·m.
- FLM: lambda_f = 16,5/(2*0,97) = 8,51; lambda_p = 0,38*sqrt(200000/345)
  = 0,38*24,08 = 9,15. lambda_f < lambda_p => M_n = Mp;
  M_Rd,FLM = 217,35/1,10 = 197,6 kN·m. M_Sd,constr = 8*8^2/8 = 64 kN·m;
  util_FLM = 64/197,6 = 0,324.
- FLT: Lp = 1,76*3,9*24,08/100 = 1,65 m;
  Lr = pi*3,9*sqrt(200000/(0,7*345))/100 = pi*3,9*28,78/100 = 3,53 m.
  Lb=2,0 m entre Lp e Lr, Cb=1:
  M_n = 217,35 - (217,35-132,6)*(2,0-1,65)/(3,53-1,65) = 201,6 kN·m;
  M_Rd,FLT = 183,3 kN·m; util_FLT = 64/183,3 = 0,349.
- Interação total: T = 345*49,7*0,1 = 1714,7 kN;
  Cmax = 0,85*30*200*12*0,1 = 6120 kN; C = 1714,7 kN;
  a = 1714,7/(0,85*30*200*0,1) = 3,36 cm; z = 12 - 1,68 + 15,5 = 25,82 cm;
  M_total,Rk = 1714,7*0,2582 = 442,7 kN·m (confere com a v1: /1,10 = 402,5).
- Parcial eta=0,75: M_Rk = 217,35 + 0,75*(442,7-217,35) = 386,4 kN·m;
  M_Rd = 351,2 kN·m; M_Sd = 25*64/8 = 200 kN·m; util = 200/351,2 = 0,569.
- Stud 19 mm: A_sc = 283,5 mm2; Ec = 5600*sqrt(30) = 30672 MPa;
  Qn = min(0,5*283,5*sqrt(30*30672), 283,5*415)/1000 = min(136,0; 117,7)
  = 117,7 kN. Por meio vão: teto(0,75*1714,7/(117,7/1,25)) = teto(13,66)
  = 14; total 28. eta_realizado = 14*94,1/1714,7 = 0,769.
- Fluência phi=2: Ec,ef = 30672/3 = 10224 MPa; n = 200000/30672 = 6,52;
  n_LT = 19,56. Inércias transformadas manuais: I_curta = 33168 cm4
  (confere com a v1), I_longa = 26333 cm4.
  Flecha imediata (12+6=18 kN/m, I_curta) = 14,47 mm (v1).
  Longa duração: perm 12 kN/m em I_longa = 12,15 mm + var 6 kN/m em
  I_curta = 4,82 mm => 16,98 mm < L/350 = 22,86 mm; util = 0,743.
- Cisalhamento (v1): V_Rd = 390,9 kN; V_Sd = 100 kN; util = 0,256.
"""
from viga_mista_v2 import verificar

ok = 0


def conf(nome, obtido, esperado, tol=0.01):
    global ok
    assert abs(obtido - esperado) <= tol, (nome, obtido, esperado)
    ok += 1
    print(f"OK {nome}: {obtido} (oráculo {esperado})")


BASE = dict(eta_interacao=0.75, Lb_construcao_m=2.0, w_construcao_kN_m=8,
            w_perm_serv_kN_m=12, w_var_serv_kN_m=6, phi_fluencia=2.0)
ARGS = (49.7, 31.0, 8510, 0.67, 16.5, 0.97, 3.9, 630, 345, 12, 200, 30, 8, 25)

r = verificar(*ARGS, **BASE)
conf("FLM lambda mesa", r["lambda_mesa"], 8.51, 0.01)
conf("FLM lambda_p", r["lambda_p_mesa"], 9.15, 0.01)
conf("FLM M_Rd", r["M_Rd_FLM_kNm"], 197.6, 0.2)
conf("FLM util construção", r["util_FLM_construcao"], 0.324, 0.002)
conf("FLT Lp", r["Lp_m"], 1.65, 0.01)
conf("FLT Lr", r["Lr_m"], 3.53, 0.01)
conf("FLT M_Rd", r["M_Rd_FLT_kNm"], 183.3, 0.3)
conf("FLT util construção", r["util_FLT_construcao"], 0.349, 0.002)
conf("M_total Rk", r["M_total_Rk_kNm"], 442.7, 0.3)
conf("M_Rd parcial eta=0,75", r["M_Rd_parcial_kNm"], 351.2, 0.3)
conf("util flexão parcial", r["util_flexao_parcial"], 0.569, 0.002)
conf("Qn stud", r["Qn_stud_kN"], 117.7, 0.2)
conf("studs por meio vão", r["n_studs_por_meio_vao"], 14, 0)
conf("studs total", r["n_studs_total"], 28, 0)
conf("eta realizado", r["eta_realizado_design"], 0.769, 0.002)
conf("Ec efetivo phi=2", r["Ec_efetivo_MPa"], 10224, 2)
conf("n modular longa", r["n_modular_longa"], 19.56, 0.02)
conf("I curta", r["I_curta_cm4"], 33168, 5)
conf("I longa", r["I_longa_cm4"], 26333, 5)
conf("flecha imediata", r["flecha_imediata_mm"], 14.47, 0.05)
conf("flecha longa duração", r["flecha_longa_duracao_mm"], 16.98, 0.05)
conf("util flecha longa", r["util_flecha_longa"], 0.743, 0.002)
conf("util cisalhamento", r["util_cisalhamento"], 0.256, 0.002)
assert r["passa_preliminar"] is True
ok += 1
print("OK caso principal passa na triagem preliminar")

# eta=1 deve reproduzir a v1: M_Rd = 442,7/1,10 = 402,5; studs teto(18,2)=19/meio
r1 = verificar(*ARGS, **{**BASE, "eta_interacao": 1.0})
conf("eta=1 M_Rd (=v1)", r1["M_Rd_parcial_kNm"], 402.5, 0.3)
conf("eta=1 studs total", r1["n_studs_total"], 38, 0)

# phi=0: sem fluência, flecha longa = imediata = 14,47 mm
r0 = verificar(*ARGS, **{**BASE, "phi_fluencia": 0.0})
conf("phi=0 flecha longa=imediata", r0["flecha_longa_duracao_mm"], 14.47, 0.05)

# FLT elástica Lb=5 m > Lr: M_n = pi^2*200000*549,0/(500/3,9)^2/1000 = 65,9;
# M_Rd = 59,9 kN·m < M_Sd,constr=64 => reprova na triagem (honestidade)
r2 = verificar(*ARGS, **{**BASE, "Lb_construcao_m": 5.0})
conf("FLT Lb=5 M_Rd", r2["M_Rd_FLT_kNm"], 59.9, 0.3)
assert r2["util_FLT_construcao"] > 1 and r2["passa_preliminar"] is False
ok += 1
print("OK FLT com Lb=5 m reprova na triagem:", r2["util_FLT_construcao"])

# FLM não compacta bf=24: lambda=12,37 entre 9,15 e 24,08;
# M_n = 217,35-(217,35-132,6)*(12,37-9,15)/(24,08-9,15) = 199,1; M_Rd=181,0
r3 = verificar(49.7, 31.0, 8510, 0.67, 24.0, 0.97, 3.9, 630,
               345, 12, 200, 30, 8, 25, **BASE)
conf("FLM não compacta M_Rd", r3["M_Rd_FLM_kNm"], 181.0, 0.3)

# Validações
for kwargs in ({"eta_interacao": 0}, {"eta_interacao": 1.2},
               {"phi_fluencia": -1}):
    try:
        verificar(*ARGS, **{**BASE, **kwargs})
        raise SystemExit(f"deveria errar: {kwargs}")
    except ValueError:
        ok += 1
        print(f"OK validação rejeita {kwargs}")

print(f"\n{ok} verificações OK — oráculos da viga mista v2 conferem")
