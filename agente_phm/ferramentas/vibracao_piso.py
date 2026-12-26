"""Verificador de Vibração de Piso PHM v0 — análise/cross-check simplificado.
f = (pi/2)*sqrt(E*I/(m*L^4)) para viga biapoiada. Limites: NBR 8800:2008,
avaliação simplificada (Anexo L), conforme SPEC.md.
NÃO substitui projeto, análise dinâmica completa nem o responsável técnico."""
import math
import re
import unicodedata

AVISO = ("AVISO: análise/cross-check simplificado (viga biapoiada isolada). "
         "Não substitui projeto, análise dinâmica completa nem o responsável "
         "técnico. Não é laudo nem aprovação de obra.")

LIMITES_HZ = {
    "residencial_escritorio": 4.0,   # caminhada regular
    "ritmica": 6.0,                  # academia/salão/ginásio
    "ritmica_repetitiva": 8.0,       # ex.: ginástica aeróbica
    "academia_repetitiva": 8.0,      # alias explícito do critério do lote 005
}
PISO_ABSOLUTO_HZ = 3.0               # em nenhum caso f < 3 Hz (NBR 8800:2008)
FAIXA_ATENCAO = 0.15                 # |margem| <= 15% -> exige análise dinâmica


def _resultado_finito(valor, campo):
    if not math.isfinite(valor):
        raise ValueError(f"{campo} fora da faixa calculável: {valor!r}")
    return valor


def I_cm4_para_m4(I_cm4):
    return _resultado_finito(_positivo(I_cm4, "I_cm4") * 1e-8, "I_m4")


def E_GPa_para_Pa(E_GPa):
    return _resultado_finito(_positivo(E_GPa, "E_GPa") * 1e9, "E_Pa")


def _positivo(v, campo):
    if isinstance(v, bool) or v is None:
        raise ValueError(f"{campo} inválido: {v!r}")
    try:
        x = float(v)
    except (TypeError, ValueError):
        raise ValueError(f"{campo} inválido: {v!r}")
    if not math.isfinite(x) or x <= 0:
        raise ValueError(f"{campo} deve ser número finito > 0: {v!r}")
    return x


def frequencia_natural_hz(E_Pa, I_m4, m_kg_m, L_m):
    E = _positivo(E_Pa, "E_Pa")
    I = _positivo(I_m4, "I_m4")
    m = _positivo(m_kg_m, "m_kg_m")
    L = _positivo(L_m, "L_m")
    # Domínio log: E*I ou m*L^4 podem estourar/underflow mesmo com f finito.
    try:
        f = (math.pi / 2) * math.exp(
            0.5 * (math.log(E) + math.log(I) - math.log(m) - 4 * math.log(L)))
    except OverflowError:
        f = math.inf
    if not math.isfinite(f) or f <= 0:
        raise ValueError("Resultado fora da faixa calculável — confira as "
                         "unidades (E em Pa, I em m4, m em kg/m, L em m)")
    return f


def _alertas_plausibilidade(E, I, m, L, f):
    """Heurística de triagem contra erro de unidade (o erro perigoso é o
    que aprova: I em cm4 sem converter infla f por 10^4). Não reprova
    nem aprova: só manda conferir. Faixas largas de propósito."""
    alertas = []
    if not (1e9 <= E <= 5e11):
        alertas.append("E fora da faixa típica de materiais estruturais "
                       "(1 a 500 GPa) — confira se E está em Pa")
    if not (1e-7 <= I <= 1e-1):
        alertas.append("I fora da faixa típica de perfis/vigas "
                       "(1e-7 a 1e-1 m4) — confira se I está em m4, "
                       "não em cm4 (use I_cm4_para_m4)")
    if not (5 <= m <= 20000):
        alertas.append("m fora da faixa típica (5 a 20000 kg/m) — confira")
    if not (0.5 <= L <= 100):
        alertas.append("L fora da faixa típica de vão (0,5 a 100 m) — "
                       "confira se L está em metros, não em cm")
    if f > 50:
        alertas.append(f"f={f:.1f} Hz é implausível para piso — "
                       "provável erro de unidade; NÃO usar o 'atende'")
    return alertas


def verificar(E_Pa, I_m4, m_kg_m, L_m, uso):
    if isinstance(uso, str):
        sem_acento = unicodedata.normalize("NFKD", uso.strip().lower())
        uso = "".join(c for c in sem_acento
                      if not unicodedata.combining(c))
        uso = re.sub(r"[\s\-]+", "_", uso)
    if uso not in LIMITES_HZ:
        raise ValueError(f"Uso inválido: {uso!r} (use {sorted(LIMITES_HZ)})")
    f = frequencia_natural_hz(E_Pa, I_m4, m_kg_m, L_m)
    alertas = _alertas_plausibilidade(_positivo(E_Pa, "E_Pa"),
                                      _positivo(I_m4, "I_m4"),
                                      _positivo(m_kg_m, "m_kg_m"),
                                      _positivo(L_m, "L_m"), f)
    limite = LIMITES_HZ[uso]
    margem = f / limite - 1
    return {
        "f_hz": f,
        "limite_hz": limite,
        "uso": uso,
        "atende": f >= limite and f >= PISO_ABSOLUTO_HZ,
        "abaixo_piso_absoluto": f < PISO_ABSOLUTO_HZ,
        "margem_percentual": margem * 100,
        "faixa_atencao": abs(margem) <= FAIXA_ATENCAO,
        "alertas": alertas,
        "aviso": AVISO,
    }


if __name__ == "__main__":
    # Caso fictício próximo ao lote 005 (SPEC oráculo 2): ~7,34 Hz < 8 Hz.
    r = verificar(E_GPa_para_Pa(200), I_cm4_para_m4(8000), 305, 7,
                  "academia_repetitiva")
    print(f"f = {r['f_hz']:.2f} Hz | limite = {r['limite_hz']:.0f} Hz | "
          f"atende (triagem) = {r['atende']} | margem = "
          f"{r['margem_percentual']:.1f}%")
    for alerta in r["alertas"]:
        print(f"ALERTA: {alerta}")
    print(r["aviso"])
