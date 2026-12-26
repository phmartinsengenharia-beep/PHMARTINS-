# Universidade PHM — Apostila do Módulo 1, Parte 1
## Python aplicado ao PHM e ao R11: Variáveis, Operadores, If Else e Listas

**Para:** Paulo, diretor do Sistema PHM
**Origem:** ciclos 01–02 da formação Asimov acompanhados pelo Mestre em 24/12/2026
**Natureza deste material:** apostila própria do PHM. Os conceitos são explicados com palavras e exemplos criados para a nossa realidade de obra, vendas, escritório e indústria. Nada aqui reproduz texto, slides ou código proprietário do curso.

**Para quem é:** para o Paulo, engenheiro mecânico que nunca estudou programação e quer dominar o básico para entender o que está acontecendo, sem ficar boiando. Nível iniciante absoluto: nenhum termo técnico aparece sem explicação, e cada conceito vem com uma analogia de obra ou de fábrica. A ideia não é virar programador; é enxergar a lógica por trás do que a equipe e as IAs constroem, para decidir com segurança.

**Como ler:** um capítulo por vez, sem pressa. Os códigos são para olhar e reconhecer as peças, não para decorar. Os exercícios são de dois minutos e servem para fixar a ideia, não para provar nada.

---

## Registro honesto de como as aulas foram acompanhadas

Transparência antes do conteúdo, como manda o protocolo PHM:

| Aula | Como foi acompanhada | Situação |
|---|---|---|
| Uma nova abordagem para aprender programação (3:20) | Legendas e estrutura; marcada como concluída na plataforma | Percorrida |
| Como este curso está estruturado (5:18) | Legendas e estrutura; o player não avançou o áudio | Lida, não assistida integralmente |
| Variáveis (9:18) | Tela do notebook da aula e estrutura; o player não avançou o áudio | Lida, não assistida integralmente |
| Operadores (9:53) | Legendas e tela em intervalos; concluída na plataforma; quiz 5/5 | Lida com quiz aprovado |
| If Else (7:34) | Player travado em 0:00; quadro inicial, estrutura e quiz 5/5 | **Não assistida** — pendente de rever quando o player carregar |
| Listas (8:37) | Player travado em 0:00; quadro inicial, estrutura e quiz 5/5 | **Não assistida** — pendente de rever quando o player carregar |

Progresso registrado do curso na ocasião: 4 de 26 aulas (15%). Os conceitos abaixo são fundamentos públicos da linguagem Python, validados pelos quizzes e, principalmente, pelos códigos próprios testados nesta apostila. Onde o vídeo não foi visto, não afirmamos que foi.

---

## Capítulo 1 — Variáveis: dar nome às coisas da obra

### A ideia em uma frase
Variável é um nome que guarda um valor para ser reutilizado depois, sem reescrever o valor toda vez.

**Analogia da fábrica:** imagine uma caixa etiquetada na prateleira do almoxarifado. A etiqueta diz "parafusos M12"; dentro, a quantidade muda conforme entra e sai material, mas a etiqueta continua a mesma e todo mundo sabe onde procurar. A variável é a etiqueta; o valor é o que está dentro da caixa naquele momento. Também serve a prancheta do mestre de obras: o campo "prazo" está sempre no mesmo lugar da folha; o que muda é o que está escrito nele.

Na obra, ninguém diz "aquela viga de 6 metros do eixo B" o dia inteiro: dá-se um nome, V1, e todos sabem do que se trata. Em Python é igual: `nome = valor`. O sinal `=` aqui não é "igualdade matemática"; é **atribuição**: guarde este valor neste nome.

### Regras práticas do PHM
1. **Nome claro vale mais que nome curto.** `valor_estimado` se entende daqui a seis meses; `v` não.
2. **Um nome, um significado.** Não reuse `prazo` para guardar ora data, ora número de dias.
3. **Tipos básicos:** texto entre aspas (`"Proposta enviada"`), número inteiro (`85000`), número com casas (`12.5`), verdadeiro/falso (`True`/`False`).
4. **f-string** monta texto com variáveis dentro: `f"Cliente: {nome}"`.

### Exemplo próprio — a ficha viva do ciclo 01
É a produção real do ciclo 01 (`phm-ciclo-asimov-01-ficha-viva.py`), com dados fictícios:

