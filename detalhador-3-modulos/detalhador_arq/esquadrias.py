"""Lista de esquadrias paramétrica — módulo arquitetura do Detalhador.

Estimativa preliminar declarada: quantitativo/orçamento, não projeto,
não substitui levantamento, norma de desempenho nem RRT/ART.
Regras: área do vão = largura×altura; vidro = área×fração declarada;
ferragem por folha declarada; agrupamento por marca paramétrica
(tipo+largura+altura+folhas+material). Quantidade deve ser inteiro
positivo — bool recusado (defeito REV06 não se repete).
"""
import math
AVISO=("Estimativa preliminar declarada para quantitativo/orçamento. "
       "Não é projeto, não substitui levantamento nem RRT/ART.")
TIPOS={"janela","porta","porta_balcao","veneziana","fixo"}

def _pos(nome,v):
    if isinstance(v,bool) or not isinstance(v,(int,float)) or v<=0:
        raise ValueError(f"{nome} deve ser número positivo")
    return float(v)

def lista_esquadrias(itens, fracao_vidro=0.85, dobradicas_por_folha=3):
    if not itens: raise ValueError("informe ao menos uma esquadria")
    if not (0<fracao_vidro<=1): raise ValueError("fracao_vidro entre 0 e 1")
    grupos={}
    for i in itens:
        tipo=str(i.get("tipo","")).strip().lower()
        if tipo not in TIPOS: raise ValueError(f"tipo inválido: {tipo!r}")
        larg=_pos("largura_m",i.get("largura_m")); alt=_pos("altura_m",i.get("altura_m"))
        folhas=i.get("folhas",1); qtd=i.get("quantidade",1)
        for nome,v in (("folhas",folhas),("quantidade",qtd)):
            if isinstance(v,bool) or not isinstance(v,int) or v<1:
                raise ValueError(f"{nome} deve ser inteiro >= 1")
        material=str(i.get("material","a definir")).strip() or "a definir"
        comodo=str(i.get("comodo","")).strip()
        chave=(tipo,larg,alt,folhas,material)
        g=grupos.setdefault(chave,{"tipo":tipo,"largura_m":larg,"altura_m":alt,
            "folhas":folhas,"material":material,"quantidade":0,"comodos":[]})
        g["quantidade"]+=qtd
        if comodo: g["comodos"].append(comodo)
    linhas=[]; tot=dict(unidades=0,area_vao_m2=0.0,area_vidro_m2=0.0,
                        perimetro_m=0.0,dobradicas=0,fechaduras=0)
    for n,g in enumerate(sorted(grupos.values(),key=lambda x:(x["tipo"],-x["largura_m"])),1):
        area=g["largura_m"]*g["altura_m"]; q=g["quantidade"]
        vidro=0.0 if g["tipo"] in ("porta","veneziana") else area*fracao_vidro
        dob=0 if g["tipo"]=="fixo" else dobradicas_por_folha*g["folhas"]*q
        fech=q if g["tipo"] in ("porta","porta_balcao") else 0
        linhas.append({"marca":f"E{n:02d}",**g,"area_unitaria_m2":round(area,3),
            "area_total_m2":round(area*q,3),"area_vidro_total_m2":round(vidro*q,3),
            "dobradicas":dob,"fechaduras":fech})
        tot["unidades"]+=q; tot["area_vao_m2"]+=area*q
        tot["area_vidro_m2"]+=vidro*q
        tot["perimetro_m"]+=2*(g["largura_m"]+g["altura_m"])*q
        tot["dobradicas"]+=dob; tot["fechaduras"]+=fech
    materiais=[
        {"item":"Esquadria (un, por marca na lista)","quantidade":tot["unidades"],"preco_unit":0},
        {"item":"Vidro (m²)","quantidade":round(tot["area_vidro_m2"],2),"preco_unit":0},
        {"item":"Dobradiças (un)","quantidade":tot["dobradicas"],"preco_unit":0},
        {"item":"Fechaduras (un)","quantidade":tot["fechaduras"],"preco_unit":0},
    ]
    return {"aviso":AVISO,"lista":linhas,
            "totais":{k:(round(v,3) if isinstance(v,float) else v) for k,v in tot.items()},
            "materiais_orcamento_zerado":materiais}
