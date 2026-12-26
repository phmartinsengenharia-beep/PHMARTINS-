# Radar PHM — Lote 009 (25/12/2026) — ENGENHARIA
Só ferramenta/dado que alimenta cálculo: aço, viga mista, vibração, perfil, quantitativo. Grátis/já contratado. Nada instalado/contratado. Sem repetir 001–008.

## APLICAÇÃO IMEDIATA
1. **Tabela de perfis BR pesquisável W/HP/VS/IPE/HEA/HEB + tubos** — 88 W/HP (Gerdau/ASTM A6), 174 VS (NBR 5884), 56 europeus; busca por Wx/Ix mínimo e ordena do mais leve. Alimenta pré-dimensionamento e a lista discreta de perfis do otimizador R11. Risco: terceiro, conferir bitola no catálogo Gerdau antes de comprar/fabricar; peso nominal ±2,5%. https://ferramentasdoengenheiro.com/calculadoras/tabela-de-perfis-e-tubos/
2. **Equivalência de perfis + CSV** — IPN/I americano/CS/CVS/VS/eletrossoldado/Ue/IPE/HE → W Gerdau por Ix/altura, exporta CSV. Uso: projeto antigo/cliente pede perfil fora de linha → substituto laminado calculável. É aproximação, não dispensa verificar FLT/FLM/flecha NBR 8800. https://consultatecnica.com/tabelas-tecnicas/perfis/laminados/equivalencia/
3. **Artigo NBR 8800 viga mista + otimização custo (ago/2026)** — rotina Python analítica de momento resistente positivo, stud Qrd = mín(esmagamento concreto, ruptura do conector), ΣQrd=n·Qrd, posição da linha neutra plástica; 20.000 configurações, busca em perfil comercial × espessura laje × nº/diâmetro stud. Uso R11: método p/ reimplementar e testar com caso próprio; triagem, verificação final pela norma completa. https://www.mdpi.com/2075-5309/16/17/3430
4. **Quantitativo de aço direto do IFC (MTO)** — IfcBeam/Column/Member/Plate + Qto_BeamBaseQuantities (Length, CrossSectionArea, NetVolume, NetWeight); agrupar por perfil/grau, chapa por espessura, parafuso por bitola. Regra de ouro: 3 pesos possíveis no arquivo (propriedade do Tekla, Net/GrossWeight, volume×7.850 kg/m³) — declarar qual foi usado e conferir amostra na mão. https://ultratechai.net/guides/ifc-to-excel-material-take-off/
5. **ifc-material-qto (MIT, 2026)** — CLI Python/IfcOpenShell, volume por material, fallback por geometria quando falta Qto, CSV por arquivo. Uso: quantitativo rápido de modelo recebido sem Qto exportado. Risco: camada distribuída por espessura é simplificação; validar contra MTO do item 4. https://github.com/infra-plan/ifc-material-qto

## RESERVA
6. **OpenSeesPy 3.8 (BSD)** — não-linear, fibra, Steel02, modal. Entra se PyNite (lote 001) não der conta de vibração/não-linearidade R11. Sem unidades: erro clássico é unidade. https://mamut-systems.com/en/blog/opensees-python-tutorial/
7. **CalculiX 2.23 + PrePoMax 2.6 (GPL)** — MEF 3D: placa de base, ligação, concentração de tensão, frequência, flambagem local. É análise local, não dimensionamento de edifício/NBR. https://mamut-systems.com/en/blog/history-of-calculix-civil-engineer/ · https://mechanicalgeek.com/prepomax-download/
8. **Bonsai/BlenderBIM (GPL, alpha)** — editar IFC nativo e extrair quantitativo sem software comercial; só se precisar editar modelo, ler já é IfcOpenShell (lote 002). https://bimcamel.com/exchange/bim-tools/bonsai
9. **machdesign 1.0 (MIT, SI)** — parafuso pré-tensionado, grupo excêntrico, solda de filete/grupo, fadiga. Conferência de ligação por método de máquina, não NBR 8800 — cross-check, não memorial. https://pypi.org/project/machdesign/
10. **Vibração de piso: triagem 1 modo** — frequência natural + massa modal + amortecimento → aceleração; não é aprovação ISO/SCI/AISC. Limites NBR 8800 já registrados: ≥4 Hz piso comum, ≥6 Hz academia, 8 Hz repetitivo. Uso: decidir se precisa modelo modal completo. https://aafnaipatro.com/article/floor-vibration-frequency-calculator-with-acceleration-and-comfort-screening-inputs

## DESCARTADO
- **ezbolt**: só cisalhamento de parafuso (sem ruptura de chapa/block shear/esmagamento), autor diz não usar p/ obra. https://github.com/wcfrobert/ezbolt
- **IDEA StatiCa API**: excelente p/ ligação, mas exige licença comercial — fora do grátis/já contratado. https://developer.ideastatica.com/docs/api/connection-api/clients/python/README.html
- **AI-MDO Stanford**: já descartado lote 005 (SAP/ETABS, AISC); shear-tab dele não muda isso.

## Próximo passo de engenharia (sem custo)
Montar CSV próprio de perfis W/VS a partir das fontes 1–2 conferido no catálogo Gerdau → alimenta otimizador de viga mista do item 3 e quantitativo do item 4. É dado, não relatório.
