"""Corte ótimo de perfis PHM v0 — bin packing 1D exato (código próprio).

Tudo em mm inteiros. Kerf: cada peça consome comprimento + kerf.
Exato até 24 peças (ou qualquer tamanho se a heurística atinge o
limite inferior de volume, provando o ótimo); senão heurística com
otimo=False declarado.
Só stdlib. Apoio de produção/cross-check, não substitui o responsável.
"""
LIMITE_EXATO = 24


def _inteiro(valor, campo):
    if isinstance(valor, bool) or not isinstance(valor, int):
        raise ValueError(f"{campo} deve ser inteiro (mm), recebido: {valor!r}")
    return valor


def _expandir(barra_mm, pecas, kerf_mm):
    if not isinstance(pecas, list):
        raise ValueError("pecas deve ser lista de dicts")
    expandidas = []  # (nome, comprimento_mm)
    for p in pecas:
        if not isinstance(p, dict):
            raise ValueError(f"peca invalida: {p!r}")
        nome = p.get("nome")
        if not isinstance(nome, str) or not nome.strip():
            raise ValueError("peca sem nome")
        comp = _inteiro(p.get("comprimento_mm"), "comprimento_mm")
        qtd = _inteiro(p.get("quantidade"), "quantidade")
        if comp <= 0:
            raise ValueError(f"comprimento_mm deve ser > 0: {nome}")
        if qtd <= 0:
            raise ValueError(f"quantidade deve ser > 0: {nome}")
        if comp + kerf_mm > barra_mm:
            raise ValueError(
                f"peca {nome} ({comp}mm + kerf {kerf_mm}) nao cabe na barra {barra_mm}mm")
        expandidas.extend([(nome.strip(), comp)] * qtd)
    return expandidas


def _ffd(barra_mm, pecas, kerf_mm):
    """First-Fit Decreasing: limite superior e fallback p/ listas grandes."""
    barras = []  # [restante, [(nome, comp)]]
    for nome, comp in sorted(pecas, key=lambda x: -x[1]):
        custo = comp + kerf_mm
        for barra in barras:
            if barra[0] >= custo:
                barra[0] -= custo
                barra[1].append((nome, comp))
                break
        else:
            barras.append([barra_mm - custo, [(nome, comp)]])
    return barras


def _bfd(barra_mm, pecas, kerf_mm):
    """Best-Fit Decreasing: incumbente forte p/ a busca exata."""
    barras = []
    for nome, comp in sorted(pecas, key=lambda x: -x[1]):
        custo = comp + kerf_mm
        candidatas = [b for b in barras if b[0] >= custo]
        if candidatas:
            barra = min(candidatas, key=lambda b: b[0])
            barra[0] -= custo
            barra[1].append((nome, comp))
        else:
            barras.append([barra_mm - custo, [(nome, comp)]])
    return barras


def _exato(barra_mm, pecas, kerf_mm):
    """Branch-and-bound: menor nº de barras, poda por simetria e volume."""
    ordenadas = sorted(pecas, key=lambda x: -x[1])
    incumbentes = [_ffd(barra_mm, ordenadas, kerf_mm),
                   _bfd(barra_mm, ordenadas, kerf_mm)]
    melhor = [min(incumbentes, key=len)]
    custo_total = sum(comp + kerf_mm for _, comp in ordenadas)
    limite_inferior = -(-custo_total // barra_mm)
    if len(melhor[0]) == limite_inferior:
        return melhor[0]  # otimo provado pelo volume, sem busca
    sufixo = [0] * (len(ordenadas) + 1)
    for i in range(len(ordenadas) - 1, -1, -1):
        sufixo[i] = sufixo[i + 1] + ordenadas[i][1] + kerf_mm
    restantes = []
    conteudo = []

    def buscar(i):
        if len(restantes) >= len(melhor[0]):
            return  # nao melhora o incumbente
        # poda por volume: mesmo enchendo as sobras, quantas barras faltam?
        falta = sufixo[i] - sum(restantes)
        extras = -(-falta // barra_mm) if falta > 0 else 0
        if len(restantes) + extras >= len(melhor[0]):
            return
        if i == len(ordenadas):
            melhor[0] = [[restantes[j], list(conteudo[j])]
                         for j in range(len(restantes))]
            return
        nome, comp = ordenadas[i]
        custo = comp + kerf_mm
        vistos = set()
        for j in range(len(restantes)):
            if restantes[j] >= custo and restantes[j] not in vistos:
                vistos.add(restantes[j])
                restantes[j] -= custo
                conteudo[j].append((nome, comp))
                buscar(i + 1)
                conteudo[j].pop()
                restantes[j] += custo
                if restantes[j] == barra_mm - custo:
                    break  # barra vazia equivalente: simetria
        restantes.append(barra_mm - custo)
        conteudo.append([(nome, comp)])
        buscar(i + 1)
        conteudo.pop()
        restantes.pop()

    buscar(0)
    return melhor[0]


def planejar_cortes(barra_mm, pecas, kerf_mm=0, retalho_minimo_mm=0):
    barra_mm = _inteiro(barra_mm, "barra_mm")
    kerf_mm = _inteiro(kerf_mm, "kerf_mm")
    retalho_minimo_mm = _inteiro(retalho_minimo_mm, "retalho_minimo_mm")
    if barra_mm <= 0:
        raise ValueError("barra_mm deve ser > 0")
    if kerf_mm < 0 or retalho_minimo_mm < 0:
        raise ValueError("kerf_mm e retalho_minimo_mm devem ser >= 0")
    expandidas = _expandir(barra_mm, pecas, kerf_mm)
    if not expandidas:
        return {"barras": [], "total_barras": 0, "desperdicio_mm": 0,
                "aproveitamento_percentual": 100.0, "otimo": True}
    if len(expandidas) <= LIMITE_EXATO:
        brutas, otimo = _exato(barra_mm, expandidas, kerf_mm), True
    else:
        brutas = min((_ffd(barra_mm, expandidas, kerf_mm),
                      _bfd(barra_mm, expandidas, kerf_mm)), key=len)
        custo_total = sum(c + kerf_mm for _, c in expandidas)
        otimo = len(brutas) == -(-custo_total // barra_mm)  # prova por volume
    barras, desperdicio = [], 0
    for restante, itens in brutas:
        aproveitavel = restante > 0 and restante >= retalho_minimo_mm
        if not aproveitavel:
            desperdicio += restante
        barras.append({
            "pecas": [nome for nome, _ in itens],
            "comprimentos_mm": [comp for _, comp in itens],
            "sobra_mm": restante,
            "retalho": "aproveitavel" if aproveitavel else "sucata",
        })
    util = sum(comp for _, comp in expandidas)
    total = barra_mm * len(barras)
    return {
        "barras": barras,
        "total_barras": len(barras),
        "desperdicio_mm": desperdicio,
        "aproveitamento_percentual": round(100.0 * util / total, 2),
        "otimo": otimo,
    }
