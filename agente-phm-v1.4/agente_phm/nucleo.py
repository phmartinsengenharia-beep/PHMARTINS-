"""Registro de ferramentas: validação de entrada + aviso em toda saída."""
import inspect, pathlib
from . import AVISO
from .ferramentas import (viga_mista_v1, pilar_aco, solda_filete, sapata_isolada,
                          vento_galpao, corte_otimo, orcamento, vibracao_piso,
                          portico_galpao, mezanino_r11, escada_metalica,
                          terca_cobertura, base_pilar, ligacao_chapa_extremidade,
                          laje_steel_deck, quantitativo_galpao,
                          contraventamento_x, trelica_plana, muro_arrimo,
                          reservatorio_metalico, plataforma_guarda_corpo, ponte_rolante,
                          piso_flutuante_academia, pdelta_vento_portico,
                          linter_memoria,
                          acabamentos, cronograma, medicao, ata,
                          compatibilizacao, papeis, esquadrias,
                          quadro_acabamentos)

FERRAMENTAS = {
    "viga_mista": viga_mista_v1.verificar,
    "pilar_aco": pilar_aco.verificar,
    "solda_filete": solda_filete.verificar,
    "sapata_isolada": sapata_isolada.dimensionar,
    "vento_galpao": vento_galpao.calcular,
    "corte_otimo": corte_otimo.cortar,
    "orcamento": orcamento.calcular,
    "vibracao_piso": vibracao_piso.verificar,
    # v1.1 — integradas da Fábrica PHM (engenharia), casos fictícios no selftest
    "portico_galpao": portico_galpao.caso_galpao_ficticio,
    "mezanino_r11": mezanino_r11.analisar_mezanino_ficticio,
    "escada_metalica": escada_metalica.verificar,
    "terca_cobertura": terca_cobertura.verificar,
    "base_pilar": base_pilar.verificar,
    "ligacao_chapa_extremidade": ligacao_chapa_extremidade.verificar,
    "laje_steel_deck": laje_steel_deck.verificar,
    "quantitativo_galpao": quantitativo_galpao.quantificar,
    # v1.1 — engenharia nova da Fábrica PHM
    "contraventamento_x": contraventamento_x.verificar,
    "trelica_plana": trelica_plana.verificar,
    "muro_arrimo": muro_arrimo.verificar,
    "reservatorio_metalico": reservatorio_metalico.verificar,
    "plataforma_guarda_corpo": plataforma_guarda_corpo.verificar,
    "ponte_rolante": ponte_rolante.verificar,
    # v1.2 — pendencias pre-ART Academia (triagem): piso flutuante e P-Delta
    "piso_flutuante_academia": piso_flutuante_academia.verificar,
    "pdelta_vento_portico": pdelta_vento_portico.verificar,
    # v1.3 — Radar lote 010: linter de memoria/HANDOFF (until:, credencial, tamanho)
    "linter_memoria": linter_memoria.verificar,
    # v1.4 — Escritório LOPO+PHM + Detalhador arquitetura (módulos copiados,
    # pacote independente; oráculos fictícios de origem no selftest)
    "quantitativo_acabamentos": acabamentos.quantitativo_acabamentos,
    "cronograma_fisico_financeiro": cronograma.cronograma_fisico_financeiro,
    "medicao_obra": medicao.medicao_obra,
    "ata_reuniao": ata.ata_reuniao,
    "checklist_compatibilizacao": compatibilizacao.checklist_compatibilizacao,
    "papeis_escritorio": papeis.consultar_papeis,
    "lista_esquadrias": esquadrias.lista_esquadrias,
    "quadro_acabamentos": quadro_acabamentos.quadro_acabamentos,
}

def listar():
    return {nome: [p for p in inspect.signature(fn).parameters] for nome, fn in FERRAMENTAS.items()}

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
    faltando = [p for p, v in params.items() if v.default is inspect.Parameter.empty and p not in argumentos]
    if faltando:
        raise ValueError(f"Faltando em {nome}: {faltando}")
    resultado = fn(**argumentos)
    return {"ferramenta": nome, "resultado": _serializar(resultado), "aviso": AVISO}

def _serializar(v):
    from decimal import Decimal
    if isinstance(v, Decimal): return str(v)
    if isinstance(v, dict): return {k: _serializar(x) for k, x in v.items()}
    if isinstance(v, (list, tuple)): return [_serializar(x) for x in v]
    return v

def carregar_regras(raiz=None):
    raiz = pathlib.Path(raiz or pathlib.Path(__file__).resolve().parent.parent)
    regras = {}
    for nome in ("AGENTS.md", "MEMORIA.md", "FERRAMENTAS.md", "EVALS.md", "PORTABILIDADE.md",
                    "HANDOFF-TEMPLATE.md", "HANDOFF-EXEMPLO.md", "ESTADO.md"):
        p = raiz / nome
        regras[nome] = p.read_text(encoding="utf-8") if p.exists() else None
    return regras
