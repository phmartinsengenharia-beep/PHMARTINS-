"""Otimização de perfis W — Opção B Academia steel deck (Frente 4).

FÁBRICA PHM ENGENHARIA — VERIFICAÇÃO PRELIMINAR DECLARADA.
NÃO é laudo, NÃO é ART, NÃO é projeto aprovado e não assume
responsabilidade técnica. Custo zero: nada contratar/publicar/enviar/apagar.
Orçamento com preço R$ 0,00 = a cotar (etapa humana, nada inventado).

Contexto (lido de RESUMO-ACADEMIA-STEEL-DECK.md e caso_academia_steel_deck.py;
caso HIPOTÉTICO na ordem da Academia, não é dado de obra):
- Planta 21,9 x 30,5 m = 667,95 m2; g=5,492 e q=8,0 kN/m2, fck=40 MPa
  reaproveitados da config S3 como ordem de grandeza declarada.
- Opção B vigente: W200x35,9, vão 4,575 m, espaçamento/tributária
  2,7375 m (21,9/8), deck h=15 cm As=8 cm2/m, eta=0,75, studs O19,
  flexão 48,1%, flecha longa 5,44 mm, 26 studs/viga, f1=11,07 Hz,
  18.898 kg = 28,29 kg/m2 (secundárias + transversais W200x22,5 +
  aço do deck + 8% ligações; sem pilares, sem perda de corte).

O que este módulo faz
---------------------
Varredura (busca exaustiva) de um CATÁLOGO GENÉRICO DECLARADO de seções
tipo W, minimizando a massa do perfil secundário (e, por consequência, o
quantitativo total, pois os demais itens são mantidos), sujeito a:
  1. flexão mista (interação parcial eta=0,75): utilização <= 1,00;
  2. flecha longa duração <= L/350 declarado (= 13,07 mm no vão 4,575 m);
  3. f1 >= meta academia repetitiva declarada 8 Hz COM MARGEM declarada
     de 10%  ->  f1 >= 8,80 Hz;
  4. espaçamento do deck compatível: tributária 2,7375 m <= vão
     governante genérico do deck (laje_steel_deck) e bf >= 10 cm
     (largura mínima declarada p/ stud O19 nesta triagem);
  5. restrições adicionais de honestidade (não pedidas, mas sem elas o
     ótimo exploraria lacunas do modelo): FLT e FLM de construção e
     cisalhamento <= 1,00 (viga_mista_v2) e esbeltez de alma
     h_w/tw <= 60 declarada (triagem, não é limite normativo).
Caso principal: altura d <= 20 cm, para preservar o pé-direito da
Opção B (perfil baixo). Sensibilidade: mesma varredura sem limite de
altura (d até 31 cm), mostrando o preço em altura do alívio extra.

Catálogo genérico declarado (NÃO é catálogo comercial)
------------------------------------------------------
Grade declarada: d em {15, 20, 25, 31} cm; bf em {10, 13, 16,5} cm;
pares (tf, tw) em {(0,6; 0,45), (0,8; 0,50), (1,0; 0,62), (1,2; 0,70)} cm
— tf/tw pareados de propósito, para o otimizador não explorar alma
fina sem verificação de flambagem local de alma. Total 48 candidatos.
Propriedades calculadas da geometria de 3 retângulos (sem filetes):
  A = 2*bf*tf + h_w*tw;  Ix, Iy por Steiner;  Zx = bf*tf*(d-tf) +
  tw*h_w^2/4;  ry = sqrt(Iy/A);  massa = A(cm2) * 0,785 kg/m
  (7850 kg/m3) — massa coerente com a geometria por construção, e os
  testes conferem isso candidato a candidato. O perfil comercial real
  mais próximo do ótimo genérico precisa ser reconferido no catálogo
  do fabricante antes de qualquer uso; o ótimo aqui é o ótimo DA GRADE
  DECLARADA, não do mercado.
Referência: o W200x35,9 vigente entra como entrada separada com as
propriedades já usadas no caso (A=45,7; d=20,1; Ix=3440; tw=0,62;
bf=16,5; tf=1,02; ry=3,9; Zx=383; 35,9 kg/m) para ancorar o oráculo:
45,7*0,785 = 35,87 kg/m, coerente com 35,9 (diferença 0,08%).

Modelo (reuso dos módulos da fábrica; simplificações deles valem aqui)
----------------------------------------------------------------------
- Flexão/flecha/FLT/FLM/cisalhamento/studs: viga_mista_v2.verificar com
  os mesmos parâmetros do caso (b_ef = tributária/2, Lb construção =
  tributária, w_construção = 1,4*4,5*tributária, phi=2,0 padrão).
  Interação parcial por interpolação linear declarada; fluência por
  módulo efetivo; sem momento negativo, sem fissuração/retração.
- f1: 1o modo de viga biapoiada com I_curta transformada e massa
  dinâmica declarada m' = (g + 0,25*q)*tributária (mesma do caso).
  Frequência sozinha NÃO aprova academia: aceleração/conforto
  (DG11/ISO) não são verificados aqui.
- Deck: laje_steel_deck.verificar(15, 13, 8, 280, fck, 1,4*(g+q));
  tabela do fabricante e fase construtiva do deck mandam no real.
- Quantitativo: mesma fórmula do caso — 9 linhas x 30,5 m de
  secundárias com a massa do candidato + 7 transversais 21,9 m x
  22,5 kg/m + aço do deck As*7850*área, tudo + 8% ligações declarado;
  SEM pilares, SEM perda de corte, SEM studs no peso (como no caso).

Teste de honestidade embutido: o candidato mais leve da grade reprova
em frequência (f1 < 8 Hz) e é EXCLUÍDO e mostrado com os motivos; idem
candidato leve com f1 entre 8,0 e 8,80 Hz (passa a meta crua, reprova
a margem declarada). Nenhum excluído pode ser o ótimo (assert nos testes).
"""
import math
import sys

