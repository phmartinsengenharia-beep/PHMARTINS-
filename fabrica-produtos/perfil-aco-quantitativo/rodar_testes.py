"""Testes perfil/quantitativo v0 — asserts contra o oráculo do SPEC."""
import re
from perfil_aco import perfil, tabela, verificar, recomendar, quantitativo


def perto(a, b, tol=1e-6):
    return abs(a - b) <= tol * max(1.0, abs(b))


def erro(fn):
    try:
        fn()
    except ValueError:
        return True
    return False


def t01_tabela_consistente():
    for p in tabela():
        assert perto(p["massa_kg_m"], p["A_cm2"] * 0.785)
        assert perto(p["Wx_cm3"], 2 * p["Ix_cm4"] / p["d_cm"])
        # designação ~ massa (fictícia-mas-realista, tolerância 1 kg/m)
        assert abs(float(p["nome"].split("x")[1]) - p["massa_kg_m"]) < 1.0


def t02_oraculo_flexao_w410():
    r = verificar("W410x60", 8, 28, 20)
    assert r["M_kNm"] == 224
    assert perto(r["perfil"]["Wx_cm3"], 1064.04, 1e-4)
    assert perto(r["sigma_MPa"], 210.52, 1e-3)
    assert perto(r["sigma_admissivel_MPa"], 313.636, 1e-3)
    assert perto(r["utilizacao_flexao"], 0.6712, 1e-3)
    assert r["passa_flexao"]


def t03_oraculo_flecha_governa():
    r = verificar("W410x60", 8, 28, 20)
    assert perto(r["flecha_mm"], 24.691, 1e-3)
    assert r["passa_L_250"] and not r["passa_L_350"]


def t04_w360_tensao_passa_flecha_nao():
    r = verificar("W360x51", 8, 28, 20)
    assert r["passa_flexao"] and not r["passa_L_250"]
    assert perto(r["flecha_mm"], 37.825, 1e-3)


def t05_recomendar_l350():
    r = recomendar(8, 28, 20, limite_flecha=350)
    assert r["perfil"]["nome"] == "W460x74"
    assert perto(r["flecha_mm"], 15.968, 1e-3)


def t06_recomendar_l250_eh_mais_leve():
    r = recomendar(8, 28, 20, limite_flecha=250)
    assert r["perfil"]["nome"] == "W410x60"


def t07_recomendar_impossivel_none():
    assert recomendar(20, 200, 150, limite_flecha=350) is None


def t08_oraculo_quantitativo():
    q = quantitativo([("W460x74", 3, 8), ("W310x39", 9, 6)],
                     perda_percentual=10, area_piso_m2=96)
    assert perto(q["linhas"][0]["kg"], 1776.61, 1e-3)
    assert perto(q["linhas"][1]["kg"], 2106.78, 1e-3)
    assert perto(q["total_kg"], 3883.40, 1e-3)
    assert perto(q["total_com_perda_kg"], 4271.73, 1e-3)
    assert perto(q["kg_por_m2_com_perda"], 44.50, 1e-3)


def t09_quantitativo_sem_perda():
    q = quantitativo([("W310x39", 1, 10)], perda_percentual=0)
    assert perto(q["total_kg"], q["total_com_perda_kg"])
    assert "kg_por_m2_com_perda" not in q


def t10_perfil_desconhecido():
    assert erro(lambda: perfil("W999x999"))
    assert erro(lambda: verificar("IPE300", 8, 28, 20))


def t11_entradas_invalidas():
    for args in [(8, 0, 20), (8, 28, -1), (0, 28, 20), (True, 28, 20),
                 (8, float("nan"), 20)]:
        assert erro(lambda a=args: verificar("W410x60", *a))
    assert erro(lambda: verificar("W410x60", 8, 28, 20, gamma=0.9))
    assert erro(lambda: recomendar(8, 28, 20, limite_flecha=300))


def t12_quantitativo_invalido():
    assert erro(lambda: quantitativo([]))
    assert erro(lambda: quantitativo([("W310x39", 0, 6)]))
    assert erro(lambda: quantitativo([("W310x39", 2.5, 6)]))
    assert erro(lambda: quantitativo([("W310x39", 2, 0)]))
    assert erro(lambda: quantitativo([("W310x39", 2, 6)],
                                     perda_percentual=150))


def t13_alerta_ws_maior_que_wd():
    r = verificar("W410x60", 8, 20, 28)
    assert any("w_servico" in a for a in r["alertas"])


def t14_dobrar_vao_16_vezes_flecha():
    # delta ~ L^4: dobrar L multiplica flecha por 16 (mesma carga)
    r1 = verificar("W530x92", 4, 10, 10)
    r2 = verificar("W530x92", 8, 10, 10)
    assert perto(r2["flecha_mm"], 16 * r1["flecha_mm"])


def t15_aviso_presente():
    assert "responsável técnico" in verificar("W410x60", 8, 28, 20)["aviso"]


def t16_overflow_vira_valueerror():
    assert erro(lambda: verificar("W410x60", 1e200, 28, 20))

if __name__ == "__main__":
    testes = [(k, v) for k, v in sorted(globals().items())
              if re.fullmatch(r"t\d+_.*", k) and callable(v)]
    for nome, fn in testes:
        fn()
        print(f"OK {nome}")
    print(f"{len(testes)}/{len(testes)} testes passaram")
