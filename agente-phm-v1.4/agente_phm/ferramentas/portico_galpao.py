"""Pórtico de galpão 2D — análise elástica simplificada pelo método dos deslocamentos (rigidez).

FÁBRICA DE ENGENHARIA PHM — VERIFICAÇÃO PRELIMINAR / CROSS-CHECK.
NÃO é laudo, NÃO é projeto aprovado e NÃO assume responsabilidade técnica.
Dados do caso de demonstração são FICTÍCIOS. Só biblioteca padrão (stdlib).

Modelo e simplificações DECLARADAS
----------------------------------
- Pórtico plano (2D), barras prismáticas de Euler-Bernoulli (sem deformação
  por cisalhamento), material elástico linear, pequenos deslocamentos.
- 3 graus de liberdade por nó: u (horizontal), v (vertical), theta (rotação).
- Ligações viga-pilar rígidas; apoios declarados caso a caso (no caso
  fictício: bases ROTULADAS, u = v = 0, rotação livre).
- Sem efeitos de 2ª ordem (P-Delta), sem imperfeições, sem flambagem,
  sem ligações semirrígidas, sem fundação deformável, sem vento normativo:
  as cargas são valores fictícios de cenário, já combinados por quem chama.
- A "utilização" opcional compara |M| com M_Rd simplificado = Wx*fy/1,10
  (flexão pura, sem flambagem lateral/torção nem interação N-M). Serve só
  como termômetro preliminar; NÃO é verificação conforme a NBR 8800.

Convenções de sinal
-------------------
- Eixos globais: x para a direita, y para cima, momento positivo anti-horário.
- Eixo local da barra: x de i para j, y a 90° anti-horário do x local.
- Carga distribuída qy em kN/m no eixo local y (viga esquerda->direita com
  carga para baixo: qy negativo). qx idem no eixo local x.
- Esforços reportados: N positivo em TRAÇÃO; V positivo no sentido usual
  (cortante que gira o trecho no sentido horário); M positivo tracionando a
  fibra do lado -y local (numa viga horizontal, M positivo = momento fletor
  "de vão", tração embaixo; M negativo = engaste/hogging, tração em cima).

Unidades do núcleo: kN, m, rad. E em kN/m2, A em m2, I em m4.
O caso fictício converte de GPa/cm2/cm4 para deixar a entrada legível.
"""
import math
import sys

AVISO = ("Verificação preliminar/cross-check com dados fictícios. "
         "Não é laudo, não é projeto aprovado, sem responsabilidade técnica.")


# --------------------------------------------------------------------------
# Álgebra linear própria (eliminação de Gauss com pivotamento parcial)
# --------------------------------------------------------------------------
def _resolver(matriz, vetor):
    n = len(vetor)
    a = [linha[:] + [vetor[i]] for i, linha in enumerate(matriz)]
    for col in range(n):
        pivo = max(range(col, n), key=lambda r: abs(a[r][col]))
        if abs(a[pivo][col]) < 1e-12:
            raise ValueError("Matriz singular: estrutura hipostática ou apoio faltando.")
        a[col], a[pivo] = a[pivo], a[col]
        for r in range(col + 1, n):
            fator = a[r][col] / a[col][col]
            for c in range(col, n + 1):
                a[r][c] -= fator * a[col][c]
    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        x[i] = (a[i][n] - sum(a[i][j] * x[j] for j in range(i + 1, n))) / a[i][i]
    return x


def _rigidez_local(E, A, I, L):
    """Matriz 6x6 da barra prismática, GDL locais [u_i, v_i, th_i, u_j, v_j, th_j]."""
    ea, ei = E * A / L, E * I
    k = [[0.0] * 6 for _ in range(6)]
    k[0][0] = k[3][3] = ea
    k[0][3] = k[3][0] = -ea
    k[1][1] = k[4][4] = 12 * ei / L ** 3
    k[1][4] = k[4][1] = -12 * ei / L ** 3
    k[1][2] = k[2][1] = k[1][5] = k[5][1] = 6 * ei / L ** 2
    k[4][2] = k[2][4] = k[4][5] = k[5][4] = -6 * ei / L ** 2
    k[2][2] = k[5][5] = 4 * ei / L
    k[2][5] = k[5][2] = 2 * ei / L
    return k


