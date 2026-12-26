# Otimização de perfis — Opção B Academia steel deck (Frente 4) — 25/12/2026

Verificação preliminar declarada. **Nunca laudo/ART/projeto aprovado.**
Custo zero; nada contratado/publicado/enviado/apagado. Orçamento zerado a cotar.
Código: `otimizacao_perfis_opcao_b.py` (depende de `viga_mista_v2.py` e
`laje_steel_deck.py` da fábrica). Testes: `python3 otimizacao_perfis_opcao_b.py --testes`
→ **28 verificações OK contra oráculos manuais**.

## Contexto (lido, não inventado)
Caso hipotético na ordem da Academia (`RESUMO-ACADEMIA-STEEL-DECK.md` +
`caso_academia_steel_deck.py`): 667,95 m², g=5,492/q=8,0 kN/m², fck=40
(ordem de grandeza da config S3, não é dado de obra). Opção B vigente:
W200x35,9, vão 4,575 m, tributária 2,7375 m, deck h=15 cm, eta=0,75,
flexão 48,1%, flecha 5,44 mm, 26 studs, f1=11,07 Hz, 18.898 kg = 28,29 kg/m².
A folga (flexão 48%) motivou a varredura.

## Método e restrições declaradas
Catálogo **genérico declarado** (não é catálogo comercial): grade de 48
seções tipo W — d ∈ {15, 20, 25, 31} cm, bf ∈ {10, 13, 16,5} cm,
(tf, tw) ∈ {(6; 4,5), (8; 5,0), (10; 6,2), (12; 7,0)} mm pareados.
Propriedades de 3 retângulos sem filetes; **massa = A·0,785 kg/m**,
coerente com a geometria por construção (conferido candidato a candidato;
referência W200x35,9: 45,7·0,785 = 35,87 vs 35,9 kg/m, diferença 0,08%).
Minimizar massa da secundária (demais itens do quantitativo fixos), sujeito a:
flexão mista ≤ 1,00; flecha longa ≤ L/350 declarado (13,07 mm);
**f1 ≥ 8,80 Hz** (meta academia repetitiva 8 Hz + margem declarada de 10%);
espaçamento do deck compatível (2,7375 m ≤ vão governante genérico 2,93 m;
bf ≥ 10 cm declarado p/ stud Ø19); e, por honestidade, FLT/FLM de construção
e cisalhamento ≤ 1,00 e alma h_w/tw ≤ 60 declarado. Caso principal com
**d ≤ 20 cm** para preservar o pé-direito da Opção B; sensibilidade sem
limite de altura à parte. O ótimo é o ótimo **da grade declarada** — o perfil
comercial real mais próximo precisa ser reconferido no catálogo do fabricante.

## Resultado
| | perfil (genérico) | kg/m | flexão | FLT constr. | flecha | f1 | studs | total | kg/m² |
|---|---|---|---|---|---|---|---|---|---|
| Vigente | W200x35,9 | 35,9 | 0,481 | 0,480 | 5,44 mm | 11,07 Hz | 26 | 18.898 kg | 28,29 |
| **Ótimo B (d≤20)** | **W200x22,2-gen bf165 tf6 tw4,5** | **22,2** | **0,771** | **0,774** | **7,44 mm (0,569)** | **9,56 Hz** | **16** | **14.832 kg** | **22,21** |
| 2º colocado B | W200x23,6-gen bf130 tf8 tw5,0 | 23,6 | 0,721 | 0,912 | 7,20 mm (0,551) | 9,70 Hz | 18 | 15.237 kg | 22,81 |
| Sem limite altura | W250x20,7-gen bf130 tf6 tw4,5 | 20,7 | 0,738 | **0,997** | 6,33 mm (0,484) | 10,24 Hz | 16 | 14.378 kg | 21,53 |

- **Economia do ótimo B vs vigente: −4.066 kg (−21,5%)**, 28,29 → 22,21 kg/m²,
  mantendo f1 = 9,56 Hz (19% acima da meta de 8 Hz; 8,6% acima do piso com
  margem). Governantes equilibrados: FLT construção 0,774 ≈ flexão 0,771 —
  não é ótimo encostado em um único limite.
- Ótimo B: A=28,26 cm², Ix=2.113 cm⁴, Zx=231,8 cm³, ry=3,99 cm,
  FLM 0,699, cisalhamento 0,698, alma h_w/tw=41,8.
- Sem limite de altura o W250x20,7-gen é mais leve e mais rígido, mas custa
  +50 mm de altura e encosta no FLT de construção (0,997, sem margem) —
  registrado como sensibilidade, **não recomendado** sem margem de FLT.
