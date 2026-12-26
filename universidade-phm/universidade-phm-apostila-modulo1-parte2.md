# Universidade PHM — Apostila do Módulo 1, Parte 2
## Python aplicado ao PHM e ao R11: Dicionários/JSON, For Loops, While, Funções, POO (noções), Bibliotecas e Arquivos

**Para:** Paulo, diretor do Sistema PHM
**Origem:** macrolotes 01–02 da formação Asimov acompanhados pelo Mestre em 24/12/2026
**Natureza deste material:** apostila própria do PHM. Os conceitos são explicados com palavras e exemplos criados para a nossa realidade de obra, vendas, escritório e indústria. Nada aqui reproduz texto, slides ou código proprietário do curso.

**Para quem é:** para o Paulo, engenheiro mecânico que nunca estudou programação e quer dominar o básico para entender o que está acontecendo, sem ficar boiando. Nível iniciante absoluto: nenhum termo técnico aparece sem explicação, e cada conceito vem com uma analogia de obra ou de fábrica. A ideia não é virar programador; é enxergar a lógica por trás do que a equipe e as IAs constroem, para decidir com segurança.

**Como ler:** um capítulo por vez, sem pressa. Os códigos são para olhar e reconhecer as peças, não para decorar. Os exercícios são de dois minutos e servem para fixar a ideia, não para provar nada. Esta parte continua a Parte 1 (Variáveis, Operadores, If Else e Listas): lá a ficha do cliente nasceu; aqui ela ganha ficha completa, fila automática, regra reutilizável e memória em arquivo.

---

## Registro honesto de como as aulas foram acompanhadas

Transparência antes do conteúdo, como manda o protocolo PHM. O player do curso travou em 0:00 neste navegador: o play não avançava e o áudio não era legível. Portanto, **nenhuma aula desta parte foi assistida integralmente** e nenhuma foi marcada como concluída por vídeo. O acompanhamento foi por legendas amostradas quando carregaram, quadro inicial da aula, estrutura do módulo e quizzes corrigidos pela plataforma.

| Aula | Como foi acompanhada | Situação |
|---|---|---|
| Dicionários (JSON) (5:36) | Legendas amostradas em vários pontos; quiz 5/5 | Lida com quiz aprovado |
| For Loops (14:29) | Quadro inicial e estrutura; quiz 5/5 | Lida com quiz aprovado |
| While (3:35) | Quadro inicial e legenda inicial; quiz 5/5 | Lida com quiz aprovado |
| Funções (12:48) | Quadro inicial e legenda inicial; quiz 5/5 | Lida com quiz aprovado |
| Programação Orientada a Objetos (16:22) | Quadro inicial e legenda inicial; quiz 5/5 feito no lote seguinte | Lida com quiz aprovado |
| Trabalhando com bibliotecas (13:16) | Quadro inicial e legenda inicial | Lida |
| Acessando e modificando arquivos (8:48) | Quadro inicial | Lida |

Progresso oficial do curso após o fechamento: 11 de 26 itens (só avaliações concluídas; vídeos não marcados, para não declarar assistido o que não foi). Os conceitos abaixo são fundamentos públicos da linguagem Python, validados pelos quizzes e, principalmente, pelos códigos próprios testados nesta apostila. Onde o vídeo não foi visto, não afirmamos que foi. Quando o player funcionar, vale rever as aulas longas (For Loops, Funções e POO).

---

## Capítulo 1 — Dicionários e JSON: a ficha completa do cliente

### A ideia em uma frase
Dicionário é uma ficha com campos nomeados: cada informação tem uma etiqueta (a **chave**) e um conteúdo (o **valor**).

**Analogia do escritório:** na Parte 1, a variável era uma caixa etiquetada e a lista era a fila de ordens de serviço. O dicionário é a **ficha cadastral completa** do cliente, daquelas com campos impressos: Nome: ___, Origem: ___, Telefone: ___. Você não procura "o terceiro item da ficha"; você procura pelo nome do campo. É exatamente assim que o computador guarda um lead, um pedido ou uma peça do R11.

Em Python, a ficha se escreve entre chaves, com dois pontos separando etiqueta e conteúdo:

```python
lead = {"nome": "Exemplo A", "origem": "indicação", "score": 85}
print(lead["nome"])   # lê o campo nome
lead["status"] = "novo"  # acrescenta um campo novo à ficha
print(lead)
```

Saída:

```text
Exemplo A
{'nome': 'Exemplo A', 'origem': 'indicação', 'score': 85, 'status': 'novo'}
```

### O cuidado mais importante: campo que falta
Na vida real, ficha vem incompleta: o cliente não informou o telefone, a obra não tem prazo definido. Se o programa procurar um campo que não existe do jeito direto, ele **quebra** com erro. A forma segura é o `.get()`, que lê assim: "pegue o campo score; se não tiver, considere zero".

```python
lead_sem_score = {"nome": "Exemplo C", "origem": "site"}
print(lead_sem_score.get("score", 0))  # não quebra: devolve 0
```

Saída: `0`

Guarde esta frase, Paulo: **dado do mundo real sempre vem faltando pedaço; programa bom não quebra por isso, ele assume um valor seguro e segue.**

### E o JSON?
**JSON** (lê-se "djeisson") é o mesmo formato de ficha, escrito em texto, para viajar entre sistemas. Quando o PHM conversa com outra plataforma — uma API, um agente, uma planilha online — a ficha viaja como JSON. Dicionário é a ficha dentro do programa; JSON é a ficha no envelope, pronta para enviar. No Capítulo 7 você verá a conversão dos dois lados.

### O que isso muda no PHM/R11
Lead, cliente, tarefa, peça de aço, solicitação ao agente: tudo vira ficha com campos nomeados. É o formato natural da memória estruturada dos agentes e das mensagens entre plataformas. Quem entende dicionário entende 80% do que trafega entre sistemas.

**Exercício de 2 minutos:** monte mentalmente a ficha de uma viga do R11: quais campos ela teria? (perfil, comprimento, peso, status de fabricação...). Se faltar o peso, qual valor seguro o programa deveria assumir — ou ele deveria avisar em vez de assumir?

---

## Capítulo 2 — For Loops: passar a fila inteira, um por um

### A ideia em uma frase
**For** é a ordem "para cada item da fila, faça isto" — o computador repete o mesmo trabalho item a item, sem esquecer nenhum e sem cansar.

**Analogia da fábrica:** é o inspetor de qualidade na esteira. Cada peça passa na frente dele; ele confere, carimba e separa as aprovadas para a caixa ao lado. Ele não precisa saber quantas peças vêm: a esteira acaba, o trabalho acaba. O for é esse inspetor.

```python
fila = ["Exemplo A", "Exemplo B", "Exemplo C"]
for nome in fila:
    print("Conferindo:", nome)
```

Saída:

```text
Conferindo: Exemplo A
Conferindo: Exemplo B
Conferindo: Exemplo C
```

### Duas ferramentas do inspetor
- **enumerate** — além do item, entrega a posição dele na fila (0, 1, 2...). Lembre da Parte 1: a contagem começa no zero. Serve para o relatório dizer "o lead número 0 foi aprovado", sem perder a referência.
- **append** — joga o item aprovado na caixa das aprovadas (a lista nova que vai se formando).
- **continue** — "este item não serve, pula para o próximo" sem parar a esteira. É como descartar a peça defeituosa e seguir inspecionando.

Juntando com o capítulo anterior, a fila de fichas se processa sozinha:

```python
fila = [
    {"nome": "Exemplo A", "score": 85},
    {"nome": "Exemplo B", "score": 40},
    {"nome": "Exemplo C"},  # ficha incompleta, sem score
]
aprovados = []
for posicao, lead in enumerate(fila):
    if lead.get("score", 0) < 70:
        continue  # não atingiu o critério: pula, sem quebrar
    aprovados.append((posicao, lead["nome"]))
print("Aprovados:", aprovados)
```

Saída: `Aprovados: [(0, 'Exemplo A')]`

Repare: a ficha incompleta (Exemplo C) não quebrou nada, graças ao `.get()` do Capítulo 1. As peças se encaixam.

### O que isso muda no PHM/R11
Toda fila do PHM — leads para retomar, mensagens para responder, itens de orçamento para conferir, resultados de uma busca — se processa com for. É o motor de qualquer automação em lote: o trabalho que você faria conferindo um por um na planilha, o programa faz em segundos, do mesmo jeito, sem pular linha por distração.