def _forcas_engaste_perfeito(qx, qy, L):
    """Forças que os nós exercem na barra com extremidades fixas, sob carga
    distribuída uniforme (qx, qy) no eixo local. Barra: f = k*u_local + f0."""
    return [-qx * L / 2, -qy * L / 2, -qy * L ** 2 / 12,
            -qx * L / 2, -qy * L / 2, +qy * L ** 2 / 12]


def analisar(nos, barras, apoios, cargas_nodais=None, cargas_distribuidas=None):
    """Analisa o pórtico plano.

    nos:    {nome: (x_m, y_m)}
    barras: [{"nome", "i", "j", "E_kN_m2", "A_m2", "I_m4"}]
    apoios: {nome_do_no: (trava_u, trava_v, trava_theta)}  (True = travado)
    cargas_nodais: {nome_do_no: (Fx_kN, Fy_kN, M_kNm)} aplicadas no nó.
    cargas_distribuidas: {nome_da_barra: (qx_kN_m, qy_kN_m)} no eixo local.

    Devolve deslocamentos, reações, esforços nas extremidades de cada barra
    e o resíduo do equilíbrio global (deve ser ~0; é a conferência interna).
    """
    cargas_nodais = cargas_nodais or {}
    cargas_distribuidas = cargas_distribuidas or {}
    nomes = list(nos)
    idx = {nome: 3 * i for i, nome in enumerate(nomes)}
    n_gdl = 3 * len(nomes)
    K = [[0.0] * n_gdl for _ in range(n_gdl)]
    F = [0.0] * n_gdl                      # cargas nodais externas
    F_engaste = [0.0] * n_gdl              # soma de T^T f0 (entra com sinal -)
    geometria = {}

    for no, (fx, fy, m) in cargas_nodais.items():
        b = idx[no]
        F[b], F[b + 1], F[b + 2] = F[b] + fx, F[b + 1] + fy, F[b + 2] + m

    for barra in barras:
        xi, yi = nos[barra["i"]]
        xj, yj = nos[barra["j"]]
        dx, dy = xj - xi, yj - yi
        L = math.hypot(dx, dy)
        if L <= 0:
            raise ValueError(f"Barra {barra['nome']} com comprimento zero.")
        if barra["E_kN_m2"] <= 0 or barra["A_m2"] <= 0 or barra["I_m4"] <= 0:
            raise ValueError(f"Barra {barra['nome']}: E, A e I devem ser > 0.")
        c, s = dx / L, dy / L
        # u_local = T u_global, por nó: [c s 0; -s c 0; 0 0 1]
        T = [[c, s, 0, 0, 0, 0], [-s, c, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0],
             [0, 0, 0, c, s, 0], [0, 0, 0, -s, c, 0], [0, 0, 0, 0, 0, 1]]
        k_loc = _rigidez_local(barra["E_kN_m2"], barra["A_m2"], barra["I_m4"], L)
        # k_global = T^T k_loc T
        kt = [[sum(k_loc[r][t] * T[t][col] for t in range(6)) for col in range(6)]
              for r in range(6)]
        k_glob = [[sum(T[t][r] * kt[t][col] for t in range(6)) for col in range(6)]
                  for r in range(6)]
        gdls = [idx[barra["i"]] + d for d in range(3)] + \
               [idx[barra["j"]] + d for d in range(3)]
        for r in range(6):
            for col in range(6):
                K[gdls[r]][gdls[col]] += k_glob[r][col]
        qx, qy = cargas_distribuidas.get(barra["nome"], (0.0, 0.0))
        f0 = _forcas_engaste_perfeito(qx, qy, L)
        for r in range(6):                 # (T^T f0)[r] = soma_t T[t][r] f0[t]
            F_engaste[gdls[r]] += sum(T[t][r] * f0[t] for t in range(6))
        geometria[barra["nome"]] = (L, c, s, T, k_loc, f0, gdls)

    travados = set()
    for no, travas in apoios.items():
        for d, trava in enumerate(travas):
            if trava:
                travados.add(idx[no] + d)
    livres = [g for g in range(n_gdl) if g not in travados]
    # Zero GDL livres é legítimo (ex.: viga biengastada): deslocamentos nulos,
    # esforços vêm só das forças de engaste perfeito.
    rhs = [F[g] - F_engaste[g] for g in livres]
    sol = _resolver([[K[r][c] for c in livres] for r in livres], rhs) if livres else []
    U = [0.0] * n_gdl
    for g, valor in zip(livres, sol):
        U[g] = valor

    # Reações: R = K U + F_engaste - F  (só é não-nulo nos GDL travados)
    R = [sum(K[r][c] * U[c] for c in range(n_gdl)) + F_engaste[r] - F[r]
         for r in range(n_gdl)]

    deslocamentos = {no: {"u_m": U[idx[no]], "v_m": U[idx[no] + 1],
                          "theta_rad": U[idx[no] + 2]} for no in nomes}
    reacoes = {no: {"Rx_kN": R[idx[no]], "Ry_kN": R[idx[no] + 1],
                    "M_kNm": R[idx[no] + 2]} for no in apoios}

    esforcos = {}
    for barra in barras:
        L, c, s, T, k_loc, f0, gdls = geometria[barra["nome"]]
        u_loc = [sum(T[r][t] * U[gdls[t]] for t in range(6)) for r in range(6)]
        f = [sum(k_loc[r][t] * u_loc[t] for t in range(6)) + f0[r] for r in range(6)]
        qx, qy = cargas_distribuidas.get(barra["nome"], (0.0, 0.0))
        esforcos[barra["nome"]] = {
            "comprimento_m": L,
            "N_i_kN": -f[0], "N_j_kN": f[3],          # tração positiva
            "V_i_kN": f[1], "V_j_kN": -f[4],
            "M_i_kNm": -f[2], "M_j_kNm": f[5],        # vão positivo (ver cabeçalho)
            # Momento no meio do vão: M_i + V_i*L/2 + qy*L^2/8
            # (para viga horizontal com carga p/ baixo, qy=-w: +wL2/8 sobre a média dos apoios)
            "M_meio_kNm": -f[2] + f[1] * L / 2 + qy * L ** 2 / 8,
        }

    # Conferência: equilíbrio global (reações + cargas aplicadas = 0),
    # incluindo o resultante das cargas distribuídas e seu momento na origem.
    soma_fx = sum(r["Rx_kN"] for r in reacoes.values())
    soma_fy = sum(r["Ry_kN"] for r in reacoes.values())
    soma_m = sum(r["M_kNm"] + nos[no][0] * r["Ry_kN"] - nos[no][1] * r["Rx_kN"]
                 for no, r in reacoes.items())
    for no, (fx, fy, m) in cargas_nodais.items():
        soma_fx += fx
        soma_fy += fy
        soma_m += m + nos[no][0] * fy - nos[no][1] * fx
    for barra in barras:
        qx, qy = cargas_distribuidas.get(barra["nome"], (0.0, 0.0))
        if qx == 0 and qy == 0:
            continue
        L, c, s = geometria[barra["nome"]][:3]
        # resultante global da carga distribuída, aplicada no ponto médio
        fx_res = (qx * c - qy * s) * L
        fy_res = (qx * s + qy * c) * L
        xm = (nos[barra["i"]][0] + nos[barra["j"]][0]) / 2
        ym = (nos[barra["i"]][1] + nos[barra["j"]][1]) / 2
        soma_fx += fx_res
        soma_fy += fy_res
        soma_m += xm * fy_res - ym * fx_res

    return {
        "deslocamentos": deslocamentos,
        "reacoes": reacoes,
        "esforcos": esforcos,
        "equilibrio_global": {"residuo_Fx_kN": soma_fx, "residuo_Fy_kN": soma_fy,
                              "residuo_M_kNm": soma_m},
        "aviso": AVISO,
    }


