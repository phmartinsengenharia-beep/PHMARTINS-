"""Conferência DECLARADA de áreas/índices: compara números informados com
limites também informados. Não consulta lei, não aprova nada.

Oráculo manual fictício (selftest): terreno 300 m², projeção 150 m² ->
taxa de ocupação 50%; construída total 240 m² -> coeficiente 0,8;
recuo frontal informado 3,0 = mínimo 3,0 (dentro); lateral 1,5 < 2,0
(abaixo do mínimo informado) -> 1 divergência declarada.
"""


def _positivo(nome, v):
    v = float(v)
    if v <= 0:
        raise ValueError(f"{nome} deve ser > 0")
    return v


def conferir_indices(area_terreno_m2, area_projecao_m2, area_construida_total_m2,
                     taxa_ocupacao_max_percentual=None, coeficiente_max=None,
                     recuos_informados_m=None, recuos_minimos_m=None):
    terreno = _positivo("area_terreno_m2", area_terreno_m2)
    projecao = _positivo("area_projecao_m2", area_projecao_m2)
    construida = _positivo("area_construida_total_m2", area_construida_total_m2)
    if projecao > terreno:
        raise ValueError("area_projecao_m2 maior que o terreno: dado inconsistente")
    taxa = round(100.0 * projecao / terreno, 2)
    coeficiente = round(construida / terreno, 3)
    comparacoes = []

    def comparar(item, informado, limite, tipo):
        if limite is None:
            status = "sem_limite_declarado"
        elif tipo == "max":
            status = "dentro_do_limite_informado" if informado <= limite else "acima_do_limite_informado"
        else:
            status = "dentro_do_limite_informado" if informado >= limite else "abaixo_do_minimo_informado"
        comparacoes.append({"item": item, "informado": informado,
                            "limite_declarado": limite, "status": status})

    comparar("taxa_ocupacao_percentual", taxa,
             None if taxa_ocupacao_max_percentual is None else float(taxa_ocupacao_max_percentual), "max")
    comparar("coeficiente_aproveitamento", coeficiente,
             None if coeficiente_max is None else float(coeficiente_max), "max")
    informados = recuos_informados_m or {}
    minimos = recuos_minimos_m or {}
    if not isinstance(informados, dict) or not isinstance(minimos, dict):
        raise ValueError("recuos devem ser dicionários {nome: metros}")
    for nome in sorted(set(informados) | set(minimos)):
        if nome not in informados:
            comparacoes.append({"item": f"recuo_{nome}", "informado": None,
                                "limite_declarado": float(minimos[nome]),
                                "status": "nao_informado"})
        else:
            comparar(f"recuo_{nome}", float(informados[nome]),
                     None if nome not in minimos else float(minimos[nome]), "min")
    divergencias = [c["item"] for c in comparacoes
                    if c["status"] in ("acima_do_limite_informado", "abaixo_do_minimo_informado")]
    sem_limite = [c["item"] for c in comparacoes if c["status"] == "sem_limite_declarado"]
    return {
        "taxa_ocupacao_percentual": taxa,
        "coeficiente_aproveitamento": coeficiente,
        "comparacoes": comparacoes,
        "divergencias_declaradas": divergencias,
        "itens_sem_limite_declarado": sem_limite,
        "resumo": (f"Conferência declarada: {len(divergencias)} divergência(s) vs. limites "
                   f"informados; {len(sem_limite)} item(ns) sem limite declarado. "
                   "Isto não é aprovação nem dispensa a legislação local."),
    }
