"""Selftest único: oráculos fictícios de cada ferramenta + integridade do pacote.
Uso: python3 -m agente_phm.selftest   (exit 0 = íntegro)"""
import sys
from .nucleo import chamar, listar, carregar_regras

CASOS = [
    ("viga_mista", dict(A_cm2=49.7,d_cm=31.0,Ix_cm4=8510,tw_cm=0.65,fy_MPa=345,h_laje_cm=12,
                        b_ef_cm=200,fck_MPa=30,vao_m=8,w_kN_m=25,w_serv_kN_m=18), "M_Rd_kNm", 402.5, 1.0),
    ("pilar_aco", dict(A_cm2=49.7,r_cm=4.0,KL_m=4.0,fy_MPa=345,N_Sd_kN=600), None, None, None),
    ("solda_filete", dict(perna_mm=6,F_Sd_kN=180), None, None, None),
    ("sapata_isolada", dict(N_kN=750,sigma_adm_kPa=200), None, None, None),
    ("vento_galpao", dict(V0_ms=40,S1=1.0,S2=0.9,S3=1.0,areas_cp=[["parede",100,0.8]]), None, None, None),
    ("corte_otimo", dict(pecas_m=[5.0,4.0,3.0]), None, None, None),
    ("orcamento", dict(itens=[{"descricao":"Aço","quantidade":100,"unidade":"kg","preco_unitario":"18.50"}],
                       bdi_percentual=20), "total", "2220.00", None),
    ("vibracao_piso", dict(E_Pa=200e9,I_m4=8510e-8,m_kg_m=500,L_m=8,uso="residencial_escritorio"), None, None, None),
    # --- v1.1: ferramentas integradas da Fábrica PHM (oráculos já registrados
    # nos módulos/testes da fábrica; contas manuais nos comentários de origem) ---
    # Pórtico fictício vão 20 m, w=12 kN/m, H=30 kN: pilar_dir util. flexão 0,902
    ("portico_galpao", dict(w_viga_kN_m=12.0, H_vento_kN=30.0),
     "esforcos.pilar_dir.utilizacao_flexao_preliminar", 0.902, 0.002),
    # Mezanino fictício 12x8 m: 2560+1584+1024=5168 kg, +5% = 5426,4 kg
    ("mezanino_r11", {}, "quantitativo.total_kg", 5426.4, 0.1),
    # Escada fictícia desnível 3,15 m: util. máxima (flecha longarina) 0,924
    ("escada_metalica", dict(desnivel_m=3.15, largura_m=1.20, q_Sd_kN_m2=4.2,
        q_serv_kN_m2=3.0, P_conc_Sd_kN=1.4, W_degrau_cm3=4, W_longarina_cm3=60,
        I_longarina_cm4=600, fy_MPa=250, massa_longarina_kg_m=55),
     "utilizacao_maxima", 0.924, 0.003),
    # Terça fictícia vão 6 m, 15 graus, 1 tirante: interação oblíqua 0,567+0,179=0,746
    ("terca_cobertura", dict(vao_m=6.0, espacamento_m=1.8, inclinacao_graus=15,
        q_Sd_kN_m2=1.40, q_serv_kN_m2=1.00, Wx_cm3=85, Wy_cm3=18, Ix_cm4=850,
        Iy_cm4=90, fy_MPa=250),
     "flexao_obliqua.interacao_linear", 0.746, 0.003),
    # Base fictícia 50x60 cm, N=600 kN, M=180 kN.m: q_max=11,82 MPa
    ("base_pilar", dict(B_cm=50, L_cm=60, N_Sd_kN=600, M_Sd_kNm=180, z_cm=44,
        balanco_c_cm=10), "q_max_MPa", 11.82, 0.02),
    # Ligação fictícia M=200 kN.m, z=0,28 m, 6 parafusos M20: util. tração 0,827
    ("ligacao_chapa_extremidade", dict(M_kNm=200, V_kN=100, z_m=0.28,
        n_paraf_tracao=6, n_paraf_total=8, d_mm=20), "util_tracao", 0.827, 0.002),
    # Steel deck fictício h=12 cm: M_Rd=15,3 kN.m/m
    ("laje_steel_deck", dict(h_cm=12, d_util_cm=10, As_deck_cm2_m=8,
        fy_deck_MPa=280, fck_MPa=30, w_kN_m2=8), "M_Rd_kNm_m", 15.3, 0.05),
    # Galpão fictício 20x40 m: total 19953 kg = 24,94 kg/m2 (dois oráculos)
    ("quantitativo_galpao", dict(largura_m=20, comprimento_m=40,
        espacamento_portico_m=5, altura_pilar_m=6, altura_cumeeira_m=8,
        kg_m_pilar=45, kg_m_viga=38, kg_m_terca=8, n_linhas_terca=12,
        kg_m_travessa=6, n_linhas_travessa=8),
     [("total_com_acrescimos_kg", 19953, 1), ("kg_por_m2", 24.94, 0.02)], None, None),
    # --- v1.1 engenharia nova (oráculos manuais nos módulos de origem) ---
    ("contraventamento_x", dict(b_m=6,h_m=4,V_Sd_kN=100,A_cm2=10,r_cm=3),
     [("N_diag_kN",120.19,0.01),("utilizacao",0.383,0.002)], None, None),
    ("trelica_plana", dict(nos={0:(0,0),1:(8,0),2:(4,2)},barras=[(0,1),(0,2),(2,1)],
        apoios={0:(True,True),1:(False,True)},cargas={2:(0,-100)}),
     "residuo_equilibrio_kN", 0, 0.001),
    ("muro_arrimo", dict(H_m=3,B_m=1.8,gamma_solo_kN_m3=18,phi_graus=30),
     [("empuxo_Pa_kN_m",27.0,0.01),("q_max_kPa",122.0,0.1)], None, None),
    ("reservatorio_metalico", dict(D_m=6,H_m=4,t_adotada_mm=6),
     [("volume_m3",113.097,0.01),("utilizacao",0.833,0.002)], None, None),
    ("plataforma_guarda_corpo", dict(L_m=4,w_kN_m=10,W_viga_cm3=100,I_viga_cm4=2000,W_montante_cm3=20),
     "utilizacao", 0.638, 0.002),
    ("ponte_rolante", dict(L_m=10,carga_roda_kN=100,n_rodas=2,espacamento_m=2,W_adotado_cm3=2000,I_adotado_cm4=150000),
     [("M_max_sem_impacto_kNm",405,0.1),("utilizacao",0.807,0.002)], None, None),
    # --- v1.2 pendencias pre-ART (oraculos manuais nos modulos de origem) ---
    # Manta k'=10MN/m3, m=100: f0=50,33 Hz, T=1,02 (nao isola 7 Hz)
    ("piso_flutuante_academia", dict(f1_Hz=6.94, massa_modal_kg=25000,
        F_h_N=1471, f_exc_Hz=7.0),
     [("f0_flutuante_Hz",50.33,0.05),("utilizacao_aceleracao_sem",1.869,0.01)], None, None),
    # Galpao ficticio: theta=0,0564, B2=1,060
    ("pdelta_vento_portico", dict(P_total_kN=240, H_kN=30, delta_mm=42.3,
        altura_pav_m=6, M1_kNm=339.6),
     [("theta",0.0564,0.0005),("B2",1.060,0.002)], None, None),
]

