# Revisão Independente — Fábrica PHM (25/12/2026, noite)

**Modo:** revisor ≠ autor dos 3 produtos do macrolote tera 001.
Método: leitura de SPEC/código, reexecução dos testes, sondagem
adversarial com casos novos (fora de oráculos/golden), correções
mínimas e gerais aplicadas, regressões adicionadas, reteste.
Só stdlib, sem pytest (ausente, não instalado), dados fictícios,
nada enviado/publicado/apagado.

**Veredito geral: APROVADO COM CORREÇÕES — todas aplicadas e retestadas.**
Dois achados eram graves (proposta vazia R$ 0,00; aprovação silenciosa
de vibração com erro de unidade). Uso real continua dependendo do
aceite do diretor (G5) e, na vibração, do responsável técnico.

## Números (antes → depois)
| Produto | Antes | Depois |
|---|---|---|
| proposta-comercial | 28/28 | **35/35** (+7 regressões) |
| vibracao-piso | 20/20 | **27/27** (+7 regressões) |
| organizador-leads | golden 28/28, adv. 9/9 | golden **28/28** (congelado), adv. 9/9 + **13/13** novos |
| radar-pncp (novo) | — | **17/17** mock sem rede + 1 chamada real validada |

## 1. Proposta comercial — APROVADO COM CORREÇÕES
Achados da sondagem e correções:
1. **GRAVE — itens como gerador gerava proposta vazia com Total
   R$ 0,00** (validação consumia o iterável; calculadora recebia []).
   → Itens materializados em lista antes de validar; dict/texto → erro.
2. `condicoes` como dict era aceito em silêncio (virava as chaves).
   → Erro explícito, como já era para texto único.
3. Preço unitário com 3 casas (R$ 10,005) era exibido arredondado
   (R$ 10,01): 100 × exibido ≠ total do item. → Preço unitário exibido
   exato (mín. 2 casas); total continua vindo da calculadora.
4. `formatar_brl("1e30")` levantava `InvalidOperation`, não `ValueError`.
   → Erro claro de faixa.
5. Separador Unicode U+2028 no cliente furava a trava de "uma linha só"
   (forja de linha em alguns renderizadores). → Controles/separadores
   Unicode (Cc/Cf/Zl/Zp) rejeitados em todos os campos de texto.
6. Descrição com espaços sobrando era exibida crua (o valor limpo era
   descartado). → Descrição limpa é a exibida.
7. `canal="WhatsApp"` errava (vibração já normalizava uso). → Canal
   normalizado (caixa/espaço).
Limitações que ficam (documentadas, sem correção forçada): asterisco no
nome do cliente ainda pode negritar trecho da saudação no WhatsApp
(não forja linha de total); quantidade "2,5" com vírgula é rejeitada
pela calculadora (formato de entrada é decimal com ponto); validade
sem teto; BDI/desconto com valor R$ 0,00 não ganham linha.

## 2. Vibração de piso — APROVADO COM CORREÇÕES (só cross-check)
1. **GRAVE — I em cm⁴ sem converter aprovava em silêncio:**
   `verificar(200e9, 8000, 305, 7, "academia_repetitiva")` devolvia
   f=73.423 Hz, `atende=True`, sem nenhum alerta. É o erro de unidade
   perigoso (o que aprova). → Saída ganha `alertas` de plausibilidade
   (E, I, m, L e f>50 Hz implausível p/ piso): não aprova nem reprova,
   manda conferir unidade. Caso oráculo não gera alerta falso (testado).
2. Overflow/underflow intermediário: E=I=m=1e308 (f finito ~1,57e154)
   errava; underflow devolvia f=0,0 em silêncio. → Cálculo em domínio
   log; f não finito ou ≤0 → erro claro de unidades.
3. `E_GPa_para_Pa(1e308)` devolvia `inf` em silêncio. → Helpers validam
   o resultado.
4. Uso "ritmica repetitiva"/"residencial-escritorio" errava (só í/á
   eram tratados). → Normalização completa (acento/caixa/espaço/hífen).
Limitações que ficam: limites 3/4/6/8 Hz vêm de literatura que cita a
NBR 8800:2008, não do texto da norma vigente; deslocamento (20/9/5 mm)
não verificado; viga isolada biapoiada = triagem, nunca projeto/laudo;
alertas são heurística larga de triagem, não critério normativo.
**Nunca apresentar como aprovação de obra.**

## 3. Organizador de leads — APROVADO COM CORREÇÕES
1. **Negação de humano virava humano:** "Não quero falar com uma
   pessoa, prefiro mensagem. Quanto custa?", "Não me liga, manda o
   orçamento", "Não precisa ligar para mim, só quero o preço" →
   todos `humano`. → Negação cancela só o termo negado;
   "não quero robô" continua `humano` (testado).
2. "Não vou contratar agora, é só uma dúvida" → `orcamento` (empate).
   → Negação de contratar zera orçamento; simétrico p/ suporte
   ("não é suporte/problema" zera suporte).
3. Vocabulário geral faltando caía em `sem_info`: "Preciso de
   suporte", "reparo", "quebrado/defeito", "goteira" (suporte);
   "Fazem mezanino?", "trabalham com estrutura metálica?",
   "instalar cobertura" (orçamento). → Sinais gerais adicionados,
   golden congelado intacto (28/28, sem_info 7/7).
Limitações que ficam: "Reclamação sobre o orçamento" → `orcamento`
pela regra de empate da SPEC (o golden difícil depende dela) — revisão
humana decide; "Quero um mezanino de 50m2" e erro de digitação
("orsamento") → `sem_info` (não chutar, por desenho); golden do autor
das regras = trava de regressão, **não** acurácia de campo.

## 4. Radar PNCP v0 (novo, nesta frente)
Investigação: API pública de consultas do PNCP sem cadastro/chave;
`GET /v1/contratacoes/publicacao` (dataInicial/dataFinal yyyyMMdd,
modalidade obrigatória, uf/tamanhoPagina opcionais); **sem parâmetro
de palavra** — filtro local em `objetoCompra`. Cliente somente leitura
(só GET, só pncp.gov.br, sem retry, timeout, teto de páginas com
`truncado` explícito, dedup, janelas ≤30 dias), modalidades padrão
4/5/6/8 (obras/engenharia). Testes 17/17 com mock, sem rede.
**1 chamada real de leitura pública** (25/12/2026, pregão eletrônico,
UF RJ, 18–25/12/2026, página 1): HTTP 200, 10 registros,
totalPaginas=15, campos conferem com a SPEC; nenhum dado pessoal
gravado (`usuarioNome` da API não é extraído). Detalhe em
`radar-pncp/SPEC.md`. UFs/palavras definitivas = decisão do diretor.

## Pendências do diretor
Aceite G5 dos 4 produtos; conta real como oráculo da proposta;
conferir edição vigente da NBR 8800 e critério de deslocamento;
casos reais anonimizados p/ leads; UFs/palavras/modalidades do radar.
