"""Quantitativo elétrico preliminar próprio (Arquiteta IA).

Estimativa declarada inspirada em regras simplificadas tipo NBR 5410.
NÃO é projeto elétrico, não dimensiona queda de tensão, curto-circuito,
aterramento, DR/DPS nem eletrodutos. Responsabilidade técnica é do
profissional habilitado.

Regras declaradas v0:
- Iluminação: 100 VA até 6 m²; +60 VA por 4 m² inteiros excedentes;
  pontos = teto(VA/100). Interruptores e lâmpadas = pontos de luz.
- Tomadas de uso geral (TUG): ambiente seco 1 a cada 5 m de perímetro
  (fração conta), mínimo 1; ambiente molhado 1 a cada 3,5 m, mínimo 1.
  Potência declarada: 100 VA (seco) / 600 VA (molhado) por TUG.
- Tomadas de uso específico (TUE): só as informadas, circuito próprio.
- Circuitos: iluminação separada; TUG agrupadas por ambiente até
  3.000 VA declarados por circuito; TUE individual.
- Fio: comprimento por ponto = distância ao quadro informada × 1,10
  (folga declarada); 2 condutores na iluminação, 3 em TUG/TUE.
  Bitola preliminar declarada: iluminação 1,5 mm², TUG 2,5 mm²,
  TUE por corrente (tabela simplificada no código).
- Disjuntor: próximo valor comercial declarado acima da corrente.
- Orçamento: itens com preço 0 a cotar (formato da calculadora PHM).
"""
import math

DISJUNTORES = [10, 16, 20, 25, 32, 40, 50, 63]
BITOLA_TUE = [(15, 2.5), (21, 2.5), (28, 4.0), (36, 6.0), (50, 10.0), (63, 16.0)]


def _num(valor, campo, minimo=0.0, exclusivo=False):
    if isinstance(valor, bool) or not isinstance(valor, (int, float)):
        raise ValueError(f"{campo} deve ser número")
    if exclusivo and not valor > minimo:
        raise ValueError(f"{campo} deve ser maior que {minimo}")
    if not exclusivo and valor < minimo:
        raise ValueError(f"{campo} não pode ser negativo")
    return float(valor)


def _va_iluminacao(area):
    if area <= 6:
        return 100.0
    return 100.0 + 60.0 * math.floor((area - 6) / 4)


def _tug(perimetro, tipo):
    passo = 3.5 if tipo == "molhado" else 5.0
    return max(1, math.ceil(perimetro / passo))


def _disjuntor(corrente):
    for d in DISJUNTORES:
        if corrente <= d:
            return d
    return None


def _bitola_tue(corrente):
    for limite, bitola in BITOLA_TUE:
        if corrente <= limite:
            return bitola
    return None


