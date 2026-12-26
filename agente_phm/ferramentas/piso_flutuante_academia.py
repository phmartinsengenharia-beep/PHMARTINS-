"""Piso flutuante / vibração de academia v1 — frequência + aceleração (triagem).

FÁBRICA DE ENGENHARIA PHM — VERIFICAÇÃO PRELIMINAR / CROSS-CHECK.
NÃO é laudo, NÃO é projeto aprovado, NÃO assume responsabilidade técnica.
Ataca a pendência pré-ART "piso flutuante" como cálculo de triagem: mostra
QUANDO um piso flutuante isola vibração estrutural de baixa frequência e
quando ele é só manta acústica (não resolve). Dados de entrada do usuário;
o caso em rodar_testes() é FICTÍCIO declarado.

Modelo declarado (1 GDL + 1 GDL, sem acoplamento modal completo)
----------------------------------------------------------------
- Piso estrutural: frequência f1 (Hz), massa modal M* (kg), amortecimento
  zeta. Força harmônica equivalente de atividade rítmica F_h (N) na
  frequência de excitação f_exc (Hz) — harmônico que cair perto de f1 governa.
- Amplificação dinâmica: D = 1/sqrt((1-r^2)^2 + (2*zeta*r)^2), r = f_exc/f1.
  Aceleração de pico sem piso flutuante: a = (F_h/M*) * D.
- Piso flutuante massa-mola: massa por área m_f (kg/m2) sobre camada
  resiliente de rigidez dinâmica por área k' (N/m3):
      f0 = (1/2pi) * sqrt(k'/m_f)          [Hz]
      flecha estática da camada: delta = g/(2pi*f0)^2
  Transmissibilidade de força na frequência f_exc (r_f = f_exc/f0):
      T = sqrt((1+(2*zeta_f*r_f)^2)/((1-r_f^2)^2+(2*zeta_f*r_f)^2))
  Isolamento só existe para f_exc > sqrt(2)*f0. Perto de r_f=1 AMPLIFICA.
  Aceleração com piso flutuante (triagem): a_com = a_sem * T.
- Critério de triagem DECLARADO (não é norma): a_lim = 0,50 m/s2 (~5%g).
  Conforto real (AISC DG11 / ISO 10137) depende de uso, duração e posição
  do receptor — conferir no projeto. Frequência sozinha NÃO aprova academia.

Achado que o módulo expõe (oráculo manual nos testes)
-----------------------------------------------------
Manta acústica comum (k' ~ 10 MN/m3) sob contrapiso de 100 kg/m2 tem
f0 ~ 50 Hz: em excitação de 7 Hz, T ~ 1,02 — NÃO isola vibração estrutural.
Isolar 7 Hz exige f0 <= ~3,5 Hz (apoios resilientes macios/molas), com
flecha estática ~20 mm — sistema projetado, não manta de obra.

Faltas para projeto: análise modal da grelha real, harmônicos e sincronismo
da atividade, massa de ocupantes, amortecimento medido, acoplamento
piso flutuante x estrutura, impacto de pesos (transiente), critério de
conforto normativo do uso, detalhamento e durabilidade dos apoios.
"""
import math
import sys

AVISO = ("Verificação preliminar/cross-check de triagem. Não é laudo, "
         "não é projeto aprovado, sem responsabilidade técnica.")
G = 9.81


def _amplificacao(r, zeta):
    return 1.0 / math.sqrt((1 - r ** 2) ** 2 + (2 * zeta * r) ** 2)


def _transmissibilidade(r, zeta):
    return math.sqrt((1 + (2 * zeta * r) ** 2) /
                     ((1 - r ** 2) ** 2 + (2 * zeta * r) ** 2))


def verificar(f1_Hz, massa_modal_kg, F_h_N, f_exc_Hz,
              zeta_estrutura=0.03, m_flutuante_kg_m2=100.0,
              k_resiliente_N_m3=10.0e6, zeta_flutuante=0.10,
              a_lim_m_s2=0.50, f_meta_Hz=8.0):
    """Triagem: aceleração sem/com piso flutuante e se a camada isola ou não."""
    for nome, v in dict(f1_Hz=f1_Hz, massa_modal_kg=massa_modal_kg, F_h_N=F_h_N,
                        f_exc_Hz=f_exc_Hz, zeta_estrutura=zeta_estrutura,
                        m_flutuante_kg_m2=m_flutuante_kg_m2,
                        k_resiliente_N_m3=k_resiliente_N_m3,
                        zeta_flutuante=zeta_flutuante, a_lim_m_s2=a_lim_m_s2,
                        f_meta_Hz=f_meta_Hz).items():
        if v is None or float(v) <= 0:
            raise ValueError(f"{nome} deve ser > 0")

    r = f_exc_Hz / f1_Hz
    D = _amplificacao(r, zeta_estrutura)
    a_sem = (F_h_N / massa_modal_kg) * D

    f0 = math.sqrt(k_resiliente_N_m3 / m_flutuante_kg_m2) / (2 * math.pi)
    delta_mm = G / (2 * math.pi * f0) ** 2 * 1000
    r_f = f_exc_Hz / f0
    T = _transmissibilidade(r_f, zeta_flutuante)
    a_com = a_sem * T

    return {
        "f1_Hz": f1_Hz, "f_meta_Hz": f_meta_Hz,
        "utilizacao_frequencia": round(f_meta_Hz / f1_Hz, 3),  # >1: abaixo da meta
        "f_exc_Hz": f_exc_Hz, "r_excitacao": round(r, 3),
        "amplificacao_D": round(D, 2),
        "a_sem_flutuante_m_s2": round(a_sem, 3),
        "a_sem_pct_g": round(a_sem / G * 100, 2),
        "f0_flutuante_Hz": round(f0, 2),
        "flecha_estatica_camada_mm": round(delta_mm, 2),
        "r_flutuante": round(r_f, 3),
        "transmissibilidade_T": round(T, 3),
        "isola_na_excitacao": f_exc_Hz > math.sqrt(2) * f0,
        "a_com_flutuante_m_s2": round(a_com, 3),
        "a_com_pct_g": round(a_com / G * 100, 2),
        "a_lim_declarado_m_s2": a_lim_m_s2,
        "utilizacao_aceleracao_sem": round(a_sem / a_lim_m_s2, 3),
        "utilizacao_aceleracao_com": round(a_com / a_lim_m_s2, 3),
        "aviso": AVISO,
    }


