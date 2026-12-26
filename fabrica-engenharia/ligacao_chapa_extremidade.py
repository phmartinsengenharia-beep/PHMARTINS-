"""Ligação viga-pilar chapa de extremidade — ordem de grandeza preliminar. NÃO é laudo/projeto.
Simplificações declaradas: T=M/z (z informado), tração igual nos parafusos do lado tracionado,
Ft,Rd=0,75*Ab*fub/1,35; Fv,Rd=0,40*Ab*fub/1,35 (1 plano, rosca no plano); interação quadrática;
SEM efeito alavanca (prying), sem chapa/solda/alma do pilar — subestima solicitação real nos parafusos."""
import math
AVISO="Ordem de grandeza preliminar. Não é projeto aprovado nem laudo."
def verificar(M_kNm,V_kN,z_m,n_paraf_tracao,n_paraf_total,d_mm,fub_MPa=825):
    for n,v in dict(M=M_kNm,V=V_kN,z=z_m,nt=n_paraf_tracao,n=n_paraf_total,d=d_mm).items():
        if v is None or float(v)<=0: raise ValueError(f"{n} deve ser > 0")
    Ab_mm2=math.pi*d_mm**2/4
    Ft_Rd=0.75*Ab_mm2*fub_MPa/1.35/1000; Fv_Rd=0.40*Ab_mm2*fub_MPa/1.35/1000
    Ft_Sd=(M_kNm/z_m)/n_paraf_tracao; Fv_Sd=V_kN/n_paraf_total
    inter=(Ft_Sd/Ft_Rd)**2+(Fv_Sd/Fv_Rd)**2
    return {"T_total_kN":round(M_kNm/z_m,1),"Ft_Sd_por_parafuso_kN":round(Ft_Sd,1),"Ft_Rd_kN":round(Ft_Rd,1),
      "Fv_Sd_por_parafuso_kN":round(Fv_Sd,1),"Fv_Rd_kN":round(Fv_Rd,1),
      "util_tracao":round(Ft_Sd/Ft_Rd,3),"util_cisalhamento":round(Fv_Sd/Fv_Rd,3),
      "interacao_quadratica":round(inter,3),"aviso":AVISO}
if __name__=="__main__":
    print(verificar(200,100,0.28,6,8,20))  # fictício M20 A325
