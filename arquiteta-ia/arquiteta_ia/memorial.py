"""Memorial descritivo PRELIMINAR a partir da ficha. O que não foi informado
sai como 'a definir' — material, sistema e acabamento nunca são inventados."""
from . import AVISO


def gerar_memorial(ficha, programa=None, conferencia=None):
    if not isinstance(ficha, dict):
        raise ValueError("ficha deve ser o dicionário retornado por gerar_ficha")
    dados = ficha.get("ficha", ficha)
    pendencias = list(ficha.get("pendencias_obrigatorias", []))

    def campo(chave):
        v = dados.get(chave)
        return str(v) if v not in (None, "") else "a definir"

    linhas = [
        "# Memorial descritivo preliminar (rascunho de trabalho)",
        "",
        f"> {AVISO}",
        "",
        "## 1. Objeto",
        f"- Tipo de uso: {campo('tipo_uso')}",
        f"- Usuários: {campo('usuarios')}",
        f"- Ambientes desejados: {campo('ambientes_desejados')}",
        f"- Área do terreno informada: "
        + (f"{dados['area_terreno_m2']} m²" if dados.get("area_terreno_m2") else "a definir"),
        f"- Restrições conhecidas: {campo('restricoes_conhecidas')}",
        f"- Referências/necessidades: {campo('referencias_e_necessidades')}",
        "",
        "## 2. Programa de necessidades",
    ]
    if programa:
        for a in programa.get("ambientes", []):
            linhas.append(f"- {a['nome']}: {a['area_total_m2']} m² "
                          f"({a['percentual_do_total']}% do total)")
        linhas.append(f"- **Área total do programa: {programa['area_total_m2']} m²** "
                      f"(circulação {programa['percentual_circulacao']}%)")
    else:
        linhas.append("- a definir (programa ainda não calculado)")
    linhas += ["", "## 3. Índices conferidos (declarado)"]
    if conferencia:
        linhas.append(f"- Taxa de ocupação: {conferencia['taxa_ocupacao_percentual']}%")
        linhas.append(f"- Coeficiente de aproveitamento: "
                      f"{conferencia['coeficiente_aproveitamento']}")
        linhas.append(f"- {conferencia['resumo']}")
    else:
        linhas.append("- a definir (conferência ainda não feita)")
    linhas += [
        "",
        "## 4. Materiais, sistemas e acabamentos",
        "- a definir pela arquiteta responsável (nada foi presumido neste rascunho)",
        "",
        "## 5. Pendências do briefing",
    ]
    linhas += [f"- {p}" for p in pendencias] or ["- nenhuma pendência obrigatória"]
    linhas += ["", "## 6. Limites deste documento",
               "- Rascunho preliminar de apoio. Não é projeto, não é memorial para "
               "aprovação e não substitui a responsabilidade técnica da profissional."]
    return {"memorial_markdown": "\n".join(linhas) + "\n",
            "pendencias_obrigatorias": pendencias}
