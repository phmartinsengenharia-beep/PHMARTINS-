"""RDO digital PHM v0 — relatório diário de obra em markdown validado.

Código próprio, só stdlib, dados fictícios nos testes. Registro de obra;
não é laudo nem ART. Nada é inventado: opcional só aparece se informado.
"""
from datetime import date

CLIMAS = {"ensolarado", "nublado", "chuva", "chuva_forte", "sem_trabalho"}
OBRIGATORIOS = {"obra", "data", "clima", "equipe", "atividades",
                "ocorrencias", "responsavel"}
OPCIONAIS = {"equipamentos", "materiais_recebidos", "fotos", "observacoes"}


def _texto(valor):
    return isinstance(valor, str) and bool(valor.strip())


def _lista_textos(valor):
    return (isinstance(valor, list)
            and all(_texto(v) for v in valor))


def validar(entrada):
    """Devolve lista de erros (vazia = válido), todos de uma vez."""
    if not isinstance(entrada, dict):
        return ["entrada deve ser um dict"]
    erros = []
    for campo in sorted(set(entrada) - OBRIGATORIOS - OPCIONAIS):
        erros.append(f"campo desconhecido: {campo}")
    for campo in sorted(OBRIGATORIOS - set(entrada)):
        erros.append(f"campo obrigatorio ausente: {campo}")
    if "obra" in entrada and not _texto(entrada["obra"]):
        erros.append("obra deve ser texto nao vazio")
    if "responsavel" in entrada and not _texto(entrada["responsavel"]):
        erros.append("responsavel deve ser texto nao vazio")
    if "data" in entrada:
        try:
            date.fromisoformat(entrada["data"])
            if len(str(entrada["data"])) != 10:
                raise ValueError
        except (ValueError, TypeError):
            erros.append("data invalida (esperado AAAA-MM-DD real)")
    if "clima" in entrada:
        clima = entrada["clima"]
        if not isinstance(clima, dict) or set(clima) != {"manha", "tarde"}:
            erros.append("clima deve ser dict com manha e tarde")
        elif clima["manha"] not in CLIMAS or clima["tarde"] not in CLIMAS:
            erros.append(f"clima invalido (opcoes: {sorted(CLIMAS)})")
    if "equipe" in entrada:
        equipe = entrada["equipe"]
        if not isinstance(equipe, list) or not equipe:
            erros.append("equipe deve ser lista nao vazia")
        else:
            for item in equipe:
                if (not isinstance(item, dict)
                        or set(item) != {"funcao", "quantidade"}
                        or not _texto(item.get("funcao"))
                        or isinstance(item.get("quantidade"), bool)
                        or not isinstance(item.get("quantidade"), int)
                        or item["quantidade"] <= 0):
                    erros.append(f"item de equipe invalido: {item!r}")
    if "atividades" in entrada:
        if not _lista_textos(entrada["atividades"]) or not entrada["atividades"]:
            erros.append("atividades deve ser lista nao vazia de textos")
    if "ocorrencias" in entrada and not _lista_textos(entrada["ocorrencias"]):
        erros.append("ocorrencias deve ser lista de textos (pode ser vazia)")
    for campo in ("equipamentos", "materiais_recebidos", "fotos"):
        if campo in entrada and not _lista_textos(entrada[campo]):
            erros.append(f"{campo} deve ser lista de textos")
    if "observacoes" in entrada and not _texto(entrada["observacoes"]):
        erros.append("observacoes deve ser texto nao vazio")
    return erros


def _esc(texto):
    """Escapa texto do usuário p/ não quebrar/injetar estrutura markdown."""
    limpo = " ".join(str(texto).split())
    limpo = limpo.replace("|", "\\|").replace("`", "'")
    if limpo.startswith(("#", "-", ">")):
        limpo = "\\" + limpo
    return limpo


def gerar_rdo(entrada):
    erros = validar(entrada)
    if erros:
        raise ValueError("RDO invalido: " + "; ".join(erros))
    data = date.fromisoformat(entrada["data"])
    total = sum(i["quantidade"] for i in entrada["equipe"])
    linhas = [
        f"# RDO — {_esc(entrada['obra'])} — {data.strftime('%d/%m/%Y')}",
        "",
        f"- **Responsavel:** {_esc(entrada['responsavel'])}",
        f"- **Clima:** manha {entrada['clima']['manha']}, "
        f"tarde {entrada['clima']['tarde']}",
        f"- **Equipe total:** {total} pessoa(s)",
        "",
        "## Equipe",
        "",
        "| Funcao | Quantidade |",
        "|---|---|",
    ]
    linhas += [f"| {_esc(i['funcao'])} | {i['quantidade']} |"
               for i in entrada["equipe"]]
    linhas += ["", "## Atividades", ""]
    linhas += [f"{n}. {_esc(a)}" for n, a in enumerate(entrada["atividades"], 1)]
    linhas += ["", "## Ocorrencias", ""]
    if entrada["ocorrencias"]:
        linhas += [f"- {_esc(o)}" for o in entrada["ocorrencias"]]
    else:
        linhas.append("Sem ocorrencias registradas.")
    for campo, titulo in (("equipamentos", "Equipamentos"),
                          ("materiais_recebidos", "Materiais recebidos"),
                          ("fotos", "Fotos (arquivos)")):
        if entrada.get(campo):
            linhas += ["", f"## {titulo}", ""]
            linhas += [f"- {_esc(v)}" for v in entrada[campo]]
    if entrada.get("observacoes"):
        linhas += ["", "## Observacoes", "", _esc(entrada["observacoes"])]
    linhas += ["", "---", "RDO gerado pela Fabrica PHM v0 (registro; nao e laudo)."]
    return "\n".join(linhas) + "\n"
