"""Oráculos manuais — dados fictícios."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from escritorio import (quantitativo_acabamentos, cronograma_fisico_financeiro,
                        medicao_obra, ata_reuniao, checklist_compatibilizacao)

falhas = []
def check(nome, cond):
    print(("OK  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)

# --- Acabamentos: sala 20 m²/perim 18/vãos 4; cozinha 12/perim 14/vãos 2; pé 2,8
r = quantitativo_acabamentos([
    {"nome": "Sala", "area_m2": 20, "perimetro_m": 18, "pe_direito_m": 2.8,
     "vaos_m2": 4, "largura_portas_m": 0.9},
    {"nome": "Cozinha", "area_m2": 12, "perimetro_m": 14, "pe_direito_m": 2.8,
     "vaos_m2": 2, "largura_portas_m": 0.8}])
check("parede líquida 83,6 m²", r["totais"]["parede_liquida_m2"] == 83.6)
check("blocos 1045", r["totais"]["blocos"] == 1045)
check("piso compra 35,2 m²", r["totais"]["piso_compra_m2"] == 35.2)
check("rodapé 30,3 m", r["totais"]["rodape_m"] == 30.3)
check("tinta 23,12 L", r["tinta_total_l"] == 23.12)
mat = {m["item"]: m["quantidade"] for m in r["materiais_orcamento_zerado"]}
check("1 lata + 2 galões", mat["Tinta lata 18 L (un)"] == 1 and mat["Tinta galão 3,6 L (un)"] == 2)
check("argamassa 668,8 kg", mat["Argamassa assentamento (kg)"] == 668.8)
check("preços zerados", all(m["preco_unit"] == 0 for m in r["materiais_orcamento_zerado"]))
try:
    quantitativo_acabamentos([{"nome": "X", "area_m2": 10, "perimetro_m": 12, "vaos_m2": 99}])
    check("recusa vão absurdo", False)
except ValueError:
    check("recusa vão absurdo", True)

# --- Cronograma: A 100k 40/60 meses 1-2; B 50k 50/50 meses 2-3
c = cronograma_fisico_financeiro([
    {"nome": "Estrutura", "valor": "100000", "distribuicao_pct": {1: 40, 2: 60}},
    {"nome": "Acabamento", "valor": "50000", "distribuicao_pct": {2: 50, 3: 50}}])
check("total 150000.00", c["valor_total"] == "150000.00")
check("mês1 40000 / 26.67%", c["curva_mensal"][0]["valor_mes"] == "40000.00"
      and c["curva_mensal"][0]["pct_acumulado"] == "26.67")
check("mês2 acum 125000 / 83.33%", c["curva_mensal"][1]["acumulado"] == "125000.00"
      and c["curva_mensal"][1]["pct_acumulado"] == "83.33")
check("mês3 fecha 100%", c["curva_mensal"][2]["pct_acumulado"] == "100.00")
try:
    cronograma_fisico_financeiro([{"nome": "X", "valor": 10, "distribuicao_pct": {1: 90}}])
    check("recusa soma != 100", False)
except ValueError:
    check("recusa soma != 100", True)

# --- Medição
m = medicao_obra([
    {"nome": "Alvenaria m²", "qtd_contratada": 100, "qtd_executada_acumulada": 60,
     "qtd_medida_anterior": 40, "preco_unit": "10"},
    {"nome": "Piso m²", "qtd_contratada": 50, "qtd_executada_acumulada": 55,
     "qtd_medida_anterior": 50, "preco_unit": "20"}], retencao_pct=5)
check("período bruto 300.00", m["valor_periodo_bruto"] == "300.00")
check("retenção 15 / líquido 285", m["retencao"] == "15.00" and m["valor_periodo_liquido"] == "285.00")
check("acumulado 1700 / 85%", m["valor_acumulado"] == "1700.00" and m["pct_fisico_financeiro"] == "85.00")
check("acima do contratado sinalizado", m["itens"][1]["acima_do_contratado"] is True)
check("saldo 300.00", m["saldo_contrato"] == "300.00")
try:
    medicao_obra([{"nome": "X", "qtd_contratada": 10, "qtd_executada_acumulada": 5,
                   "qtd_medida_anterior": 8, "preco_unit": 1}])
    check("recusa anterior > executado", False)
except ValueError:
    check("recusa anterior > executado", True)

# --- Ata
a = ata_reuniao("Compatibilização fictícia", "2026-12-26", ["Paulo", "Rachel"],
                ["Vãos"], [{"texto": "Ajustar vão", "responsavel": "Rachel", "prazo": "2026-12-30"},
                           {"texto": "Revisar carga"}])
check("ata 2 decisões, 1 pendência", a["total_decisoes"] == 2 and a["pendencias_governanca"] == [2])
check("ata markdown tem tabela", "| 1 | Ajustar vão | Rachel |" in a["markdown"])

# --- Compatibilização
todos_ok = {c: "ok" for c in
            ["ARQ-01","ARQ-02","ARQ-03","EST-01","EST-02","EST-03",
             "HID-01","HID-02","ELE-01","ELE-02","ARQ-04","ARQ-05"]}
k = checklist_compatibilizacao(todos_ok)
check("12/12 compatibilizado", k["declarado_compatibilizado"] is True and k["pct_ok"] == 100.0)
parcial = dict(todos_ok); parcial["EST-02"] = "nao"; del parcial["HID-01"]
k2 = checklist_compatibilizacao(parcial)
check("reprovado+não respondido bloqueia", k2["declarado_compatibilizado"] is False
      and len(k2["reprovados"]) == 1 and len(k2["nao_respondidos"]) == 1)
try:
    checklist_compatibilizacao({"ARQ-01": "talvez"})
    check("recusa resposta inválida", False)
except ValueError:
    check("recusa resposta inválida", True)


# --- Papéis e fila (adendo do diretor)
from escritorio.papeis import PAPEIS, FilaTrabalho
check("5 papéis definidos", set(PAPEIS) == {"arquiteto_assistente", "desenhista",
      "detalhista", "revisor_independente", "coordenador_fila"})
check("todo papel tem trava e eval", all(p["travas"] and p["eval"] for p in PAPEIS.values()))
f = FilaTrabalho()
f.adicionar("T1", "Quantitativo fictício", "desenhista", autor="agente-A")
f.mover("T1", "em_execucao"); f.mover("T1", "em_revisao")
try:
    f.mover("T1", "aprovado", revisor="agente-A")
    check("autor≠revisor recusado", False)
except ValueError:
    check("autor≠revisor recusado", True)
f.mover("T1", "aprovado", revisor="agente-B")
try:
    f.assinar("T1", "", "")
    check("assinatura sem humano/ART recusada", False)
except ValueError:
    check("assinatura sem humano/ART recusada", True)
f.assinar("T1", "Humano Fictício", "ART-FICTICIA-001")
check("assinatura humana registrada", f.tarefas["T1"]["assinatura_humana"]["humano"] == "Humano Fictício")
try:
    f.mover("T1", "em_execucao")
    check("aprovado não volta", False)
except ValueError:
    check("aprovado não volta", True)
print(f"\nTOTAL FINAL: {len(falhas)} falhas")
sys.exit(1 if falhas else 0)
