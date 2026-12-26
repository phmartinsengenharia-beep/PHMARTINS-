"""Muro de arrimo de gravidade retangular — verificação preliminar/cross-check.

NÃO é laudo, ART, projeto aprovado nem responsabilidade técnica. Dados fictícios.
Tudo por metro linear de muro (kN/m, kPa = kN/m2).

Modelo declarado:
- seção retangular largura B x altura H (sem sapata, sem dente, sem talude);
- empuxo ativo de Rankine: Ka = (1-sen phi)/(1+sen phi), paramento vertical,
  terrapleno horizontal, solo sem coesão, SEM água, SEM sobrecarga, SEM sismo;
- empuxo Pa = 0,5*Ka*gamma_solo*H^2 aplicado a H/3 da base;
- peso W = gamma_muro*B*H no centro da base;
- FS_tombamento = (W*B/2)/(Pa*H/3); FS_deslizamento = mu*W/Pa (mu declarado,
  sem empuxo passivo na frente);
- resultante a x_bar do pé (frente): x_bar = (W*B/2 - Pa*H/3)/W;
  excentricidade e = B/2 - x_bar (positiva para o lado do pé);
- se |e| <= B/6: q = (W/B)*(1 +/- 6e/B); se e > B/6: contato parcial,
  q_max = 2W/(3*x_bar), q_min = 0 (declarado);
- utilização = max(FS_req_tomb/FS_tomb, FS_req_desliz/FS_desliz[, q_max/q_adm]),
  com FS requeridos declarados (padrão 1,5 e 1,5 — conferir no projeto).

Simplificações/faltas para projeto: não verifica capacidade de carga/recalque
do solo de fundação (só compara com q_adm se informado), ruptura global do
talude, água/drenagem (causa nº 1 de falha de muro), sobrecarga, sismo,
empuxo passivo, resistência interna do muro (concreto/alvenaria/gabião),
juntas, nem combinações/ponderações de ações (FS clássico, sem coeficientes).
"""
import math
import sys

AVISO = "Verificação preliminar/cross-check. Não é projeto aprovado nem laudo."


def verificar(H_m, B_m, gamma_solo_kN_m3, phi_graus, gamma_muro_kN_m3=24.0,
              mu=0.5, q_adm_kPa=None, FS_req_tombamento=1.5, FS_req_deslizamento=1.5):
    """Empuxo de Rankine, FS de tombamento/deslizamento, excentricidade e tensões na base."""
    for nome, v in dict(H_m=H_m, B_m=B_m, gamma_solo_kN_m3=gamma_solo_kN_m3,
                        gamma_muro_kN_m3=gamma_muro_kN_m3, mu=mu,
                        FS_req_tombamento=FS_req_tombamento,
                        FS_req_deslizamento=FS_req_deslizamento).items():
        if v is None or float(v) <= 0:
            raise ValueError(f"{nome} deve ser > 0")
    if phi_graus is None or not (0 < float(phi_graus) < 60):
        raise ValueError("phi_graus deve estar entre 0 e 60 (exclusive)")
    if q_adm_kPa is not None and q_adm_kPa <= 0:
        raise ValueError("q_adm_kPa deve ser > 0")

    sen_phi = math.sin(math.radians(phi_graus))
    Ka = (1 - sen_phi) / (1 + sen_phi)
    Pa = 0.5 * Ka * gamma_solo_kN_m3 * H_m ** 2       # kN/m
    W = gamma_muro_kN_m3 * B_m * H_m                  # kN/m
    FS_tomb = (W * B_m / 2) / (Pa * H_m / 3)
    FS_desliz = mu * W / Pa
    x_bar = (W * B_m / 2 - Pa * H_m / 3) / W          # do pé (frente) p/ dentro
    e = B_m / 2 - x_bar
    contato_parcial = e > B_m / 6
    if x_bar <= 0:
        q_max = q_min = None  # resultante fora da base: tomba
    elif contato_parcial:
        q_max, q_min = 2 * W / (3 * x_bar), 0.0
    else:
        q_med = W / B_m
        q_max = q_med * (1 + 6 * e / B_m)
        q_min = q_med * (1 - 6 * e / B_m)
    utilizacoes = [FS_req_tombamento / FS_tomb, FS_req_deslizamento / FS_desliz]
    if q_adm_kPa is not None and q_max is not None:
        utilizacoes.append(q_max / q_adm_kPa)
    return {
        "H_m": H_m, "B_m": B_m, "phi_graus": phi_graus,
        "Ka_Rankine": round(Ka, 4),
        "empuxo_Pa_kN_m": round(Pa, 2),
        "altura_aplicacao_Pa_m": round(H_m / 3, 3),
        "peso_W_kN_m": round(W, 2),
        "FS_tombamento": round(FS_tomb, 3),
        "FS_deslizamento": round(FS_desliz, 3),
        "mu_declarado": mu,
        "x_resultante_do_pe_m": round(x_bar, 4),
        "excentricidade_e_m": round(e, 4),
        "limite_B_sobre_6_m": round(B_m / 6, 4),
        "contato_parcial": contato_parcial,
        "q_max_kPa": None if q_max is None else round(q_max, 2),
        "q_min_kPa": None if q_min is None else round(q_min, 2),
        "utilizacao": round(max(utilizacoes), 3),
        "aviso": AVISO,
    }