**Exercício de 2 minutos:** pense numa conferência que você faz item a item hoje (orçamentos abertos, pedidos em aberto). Qual é o critério de aprovação do inspetor? O que acontece com o item reprovado: descarta, ou vai para outra caixa?

---

## Capítulo 3 — While: repetir enquanto a condição valer, com teto

### A ideia em uma frase
**While** (lê-se "uáile", significa "enquanto") é a ordem "repita isto enquanto a condição for verdadeira" — usado quando não sabemos quantas voltas serão necessárias.

**Analogia da obra:** é o ajudante tentando falar com o fornecedor no telefone: "tenta de novo enquanto não atender". Diferente da esteira do for, aqui ninguém sabe se atende na primeira, na terceira ou nunca. Por isso o while exige um **teto**: "tenta no máximo três vezes e desiste, me avisa". Sem teto, o ajudante fica ligando para sempre — e o programa trava num **loop infinito**, girando sem sair do lugar. É o erro clássico desta aula, e o mais importante de reconhecer.

```python
tentativas = 0
confirmado = False
respostas = [False, False, True]  # simulação: atende na terceira
while tentativas < 3 and not confirmado:
    confirmado = respostas[tentativas]
    tentativas += 1  # conta a tentativa: é o que garante a parada
print(f"Confirmado: {confirmado} em {tentativas} tentativas")
```

Saída: `Confirmado: True em 3 tentativas`

As duas proteções estão na primeira linha do while: **teto de tentativas** (`tentativas < 3`) e **condição de sucesso** (`not confirmado`). E dentro do bloco, o contador anda (`tentativas += 1`): sem essa linha, o teto nunca chega e o programa trava. Quando a equipe mostrar um while, sua pergunta de diretor é uma só: **"o que garante que isso para?"**

### For ou While? A regra prática
- Sabe a fila inteira de antemão (lista de leads, itens do orçamento)? **For.**
- Depende de resposta do mundo (atendeu? confirmou? o status mudou?)? **While com teto.**

### O que isso muda no PHM/R11
Tentativa de envio de mensagem, espera de confirmação de outra plataforma, consulta repetida de status: tudo isso é while com teto. Automação sem teto é risco operacional — pode travar, pode gerar custo repetindo chamada paga, pode encher o cliente de mensagem. Teto e registro de tentativas são regra do PHM a partir daqui.

**Exercício de 2 minutos:** numa automação de cobrança, quantas tentativas fazem sentido antes de escalar para um humano? Esse número é decisão sua, de diretor — o código só obedece.

---

## Capítulo 4 — Funções: o procedimento padrão da fábrica

### A ideia em uma frase
**Função** é um procedimento com nome: recebe uma entrada, faz a transformação e devolve uma saída — igual toda vez que é chamado.

**Analogia da fábrica:** é a **instrução de trabalho afixada na parede** da célula de produção: "para classificar uma peça, meça isto, compare com o limite, carimbe aprovado ou reprovado". Qualquer operador segue e o resultado é o mesmo. Sem instrução afixada, cada um faz do seu jeito e a qualidade varia. Função é a instrução afixada do programa.

Toda função tem três partes: **entrada** (os dados que ela recebe, chamados parâmetros), **transformação** (o trabalho) e **saída** (o que ela devolve, com a palavra `return`). Quem chama a função não precisa saber como ela trabalha por dentro — só o que entra e o que sai. Isso se chama **contrato**, e é a palavra mais importante do capítulo.

```python
def classificar_lead(lead, limiar=70):
    return "quente" if lead.get("score", 0) >= limiar else "frio"

print(classificar_lead({"nome": "Exemplo A", "score": 85}))
print(classificar_lead({"nome": "Exemplo B", "score": 40}))
print(classificar_lead({}))  # ficha vazia: não quebra
```

Saída:

```text
quente
frio
frio
```

Detalhes que valem ouro:
- `def` é a palavra que define a função; `classificar_lead` é o nome do procedimento — nome claro é metade da qualidade.
- `limiar=70` é um **valor padrão**: se ninguém informar o limite, vale 70. Se o diretor mudar a régua, chama com outro número, sem reescrever o procedimento.
- Sem `return`, a função devolve "nada" (em Python, `None`). Procedimento que não devolve resultado é como inspeção sem carimbo: trabalhou, mas ninguém sabe o veredito.

