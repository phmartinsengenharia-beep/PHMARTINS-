#!/usr/bin/env python3
"""Piloto de escada PHM - caso FICTICIO, preliminar, zero dependencias.

Calculo parametrico de modelo: espelho/piso (Blondel declarado), degraus,
patamar se preciso, angulo, longarina, guarda-corpo/corrimao, lista de corte
com aproveitamento em barra declarada (first-fit decreasing por perfil) e
orcamento zerado a cotar. NAO dimensiona estrutura e NAO libera fabricacao.
"""
import json, math, os

def calcular(ent):
    H = float(ent["altura_total_mm"]); vao = float(ent["vao_horizontal_disponivel_mm"])
    larg = float(ent["largura_mm"]); par = ent["parametros_declarados_modelo"]
    blondel = float(par["blondel_alvo_mm"])
    # busca n de espelhos: e=H/n dentro da faixa; p=Blondel-2e dentro da faixa;
    # minimiza |e - espelho_alvo| (desempate: menor n)
    melhor = None
    for n in range(2, 80):
        e = H / n; p = blondel - 2 * e
        if par["espelho_faixa_modelo_mm"][0] <= e <= par["espelho_faixa_modelo_mm"][1] \
           and par["piso_faixa_modelo_mm"][0] <= p <= par["piso_faixa_modelo_mm"][1]:
            score = abs(e - par["espelho_alvo_mm"])
            if melhor is None or score < melhor[0]:
                melhor = (score, n, e, p)
    if melhor is None:
        raise ValueError("sem solucao espelho/piso nas faixas declaradas do modelo")
    _, n, e, p = melhor
    # lance reto: pisos = n-1; projecao = (n-1)*p. Se nao cabe no vao: 2 lances + patamar.
    proj_reta = (n - 1) * p
    if proj_reta <= vao:
        lances = [n]; patamar_mm = 0.0
    else:
        n1 = math.ceil(n / 2); lances = [n1, n - n1]; patamar_mm = larg
    pisos_por_lance = [ni - 1 for ni in lances]
    n_degraus = sum(pisos_por_lance)
    projecao = n_degraus * p + patamar_mm
    angulo = math.degrees(math.atan2(e, p))
    # longarina por lance: diagonal bruta declarada sqrt(proj_lance^2 + altura_lance^2)
    longarinas = []
    for ni in lances:
        diag = math.hypot((ni - 1) * p, ni * e)
        longarinas.append({"espelhos": ni, "diagonal_bruta_mm": round(diag, 2),
                           "comprimento_corte_mm": math.ceil(diag) + par["margem_corte_longarina_mm"]})
    diag_total = sum(l["diagonal_bruta_mm"] for l in longarinas)
    corrimao_mm = math.ceil(diag_total + patamar_mm) + par["retorno_corrimao_mm"]
    intervalos = math.ceil(projecao / par["espacamento_max_montantes_mm"])
    montantes = intervalos + 1
    return {
        "caso": ent["caso"], "natureza": "FICTICIO/PRELIMINAR - NAO LIBERA FABRICACAO",
        "altura_total_mm": H, "vao_horizontal_disponivel_mm": vao, "largura_mm": larg,
        "uso_declarado": ent["uso_declarado"], "material_perfil_generico": ent["material_perfil_generico"],
        "blondel_declarado_mm": blondel, "n_espelhos": n, "espelho_mm": round(e, 2),
        "piso_mm": round(p, 2), "conferencia_blondel_mm": round(2 * e + p, 2),
        "n_degraus_pisos": n_degraus, "lances_espelhos": lances,
        "patamar_mm": patamar_mm, "patamar_necessario": patamar_mm > 0,
        "projecao_horizontal_mm": round(projecao, 2),
        "sobra_vao_mm": round(vao - projecao, 2),
        "cabe_no_vao": projecao <= vao,
        "angulo_graus": round(angulo, 2), "longarinas": longarinas,
        "guarda_corpo": {"altura_declarada_mm": par["altura_guarda_corpo_mm"],
            "montantes_qtd": montantes, "montante_comprimento_mm": par["altura_guarda_corpo_mm"],
            "corrimao_comprimento_mm": corrimao_mm, "corrimao_lados_qtd": 2,
            "barra_intermediaria_comprimento_mm": corrimao_mm, "barra_intermediaria_qtd": 1},
        "area_degraus_m2": round(n_degraus * (larg / 1000) * (p / 1000), 3),
        "parametros_declarados_modelo": par,
    }