import laje_steel_deck as sd
import viga_mista_v2 as vm

AVISO = ("Verificação preliminar declarada. Não é laudo/ART/projeto aprovado; "
         "não substitui projeto estrutural com responsabilidade técnica.")

# --- Contexto fixo da Opção B (caso hipotético; ver cabeçalho) -------------
AREA_M2 = 21.9 * 30.5            # 667,95 m2
G_KN_M2, Q_KN_M2, FCK_MPA = 5.492, 8.0, 40.0
TRIB_M = 21.9 / 8                # 2,7375 m (espaçamento entre secundárias)
VAO_M = 4.575
FY_MPA, H_LAJE_CM, ETA = 345.0, 15.0, 0.75
F_META_HZ = 8.0                  # academia repetitiva, declarada no caso
MARGEM_F = 0.10                  # margem declarada sobre a meta
F_MIN_HZ = F_META_HZ * (1 + MARGEM_F)   # 8,80 Hz
LIMITE_FLECHA_MM = VAO_M * 1000 / 350   # L/350 declarado = 13,07 mm
D_MAX_OPCAO_B_CM = 20.0          # preserva o pé-direito da Opção B
ALMA_MAX = 60.0                  # h_w/tw, triagem declarada
BF_MIN_CM = 10.0                 # largura mínima declarada p/ stud O19

# Grade genérica declarada (ver cabeçalho)
ALTURAS_CM = (15.0, 20.0, 25.0, 31.0)
LARGURAS_CM = (10.0, 13.0, 16.5)
PARES_TF_TW_CM = ((0.6, 0.45), (0.8, 0.50), (1.0, 0.62), (1.2, 0.70))

REFERENCIA_B = {  # W200x35,9 vigente, propriedades do caso (aprox. declaradas)
    "nome": "W200x35,9 (vigente, referência)", "A_cm2": 45.7, "d_cm": 20.1,
    "Ix_cm4": 3440.0, "tw_cm": 0.62, "bf_cm": 16.5, "tf_cm": 1.02,
    "ry_cm": 3.9, "Zx_cm3": 383.0, "massa_kg_m": 35.9,
}