### Testar o procedimento: a fronteira
Procedimento bom se testa **na fronteira** do critério: um ponto abaixo, no limite exato e um acima. Se a régua é 70, testamos 69, 70 e 71. É a mesma lógica de conferir a balança com peso-padrão antes de confiar nela.

```python
assert classificar_lead({"score": 69}) == "frio"
assert classificar_lead({"score": 70}) == "quente"
assert classificar_lead({"score": 71}) == "quente"
print("Fronteira conferida: 69 frio, 70 e 71 quente")
```

Saída: `Fronteira conferida: 69 frio, 70 e 71 quente`

A palavra `assert` é o **carimbo de conferência**: "afirmo que isto tem que ser verdade; se não for, pare e grite". É a proteção contra o erro mais perigoso de todos, que aparece no Capítulo 6: o programa que roda, não quebra, mas entrega resultado errado em silêncio.

### O que isso muda no PHM/R11
Cada ferramenta de um agente de IA é, por baixo, uma função com contrato: entra um pedido bem definido, sai um resultado bem definido. Quando o SCC/MEC ou a equipe propuser uma automação, sua pergunta é: **"qual é o contrato — o que entra, o que sai, e onde estão os testes de fronteira?"** Quem responde isso com clareza, construiu direito.

**Exercício de 2 minutos:** escolha uma regra da empresa (desconto máximo, prazo de retorno, margem mínima). Ela tem fronteira clara? O que acontece exatamente no limite: aprova ou não aprova?

---

## Capítulo 5 — POO (noções): o molde e a peça

### A ideia em uma frase
**Programação Orientada a Objetos (POO)** é organizar o programa em **moldes** (classes) que geram **peças** (objetos), cada peça guardando seus próprios dados e sabendo fazer suas próprias tarefas.

**Analogia da fábrica:** a classe é o **molde de injeção** ou o **gabarito de furação**: define a forma uma vez. Cada objeto é uma peça saída do molde: todas têm o mesmo formato, mas cada uma tem seu número de série, sua data, seu estado. Mudar o molde muda as próximas peças; mexer numa peça não altera as outras.

```python
class Lead:
    def __init__(self, nome, origem):
        self.nome = nome
        self.origem = origem
        self.tentativas = 0

    def registrar_contato(self):
        self.tentativas += 1
        return f"{self.nome}: contato nº {self.tentativas} registrado"

a = Lead("Exemplo A", "indicação")
b = Lead("Exemplo B", "instagram")
print(a.registrar_contato())
print(a.registrar_contato())
print(b.registrar_contato())  # B não foi afetado pelos contatos de A
```

Saída:

```text
Exemplo A: contato nº 1 registrado
Exemplo A: contato nº 2 registrado
Exemplo B: contato nº 1 registrado
```

Traduzindo as peças novas, sem medo:
- `class Lead:` — "vou definir o molde chamado Lead".
- `__init__` — o momento em que a peça sai do molde: é ali que ela recebe nome e origem e nasce com zero tentativas.
- `self` — "eu, esta peça aqui". `self.nome` é "o meu nome", diferente do nome da peça vizinha. É por isso que os contatos de A não vazam para B: cada objeto guarda o seu estado.
- `registrar_contato` — uma tarefa que a própria peça sabe fazer (uma função dentro do molde, chamada de **método**).

### Precisa dominar isso agora?
Não. Para o seu objetivo — entender o que está acontecendo — basta reconhecer o desenho: **molde, peça, estado próprio, tarefas próprias**. Quando um agente tiver "memória de cada cliente separada", é este desenho trabalhando. Dicionário (Capítulo 1) guarda a ficha; objeto guarda a ficha **e** sabe agir sobre ela.

### O que isso muda no PHM/R11
Lead, cliente, conversa, agente, ordem de serviço: tudo que tem identidade própria e histórico próprio pede esse desenho. A pergunta de diretor aqui é: **"o estado de um cliente pode vazar para outro?"** Se a resposta do desenho for "não, cada objeto guarda o seu", está certo.

**Exercício de 2 minutos:** pense na ficha de uma obra: quais dados são do molde (toda obra tem) e quais são da peça (só aquela obra tem)?

