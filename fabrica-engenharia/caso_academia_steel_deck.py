"""Academia — solucao vigente steel deck + vigas mistas (triagem preliminar).
Correcao do diretor 25/12/2026: pe-direito mudou; laje nervurada S3 = reserva.
Caso HIPOTETICO na ordem da Academia: planta 21,9x30,5 m = 667,95 m2,
cargas da config S3 (g=5,492, q=8,0 kN/m2, fck=40) reaproveitadas como ordem
de grandeza declarada — nao e dado de obra nova. Uso academia repetitiva:
meta f>=8 Hz declarada. NAO e laudo/ART/projeto; tabela do fabricante do
deck e projeto do responsavel mandam.
Layout declarado: deck h=15 cm, As=8 cm2/m, vaos entre vigas 2,7375 m
(21,9/8); vigas mistas eta=0,75, studs O19.
Opcao A: W310x38,7 aprox. vao 6,1 m. Opcao B: W200x35,9 vao 4,575 m.
Quantitativo: vigas secundarias + transversais W200x22,5 + aco do deck
(As*7850) + 8% ligacoes declarado; SEM pilares, SEM perda de corte."""
import math
import viga_mista_v2 as vm
import laje_steel_deck as sd
import piso_flutuante_academia as pf

AREA = 21.9 * 30.5
G, Q, FCK = 5.492, 8.0, 40.0
P_ELU = 1.4 * (G + Q)
TRIB = 21.9 / 8  # 2,7375 m

def opcao(nome, perfil, massa_kg_m, vao, n_transversais):
    A, d, Ix, tw, bf, tf, ry, Zx = perfil
    r = vm.verificar(A, d, Ix, tw, bf, tf, ry, Zx, 345, 15, TRIB * 100 / 2, FCK,
                     vao, P_ELU * TRIB, eta_interacao=0.75,
                     Lb_construcao_m=TRIB, w_construcao_kN_m=1.4 * 4.5 * TRIB,
                     w_perm_serv_kN_m=G * TRIB, w_var_serv_kN_m=Q * TRIB)
    m = (G + 0.25 * Q) * TRIB * 1000 / 9.80665  # kg/m dinamico declarado
    f = math.pi / 2 * math.sqrt(200e9 * r["I_curta_cm4"] * 1e-8 / (m * vao ** 4))
    kg_sec = 9 * 30.5 * massa_kg_m
    kg_transv = n_transversais * 21.9 * 22.5
    kg_deck = 8e-4 * 7850 * AREA
    kg_total = (kg_sec + kg_transv + kg_deck) * 1.08
    return {"opcao": nome, "vao_m": vao, "util_flexao": r["util_flexao_parcial"],
            "util_FLT_construcao": r["util_FLT_construcao"],
            "flecha_longa_mm": r["flecha_longa_duracao_mm"],
            "util_flecha": r["util_flecha_longa"], "studs_por_viga": r["n_studs_total"],
            "f1_viga_Hz": round(f, 2), "kg_total": round(kg_total),
            "kg_m2": round(kg_total / AREA, 2)}

def rodar():
    deck = sd.verificar(15, 13, 8, 280, FCK, P_ELU)
    a = opcao("A W310x38,7 vao 6,1", (49.7, 31, 8510, .67, 16.5, .97, 3.9, 630), 38.7, 6.1, 6)
    b = opcao("B W200x35,9 vao 4,575", (45.7, 20.1, 3440, .62, 16.5, 1.02, 3.9, 383), 35.9, 4.575, 7)
    # Aceleracao: massa modal declarada = massa dinamica total/4; sensibilidade
    # 20 e 100 pessoas (75 kg, alpha=0,10 declarado) na opcao A (f1~8,1, exc. 7 Hz)
    m_star = (G + 0.25 * Q) * AREA * 1000 / 9.80665 / 4
    acel = {}
    for n in (20, 100):
        acel[n] = pf.verificar(f1_Hz=a["f1_viga_Hz"], massa_modal_kg=m_star,
                               F_h_N=n * 75 * 9.80665 * 0.10, f_exc_Hz=7.0)
    return deck, a, b, acel

if __name__ == "__main__":
    deck, a, b, acel = rodar()
    print(f"area {AREA:.2f} m2 | deck vao governante {deck['vao_governante_m']} m "
          f">= espacamento {TRIB:.4f} m: {deck['vao_governante_m'] >= TRIB}")
    for o in (a, b):
        print(o)
    for n, r in acel.items():
        print(f"aceleracao {n} pessoas: {r['a_sem_flutuante_m_s2']} m/s2 "
              f"util {r['utilizacao_aceleracao_sem']} (triagem 0,50 declarada)")
    print("orcamento: item aco opcao B", b["kg_total"], "kg x R$ 0,00 a cotar = R$ 0,00")
    print("comparacao S3 reserva: 24,73 kg/m2 obra, f1=6,94 Hz (escopos diferentes, ver resumo)")