# --- v1.3 Radar lote 010: linter de memoria (casos ficticios) ---
def casos_linter(falhas):
    import pathlib
    def lint(texto, tipo="handoff"):
        return chamar("linter_memoria",
                      {"texto": texto, "tipo": tipo, "hoje": "2026-12-25"})["resultado"]
    def codigos(r):
        return {a["codigo"] for a in r["achados"]}
    def espera(nome, cond):
        print(("OK  " if cond else "FALHA ") + "linter: " + nome)
        if not cond:
            falhas.append("linter: " + nome)
    base = "# HANDOFF ficticio\nuntil: 2027-01-31\nEstado: ficticio.\n"
    r = lint(base)
    espera("handoff enxuto valido aprova", r["ok"] and r["until"] == "2027-01-31"
           and r["metricas"]["tokens_estimados"] < 1500)
    r = lint(base.replace("2027-01-31", "2020-01-01"))
    espera("until vencido flagra", not r["ok"] and "UNTIL_VENCIDO" in codigos(r))
    r = lint("# HANDOFF ficticio\nEstado: sem validade.\n")
    espera("until ausente flagra", not r["ok"] and "UNTIL_AUSENTE" in codigos(r))
    r = lint(base.replace("2027-01-31", "31/01/2027"))
    espera("until invalido flagra", not r["ok"] and "UNTIL_INVALIDO" in codigos(r))
    # credencial ficticia montada por concatenacao: nenhum segredo literal no pacote
    segredo_ficticio = "Abcd" + "1234" + "Efgh" + "5678"
    r = lint(base + "sen" + "ha = " + segredo_ficticio + "\n")
    espera("credencial aparente flagra sem devolver valor",
           not r["ok"] and "CREDENCIAL_APARENTE" in codigos(r)
           and segredo_ficticio not in str(r))
    r = lint(base + "chave: " + "sk" + "-" + "A" * 24 + "\n")
    espera("prefixo conhecido flagra", not r["ok"]
           and "CREDENCIAL_APARENTE" in codigos(r))
    r = lint(base + "token=<seu-token-do-cofre>\n")
    espera("placeholder aceito", r["ok"])
    r = lint(base + "palavra " * 2000)
    espera("handoff grande flagra", not r["ok"] and "HANDOFF_GRANDE" in codigos(r))
    r = lint("until: 2027-01-31\n" + "linha ficticia\n" * 250, tipo="memoria")
    espera("memoria >200 linhas flagra", not r["ok"]
           and "MEMORIA_GRANDE" in codigos(r))
    raiz = pathlib.Path(__file__).resolve().parent.parent
    for nome, tipo in [("HANDOFF-EXEMPLO.md", "handoff"),
                       ("ESTADO.md", "handoff"), ("MEMORIA.md", "memoria")]:
        r = lint((raiz / nome).read_text(encoding="utf-8"), tipo=tipo)
        espera(f"arquivo do pacote aprova: {nome}", r["ok"])
    for args in [{"texto": "", "tipo": "handoff"},
                 {"texto": base, "tipo": "inexistente"},
                 {"texto": base, "tipo": "handoff", "hoje": "25/12/2026"}]:
        try:
            chamar("linter_memoria", args)
            espera(f"recusa entrada invalida {sorted(args)}", False)
        except Exception:
            espera(f"recusa entrada invalida {sorted(args)}", True)