```python
def ficha(nome, origem, servico_interesse, valor_estimado, status, proxima_acao, prazo):
    print("=" * 48)
    print(f"LEAD/TAREFA : {nome}")
    print(f"Origem      : {origem}")
    print(f"Interesse   : {servico_interesse}")
    valor = f"{valor_estimado:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    print(f"Valor est.  : R$ {valor}")
    print(f"Status      : {status}")
    print(f"Próxima ação: {proxima_acao}")
    print(f"Prazo       : {prazo}")
    print("=" * 48)

ficha("Cliente Exemplo A", "Indicação", "Orçamento de estrutura metálica",
      85000, "Aguardando visita técnica", "Agendar visita", "2026-12-29")
ficha("Cliente Exemplo B", "Instagram", "Reforma de academia",
      42000, "Proposta enviada", "Cobrar retorno", "2026-12-27")
```

**O ganho comprovável:** duas fichas diferentes saem do mesmo código, mudando só os valores. É o embrião de todo relatório automático do PHM: o modelo é um só, os dados é que mudam.

### Aplicação ao R11
O mesmo padrão guarda parâmetros de cálculo com nome e unidade no nome: `vao_viga_m = 6.0`, `carga_acidental_kn_m2 = 5.0`. Quando o parâmetro muda, muda num lugar só — e o relatório inteiro acompanha. Isso é rastreabilidade, não só organização.

### Exercício rápido (2 minutos)
Crie variáveis para uma tarefa sua de amanhã — `tarefa`, `responsavel`, `prazo`, `valor_envolvido` — e imprima uma frase completa com f-string. Se a frase sair legível, você dominou o capítulo.

---

## Capítulo 2 — Operadores: transformar dado em decisão verificável

### A ideia em uma frase
Operador é o símbolo que calcula ou compara. O resultado de uma comparação é sempre **True** (verdadeiro) ou **False** (falso) — e é isso que permite ao programa decidir.

### Os três grupos que importam agora
- **Aritméticos** calculam número: `+  -  *  /` e também `//` (divisão inteira), `%` (resto) e `**` (potência). Parênteses mandam na ordem, como na matemática.
- **Comparação** devolvem True/False: `>` maior, `<` menor, `>=` maior ou igual, `<=` menor ou igual, `==` igual, `!=` diferente.
- **Lógicos** combinam condições: `and` exige tudo verdadeiro; `or` basta uma parte verdadeira; `not` inverte.

### O erro clássico que o PHM não vai cometer
`=` **atribui** (guarda valor). `==` **compara** (pergunta se é igual). Confundir os dois é como confundir "anote o peso" com "o peso confere?".

### Exemplo próprio — verificações com nome
Guarde o resultado booleano numa variável com nome claro; a ficha passa a explicar o porquê:

```python
dias_sem_contato = 9
valor_potencial = 85000
respondeu = False

vencido = dias_sem_contato >= 7
valor_alto = valor_potencial >= 50000
precisa_retomar = vencido and valor_alto and not respondeu
print(vencido, valor_alto, precisa_retomar)  # True True True
```

### Aplicação ao R11
Verificação de engenharia é comparação com critério: `flecha_mm <= flecha_limite_mm`, `utilizacao <= 1.0`. Guardar cada verificação com nome (`flecha_ok`, `resistencia_ok`) gera um relatório que mostra **qual** critério passou ou falhou — exatamente o espírito de conferência independente do PHM-001. Atenção: isso apoia a conferência; não substitui dimensionamento normativo nem responsabilidade técnica.

### Exercício rápido
Com `estoque_perfis = 14` e `minimo_estoque = 20`, escreva a comparação que responde "precisa comprar?" e guarde em `precisa_comprar`. Confira o resultado impresso.

---

## Capítulo 3 — If Else: a regra de prioridade do PHM

### A ideia em uma frase
`if` executa um bloco só quando a condição é verdadeira; `elif` testa a próxima alternativa; `else` é o caminho de quem não caiu em nenhuma. **Só o primeiro bloco verdadeiro roda** — por isso a ordem das faixas importa: teste primeiro o mais urgente.

**Analogia da obra:** é a decisão do engenheiro na frente do problema. "Se chover, a concretagem espera; senão, se o caminhão já chegou, concretamos; senão, reagendamos." Em inglês, *if* quer dizer "se", *else* quer dizer "senão", e *elif* é a junção de "senão, se". O computador faz exatamente essa conversa, na ordem escrita, e para na primeira resposta verdadeira — igual a uma árvore de decisão de obra, só que sem esquecer nenhum galho.