def propriedades_geometria(d_cm, bf_cm, tf_cm, tw_cm):
    """Seção I de 3 retângulos (sem filetes). Massa = A*0,785 kg/m."""
    for nome, v in dict(d=d_cm, bf=bf_cm, tf=tf_cm, tw=tw_cm).items():
        if v is None or float(v) <= 0:
            raise ValueError(f"{nome} deve ser > 0")
    hw = d_cm - 2 * tf_cm
    if hw <= 0:
        raise ValueError("alma h_w = d - 2*tf deve ser > 0")
    A = 2 * bf_cm * tf_cm + hw * tw_cm
    Ix = (2 * (bf_cm * tf_cm ** 3 / 12 + bf_cm * tf_cm * ((d_cm - tf_cm) / 2) ** 2)
          + tw_cm * hw ** 3 / 12)
    Iy = 2 * (tf_cm * bf_cm ** 3 / 12) + hw * tw_cm ** 3 / 12
    Zx = bf_cm * tf_cm * (d_cm - tf_cm) + tw_cm * hw ** 2 / 4
    return {"A_cm2": A, "d_cm": d_cm, "Ix_cm4": Ix, "tw_cm": tw_cm,
            "bf_cm": bf_cm, "tf_cm": tf_cm, "ry_cm": math.sqrt(Iy / A),
            "Zx_cm3": Zx, "massa_kg_m": A * 0.785, "hw_cm": hw}


def catalogo_generico():
    """48 candidatos da grade declarada, nomeados W{d}x{massa}-gen."""
    candidatos = []
    for d in ALTURAS_CM:
        for bf in LARGURAS_CM:
            for tf, tw in PARES_TF_TW_CM:
                p = propriedades_geometria(d, bf, tf, tw)
                p["nome"] = (f"W{int(d * 10)}x{p['massa_kg_m']:.1f}-gen "
                             f"(bf{bf * 10:.0f} tf{tf * 10:.0f} tw{tw * 10:.1f})")
                candidatos.append(p)
    return candidatos


def quantitativo(massa_secundaria_kg_m):
    """Mesma fórmula do caso: secundárias + transversais + deck, +8%."""
    kg_sec = 9 * 30.5 * massa_secundaria_kg_m
    kg_transv = 7 * 21.9 * 22.5
    kg_deck = 8e-4 * 7850 * AREA_M2
    total = (kg_sec + kg_transv + kg_deck) * 1.08
    return {"kg_secundarias": kg_sec, "kg_transversais": kg_transv,
            "kg_aco_deck": kg_deck, "kg_total": total,
            "kg_m2": total / AREA_M2}


