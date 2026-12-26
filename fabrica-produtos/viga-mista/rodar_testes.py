"""Testes viga mista v0 — asserts contra o oráculo manual do SPEC."""
import math
import re
from viga_mista import analisar, largura_efetiva_simplificada_m

EX = dict(A_aco_cm2=50, d_aco_cm=40, I_aco_cm4=15000, h_laje_cm=10,
          b_ef_cm=200, E_aco_GPa=200, E_conc_GPa=20, vao_m=8,
          w_kN_m=25, m_kg_m=800)


def perto(a, b, tol=1e-6):
    return abs(a - b) <= tol * max(1.0, abs(b))


def erro(fn):
    try:
        fn()
    except ValueError:
        return True
    return False


def t01_b_ef_governa_vao():
    assert largura_efetiva_simplificada_m(8, 2.4) == 2.0


def t02_b_ef_governa_espacamento():
    assert largura_efetiva_simplificada_m(12, 2.4) == 2.4


def t03_oraculo_n_e_btr():
    r = analisar(**EX)
    assert r["n_Ea_sobre_Ec"] == 10 and r["b_transformada_cm"] == 20
    assert r["A_conc_transformada_cm2"] == 200


def t04_oraculo_linha_neutra():
    assert analisar(**EX)["y_linha_neutra_da_base_cm"] == 40.0


def t05_oraculo_I_tr():
    r = analisar(**EX)
    assert perto(r["I_transformada_cm4"], 41666.6667, 1e-6)
    assert perto(r["I_transformada_m4"], 4.1666667e-4, 1e-6)


def t06_oraculo_momento_e_tensoes():
    r = analisar(**EX)
    assert r["M_kNm"] == 200
    assert perto(r["sigma_aco_fibra_inferior_MPa"], 192.0)
    assert perto(r["sigma_aco_fibra_superior_MPa"], 0.0)
    assert perto(r["sigma_conc_topo_MPa"], 4.8)


def t07_oraculo_flecha():
    r = analisar(**EX)
    assert perto(r["flecha_mm"], 16.0)
    assert perto(r["flecha_L_sobre"], 500.0)
    assert perto(r["limite_L_350_mm"], 22.857142857)


def t08_oraculo_frequencia():
    assert perto(analisar(**EX)["f_natural_Hz"], 7.921443, 1e-5)


def t09_dobrar_w_dobra_sigma_e_flecha():
    r1, r2 = analisar(**EX), analisar(**{**EX, "w_kN_m": 50})
    assert perto(r2["sigma_aco_fibra_inferior_MPa"],
                 2 * r1["sigma_aco_fibra_inferior_MPa"])
    assert perto(r2["flecha_mm"], 2 * r1["flecha_mm"])


def t10_quadruplicar_m_corta_f_pela_metade():
    r1, r2 = analisar(**EX), analisar(**{**EX, "m_kg_m": 3200})
    assert perto(r2["f_natural_Hz"], r1["f_natural_Hz"] / 2)


def t11_sem_laje_I_tr_menor():
    # h->quase zero: I_tr tende ao Ia isolado (sanidade do modelo)
    r = analisar(**{**EX, "h_laje_cm": 0.01, "b_ef_cm": 1})
    assert perto(r["I_transformada_cm4"], 15000, 0.01)


def t12_ln_na_laje_gera_alerta():
    r = analisar(**{**EX, "A_aco_cm2": 20})  # aço leve, LN sobe p/ laje
    assert r["y_linha_neutra_da_base_cm"] > 40
    assert any("linha neutra" in a.lower() for a in r["alertas"])


def t13_zero_e_negativo_rejeitados():
    for campo in EX:
        assert erro(lambda c=campo: analisar(**{**EX, c: 0})), campo
        assert erro(lambda c=campo: analisar(**{**EX, c: -1})), campo


def t14_bool_nan_inf_texto_rejeitados():
    for ruim in (True, float("nan"), float("inf"), "oito", None):
        assert erro(lambda r=ruim: analisar(**{**EX, "vao_m": r}))


def t15_ec_maior_que_ea_rejeitado():
    assert erro(lambda: analisar(**{**EX, "E_conc_GPa": 200}))
    assert erro(lambda: analisar(**{**EX, "E_conc_GPa": 250}))


def t16_unidade_errada_I_em_m4_alerta():
    # Ia passado como se fosse m4 (1.5e-4 em vez de 15000 cm4): alerta, não silêncio
    r = analisar(**{**EX, "I_aco_cm4": 1.5e-4})
    assert r["alertas"]


def t17_aviso_presente():
    assert "responsável técnico" in analisar(**EX)["aviso"]


def t18_overflow_vira_valueerror():
    assert erro(lambda: analisar(**{**EX, "vao_m": 1e200}))

if __name__ == "__main__":
    testes = [(k, v) for k, v in sorted(globals().items())
              if re.fullmatch(r"t\d+_.*", k) and callable(v)]
    for nome, fn in testes:
        fn()
        print(f"OK {nome}")
    print(f"{len(testes)}/{len(testes)} testes passaram")
