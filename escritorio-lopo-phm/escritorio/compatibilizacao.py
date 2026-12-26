"""Checklist de compatibilização arquitetura × estrutura × instalações.

Entrada: respostas por item (ok / nao / na). Saída: % conferido,
itens reprovados e não respondidos listados — checklist incompleto
nunca é declarado 'compatibilizado'.
"""
AVISO = "Checklist de apoio declarado; não substitui revisão dos projetistas responsáveis."

ITENS_PADRAO = [
    ("ARQ-01", "Eixos e modulação coincidem arquitetura × estrutura"),
    ("ARQ-02", "Pé-direito livre após vigas e forro conferido"),
    ("ARQ-03", "Vãos de porta/janela sem conflito com pilares"),
    ("EST-01", "Cargas de arquitetura (paredes, reservatório) na estrutura"),
    ("EST-02", "Furos e passagens em viga/laje previstos, sem corte posterior"),
    ("EST-03", "Escada e rampas: geometria × estrutura conferidas"),
    ("HID-01", "Prumadas hidráulicas sem atravessar viga/pilar"),
    ("HID-02", "Caimento e shafts compatíveis com laje"),
    ("ELE-01", "Quadro e prumadas elétricas posicionados sem conflito"),
    ("ELE-02", "Pontos elétricos × mobiliário/marcenaria conferidos"),
    ("ARQ-04", "Níveis de piso acabado × estrutura e soleiras"),
    ("ARQ-05", "Cobertura: caimento, calha e estrutura conferidos"),
]


def checklist_compatibilizacao(respostas, itens=None):
    itens = itens or ITENS_PADRAO
    respostas = respostas or {}
    validas = {"ok", "nao", "na"}
    reprovados, nao_respondidos, ok = [], [], 0
    for codigo, descricao in itens:
        r = str(respostas.get(codigo, "")).strip().lower()
        if r and r not in validas:
            raise ValueError(f"{codigo}: resposta inválida '{r}' (ok/nao/na)")
        if r == "ok":
            ok += 1
        elif r == "nao":
            reprovados.append({"codigo": codigo, "item": descricao})
        elif r == "":
            nao_respondidos.append({"codigo": codigo, "item": descricao})
    aplicaveis = len(itens) - sum(1 for c, _ in itens
                                   if str(respostas.get(c, "")).lower() == "na")
    pct = round(ok / aplicaveis * 100, 1) if aplicaveis else 0.0
    compatibilizado = not reprovados and not nao_respondidos and aplicaveis > 0
    return {"aviso": AVISO, "total_itens": len(itens),
            "aplicaveis": aplicaveis, "ok": ok, "pct_ok": pct,
            "reprovados": reprovados, "nao_respondidos": nao_respondidos,
            "declarado_compatibilizado": compatibilizado}