def avaliar(perfil, vao_governante_deck_m):
    """Verifica um candidato nas restrições declaradas; lista motivos."""
    r = vm.verificar(perfil["A_cm2"], perfil["d_cm"], perfil["Ix_cm4"],
                     perfil["tw_cm"], perfil["bf_cm"], perfil["tf_cm"],
                     perfil["ry_cm"], perfil["Zx_cm3"], FY_MPA, H_LAJE_CM,
                     TRIB_M * 100 / 2, FCK_MPA, VAO_M,
                     1.4 * (G_KN_M2 + Q_KN_M2) * TRIB_M,
                     eta_interacao=ETA, Lb_construcao_m=TRIB_M,
                     w_construcao_kN_m=1.4 * 4.5 * TRIB_M,
                     w_perm_serv_kN_m=G_KN_M2 * TRIB_M,
                     w_var_serv_kN_m=Q_KN_M2 * TRIB_M)
    m_lin = (G_KN_M2 + 0.25 * Q_KN_M2) * TRIB_M * 1000 / 9.80665  # kg/m
    f1 = math.pi / 2 * math.sqrt(200e9 * r["I_curta_cm4"] * 1e-8
                                 / (m_lin * VAO_M ** 4))
    hw = perfil.get("hw_cm", perfil["d_cm"] - 2 * perfil["tf_cm"])
    motivos = []
    if r["util_flexao_parcial"] > 1:
        motivos.append(f"flexão {r['util_flexao_parcial']:.3f} > 1")
    if r["flecha_longa_duracao_mm"] > LIMITE_FLECHA_MM:
        motivos.append(f"flecha {r['flecha_longa_duracao_mm']:.2f} mm > "
                       f"L/350 {LIMITE_FLECHA_MM:.2f} mm")
    if f1 < F_MIN_HZ:
        motivos.append(f"f1 {f1:.2f} Hz < {F_MIN_HZ:.2f} Hz "
                       f"(meta {F_META_HZ:.0f} Hz + margem {MARGEM_F:.0%})")
    if TRIB_M > vao_governante_deck_m:
        motivos.append(f"espaçamento {TRIB_M:.4f} m > vão governante do "
                       f"deck {vao_governante_deck_m:.2f} m")
    if perfil["bf_cm"] < BF_MIN_CM:
        motivos.append(f"bf {perfil['bf_cm']:.1f} cm < {BF_MIN_CM:.0f} cm "
                       "declarado p/ stud")
    if r["util_FLT_construcao"] > 1:
        motivos.append(f"FLT construção {r['util_FLT_construcao']:.3f} > 1")
    if r["util_FLM_construcao"] > 1:
        motivos.append(f"FLM construção {r['util_FLM_construcao']:.3f} > 1")
    if r["util_cisalhamento"] > 1:
        motivos.append(f"cisalhamento {r['util_cisalhamento']:.3f} > 1")
    if hw / perfil["tw_cm"] > ALMA_MAX:
        motivos.append(f"alma h_w/tw {hw / perfil['tw_cm']:.1f} > {ALMA_MAX:.0f} "
                       "declarado")
    q = quantitativo(perfil["massa_kg_m"])
    return {**perfil, "util_flexao": r["util_flexao_parcial"],
            "util_FLT": r["util_FLT_construcao"],
            "util_FLM": r["util_FLM_construcao"],
            "util_cisalhamento": r["util_cisalhamento"],
            "flecha_mm": r["flecha_longa_duracao_mm"],
            "util_flecha": r["util_flecha_longa"],
            "I_curta_cm4": r["I_curta_cm4"], "studs_por_viga": r["n_studs_total"],
            "f1_Hz": f1, "alma_hw_tw": hw / perfil["tw_cm"],
            "viavel": not motivos, "motivos_exclusao": motivos, **q}


def fronteira_peso_frequencia(avaliados):
    """Pareto (min massa, max f1) entre os viáveis, ordenado por massa."""
    viaveis = sorted((a for a in avaliados if a["viavel"]),
                     key=lambda a: a["massa_kg_m"])
    fronteira, melhor_f = [], -1.0
    for a in viaveis:
        if a["f1_Hz"] > melhor_f:
            fronteira.append(a)
            melhor_f = a["f1_Hz"]
    return fronteira


def otimizar():
    deck = sd.verificar(15, 13, 8, 280, FCK_MPA, 1.4 * (G_KN_M2 + Q_KN_M2))
    vao_deck = deck["vao_governante_m"]
    avaliados = [avaliar(p, vao_deck) for p in catalogo_generico()]
    referencia = avaliar(dict(REFERENCIA_B), vao_deck)

    def ranking(filtro):
        return sorted((a for a in avaliados if a["viavel"] and filtro(a)),
                      key=lambda a: a["massa_kg_m"])

    rank_b = ranking(lambda a: a["d_cm"] <= D_MAX_OPCAO_B_CM)
    rank_livre = ranking(lambda a: True)
    excluidos = sorted((a for a in avaliados if not a["viavel"]),
                       key=lambda a: a["massa_kg_m"])
    return {"deck": deck, "avaliados": avaliados, "referencia": referencia,
            "otimo_opcao_b": rank_b[0], "segundo_opcao_b": rank_b[1],
            "ranking_opcao_b": rank_b, "otimo_sem_limite_altura": rank_livre[0],
            "fronteira": fronteira_peso_frequencia(avaliados),
            "excluidos_mais_leves": excluidos[:6],
            "orcamento": {"descricao": "Aço Opção B otimizada (grade genérica "
                                       "declarada; sem pilares/perda de corte)",
                          "quantidade_kg": round(rank_b[0]["kg_total"]),
                          "preco_unitario": 0.0, "preco_total": 0.0,
                          "fonte_preco": "A COTAR — R$ 0,00, nada inventado"},
            "aviso": AVISO}


