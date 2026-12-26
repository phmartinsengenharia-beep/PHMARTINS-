"""Vento em galpão — NBR 6123 simplificado declarado. NÃO é projeto nem laudo.
q=0,613*Vk^2 (N/m2), Vk=V0*S1*S2*S3 (fatores informados). Cp genéricos declarados pelo usuário;
sem coeficientes internos/pressão localizada/torção — ordem de grandeza para pré-dimensionamento."""
AVISO="Vento simplificado preliminar. Não é projeto aprovado nem laudo."
def calcular(V0_ms,S1,S2,S3,areas_cp):
    """areas_cp: lista de (nome, area_m2, Cp)."""
    Vk=V0_ms*S1*S2*S3; q_Pa=0.613*Vk**2
    forcas=[{"nome":n,"area_m2":a,"Cp":cp,"forca_kN":round(q_Pa*cp*a/1000,1)} for n,a,cp in areas_cp]
    return {"Vk_ms":round(Vk,2),"q_kN_m2":round(q_Pa/1000,3),"forcas":forcas,
      "soma_absoluta_kN":round(sum(abs(f["forca_kN"]) for f in forcas),1),"aviso":AVISO}
if __name__=="__main__":
    # Fictício V0=40, parede barlavento 40x6 Cp+0,7; cobertura sucção 20x40 Cp-0,7 (genéricos)
    print(calcular(40,1.0,0.9,1.0,[("parede barlavento",240,0.7),("cobertura sucção",800,-0.7)]))
