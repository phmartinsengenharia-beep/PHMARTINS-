"""Treliça plana — solver próprio pelo método dos nós/equilíbrio (cross-check).

NÃO é laudo, ART, projeto aprovado nem responsabilidade técnica. Dados fictícios.
Sem dependência externa: monta o sistema linear de equilíbrio dos nós
(2 equações por nó; incógnitas = forças nas barras + reações) e resolve por
eliminação de Gauss com pivotamento parcial, código próprio abaixo.

Convenções declaradas:
- coordenadas em m, cargas em kN, força na barra positiva = TRAÇÃO;
- nos: dict {id: (x, y)}; barras: lista de (id_i, id_j);
- apoios: dict {id: (fixa_x, fixa_y)} com True/False (pino=(True,True),
  rolete sobre superfície horizontal=(False,True));
- cargas: dict {id: (Fx, Fy)} aplicadas nos nós (Fy negativo = para baixo).

Simplificações/faltas para projeto: barras biarticuladas ideais, cargas só nos
nós, sem peso próprio automático, sem verificação de resistência/flambagem das
barras (utilização = None, declarada), sem ligações, sem flecha, sem
estabilidade global/contraventamento, sem combinações de ações. Treliça
hipostática (mecanismo) ou hiperestática (mais incógnitas que equações) é
recusada com erro — este solver é só para treliça isostática (m + r = 2j).
"""
import math
import sys

AVISO = "Verificação preliminar/cross-check. Não é projeto aprovado nem laudo."


def _resolver_sistema(A, b):
    """Eliminação de Gauss com pivotamento parcial. Levanta ValueError se singular."""
    n = len(b)
    M = [list(A[i]) + [b[i]] for i in range(n)]
    for col in range(n):
        piv = max(range(col, n), key=lambda i: abs(M[i][col]))
        if abs(M[piv][col]) < 1e-12:
            raise ValueError("sistema singular: treliça é mecanismo ou mal apoiada")
        M[col], M[piv] = M[piv], M[col]
        for i in range(col + 1, n):
            fator = M[i][col] / M[col][col]
            for j in range(col, n + 1):
                M[i][j] -= fator * M[col][j]
    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        x[i] = (M[i][n] - sum(M[i][j] * x[j] for j in range(i + 1, n))) / M[i][i]
    return x


def verificar(nos, barras, apoios, cargas):
    """Resolve a treliça isostática; retorna forças nas barras (tração +) e reações."""
    if not nos or len(nos) < 2:
        raise ValueError("nos deve ter pelo menos 2 nós")
    if not barras:
        raise ValueError("barras não pode ser vazio")
    ids = list(nos.keys())
    for i, (x, y) in nos.items():
        float(x); float(y)  # valida numérico
    for (i, j) in barras:
        if i not in nos or j not in nos:
            raise ValueError(f"barra ({i},{j}) referencia nó inexistente")
        if i == j:
            raise ValueError(f"barra ({i},{j}) com extremidades iguais")
        if math.hypot(nos[j][0] - nos[i][0], nos[j][1] - nos[i][1]) <= 0:
            raise ValueError(f"barra ({i},{j}) com comprimento zero")
    reacoes = []  # (no, eixo 0=x/1=y)
    for no, (fx, fy) in (apoios or {}).items():
        if no not in nos:
            raise ValueError(f"apoio no nó inexistente {no}")
        if fx:
            reacoes.append((no, 0))
        if fy:
            reacoes.append((no, 1))
    for no in (cargas or {}):
        if no not in nos:
            raise ValueError(f"carga no nó inexistente {no}")

    n_eq = 2 * len(ids)
    n_inc = len(barras) + len(reacoes)
    if n_inc != n_eq:
        raise ValueError(
            f"treliça não isostática: barras+reações={n_inc}, 2*nós={n_eq} "
            "(mecanismo se <, hiperestática se >) — solver só resolve isostática")

    linha = {no: 2 * k for k, no in enumerate(ids)}
    A = [[0.0] * n_inc for _ in range(n_eq)]
    b = [0.0] * n_eq
    for k, (i, j) in enumerate(barras):
        xi, yi = nos[i]; xj, yj = nos[j]
        L = math.hypot(xj - xi, yj - yi)
        cx, cy = (xj - xi) / L, (yj - yi) / L  # cossenos diretores i->j
        # tração: barra puxa o nó i na direção i->j e o nó j na direção j->i
        A[linha[i]][k] += cx;     A[linha[i] + 1][k] += cy
        A[linha[j]][k] += -cx;    A[linha[j] + 1][k] += -cy
    for k, (no, eixo) in enumerate(reacoes):
        A[linha[no] + eixo][len(barras) + k] = 1.0
    for no, (Fx, Fy) in (cargas or {}).items():
        b[linha[no]] -= float(Fx)      # equilíbrio: soma das forças = 0
        b[linha[no] + 1] -= float(Fy)

    x = _resolver_sistema(A, b)
    # resíduo de equilíbrio (conferência numérica declarada)
    residuo = max(abs(sum(A[i][j] * x[j] for j in range(n_inc)) - b[i])
                  for i in range(n_eq))

    forcas = []
    for k, (i, j) in enumerate(barras):
        L = math.hypot(nos[j][0] - nos[i][0], nos[j][1] - nos[i][1])
        forcas.append({
            "barra": (i, j), "comprimento_m": round(L, 4),
            "forca_kN": round(x[k], 3),
            "tipo": "tração" if x[k] > 1e-9 else ("compressão" if x[k] < -1e-9 else "zero"),
        })
    reac = {}
    for k, (no, eixo) in enumerate(reacoes):
        reac.setdefault(no, {"Rx_kN": 0.0, "Ry_kN": 0.0})
        reac[no]["Rx_kN" if eixo == 0 else "Ry_kN"] = round(x[len(barras) + k], 3)
    return {
        "forcas_barras": forcas,
        "reacoes": reac,
        "residuo_equilibrio_kN": residuo,
        "utilizacao": None,  # sem capacidade das barras informada — declarado
        "aviso": AVISO,
    }