def main():
    falhas = []
    regras = carregar_regras()
    for nome, texto in regras.items():
        if not texto: falhas.append(f"regra ausente: {nome}")
    print(f"ferramentas: {sorted(listar())}")
    for nome, args, campo, esperado, tol in CASOS:
        try:
            r = chamar(nome, args)
            assert "preliminar" in r["aviso"]
            conferencias = campo if isinstance(campo, list) else \
                ([(campo, esperado, tol)] if campo else [])
            for caminho, esp, tl in conferencias:
                obtido = r["resultado"]
                for chave in caminho.split("."):
                    obtido = obtido[chave]
                if abs(float(obtido)-float(esp)) > (tl or 0.01):
                    falhas.append(f"{nome}.{caminho}={obtido} esperado {esp}")
            print(f"OK  {nome}: {str(r['resultado'])[:110]}")
        except Exception as e:
            falhas.append(f"{nome}: {e}"); print(f"FALHA {nome}: {e}")
    # validação deve recusar
    for nome, args in [("inexistente", {}), ("pilar_aco", {"A_cm2": 1}), ("pilar_aco", dict(A_cm2=-1,r_cm=4,KL_m=4,fy_MPa=345,N_Sd_kN=1)),
        ("base_pilar", dict(B_cm=50,L_cm=60,N_Sd_kN=600,M_Sd_kNm=180,z_cm=60,balanco_c_cm=10))]:
        try:
            chamar(nome, args); falhas.append(f"deveria recusar {nome} {args}")
        except Exception:
            print(f"OK  recusa correta: {nome}")
    casos_linter(falhas)
    print("SELFTEST", "FALHOU: "+"; ".join(falhas) if falhas else "Íntegro — todos os oráculos conferem")
    return 1 if falhas else 0

if __name__ == "__main__":
    sys.exit(main())
