# Lista de fabricação PRELIMINAR — Academia opção B otimizada — 25/12/2026

**PRELIMINAR declarado em tudo: nunca lista liberada pra fabricação, laudo
ou ART.** Sem geometria real, sem tabela de fabricante, sem sondagem.
Caso hipotético na ordem da Academia (667,95 m²), hipóteses declaradas.
Nada contratado/publicado/enviado/apagado. Orçamento zerado a cotar.
Código próprio: `lista_fabricacao_academia.py` (reusa `corte_otimo.py` da
fábrica como conferência). Testes: `python3 lista_fabricacao_academia.py
--testes` → **48 verificações OK contra oráculo manual**.

## Fontes e hipótese de segmentação
Lidos antes de calcular: `RESUMO-OTIMIZACAO-PERFIS-OPCAO-B.md`,
`otimizacao_perfis_opcao_b.py`, `caso_academia_steel_deck.py`,
`RESUMO-ACADEMIA-STEEL-DECK.md`, `corte_otimo.py`, `quantitativo_galpao.py`.
Quantitativo da fonte: 9 linhas × 30,5 m de secundárias + 7 transversais ×
21,9 m × 22,5 kg/m + aço do deck As=8 cm²/m, +8% ligações declarado; sem
pilares, sem perda de corte, studs fora do peso.
Segmentação declarada (não é geometria de obra): peça secundária = vão
verificado 4,575 m; peça transversal = espaçamento entre secundárias
2,7375 m (=21,9/8). Quantidades pelo comprimento total do quantitativo
(274,5/4,575=60; 153,3/2,7375=56), preservando kg e kg/m² relatados.

## Lista de peças (preliminar, por equivalência de comprimento)
| marca | perfil | comprimento | qtd | peso unit. | peso total |
|---|---|---|---|---|---|
| VS-01 viga secundária mista | W200x22,2-gen bf165 tf6 tw4,5 (genérico, não comercial; massa exata 22,1841 kg/m) | 4,575 m | 60 | 101,49 kg | 6.089,54 kg |
| VT-01 viga transversal (trecho) | W200x22,5 (geometria não informada na fonte) | 2,7375 m | 56 | 61,59 kg | 3.449,25 kg |
| DECK-01 aço do steel deck | deck h=15 cm, As=8 cm²/m, 667,95 m² (conjunto, sem peças) | — | 1 conj. | 4.194,73 kg | 4.194,73 kg |
| LIG-01 ligações | verba declarada +8% (chapas/parafusos/soldas a detalhar) | — | 1 conj. | 1.098,68 kg | 1.098,68 kg |
| ST-01 studs Ø19 | 16/peça secundária (fora do peso, como na fonte) | — | 960 un | — | fora do total |

**Total líquido: 14.832,19 kg = 22,2055 → 22,21 kg/m² — confere com o
relatado (W200x22,2, 14.832 kg, 22,21 kg/m²), sem divergência de peso.**
Com a massa nominal 22,2 kg/m em vez da exata 22,1841: 14.836,91 kg
(+4,71 kg, irrelevante). Orçamento: kg × R$ 0,00 = **R$ 0,00 — a cotar**.

## Divergência geométrica da fonte (declarada, não corrigida em silêncio)
30,5/4,575 = 6,667 vãos por linha — não inteiro. Com as 7 transversais do
quantitativo, o vão montável da secundária seria 30,5/6 = **5,083 m
(+11,1% sobre o vão verificado de 4,575 m)** — flexão/flecha/f1/studs/FLT
não verificados nesse vão. Para vão ≤ 4,575 m seriam **8 transversais**
(vão 4,357 m) e o total subiria para **15.364 kg = 23,00 kg/m²**
(+532 kg). Portanto esta lista é por equivalência de comprimento do
quantitativo, **não é layout montável**: o responsável precisa fechar o
layout (7 transversais reverificando a 5,083 m, ou 8 transversais a
4,357 m) antes de qualquer lista de fabricação real. Apoios/pilares,
emendas da transversal e ligações não estão definidos na fonte — os
trechos VT-01 de 2,7375 m são equivalência, não recomendação de emenda.

