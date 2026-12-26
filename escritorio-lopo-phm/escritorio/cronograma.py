"""Cronograma físico-financeiro simples por etapas.

Entrada: etapas com valor (Decimal via str) e meses de execução com
percentual físico por mês. Saída: curva mensal R$ e %, acumulado,
conferência de que cada etapa soma 100% (senão erro, nunca ajusta calado).
"""
from decimal import Decimal, ROUND_HALF_UP

AVISO = "Planejamento preliminar declarado; não é compromisso contratual."


def _d(v):
    return Decimal(str(v))


def _fmt(v):
    return str(v.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def cronograma_fisico_financeiro(etapas):
    if not etapas:
        raise ValueError("informe ao menos uma etapa")
    meses = {}
    total = Decimal("0")
    detalhe = []
    for e in etapas:
        nome = str(e.get("nome", "")).strip()
        if not nome:
            raise ValueError("etapa sem nome")
        valor = _d(e.get("valor", 0))
        if valor < 0:
            raise ValueError(f"{nome}: valor negativo")
        dist = e.get("distribuicao_pct") or {}
        if not dist:
            raise ValueError(f"{nome}: sem distribuição mensal")
        soma = sum(_d(p) for p in dist.values())
        if soma != Decimal("100"):
            raise ValueError(f"{nome}: distribuição soma {soma}%, deve somar 100%")
        total += valor
        for mes, pct in dist.items():
            m = int(mes)
            if m < 1:
                raise ValueError(f"{nome}: mês inválido")
            meses[m] = meses.get(m, Decimal("0")) + valor * _d(pct) / 100
        detalhe.append({"etapa": nome, "valor": _fmt(valor)})
    if total <= 0:
        raise ValueError("valor total deve ser positivo")
    curva, acum = [], Decimal("0")
    for m in sorted(meses):
        acum += meses[m]
        curva.append({"mes": m, "valor_mes": _fmt(meses[m]),
                      "pct_mes": _fmt(meses[m] / total * 100),
                      "acumulado": _fmt(acum),
                      "pct_acumulado": _fmt(acum / total * 100)})
    return {"aviso": AVISO, "valor_total": _fmt(total),
            "etapas": detalhe, "curva_mensal": curva,
            "duracao_meses": max(meses)}
