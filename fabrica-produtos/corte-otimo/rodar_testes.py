"""Testes sem pytest. Oraculo manual + forca bruta independente."""
import itertools
import random

from corte import planejar_cortes

total = 0


def ok(cond, nome):
    global total
    assert cond, f"FALHOU: {nome}"
    total += 1


def erro(fn, nome):
    global total
    try:
        fn()
    except ValueError:
        total += 1
        return
    raise AssertionError(f"FALHOU (sem ValueError): {nome}")


def pecas(*pares):
    return [{"nome": n, "comprimento_mm": c, "quantidade": q} for n, c, q in pares]


# Oraculo 1: 3000x2+2000x2+1000x2 em barra 6000 -> 2 barras perfeitas
r = planejar_cortes(6000, pecas(("A", 3000, 2), ("B", 2000, 2), ("C", 1000, 2)))
ok(r["total_barras"] == 2 and r["otimo"] is True, "oraculo1 barras")
ok(all(b["sobra_mm"] == 0 for b in r["barras"]), "oraculo1 sobra zero")
ok(r["aproveitamento_percentual"] == 100.0 and r["desperdicio_mm"] == 0,
   "oraculo1 aproveitamento")

# Oraculo 2: barra 100; 60,60,50,50,40,40 -> 3
r = planejar_cortes(100, pecas(("P60", 60, 2), ("P50", 50, 2), ("P40", 40, 2)))
ok(r["total_barras"] == 3, "oraculo2")

# Oraculo 3: kerf
r = planejar_cortes(6000, pecas(("A", 2997, 2)), kerf_mm=3)
ok(r["total_barras"] == 1 and r["barras"][0]["sobra_mm"] == 0, "kerf encaixa")
r = planejar_cortes(6000, pecas(("A", 3000, 2)), kerf_mm=3)
ok(r["total_barras"] == 2, "kerf estoura p/ 2 barras")

# Retalho: sobra 1500 com minimo 1000 -> aproveitavel, desperdicio 0
r = planejar_cortes(6000, pecas(("A", 4500, 1)), retalho_minimo_mm=1000)
ok(r["barras"][0]["retalho"] == "aproveitavel" and r["desperdicio_mm"] == 0,
   "retalho aproveitavel")
r = planejar_cortes(6000, pecas(("A", 4500, 1)), retalho_minimo_mm=2000)
ok(r["barras"][0]["retalho"] == "sucata" and r["desperdicio_mm"] == 1500,
   "retalho sucata")

# Vazio e validacao
r = planejar_cortes(6000, [])
ok(r["total_barras"] == 0 and r["otimo"] is True, "lista vazia")
erro(lambda: planejar_cortes(6000, pecas(("A", 6001, 1))), "peca maior que barra")
erro(lambda: planejar_cortes(6000, pecas(("A", 6000, 1)), kerf_mm=1),
     "peca+kerf maior que barra")
erro(lambda: planejar_cortes(6000, pecas(("A", 100, 0))), "quantidade zero")
erro(lambda: planejar_cortes(6000, pecas(("A", 100, True))), "quantidade bool")
erro(lambda: planejar_cortes(6000, pecas(("A", 100.5, 1))), "float rejeitado")
erro(lambda: planejar_cortes(0, []), "barra zero")
erro(lambda: planejar_cortes(6000, pecas(("", 100, 1))), "nome vazio")
erro(lambda: planejar_cortes(6000, [], kerf_mm=-1), "kerf negativo")

# Acima do limite exato: FFD declarado nao-otimo, mas plano valido
r = planejar_cortes(6000, pecas(("A", 1000, 41)))
ok(r["otimo"] is True and r["total_barras"] == 7,
   "41 pecas atingindo limite de volume -> otimo provado")
r = planejar_cortes(6000, pecas(("A", 4000, 41)))
ok(r["otimo"] is False and r["total_barras"] == 41,
   "41 pecas sem prova -> heuristica declarada")

# Oraculo 5: forca bruta independente (todas as atribuicoes) x exato
def forca_bruta(barra, comprimentos):
    for k in range(1, len(comprimentos) + 1):
        for atrib in itertools.product(range(k), repeat=len(comprimentos)):
            somas = [0] * k
            for comp, b in zip(comprimentos, atrib):
                somas[b] += comp
            if all(s <= barra for s in somas):
                return k
    return 0


rng = random.Random(42)
for caso in range(30):
    n = rng.randint(1, 8)
    comps = [rng.randint(10, 60) for _ in range(n)]
    r = planejar_cortes(100, [{"nome": f"P{i}", "comprimento_mm": c,
                               "quantidade": 1} for i, c in enumerate(comps)])
    assert r["total_barras"] == forca_bruta(100, comps), (comps, r)
    # integridade: toda peca aparece uma vez, nenhuma barra estoura
    assert sorted(c for b in r["barras"] for c in b["comprimentos_mm"]) == sorted(comps)
    assert all(sum(b["comprimentos_mm"]) + b["sobra_mm"] == 100
               for b in r["barras"])
total += 30

print(f"corte-otimo: {total}/{total} testes passaram")
