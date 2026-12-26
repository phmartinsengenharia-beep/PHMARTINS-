"""Quadro de acabamentos por cômodo, ligado ao módulo de acabamentos
do Escritório LOPO+PHM (quantitativo) quando disponível no caminho.
Sem inventar material: campo ausente vira 'a definir' declarado.
"""
import sys, os
AVISO=("Quadro preliminar declarado. Material não informado aparece "
       "como 'a definir' — nunca inventado.")

def quadro_acabamentos(comodos, com_quantitativo=True):
    if not comodos: raise ValueError("informe ao menos um cômodo")
    linhas=[]
    for c in comodos:
        nome=str(c.get("nome","")).strip()
        if not nome: raise ValueError("cômodo sem nome")
        linha={"comodo":nome}
        for campo in ("piso","parede","teto","rodape","soleira","peitoril"):
            v=str(c.get(campo,"")).strip()
            linha[campo]=v if v else "a definir"
        linhas.append(linha)
    saida={"aviso":AVISO,"quadro":linhas,
           "pendencias_a_definir":sum(1 for l in linhas for v in l.values() if v=="a definir")}
    if com_quantitativo:
        for base in (os.path.expanduser("~/workspace/your_files/escritorio-lopo-phm"),
                     "escritorio-lopo-phm"):
            if os.path.isdir(base) and base not in sys.path: sys.path.insert(0,base)
        try:
            from escritorio.acabamentos import quantitativo_acabamentos
            saida["quantitativo"]=quantitativo_acabamentos(comodos)
        except Exception as e:  # ligação declarada, nunca silenciosa
            saida["quantitativo"]=None
            saida["quantitativo_erro"]=f"módulo de acabamentos indisponível: {e}"
    return saida
