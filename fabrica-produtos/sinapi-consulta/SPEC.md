# SPEC — Consulta SINAPI PHM v0 (protótipo)

Diretor: Paulo (autorização nível Adm, 25/12/2026). pt-BR. Código próprio, só stdlib.
Engenharia = cross-check de preço de referência, nunca laudo nem orçamento oficial.

## Investigação de fontes (25/12/2026, web — nada instalado)
1. **Caixa/IBGE (oficial):** não há API oficial do SINAPI. A Caixa publica
   relatórios mensais em ZIP (XLSX com insumos/composições das 27 UFs; PDF
   analítico) em https://www.caixa.gov.br/poder-publico/modernizacao-gestao/sinapi/Paginas/default.aspx
   É a fonte para anexar a processo/auditoria.
2. **SINPRES (terceiro, escolhido p/ protótipo):** API REST pública e gratuita,
   leitura sem autenticação (chave opcional só p/ produtos internos),
   rate-limit anônimo 100 req/min por IP, base `https://api.sinpres.com.br`,
   busca de insumos/composições por UF/mês/regime, preço em **centavos**
   (`unitPrice`), campo `previousCode`. Docs: https://www.sinpres.com.br/docs
   Declara extrair dos arquivos oficiais e **não ter vínculo oficial** com
   Caixa/IBGE. Licença do código: a doc diz "código aberto", mas a licença
   exata **não foi verificada** nesta rodada — não copiar código deles.
   Riscos: sem SLA, mês de referência pode estar defasado (Radar 007 achou
   2026-08 em dez/2026), dado de terceiro pode divergir do oficial.
3. **sinapi-mcp (terceiro, NÃO instalado):** servidor MCP MIT, projeto pequeno
   (poucas stars, 1 mantenedor, criado out/2026), baixa tabelas direto dos
   sites oficiais p/ SQLite local. Rota futura p/ preço vigente, só após
   investigação de código e autorização do diretor (pendência do Radar 007).

## Decisão v0
Cliente próprio mínimo p/ SINPRES (GET, host fixo, timeout, sem chave, sem
enviar dado algum além do termo de busca) + **fallback offline com tabela
FICTÍCIA** claramente marcada. Preço real só vem da API e é rotulado com
fonte/UF/mês; preço fictício nunca é apresentado como SINAPI.

## API do produto
`buscar_insumos(termo, uf="RJ", mes=None, desonerado=False, limite=10,
usar_rede=False, transporte=None) -> dict`
- Padrão `usar_rede=False`: nenhum acesso à rede sem pedido explícito.
- Retorno: `{fonte: "sinpres"|"offline_ficticio", aviso: str, itens: [...]}`;
  item: `{codigo, descricao, unidade, preco_reais (Decimal|None), uf, mes,
  ficticio (bool)}`. Sem preço na fonte → `None` (nunca inventar 0).
- Validação: termo não vazio; UF entre as 27; `mes` no formato AAAA-MM com
  mês 01–12; limite 1–100. Erro → `ValueError` claro.
- Falha de rede/JSON inválido/HTTP erro → fallback fictício com aviso do motivo.
- `transporte(url) -> dict` injetável p/ testes sem rede (oráculo).

## Oráculo (fictício/manual)
1. Offline "perfil" → só itens fictícios, todos `ficticio=True`, aviso presente.
2. Transporte falso com `unitPrice: 1047` → `preco_reais == Decimal("10.47")`,
   fonte "sinpres", `ficticio=False`.
3. Transporte que levanta exceção → fallback fictício, sem propagar erro.
4. UF "XX", mês "2026-13", termo vazio → `ValueError`.

## Fora do escopo v0
Instalar sinapi-mcp, baixar XLSX da Caixa, cache, BDI, orçamento, composições
(só insumos), qualquer uso como preço oficial.

## Gates
G0 spec · G1 oráculo acima · G2 `rodar_testes.py` verde sem pytest/rede ·
G3 só stdlib, host fixo · G4 revisão (autocrítica documentada) · G5 aceite do diretor

## Revisão (autocrítica documentada, 25/12/2026 — autor = revisor)
Tentativas de quebra: termo com `&state=XX` (urlencode contém — URL conferida);
`unitPrice` float/negativo/null (→ `None`, nunca inventa); JSON inesperado e
item não-dict (fallback/ignora); falha de rede (fallback rotulado). Sem defeito
aberto. Limites declarados: rede nunca testada ao vivo nesta rodada (só formato
documentado + exemplo do Radar 007); licença do código SINPRES não verificada;
mês pode estar defasado — conferir antes de orçar.
