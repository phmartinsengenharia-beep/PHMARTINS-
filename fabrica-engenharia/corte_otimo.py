"""Corte ótimo de perfis v0 — barras comerciais, perda mínima (heurística best-fit decreasing).
Não garante ótimo global (bin packing é NP-difícil); compara 6m e 12m quando cabível. Kerf declarado."""
AVISO="Heurística de corte preliminar; confira lista de fabricação antes de cortar."
def _empacotar(pecas,barra,kerf):
    bins=[]
    for p in sorted(pecas,reverse=True):
        if p+kerf>barra: raise ValueError(f"Peça {p}m maior que barra {barra}m")
        candidatos=[b for b in bins if sum(b)+kerf*(len(b)+1)+p<=barra+1e-9]
        if candidatos:
            alvo=min(candidatos,key=lambda b: barra-(sum(b)+kerf*(len(b)+1)+p)); alvo.append(p)
        else: bins.append([p])
    return bins
def cortar(pecas_m,barras_m=(12.0,6.0),kerf_m=0.003):
    if not pecas_m or any(p<=0 for p in pecas_m): raise ValueError("Peças devem ser > 0")
    opcoes=[]
    for barra in barras_m:
        if max(pecas_m)+kerf_m<=barra:
            bins=_empacotar(pecas_m,barra,kerf_m)
            perda=len(bins)*barra-sum(pecas_m)-kerf_m*len(pecas_m)
            opcoes.append({"barra_m":barra,"n_barras":len(bins),"perda_m":round(perda,3),
                           "aproveitamento_pct":round(100*sum(pecas_m)/(len(bins)*barra),1),"bins":bins})
    if not opcoes: raise ValueError("Nenhuma barra comercial comporta a maior peça")
    melhor=min(opcoes,key=lambda o:(o["perda_m"],o["n_barras"]))
    return {**melhor,"opcoes":opcoes,"aviso":AVISO}
if __name__=="__main__":
    print(cortar([5.8,5.8,4.9,4.9,3.9,3.9,2.9]))
