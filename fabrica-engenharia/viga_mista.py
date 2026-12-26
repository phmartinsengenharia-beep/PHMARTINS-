"""Viga mista aço-concreto v0 — verificação preliminar/cross-check (NBR 8800, método simplificado).
NÃO é projeto aprovado nem laudo. Sem responsabilidade técnica assumida.
Entradas SI: perfil (A cm2, d cm, Ix cm4, Wx cm3), fy MPa, laje (h cm, largura efetiva cm, fck MPa),
vão m, carga distribuída de cálculo kN/m. Saída: momento resistente plástico aproximado e flecha elástica."""
from decimal import Decimal, ROUND_HALF_UP
import math

def verificar(A_cm2, d_cm, Ix_cm4, fy_MPa, h_laje_cm, b_ef_cm, fck_MPa, vao_m, w_kN_m, E_GPa=200):
    for nome, v in dict(A=A_cm2,d=d_cm,Ix=Ix_cm4,fy=fy_MPa,h=h_laje_cm,b=b_ef_cm,fck=fck_MPa,L=vao_m,w=w_kN_m).items():
        if v is None or float(v) <= 0: raise ValueError(f"{nome} deve ser > 0")
    # Forças plásticas (kN): aço fy*A ; concreto 0,85*fck*b*h (bloco simplificado, sem armadura da laje)
    T_aço = fy_MPa * A_cm2 * 0.1          # MPa=N/mm2; cm2=100mm2 -> kN = fy*A*100/1000
    C_conc_max = 0.85 * fck_MPa * b_ef_cm * h_laje_cm * 0.1
    C = min(T_aço, C_conc_max)
    a_cm = C / (0.85 * fck_MPa * b_ef_cm * 0.1)   # profundidade do bloco
    # Braço de alavanca aprox.: centroide do aço a d/2 da face inferior da laje; bloco a a/2 do topo
    z_cm = h_laje_cm - a_cm/2 + d_cm/2
    M_Rd_kNm = C * z_cm / 100 / 1.10      # gamma simplificado único 1,10 (declarado, não normativo completo)
    M_Sd_kNm = w_kN_m * vao_m**2 / 8
    # Flecha elástica só do perfil de aço (conservadora, sem inércia composta) — declarada
    E = E_GPa*1e9; I = Ix_cm4*1e-8; L = vao_m; w = w_kN_m*1000
    flecha_mm = 5*w*L**4/(384*E*I)*1000
    return {
        "T_aco_kN": round(T_aço,1), "C_concreto_kN": round(C,1), "bloco_a_cm": round(a_cm,2),
        "braco_z_cm": round(z_cm,2), "M_Rd_kNm": round(M_Rd_kNm,1), "M_Sd_kNm": round(M_Sd_kNm,1),
        "utilizacao_flexao": round(M_Sd_kNm/M_Rd_kNm,3),
        "flecha_perfil_isolado_mm": round(flecha_mm,2), "limite_L_350_mm": round(vao_m*1000/350,2),
        "aviso": "Verificação preliminar/cross-check. Não é projeto aprovado nem laudo.",
    }

if __name__ == "__main__":
    # Caso fictício: W310x38,7 aprox. (A=49,7 cm2, d=31,0 cm, Ix=8510 cm4), fy=345, laje 12 cm, b_ef=200 cm, fck=30, vão 8 m, w=25 kN/m
    print(verificar(49.7, 31.0, 8510, 345, 12, 200, 30, 8, 25))
