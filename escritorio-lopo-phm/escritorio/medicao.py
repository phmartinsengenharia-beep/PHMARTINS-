"""Medição de obra por itens contratados × executados.

Regras declaradas: % executado por item; valor medido no período =
(executado acumulado − medido anterior) × preço; retenção % informada;
item executado acima do contratado é sinalizado, nunca pago calado;
medido anterior maior que executado é erro.
"""
from decimal import Decimal, ROUND_HALF_UP

AVISO = "Medição preliminar declarada; conferência em obra e aceite do responsável são obrigatórios."


def _d(v):
    return Decimal(str(v))


def _fmt(v):
    return str(v.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def medicao_obra(itens, retencao_pct=0):
    if not itens:
        raise ValueError("informe ao menos um item")
    ret = _d(retencao_pct)
    if ret < 0 or ret >= 100:
        raise ValueError("retenção entre 0 e 100")
    linhas, tot_periodo, tot_acum, tot_contrato = [], Decimal(0), Decimal(0), Decimal(0)
    for i in itens:
        nome = str(i.get("nome", "")).strip()
        if not nome:
            raise ValueError("item sem nome")
        qtd_c, qtd_e = _d(i.get("qtd_contratada", 0)), _d(i.get("qtd_executada_acumulada", 0))
        qtd_ant, preco = _d(i.get("qtd_medida_anterior", 0)), _d(i.get("preco_unit", 0))
        if qtd_c <= 0 or qtd_e < 0 or preco < 0:
            raise ValueError(f"{nome}: quantidades/preço inválidos")
        if qtd_ant > qtd_e:
            raise ValueError(f"{nome}: medido anterior maior que executado acumulado")
        periodo_qtd = qtd_e - qtd_ant
        valor_periodo, valor_acum = periodo_qtd * preco, qtd_e * preco
        tot_periodo += valor_periodo
        tot_acum += valor_acum
        tot_contrato += qtd_c * preco
        linhas.append({
            "item": nome, "pct_executado": _fmt(qtd_e / qtd_c * 100),
            "qtd_periodo": str(periodo_qtd),
            "valor_periodo": _fmt(valor_periodo),
            "valor_acumulado": _fmt(valor_acum),
            "acima_do_contratado": qtd_e > qtd_c,
        })
    retencao = tot_periodo * ret / 100
    return {"aviso": AVISO, "itens": linhas,
            "valor_contrato": _fmt(tot_contrato),
            "valor_acumulado": _fmt(tot_acum),
            "pct_fisico_financeiro": _fmt(tot_acum / tot_contrato * 100) if tot_contrato else "0.00",
            "valor_periodo_bruto": _fmt(tot_periodo),
            "retencao": _fmt(retencao),
            "valor_periodo_liquido": _fmt(tot_periodo - retencao),
            "saldo_contrato": _fmt(tot_contrato - tot_acum)}