---

## Capítulo 6 — Bibliotecas: não reinventar a roda, conferir a procedência

### A ideia em uma frase
**Biblioteca** é um conjunto de procedimentos prontos, feitos por outros, que o programa traz para dentro com a palavra `import` — em vez de fabricar tudo do zero.

**Analogia da indústria:** você não funde o próprio parafuso nem fabrica o próprio rolamento: compra de fornecedor conhecido, com especificação e procedência. Biblioteca é componente comprado. E vale a mesma regra de compra: **origem conhecida, especificação conferida, nada de peça sem procedência em estrutura que importa.**

Python já vem com uma caixa de ferramentas padrão (a **biblioteca padrão**), sem instalar nada. Três ferramentas dela já apareceram no nosso trabalho:

- `json` — converte ficha (dicionário) em texto JSON e de volta (Capítulo 7).
- `secrets` — gera códigos secretos de verdade (senhas temporárias, tokens de acesso).
- `os` — conversa com o sistema: pastas, arquivos e as chamadas **variáveis de ambiente**, que é onde moram as chaves secretas.

### Segredo não mora no código
Regra de segurança que veio deste lote e já é lei no PHM: **chave secreta nunca é escrita dentro do programa** nem guardada junto com ele. Ela mora fora, numa variável de ambiente, e o programa lê na hora de usar. Se a chave faltar, o programa deve **parar na subida, com erro claro** — isso se chama *fail-fast*, "falhar rápido": melhor nem ligar a máquina do que ligar sem o sensor de segurança.

```python
import os, secrets

# Token secreto gerado do jeito certo (nunca com sorteio comum)
token = secrets.token_urlsafe(32)
print("Token gerado, tamanho:", len(token))

# Fail-fast: sem a chave no ambiente, para com erro claro, sem vazar segredo
os.environ.pop("PHM_CHAVE_EXEMPLO", None)
try:
    chave = os.environ["PHM_CHAVE_EXEMPLO"]
except KeyError:
    print("Fail-fast OK: erro imediato e claro, sem chave em log")
```

Saída:

```text
Token gerado, tamanho: 43
Fail-fast OK: erro imediato e claro, sem chave em log
```

Dois detalhes de diretor:
- Para senha e token, usa-se a ferramenta `secrets`, feita para isso. Sorteio comum (a ferramenta `random`) é para jogo e simulação: é previsível para quem sabe olhar, e segredo previsível não é segredo.
- O erro acima **não mostra chave nenhuma** — só avisa que falta. Log que vaza segredo é vazamento, não registro.

### O erro invisível, o mais perigoso
Deste mesmo lote veio a lição que amarra com o `assert` do Capítulo 4: erro que quebra o programa é chato, mas honesto — ele grita e mostra onde foi. **Erro invisível é o perigoso: o programa roda, entrega número, e o número está errado.** Numa planilha de orçamento ou num cálculo do R11, isso é prejuízo silencioso. A defesa é teste de saída: conferir o resultado contra casos conhecidos antes de confiar. Rodou não significa certo; **conferiu, significa certo.**

### O que isso muda no PHM/R11
Toda automação do PHM passa a ter três perguntas de aceitação: de onde veio cada biblioteca (procedência e licença), onde moram os segredos (fora do código, com fail-fast) e onde estão os testes de saída (contra o erro invisível). Sem essas três respostas, não entra em produção.

**Exercício de 2 minutos:** pense numa chave que a empresa usa hoje (senha de sistema, acesso de banco). Ela está escrita em algum lugar junto com o que ela protege? Quem tem acesso a esse lugar?

---

## Capítulo 7 — Arquivos: a memória que não some ao desligar

### A ideia em uma frase
Guardar em **arquivo** é tirar a informação da memória temporária do programa e escrever no disco, para ela continuar existindo depois que o programa fecha.

**Analogia do escritório:** enquanto o programa roda, os dados vivem na mesa de trabalho: organizados, mas some tudo quando a mesa é limpa no fim do dia. Arquivo é o **arquivador de aço**: o que foi guardado lá continua lá amanhã, e qualquer pessoa autorizada pode abrir e conferir. Automação sem arquivo é conversa sem ata: aconteceu, mas ninguém prova nem retoma.

