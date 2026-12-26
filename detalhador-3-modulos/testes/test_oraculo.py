import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__),".."))
from detalhador_arq.esquadrias import lista_esquadrias
from detalhador_arq.quadro_acabamentos import quadro_acabamentos
ok=0
def conf(cond,msg):
    global ok; assert cond,msg; ok+=1
# Oráculo manual: 2 janelas 1,20x1,00 (2 folhas) + 1 porta 0,80x2,10
r=lista_esquadrias([
 {"tipo":"janela","largura_m":1.2,"altura_m":1.0,"folhas":2,"quantidade":2,"material":"alumínio","comodo":"sala"},
 {"tipo":"porta","largura_m":0.8,"altura_m":2.1,"folhas":1,"quantidade":1,"material":"madeira","comodo":"sala"}])
t=r["totais"]
conf(t["unidades"]==3,"unidades"); conf(abs(t["area_vao_m2"]-(2*1.2+1.68))<1e-9,"área vão 4,08")
conf(abs(t["area_vidro_m2"]-2*1.2*0.85)<1e-9,"vidro 2,04")
conf(t["dobradicas"]==2*2*3+1*3,"dobradiças 15"); conf(t["fechaduras"]==1,"fechadura")
conf(len(r["lista"])==2 and r["lista"][0]["marca"]=="E01","marcas")
# Agrupamento paramétrico: mesma marca soma
r2=lista_esquadrias([{"tipo":"janela","largura_m":1.0,"altura_m":1.0,"quantidade":1},
                     {"tipo":"janela","largura_m":1.0,"altura_m":1.0,"quantidade":2}])
conf(len(r2["lista"])==1 and r2["totais"]["unidades"]==3,"agrupamento")
# Recusas (defeito REV06: quantidade true)
for ruim in ({"tipo":"janela","largura_m":1,"altura_m":1,"quantidade":True},
             {"tipo":"janela","largura_m":0,"altura_m":1},
             {"tipo":"telhado","largura_m":1,"altura_m":1},
             {"tipo":"porta","largura_m":0.8,"altura_m":2.1,"folhas":0}):
    try: lista_esquadrias([ruim]); raise AssertionError("devia recusar")
    except ValueError: ok+=1
# Quadro ligado ao quantitativo de acabamentos
q=quadro_acabamentos([{"nome":"sala","area_m2":20,"perimetro_m":18,"pe_direito_m":2.8,
  "vaos_m2":4.08,"largura_portas_m":0.8,"piso":"porcelanato","parede":"tinta acrílica"}])
conf(q["quadro"][0]["piso"]=="porcelanato","quadro piso")
conf(q["quadro"][0]["teto"]=="a definir","não inventa")
conf(q["pendencias_a_definir"]==4,"pendências contadas")
conf(q["quantitativo"] is not None,"ligação acabamentos")
# Oráculo: parede líquida = 18*2,8-4,08 = 46,32; blocos ceil(46,32*12,5)=579
conf(abs(q["quantitativo"]["totais"]["parede_liquida_m2"]-46.32)<1e-9,"parede líquida")
conf(q["quantitativo"]["totais"]["blocos"]==579,"blocos 579")
print(f"ORÁCULO OK: {ok} verificações")
