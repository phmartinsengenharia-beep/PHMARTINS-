"""Laje steel deck / forma colaborante — vão preliminar. NÃO é laudo/projeto nem tabela de fabricante.
Simplificações declaradas: faixa de 1m como viga mista simples (deck=armadura tracionada As informada),
bloco 0,85fck, gamma global 1,40; serviço por regra genérica L/h<=25 declarada; sem fase construtiva,
sem cisalhamento longitudinal deck-concreto, sem fissuração/fluência. Fabricante manda no vão real."""
AVISO="Vão preliminar genérico. Não substitui tabela do fabricante nem projeto."
def verificar(h_cm,d_util_cm,As_deck_cm2_m,fy_deck_MPa,fck_MPa,w_kN_m2):
    for n,v in dict(h=h_cm,d=d_util_cm,As=As_deck_cm2_m,fy=fy_deck_MPa,fck=fck_MPa,w=w_kN_m2).items():
        if v is None or float(v)<=0: raise ValueError(f"{n} deve ser > 0")
    T=As_deck_cm2_m*fy_deck_MPa*0.1  # kN/m
    a=T/(0.85*fck_MPa*100*0.1)
    if a>=d_util_cm: raise ValueError("Bloco de compressão maior que altura útil — fora do modelo")
    M_Rd=T*(d_util_cm-a/2)/100/1.40  # kNm/m
    L_resist=(8*M_Rd/w_kN_m2)**0.5
    L_serv=25*h_cm/100
    return {"T_deck_kN_m":round(T,1),"bloco_a_cm":round(a,2),"M_Rd_kNm_m":round(M_Rd,2),
      "vao_max_resistencia_m":round(L_resist,2),"vao_max_servico_Lh25_m":round(L_serv,2),
      "vao_governante_m":round(min(L_resist,L_serv),2),"aviso":AVISO}
if __name__=="__main__":
    print(verificar(12,10,8,280,30,8))  # fictício