def quantitativo_eletrico(comodos, tensao_v=220):
    """comodos: [{nome, area_m2, perimetro_m, tipo: seco|molhado,
    distancia_quadro_m, pontos_luz?, tomadas?,
    tue?: [{nome, potencia_w}]}]. Pontos informados prevalecem."""
    tensao = _num(tensao_v, "tensao_v", 0, exclusivo=True)
    if not isinstance(comodos, list) or not comodos:
        raise ValueError("comodos deve ser lista não vazia")
    detalhe, alertas = [], []
    tot_luz = tot_tug = tot_tue = 0
    va_luz = va_tug = 0.0
    fio = {}  # bitola -> metros

    def soma_fio(bitola, metros):
        fio[bitola] = round(fio.get(bitola, 0.0) + metros, 2)

    circuitos_tug = []  # lista de [va, [nomes]]
    tue_circuitos = []
    for c in comodos:
        if not isinstance(c, dict):
            raise ValueError("cada cômodo deve ser objeto")
        nome = c.get("nome")
        if not isinstance(nome, str) or not nome.strip():
            raise ValueError("cômodo sem nome")
        area = _num(c.get("area_m2"), f"{nome}.area_m2", 0, exclusivo=True)
        perim = _num(c.get("perimetro_m"), f"{nome}.perimetro_m", 0, exclusivo=True)
        dist = _num(c.get("distancia_quadro_m"), f"{nome}.distancia_quadro_m", 0, exclusivo=True)
        tipo = c.get("tipo", "seco")
        if tipo not in ("seco", "molhado"):
            raise ValueError(f"{nome}.tipo deve ser seco ou molhado")
        va = _va_iluminacao(area)
        pontos_luz = c.get("pontos_luz", math.ceil(va / 100))
        tomadas = c.get("tomadas", _tug(perim, tipo))
        for campo, v in (("pontos_luz", pontos_luz), ("tomadas", tomadas)):
            if isinstance(v, bool) or not isinstance(v, int) or v < 0:
                raise ValueError(f"{nome}.{campo} deve ser inteiro >= 0")
        va_tug_comodo = tomadas * (600.0 if tipo == "molhado" else 100.0)
        tot_luz += pontos_luz; tot_tug += tomadas
        va_luz += va; va_tug += va_tug_comodo
        soma_fio(1.5, pontos_luz * dist * 1.10 * 2)
        soma_fio(2.5, tomadas * dist * 1.10 * 3)
        # agrupamento TUG declarado até 3.000 VA
        if va_tug_comodo > 3000:
            alertas.append(f"{nome}: TUG {va_tug_comodo:.0f} VA acima do agrupamento declarado de 3.000 VA — dividir circuito no projeto")
            circuitos_tug.append([va_tug_comodo, [nome]])
        elif circuitos_tug and circuitos_tug[-1][0] + va_tug_comodo <= 3000:
            circuitos_tug[-1][0] += va_tug_comodo
            circuitos_tug[-1][1].append(nome)
        elif va_tug_comodo > 0:
            circuitos_tug.append([va_tug_comodo, [nome]])
        for t in c.get("tue", []):
            if not isinstance(t, dict) or not isinstance(t.get("nome"), str):
                raise ValueError(f"{nome}.tue deve ter nome e potencia_w")
            pot = _num(t.get("potencia_w"), f"{nome}.tue.potencia_w", 0, exclusivo=True)
            corrente = pot / tensao
            bitola = _bitola_tue(corrente)
            if bitola is None:
                alertas.append(f"TUE {t['nome']}: corrente {corrente:.1f} A acima da tabela declarada — projeto específico")
                bitola = 16.0
            soma_fio(bitola, dist * 1.10 * 3)
            tot_tue += 1
            tue_circuitos.append({"nome": f"TUE {t['nome']} ({nome})", "va": pot,
                                  "corrente_a": round(corrente, 2),
                                  "disjuntor_a": _disjuntor(corrente), "bitola_mm2": bitola})
        detalhe.append({"nome": nome, "tipo": tipo, "area_m2": area,
                        "va_iluminacao": va, "pontos_luz": pontos_luz,
                        "tomadas_tug": tomadas, "va_tug": va_tug_comodo})

    circuitos = [{"nome": "Iluminação", "va": va_luz,
                  "corrente_a": round(va_luz / tensao, 2),
                  "disjuntor_a": _disjuntor(va_luz / tensao), "bitola_mm2": 1.5}]
    for i, (va, nomes) in enumerate(circuitos_tug, 1):
        circuitos.append({"nome": f"TUG {i} ({', '.join(nomes)})", "va": va,
                          "corrente_a": round(va / tensao, 2),
                          "disjuntor_a": _disjuntor(va / tensao), "bitola_mm2": 2.5})
    circuitos += tue_circuitos
    for circ in circuitos:
        if circ["disjuntor_a"] is None:
            alertas.append(f"{circ['nome']}: corrente acima de 63 A na estimativa — dividir/reprojetar")

    material = [{"descricao": f"Fio {b:g} mm²", "quantidade": m, "unidade": "m",
                 "preco_unitario": 0} for b, m in sorted(fio.items())]
    material += [
        {"descricao": "Tomada (TUG+TUE)", "quantidade": tot_tug + tot_tue,
         "unidade": "un", "preco_unitario": 0},
        {"descricao": "Interruptor", "quantidade": tot_luz, "unidade": "un",
         "preco_unitario": 0},
        {"descricao": "Lâmpada/ponto de luz", "quantidade": tot_luz, "unidade": "un",
         "preco_unitario": 0},
        {"descricao": "Disjuntor", "quantidade": len(circuitos), "unidade": "un",
         "preco_unitario": 0},
    ]
    return {
        "tensao_v": tensao, "comodos": detalhe, "circuitos": circuitos,
        "totais": {"pontos_luz": tot_luz, "tomadas_tug": tot_tug,
                   "tomadas_tue": tot_tue, "va_iluminacao": va_luz,
                   "va_tug": va_tug, "fio_m_por_bitola": {str(b): m for b, m in sorted(fio.items())}},
        "lista_material": material,
        "orcamento": {"itens": material, "total": 0,
                      "nota": "preços zerados a cotar — ligar à calculadora PHM"},
        "alertas": alertas,
        "nao_verificado": ["queda de tensão", "curto-circuito", "aterramento",
                           "DR/DPS", "eletrodutos/caixas", "quadro de distribuição",
                           "demanda real e fator de potência"],
        "regra": "estimativa preliminar declarada tipo NBR 5410 simplificada — não é projeto elétrico",
    }
