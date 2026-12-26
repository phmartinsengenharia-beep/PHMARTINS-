"""Pilar de aço — flambagem por flexão, verificação preliminar/cross-check. NÃO é laudo/projeto.
Curva NBR 8800: chi=0,658^(lambda0^2) se lambda0<=1,5; chi=0,877/lambda0^2 se >1,5.
Simplificações declaradas: Q=1 (sem flambagem local), gamma_a1=1,10, eixo único informado, sem flexo-compressão."""
import math
AVISO="Verificação preliminar/cross-check. Não é projeto aprovado nem laudo."
def verificar(A_cm2,r_cm,KL_m,fy_MPa,N_Sd_kN,E_GPa=200,Q=1.0):
    for n,v in dict(A=A_cm2,r=r_cm,KL=KL_m,fy=fy_MPa,N=N_Sd_kN).items():
        if v is None or float(v)<=0: raise ValueError(f"{n} deve ser > 0")
    I_cm4=A_cm2*r_cm**2
    Ne_kN=math.pi**2*(E_GPa*1e9)*(I_cm4*1e-8)/KL_m**2/1000
    N_pl=Q*A_cm2*fy_MPa*0.1
    lam0=math.sqrt(N_pl/Ne_kN)
    chi=0.658**(lam0**2) if lam0<=1.5 else 0.877/lam0**2
    Nc_Rd=chi*N_pl/1.10
    return {"esbeltez_KL_r":round(KL_m*100/r_cm,1),"Ne_kN":round(Ne_kN,1),"lambda0":round(lam0,3),
      "chi":round(chi,3),"Nc_Rd_kN":round(Nc_Rd,1),"N_Sd_kN":N_Sd_kN,"utilizacao":round(N_Sd_kN/Nc_Rd,3),"aviso":AVISO}
if __name__=="__main__":
    print(verificar(49.7,4.0,4.0,345,600))  # fictício: eixo fraco r=4cm, KL=4m