## Plano de corte ótimo (por perfil; perfis distintos não se misturam)
Kerf declarado 3 mm/peça. Peças uniformes: ótimo **provado** por limite
inferior (máx. peças/barra ⇒ mín. barras, atingido) e conferido contra a
heurística de `corte_otimo.py` (concorda em todas as opções).

| marca | barra 12 m | barra 6 m | escolhido |
|---|---|---|---|
| VS-01 60×4,575 m | **30 barras** (2/barra), comprado 360 m, sobra 85,320 m, kerf 0,180 m, aproveitamento **76,25%** | 60 barras (1/barra), mesmo comprado/sobra/aproveitamento | **12 m** (empate em material, metade das barras) |
| VT-01 56×2,7375 m | **14 barras** (4/barra), comprado 168 m, sobra 14,532 m, kerf 0,168 m, aproveitamento **91,25%** | 28 barras (2/barra), mesmo comprado/sobra/aproveitamento | **12 m** |

**Total escolhido: 44 barras de 12 m; comprado 528,0 m; peças 427,8 m;
sobra 99,852 m; kerf 0,348 m; aproveitamento dos perfis 81,02%**
(perda 18,98%, concentrada na VS-01: retalho de 2,844 m por barra).
Compra de perfis: 360×22,1841 + 168×22,5 = **11.766,28 kg** (líquido em
peças 9.538,79 kg; sobra+kerf 2.227,49 kg, retalho pode virar estoque).
Equivalente de compra preliminar (perfis comprados + deck sem
perda/overlap + verba de ligações): **17.059,68 kg = 25,54 kg/m²** —
distinto do peso líquido 22,21 kg/m²; não é peso da estrutura.

Sensibilidade **não adotada**: se o responsável confirmasse o mesmo perfil
comercial para VS e VT (geometria da VT não informada; transversal teria
de ser reverificada), o corte misto exato (DP sobre padrões) cairia para
**37 barras de 12 m** (28×(2 VS+1 VT) + 4×(1 VS+2 VT) + 5×(4 VT)) contra
44 separados — oportunidade a estudar no fechamento do layout, não
premissa desta lista.

## Oráculo (48 verificações)
Área/geometria/massa à mão (A=28,26 cm²; 22,1841 kg/m); comprimentos e
quantidades (274,5 m/60; 153,3 m/56); pesos unitários e totais;
subtotal 13.733,51 + 8% = 14.832,19 kg = 22,21 kg/m²; studs 960; ótimo de
corte por limite inferior nas 4 opções + concordância com `corte_otimo.py`;
balanço comprado = peças + kerf + sobra; compra 11.766,28 kg e equivalente
17.059,68 kg = 25,54 kg/m²; divergência (6,667 vãos; 5,083 m; +11,11%;
8 transversais 15.364,36 kg = 23,00 kg/m²); nominal 22,2 → 14.836,91 kg;
corte misto hipotético 37 barras com padrão manual conferido.

## Lacunas / não verificado
Layout montável e vão real da secundária (divergência acima); perfil
comercial real equivalente ao genérico e disponibilidade; geometria e
verificação da transversal W200x22,5; pilares/apoios/fundações; emendas e
ligações detalhadas (verba de 8% apenas); chapas do deck (largura,
comprimento, overlaps, perda — tabela do fabricante); peso dos studs;
incêndio; momento negativo/continuidade; aceleração/conforto normativo;
preço (a cotar). Próximo passo: fechar layout 7×5,083 m reverificado ou
8×4,357 m, escolher perfil comercial próximo do ótimo genérico e só então
gerar lista de fabricação de verdade, com emendas e ligações do responsável.