# --------------------------------------------------------------------------
# Caso fictício: pórtico de galpão, vão 20 m, altura 6 m, bases rotuladas
# --------------------------------------------------------------------------
def caso_galpao_ficticio(w_viga_kN_m=12.0, H_vento_kN=30.0):
    """Pilares + viga de cobertura, ligações rígidas, bases ROTULADAS.

    Perfis FICTÍCIOS declarados (não são perfis de catálogo):
      pilar: A = 80 cm2, I = 20.000 cm4, Wx = 1.200 cm3
      viga:  A = 100 cm2, I = 60.000 cm4, Wx = 2.400 cm3
    E = 200 GPa, fy = 345 MPa (só para a utilização preliminar de flexão).
    Cargas FICTÍCIAS de cenário, já combinadas: w vertical na viga e
    H horizontal no beiral esquerdo (vento simplificado num ponto só).
    """
    E = 200e6  # kN/m2 (200 GPa)
    nos = {"A": (0.0, 0.0), "B": (0.0, 6.0), "C": (20.0, 6.0), "D": (20.0, 0.0)}
    barras = [
        {"nome": "pilar_esq", "i": "A", "j": "B", "E_kN_m2": E,
         "A_m2": 80e-4, "I_m4": 20000e-8},
        {"nome": "viga", "i": "B", "j": "C", "E_kN_m2": E,
         "A_m2": 100e-4, "I_m4": 60000e-8},
        {"nome": "pilar_dir", "i": "D", "j": "C", "E_kN_m2": E,
         "A_m2": 80e-4, "I_m4": 20000e-8},
    ]
    apoios = {"A": (True, True, False), "D": (True, True, False)}  # rótulas
    resultado = analisar(
        nos, barras, apoios,
        cargas_nodais={"B": (H_vento_kN, 0.0, 0.0)},
        cargas_distribuidas={"viga": (0.0, -w_viga_kN_m)},
    )
    # Utilização preliminar de flexão pura: M_Rd = Wx*fy/1,10 (declarado,
    # sem flambagem lateral, sem interação N-M — termômetro, não NBR 8800).
    fy_kN_m2 = 345e3
    for nome, wx_cm3 in (("pilar_esq", 1200), ("pilar_dir", 1200), ("viga", 2400)):
        m_rd = wx_cm3 * 1e-6 * fy_kN_m2 / 1.10
        e = resultado["esforcos"][nome]
        m_max = max(abs(e["M_i_kNm"]), abs(e["M_j_kNm"]), abs(e["M_meio_kNm"]))
        e["M_Rd_preliminar_kNm"] = m_rd
        e["utilizacao_flexao_preliminar"] = m_max / m_rd
    resultado["caso"] = ("Galpão fictício: vão 20 m, altura 6 m, bases rotuladas, "
                         f"w = {w_viga_kN_m} kN/m na viga, H = {H_vento_kN} kN no beiral.")
    resultado["falta_para_projeto"] = [
        "Combinações e ações conforme NBR 8681/6123 (vento real, sucção, pressão interna)",
        "Análise de 2ª ordem e estabilidade global (NBR 8800), imperfeições",
        "Verificação completa dos perfis: flambagem local/lateral, interação N-M, cisalhamento",
        "Ligações viga-pilar e bases (chapas, parafusos, soldas, chumbadores)",
        "Terças, contraventamentos, travamentos e comprimento destravado real",
        "Fundações e interação solo-estrutura; deslocamentos limites de serviço",
        "Projeto executivo e responsabilidade técnica (ART) de profissional habilitado",
    ]
    return resultado


