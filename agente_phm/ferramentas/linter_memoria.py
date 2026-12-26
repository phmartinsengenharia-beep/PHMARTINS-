"""Linter de memória/HANDOFF — Radar PHM lote 010 (reimplementação própria PHM).

Padrão adotado: memória portátil em markdown com validade declarada
(`until: AAAA-MM-DD`), HANDOFF enxuto (< 1.500 tokens estimados) e nenhum
segredo em arquivo. Este linter é offline, só lê o texto recebido e NUNCA
devolve o valor de uma credencial aparente (só código, linha e tipo).

Verificações:
1. Validade: `until:` ausente, malformado, vencido ou vencendo em <= 7 dias.
2. Credencial aparente: chave privada, atribuição senha/token/secret/api-key
   com valor real-looking, prefixos conhecidos (sk-, ghp_, AKIA, xox*-),
   Bearer/JWT e URL com senha embutida. Placeholders (<...>, ${...}, xxx,
   "exemplo", "ficticio") não são flagrados.
3. Tamanho: HANDOFF acima do limite de tokens estimados; memória acima do
   limite de linhas (padrão Radar: MEMORY.md <= 200 linhas).

Estimativa de tokens (declarada, conservadora): max(palavras*1,3, caracteres/4),
arredondada para cima. Não é contagem exata de nenhum tokenizador.

Uso pelo núcleo:
    chamar('linter_memoria', {'texto': conteudo, 'tipo': 'handoff'})
    chamar('linter_memoria', {'texto': conteudo, 'tipo': 'memoria',
                              'hoje': '2026-12-25'})
"""
import datetime
import math
import re

AVISO = ("Verificação preliminar de higiene de memória. Não é laudo, "
         "projeto aprovado nem ART; credencial real vai só no cofre.")

_TIPOS = ("memoria", "handoff", "geral")

_UNTIL = re.compile(r"^\s*(?:[-*]\s*)?until:\s*(\S+)\s*$", re.MULTILINE)

# Placeholders aceitos: não são segredo, são instrução de preenchimento.
_PLACEHOLDER = re.compile(
    r"^(<[^>]*>|\$\{[^}]*\}|\{\{[^}]*\}\}|x{3,}|\*{3,}|\.{3,}|"
    r".*(exemplo|fict[ií]ci|placeholder|redacted|seu[-_ ]|sua[-_ ]|"
    r"troque|substitu|preencher|nunca|cofre).*)$",
    re.IGNORECASE)

