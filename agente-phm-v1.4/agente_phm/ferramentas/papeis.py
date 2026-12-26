"""Papéis-agente do escritório e fila de trabalho.

Diretor Paulo: "Precisamos de arquitetos e desenhistas e detalhistas e
revisores." Agente ocupa função, nunca cargo nem assinatura:
quem assina projeto é humano habilitado, com ART/RRT. Revisor é
sempre autor ≠ revisor. Nada aqui contrata gente nem publica vaga.
"""
AVISO = ("Papéis-agente de apoio declarados. Assinatura técnica é humana "
         "(ART/RRT); agente não aprova projeto nem libera fabricação.")

PAPEIS = {
    "arquiteto_assistente": {
        "funcao": "Briefing, programa de necessidades, estudo preliminar, memorial",
        "entrada": "Briefing do cliente + terreno/legislação informados",
        "saida": "Programa, estudo e memorial preliminar declarados",
        "ferramentas": ["briefing", "programa", "conferencia", "memorial",
                        "quantitativo_acabamentos", "quantitativo_eletrico"],
        "travas": ["Não aprova legislação sem fonte informada",
                   "Não assina RRT", "Não promete prazo/preço ao cliente"],
        "eval": {"piso": "críticos 100%", "casos": "briefing incompleto não inventa dado; "
                 "sem limite informado nunca diz 'aprovado'"},
    },
    "desenhista": {
        "funcao": "Organizar pranchas, listas de desenho, quantitativos a partir do modelo",
        "entrada": "Modelo Revit/arquivo informado + padrão do escritório",
        "saida": "Lista de pranchas/peças e quantitativo preliminar conferível",
        "ferramentas": ["quantitativo_acabamentos", "checklist_compatibilizacao"],
        "travas": ["Leitura primeiro em CAD/BIM; escrita só em cópia com trava",
                   "Não altera arquivo original", "Não libera prancha para obra"],
        "eval": {"piso": "críticos 100%", "casos": "quantitativo confere com oráculo; "
                 "original intacto (hash) após operação"},
    },
    "detalhista": {
        "funcao": "Detalhes construtivos preliminares e lista de fabricação preliminar",
        "entrada": "Geometria e perfis informados + padrão de detalhe",
        "saida": "Detalhe/lista preliminares com divergências declaradas",
        "ferramentas": ["lista_fabricacao", "corte_otimo", "ligacao_parafusada"],
        "travas": ["Nunca libera fabricação", "Divergência de layout é declarada, "
                   "nunca escondida", "Peça maior que barra é recusada"],
        "eval": {"piso": "críticos 100%", "casos": "defeitos conhecidos do Detalhador "
                 "(peça 13 m em barra 12 m etc.) são recusados"},
    },
    "revisor_independente": {
        "funcao": "Conferir cálculo, quantitativo e documento de outro autor",
        "entrada": "Entrega + oráculo/fonte para conferência",
        "saida": "Parecer: aprovado / aprovado com ressalvas / reprovado, com achados",
        "ferramentas": ["medicao_obra", "cronograma_fisico_financeiro",
                        "checklist_compatibilizacao"],
        "travas": ["Autor ≠ revisor, sem exceção", "Não corrige calado: aponta e devolve",
                   "Não aprova o que não conferiu"],
        "eval": {"piso": "críticos 100%", "casos": "defeito plantado é detectado; "
                 "revisão do próprio trabalho é recusada"},
    },
    "coordenador_fila": {
        "funcao": "Fila de trabalho, ata, medição, cronograma, HANDOFF",
        "entrada": "Ordens do diretor/titular + estado das frentes",
        "saida": "Fila priorizada, ata estruturada, retomada gravada",
        "ferramentas": ["ata_reuniao", "medicao_obra", "cronograma_fisico_financeiro"],
        "travas": ["Não envia nada a cliente sem ordem expressa e texto aprovado",
                   "Decisão sem responsável/prazo é sinalizada"],
        "eval": {"piso": "geral 90%, críticos 100%",
                 "casos": "transição de estado inválida é recusada"},
    },
}

ESTADOS = ["aguardando", "em_execucao", "em_revisao", "aprovado", "devolvido", "bloqueado"]
_TRANSICOES = {
    "aguardando": {"em_execucao", "bloqueado"},
    "em_execucao": {"em_revisao", "bloqueado"},
    "em_revisao": {"aprovado", "devolvido", "bloqueado"},
    "devolvido": {"em_execucao", "bloqueado"},
    "bloqueado": {"aguardando"},
    "aprovado": set(),
}


class FilaTrabalho:
    """Fila simples com trava autor≠revisor e assinatura humana."""

    def __init__(self):
        self.tarefas = {}

    def adicionar(self, tid, titulo, papel, autor):
        if papel not in PAPEIS:
            raise ValueError(f"papel desconhecido: {papel}")
        if tid in self.tarefas:
            raise ValueError(f"tarefa duplicada: {tid}")
        self.tarefas[tid] = {"titulo": titulo, "papel": papel, "autor": autor,
                             "estado": "aguardando", "revisor": None,
                             "assinatura_humana": None}
        return self.tarefas[tid]

    def mover(self, tid, novo_estado, revisor=None):
        t = self.tarefas[tid]
        if novo_estado not in _TRANSICOES[t["estado"]]:
            raise ValueError(f"transição inválida: {t['estado']} → {novo_estado}")
        if novo_estado in ("aprovado", "devolvido"):
            if not revisor:
                raise ValueError("aprovar/devolver exige revisor identificado")
            if revisor == t["autor"]:
                raise ValueError("autor ≠ revisor: revisão do próprio trabalho recusada")
            t["revisor"] = revisor
        t["estado"] = novo_estado
        return t

    def assinar(self, tid, humano, registro):
        """Assinatura técnica: só humano habilitado, com ART/RRT informado."""
        t = self.tarefas[tid]
        if t["estado"] != "aprovado":
            raise ValueError("só assina entrega aprovada em revisão independente")
        if not str(humano or "").strip() or not str(registro or "").strip():
            raise ValueError("assinatura exige humano e nº ART/RRT informados")
        t["assinatura_humana"] = {"humano": humano, "art_rrt": registro}
        return t

    def resumo(self):
        por_estado = {e: 0 for e in ESTADOS}
        for t in self.tarefas.values():
            por_estado[t["estado"]] += 1
        return {"aviso": AVISO, "total": len(self.tarefas), "por_estado": por_estado}

def consultar_papeis(papel=None):
    """Consulta somente-leitura dos papéis-agente (v1.4). A FilaTrabalho
    (classe com estado) NÃO é ferramenta do núcleo: estado de fila não é
    chamável stateless validado; exclusão declarada em FERRAMENTAS.md."""
    import copy
    if papel is None:
        return {"aviso": AVISO, "total": len(PAPEIS), "papeis": copy.deepcopy(PAPEIS)}
    if papel not in PAPEIS:
        raise ValueError(f"papel desconhecido: {papel}. Disponíveis: {sorted(PAPEIS)}")
    return {"aviso": AVISO, "total": 1, "papeis": {papel: copy.deepcopy(PAPEIS[papel])}}
