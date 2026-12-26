"""Briefing guiado: perguntas estruturadas -> ficha. O que falta vira pendência,
nunca é inventado."""
PERGUNTAS = [
    {"id": "tipo_uso", "pergunta": "Qual o tipo de uso? (ex.: residencial, comercial, misto)",
     "obrigatoria": True},
    {"id": "usuarios", "pergunta": "Quem vai usar e quantas pessoas? (ex.: família de 4)",
     "obrigatoria": True},
    {"id": "ambientes_desejados", "pergunta": "Quais ambientes são desejados?",
     "obrigatoria": True},
    {"id": "area_terreno_m2", "pergunta": "Qual a área do terreno em m², se conhecida?",
     "obrigatoria": False},
    {"id": "restricoes_conhecidas",
     "pergunta": "Restrições já conhecidas? (zoneamento, recuos, altura, condomínio)",
     "obrigatoria": False},
    {"id": "orcamento_faixa", "pergunta": "Faixa de orçamento pretendida, se houver?",
     "obrigatoria": False},
    {"id": "prazo", "pergunta": "Prazo desejado, se houver?", "obrigatoria": False},
    {"id": "referencias_e_necessidades",
     "pergunta": "Referências de estilo e necessidades especiais (acessibilidade, home office...)?",
     "obrigatoria": False},
]
_IDS = {p["id"] for p in PERGUNTAS}


def perguntas_briefing():
    return {"perguntas": [dict(p) for p in PERGUNTAS], "total": len(PERGUNTAS)}


def gerar_ficha(respostas):
    if not isinstance(respostas, dict):
        raise ValueError("respostas deve ser um dicionário {id_da_pergunta: resposta}")
    desconhecidas = sorted(set(respostas) - _IDS)
    if desconhecidas:
        raise ValueError(f"perguntas desconhecidas: {desconhecidas}. Válidas: {sorted(_IDS)}")
    limpas = {}
    for k, v in respostas.items():
        if v is None or (isinstance(v, str) and not v.strip()):
            continue
        if k == "area_terreno_m2":
            v = float(v)
            if v <= 0:
                raise ValueError("area_terreno_m2 deve ser > 0")
        limpas[k] = v
    pendencias = [p["id"] for p in PERGUNTAS
                  if p["obrigatoria"] and p["id"] not in limpas]
    nao_respondidas = [p["id"] for p in PERGUNTAS if p["id"] not in limpas]
    return {
        "ficha": limpas,
        "pendencias_obrigatorias": pendencias,
        "nao_respondidas": nao_respondidas,
        "completude_percentual": round(100.0 * len(limpas) / len(PERGUNTAS), 1),
        "pronta_para_programa": not pendencias,
        "nota": "Campo ausente é pendência declarada — não foi inventado nenhum dado.",
    }