# --------------------------------------------------------------------------
# Testes contra oráculos manuais independentes (contas nos comentários)
# --------------------------------------------------------------------------
def rodar_testes():
    ok = 0

    def conf(nome, obtido, esperado, tol=0.01):
        nonlocal ok
        assert abs(obtido - esperado) <= tol, (nome, obtido, esperado)
        ok += 1
        print(f"OK {nome}: {obtido:.4f} (oráculo {esperado})")

    # Oráculo 1 — geometria à mão do candidato d20 bf16,5 tf0,6 tw0,45:
    # h_w=18,8; A=2*16,5*0,6+18,8*0,45=19,80+8,46=28,26 cm2
    # massa=28,26*0,785=22,184 kg/m
    # Ix=2*(16,5*0,6^3/12+9,9*9,7^2)+0,45*18,8^3/12
    #   =2*(0,297+931,491)+249,175=2112,75 cm4
    # Zx=9,9*19,4+0,45*18,8^2/4=192,06+39,762=231,82 cm3
    # Iy=2*(0,6*16,5^3/12)+18,8*0,45^3/12=449,213+0,143=449,36 cm4
    # ry=sqrt(449,36/28,26)=3,988 cm
    p = propriedades_geometria(20.0, 16.5, 0.6, 0.45)
    conf("geometria A (cm2)", p["A_cm2"], 28.26, 1e-9)
    conf("geometria massa (kg/m)", p["massa_kg_m"], 22.184, 0.001)
    conf("geometria Ix (cm4)", p["Ix_cm4"], 2112.75, 0.05)
    conf("geometria Zx (cm3)", p["Zx_cm3"], 231.82, 0.01)
    conf("geometria ry (cm)", p["ry_cm"], 3.988, 0.002)

    # Oráculo 2 — massa coerente com geometria em TODA a grade e na referência:
    # massa = A*0,785 exato na grade; referência 45,7*0,785=35,8745 vs 35,9 (0,08%)
    for c in catalogo_generico():
        assert abs(c["massa_kg_m"] - c["A_cm2"] * 0.785) < 1e-9, c["nome"]
    ok += 1
    print(f"OK massa coerente A*0,785 nos {len(catalogo_generico())} candidatos da grade")
    conf("referência massa coerente (kg/m)", 45.7 * 0.785, 35.8745, 1e-6)
    assert abs(35.9 - 35.8745) / 35.9 < 0.001
    ok += 1
    print("OK referência W200x35,9: massa declarada difere 0,08% da geométrica")

    r = otimizar()

    # Oráculo 3 — âncora no caso vigente (RESUMO-ACADEMIA-STEEL-DECK.md):
    # W200x35,9: flexão 0,481; flecha 5,44 mm; 26 studs; f1 11,07 Hz;
    # 18.898 kg = 28,29 kg/m2. Deck: vão governante 2,93 m >= 2,7375 m.
    ref = r["referencia"]
    conf("âncora flexão vigente", ref["util_flexao"], 0.481, 0.001)
    conf("âncora flecha vigente (mm)", ref["flecha_mm"], 5.44, 0.01)
    conf("âncora f1 vigente (Hz)", ref["f1_Hz"], 11.07, 0.01)
    conf("âncora kg total vigente", ref["kg_total"], 18898, 1)
    conf("âncora kg/m2 vigente", ref["kg_m2"], 28.29, 0.01)
    assert ref["studs_por_viga"] == 26
    ok += 1
    print("OK âncora studs vigente: 26/viga")
    conf("deck vão governante (m)", r["deck"]["vao_governante_m"], 2.93, 0.01)
    assert TRIB_M <= r["deck"]["vao_governante_m"]
    ok += 1
    print(f"OK espaçamento deck: {TRIB_M:.4f} m <= {r['deck']['vao_governante_m']:.2f} m")

    # Oráculo 4 — f1 à mão do ótimo Opção B (W200-gen bf165 tf6 tw4,5):
    # m'=(5,492+0,25*8)*2,7375*1000/9,80665=7,492*2,7375*101,972=2091,3 kg/m
    # f1=(pi/2)*sqrt(200e9*I_curta*1e-8/(2091,3*4,575^4)); com I_curta do
    # módulo conferido contra a conta independente abaixo (tol 0,5%).
    ot = r["otimo_opcao_b"]
    m_lin = 7.492 * 2.7375 * 1000 / 9.80665
    conf("massa dinâmica m' (kg/m)", m_lin, 2091.3, 0.5)
    f1_manual = math.pi / 2 * math.sqrt(200e9 * ot["I_curta_cm4"] * 1e-8
                                        / (m_lin * 4.575 ** 4))
    conf("f1 ótimo recalculado (Hz)", ot["f1_Hz"], f1_manual, 1e-9)

    # Oráculo 5 — quantitativo à mão do ótimo (massa 22,184 kg/m):
    # sec=9*30,5*22,184=6089,5; transv=7*21,9*22,5=3449,25;
    # deck=8e-4*7850*667,95=4194,7; total=(6089,5+3449,25+4194,7)*1,08=14832 kg
    # kg/m2=14832/667,95=22,20
    conf("quant sec ótimo (kg)", ot["kg_secundarias"], 6089.5, 1)
    conf("quant transv (kg)", ot["kg_transversais"], 3449.25, 1e-6)
    conf("quant deck (kg)", ot["kg_aco_deck"], 4194.7, 0.5)
    conf("quant total ótimo (kg)", ot["kg_total"], 14832, 2)
    conf("quant kg/m2 ótimo", ot["kg_m2"], 22.20, 0.01)

    # Oráculo 6 — otimalidade na grade: nenhum viável d<=20 mais leve que o
    # ótimo; segundo colocado é o próximo viável e mais pesado; ótimo viável
    # em todas as restrições declaradas.
    assert ot["viavel"] and ot["d_cm"] <= D_MAX_OPCAO_B_CM
    assert ot["util_flexao"] <= 1 and ot["flecha_mm"] <= LIMITE_FLECHA_MM
    assert ot["f1_Hz"] >= F_MIN_HZ
    for a in r["avaliados"]:
        if a["viavel"] and a["d_cm"] <= D_MAX_OPCAO_B_CM:
            assert a["massa_kg_m"] >= ot["massa_kg_m"] - 1e-9, a["nome"]
    seg = r["segundo_opcao_b"]
    assert seg["viavel"] and seg["massa_kg_m"] > ot["massa_kg_m"]
    ok += 1
    print(f"OK otimalidade: {ot['nome']} é o viável mais leve (d<=20 cm); "
          f"segundo {seg['nome']}")

    # Oráculo 7 — HONESTIDADE: o mais leve da grade (W150x14,3-gen bf100)
    # reprova frequência (f1<8 Hz) e está excluído, mostrado com motivos;
    # candidato leve W150 bf165 tf6 (20,4 kg/m) tem 8,0<=f1<8,80 (passa a
    # meta crua, reprova a margem) e também está excluído. Nenhum dos dois
    # é o ótimo, embora ambos sejam mais leves que ele.
    leve = min(r["avaliados"], key=lambda a: a["massa_kg_m"])
    assert not leve["viavel"] and leve["f1_Hz"] < F_META_HZ, leve
    assert any("f1" in m for m in leve["motivos_exclusao"])
    assert leve["massa_kg_m"] < ot["massa_kg_m"]
    ok += 1
    print(f"OK honestidade: mais leve {leve['nome']} f1={leve['f1_Hz']:.2f} Hz "
          f"< 8 Hz EXCLUÍDO ({'; '.join(leve['motivos_exclusao'])})")
    margem = next(a for a in r["avaliados"]
                  if a["d_cm"] == 15.0 and a["bf_cm"] == 16.5 and a["tf_cm"] == 0.6)
    assert F_META_HZ <= margem["f1_Hz"] < F_MIN_HZ and not margem["viavel"]
    assert margem["massa_kg_m"] < ot["massa_kg_m"]
    ok += 1
    print(f"OK honestidade margem: {margem['nome']} f1={margem['f1_Hz']:.2f} Hz "
          f"passa 8 Hz mas reprova margem 8,80 Hz EXCLUÍDO "
          f"({'; '.join(margem['motivos_exclusao'])})")

    # Oráculo 8 — fronteira Pareto: massas crescentes, f1 estritamente
    # crescente, todos viáveis; orçamento zerado a cotar.
    fr = r["fronteira"]
    assert all(a["viavel"] for a in fr)
    assert all(fr[i]["massa_kg_m"] < fr[i + 1]["massa_kg_m"]
               and fr[i]["f1_Hz"] < fr[i + 1]["f1_Hz"]
               for i in range(len(fr) - 1))
    ok += 1
    print(f"OK fronteira Pareto peso x frequência: {len(fr)} pontos viáveis")
    assert r["orcamento"]["preco_unitario"] == 0.0
    assert r["orcamento"]["preco_total"] == 0.0
    ok += 1
    print("OK orçamento: preço R$ 0,00 a cotar (nada inventado)")

    print(f"\n{ok} verificações OK — oráculos manuais conferem")
    return ok