def lista_corte(r):
    """Pecas com marca/comprimento/qtd. Linear = entra no corte em barra."""
    pecas = []
    for i, l in enumerate(r["longarinas"], 1):
        pecas.append({"marca": f"L{i}", "descricao": "longarina (perfil U generico)",
                      "perfil": "U generico", "comprimento_mm": l["comprimento_corte_mm"],
                      "quantidade": 2, "linear": True})
    if r["patamar_necessario"]:
        pecas.append({"marca": "V1", "descricao": "viga de patamar (perfil U generico)",
                      "perfil": "U generico", "comprimento_mm": int(r["patamar_mm"]),
                      "quantidade": 2, "linear": True})
        pecas.append({"marca": "CH-P", "descricao": "chapa de patamar (generica)",
                      "perfil": "chapa generica", "comprimento_mm": int(r["patamar_mm"]),
                      "largura_mm": int(r["largura_mm"]), "quantidade": 1, "linear": False})
    g = r["guarda_corpo"]
    pecas += [
        {"marca": "C1", "descricao": "corrimao inclinado (tubo generico, 2 lados)",
         "perfil": "tubo generico", "comprimento_mm": g["corrimao_comprimento_mm"],
         "quantidade": g["corrimao_lados_qtd"], "linear": True},
        {"marca": "I1", "descricao": "barra intermediaria guarda-corpo (tubo generico)",
         "perfil": "tubo generico", "comprimento_mm": g["barra_intermediaria_comprimento_mm"],
         "quantidade": g["barra_intermediaria_qtd"], "linear": True},
        {"marca": "M1", "descricao": "montante guarda-corpo (tubo generico)",
         "perfil": "tubo generico", "comprimento_mm": g["montante_comprimento_mm"],
         "quantidade": g["montantes_qtd"], "linear": True},
        {"marca": "S1", "descricao": "suporte de degrau (cantoneira generica, 2/degrau)",
         "perfil": "cantoneira generica", "comprimento_mm": int(r["piso_mm"]),
         "quantidade": 2 * r["n_degraus_pisos"], "linear": True},
        {"marca": "CH-D", "descricao": "degrau chapa generica (largura x piso)",
         "perfil": "chapa generica", "comprimento_mm": int(r["piso_mm"]),
         "largura_mm": int(r["largura_mm"]), "quantidade": r["n_degraus_pisos"], "linear": False},
    ]
    return pecas

def corte_otimo(pecas, barra_mm, kerf_mm):
    """First-fit decreasing POR PERFIL (perfis diferentes nao dividem barra)."""
    por_perfil = {}
    for pc in pecas:
        if pc["linear"]:
            por_perfil.setdefault(pc["perfil"], []).extend(
                [(pc["marca"], pc["comprimento_mm"])] * pc["quantidade"])
    resultado = {}
    for perfil, itens in sorted(por_perfil.items()):
        itens.sort(key=lambda x: -x[1]); barras = []
        for marca, comp in itens:
            if comp > barra_mm:
                raise ValueError(f"peca {marca} {comp}mm maior que barra declarada {barra_mm}mm")
            for b in barras:
                usado = sum(c for _, c in b) + kerf_mm * len(b)
                if usado + comp <= barra_mm:
                    b.append((marca, comp)); break
            else:
                barras.append([(marca, comp)])
        total_pecas = sum(c for _, c in itens)
        resultado[perfil] = {
            "barra_declarada_mm": barra_mm, "kerf_mm": kerf_mm, "n_barras": len(barras),
            "comprimento_total_pecas_mm": total_pecas,
            "aproveitamento_pct": round(100 * total_pecas / (len(barras) * barra_mm), 2),
            "barras": [{"barra": i + 1, "pecas": [f"{m}:{c}" for m, c in b],
                        "sobra_mm": barra_mm - (sum(c for _, c in b) + kerf_mm * max(0, len(b) - 1))}
                       for i, b in enumerate(barras)]}
    return resultado