def rodar_testes():
    """Oráculos manuais independentes (contas à mão nos comentários)."""
    # Oráculo principal — treliça triangular: vão L=8 m, altura h=2 m,
    # carga central P=100 kN no nó do topo. Nós: 0=(0,0) pino, 1=(8,0) rolete,
    # 2=(4,2) topo. Barras: banzo inferior 0-1, diagonais 0-2 e 2-1.
    # À mão: reações verticais P/2 = 50 kN em cada apoio (simetria).
    # Banzo inferior (momento no topo / método das seções): M_meio = P*L/4 = 200 kN·m;
    # tração = M/h = P*L/(4h) = 100*8/(4*2) = 100 kN.
    # Diagonal: comprimento sqrt(4^2+2^2)=4,4721 m; sen(theta)=2/4,4721=0,4472;
    # equilíbrio vertical do nó 0: F_diag*0,4472 + 50 = 0 -> F_diag = -111,80 kN (compressão).
    r = verificar(
        nos={0: (0, 0), 1: (8, 0), 2: (4, 2)},
        barras=[(0, 1), (0, 2), (2, 1)],
        apoios={0: (True, True), 1: (False, True)},
        cargas={2: (0, -100)},
    )
    f = {tuple(d["barra"]): d["forca_kN"] for d in r["forcas_barras"]}
    assert abs(r["reacoes"][0]["Ry_kN"] - 50) <= 0.001, r
    assert abs(r["reacoes"][1]["Ry_kN"] - 50) <= 0.001, r
    assert abs(r["reacoes"][0]["Rx_kN"]) <= 0.001, r
    assert abs(f[(0, 1)] - 100) <= 0.001, r          # PL/(4h)
    assert abs(f[(0, 2)] - (-111.803)) <= 0.001, r
    assert abs(f[(2, 1)] - (-111.803)) <= 0.001, r
    assert r["residuo_equilibrio_kN"] < 1e-9, r
    print("OK treliça triangular L=8 h=2 P=100:", r)

    # Segundo oráculo — carga horizontal H=30 kN no topo, mesma treliça.
    # À mão: Rx no pino = -30 kN (equilíbrio horizontal). Momento em 0:
    # Ry1*8 - 30*2 = 0 -> Ry1 = 7,5 kN; Ry0 = -7,5 kN.
    # Nó 1: diagonal 2-1: F*sen(theta)+7,5=0 -> F=-7,5/0,4472=-16,77 kN;
    # horizontal no nó 1 (tração puxa p/ esquerda): -F_banzo - F_diag*cos(theta)=0,
    # cos=4/4,4721=0,8944 -> F_banzo = -(-16,77)*0,8944 = +15,0 kN (tração).
    r2 = verificar(
        nos={0: (0, 0), 1: (8, 0), 2: (4, 2)},
        barras=[(0, 1), (0, 2), (2, 1)],
        apoios={0: (True, True), 1: (False, True)},
        cargas={2: (30, 0)},
    )
    f2 = {tuple(d["barra"]): d["forca_kN"] for d in r2["forcas_barras"]}
    assert abs(r2["reacoes"][0]["Rx_kN"] - (-30)) <= 0.001, r2
    assert abs(r2["reacoes"][1]["Ry_kN"] - 7.5) <= 0.001, r2
    assert abs(f2[(0, 1)] - 15.0) <= 0.001, r2
    print("OK treliça carga horizontal H=30:", r2)

    # Honestidade: mecanismo (sem diagonal, quadrado) e hiperestática erram.
    for barras_ruins in ([(0, 1), (1, 2), (2, 3), (3, 0)],
                         [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2), (1, 3)]):
        try:
            verificar(nos={0: (0, 0), 1: (4, 0), 2: (4, 3), 3: (0, 3)},
                      barras=barras_ruins,
                      apoios={0: (True, True), 1: (False, True)},
                      cargas={2: (0, -10)})
            raise AssertionError("treliça não isostática deveria errar")
        except ValueError:
            pass
    print("OK treliça mecanismo/hiperestática erram")
    print("trelica_plana: todos os oráculos conferem")


testar = rodar_testes

if __name__ == "__main__":
    rodar_testes() if "--teste" in sys.argv or len(sys.argv) == 1 else None
