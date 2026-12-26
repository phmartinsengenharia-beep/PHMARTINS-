# SPEC — Calculadora de Orçamento PHM v0 (tarefa-piloto da Fábrica)

Diretor: Paulo. Orquestrador/implementador: Mestre. Revisor: contexto limpo (autor ≠ revisor).
Autorização: "Autorizado nível Adm" — 25/12/2026.

## Problema
Orçar estrutura metálica hoje depende de planilha manual e memória do diretor.
v0: calculadora determinística, sem IA na conta, que recebe itens e devolve total auditável.

## Entradas (por item)
- descricao (texto)
- quantidade (número > 0)
- unidade (kg, m, m2, un, vb)
- preco_unitario (R$ >= 0)
## Parâmetros
- bdi_percentual (0–100, padrão 0)
- desconto_percentual (0–100, padrão 0)
## Saída
- subtotal por item, subtotal geral, valor do BDI, desconto, total final
- arredondamento: 2 casas, meio para cima (Decimal ROUND_HALF_UP)
- ordem: BDI sobre subtotal; desconto sobre (subtotal + BDI)

## Fora do escopo v0
- Tabela de preços automática, impostos, frete, PDF, interface gráfica, IA.

## Oráculo (conta manual do diretor — casos fictícios até ele validar)
1. 100 kg × R$ 18,50 = 1.850,00; BDI 20% = 370,00; total 2.220,00
2. Itens 1.850,00 + 50 m × R$ 42,00 = 2.100,00 → subtotal 3.950,00; BDI 15% = 592,50; desconto 5% sobre 4.542,50 = 227,13 (227,125 → half-up); total 4.315,37
3. Lista vazia → total 0,00
4. Quantidade zero ou negativa → erro claro, sem total

## Gates
G0 spec aprovada (autorização adm) · G1 oráculo travado acima · G2 suíte verde ·
G3 sem segredo/dependência externa · G4 custo registrado · G5 revisão independente · G6 aceite do diretor

## Revisão independente (25/12/2026) — APROVADO COM RESSALVAS, aplicadas na v0.1
- Saída em Decimal exato (não float); validação de unidade e campos; erros claros.
- Arredondamento por item antes do subtotal: registrado aqui como regra oficial.
