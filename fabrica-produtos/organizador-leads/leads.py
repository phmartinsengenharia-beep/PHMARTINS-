"""Organizador de Leads PHM v0 — triagem determinística pt-BR, sem IA externa.
Categorias: orcamento | suporte | humano | sem_info. Regras na SPEC.md."""
import re
import unicodedata

# Pedido explícito de pessoa vence tudo (SPEC regra 2).
HUMANO = [
    "falar direto", "falar com o engenheiro", "falar com um engenheiro",
    "falar com uma pessoa", "falar com alguem", "falar com humano",
    "responsavel tecnico", "contato do responsavel", "atendente humano",
    "nao com robo", "nao quero robo", "me liga", "ligar para mim",
    "o responsavel", "atendente", "me chama", "fala comigo",
]
# Negação explícita de humano: "não quero falar com uma pessoa" NÃO é
# pedido de humano. Não inclui "não quero robô" (isso é pedido de humano).
NEGACAO_HUMANO = [
    "nao quero falar com uma pessoa", "nao quero falar com humano",
    "nao quero falar com atendente", "nao quero falar com o engenheiro",
    "nao quero falar com um engenheiro", "nao quero falar com alguem",
    "nao me liga", "nao me ligue", "nao precisa ligar",
    "nao precisa ligar para mim", "nao precisa me ligar",
    "sem atendente", "sem humano",
    "prefiro mensagem", "prefiro por mensagem", "prefiro texto",
]
# Negação explícita de orçamento (SPEC regra 3).
NEGACAO_ORCAMENTO = [
    "nao e orcamento", "nao quero orcamento", "nao e um orcamento",
    "sem orcamento", "nao preciso de orcamento",
    "nao vou contratar", "nao quero contratar", "nao pretendo contratar",
]
# Negação explícita de suporte (simétrica): zera pontos de suporte.
NEGACAO_SUPORTE = [
    "nao e suporte", "nao e problema", "nao e duvida",
    "nao e reclamacao", "sem problema",
]
# Sinais com peso: pergunta de preço explícita vale mais que termo solto.
ORCAMENTO = {
    "quanto custa": 3, "quanto fica": 3, "qual o valor": 3, "qual o preco": 3,
    "orcamento": 2, "cotacao": 2, "proposta comercial": 2, "contratar": 2,
    "preco": 1, "valor": 1, "proposta": 1, "voces fazem": 1,
    "fazem": 1, "trabalham com": 1, "instalar": 1, "fabricacao": 1,
}
SUPORTE = {
    "vibrando": 2, "balancando": 2, "trinca": 2, "infiltracao": 2,
    "nao recebi": 2, "parou de funcionar": 2, "nao funciona": 2,
    "ferrugem": 1, "manutencao": 2, "duvida": 1, "norma": 1,
    "reclamar": 2, "reclamacao": 2, "verificar": 1, "problema": 1,
    "consertar": 1, "relatorio": 1, "garantia": 1, "atraso": 1,
    "vazamento": 2, "quebrou": 2, "vazou": 2, "vazando": 2,
    "cancelar": 2, "comprovante": 2, "pagamento": 1, "rachadura": 2,
    "treme": 2, "barulho": 1, "suporte": 2, "quebrado": 2, "defeito": 2,
    "goteira": 2, "conserto": 1, "reparo": 1,
}


def _normalizar(texto):
    sem_acento = unicodedata.normalize("NFKD", texto.lower())
    return "".join(c for c in sem_acento if not unicodedata.combining(c))


def _casados(texto_norm, termos):
    return [t for t in termos
            if re.search(rf"(?<![a-z0-9]){re.escape(t)}(?![a-z0-9])", texto_norm)]


def _sem_contidos(termos):
    """Evita dupla contagem: 'proposta comercial' já contém 'proposta'."""
    mantidos = []
    for t in sorted(termos, key=len, reverse=True):
        if not any(t in maior for maior in mantidos):
            mantidos.append(t)
    return mantidos


def classificar_detalhado(mensagem):
    if not isinstance(mensagem, str):
        raise TypeError(f"Mensagem deve ser texto: {type(mensagem).__name__}")
    m = _normalizar(mensagem).strip()
    if not m:
        return {"categoria": "sem_info", "motivos": ["mensagem vazia"],
                "pontuacao": {"orcamento": 0, "suporte": 0}}

    negacao_humano = _casados(m, NEGACAO_HUMANO)
    # Só cancela o termo negado ("não me liga" cancela "me liga");
    # outro pedido explícito na mesma mensagem continua valendo.
    humano = [h for h in _casados(m, HUMANO)
              if not any(h in neg for neg in negacao_humano)]
    if humano:
        return {"categoria": "humano", "motivos": humano,
                "pontuacao": {"orcamento": 0, "suporte": 0}}

    negacao = _casados(m, NEGACAO_ORCAMENTO)
    negacao_sup = _casados(m, NEGACAO_SUPORTE)
    sinais_orc = _sem_contidos(_casados(m, ORCAMENTO))
    sinais_sup = _sem_contidos(_casados(m, SUPORTE))
    pontos_orc = 0 if negacao else sum(ORCAMENTO[t] for t in sinais_orc)
    pontos_sup = 0 if negacao_sup else sum(SUPORTE[t] for t in sinais_sup)
    pontuacao = {"orcamento": pontos_orc, "suporte": pontos_sup}
    motivos = ([f"negacao_humano:{t}" for t in negacao_humano]
               + [f"negacao:{t}" for t in negacao]
               + [f"negacao_suporte:{t}" for t in negacao_sup]
               + [f"orcamento:{t}" for t in sinais_orc]
               + [f"suporte:{t}" for t in sinais_sup])

    if pontos_orc == 0 and pontos_sup == 0:
        categoria = "sem_info"
    elif pontos_orc >= pontos_sup:  # empate -> orcamento (SPEC regra 4)
        categoria = "orcamento"
    else:
        categoria = "suporte"
    return {"categoria": categoria, "motivos": motivos, "pontuacao": pontuacao}


def classificar(mensagem):
    return classificar_detalhado(mensagem)["categoria"]
