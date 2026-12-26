"""Quantitativo de aço de galpão — estimativa preliminar. NÃO é projeto nem lista de fabricação.
Pórticos simples biarticulados (geometria), terças/travessas por linhas informadas,
acréscimos declarados: contraventamento %, chapas/ligações %. Pesos kg/m informados pelo usuário."""
import math
AVISO="Estimativa preliminar de quantitativo. Não é projeto nem lista de fabricação."
def quantificar(largura_m,comprimento_m,espacamento_portico_m,altura_pilar_m,altura_cumeeira_m,
                kg_m_pilar,kg_m_viga,kg_m_terca,n_linhas_terca,kg_m_travessa=0,n_linhas_travessa=0,
                pct_contraventamento=5,pct_ligacoes=8):
    for n,v in dict(L=largura_m,C=comprimento_m,e=espacamento_portico_m,h=altura_pilar_m).items():
        if float(v)<=0: raise ValueError(f"{n} deve ser > 0")
    n_porticos=round(comprimento_m/espacamento_portico_m)+1
    comp_viga=math.hypot(largura_m/2,altura_cumeeira_m-altura_pilar_m)  # uma água
    pilares=n_porticos*2*altura_pilar_m*kg_m_pilar
    vigas=n_porticos*2*comp_viga*kg_m_viga
    tercas=n_linhas_terca*comprimento_m*kg_m_terca
    travessas=n_linhas_travessa*comprimento_m*kg_m_travessa
    subtotal=pilares+vigas+tercas+travessas
    total=subtotal*(1+pct_contraventamento/100)*(1+pct_ligacoes/100)
    area=largura_m*comprimento_m
    itens=[{"descricao":"Estrutura de aço galpão (estimativa)","quantidade":round(total,1),
            "unidade":"kg","preco_unitario":0}]  # preço 0: diretor preenche na calculadora, nada inventado
    return {"n_porticos":n_porticos,"comp_viga_uma_agua_m":round(comp_viga,2),
      "pilares_kg":round(pilares,1),"vigas_kg":round(vigas,1),"tercas_kg":round(tercas,1),
      "travessas_kg":round(travessas,1),"subtotal_kg":round(subtotal,1),
      "total_com_acrescimos_kg":round(total,1),"area_m2":area,"kg_por_m2":round(total/area,2),
      "itens_calculadora":itens,"aviso":AVISO}
if __name__=="__main__":
    # Fictício 20x40m, pórticos a cada 5m, pilar 6m cumeeira 8m
    print(quantificar(20,40,5,6,8,45,38,8,12,6,8))
