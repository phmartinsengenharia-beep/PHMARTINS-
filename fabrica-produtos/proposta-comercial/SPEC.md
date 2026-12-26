# SPEC — Gerador de Proposta Comercial PHM v0

Diretor: Paulo (autorização nível Adm, 25/12/2026). Dados fictícios. pt-BR.
Dependência: `../calculadora-orcamento/calculadora.py` v0.1 (fonte única da conta;
este produto NÃO recalcula preço nem inventa valor — importa `calcular`).

## Problema
Transformar o resultado auditável da calculadora em texto pronto para enviar
(WhatsApp/e-mail), sem redigitar valores (fonte clássica de erro) e sem
prometer prazo que ninguém informou.

## Entradas
- `cliente` (texto não vazio; fictício nos testes)
- `itens` (mesmo formato da calculadora: descricao, quantidade, unidade, preco_unitario)
- `bdi_percentual`, `desconto_percentual` (0–100, padrão 0 — validados pela calculadora)
- `validade_dias` (inteiro > 0, obrigatório)
- `condicoes` (lista de textos, opcional; ex.: forma de pagamento informada pelo diretor)
- `prazo` (texto, opcional; SÓ aparece no texto se informado — nunca inventado)
- `canal`: "whatsapp" (negrito com *…*) ou "email" (texto puro). Padrão "whatsapp".
- `remetente` (texto, opcional; assinatura. Sem remetente, fecha só com "Atenciosamente.")

## Saída
Texto pt-BR contendo: saudação com cliente, itens (descrição, quantidade,
unidade, preço unitário e total do item), subtotal, BDI e desconto quando
> 0, **total final formatado R$ pt-BR** (milhar com ponto, decimal com
vírgula, 2 casas), validade em dias, condições informadas e prazo apenas
se informado.

## Regras travadas
1. Todo valor monetário vem da calculadora (Decimal); formatação é só apresentação.
2. Lista de itens vazia → erro (proposta sem item não existe; difere da calculadora, que devolve 0).
3. Item inválido (quantidade ≤ 0, unidade fora da lista, campo faltando) → `ValueError` propagado, sem texto parcial.
4. Cliente vazio, validade inválida, canal inválido, condição vazia → `ValueError`.
5. Sem `prazo` informado, a palavra "prazo" não aparece no texto.

## Oráculos (conta manual, herdados da calculadora v0.1)
1. Cliente fictício "Condomínio Exemplo"; itens: Aço 100 kg × R$ 18,50 +
   Perfil 50 m × R$ 42,00; BDI 15%, desconto 5%, validade 15 dias →
   texto contém `R$ 4.315,37` (total), `R$ 3.950,00` (subtotal),
   `R$ 592,50` (BDI), `R$ 227,13` (desconto), "15 dias", "Aço" e "Perfil".
2. Item único 100 kg × R$ 18,50, BDI 20% → texto contém `R$ 2.220,00`.
3. Formatação: 1234567.89 → `R$ 1.234.567,89`; 0 → `R$ 0,00`.
4. Sem prazo informado → "prazo" ausente; com prazo informado → aparece literal.
5. Item com quantidade 0 / unidade "litro" / lista vazia → `ValueError`.

## Fora do escopo v0
PDF, envio automático (WhatsApp/e-mail), tabela de preços, impostos, frete,
assinatura digital, IA redigindo texto livre.

## Gates
G0 spec (autorização adm) · G1 oráculos acima · G2 `rodar_testes.py` verde sem pytest ·
G3 só stdlib · G4 revisão (autocrítica documentada — sem spawn nesta profundidade) · G5 aceite do diretor

## Revisão independente (25/12/2026, REVISAO-INDEPENDENTE-tera.md)
Itens materializados antes de validar (gerador não gera proposta vazia);
condições dict → erro; preço unitário com >2 casas exibido exato;
separadores Unicode/controles em texto → erro; canal normalizado.
