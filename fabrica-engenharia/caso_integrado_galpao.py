"""Caso integrado fictício: galpão 20x40 m fechando números entre módulos.

Verificação PRELIMINAR/cross-check, dados fictícios. NÃO é laudo, projeto
aprovado nem ART. Cadeia: pórtico -> reações -> base/sapata; vento H ->
contraventamento; terça no espaçamento dos pórticos; quantitativo ->
orçamento com preço 0 (a cotar, nada inventado).

Geometria única declarada: largura 20 m, comprimento 40 m, pórticos a cada
5 m (9 pórticos), pilar 6 m, cumeeira 8 m. Pórtico fictício w=12 kN/m,
H=30 kN (caso_galpao_ficticio). Sapata com sigma_adm fictício 200 kPa
(sondagem real é obrigatória em projeto).
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "calculadora-orcamento"))
import portico_galpao, terca_cobertura, contraventamento_x, base_pilar
import sapata_isolada, quantitativo_galpao
from calculadora import calcular as orcamento_calcular

AVISO = "Verificação preliminar/cross-check fictícia. Não é laudo, projeto aprovado nem ART."

def rodar():
    portico = portico_galpao.caso_galpao_ficticio(w_viga_kN_m=12.0, H_vento_kN=30.0)
    ry_a = portico["reacoes"]["A"]["Ry_kN"]; ry_d = portico["reacoes"]["D"]["Ry_kN"]
    n_max = max(ry_a, ry_d)  # reação vertical maior governa base/sapata
    # Terça: vão = espaçamento entre pórticos (5 m), demais dados do caso fictício da fábrica
    terca = terca_cobertura.verificar(5.0, 1.8, 15, 1.40, 1.00, 85, 18, 850, 90, 250)
    # Contraventamento: painel b=5 m (espaçamento) x h=6 m (pilar), V = H do pórtico
    contra = contraventamento_x.verificar(5, 6, 30, 10, 3)
    # Base rotulada declarada: M=0 na base (pórtico de bases rotuladas), N = reação maior
    base = base_pilar.verificar(50, 60, round(n_max, 1), 0, 44, 10)
    sapata = sapata_isolada.dimensionar(round(n_max, 1), 200)
    quant = quantitativo_galpao.quantificar(20, 40, 5, 6, 8, 45, 38, 8, 12, 6, 8)
    orc = orcamento_calcular([{"descricao": "Estrutura de aço galpão 20x40 (fictício)",
                               "quantidade": quant["total_com_acrescimos_kg"],
                               "unidade": "kg", "preco_unitario": "0"}])
    fechamentos = {
        # À mão: carga vertical total w*L = 12*20 = 240 kN = 111 + 129
        "soma_reacoes_verticais_kN": round(ry_a + ry_d, 1),
        "carga_vertical_total_kN": 240.0,
        "n_porticos_quantitativo": quant["n_porticos"],          # 40/5+1 = 9
        "vao_terca_m": 5.0,                                      # = espaçamento
        "V_contraventamento_kN": 30.0,                           # = H do pórtico
        "N_base_sapata_kN": round(n_max, 1),                     # = reação maior
        "kg_orcamento": quant["total_com_acrescimos_kg"],
        "total_orcamento_a_cotar": str(orc["total"]),
    }
    return {"caso": "Galpão fictício 20x40 m, pórticos a 5 m, pilar 6 m, cumeeira 8 m",
            "portico_util_pilar_dir": round(portico["esforcos"]["pilar_dir"]["utilizacao_flexao_preliminar"], 3),
            "portico_desloc_lateral_mm": round(portico["deslocamentos"]["B"]["u_m"] * 1000, 1),
            "terca_interacao": terca["flexao_obliqua"]["interacao_linear"],
            "contraventamento": {"N_diag_kN": contra["N_diag_kN"], "utilizacao": contra["utilizacao"],
                                 "esbeltez": contra["esbeltez_KL_r"]},
            "base": {"q_max_MPa": base["q_max_MPa"], "utilizacao_concreto": base["utilizacao_concreto"]},
            "sapata": sapata,
            "quantitativo": {"total_kg": quant["total_com_acrescimos_kg"], "kg_por_m2": quant["kg_por_m2"]},
            "fechamentos": fechamentos, "aviso": AVISO}

def rodar_testes():
    r = rodar(); f = r["fechamentos"]
    assert f["soma_reacoes_verticais_kN"] == f["carga_vertical_total_kN"] == 240.0, f
    assert f["n_porticos_quantitativo"] == 9, f
    assert f["N_base_sapata_kN"] == 129.0, f          # reação D do pórtico fictício
    # À mão sapata: A=129/200=0,645 m2; B=0,85 m; pressão=129/0,7225=178,5 kPa
    assert r["sapata"]["lado_B_m"] == 0.85 and abs(r["sapata"]["pressao_kPa"] - 178.5) < 0.1, r["sapata"]
    # À mão contraventamento: L=sqrt(5^2+6^2)=7,810; N=30*7,810/5=46,86 kN
    assert abs(r["contraventamento"]["N_diag_kN"] - 46.86) < 0.01, r["contraventamento"]
    assert r["quantitativo"] == {"total_kg": 19953.3, "kg_por_m2": 24.94}, r["quantitativo"]
    assert f["total_orcamento_a_cotar"] == "0.00", f  # preço 0 declarado, nada inventado
    print("OK caso integrado galpão 20x40:", r)
    return r

if __name__ == "__main__":
    rodar_testes()