def rodar_testes():
    """Oráculos manuais independentes (contas à mão nos comentários)."""
    # Caso fictício: H=3 m, B=1,8 m, gamma_solo=18 kN/m3, phi=30°, gamma_muro=24, mu=0,5.
    # Ka = (1-0,5)/(1+0,5) = 0,3333. Pa = 0,5*0,3333*18*3^2 = 27,0 kN/m a 1,0 m da base.
    # W = 24*1,8*3 = 129,6 kN/m.
    # FS_tomb = 129,6*0,9/(27*1) = 116,64/27 = 4,32.
    # FS_desliz = 0,5*129,6/27 = 64,8/27 = 2,40.
    # x_bar = (116,64-27)/129,6 = 0,6917 m; e = 0,9-0,6917 = 0,2083 m < B/6=0,30 m.
    # q_med = 129,6/1,8 = 72 kPa; 6e/B = 0,6944;
    # q_max = 72*1,6944 = 122,0 kPa; q_min = 72*0,3056 = 22,0 kPa.
    # utilização = max(1,5/4,32; 1,5/2,40) = max(0,347; 0,625) = 0,625.
    r = verificar(H_m=3, B_m=1.8, gamma_solo_kN_m3=18, phi_graus=30)
    assert abs(r["Ka_Rankine"] - 0.3333) <= 0.0001, r
    assert abs(r["empuxo_Pa_kN_m"] - 27.0) <= 0.01, r
    assert abs(r["peso_W_kN_m"] - 129.6) <= 0.01, r
    assert abs(r["FS_tombamento"] - 4.32) <= 0.001, r
    assert abs(r["FS_deslizamento"] - 2.40) <= 0.001, r
    assert abs(r["excentricidade_e_m"] - 0.2083) <= 0.0001, r
    assert abs(r["q_max_kPa"] - 122.0) <= 0.05, r
    assert abs(r["q_min_kPa"] - 22.0) <= 0.05, r
    assert abs(r["utilizacao"] - 0.625) <= 0.001, r
    assert r["contato_parcial"] is False, r
    print("OK muro caso fictício:", r)

    # Honestidade: muro fino B=0,9 m, mesmo H/solo.
    # W = 24*0,9*3 = 64,8; FS_tomb = 64,8*0,45/27 = 29,16/27 = 1,08 (< 1,5, reprova);
    # FS_desliz = 0,5*64,8/27 = 1,20; x_bar = (29,16-27)/64,8 = 0,0333 m;
    # e = 0,45-0,0333 = 0,4167 > B/6=0,15 -> contato parcial;
    # q_max = 2*64,8/(3*0,0333) = 1296 kPa (absurdo de propósito: reprova tudo).
    r2 = verificar(H_m=3, B_m=0.9, gamma_solo_kN_m3=18, phi_graus=30)
    assert abs(r2["FS_tombamento"] - 1.08) <= 0.001, r2
    assert abs(r2["FS_deslizamento"] - 1.20) <= 0.001, r2
    assert r2["contato_parcial"] is True and abs(r2["q_max_kPa"] - 1296) <= 1, r2
    assert r2["utilizacao"] > 1, r2
    print("OK muro fino reprova (FS_tomb 1,08, contato parcial):", r2)

    for kwargs in [dict(H_m=0, B_m=1.8, gamma_solo_kN_m3=18, phi_graus=30),
                   dict(H_m=3, B_m=1.8, gamma_solo_kN_m3=18, phi_graus=0),
                   dict(H_m=3, B_m=-1, gamma_solo_kN_m3=18, phi_graus=30)]:
        try:
            verificar(**kwargs)
            raise AssertionError(f"entrada inválida deveria errar: {kwargs}")
        except ValueError:
            pass
    print("OK muro entradas inválidas erram")
    print("muro_arrimo: todos os oráculos conferem")


testar = rodar_testes

if __name__ == "__main__":
    rodar_testes() if "--teste" in sys.argv or len(sys.argv) == 1 else None
