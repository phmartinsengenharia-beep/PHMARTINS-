"""Viga de rolamento de ponte rolante — verificação preliminar/cross-check.

NÃO é laudo, ART, projeto aprovado nem responsabilidade técnica. Dados fictícios.

Modelo declarado:
- viga biapoiada de vão L (distância entre consolos/pilares); trem de n rodas
  iguais de carga P por roda (já majorada, sem impacto) espaçadas de a;
- momento máximo por VARREDURA de posições do trem (passo declarado, padrão
  0,01 m): para cada posição, reações por equilíbrio e momento sob cada roda
  sobre o vão (o máximo de cargas concentradas ocorre sob uma roda);
- fator de impacto declarado (padrão 1,25 — conferir classe da ponte/norma)
  aplicado ao momento: M_max = impacto * M_varredura;
- flecha aproximada declarada: flecha no meio do vão na posição de momento
  máximo, por superposição da fórmula da carga concentrada
  delta_meio = soma P*d*(3L^2-4d^2)/(48EI), d = distância da roda ao apoio
  mais próximo; SEM fator de impacto (serviço) e sem peso próprio (declarado);
  limite declarado L/600 (conferir no projeto);
- resistência simplificada M_Rd = W*fy/gamma_a1, sem flambagem lateral/local,
  sem torção do trilho excêntrico nem fadiga (declarado);
- utilização = max(M_max/M_Rd, flecha/limite) quando W e I são informados.

Simplificações/faltas para projeto: não verifica trilho e sua fixação, mesa
superior sob carga local da roda, alma (cisalhamento, enrijecedores), fadiga
(detalhes soldados sob ciclos da ponte — frequentemente governa), frenagem
longitudinal/transversal, batentes, consolos e ligações, flecha com peso
próprio, nem combinações de ações. P deve vir já definido/majorado de fora.
"""
import sys

AVISO = "Verificação preliminar/cross-check. Não é projeto aprovado nem laudo."


def verificar(L_m, carga_roda_kN, n_rodas=1, espacamento_m=0.0,
              W_adotado_cm3=None, I_adotado_cm4=None, fy_MPa=345.0,
              gamma_a1=1.10, fator_impacto=1.25, E_MPa=200000.0,
              limite_flecha_divisor=600.0, passo_varredura_m=0.01):
    """Momento máximo por varredura do trem de rodas + flecha aproximada no meio."""
    for nome, v in dict(L_m=L_m, carga_roda_kN=carga_roda_kN, fy_MPa=fy_MPa,
                        gamma_a1=gamma_a1, fator_impacto=fator_impacto,
                        E_MPa=E_MPa, limite_flecha_divisor=limite_flecha_divisor,
                        passo_varredura_m=passo_varredura_m).items():
        if v is None or float(v) <= 0:
            raise ValueError(f"{nome} deve ser > 0")
    if int(n_rodas) != n_rodas or n_rodas < 1:
        raise ValueError("n_rodas deve ser inteiro >= 1")
    if n_rodas > 1 and espacamento_m <= 0:
        raise ValueError("espacamento_m deve ser > 0 quando n_rodas > 1")
    if espacamento_m < 0:
        raise ValueError("espacamento_m deve ser >= 0")
    for nome, v in dict(W_adotado_cm3=W_adotado_cm3,
                        I_adotado_cm4=I_adotado_cm4).items():
        if v is not None and v <= 0:
            raise ValueError(f"{nome} deve ser > 0")

    P = float(carga_roda_kN)
    comprimento_trem = (n_rodas - 1) * espacamento_m
    # varredura: posição x da primeira roda, de fora-a-fora do vão
    M_max, x_critico, rodas_criticas = 0.0, None, []
    n_passos = int((L_m + comprimento_trem) / passo_varredura_m) + 1
    for k in range(n_passos + 1):
        x0 = -comprimento_trem + k * passo_varredura_m
        rodas = [x0 + i * espacamento_m for i in range(int(n_rodas))]
        sobre = [x for x in rodas if 0.0 <= x <= L_m]
        if not sobre:
            continue
        R_esq = sum(P * (L_m - x) / L_m for x in sobre)
        for x in sobre:
            M = R_esq * x - sum(P * (x - xr) for xr in sobre if xr < x)
            if M > M_max:
                M_max, x_critico, rodas_criticas = M, x0, list(sobre)

    M_max_impacto = M_max * fator_impacto
    resultado = {
        "L_m": L_m, "carga_roda_kN": carga_roda_kN, "n_rodas": int(n_rodas),
        "espacamento_m": espacamento_m,
        "fator_impacto_declarado": fator_impacto,
        "M_max_sem_impacto_kNm": round(M_max, 3),
        "M_max_com_impacto_kNm": round(M_max_impacto, 3),
        "posicao_critica_rodas_m": [round(x, 3) for x in rodas_criticas],
        "passo_varredura_m": passo_varredura_m,
        "aviso": AVISO,
    }
    utilizacoes = []
    if W_adotado_cm3 is not None:
        fy_kN_cm2 = fy_MPa * 0.1
        M_Rd = W_adotado_cm3 * fy_kN_cm2 / gamma_a1 / 100.0  # kNcm -> kNm
        W_req = M_max_impacto * 100.0 * gamma_a1 / fy_kN_cm2
        resultado.update({
            "W_adotado_cm3": W_adotado_cm3,
            "W_req_cm3": round(W_req, 2),
            "M_Rd_kNm": round(M_Rd, 3),
            "utilizacao_momento": round(M_max_impacto / M_Rd, 3),
        })
        utilizacoes.append(M_max_impacto / M_Rd)
    if I_adotado_cm4 is not None:
        EI_kNm2 = E_MPa * 1000.0 * I_adotado_cm4 * 1e-8  # E kN/m2, I m4
        flecha_m = 0.0
        for x in rodas_criticas:
            d = min(x, L_m - x)  # distância ao apoio mais próximo
            flecha_m += P * d * (3 * L_m ** 2 - 4 * d ** 2) / (48 * EI_kNm2)
        flecha_mm = flecha_m * 1000.0
        limite_mm = L_m * 1000.0 / limite_flecha_divisor
        resultado.update({
            "I_adotado_cm4": I_adotado_cm4,
            "flecha_meio_aprox_mm": round(flecha_mm, 2),
            "flecha_limite_mm": round(limite_mm, 2),
            "utilizacao_flecha": round(flecha_mm / limite_mm, 3),
        })
        utilizacoes.append(flecha_mm / limite_mm)
    resultado["utilizacao"] = round(max(utilizacoes), 3) if utilizacoes else None
    return resultado


