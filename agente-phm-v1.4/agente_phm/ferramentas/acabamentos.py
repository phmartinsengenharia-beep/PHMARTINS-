"""Quantitativo preliminar de alvenaria, piso e pintura por cômodo.

Regras declaradas (estimativa, não projeto):
- Parede líquida = perímetro × pé-direito − vãos informados.
- Alvenaria: blocos por m² informado (padrão declarado 12,5 blocos/m²
  para bloco 39×19 com junta — confirmar bloco real do fornecedor).
- Argamassa de assentamento e reboco: consumo declarado por m².
- Piso: área + perda declarada (padrão 10%); rodapé = perímetro − vãos de porta.
- Pintura: parede líquida + teto (se informado), demãos informadas,
  rendimento declarado em m²/L/demão (padrão 10); latas de 18 L e galões 3,6 L.
Orçamento zerado a cotar no formato da calculadora PHM.
"""
import math

AVISO = ("Estimativa preliminar declarada para quantitativo/orçamento. "
         "Não é projeto, não substitui levantamento em obra nem ART.")


def _positivo(nome, valor):
    if not isinstance(valor, (int, float)) or isinstance(valor, bool) or valor <= 0:
        raise ValueError(f"{nome} deve ser número positivo")
    return float(valor)


def quantitativo_acabamentos(comodos, perda_piso_pct=10.0, blocos_por_m2=12.5,
                            argamassa_assentamento_kg_m2=8.0,
                            reboco_kg_m2=20.0, rendimento_tinta_m2_l=10.0):
    if not comodos:
        raise ValueError("informe ao menos um cômodo")
    if not (0 <= perda_piso_pct < 100):
        raise ValueError("perda_piso_pct entre 0 e 100")
    linhas, tot = [], dict(parede_liquida_m2=0.0, piso_m2=0.0, piso_compra_m2=0.0,
                           rodape_m=0.0, blocos=0, pintura_m2=0.0)
    for c in comodos:
        nome = str(c.get("nome", "")).strip()
        if not nome:
            raise ValueError("cômodo sem nome")
        area = _positivo("area_m2", c.get("area_m2"))
        perim = _positivo("perimetro_m", c.get("perimetro_m"))
        pe = _positivo("pe_direito_m", c.get("pe_direito_m", 2.8))
        vaos = float(c.get("vaos_m2", 0.0))
        portas_m = float(c.get("largura_portas_m", 0.0))
        if vaos < 0 or portas_m < 0 or vaos >= perim * pe:
            raise ValueError(f"{nome}: vãos inválidos")
        parede = perim * pe - vaos
        teto = area if c.get("pintar_teto", True) else 0.0
        pintura = parede + teto
        demaos = int(c.get("demaos", 2))
        if demaos < 1:
            raise ValueError(f"{nome}: demãos >= 1")
        linhas.append({
            "comodo": nome, "parede_liquida_m2": round(parede, 2),
            "piso_m2": round(area, 2),
            "piso_compra_m2": round(area * (1 + perda_piso_pct / 100), 2),
            "rodape_m": round(max(perim - portas_m, 0.0), 2),
            "blocos": math.ceil(parede * blocos_por_m2),
            "pintura_m2": round(pintura, 2), "demaos": demaos,
            "tinta_l": round(pintura * demaos / rendimento_tinta_m2_l, 2),
        })
        tot["parede_liquida_m2"] += parede
        tot["piso_m2"] += area
        tot["piso_compra_m2"] += area * (1 + perda_piso_pct / 100)
        tot["rodape_m"] += max(perim - portas_m, 0.0)
        tot["blocos"] += math.ceil(parede * blocos_por_m2)
        tot["pintura_m2"] += pintura
    tinta_l = sum(l["tinta_l"] for l in linhas)
    latas = int(tinta_l // 18)
    resto = tinta_l - latas * 18
    galoes = math.ceil(resto / 3.6) if resto > 0 else 0
    materiais = [
        {"item": "Bloco de alvenaria (un)", "quantidade": tot["blocos"], "preco_unit": 0},
        {"item": "Argamassa assentamento (kg)",
         "quantidade": round(tot["parede_liquida_m2"] * argamassa_assentamento_kg_m2, 1), "preco_unit": 0},
        {"item": "Reboco/argamassa revestimento (kg)",
         "quantidade": round(tot["parede_liquida_m2"] * reboco_kg_m2, 1), "preco_unit": 0},
        {"item": "Piso com perda (m²)", "quantidade": round(tot["piso_compra_m2"], 2), "preco_unit": 0},
        {"item": "Rodapé (m)", "quantidade": round(tot["rodape_m"], 2), "preco_unit": 0},
        {"item": "Tinta lata 18 L (un)", "quantidade": latas, "preco_unit": 0},
        {"item": "Tinta galão 3,6 L (un)", "quantidade": galoes, "preco_unit": 0},
    ]
    return {"aviso": AVISO, "comodos": linhas,
            "totais": {k: (round(v, 2) if isinstance(v, float) else v) for k, v in tot.items()},
            "tinta_total_l": round(tinta_l, 2),
            "materiais_orcamento_zerado": materiais}