O jeito seguro de abrir arquivo em Python usa a palavra `with`, que garante o fechamento correto mesmo se algo der errado no meio — como a porta do arquivador que se fecha sozinha, sem depender de alguém lembrar.

Juntando tudo que a apostila construiu — ficha, fila, função, biblioteca e arquivo — nasce o esqueleto que já está testado no PHM: classificar a fila de leads e guardar o resultado, uma ficha por linha, num arquivo chamado **JSONL** (JSON em linhas: cada linha é uma ficha completa, fácil de acrescentar e de reler).

```python
import json, os, tempfile

def classificar_lead(lead, limiar=70):
    return "quente" if lead.get("score", 0) >= limiar else "frio"

fila = [
    {"nome": "Exemplo A", "origem": "indicação", "score": 85},
    {"nome": "Exemplo B", "origem": "instagram", "score": 40},
    {"nome": "Exemplo C", "origem": "site"},
]
for lead in fila:
    lead["status"] = classificar_lead(lead)

# Guarda uma ficha por linha (JSONL) e relê para conferir
with tempfile.TemporaryDirectory() as pasta:
    caminho = os.path.join(pasta, "leads.jsonl")
    with open(caminho, "w", encoding="utf-8") as arquivo:
        for lead in fila:
            arquivo.write(json.dumps(lead, ensure_ascii=False) + "\n")
    with open(caminho, encoding="utf-8") as arquivo:
        lidos = [json.loads(linha) for linha in arquivo]

print("Fichas relidas:", len(lidos))
print("Quentes:", sum(1 for l in lidos if l["status"] == "quente"))
```

Saída:

```text
Fichas relidas: 3
Quentes: 1
```

Traduzindo as peças novas:
- `json.dumps` — "transforma a ficha em texto JSON" (o envelope do Capítulo 1). `ensure_ascii=False` é o cuidado para o texto sair com acento legível: "indicação", não código estranho.
- `json.loads` — o caminho de volta: texto vira ficha de novo.
- `"w"` significa escrever (do inglês *write*); sem ele, o arquivo abre só para leitura. `encoding="utf-8"` é o padrão de acentos — sem declarar, o acento pode virar símbolo quebrado.
- A pasta temporária do exemplo é só para o teste não deixar lixo: no uso real, o arquivo mora numa pasta do PHM, com nome e data, como documento de obra.

### O método que vale mais que o código
Deste lote ficou também um método de trabalho com IA, que já é regra nossa: **pedir o código à IA, exigir a explicação dele e testar antes de usar.** Código que ninguém entende é caixa-preta; no PHM, caixa-preta não decide nada que importa. Esta apostila é exatamente esse método em ação: cada código aqui foi executado e conferido antes de chegar a você.

### O que isso muda no PHM/R11
Arquivo bem guardado é memória, auditoria e ponte entre plataformas: o que um agente registrou, outro lê; o que foi decidido, fica provado. A pergunta de diretor: **"se o programa desligar agora, o que se perde?"** Se a resposta for "nada importante, está tudo em arquivo conferido", o desenho está certo.

**Exercício de 2 minutos:** qual informação da empresa hoje vive só "na mesa" de alguém — na cabeça, no WhatsApp pessoal, numa planilha sem cópia? Essa é a primeira candidata a virar arquivo do PHM.

---

## Capítulo 8 — O projeto até aqui: a ficha que anda sozinha

Juntando as Partes 1 e 2, o PHM já tem um esqueleto completo e testado, com dados fictícios:

1. **Variável e lista** (Parte 1) — a ficha nasce e a fila se forma.
2. **Operadores e If Else** (Parte 1) — a regra de prioridade decide com motivo explicado.
3. **Dicionário** — a ficha fica completa, com campos nomeados e proteção contra campo faltante.
4. **For** — a fila inteira é processada, item a item, sem esquecer nenhum.
5. **While com teto** — a tentativa de contato repete com limite e nunca trava.
6. **Função com contrato** — a regra vira procedimento padrão, testado na fronteira.
7. **Bibliotecas com procedência** — segredo fora do código, fail-fast, token do jeito certo.
8. **Arquivo JSONL** — o resultado fica guardado, relido e conferido: memória que não some.

