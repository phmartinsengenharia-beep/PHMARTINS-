"""Selftest rápido do pacote (caso fictício)."""
from . import (quantitativo_acabamentos, cronograma_fisico_financeiro,
               medicao_obra, ata_reuniao, checklist_compatibilizacao)
from .papeis import PAPEIS, FilaTrabalho


def main():
    r = quantitativo_acabamentos([{"nome": "Sala", "area_m2": 20,
                                   "perimetro_m": 18, "vaos_m2": 4}])
    assert r["totais"]["blocos"] == 580
    c = cronograma_fisico_financeiro([{"nome": "Obra", "valor": "1000",
                                       "distribuicao_pct": {1: 100}}])
    assert c["curva_mensal"][0]["pct_acumulado"] == "100.00"
    m = medicao_obra([{"nome": "Item", "qtd_contratada": 10,
                       "qtd_executada_acumulada": 5, "preco_unit": "100"}])
    assert m["valor_periodo_liquido"] == "500.00"
    a = ata_reuniao("Teste", "2026-12-26", ["A"], [], [])
    assert a["total_decisoes"] == 0
    k = checklist_compatibilizacao({})
    assert k["declarado_compatibilizado"] is False
    assert len(PAPEIS) == 5
    f = FilaTrabalho()
    f.adicionar("T", "x", "revisor_independente", autor="A")
    print("SELFTEST OK — escritório LOPO+PHM íntegro (dados fictícios)")


if __name__ == "__main__":
    main()