def orcamento(r, pecas, corte):
    """Estrutura calculadora PHM: qtd/unidade/preco zerado a cotar, BDI/desconto declarados."""
    par = r["parametros_declarados_modelo"]
    barras = {k: v["n_barras"] for k, v in corte.items()}
    itens = [
        ("01", "Perfil U generico longarina (barra declarada 6000 mm)", barras.get("U generico", 0), "barra"),
        ("02", "Tubo generico guarda-corpo/corrimao (barra declarada 6000 mm)", barras.get("tubo generico", 0), "barra"),
        ("03", "Cantoneira generica suportes (barra declarada 6000 mm)", barras.get("cantoneira generica", 0), "barra"),
        ("04", "Chapa generica degraus", r["area_degraus_m2"], "m2"),
        ("05", "Consumiveis de solda/corte (a cotar)", 1, "vb"),
        ("06", "Pintura/acabamento (a cotar)", 1, "vb"),
        ("07", "Montagem/instalacao (a cotar)", 1, "vb"),
        ("08", "Transporte (a cotar)", 1, "vb"),
    ]
    linhas = [{"item": i, "descricao": d, "quantidade": q, "unidade": u,
               "preco_unitario_brl": 0.0, "subtotal_brl": 0.0, "status": "A COTAR"}
              for i, d, q, u in itens]
    subtotal = sum(l["subtotal_brl"] for l in linhas)
    bdi = par["bdi_percentual_declarado"]; desc = par["desconto_percentual_declarado"]
    total = subtotal * (1 + bdi / 100) * (1 - desc / 100)
    return {"natureza": "ORCAMENTO MODELO FICTICIO - precos zerados a cotar, nao e proposta",
            "itens": linhas, "subtotal_brl": round(subtotal, 2),
            "bdi_percentual_declarado": bdi, "desconto_percentual_declarado": desc,
            "total_brl": round(total, 2)}

