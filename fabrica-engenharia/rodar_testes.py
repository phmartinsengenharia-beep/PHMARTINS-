"""Testes contra oráculos manuais independentes (contas nos comentários). Sem pytest."""
import math
from viga_mista_v1 import verificar as vm
from pilar_aco import verificar as pilar
from ligacao_chapa_extremidade import verificar as lig
from laje_steel_deck import verificar as deck
from quantitativo_galpao import quantificar
from corte_otimo import cortar
from vento_galpao import calcular as vento
from sapata_isolada import dimensionar
ok=0
def conf(nome,obtido,esperado,tol=0.01):
    global ok; assert abs(obtido-esperado)<=tol,(nome,obtido,esperado); ok+=1; print(f"OK {nome}: {obtido} (oráculo {esperado})")

# Viga mista: T=345*49,7*0,1=1714,7kN; z=25,82cm; M_Rd=1714,7*0,2582/1,1=402,5; M_Sd=25*64/8=200
r=vm(49.7,31.0,8510,0.67,345,12,200,30,8,25,w_serv_kN_m=18)
conf("viga M_Rd",r["M_Rd_kNm"],402.5,0.2); conf("viga util flexão",r["util_flexao"],0.497,0.002)
# Ec=5600*sqrt30=30672; n=6,52; I_tr manual ~33168 cm4; flecha composta 14,47mm < L/350=22,86
conf("viga Ec",r["Ec_MPa"],30672,2); conf("viga I composta",r["I_composta_cm4"],33168,5)
conf("viga flecha composta",r["flecha_composta_mm"],14.47,0.05)
assert r["flecha_composta_mm"]<r["limite_L_350_mm"]<r["flecha_perfil_isolado_mm"]; ok+=1; print("OK viga flecha: composta passa, isolada reprova")
# Stud: A_sc=283,5mm2; A_sc*fu=117,7kN governa; n=ceil(2*1714,7/(117,7/1,25))=ceil(36,4)=37
conf("stud Qn",r["Qn_stud_kN"],117.7,0.2); conf("n studs",r["n_studs_total"],37,0)
# Cisalhamento: Aw=31*0,67=20,77cm2; V_Rd=0,6*345*20,77*0,1/1,1=390,9; V_Sd=100
conf("viga V_Rd",r["V_Rd_kN"],390.9,0.3); conf("viga util cisalhamento",r["util_cisalhamento"],0.256,0.002)

# Pilar: I=49,7*16=795,2cm4; Ne=pi2*200e9*795,2e-8/16=981kN; lam0=sqrt(1714,7/981)=1,322; chi=0,658^1,748=0,481; Nc=0,481*1714,7/1,1=750
r=pilar(49.7,4.0,4.0,345,600)
conf("pilar Ne",r["Ne_kN"],981.0,1); conf("pilar lambda0",r["lambda0"],1.322,0.002)
conf("pilar chi",r["chi"],0.481,0.002); conf("pilar Nc_Rd",r["Nc_Rd_kN"],750.0,1); conf("pilar util",r["utilizacao"],0.80,0.002)
# Pilar curto KL=1m: lam0=0,33 chi~0,955 Nc~1489 util 600/1489=0,40
r2=pilar(49.7,4.0,1.0,345,600); assert r2["Nc_Rd_kN"]>1400 and r2["utilizacao"]<0.45; ok+=1; print("OK pilar curto:",r2["Nc_Rd_kN"],"kN")

# Ligação: T=200/0,28=714,3; Ft_Sd=119,0; Ft_Rd=0,75*314,2*825/1,35/1000=144,0; util=0,827
r=lig(200,100,0.28,6,8,20)
conf("ligação T",r["T_total_kN"],714.3,0.2); conf("ligação Ft_Rd",r["Ft_Rd_kN"],144.0,0.2)
conf("ligação util tração",r["util_tracao"],0.827,0.002); conf("ligação interação",r["interacao_quadratica"],0.71,0.01)
# Com 4 parafusos tracionados util=714,3/4/144=1,24 reprova (honestidade do modelo)
assert lig(200,100,0.28,4,8,20)["util_tracao"]>1.2; ok+=1; print("OK ligação 4 parafusos reprova")

# Deck: T=8*280*0,1=224; a=224/255=0,88; M_Rd=224*9,56/100/1,4=15,3; L_res=sqrt(8*15,3/8)=3,91; L_serv=3,0 governa
r=deck(12,10,8,280,30,8)
conf("deck M_Rd",r["M_Rd_kNm_m"],15.3,0.05); conf("deck vão resistência",r["vao_max_resistencia_m"],3.91,0.02)
conf("deck vão governante",r["vao_governante_m"],3.0,0.001)

# Galpão: pilares 9*2*6*45=4860; vigas 9*2*10,198*38=6975,5; terças 3840; travessas 1920; total 17595,5*1,05*1,08=19953,3; /800=24,94
r=quantificar(20,40,5,6,8,45,38,8,12,6,8)
conf("galpão pilares",r["pilares_kg"],4860,0.1); conf("galpão total",r["total_com_acrescimos_kg"],19953.3,1)
conf("galpão kg/m2",r["kg_por_m2"],24.94,0.02); assert r["itens_calculadora"][0]["preco_unitario"]==0; ok+=1; print("OK galpão item calculadora sem preço inventado")

# Corte: peças somam 32,1m; 3 barras 12m; perda=36-32,1-0,021=3,879; aproveitamento 89,2%
r=cortar([5.8,5.8,4.9,4.9,3.9,3.9,2.9])
conf("corte n barras",r["n_barras"],3,0); conf("corte perda",r["perda_m"],3.879,0.001)
conf("corte aproveitamento",r["aproveitamento_pct"],89.2,0.1)
try: cortar([13.0]); raise SystemExit("deveria errar")
except ValueError: ok+=1; print("OK corte peça maior que barra erra")

# Vento: Vk=36; q=0,613*1296=794Pa=0,794kN/m2; parede 0,794*0,7*240=133,5kN; cobertura -444,9kN
r=vento(40,1.0,0.9,1.0,[("parede",240,0.7),("cobertura",800,-0.7)])
conf("vento q",r["q_kN_m2"],0.794,0.001); conf("vento parede",r["forcas"][0]["forca_kN"],133.5,0.2)
conf("vento cobertura",r["forcas"][1]["forca_kN"],-444.9,0.3)

# Sapata: A=750/200=3,75; B=1,95; pressão=750/3,8025=197,2; M=197,2*1,95*0,775^2/2=115,5; As=6,56
r=dimensionar(750,200)
conf("sapata B",r["lado_B_m"],1.95,0.001); conf("sapata pressão",r["pressao_kPa"],197.2,0.2)
conf("sapata M",r["M_flexao_kNm"],115.5,0.3); conf("sapata As",r["As_aprox_cm2_total"],6.56,0.05)

print(f"\n{ok} verificações OK — todos os oráculos conferem")
