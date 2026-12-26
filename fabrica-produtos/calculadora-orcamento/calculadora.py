"""Calculadora de Orçamento PHM v0.1 — determinística, auditável, sem IA na conta.
Ressalvas da revisão independente aplicadas: saída Decimal, validação de unidade/campos, erros claros."""
from decimal import Decimal, ROUND_HALF_UP, InvalidOperation

CENTAVO = Decimal("0.01")
UNIDADES = {"kg", "m", "m2", "un", "vb"}

def _d(v, campo):
    if isinstance(v, bool) or v is None:
        raise ValueError(f"{campo} inválido: {v!r}")
    try:
        d = Decimal(str(v))
    except (InvalidOperation, ValueError):
        raise ValueError(f"{campo} inválido: {v!r}")
    if not d.is_finite():
        raise ValueError(f"{campo} inválido: {v!r}")
    return d

def _r(v):
    return v.quantize(CENTAVO, rounding=ROUND_HALF_UP)

def calcular(itens, bdi_percentual=0, desconto_percentual=0):
    bdi_pct = _d(bdi_percentual, "BDI")
    desc_pct = _d(desconto_percentual, "Desconto")
    if not (0 <= bdi_pct <= 100):
        raise ValueError("BDI fora de 0–100%")
    if not (0 <= desc_pct <= 100):
        raise ValueError("Desconto fora de 0–100%")
    linhas, subtotal = [], Decimal("0")
    for i in itens:
        for campo in ("descricao", "quantidade", "unidade", "preco_unitario"):
            if campo not in i:
                raise ValueError(f"Item sem campo obrigatório: {campo}")
        if i["unidade"] not in UNIDADES:
            raise ValueError(f"Unidade inválida: {i['unidade']!r} (use {sorted(UNIDADES)})")
        q = _d(i["quantidade"], "Quantidade")
        p = _d(i["preco_unitario"], "Preço unitário")
        if q <= 0:
            raise ValueError(f"Quantidade deve ser > 0: {i['descricao']}")
        if p < 0:
            raise ValueError(f"Preço não pode ser negativo: {i['descricao']}")
        total_item = _r(q * p)  # arredondamento por item, registrado na SPEC
        subtotal += total_item
        linhas.append({**i, "total_item": total_item})
    bdi = _r(subtotal * bdi_pct / 100)
    base = subtotal + bdi
    desconto = _r(base * desc_pct / 100)
    return {"itens": linhas, "subtotal": _r(subtotal), "bdi": bdi,
            "desconto": desconto, "total": _r(base - desconto)}