# --------------------------------------------------------------------------
# Testes contra oráculos manuais independentes (contas nos comentários)
# --------------------------------------------------------------------------
def rodar_testes():
    ok = 0

    def conf(nome, obtido, esperado, tol=1e-6):
        nonlocal ok
        assert abs(obtido - esperado) <= tol, (nome, obtido, esperado)
        ok += 1
        print(f"OK {nome}: {obtido:.4f} (oráculo {esperado})")

    E, A, I = 200e6, 0.01, 1e-4   # EI = 20.000 kN m2

    # 1) Pilar engastado na base, carga horizontal P=10 kN no topo, L=4 m.
    #    Oráculo (resistência dos materiais): flecha = P L3/(3EI)
    #    = 10*64/(3*20000) = 0,010667 m; M_base = -P*L = -40 kNm (hogging);
    #    reação horizontal = -10 kN; N = 0.
    r = analisar({"A": (0, 0), "B": (0, 4)},
                 [{"nome": "pilar", "i": "A", "j": "B", "E_kN_m2": E, "A_m2": A, "I_m4": I}],
                 {"A": (True, True, True)},
                 cargas_nodais={"B": (10.0, 0.0, 0.0)})
    conf("engastado flecha topo (m)", r["deslocamentos"]["B"]["u_m"], 10 * 64 / 60000, 1e-9)
    conf("engastado M base (kNm)", r["esforcos"]["pilar"]["M_i_kNm"], -40.0, 1e-9)
    conf("engastado Rx (kN)", r["reacoes"]["A"]["Rx_kN"], -10.0, 1e-9)
    conf("engastado N (kN)", r["esforcos"]["pilar"]["N_i_kN"], 0.0, 1e-9)

    # 2) Viga biengastada L=6 m, w=12 kN/m para baixo.
    #    Oráculo: M_extremidades = -wL2/12 = -36 kNm; M_meio = +wL2/24 = +18;
    #    V_i = +wL/2 = +36 kN, V_j = -36 kN; reações verticais 36 kN cada.
    r = analisar({"A": (0, 0), "B": (6, 0)},
                 [{"nome": "viga", "i": "A", "j": "B", "E_kN_m2": E, "A_m2": A, "I_m4": I}],
                 {"A": (True, True, True), "B": (True, True, True)},
                 cargas_distribuidas={"viga": (0.0, -12.0)})
    conf("biengastada M_i", r["esforcos"]["viga"]["M_i_kNm"], -36.0, 1e-9)
    conf("biengastada M_j", r["esforcos"]["viga"]["M_j_kNm"], -36.0, 1e-9)
    conf("biengastada M_meio", r["esforcos"]["viga"]["M_meio_kNm"], 18.0, 1e-9)
    conf("biengastada V_i", r["esforcos"]["viga"]["V_i_kN"], 36.0, 1e-9)
    conf("biengastada Ry_A", r["reacoes"]["A"]["Ry_kN"], 36.0, 1e-9)

    # 3) Viga biapoiada L=6 m, w=12 kN/m (rotações livres nos apoios).
    #    Oráculo: M_extremidades = 0; M_meio = wL2/8 = 54 kNm; Ry = 36 kN.
    r = analisar({"A": (0, 0), "B": (6, 0)},
                 [{"nome": "viga", "i": "A", "j": "B", "E_kN_m2": E, "A_m2": A, "I_m4": I}],
                 {"A": (True, True, False), "B": (False, True, False)},
                 cargas_distribuidas={"viga": (0.0, -12.0)})
    conf("biapoiada M_i", r["esforcos"]["viga"]["M_i_kNm"], 0.0, 1e-9)
    conf("biapoiada M_meio", r["esforcos"]["viga"]["M_meio_kNm"], 54.0, 1e-9)
    conf("biapoiada Ry_B", r["reacoes"]["B"]["Ry_kN"], 36.0, 1e-9)

    # 4) Pórtico simétrico do caso fictício SÓ com carga vertical (H=0),
    #    com área axial enorme (barras ~inextensíveis) para o oráculo manual
    #    por slope-deflection (equações de inclinação-deflexão):
    #    EI_pilar = 40.000, EI_viga = 120.000 kN m2; sem deslocamento lateral
    #    (simetria), theta_B = -theta_C = theta.
    #    Pilar base rotulada: M_topo = 3EI/h * theta = 20.000 theta.
    #    Viga: M_BC = (EI/L)(4theta_B + 2theta_C) - wL2/12 = 12.000 theta - 400.
    #    Nó B: 20.000 theta + 12.000 theta - 400 = 0 -> |theta| = 0,0125 rad
    #    (theta_B = -0,0125 na convenção anti-horário positivo: gira horário).
    #    Logo M_topo_pilar = 250 kNm; M_viga_extremidade = -250 kNm;
    #    M_meio_viga = wL2/8 - 250 = 600 - 250 = 350 kNm;
    #    cortante do pilar = 250/6 = 41,67 kN (reações horizontais opostas);
    #    Ry = wL/2 = 120 kN em cada base; N_pilar = -120 kN (compressão).
    nos = {"A": (0, 0), "B": (0, 6), "C": (20, 6), "D": (20, 0)}
    barras = [
        {"nome": "pilar_esq", "i": "A", "j": "B", "E_kN_m2": E, "A_m2": 10.0, "I_m4": 20000e-8},
        {"nome": "viga", "i": "B", "j": "C", "E_kN_m2": E, "A_m2": 10.0, "I_m4": 60000e-8},
        {"nome": "pilar_dir", "i": "D", "j": "C", "E_kN_m2": E, "A_m2": 10.0, "I_m4": 20000e-8},
    ]
    r = analisar(nos, barras, {"A": (True, True, False), "D": (True, True, False)},
                 cargas_distribuidas={"viga": (0.0, -12.0)})
    conf("pórtico sim. theta_B (rad)", r["deslocamentos"]["B"]["theta_rad"], -0.0125, 1e-5)
    conf("pórtico sim. M viga extremidade", r["esforcos"]["viga"]["M_i_kNm"], -250.0, 0.05)
    conf("pórtico sim. M viga meio", r["esforcos"]["viga"]["M_meio_kNm"], 350.0, 0.05)
    conf("pórtico sim. Ry_A", r["reacoes"]["A"]["Ry_kN"], 120.0, 1e-6)
    conf("pórtico sim. Rx_A", r["reacoes"]["A"]["Rx_kN"], 41.6667, 0.01)
    conf("pórtico sim. Rx_D", r["reacoes"]["D"]["Rx_kN"], -41.6667, 0.01)
    conf("pórtico sim. N pilar esq", r["esforcos"]["pilar_esq"]["N_i_kN"], -120.0, 1e-6)
    conf("pórtico sim. M base rotulada", r["esforcos"]["pilar_esq"]["M_i_kNm"], 0.0, 1e-9)

    # 5) Caso fictício completo (w + H): conferência por EQUILÍBRIO GLOBAL.
    #    Oráculo: soma Fx = 0, soma Fy = 0, soma M = 0 (resíduos ~0);
    #    soma das reações verticais = w*L = 240 kN; soma das horizontais = -30 kN.
    r = caso_galpao_ficticio()
    eq = r["equilibrio_global"]
    conf("caso resíduo Fx", eq["residuo_Fx_kN"], 0.0, 1e-9)
    conf("caso resíduo Fy", eq["residuo_Fy_kN"], 0.0, 1e-9)
    conf("caso resíduo M", eq["residuo_M_kNm"], 0.0, 1e-8)
    conf("caso soma Ry = wL", r["reacoes"]["A"]["Ry_kN"] + r["reacoes"]["D"]["Ry_kN"], 240.0, 1e-9)
    conf("caso soma Rx = -H", r["reacoes"]["A"]["Rx_kN"] + r["reacoes"]["D"]["Rx_kN"], -30.0, 1e-9)
    # Utilização preliminar da viga: M_Rd = 2400e-6 * 345000 / 1,10 = 752,7 kNm
    conf("caso M_Rd viga preliminar", r["esforcos"]["viga"]["M_Rd_preliminar_kNm"],
         2400e-6 * 345000 / 1.10, 1e-9)
    assert 0 < r["esforcos"]["viga"]["utilizacao_flexao_preliminar"] < 1
    ok += 1
    print("OK caso utilização preliminar da viga entre 0 e 1:",
          round(r["esforcos"]["viga"]["utilizacao_flexao_preliminar"], 3))

    # 6) Estrutura hipostática deve errar (sem apoio horizontal).
    try:
        analisar({"A": (0, 0), "B": (6, 0)},
                 [{"nome": "viga", "i": "A", "j": "B", "E_kN_m2": E, "A_m2": A, "I_m4": I}],
                 {"A": (False, True, False), "B": (False, True, False)},
                 cargas_distribuidas={"viga": (0.0, -12.0)})
        raise SystemExit("deveria ter errado: estrutura hipostática")
    except ValueError:
        ok += 1
        print("OK estrutura hipostática levanta ValueError")

    print(f"\n{ok} verificações OK — oráculos manuais e equilíbrio global conferem")
    return ok


