"""Testes de escada_metalica.py e terca_cobertura.py contra oráculos manuais.

Python puro, sem pytest:  python3 rodar_testes_escada_terca.py
As contas do oráculo estão nos comentários, feitas à mão a partir das
fórmulas declaradas nos módulos (não copiadas da saída do código).
Dados todos fictícios; verificação preliminar, não é projeto/laudo.
"""
import math
from escada_metalica import verificar as escada
from terca_cobertura import verificar as terca

ok = 0


def conf(nome, obtido, esperado, tol=0.01):
    global ok
    assert abs(obtido - esperado) <= tol, (nome, obtido, esperado)
    ok += 1
    print(f"OK {nome}: {obtido} (oráculo {esperado})")


# ---------------------------------------------------------------- escada ----
# Caso fictício: desnível 3,15 m; largura 1,20 m; q_Sd=4,2; q_serv=3,0 kN/m2;
# P_conc=1,4 kN; W_degrau=4 cm3; W_long=60 cm3; I_long=600 cm4; fy=250 MPa;
# massa 55 kg/m por longarina.
# Oráculo geometria: n=round(3,15/0,175)=18; e=3,15/18=0,175 m;
# p=0,63-2*0,175=0,28 m; Blondel=0,63; ângulo=atan(0,175/0,28)=32,01 graus;
# comp. horizontal=17*0,28=4,76 m; inclinado=sqrt(3,15^2+4,76^2)=5,708 m.
r = escada(3.15, 1.20, 4.2, 3.0, 1.4, 4, 60, 600, 250, 55)
g = r["geometria"]
conf("escada n_espelhos", g["n_espelhos"], 18, 0)
conf("escada espelho m", g["espelho_m"], 0.175, 0.0001)
conf("escada piso m", g["piso_m"], 0.28, 0.0001)
conf("escada Blondel m", g["blondel_2e_mais_p_m"], 0.63, 0.0001)
assert g["blondel_na_faixa_062_064"]; ok += 1; print("OK escada Blondel na faixa 0,62-0,64")
conf("escada ângulo graus", g["angulo_graus"], 32.01, 0.02)
conf("escada comp. horizontal m", g["comp_horizontal_m"], 4.76, 0.001)
conf("escada comp. inclinado m", g["comp_inclinado_m"], 5.708, 0.002)

# Oráculo degrau: w=4,2*0,28=1,176 kN/m; M_dist=1,176*1,20^2/8=0,212 kN*m;
# M_conc=1,4*1,20/4=0,420 kN*m (governa); M_Rd=4*250/1000/1,10=0,909 kN*m;
# utilização=0,420/0,909=0,462.
d = r["degrau"]
conf("degrau M_dist kNm", d["M_dist_kNm"], 0.212, 0.002)
conf("degrau M_conc kNm", d["M_conc_kNm"], 0.420, 0.001)
assert d["hipotese_governante"] == "concentrada"; ok += 1
print("OK degrau: hipótese concentrada governa")
conf("degrau M_Rd kNm", d["M_Rd_kNm"], 0.909, 0.002)
conf("degrau utilização", d["utilizacao"], 0.462, 0.002)

# Oráculo longarina: w_h=4,2*1,20/2=2,52 kN/m; M=2,52*4,76^2/8=7,137 kN*m;
# M_Rd=60*250/1000/1,10=13,636 kN*m; util=7,137/13,636=0,523.
# Flecha serv: w_h=3,0*1,20/2=1,80; cos(32,01°)=0,848; w_n=1,80*0,848^2=1,294
# kN/m; delta_normal=5*1294*5,708^4/(384*200e9*600e-8)=14,91 mm;
# delta_vertical=14,91/0,848=17,58 mm; limite=5708/300=19,03 mm; util=0,924.
lon = r["longarina"]
conf("longarina M_Sd kNm", lon["M_Sd_kNm"], 7.137, 0.005)
conf("longarina M_Rd kNm", lon["M_Rd_kNm"], 13.636, 0.005)
conf("longarina util flexão", lon["util_flexao"], 0.523, 0.002)
conf("longarina flecha vertical mm", lon["flecha_vertical_mm"], 17.58, 0.05)
conf("longarina limite flecha mm", lon["limite_flecha_mm"], 19.03, 0.05)
conf("longarina util flecha", lon["util_flecha"], 0.924, 0.003)

# Oráculo vibração: f1=(pi/2)*sqrt(200e9*600e-8/(55*5,708^4))
# =(pi/2)*sqrt(1,2e6/58384)=(pi/2)*4,534=7,12 Hz; util=5/7,12=0,702.
v = r["vibracao"]
conf("escada f1 Hz", v["f1_Hz"], 7.12, 0.02)
conf("escada util vibração", v["utilizacao_fmin_sobre_f1"], 0.702, 0.003)
conf("escada utilização máxima (flecha)", r["utilizacao_maxima"], 0.924, 0.003)

# Honestidade do modelo: longarina fraca (I=200 cm4) reprova na flecha.
r_fraca = escada(3.15, 1.20, 4.2, 3.0, 1.4, 4, 60, 200, 250, 55)
assert r_fraca["longarina"]["util_flecha"] > 2.5; ok += 1
print("OK escada longarina fraca reprova na flecha:", r_fraca["longarina"]["util_flecha"])
# Entrada inválida erra.
try:
    escada(0, 1.2, 4.2, 3.0, 1.4, 4, 60, 600, 250, 55)
    raise SystemExit("deveria errar")