- 26 de 48 candidatos viáveis no total; 11 de 24 com d ≤ 20 cm.

## Fronteira peso × frequência (Pareto, viáveis)
Sem limite de altura: W250x20,7 (10,24 Hz) → W250x24,0 bf165 (10,77) →
W250x25,5 (10,97) → W310x27,9 (12,65) → W310x32,3 (13,42) → W310x34,5
(13,67) → W310x40,0 (14,52) → W310x46,8 (15,41 Hz). Dentro do pé-direito
da Opção B (d≤20): **W200x22,2 (9,56 Hz)** → W200x23,6 (9,70) → W200x27,9
(10,23) → W200x29,2 (10,32) → W200x34,2 (10,84) → W200x34,7 (10,92) →
W200x40,8 (11,50 Hz). Leitura: acima do ótimo, cada Hz extra custa
~1.500–2.000 kg no total; o vigente (11,07 Hz) está acima da fronteira
d≤20 em peso para a mesma frequência (dominado pelo W200x34,7-gen).

## Teste de honestidade (excluídos mostrados)
- Mais leve da grade, W150x14,3-gen bf100 tf6: **f1=7,85 Hz < 8 Hz**,
  flexão 1,327, FLT 3,566 → **excluído**, embora fosse o mais leve.
- W150x20,4-gen bf165 tf6 (20,4 kg/m, mais leve que o ótimo): f1=8,50 Hz
  passa a meta crua de 8 Hz mas **reprova a margem declarada (8,80 Hz)**
  e o FLT (1,064) → **excluído**.
- W200x16,1-gen: f1=8,72 Hz < 8,80, flexão 1,049, FLT 2,793 → excluído.
- W250x17,8-gen e W200x18,9-gen passam flexão/flecha/frequência mas
  reprovam FLT de construção (2,330 e 1,201) → excluídos; sem a restrição
  adicional de FLT o "ótimo" seria falso (mesa estreita sem travamento
  na concretagem). Assert nos testes: nenhum excluído é o ótimo.

## Quantitativo atualizado e orçamento
Mesma fórmula do caso (9 linhas × 30,5 m de secundárias + 7 transversais
21,9 m × 22,5 kg/m + aço do deck 8 cm²/m, +8% ligações declarado; sem
pilares, sem perda de corte, studs fora do peso como no caso):
secundárias 6.090 kg + transversais 3.449 kg + deck 4.195 kg = 13.733 kg;
+8% → **14.832 kg = 22,21 kg/m²**.
Orçamento: 14.832 kg × **R$ 0,00 = R$ 0,00 — a cotar** (nada inventado).

## Oráculo (28 verificações)
Geometria à mão do ótimo (A=28,26; massa 22,184; Ix=2.112,75; Zx=231,82;
ry=3,988); massa A·0,785 em toda a grade; âncora no vigente (flexão 0,481,
flecha 5,44 mm, f1 11,07 Hz, 26 studs, 18.898 kg, 28,29 kg/m² reproduzidos);
deck 2,93 m ≥ 2,7375 m; m' dinâmico 2.091,3 kg/m e f1 recalculado;
quantitativo à mão (6.090+3.449+4.195, +8% = 14.832 kg = 22,20 kg/m²);
otimalidade exaustiva na grade; honestidade (acima); Pareto monotônico;
orçamento zerado.

## Simplificações escritas
Grade genérica sem filetes e sem perfil comercial correspondente garantido;
interação parcial por interpolação linear (viga_mista_v2); fluência por
módulo efetivo phi=2,0; f1 de viga isolada biapoiada com massa (g+0,25q),
sem modo da grelha, sem amortecimento, sem aceleração/conforto normativo
(frequência sozinha não aprova academia); Lb de construção = tributária
(travamento na concretagem assumido como no caso); deck por regra genérica,
sem tabela/fase construtiva do fabricante; transversais mantidas
W200x22,5 sem reverificação; espaçamento fixo (não otimizado).

## Lacunas / não verificado
Perfil comercial real equivalente e disponibilidade; tabela e fase
construtiva do deck; momento negativo/continuidade; ligações, pilares,
fundações, incêndio; aceleração DG11/ISO e impacto de pesos; flambagem
local de alma além da triagem h_w/tw ≤ 60; geometria/cargas reais da obra;
preço (a cotar). Próximo passo sugerido: escolher 2–3 perfis comerciais
próximos do ótimo genérico (W200 ~22–24 kg/m mesa larga) e rodar o mesmo
módulo com as propriedades de catálogo.
