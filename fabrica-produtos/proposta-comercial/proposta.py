"""Gerador de Proposta Comercial PHM v0 — texto pronto p/ WhatsApp/e-mail.
Valores vêm da calculadora-orcamento v0.1 (importada, fonte única da conta).
Não inventa preço nem prazo: prazo só aparece se informado. Dados fictícios."""
import sys
import unicodedata
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path

_CALC_DIR = Path(__file__).resolve().parent.parent / "calculadora-orcamento"
if str(_CALC_DIR) not in sys.path:
    sys.path.insert(0, str(_CALC_DIR))
from calculadora import calcular  # noqa: E402

CANAIS = {"whatsapp", "email"}


def formatar_brl(valor):
    """Decimal/numero -> 'R$ 1.234.567,89' (pt-BR, 2 casas, half-up)."""
    if isinstance(valor, bool) or valor is None:
        raise ValueError(f"Valor monetário inválido: {valor!r}")
    try:
        bruto = Decimal(str(valor))
    except InvalidOperation:
        raise ValueError(f"Valor monetário inválido: {valor!r}")
    if not bruto.is_finite():
        raise ValueError(f"Valor monetário inválido: {valor!r}")
    try:
        d = bruto.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    except InvalidOperation:  # ex.: 1e30 estoura a precisão do contexto
        raise ValueError(f"Valor monetário fora da faixa: {valor!r}")
    sinal = "-" if d < 0 else ""
    inteiro, _, centavos = f"{abs(d):.2f}".partition(".")
    grupos = []
    while len(inteiro) > 3:
        grupos.append(inteiro[-3:])
        inteiro = inteiro[:-3]
    grupos.append(inteiro)
    return f"{sinal}R$ {'.'.join(reversed(grupos))},{centavos}"


def _formatar_quantidade(q):
    d = Decimal(str(q)).normalize()
    texto = format(d, "f")
    return texto.replace(".", ",")


def _formatar_preco_unitario(valor):
    """Preço unitário exato (mín. 2 casas): arredondar p/ 2 casas faria
    quantidade × preço exibido ≠ total do item (ex.: 100 × 10,005)."""
    d = Decimal(str(valor))
    if d == d.quantize(Decimal("0.01")):
        return formatar_brl(d)
    texto = format(d.normalize(), "f").replace(".", ",")
    inteiro, _, fracao = texto.partition(",")
    grupos = []
    sinal = ""
    if inteiro.startswith("-"):
        sinal, inteiro = "-", inteiro[1:]
    while len(inteiro) > 3:
        grupos.append(inteiro[-3:])
        inteiro = inteiro[:-3]
    grupos.append(inteiro)
    return f"{sinal}R$ {'.'.join(reversed(grupos))},{fracao}"


def _texto_limpo(valor, campo):
    """Texto de uma linha só: quebra de linha (inclusive separadores
    Unicode U+2028/U+2029 e controles) permitiria forjar linhas."""
    if not isinstance(valor, str) or not valor.strip() \
            or any(unicodedata.category(c) in ("Cc", "Cf", "Zl", "Zp")
                   for c in valor):
        raise ValueError(f"{campo} deve ser texto de uma linha, não vazio")
    return valor.strip()


def gerar_proposta(cliente, itens, validade_dias, bdi_percentual=0,
                   desconto_percentual=0, condicoes=None, prazo=None,
                   canal="whatsapp", remetente=None):
    cliente = _texto_limpo(cliente, "Cliente")
    if isinstance(validade_dias, bool) or not isinstance(validade_dias, int) \
            or validade_dias <= 0:
        raise ValueError("Validade deve ser inteiro de dias > 0")
    if isinstance(canal, str):
        canal = canal.strip().lower()
    if canal not in CANAIS:
        raise ValueError(f"Canal inválido: {canal!r} (use {sorted(CANAIS)})")
    # Materializar: iterável de uso único (gerador) seria consumido na
    # validação e a calculadora receberia lista vazia -> total R$ 0,00.
    if isinstance(itens, (str, bytes, dict)) or itens is None:
        raise ValueError("Itens devem ser lista de dicionários")
    try:
        itens = list(itens)
    except TypeError:
        raise ValueError("Itens devem ser lista de dicionários")
    if not itens:
        raise ValueError("Proposta sem itens: informe ao menos um item")
    itens_limpos = []
    for i in itens:
        if not isinstance(i, dict):
            raise ValueError("Item deve ser um dicionário")
        itens_limpos.append(
            {**i, "descricao": _texto_limpo(i.get("descricao"),
                                            "Descrição do item")})
    itens = itens_limpos
    if isinstance(condicoes, (str, bytes, dict)):
        raise ValueError("Condições devem ser lista de textos, não um texto só")
    condicoes = list(condicoes or [])
    condicoes = [_texto_limpo(c, "Condição") for c in condicoes]
    if prazo is not None:
        prazo = _texto_limpo(prazo, "Prazo")
    if remetente is not None:
        remetente = _texto_limpo(remetente, "Remetente")

    r = calcular(itens, bdi_percentual=bdi_percentual,
                 desconto_percentual=desconto_percentual)  # valida itens/valores
    negrito = (lambda t: f"*{t}*") if canal == "whatsapp" else (lambda t: t)

    linhas = [f"Olá, {cliente}!", "",
              "Segue nossa proposta comercial:", ""]
    for item in r["itens"]:
        linhas.append(
            f"• {item['descricao']}: {_formatar_quantidade(item['quantidade'])} "
            f"{item['unidade']} × {_formatar_preco_unitario(item['preco_unitario'])} = "
            f"{formatar_brl(item['total_item'])}")
    linhas += ["", f"Subtotal: {formatar_brl(r['subtotal'])}"]
    if r["bdi"] > 0:
        linhas.append(f"BDI ({_formatar_quantidade(bdi_percentual)}%): "
                      f"{formatar_brl(r['bdi'])}")
    if r["desconto"] > 0:
        linhas.append(f"Desconto ({_formatar_quantidade(desconto_percentual)}%): "
                      f"-{formatar_brl(r['desconto'])}")
    linhas += ["", negrito(f"Total: {formatar_brl(r['total'])}"), "",
               f"Validade desta proposta: {validade_dias} dias."]
    if condicoes:
        linhas += ["", "Condições:"]
        linhas += [f"• {c}" for c in condicoes]
    if prazo is not None:
        linhas += ["", f"Prazo: {prazo}"]
    linhas += ["", "Ficamos à disposição para qualquer esclarecimento.", "",
               "Atenciosamente."]
    if remetente is not None:
        linhas.append(remetente)
    return "\n".join(linhas)


if __name__ == "__main__":
    print(gerar_proposta(
        "Condomínio Exemplo (fictício)",
        [{"descricao": "Aço", "quantidade": 100, "unidade": "kg",
          "preco_unitario": "18.50"},
         {"descricao": "Perfil", "quantidade": 50, "unidade": "m",
          "preco_unitario": "42.00"}],
        validade_dias=15, bdi_percentual=15, desconto_percentual=5,
        condicoes=["Pagamento conforme combinado (exemplo fictício)"]))
