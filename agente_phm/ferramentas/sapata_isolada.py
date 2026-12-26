"""Sapata isolada — ordem de grandeza preliminar. NÃO é projeto de fundação nem laudo.
Tensão admissível INFORMADA (fictícia no exemplo; real exige sondagem/estudo geotécnico).
Sem punção, sem recalque, sem momento — só área, pressão, altura e armadura de flexão aproximada."""
import math
AVISO="Ordem de grandeza preliminar. Fundação real exige sondagem e projeto."
def dimensionar(N_kN,sigma_adm_kPa,lado_pilar_m=0.4,fy_MPa=500):
    for n,v in dict(N=N_kN,s=sigma_adm_kPa,b=lado_pilar_m).items():
        if float(v)<=0: raise ValueError(f"{n} deve ser > 0")
    A_req=N_kN/sigma_adm_kPa
    B=math.ceil(math.sqrt(A_req)/0.05)*0.05  # arredonda p/ cima de 5 em 5 cm
    pressao=N_kN/B**2
    balanco=(B-lado_pilar_m)/2
    h=max(0.40,round(balanco/1.5/0.05)*0.05)  # rigidez aprox. declarada h>=balanco/1,5
    d=h-0.05
    M_kNm=pressao*B*balanco**2/2  # faixa total, flexão na face do pilar (aprox.)
    As_cm2=M_kNm*100/(0.9*d*100*(fy_MPa/1.15/10))  # M(kNcm)/(0,9*d(cm)*fyd(kN/cm2))
    return {"A_requerida_m2":round(A_req,2),"lado_B_m":round(B,2),"pressao_kPa":round(pressao,1),
      "utilizacao_pressao":round(pressao/sigma_adm_kPa,3),"altura_h_m":round(h,2),
      "M_flexao_kNm":round(M_kNm,1),"As_aprox_cm2_total":round(As_cm2,2),"aviso":AVISO}
if __name__=="__main__":
    print(dimensionar(750,200))  # fictício: N=750kN, sigma_adm=200kPa inventado p/ exemplo
