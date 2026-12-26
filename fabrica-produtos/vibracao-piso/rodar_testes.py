"""Testes da Vibração de Piso v0 — sem pytest: python3 rodar_testes.py"""
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from vibracao import (E_GPa_para_Pa, I_cm4_para_m4,  # noqa: E402
                      frequencia_natural_hz, verificar)

n = 0


def ok(cond, nome):
    global n
    assert cond, f"FALHOU: {nome}"
    n += 1
    print(f"  ok {n}: {nome}")


def erro(fn, nome):
    try:
        fn()
    except ValueError:
        ok(True, nome)
    else:
        ok(False, nome + " (não levantou ValueError)")


# Oráculo 1 (conta manual na SPEC): EI=5e6, mL^4=312500, razão=16, f=2π
f1 = frequencia_natural_hz(200e9, 2.5e-5, 500, 5)
ok(abs(f1 - 2 * math.pi) < 1e-9, f"oráculo 1 f=2π≈6,283 Hz (obtido {f1:.4f})")
ok(verificar(200e9, 2.5e-5, 500, 5, "residencial_escritorio")["atende"],
   "6,283 Hz atende escritório (4 Hz)")
ok(verificar(200e9, 2.5e-5, 500, 5, "ritmica")["atende"],
   "6,283 Hz atende rítmica (6 Hz)")
ok(not verificar(200e9, 2.5e-5, 500, 5, "ritmica_repetitiva")["atende"],
   "6,283 Hz NÃO atende repetitiva (8 Hz)")

# Oráculo 2 (fictício ~7,34 Hz, espírito do lote 005: 7,32 < 8)
r2 = verificar(E_GPa_para_Pa(200), I_cm4_para_m4(8000), 305, 7,
               "academia_repetitiva")
ok(abs(r2["f_hz"] - 7.34) < 0.01, f"oráculo 2 f≈7,34 Hz (obtido {r2['f_hz']:.4f})")
ok(not r2["atende"] and r2["limite_hz"] == 8.0,
   "7,34 Hz NÃO atende academia repetitiva (8 Hz)")
ok(verificar(E_GPa_para_Pa(200), I_cm4_para_m4(8000), 305, 7,
             "ritmica")["atende"], "7,34 Hz atende rítmica (6 Hz)")
ok("Não substitui projeto" in r2["aviso"], "aviso explícito presente na saída")
ok(r2["faixa_atencao"], "7,34 vs 8 Hz está na faixa de atenção (±15%)")

# Oráculo 3: conversões de unidade
ok(I_cm4_para_m4(8000) == 8e-5, "8.000 cm4 = 8e-5 m4")
ok(E_GPa_para_Pa(200) == 200e9, "200 GPa = 200e9 Pa")

# Piso absoluto 3 Hz: viga muito flexível
r3 = verificar(200e9, 1e-6, 500, 10, "residencial_escritorio")
ok(r3["f_hz"] < 3 and r3["abaixo_piso_absoluto"] and not r3["atende"],
   f"f={r3['f_hz']:.2f} Hz abaixo do piso absoluto de 3 Hz")

# Oráculo 4: entradas inválidas
erro(lambda: verificar(0, 1e-5, 100, 5, "ritmica"), "E=0 -> erro")
erro(lambda: verificar(200e9, -1e-5, 100, 5, "ritmica"), "I negativo -> erro")
erro(lambda: verificar(200e9, 1e-5, 0, 5, "ritmica"), "m=0 -> erro")
erro(lambda: verificar(200e9, 1e-5, 100, -5, "ritmica"), "L negativo -> erro")
erro(lambda: verificar(200e9, 1e-5, 100, 5, "shopping"), "uso inválido -> erro")
erro(lambda: verificar(True, 1e-5, 100, 5, "ritmica"), "E booleano -> erro")

# Regressões da autocrítica
ok(verificar(200e9, 2.5e-5, 500, 5, " RÍTMICA ")["atende"],
   "uso com caixa/acento/espaço normalizado")
erro(lambda: verificar(1e308, 1e308, 1e-308, 1e-308, "ritmica"),
     "overflow (unidade errada) -> erro claro")

# Regressões da revisão independente (REVISAO-INDEPENDENTE-tera.md)
ok(verificar(200e9, 2.5e-5, 500, 5, "ritmica repetitiva")["atende"] is False,
   "uso com espaço normalizado")
ok(verificar(200e9, 2.5e-5, 500, 5, "residencial-escritorio")["atende"],
   "uso com hífen normalizado")
r_cm4 = verificar(200e9, 8000, 305, 7, "academia_repetitiva")
ok(r_cm4["alertas"] and any("cm4" in a for a in r_cm4["alertas"]),
   "I em cm4 sem converter gera alerta de unidade (não aprova em silêncio)")
ok(verificar(200e9, 2.5e-5, 500, 5, "ritmica")["alertas"] == [],
   "caso oráculo sem alertas falsos")
ok(abs(frequencia_natural_hz(1e308, 1e308, 1e308, 1)
       - 1.5707963267948966e154) / 1.5707963267948966e154 < 1e-12,
   "overflow intermediário com f finito calcula (domínio log)")
erro(lambda: frequencia_natural_hz(1e-300, 1e-300, 1e300, 1e10),
     "underflow p/ zero -> erro claro, não f=0")
erro(lambda: E_GPa_para_Pa(1e308), "helper E overflow -> erro, não inf")

print(f"VIBRACAO: {n}/{n} testes OK")
