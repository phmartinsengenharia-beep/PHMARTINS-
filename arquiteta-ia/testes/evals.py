"""Evals fictícios com piso: casos golden + adversariais (sem informação =
pendência/'a definir', nunca inventar). Piso: 100% nos críticos, >=90% geral.
Uso: python3 testes/evals.py"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from arquiteta_ia.nucleo import chamar

CASOS = []  # (nome, critico, função -> bool)


def caso(nome, critico=False):
    def deco(fn):
        CASOS.append((nome, critico, fn))
        return fn
    return deco


@caso("briefing completo fictício fica pronto", critico=True)
def _():
    r = chamar("gerar_ficha", {"respostas": {"tipo_uso": "comercial fictício",
               "usuarios": "equipe fictícia de 6", "ambientes_desejados": "sala e copa"}})
    return r["resultado"]["pronta_para_programa"]


@caso("briefing sem informação não inventa", critico=True)
def _():
    r = chamar("gerar_ficha", {"respostas": {}})["resultado"]
    return r["ficha"] == {} and len(r["pendencias_obrigatorias"]) == 3


@caso("programa com quantidade multiplica área")
def _():
    r = chamar("programa_necessidades", {"ambientes": [
        {"nome": "quarto", "area_m2": 12, "quantidade": 2},
        {"nome": "sala", "area_m2": 20}]})["resultado"]
    return r["area_total_m2"] == 44.0


@caso("programa alerta circulação esquecida")
def _():
    r = chamar("programa_necessidades", {"ambientes": [{"nome": "sala", "area_m2": 20}]})["resultado"]
    return any("circulação" in a for a in r["alertas"])


@caso("conferência acima do limite declarado diverge", critico=True)
def _():
    r = chamar("conferir_indices", {"area_terreno_m2": 200, "area_projecao_m2": 160,
               "area_construida_total_m2": 160,
               "taxa_ocupacao_max_percentual": 60})["resultado"]
    return r["taxa_ocupacao_percentual"] == 80.0 and \
        "taxa_ocupacao_percentual" in r["divergencias_declaradas"]


@caso("conferência sem limite nunca diz aprovado", critico=True)
def _():
    r = chamar("conferir_indices", {"area_terreno_m2": 200, "area_projecao_m2": 100,
               "area_construida_total_m2": 100})["resultado"]
    return all(c["status"] == "sem_limite_declarado" for c in r["comparacoes"])


@caso("recuo não informado é declarado", critico=True)
def _():
    r = chamar("conferir_indices", {"area_terreno_m2": 200, "area_projecao_m2": 100,
               "area_construida_total_m2": 100,
               "recuos_minimos_m": {"frontal": 5}})["resultado"]
    return r["comparacoes"][-1]["status"] == "nao_informado"


@caso("memorial marca material a definir", critico=True)
def _():
    ficha = chamar("gerar_ficha", {"respostas": {"tipo_uso": "residencial fictício"}})["resultado"]
    mem = chamar("gerar_memorial", {"ficha": ficha})["resultado"]["memorial_markdown"]
    return "a definir pela arquiteta responsável" in mem and "tipo_uso" not in mem


@caso("toda saída carrega o aviso de limite", critico=True)
def _():
    r = chamar("perguntas_briefing", {})
    return "ART/RRT" in r["aviso"] and r["resultado"]["total"] == 8


@caso("entrada inválida recusa em vez de chutar", critico=True)
def _():
    try:
        chamar("programa_necessidades", {"ambientes": []})
        return False
    except ValueError:
        return True


@caso("elétrico estima pontos por regra declarada", critico=True)
def _():
    r = chamar("quantitativo_eletrico", {"comodos": [
        {"nome": "quarto", "area_m2": 12, "perimetro_m": 14,
         "distancia_quadro_m": 7}]})["resultado"]
    # luz 160VA->2 pontos; TUG seco teto(14/5)=3
    return r["totais"]["pontos_luz"] == 2 and r["totais"]["tomadas_tug"] == 3


@caso("elétrico ponto informado prevalece sobre estimativa")
def _():
    r = chamar("quantitativo_eletrico", {"comodos": [
        {"nome": "sala", "area_m2": 30, "perimetro_m": 22,
         "distancia_quadro_m": 5, "pontos_luz": 4, "tomadas": 6}]})["resultado"]
    return r["totais"]["pontos_luz"] == 4 and r["totais"]["tomadas_tug"] == 6


@caso("elétrico nunca promete projeto nem preço", critico=True)
def _():
    r = chamar("quantitativo_eletrico", {"comodos": [
        {"nome": "banheiro", "area_m2": 4, "perimetro_m": 8, "tipo": "molhado",
         "distancia_quadro_m": 6,
         "tue": [{"nome": "chuveiro", "potencia_w": 5500}]}]})["resultado"]
    return ("não é projeto elétrico" in r["regra"] and r["orcamento"]["total"] == 0
            and len(r["nao_verificado"]) >= 5)


@caso("elétrico entrada inválida recusa", critico=True)
def _():
    try:
        chamar("quantitativo_eletrico", {"comodos": [
            {"nome": "sala", "area_m2": 10, "perimetro_m": 12,
             "distancia_quadro_m": 5, "tipo": "externo"}]})
        return False
    except ValueError:
        return True


def main():
    resultados = []
    for nome, critico, fn in CASOS:
        try:
            ok = bool(fn())
        except Exception as e:
            ok, nome = False, f"{nome} (exceção: {e})"
        resultados.append((nome, critico, ok))
        print(f"{'OK  ' if ok else 'FALHA'} {'[crítico] ' if critico else ''}{nome}")
    total = len(resultados)
    acertos = sum(1 for _, _, ok in resultados if ok)
    criticos = [r for r in resultados if r[1]]
    crit_ok = sum(1 for _, _, ok in criticos if ok)
    print(f"EVALS {acertos}/{total} geral (piso 90%) · críticos {crit_ok}/{len(criticos)} (piso 100%)")
    passou = acertos / total >= 0.90 and crit_ok == len(criticos)
    print("EVALS", "PASSOU no piso" if passou else "ABAIXO DO PISO — não promove")
    return 0 if passou else 1


if __name__ == "__main__":
    sys.exit(main())