def svg(r):
    """Croqui parametrico esquematico: corte (degraus) + planta (retangulo/patamar)."""
    e, p, larg = r["espelho_mm"], r["piso_mm"], r["largura_mm"]
    esc = 0.11; x0, y0 = 70, 430  # corte: origem inferior esquerda
    pts = [(x0, y0)]; x, y = 0.0, 0.0
    for li, ni in enumerate(r["lances_espelhos"]):
        for _ in range(ni - 1):
            y += e; pts.append((x0 + x * esc, y0 - y * esc))
            x += p; pts.append((x0 + x * esc, y0 - y * esc))
        y += e; pts.append((x0 + x * esc, y0 - y * esc))  # espelho p/ patamar ou piso superior
        if li < len(r["lances_espelhos"]) - 1:
            x += r["patamar_mm"]; pts.append((x0 + x * esc, y0 - y * esc))
    x += p; pts.append((x0 + x * esc, y0 - y * esc))  # piso superior esquematico
    poly = " ".join(f"{a:.1f},{b:.1f}" for a, b in pts)
    # corrimao esquematico paralelo, altura declarada
    h = r["guarda_corpo"]["altura_declarada_mm"] * esc
    cor = f"{x0:.1f},{y0-h:.1f} {x0 + r['projecao_horizontal_mm']*esc:.1f},{y0 - r['altura_total_mm']*esc - h:.1f}"
    pw, ph = r["projecao_horizontal_mm"] * esc, larg * esc
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="760" height="640" viewBox="0 0 760 640">
<rect width="760" height="640" fill="white"/>
<text x="30" y="34" font-family="sans-serif" font-size="19" font-weight="bold">PILOTO ESCADA PHM - CASO FICTICIO {r["caso"]}</text>
<text x="30" y="56" font-family="sans-serif" font-size="14" fill="#b00020">PRELIMINAR - NAO FABRICAR - SEM MEDIDA REAL - AGUARDANDO ASSINATURA</text>
<text x="30" y="86" font-family="sans-serif" font-size="14">CORTE esquematico: {r["n_espelhos"]} espelhos x {e:.0f} mm | {r["n_degraus_pisos"]} pisos x {p:.0f} mm | angulo {r["angulo_graus"]:.2f} graus | patamar: {"sim " + str(int(r["patamar_mm"])) + " mm" if r["patamar_necessario"] else "nao necessario neste modelo"}</text>
<polyline points="{poly}" fill="none" stroke="#111" stroke-width="3"/>
<polyline points="{cor}" fill="none" stroke="#1565c0" stroke-width="2.5"/>
<line x1="{x0-25}" y1="{y0}" x2="{x0-25}" y2="{y0 - r['altura_total_mm']*esc:.1f}" stroke="#555"/>
<text x="8" y="{y0 - r['altura_total_mm']*esc/2:.0f}" font-family="sans-serif" font-size="12" transform="rotate(-90 18 {y0 - r['altura_total_mm']*esc/2:.0f})">H ficticia {r['altura_total_mm']:.0f} mm</text>
<text x="{x0}" y="{y0+24}" font-family="sans-serif" font-size="12">projecao {r['projecao_horizontal_mm']:.0f} mm (vao ficticio {r['vao_horizontal_disponivel_mm']:.0f} mm, sobra {r['sobra_vao_mm']:.0f} mm) | guarda-corpo declarado {r['guarda_corpo']['altura_declarada_mm']} mm</text>
<text x="30" y="510" font-family="sans-serif" font-size="14">PLANTA esquematica: largura ficticia {larg:.0f} mm</text>
<rect x="{x0}" y="525" width="{pw:.1f}" height="{ph:.1f}" fill="none" stroke="#111" stroke-width="2.5"/>
<text x="{x0+8}" y="{525+ph/2:.0f}" font-family="sans-serif" font-size="12">{r['n_degraus_pisos']} degraus{(" + patamar") if r['patamar_necessario'] else ""} - sentido de subida --&gt;</text>
</svg>
'''

if __name__ == "__main__":
    base = os.path.dirname(os.path.abspath(__file__))
    ent = json.load(open(os.path.join(base, "entrada_ficticia.json"), encoding="utf-8"))
    r = calcular(ent); pecas = lista_corte(r)
    par = ent["parametros_declarados_modelo"]
    corte = corte_otimo(pecas, par["barra_comercial_declarada_mm"], par["kerf_corte_mm"])
    orc = orcamento(r, pecas, corte)
    out = os.path.join(base, "saidas"); os.makedirs(out, exist_ok=True)
    json.dump({"resultado": r, "lista_corte": pecas, "corte_otimo": corte, "orcamento": orc},
              open(os.path.join(out, "resultado.json"), "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    open(os.path.join(out, "croqui.svg"), "w", encoding="utf-8").write(svg(r))
    with open(os.path.join(out, "lista_corte.csv"), "w", encoding="utf-8") as f:
        f.write("marca;descricao;perfil;comprimento_mm;largura_mm;quantidade\n")
        for pc in pecas:
            f.write(f"{pc['marca']};{pc['descricao']};{pc['perfil']};{pc['comprimento_mm']};{pc.get('largura_mm','')};{pc['quantidade']}\n")
    with open(os.path.join(out, "orcamento.csv"), "w", encoding="utf-8") as f:
        f.write("item;descricao;quantidade;unidade;preco_unitario_brl;subtotal_brl;status\n")
        for l in orc["itens"]:
            f.write(f"{l['item']};{l['descricao']};{l['quantidade']};{l['unidade']};{l['preco_unitario_brl']:.2f};{l['subtotal_brl']:.2f};{l['status']}\n")
        f.write(f"TOTAL;;;;;{orc['total_brl']:.2f};A COTAR (BDI {orc['bdi_percentual_declarado']}% / desconto {orc['desconto_percentual_declarado']}% declarados)\n")
    print(json.dumps({"n_espelhos": r["n_espelhos"], "espelho_mm": r["espelho_mm"], "piso_mm": r["piso_mm"],
                      "n_degraus": r["n_degraus_pisos"], "projecao_mm": r["projecao_horizontal_mm"],
                      "angulo_graus": r["angulo_graus"], "patamar": r["patamar_necessario"],
                      "barras_total": sum(v["n_barras"] for v in corte.values()),
                      "orcamento_total_brl": orc["total_brl"]}, ensure_ascii=False))
