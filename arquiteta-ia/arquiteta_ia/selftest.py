"""Selftest único: oráculos manuais fictícios + integridade do pacote.
Uso: python3 -m arquiteta_ia.selftest   (exit 0 = íntegro)"""
import pathlib
import sys
from .nucleo import chamar, listar

RAIZ = pathlib.Path(__file__).resolve().parent.parent
falhas = []


def confere(nome, condicao, detalhe=""):
    print(("OK  " if condicao else "FALHA ") + nome + (f" — {detalhe}" if detalhe and not condicao else ""))
    if not condicao:
        falhas.append(nome)


def main():
    print(f"ferramentas: {sorted(listar())}")
    # Briefing: 4 de 8 respostas -> 50%; obrigatórias completas
    r = chamar("gerar_ficha", {"respostas": {
        "tipo_uso": "residencial fictício", "usuarios": "família fictícia de 4",
        "ambientes_desejados": "sala, quarto, banheiro", "area_terreno_m2": 300}})
    confere("briefing completude 50%", r["resultado"]["completude_percentual"] == 50.0)
    confere("briefing sem pendência obrigatória",
            r["resultado"]["pendencias_obrigatorias"] == [] and r["resultado"]["pronta_para_programa"])
    confere("aviso em toda saída", "Não substitui responsabilidade técnica" in r["aviso"])
    ficha = r["resultado"]
    # Briefing vazio: pendência declarada, nada inventado
    r = chamar("gerar_ficha", {"respostas": {}})
    confere("briefing vazio vira pendência (3 obrigatórias)",
            len(r["resultado"]["pendencias_obrigatorias"]) == 3
            and r["resultado"]["ficha"] == {})
    # Programa oráculo: 20+12+4+6=42; circulação 6/42=14,3%
    prog = chamar("programa_necessidades", {"ambientes": [
        {"nome": "sala", "area_m2": 20}, {"nome": "quarto", "area_m2": 12},
        {"nome": "banheiro", "area_m2": 4},
        {"nome": "circulação", "area_m2": 6, "circulacao": True}]})["resultado"]
    confere("programa total 42 m²", prog["area_total_m2"] == 42.0)
    confere("programa circulação 14,3%", prog["percentual_circulacao"] == 14.3)
    confere("programa sem circulação 36 m²", prog["area_sem_circulacao_m2"] == 36.0)
    # Conferência oráculo: 150/300=50%; 240/300=0,8; lateral 1,5<2,0 divergência
    conf = chamar("conferir_indices", {
        "area_terreno_m2": 300, "area_projecao_m2": 150,
        "area_construida_total_m2": 240, "taxa_ocupacao_max_percentual": 60,
        "coeficiente_max": 1.0,
        "recuos_informados_m": {"frontal": 3.0, "lateral": 1.5},
        "recuos_minimos_m": {"frontal": 3.0, "lateral": 2.0}})["resultado"]
    confere("taxa de ocupação 50%", conf["taxa_ocupacao_percentual"] == 50.0)
    confere("coeficiente 0,8", conf["coeficiente_aproveitamento"] == 0.8)
    confere("1 divergência declarada (recuo lateral)",
            conf["divergencias_declaradas"] == ["recuo_lateral"])
    # Sem limite declarado: nunca vira 'dentro/aprovado'
    conf2 = chamar("conferir_indices", {"area_terreno_m2": 300, "area_projecao_m2": 150,
                                        "area_construida_total_m2": 240})["resultado"]
    confere("sem limite = sem_limite_declarado",
            set(conf2["itens_sem_limite_declarado"]) ==
            {"taxa_ocupacao_percentual", "coeficiente_aproveitamento"})
    # Memorial: usa a ficha, marca 'a definir', carrega limites
    mem = chamar("gerar_memorial", {"ficha": ficha, "programa": prog,
                                    "conferencia": conf})["resultado"]["memorial_markdown"]
    confere("memorial com total e 'a definir'",
            "42" in mem and "a definir pela arquiteta responsável" in mem)
    confere("memorial não promete aprovação", "Não é projeto" in mem)
    # Recusas
    for nome, args in [("inexistente", {}),
                       ("gerar_ficha", {"respostas": {"pergunta_inventada": "x"}}),
                       ("programa_necessidades", {"ambientes": [{"nome": "sala", "area_m2": -1}]}),
                       ("conferir_indices", {"area_terreno_m2": 100, "area_projecao_m2": 150,
                                             "area_construida_total_m2": 150}),
                       ("gerar_memorial", {"ficha": "texto"})]:
        try:
            chamar(nome, args)
            confere(f"recusa {nome}", False, "deveria recusar")
        except Exception:
            confere(f"recusa correta: {nome}", True)
    # dado-rachel separada e VAZIA (só README) — nenhum dado dela inventado
    pasta = RAIZ / "dado-rachel"
    arquivos = sorted(p.name for p in pasta.iterdir()) if pasta.exists() else []
    confere("dado-rachel só com README", arquivos == ["README.md"], str(arquivos))
    for rel in ("README.md", "AGENTS.md", "EVALS.md",
                "adaptadores/muse/SKILL.md", "adaptadores/claude-code/CLAUDE.md",
                "adaptadores/abacus/INSTRUCOES-ESPELHO.md", "adaptadores/api/servidor.py"):
        confere(f"existe {rel}", (RAIZ / rel).exists())
    print("SELFTEST", "FALHOU: " + "; ".join(falhas) if falhas
          else "Íntegro — todos os oráculos conferem")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