_PADROES_CREDENCIAL = [
    ("chave_privada", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("atribuicao_sensivel", re.compile(
        r"(?i)\b(senha|password|passwd|pwd|token|secret|segredo|"
        r"api[_-]?key|access[_-]?key|auth)\b\s*[:=]\s*['\"]?([^\s'\"]{8,})")),
    ("prefixo_conhecido", re.compile(
        r"\b(sk-[A-Za-z0-9_-]{16,}|ghp_[A-Za-z0-9]{20,}|"
        r"github_pat_[A-Za-z0-9_]{20,}|AKIA[0-9A-Z]{16}|"
        r"xox[baprs]-[A-Za-z0-9-]{10,})\b")),
    ("bearer", re.compile(r"(?i)\bBearer\s+([A-Za-z0-9._\-]{16,})")),
    ("jwt", re.compile(r"\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\."
                       r"[A-Za-z0-9_-]{5,}\b")),
    ("url_com_senha", re.compile(r"://[^\s/:@]+:([^\s/@]{4,})@")),
]


def _linha_de(texto, pos):
    return texto.count("\n", 0, pos) + 1


def estimar_tokens(texto):
    palavras = len(texto.split())
    return int(math.ceil(max(palavras * 1.3, len(texto) / 4.0)))


def verificar(texto, tipo="memoria", hoje=None, limite_tokens=1500,
              limite_linhas=200):
    if not isinstance(texto, str) or not texto.strip():
        raise ValueError("texto deve ser uma string não vazia")
    if tipo not in _TIPOS:
        raise ValueError(f"tipo deve ser um de {_TIPOS}; recebido: {tipo!r}")
    for nome, valor in (("limite_tokens", limite_tokens),
                        ("limite_linhas", limite_linhas)):
        if not isinstance(valor, int) or isinstance(valor, bool) or valor <= 0:
            raise ValueError(f"{nome} deve ser inteiro > 0")
    if hoje is None:
        data_hoje = datetime.date.today()
    else:
        try:
            data_hoje = datetime.date.fromisoformat(str(hoje))
        except ValueError:
            raise ValueError(f"hoje deve ser AAAA-MM-DD; recebido: {hoje!r}")

    achados = []

    def registrar(codigo, severidade, detalhe, linha=None):
        achados.append({"codigo": codigo, "severidade": severidade,
                        "linha": linha, "detalhe": detalhe})

    # --- 1. Validade (until:) ---
    ocorrencias = list(_UNTIL.finditer(texto))
    until_valido = None
    if not ocorrencias:
        sev = "aviso" if tipo == "geral" else "erro"
        registrar("UNTIL_AUSENTE", sev,
                  "Sem linha 'until: AAAA-MM-DD'; memória sem validade "
                  "declarada vira verdade eterna por acidente.")
    for m in ocorrencias:
        bruto = m.group(1).strip("`'\"")
        try:
            data = datetime.date.fromisoformat(bruto)
        except ValueError:
            registrar("UNTIL_INVALIDO", "erro",
                      f"until: '{bruto}' não é data AAAA-MM-DD válida.",
                      _linha_de(texto, m.start()))
            continue
        if until_valido is None or data < until_valido:
            until_valido = data  # vale a validade mais curta declarada
    if until_valido is not None:
        dias = (until_valido - data_hoje).days
        if dias < 0:
            registrar("UNTIL_VENCIDO", "erro",
                      f"until: {until_valido.isoformat()} venceu há "
                      f"{-dias} dia(s) (hoje={data_hoje.isoformat()}); "
                      "revisar ou aposentar antes de confiar.")
        elif dias <= 7:
            registrar("UNTIL_PROXIMO", "aviso",
                      f"until: {until_valido.isoformat()} vence em "
                      f"{dias} dia(s); agendar revisão.")

    # --- 2. Credencial aparente (valor nunca é devolvido) ---
    for nome_padrao, padrao in _PADROES_CREDENCIAL:
        for m in padrao.finditer(texto):
            valor = m.group(m.lastindex) if m.lastindex else m.group(0)
            if valor and _PLACEHOLDER.match(valor):
                continue
            registrar("CREDENCIAL_APARENTE", "erro",
                      f"Padrão '{nome_padrao}' com valor real-looking "
                      "(valor omitido). Tirar do arquivo, girar o segredo "
                      "se for real e guardar só no cofre.",
                      _linha_de(texto, m.start()))

    # --- 3. Tamanho ---
    tokens = estimar_tokens(texto)
    linhas = texto.count("\n") + (0 if texto.endswith("\n") else 1)
    if tipo == "handoff" and tokens >= limite_tokens:
        registrar("HANDOFF_GRANDE", "erro",
                  f"HANDOFF com ~{tokens} tokens estimados; padrão enxuto "
                  f"é < {limite_tokens}. Cortar para estado, decisões, "
                  "próximo passo e ponteiros — detalhe mora nos arquivos.")
    if tipo == "memoria" and linhas > limite_linhas:
        registrar("MEMORIA_GRANDE", "erro",
                  f"Memória com {linhas} linhas; teto é {limite_linhas}. "
                  "Mover detalhe para memory/<tema>.md com until: próprio.")

    erros = [a for a in achados if a["severidade"] == "erro"]
    return {
        "ok": not erros,
        "tipo": tipo,
        "hoje": data_hoje.isoformat(),
        "until": until_valido.isoformat() if until_valido else None,
        "metricas": {"caracteres": len(texto), "linhas": linhas,
                     "tokens_estimados": tokens,
                     "limite_tokens": limite_tokens,
                     "limite_linhas": limite_linhas},
        "achados": achados,
        "aviso": AVISO,
    }


if __name__ == "__main__":
    exemplo = "# HANDOFF fictício\nuntil: 2999-01-01\nEstado: exemplo.\n"
    print(verificar(exemplo, tipo="handoff", hoje="2026-12-25"))