### Indentação é estrutura
O recuo (quatro espaços) define o que pertence a cada bloco. Errar o recuo muda a lógica ou gera erro. É o equivalente a hierarquia num organograma: quem está recuado responde a quem está acima.

### Exemplo próprio — o classificador do ciclo 02
Produção real do ciclo 02 (`phm-ciclo-asimov-02-classificador.py`), limiares fictícios aguardando os critérios reais do PHM:

```python
LIMIAR_ALTO = 50000
LIMIAR_MEDIO = 20000

def prioridade(dias_sem_contato, valor_potencial, respondeu):
    vencido = dias_sem_contato >= 7
    if vencido and valor_potencial >= LIMIAR_ALTO and not respondeu:
        return "ALTA — retomar hoje", "vencido + valor alto + sem resposta"
    elif dias_sem_contato >= 3 or valor_potencial >= LIMIAR_MEDIO:
        return "MÉDIA — retomar esta semana", "parado há 3+ dias ou valor médio/alto"
    else:
        return "BAIXA — acompanhar", "recente e valor baixo"
```

**Detalhe de projeto que vale ouro:** a função devolve o nível **e o motivo**. Classificação sem motivo é opinião; com motivo, é auditável. Esse padrão vai se repetir em agentes, automações e conferências do R11.

### Aplicação ao PHM e ao R11
- Vendas: ordem de retomada de leads do dia, sem depender de memória.
- Escritório: contas a pagar por vencimento e valor.
- Obra/R11: triagem de pendências — o que trava a próxima etapa entra primeiro. Decisão técnica continua humana; a máquina só organiza a fila e mostra o motivo.

### Exercício rápido
Mude os limiares para a sua realidade de hoje: quantos dias sem contato e qual valor fazem um lead ser "retomar hoje"? Anote os dois números — são os critérios reais que o SCC/MEC pediu no pacote do ciclo 02.

---

## Capítulo 4 — Listas: a fila de trabalho

### A ideia em uma frase
Lista é uma coleção ordenada e mutável entre colchetes: guarda vários itens do mesmo assunto e permite acrescentar sem recriar tudo.

**Analogia da fábrica:** é a fila de ordens de serviço penduradas no quadro da produção, na ordem em que chegaram. Ordem nova entra no fim da fila; a primeira é a que está na frente. Contar quantas ordens há no quadro é o `len`; conferir se uma ordem já está pendurada antes de pendurar de novo é o `in`. Ninguém joga o quadro fora para acrescentar uma ordem — acrescenta-se no fim, e é isso que o `append` faz.

### Operações essenciais
- `leads = []` cria a lista vazia.
- `leads.append(nome)` acrescenta no fim.
- `leads[0]` é o **primeiro** item — a contagem começa em zero.
- `len(leads)` conta quantos itens há.
- `nome in leads` testa se já está na lista — evita duplicar.

### Exemplo próprio — fila sem duplicar
```python
leads = []
for nome in ["Cliente Exemplo A", "Cliente Exemplo B", "Cliente Exemplo A"]:
    if nome not in leads:
        leads.append(nome)
print(len(leads), leads[0])  # 2 Cliente Exemplo A
```

Repare: o nome repetido não entra duas vezes. Em cadastro de cliente, duplicidade é retrabalho e mensagem repetida — a lista com teste de pertencimento já resolve na origem.

### Aplicação ao PHM e ao R11
- Fila de leads, de tarefas do dia, de pendências de obra.
- Lista de perfis candidatos numa otimização futura do R11: cada perfil é um item; depois, com dicionários e loops (próximo ciclo), cada item vira registro completo e a fila se percorre sozinha, gerando a ordem de ação.

### Exercício rápido
Monte a lista das suas cinco tarefas de amanhã, acrescente uma sexta com `append` e imprima `len` e a primeira da fila. Se a primeira não for a mais importante, você acabou de descobrir por que o capítulo 3 existe.

---

## Capítulo 5 — O projeto até aqui: ficha viva + classificador

Juntando os quatro capítulos, o PHM já tem um mini-sistema testado:

1. **Variáveis** guardam os dados de cada lead com nome claro.
2. **Operadores** transformam dias e valor em verificações True/False nomeadas.
3. **If/elif/else** classifica em alta, média ou baixa, sempre com motivo.
4. **Lista** mantém a fila ordenada, sem duplicados, pronta para percorrer.

Saída real do teste do ciclo 02, com três leads fictícios, um por faixa:

```text
Fila de leads: 3 | primeiro da fila: Cliente Exemplo A
- Cliente Exemplo A: ALTA — retomar hoje (vencido + valor alto + sem resposta)
- Cliente Exemplo B: MÉDIA — retomar esta semana (parado há 3+ dias ou valor médio/alto)
- Cliente Exemplo C: BAIXA — acompanhar (recente e valor baixo)
```

**Próximo ciclo (macrolote):** Dicionários/JSON, For Loops e While — cada lead vira registro com campos, a fila é percorrida automaticamente e o resultado pode ser salvo em arquivo JSON, que é a língua franca entre plataformas do ecossistema PHM.

---

## Vale o diretor assistir?

Critério: só o que muda decisão. Sintaxe, o Mestre absorve e entrega pronta.

| Conteúdo | Vale seu tempo? | Por quê |
|---|---|---|
| Variáveis, Operadores, If Else, Listas | Não | Fundamento; já convertido em código testado nesta apostila |
| Dicionários/JSON e loops | Não, por enquanto | Virão no próximo relatório, já aplicados à fila de leads |
| Funções e bibliotecas | Talvez, resumo basta | Importa saber que existem blocos reutilizáveis; detalhe é da equipe |
| APIs, MCP, memória e agentes | **Sim** | É onde você decide arquitetura: o que conecta com o quê no PHM |
| Projetos práticos dos módulos | **Sim** | Você julga se o resultado serve ao R11 e à empresa |
| Aulas marcadas "decisão do diretor" nos relatórios | **Sim** | São os 20 minutos que mudam rumo |

Regra prática: se a aula ensina **como escrever**, é do Mestre. Se ensina **o que construir e conectar**, é do diretor.

---

## Glossário curto — sem boiar

| Termo | O que é, em português claro |
|---|---|
| **Python** | A linguagem de programação usada nestes ciclos. Linguagem é o idioma em que escrevemos instruções para o computador. |
| **Código** | O conjunto de instruções escritas. Como um roteiro de montagem: passo a passo, na ordem. |
| **Script** | Um arquivo de código que executa uma tarefa. Equivale a uma ordem de serviço completa. |
| **Variável** | Caixa etiquetada: um nome que guarda um valor que pode mudar. |
| **Atribuir** | Guardar um valor numa variável. O sinal é um `=` só. |
| **String** | Texto entre aspas. O nome vem de "cadeia de caracteres"; pense numa etiqueta escrita. |
| **f-string** | Texto com espaços reservados que o programa preenche com variáveis, como formulário impresso com campos. |
| **Operador** | Símbolo que calcula ou compara: `+`, `>`, `==` e outros. |
| **Booleano** | Valor que só pode ser verdadeiro (`True`) ou falso (`False`). Como uma chave liga/desliga. |
| **Função** | Bloco de instruções com nome, reutilizável. Como um procedimento padrão da fábrica: escreve uma vez, usa sempre. |
| **If / elif / else** | "Se / senão, se / senão": a árvore de decisão do programa. |
| **Indentação** | O recuo das linhas que mostra o que pertence a cada bloco. Como a hierarquia num organograma. |
| **Lista** | Fila ordenada de itens entre colchetes. |
| **Append** | Acrescentar um item no fim da lista, como pendurar ordem nova no fim do quadro. |
| **Índice** | A posição de um item na lista. Começa em zero: o primeiro é o índice 0. |
| **Quiz** | Questionário rápido de conferência ao fim da aula. |
| **Player** | O tocador de vídeo da plataforma de aulas. |
| **JSON** | Formato de arquivo para guardar dados organizados; é a língua franca entre programas. Vem no próximo ciclo. |
| **API** | Porta de comunicação entre programas: um pede, o outro responde, em formato combinado. |
| **MCP** | Protocolo que padroniza como uma IA usa ferramentas externas. Pense num engate rápido universal. |
| **Agente de IA** | Programa com IA que não só responde: planeja passos, usa ferramentas e executa tarefas com supervisão. |

---

## Fechamento

Em dois ciclos, saímos de variáveis soltas para um classificador de prioridades com motivo auditável — pequeno, mas é o padrão de tudo que vem depois: dado nomeado, verificação explícita, decisão com motivo, fila organizada. É esse padrão, aplicado a APIs, MCP e agentes, que vai converter conhecimento em ganho comprovável de produtividade, com o R11 como prioridade absoluta.

*Universidade PHM — Módulo 1, Parte 1. Material próprio, dados fictícios, códigos testados.*