if __name__ == "__main__":
    if "--testes" in sys.argv:
        rodar_testes()
    else:
        r = caso_galpao_ficticio()
        print(r["caso"])
        print(r["aviso"], "\n")
        for no, d in r["deslocamentos"].items():
            print(f"Nó {no}: u={d['u_m']*1000:.2f} mm  v={d['v_m']*1000:.2f} mm  "
                  f"theta={d['theta_rad']:.6f} rad")
        for no, reacao in r["reacoes"].items():
            print(f"Reação {no}: Rx={reacao['Rx_kN']:.2f} kN  Ry={reacao['Ry_kN']:.2f} kN  "
                  f"M={reacao['M_kNm']:.2f} kNm")
        for nome, e in r["esforcos"].items():
            print(f"{nome}: N={e['N_i_kN']:.1f}/{e['N_j_kN']:.1f} kN  "
                  f"V={e['V_i_kN']:.1f}/{e['V_j_kN']:.1f} kN  "
                  f"M={e['M_i_kNm']:.1f} / meio {e['M_meio_kNm']:.1f} / {e['M_j_kNm']:.1f} kNm  "
                  f"util_flexao_preliminar={e['utilizacao_flexao_preliminar']:.3f}")
        eq = r["equilibrio_global"]
        print(f"Equilíbrio global: resíduos Fx={eq['residuo_Fx_kN']:.2e} kN, "
              f"Fy={eq['residuo_Fy_kN']:.2e} kN, M={eq['residuo_M_kNm']:.2e} kNm")
        print("\nFalta para projeto:")
        for item in r["falta_para_projeto"]:
            print(" -", item)