def rodar_testes():
    # Oráculo 1 (manual): f0 da manta: sqrt(10e6/100)/(2pi)=316,23/6,283=50,33 Hz.
    # r_f=7/50,33=0,139; T~1,02 (não isola). D: r=7/6,94=1,0086, zeta=0,03 ->
    # D=1/sqrt((1-1,0174)^2+(0,0605)^2)=1/0,0630=15,87.
    # F_h=1471 N (20 pessoas x 75 kg x g x alpha 0,10 declarado), M*=25000 kg:
    # a_sem=1471/25000*15,87=0,934 m/s2; util=0,934/0,50=1,868 reprova triagem.
    r = verificar(f1_Hz=6.94, massa_modal_kg=25000, F_h_N=1471, f_exc_Hz=7.0)
    assert abs(r["f0_flutuante_Hz"] - 50.33) <= 0.05, r
    assert abs(r["amplificacao_D"] - 15.87) <= 0.1, r
    assert abs(r["a_sem_flutuante_m_s2"] - 0.934) <= 0.01, r
    assert r["isola_na_excitacao"] is False and r["transmissibilidade_T"] > 1.0, r
    assert r["utilizacao_aceleracao_sem"] > 1.8, r
    assert abs(r["utilizacao_frequencia"] - 1.153) <= 0.002, r  # 8/6,94

    # Oráculo 2: sistema massa-mola projetado f0=3,5 Hz ->
    # k' = m*(2pi*3,5)^2 = 100*483,6 = 48361 N/m3; delta=g/483,6=20,3 mm.
    # r_f=2,0; T com zeta_f=0,10: sqrt(1+0,16)/sqrt(9+0,16)=1,077/3,027=0,356.
    # a_com=0,934*0,356=0,332 m/s2; util=0,665 passa a triagem declarada.
    r2 = verificar(f1_Hz=6.94, massa_modal_kg=25000, F_h_N=1471, f_exc_Hz=7.0,
                   k_resiliente_N_m3=48361.0)
    assert abs(r2["f0_flutuante_Hz"] - 3.5) <= 0.02, r2
    assert abs(r2["flecha_estatica_camada_mm"] - 20.3) <= 0.2, r2
    assert abs(r2["transmissibilidade_T"] - 0.356) <= 0.005, r2
    assert r2["isola_na_excitacao"] is True, r2
    assert abs(r2["utilizacao_aceleracao_com"] - 0.665) <= 0.02, r2

    # Oráculo 3 (honestidade): ressonância do flutuante amplifica.
    # f0=f_exc=7 Hz -> k'=100*(2pi*7)^2=193444; T= sqrt(1+0,04)/0,2=5,10.
    r3 = verificar(f1_Hz=6.94, massa_modal_kg=25000, F_h_N=1471, f_exc_Hz=7.0,
                   k_resiliente_N_m3=193444.0)
    assert r3["transmissibilidade_T"] > 4.5, r3

    # Oráculo 4: longe da ressonância estrutural a aceleração despenca.
    # f_exc=2,5 Hz (1o harmônico), r=0,36, D~1,15, a=0,068 m/s2.
    r4 = verificar(f1_Hz=6.94, massa_modal_kg=25000, F_h_N=1471, f_exc_Hz=2.5)
    assert r4["a_sem_flutuante_m_s2"] < 0.10, r4

    # Recusas de entrada inválida
    for kw in (dict(f1_Hz=0), dict(massa_modal_kg=-1), dict(k_resiliente_N_m3=0)):
        base = dict(f1_Hz=6.94, massa_modal_kg=25000, F_h_N=1471, f_exc_Hz=7.0)
        base.update(kw)
        try:
            verificar(**base)
            raise AssertionError(f"devia recusar {kw}")
        except ValueError:
            pass
    print("piso_flutuante_academia: testes OK (manta nao isola; sistema f0=3,5Hz isola)")


if __name__ == "__main__":
    if "--test" in sys.argv:
        rodar_testes()
    else:
        import json
        print(json.dumps(verificar(6.94, 25000, 1471, 7.0), indent=2, ensure_ascii=False))