def rodar_testes():
    """Oráculos manuais independentes (contas à mão nos comentários)."""
    # Oráculo 1 — 1 roda no meio: L=10 m, P=100 kN, impacto=1,0 (isolado p/ conferir).
    # À mão: M_max = P*L/4 = 100*10/4 = 250 kN·m, roda em x=5 m.
    # Flecha com I=20000 cm4: EI = 200e6 * 20000e-8 = 40000 kN·m2;
    # delta = P*L^3/(48EI) = 100*1000/(48*40000) = 0,05208 m = 52,08 mm.
    r = verificar(L_m=10, carga_roda_kN=100, n_rodas=1, fator_impacto=1.0,
                  I_adotado_cm4=20000)
    assert abs(r["M_max_sem_impacto_kNm"] - 250) <= 0.01, r
    assert r["posicao_critica_rodas_m"] == [5.0], r
    assert abs(r["flecha_meio_aprox_mm"] - 52.08) <= 0.01, r
    print("OK ponte 1 roda M=PL/4=250:", r)

    # Caso fictício principal — 2 rodas P=100 kN, espaçamento a=2 m, L=10 m,
    # impacto declarado 1,25, W=2000 cm3, I=150000 cm4, fy=345 (34,5 kN/cm2).
    # À mão (fórmula clássica de 2 cargas iguais): M_max = P*(2L-a)^2/(8L)
    # = 100*(20-2)^2/80 = 100*324/80 = 405 kN·m, rodas em 3,5 m e 5,5 m
    # (conferência: R_esq = 100*(6,5+4,5)/10 = 110 kN;
    #  M sob a 2ª roda = 110*5,5 - 100*2 = 605-200 = 405 kN·m).
    # Com impacto: 405*1,25 = 506,25 kN·m.
    # M_Rd = 2000*34,5/1,10/100 = 627,27 kN·m; utilização momento = 0,807.
    # Flecha no meio (EI = 200e6*150000e-8 = 300000 kN·m2):
    # roda em 3,5 (d=3,5): 100*3,5*(300-4*12,25)/(48*300000)
    #   = 350*251/14,4e6 = 0,006101 m; roda em 5,5 (d=4,5):
    #   100*4,5*(300-4*20,25)/14,4e6 = 450*219/14,4e6 = 0,006844 m;
    # total = 0,01294 m = 12,94 mm; limite L/600 = 16,67 mm; util. = 0,777.
    # Utilização geral = max(0,807; 0,777) = 0,807.
    r2 = verificar(L_m=10, carga_roda_kN=100, n_rodas=2, espacamento_m=2,
                   W_adotado_cm3=2000, I_adotado_cm4=150000)
    assert abs(r2["M_max_sem_impacto_kNm"] - 405) <= 0.01, r2
    assert r2["posicao_critica_rodas_m"] == [3.5, 5.5], r2
    assert abs(r2["M_max_com_impacto_kNm"] - 506.25) <= 0.01, r2
    assert abs(r2["M_Rd_kNm"] - 627.27) <= 0.01, r2
    assert abs(r2["utilizacao_momento"] - 0.807) <= 0.001, r2
    assert abs(r2["flecha_meio_aprox_mm"] - 12.94) <= 0.01, r2
    assert abs(r2["utilizacao_flecha"] - 0.777) <= 0.001, r2
    assert abs(r2["utilizacao"] - 0.807) <= 0.001, r2
    print("OK ponte 2 rodas caso fictício:", r2)

    # Honestidade: W=1000 cm3 -> M_Rd=313,64; utilização=506,25/313,64=1,614 > 1.
    r3 = verificar(L_m=10, carga_roda_kN=100, n_rodas=2, espacamento_m=2,
                   W_adotado_cm3=1000)
    assert abs(r3["utilizacao"] - 1.614) <= 0.001, r3
    print("OK ponte W insuficiente reprova (utilização 1,614)")

    for kwargs in [dict(L_m=0, carga_roda_kN=100),
                   dict(L_m=10, carga_roda_kN=-100),
                   dict(L_m=10, carga_roda_kN=100, n_rodas=2, espacamento_m=0)]:
        try:
            verificar(**kwargs)
            raise AssertionError(f"entrada inválida deveria errar: {kwargs}")
        except ValueError:
            pass
    print("OK ponte entradas inválidas erram")
    print("ponte_rolante: todos os oráculos conferem")


testar = rodar_testes

if __name__ == "__main__":
    rodar_testes() if "--teste" in sys.argv or len(sys.argv) == 1 else None
