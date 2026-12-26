"""Escritório LOPO+PHM — módulos de automação para escritório enxuto.

Estimativas preliminares declaradas. Nunca projeto aprovado, laudo ou ART.
Dado de cliente/LOPO/Rachel fica fora deste pacote (produto vendável separado).
"""
from .acabamentos import quantitativo_acabamentos
from .cronograma import cronograma_fisico_financeiro
from .medicao import medicao_obra
from .ata import ata_reuniao
from .compatibilizacao import checklist_compatibilizacao

__all__ = [
    "quantitativo_acabamentos",
    "cronograma_fisico_financeiro",
    "medicao_obra",
    "ata_reuniao",
    "checklist_compatibilizacao",
]
