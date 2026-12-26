"""Viga mista v1 — verificação preliminar/cross-check. NÃO é projeto aprovado nem laudo.
Novidades vs v0: inércia composta transformada, flecha composta, studs, cisalhamento do perfil.
Simplificações declaradas: Ec=5600*sqrt(fck) MPa; interação total; bloco plástico sem armadura da laje;
gamma flexão 1,10; gamma stud 1,25; Qn=min(0,5*A_sc*sqrt(fck*Ec), A_sc*fu_stud); sem FLT/FLM/FLA, sem fluência."""
import math
AVISO="Verificação preliminar/cross-check. Não é projeto aprovado nem laudo."

def verificar(A_cm2,d_cm,Ix_cm4,tw_cm,fy_MPa,h_laje_cm,b_ef_cm,fck_MPa,vao_m,w_kN_m,w_serv_kN_m=None,
              d_stud_mm=19,fu_stud_MPa=415,E_GPa=200):
    for n,v in dict(A=A_cm2,d=d_cm,Ix=Ix_cm4,tw=tw_cm,fy=fy_MPa,h=h_laje_cm,b=b_ef_cm,fck=fck_MPa,L=vao_m,w=w_kN_m).items():
        if v is None or float(v)<=0: raise ValueError(f"{n} deve ser > 0")
    w_serv = w_kN_m if w_serv_kN_m is None else w_serv_kN_m
    # Flexão plástica (v0)
    T=fy_MPa*A_cm2*0.1; Cmax=0.85*fck_MPa*b_ef_cm*h_laje_cm*0.1; C=min(T,Cmax)
    a=C/(0.85*fck_MPa*b_ef_cm*0.1); z=h_laje_cm-a/2+d_cm/2
    M_Rd=C*z/100/1.10; M_Sd=w_kN_m*vao_m**2/8
    # Seção transformada (concreto -> aço equivalente)
    Ec_MPa=5600*math.sqrt(fck_MPa); n_mod=(E_GPa*1000)/Ec_MPa; b_tr=b_ef_cm/n_mod
    A_c=b_tr*h_laje_cm; y_bar=(A_c*h_laje_cm/2 + A_cm2*(h_laje_cm+d_cm/2))/(A_c+A_cm2)
    I_tr=b_tr*h_laje_cm**3/12 + A_c*(y_bar-h_laje_cm/2)**2 + Ix_cm4 + A_cm2*(h_laje_cm+d_cm/2-y_bar)**2
    E=E_GPa*1e9; flecha_comp=5*(w_serv*1000)*vao_m**4/(384*E*I_tr*1e-8)*1000
    flecha_isol=5*(w_serv*1000)*vao_m**4/(384*E*Ix_cm4*1e-8)*1000
    # Studs: força horizontal total = C (interação total), metade de cada lado do momento máximo
    A_sc_mm2=math.pi*d_stud_mm**2/4
    Qn_kN=min(0.5*A_sc_mm2*math.sqrt(fck_MPa*Ec_MPa), A_sc_mm2*fu_stud_MPa)/1000
    n_studs_total=math.ceil(2*C/(Qn_kN/1.25))
    # Cisalhamento do perfil (alma)
    Aw_cm2=d_cm*tw_cm; V_Rd=0.6*fy_MPa*Aw_cm2*0.1/1.10; V_Sd=w_kN_m*vao_m/2
    return {"M_Rd_kNm":round(M_Rd,1),"M_Sd_kNm":round(M_Sd,1),"util_flexao":round(M_Sd/M_Rd,3),
      "Ec_MPa":round(Ec_MPa),"n_modular":round(n_mod,2),"I_composta_cm4":round(I_tr),
      "flecha_composta_mm":round(flecha_comp,2),"flecha_perfil_isolado_mm":round(flecha_isol,2),
      "limite_L_350_mm":round(vao_m*1000/350,2),
      "Qn_stud_kN":round(Qn_kN,1),"n_studs_total":n_studs_total,
      "V_Rd_kN":round(V_Rd,1),"V_Sd_kN":round(V_Sd,1),"util_cisalhamento":round(V_Sd/V_Rd,3),"aviso":AVISO}

if __name__=="__main__":
    # Fictício: W310x38,7 aprox. tw=0,67cm; laje 12; b_ef 200; fck30; vão 8m; w=25 (serviço 18) kN/m
    print(verificar(49.7,31.0,8510,0.67,345,12,200,30,8,25,w_serv_kN_m=18))