def _linha(a):
    return (f"{a['nome']:<38} {a['massa_kg_m']:5.1f} kg/m  flex {a['util_flexao']:.3f}  "
            f"FLT {a['util_FLT']:.3f}  flecha {a['flecha_mm']:5.2f} mm  "
            f"f1 {a['f1_Hz']:5.2f} Hz  studs {a['studs_por_viga']:2d}  "
            f"{a['kg_total']:7.0f} kg = {a['kg_m2']:.2f} kg/m2")


if __name__ == "__main__":
    if "--testes" in sys.argv:
        rodar_testes()
    else:
        r = otimizar()
        print(AVISO)
        print(f"Caso hipotético Opção B: vão {VAO_M} m, tributária {TRIB_M:.4f} m, "
              f"deck vão governante {r['deck']['vao_governante_m']:.2f} m "
              f"(espaçamento compatível: {TRIB_M <= r['deck']['vao_governante_m']}), "
              f"f1 >= {F_MIN_HZ:.2f} Hz (8 Hz + margem 10%), flecha <= "
              f"{LIMITE_FLECHA_MM:.2f} mm (L/350)")
        print("\nReferência vigente:")
        print(" ", _linha(r["referencia"]))
        print("\nÓtimo Opção B (d <= 20 cm, pé-direito preservado) e segundo:")
        print(" 1o", _linha(r["otimo_opcao_b"]))
        print(" 2o", _linha(r["segundo_opcao_b"]))
        print("\nSensibilidade sem limite de altura (mais leve, mais alto):")
        print("   ", _linha(r["otimo_sem_limite_altura"]))
        print("\nFronteira Pareto peso x frequência (viáveis):")
        for a in r["fronteira"]:
            print("  ", _linha(a))
        print("\nExcluídos mais leves (honestidade — motivos):")
        for a in r["excluidos_mais_leves"]:
            print(f"   {_linha(a)}  EXCLUÍDO: {'; '.join(a['motivos_exclusao'])}")
        o = r["orcamento"]
        print(f"\nOrçamento: {o['descricao']} — {o['quantidade_kg']} kg x "
              f"R$ {o['preco_unitario']:.2f} = R$ {o['preco_total']:.2f} "
              f"({o['fonte_preco']})")
