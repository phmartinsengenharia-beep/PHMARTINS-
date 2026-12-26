"""Programa de necessidades: ambientes/áreas -> total e % de circulação.

Oráculo manual fictício (conferido no selftest):
sala 20 + quarto 12 + banheiro 4 + circulação 6 = 42 m²;
circulação = 6/42 = 14,2857% -> 14,3%.
"""


def programa_necessidades(ambientes):
    if not isinstance(ambientes, list) or not ambientes:
        raise ValueError("ambientes deve ser uma lista não vazia")
    detalhe, total, circulacao = [], 0.0, 0.0
    for a in ambientes:
        if not isinstance(a, dict):
            raise ValueError("cada ambiente deve ser {nome, area_m2, quantidade?, circulacao?}")
        extras = set(a) - {"nome", "area_m2", "quantidade", "circulacao"}
        if extras:
            raise ValueError(f"campos não aceitos em ambiente: {sorted(extras)}")
        nome = str(a.get("nome", "")).strip()
        if not nome:
            raise ValueError("ambiente sem nome")
        area = float(a["area_m2"]) if "area_m2" in a else None
        if area is None or area <= 0:
            raise ValueError(f"area_m2 de '{nome}' deve ser > 0")
        qtd = a.get("quantidade", 1)
        if int(qtd) != qtd or qtd < 1:
            raise ValueError(f"quantidade de '{nome}' deve ser inteiro >= 1")
        eh_circ = bool(a.get("circulacao", False))
        area_total = area * int(qtd)
        total += area_total
        if eh_circ:
            circulacao += area_total
        detalhe.append({"nome": nome, "area_m2": area, "quantidade": int(qtd),
                        "area_total_m2": round(area_total, 2), "circulacao": eh_circ})
    for d in detalhe:
        d["percentual_do_total"] = round(100.0 * d["area_total_m2"] / total, 1)
    pct_circ = round(100.0 * circulacao / total, 1)
    alertas = []
    if circulacao == 0:
        alertas.append("Nenhum ambiente marcado como circulação — conferir se foi esquecido.")
    if pct_circ > 30:
        alertas.append("Circulação acima de 30% do total — revisar o programa "
                       "(referência interna declarada, não é norma).")
    return {
        "ambientes": detalhe,
        "area_total_m2": round(total, 2),
        "area_sem_circulacao_m2": round(total - circulacao, 2),
        "area_circulacao_m2": round(circulacao, 2),
        "percentual_circulacao": pct_circ,
        "alertas": alertas,
    }