Os códigos-base são `phm-macrolote-01-esqueleto-leads.py` e `phm-macrolote-02-testes.py`, executados e aprovados nos testes (fronteira 69/70/71, ficha vazia sem quebrar, retry parando no teto, arquivo relido com a contagem certa). É pouco código, mas é a **espinha dorsal** de qualquer automação ou agente que o PHM construir: entra ficha, processa fila, decide por regra testada, guarda em arquivo auditável. O R11 entra nessa mesma espinha quando a ficha for de peça, de carga ou de verificação — sempre lembrando: conferência automatizada apoia, mas **não substitui dimensionamento normativo nem responsabilidade do engenheiro**.

---

## Vale o diretor assistir?

Seguindo o critério combinado — seu tempo vale onde muda decisão:

- **Não precisa assistir:** Dicionários, For, While, Funções e Arquivos são fundamentos. Esta apostila e o vídeo entregam o que você precisa para acompanhar e cobrar a equipe.
- **Vale uma olhada quando o player funcionar:** POO, se um dia quiser ver o molde virando peça na tela (16 minutos, só pela intuição visual). Não é obrigação.
- **Vale seu tempo de verdade, nos próximos lotes:** MCP (como os agentes se conectam às ferramentas), memória de agentes, automação agendada e os projetos práticos. É onde você decide arquitetura: o que conectar, o que automatizar, o que nunca automatizar.

Em cada relatório de macrolote, eu separo a listinha curta de "aulas que valem 20 minutos do diretor", com o porquê. O resto é comigo.

---

## Glossário rápido (Parte 2)

| Termo | Em português claro |
|---|---|
| Dicionário | Ficha com campos nomeados: etiqueta (chave) e conteúdo (valor) |
| Chave / valor | O nome do campo / o que está guardado nele |
| `.get()` | Ler campo com segurança: se faltar, usa um valor padrão e não quebra |
| JSON | A ficha escrita em texto, para viajar entre sistemas |
| JSONL | Arquivo com uma ficha JSON por linha |
| For | "Para cada item da fila, faça isto" — repete item a item |
| enumerate | Percorrer a fila sabendo a posição de cada item |
| append | Jogar o item na caixa (lista) que está se formando |
| continue | Pular este item e seguir para o próximo, sem parar |
| While | "Repita enquanto a condição valer" — exige teto para não travar |
| Loop infinito | Repetição sem parada: o programa gira para sempre |
| Função | Procedimento com nome: entrada, transformação, saída |
| Parâmetro | O dado que a função recebe na entrada |
| return | A saída que a função devolve a quem chamou |
| Contrato | O combinado do que entra e do que sai de uma função/ferramenta |
| assert | Carimbo de conferência: se não for verdade, para e grita |
| Classe / objeto | O molde / a peça saída do molde, com estado próprio |
| Método | Tarefa que o próprio objeto sabe fazer |
| Biblioteca | Conjunto de procedimentos prontos, trazido com `import` |
| import | "Traz essa caixa de ferramentas para dentro do programa" |
| Variável de ambiente | Gaveta do sistema onde moram segredos, fora do código |
| Fail-fast | Falhar rápido e claro na subida, em vez de ligar sem segurança |
| Token | Código secreto temporário que prova identidade/acesso |
| Erro invisível | Programa roda e entrega resultado errado em silêncio — o mais perigoso |
| `with` | Abrir arquivo com fechamento garantido, como porta que fecha sozinha |
| encoding utf-8 | O padrão que preserva acentos no texto guardado |

---

## Fechamento

Paulo, repare no caminho: na Parte 1 você aprendeu a dar nome às coisas, comparar, decidir e enfileirar. Nesta Parte 2, a ficha ficou completa, a fila anda sozinha, a regra virou procedimento testado, o segredo saiu do código e o resultado ganhou memória em arquivo. Isso não é "curso de programação": é o **vocabulário de comando** para você olhar qualquer automação do PHM e perguntar as quatro perguntas certas — qual é a ficha, qual é a regra, onde estão os testes, onde fica guardado.

Nos próximos lotes vêm MCP, memória de agentes e automação: aí o assunto deixa de ser a peça e passa a ser a **fábrica inteira funcionando junta**. Você já tem a base para acompanhar essa conversa sem boiar — que era exatamente o objetivo.
