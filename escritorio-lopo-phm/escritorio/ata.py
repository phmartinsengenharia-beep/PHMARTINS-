"""Ata de reunião estruturada: decisões, responsáveis e prazos.

Regra declarada: decisão sem responsável ou sem prazo é sinalizada como
pendência de governança — ata não fecha 'redonda' escondendo furo.
Gera markdown pronto para revisão humana; nada é enviado automaticamente.
"""
AVISO = "Minuta gerada para revisão humana; nada enviado automaticamente."


def ata_reuniao(titulo, data, participantes, pauta, decisoes):
    titulo = str(titulo or "").strip()
    if not titulo or not str(data or "").strip():
        raise ValueError("título e data obrigatórios")
    if not participantes:
        raise ValueError("informe participantes")
    linhas = [f"# Ata — {titulo}", "", f"**Data:** {data}",
              f"**Participantes:** {', '.join(map(str, participantes))}", "",
              "## Pauta"]
    linhas += [f"- {p}" for p in (pauta or ["(sem pauta registrada)"])]
    linhas += ["", "## Decisões e ações", "",
               "| # | Decisão/ação | Responsável | Prazo | Situação |",
               "|---|---|---|---|---|"]
    pendencias = []
    for n, d in enumerate(decisoes or [], 1):
        texto = str(d.get("texto", "")).strip()
        if not texto:
            raise ValueError(f"decisão {n} sem texto")
        resp = str(d.get("responsavel", "")).strip()
        prazo = str(d.get("prazo", "")).strip()
        situacao = "OK" if resp and prazo else "PENDÊNCIA DE GOVERNANÇA"
        if situacao != "OK":
            pendencias.append(n)
        linhas.append(f"| {n} | {texto} | {resp or '—'} | {prazo or '—'} | {situacao} |")
    if not decisoes:
        linhas.append("| — | (nenhuma decisão registrada) | — | — | — |")
    linhas += ["", f"_{AVISO}_"]
    return {"aviso": AVISO, "markdown": "\n".join(linhas),
            "total_decisoes": len(decisoes or []),
            "pendencias_governanca": pendencias}