except ValueError:
    ok += 1; print("OK escada desnível zero erra")

# ----------------------------------------------------------------- terça ----
# Caso fictício: vão 6,0 m; espaçamento 1,8 m; inclinação 15 graus;
# q_Sd=1,40; q_serv=1,00 kN/m2; Wx=85; Wy=18 cm3; Ix=850; Iy=90 cm4;
# fy=250 MPa; 1 tirante central d=12 mm, L_tirante=3,6 m.
# Oráculo componentes: w_v=1,40*1,8=2,52 kN/m; cos15=0,9659 -> w_perp=2,434;
# sin15=0,2588 -> w_par=0,652 kN/m; L_y=6/2=3,0 m.
r = terca(6.0, 1.8, 15, 1.40, 1.00, 85, 18, 850, 90, 250)
c = r["componentes"]
conf("terça w_vertical kN/m", c["w_vertical_Sd_kN_m"], 2.52, 0.001)
conf("terça w_perp kN/m", c["w_perp_Sd_kN_m_eixo_forte"], 2.434, 0.002)
conf("terça w_par kN/m", c["w_par_Sd_kN_m_eixo_fraco"], 0.652, 0.002)
conf("terça Ly m", c["vao_eixo_fraco_Ly_m"], 3.0, 0.001)

# Oráculo flexão oblíqua: Mx=2,434*6^2/8=10,954; Mx_Rd=85*250/1000/1,1=19,318;
# util_x=0,567. My=0,652*3^2/8=0,734; My_Rd=18*250/1000/1,1=4,091;
# util_y=0,179. Interação=0,567+0,179=0,746.
# Sem tirante: My=0,652*36/8=2,935; util_y=0,717; interação=1,284 (reprova).
f = r["flexao_obliqua"]
conf("terça Mx_Sd kNm", f["Mx_Sd_kNm"], 10.954, 0.005)
conf("terça Mx_Rd kNm", f["Mx_Rd_kNm"], 19.318, 0.005)
conf("terça util_x", f["util_x"], 0.567, 0.002)
conf("terça My_Sd kNm", f["My_Sd_kNm"], 0.734, 0.003)
conf("terça My_Rd kNm", f["My_Rd_kNm"], 4.091, 0.003)
conf("terça util_y", f["util_y"], 0.179, 0.002)
conf("terça interação linear", f["interacao_linear"], 0.746, 0.003)
conf("terça interação sem tirante", f["interacao_sem_tirante"], 1.284, 0.003)
assert f["interacao_linear"] < 1 < f["interacao_sem_tirante"]; ok += 1
print("OK terça: com tirante passa na triagem, sem tirante reprova")

# Oráculo flecha serv: w_v=1,80; w_perp=1,739; delta_perp=
# 5*1739*6^4/(384*200e9*850e-8)=17,26 mm; w_par=0,466;
# delta_par=5*466*3^4/(384*200e9*90e-8)=2,73 mm;
# resultante=sqrt(17,26^2+2,73^2)=17,47 mm; limite=6000/200=30 mm; util=0,582.
fl = r["flecha"]
conf("terça flecha perp mm", fl["perp_mm"], 17.26, 0.05)
conf("terça flecha par mm", fl["par_mm"], 2.73, 0.03)
conf("terça flecha resultante mm", fl["resultante_mm"], 17.47, 0.05)
conf("terça util flecha", fl["utilizacao"], 0.582, 0.003)

# Oráculo tirante: N_Sd=w_par_Sd*L_y=0,652*3=1,957 kN;
# A=pi*12^2/4=113,1 mm2; N_Rd=113,1*250/1,1/1000=25,70 kN; util=0,076.
# Rigidez k=E*A/L=200e9*113,1e-6/3,6=6,28 kN/mm. N_serv=0,466*3=1,398 kN;
# alongamento=1398*3,6/(200e9*113,1e-6)=0,222 mm.
t = r["tirante"]
conf("tirante N_Sd kN", t["N_Sd_kN"], 1.957, 0.003)
conf("tirante A mm2", t["A_mm2"], 113.1, 0.1)
conf("tirante N_Rd kN", t["N_Rd_secao_bruta_kN"], 25.70, 0.03)
conf("tirante utilização", t["utilizacao"], 0.076, 0.002)
conf("tirante rigidez kN/mm", t["rigidez_k_kN_mm"], 6.28, 0.02)
conf("tirante alongamento serv mm", t["alongamento_serv_mm"], 0.222, 0.003)
conf("terça utilização máxima (interação)", r["utilizacao_maxima"], 0.746, 0.003)

# Telhado plano (alfa=0): w_par=0, My=0, interação = util_x apenas.
r_plana = terca(6.0, 1.8, 0, 1.40, 1.00, 85, 18, 850, 90, 250)
assert r_plana["flexao_obliqua"]["My_Sd_kNm"] == 0; ok += 1
print("OK terça plana: My=0, interação =", r_plana["flexao_obliqua"]["interacao_linear"])
# Entradas inválidas erram.
for chamada in (lambda: terca(6, 1.8, 75, 1.4, 1.0, 85, 18, 850, 90, 250),
                lambda: terca(6, 1.8, 15, 1.4, 1.0, 85, 18, 850, 90, 250, n_tirantes=-1)):
    try:
        chamada()
        raise SystemExit("deveria errar")
    except ValueError:
        ok += 1
print("OK terça inclinação/tirantes inválidos erram")

print(f"\n{ok} verificações OK — todos os oráculos conferem")
