"""Registro de ferramentas: validação de entrada + aviso em toda saída.
Mesmo padrão do Agente PHM v1.2 (núcleo próprio, zero dependência)."""
import inspect
from . import AVISO
from .briefing import perguntas_briefing, gerar_ficha
from .programa import programa_necessidades
from .conferencia import conferir_indices
from .memorial import gerar_memorial
from .eletrico import quantitativo_eletrico

FERRAMENTAS = {
    "perguntas_briefing": perguntas_briefing,
    "gerar_ficha": gerar_ficha,
    "programa_necessidades": programa_necessidades,
    "conferir_indices": conferir_indices,
    "gerar_memorial": gerar_memorial,
    "quantitativo_eletrico": quantitativo_eletrico,
}


def listar():
    return {nome: [p for p in inspect.signature(fn).parameters]
            for nome, fn in FERRAMENTAS.items()}


def chamar(nome, argumentos):
    if nome not in FERRAMENTAS:
        raise ValueError(f"Ferramenta desconhecida: {nome}. Disponíveis: {sorted(FERRAMENTAS)}")
    if not isinstance(argumentos, dict):
        raise ValueError("argumentos deve ser um objeto/dicionário")
    fn = FERRAMENTAS[nome]
    params = inspect.signature(fn).parameters
    extras = set(argumentos) - set(params)
    if extras:
        raise ValueError(f"Argumentos não aceitos em {nome}: {sorted(extras)}")
    faltando = [p for p, v in params.items()
                if v.default is inspect.Parameter.empty and p not in argumentos]
    if faltando:
        raise ValueError(f"Faltando em {nome}: {faltando}")
    return {"ferramenta": nome, "resultado": fn(**argumentos), "aviso": AVISO}
