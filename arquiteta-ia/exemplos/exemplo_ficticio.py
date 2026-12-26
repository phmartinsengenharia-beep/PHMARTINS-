"""Exemplo completo FICTÍCIO: briefing -> programa -> conferência -> memorial.
Uso: python3 exemplos/exemplo_ficticio.py"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from arquiteta_ia.nucleo import chamar

ficha = chamar("gerar_ficha", {"respostas": {
    "tipo_uso": "residencial fictício", "usuarios": "família fictícia de 4",
    "ambientes_desejados": "sala, quarto, banheiro", "area_terreno_m2": 300}})["resultado"]
programa = chamar("programa_necessidades", {"ambientes": [
    {"nome": "sala", "area_m2": 20}, {"nome": "quarto", "area_m2": 12},
    {"nome": "banheiro", "area_m2": 4},
    {"nome": "circulação", "area_m2": 6, "circulacao": True}]})["resultado"]
conferencia = chamar("conferir_indices", {
    "area_terreno_m2": 300, "area_projecao_m2": 150, "area_construida_total_m2": 240,
    "taxa_ocupacao_max_percentual": 60, "coeficiente_max": 1.0,
    "recuos_informados_m": {"frontal": 3.0, "lateral": 1.5},
    "recuos_minimos_m": {"frontal": 3.0, "lateral": 2.0}})["resultado"]
memorial = chamar("gerar_memorial", {"ficha": ficha, "programa": programa,
                                     "conferencia": conferencia})["resultado"]
print(memorial["memorial_markdown"])
