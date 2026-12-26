"""P-Delta simplificado (B2) + vento em pórtico — cross-check preliminar.

FÁBRICA DE ENGENHARIA PHM — VERIFICAÇÃO PRELIMINAR / CROSS-CHECK.
NÃO é laudo, NÃO é projeto aprovado, NÃO assume responsabilidade técnica.
Ataca a pendência pré-ART "MEF/vento/P-Delta" como triagem de 2ª ordem:
diz se o efeito P-Delta é desprezível, moderado ou governante ANTES de
qualquer MEF. Liga conceitualmente vento_galpao (H do vento) e
portico_galpao (Delta lateral de 1ª ordem); entradas são do usuário e o
caso em rodar_testes() é FICTÍCIO declarado.

Modelo declarado
----------------
- Índice de estabilidade do pavimento (forma simplificada tipo AISC 360
  Apêndice 7 / triagem):  theta = (P_total * Delta) / (H * L_pav)
  P_total = carga vertical total do pavimento/pórtico (kN, já na combinação
  que o usuário declarar), Delta = deslocamento lateral relativo de 1ª
  ordem (m), H = cortante horizontal do pavimento (kN, ex.: vento),
  L_pav = altura do pavimento (m).
- Amplificação de 2ª ordem: B2 = 1 / (1 - theta). Momentos e deslocamentos
  de translação lateral são multiplicados por B2 (triagem): M2 = B2 * M1.
- Classificação DECLARADA de triagem (não é norma): theta <= 0,10 efeito
  pequeno (B2 <= 1,11); 0,10 < theta <= 0,25 moderado, 2ª ordem obrigatória
  na análise; theta > 0,25 estrutura flexível demais para triagem — MEF de
  2ª ordem e revisão de rigidez/contraventamento. theta >= 1: instável.
- Deslocamento de serviço conferido contra limite declarado H/300 (triagem).

Simplificações/faltas para projeto: sem P-delta local (B1) por barra, sem
imperfeições geométricas/forças nocionais, sem rigidez reduzida, sem
combinações normativas, sem torção/diafragma, sem fundação flexível.
MEF de 2ª ordem com norma vigente continua necessário para projeto.
"""
import sys

AVISO = ("Verificação preliminar/cross-check de triagem. Não é laudo, "
         "não é projeto aprovado, sem responsabilidade técnica.")


def verificar(P_total_kN, H_kN, delta_mm, altura_pav_m, M1_kNm=None,
              limite_drift_divisor=300.0):
    """Theta, B2, momento amplificado e drift — triagem P-Delta de pavimento."""
    for nome, v in dict(P_total_kN=P_total_kN, H_kN=H_kN, delta_mm=delta_mm,
                        altura_pav_m=altura_pav_m,
                        limite_drift_divisor=limite_drift_divisor).items():
        if v is None or float(v) <= 0:
            raise ValueError(f"{nome} deve ser > 0")
    if M1_kNm is not None and float(M1_kNm) < 0:
        raise ValueError("M1_kNm deve ser >= 0")

    delta_m = delta_mm / 1000.0
    theta = (P_total_kN * delta_m) / (H_kN * altura_pav_m)
    if theta >= 1.0:
        raise ValueError(f"theta={theta:.3f} >= 1: instabilidade de pavimento "
                         "na triagem — enrijecer/contraventar antes de analisar")
    B2 = 1.0 / (1.0 - theta)
    if theta <= 0.10:
        classe = "pequeno (triagem: 2a ordem nao governa)"
    elif theta <= 0.25:
        classe = "moderado (analise de 2a ordem obrigatoria)"
    else:
        classe = "alto (MEF 2a ordem + revisar rigidez/contraventamento)"

    limite_drift_mm = altura_pav_m * 1000.0 / limite_drift_divisor
    out = {
        "P_total_kN": P_total_kN, "H_kN": H_kN, "delta_mm": delta_mm,
        "altura_pav_m": altura_pav_m,
        "theta": round(theta, 4),
        "B2": round(B2, 3),
        "classe_declarada": classe,
        "delta_2a_ordem_mm": round(delta_mm * B2, 1),
        "limite_drift_declarado_mm": round(limite_drift_mm, 1),
        "utilizacao_drift": round(delta_mm / limite_drift_mm, 3),
        "aviso": AVISO,
    }
    if M1_kNm is not None:
        out["M1_kNm"] = M1_kNm
        out["M2_kNm"] = round(M1_kNm * B2, 1)
    return out


def rodar_testes():
    # Oráculo 1 (manual): galpão fictício do caso integrado — H=30 kN (vento),
    # Delta=42,3 mm, altura 6 m, P=240 kN (reações verticais somadas).
    # theta = 240*0,0423/(30*6) = 10,152/180 = 0,0564; B2=1/(0,9436)=1,060.
    r = verificar(P_total_kN=240, H_kN=30, delta_mm=42.3, altura_pav_m=6,
                  M1_kNm=339.6)
    assert abs(r["theta"] - 0.0564) <= 0.0005, r
    assert abs(r["B2"] - 1.060) <= 0.002, r
    assert abs(r["M2_kNm"] - 360.0) <= 1.0, r  # 339,6*1,060=360,0
    assert r["classe_declarada"].startswith("pequeno"), r
    assert abs(r["utilizacao_drift"] - 2.115) <= 0.01, r  # 42,3/(6000/300=20)

    # Oráculo 2: theta=0,10 exato -> B2=1,111. P=1800, H=100, Delta=60mm, L=10,8?
    # theta=P*Delta/(H*L)=1800*0,06/(100*10,8)=108/1080=0,10.
    r2 = verificar(P_total_kN=1800, H_kN=100, delta_mm=60, altura_pav_m=10.8)
    assert abs(r2["theta"] - 0.10) <= 0.0005 and abs(r2["B2"] - 1.111) <= 0.002, r2

    # Oráculo 3 (sensibilidade/honestidade): mesmo pórtico com carga de
    # academia P=2000 kN: theta=2000*0,0423/180=0,470 -> B2=1,887, classe alta.
    r3 = verificar(P_total_kN=2000, H_kN=30, delta_mm=42.3, altura_pav_m=6)
    assert abs(r3["theta"] - 0.470) <= 0.002 and abs(r3["B2"] - 1.887) <= 0.01, r3
    assert r3["classe_declarada"].startswith("alto"), r3

    # Oráculo 4: theta>=1 recusa (instável na triagem), entrada inválida recusa.
    for kw in (dict(P_total_kN=5000, H_kN=30, delta_mm=42.3, altura_pav_m=6),
               dict(P_total_kN=240, H_kN=0, delta_mm=42.3, altura_pav_m=6),
               dict(P_total_kN=240, H_kN=30, delta_mm=-1, altura_pav_m=6)):
        try:
            verificar(**kw)
            raise AssertionError(f"devia recusar {kw}")
        except ValueError:
            pass
    print("pdelta_vento_portico: testes OK (B2 galpao=1,060; com P academia=1,887)")


if __name__ == "__main__":
    if "--test" in sys.argv:
        rodar_testes()
    else:
        import json
        print(json.dumps(verificar(240, 30, 42.3, 6, M1_kNm=339.6),
                         indent=2, ensure_ascii=False))
