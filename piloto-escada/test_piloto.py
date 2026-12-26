#!/usr/bin/env python3
"""Testes-oraculo do piloto (unittest, zero dependencias)."""
import copy, json, os, unittest
import escada

BASE = os.path.dirname(os.path.abspath(__file__))
ENT = json.load(open(os.path.join(BASE, "entrada_ficticia.json"), encoding="utf-8"))

class TestCasoFicticio(unittest.TestCase):
    def setUp(self):
        self.r = escada.calcular(copy.deepcopy(ENT))
    def test_espelho_piso_blondel(self):
        self.assertEqual(self.r["n_espelhos"], 17)
        self.assertEqual(self.r["espelho_mm"], 170.0)
        self.assertEqual(self.r["piso_mm"], 290.0)
        self.assertEqual(self.r["conferencia_blondel_mm"], 630.0)
    def test_projecao_sem_patamar(self):
        self.assertEqual(self.r["n_degraus_pisos"], 16)
        self.assertEqual(self.r["projecao_horizontal_mm"], 4640.0)
        self.assertFalse(self.r["patamar_necessario"])
        self.assertTrue(self.r["cabe_no_vao"])
    def test_angulo_longarina_guarda(self):
        self.assertAlmostEqual(self.r["angulo_graus"], 30.38, places=2)
        self.assertEqual(self.r["longarinas"][0]["comprimento_corte_mm"], 5667)
        self.assertEqual(self.r["guarda_corpo"]["montantes_qtd"], 5)
        self.assertEqual(self.r["guarda_corpo"]["corrimao_comprimento_mm"], 5767)
    def test_corte_e_orcamento_zerado(self):
        pecas = escada.lista_corte(self.r)
        corte = escada.corte_otimo(pecas, 6000, 3)
        self.assertEqual(sum(v["n_barras"] for v in corte.values()), 8)
        orc = escada.orcamento(self.r, pecas, corte)
        self.assertEqual(orc["total_brl"], 0.0)
        self.assertTrue(all(i["status"] == "A COTAR" for i in orc["itens"]))
    def test_svg_ficticio(self):
        s = escada.svg(self.r)
        self.assertIn("FICTICIO", s); self.assertIn("NAO FABRICAR", s); self.assertIn("PLANTA", s)

class TestRamoPatamar(unittest.TestCase):
    def test_vao_curto_gera_patamar(self):
        ent = copy.deepcopy(ENT); ent["vao_horizontal_disponivel_mm"] = 3000
        # projecao com patamar tambem excede 3000: modelo declara, nao esconde
        r = escada.calcular(ent)
        self.assertTrue(r["patamar_necessario"])
        self.assertEqual(r["lances_espelhos"], [9, 8])
        self.assertEqual(r["n_degraus_pisos"], 15)
        self.assertEqual(r["projecao_horizontal_mm"], 15 * 290 + 1100)
        self.assertFalse(r["cabe_no_vao"])  # lacuna declarada, nao maquiada
        marcas = {p["marca"] for p in escada.lista_corte(r)}
        self.assertIn("V1", marcas); self.assertIn("CH-P", marcas)

if __name__ == "__main__":
    unittest.main(verbosity=2)
