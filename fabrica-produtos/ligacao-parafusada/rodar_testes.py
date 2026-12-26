"""Testes ligação parafusada v0 — asserts contra os oráculos do SPEC."""
import math
import re
from ligacao_parafusada import (area_parafuso_mm2, resistencia_por_parafuso,
                                dimensionar)

EX = dict(d_mm=19, fu_parafuso_MPa=825, t_chapa_mm=9.5, fu_chapa_MPa=400)


def perto(a, b, tol=1e-6):
    return abs(a - b) <= tol * max(1.0, abs(b))


def erro(fn):
    try:
        fn()
    except ValueError:
        return True
    return False


def t01_oraculo_area():
    assert perto(area_parafuso_mm2(19), 283.529, 1e-3)
    assert perto(area_parafuso_mm2(20), 100 * math.pi)


def t02_oraculo_cisalhamento():
    r = resistencia_por_parafuso(**EX)
    assert perto(r["F_Rd_cisalhamento_kN"], 69.307, 1e-3)


def t03_oraculo_esmagamento():
    r = resistencia_por_parafuso(**EX)
    assert perto(r["F_Rd_esmagamento_kN"], 128.356, 1e-3)


def t04_oraculo_governa_cisalhamento_e_n():
    r = dimensionar(250, **EX)
    assert r["governa"] == "cisalhamento"
    assert r["n_parafusos"] == 4
    assert perto(r["capacidade_grupo_kN"], 277.23, 1e-3)
    assert perto(r["utilizacao"], 0.9018, 1e-3)


def t05_oraculo2_cisalhamento_duplo_esmagamento_governa():
    r = dimensionar(250, **EX, planos_cisalhamento=2)
    assert perto(r["F_Rd_cisalhamento_kN"], 138.61, 1e-3)
    assert r["governa"] == "esmagamento"
    assert r["n_parafusos"] == 2


def t06_chapa_fina_esmagamento_governa():
    r = resistencia_por_parafuso(**{**EX, "t_chapa_mm": 4.75})
    assert perto(r["F_Rd_esmagamento_kN"], 64.178, 1e-3)
    assert r["governa"] == "esmagamento"


def t07_n_exato_na_capacidade():
    F = resistencia_por_parafuso(**EX)["F_Rd_por_parafuso_kN"]
    r = dimensionar(3 * F, **EX)  # exatamente 3x: n=3, utilização 1,0
    assert r["n_parafusos"] == 3 and perto(r["utilizacao"], 1.0)


def t08_um_kn_acima_sobe_um_parafuso():
    F = resistencia_por_parafuso(**EX)["F_Rd_por_parafuso_kN"]
    assert dimensionar(3 * F + 1, **EX)["n_parafusos"] == 4


def t09_gamma_maior_menor_resistencia():
    r1 = resistencia_por_parafuso(**EX, gamma=1.0)
    r2 = resistencia_por_parafuso(**EX, gamma=2.0)
    assert perto(r2["F_Rd_por_parafuso_kN"], r1["F_Rd_por_parafuso_kN"] / 2)


def t10_entradas_invalidas():
    for ruim in (0, -19, True, float("nan"), float("inf"), "19mm", None):
        assert erro(lambda r=ruim: resistencia_por_parafuso(
            **{**EX, "d_mm": r}))
    assert erro(lambda: dimensionar(0, **EX))
    assert erro(lambda: dimensionar(-250, **EX))
    assert erro(lambda: resistencia_por_parafuso(**EX, gamma=0.5))
    assert erro(lambda: resistencia_por_parafuso(
        **EX, planos_cisalhamento=1.5))
    assert erro(lambda: resistencia_por_parafuso(
        **EX, planos_cisalhamento=0))


def t11_alerta_unidade_d_em_cm():
    r = resistencia_por_parafuso(**{**EX, "d_mm": 1.9})  # cm no lugar de mm
    assert any("mm" in a for a in r["alertas"])


def t12_alerta_um_parafuso():
    r = dimensionar(10, **EX)
    assert r["n_parafusos"] == 1 and r["alertas"]


def t13_alerta_materiais_trocados():
    r = resistencia_por_parafuso(**{**EX, "fu_parafuso_MPa": 400,
                                    "fu_chapa_MPa": 825})
    assert any("fu" in a for a in r["alertas"])


def t14_aviso_presente():
    assert "responsável técnico" in dimensionar(250, **EX)["aviso"]


def t15_overflow_vira_valueerror():
    assert erro(lambda: dimensionar(250, 1e200, 825, 9.5, 400))

if __name__ == "__main__":
    testes = [(k, v) for k, v in sorted(globals().items())
              if re.fullmatch(r"t\d+_.*", k) and callable(v)]
    for nome, fn in testes:
        fn()
        print(f"OK {nome}")
    print(f"{len(testes)}/{len(testes)} testes passaram")
