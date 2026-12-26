# Universidade PHM — Apostila do Módulo 1, Parte 3
## Agentes, MCP, Skills e Subagentes: a fábrica inteira trabalhando junta

**Para:** Paulo, diretor do Sistema PHM
**Origem:** macrolotes 09–11 da Universidade PHM (25/12/2026) — Claude Academy oficial e curso "MCPs na prática" da Asimov, acompanhados pelo Mestre
**Natureza deste material:** apostila própria do PHM. Os conceitos são explicados com palavras e exemplos criados para a nossa realidade de obra, vendas, escritório e indústria. Nada aqui reproduz texto, slides ou código proprietário de curso algum.

**Para quem é:** para o Paulo, engenheiro mecânico que nunca estudou programação e quer dominar o básico para entender o que está acontecendo, sem ficar boiando. Nível iniciante absoluto: nenhum termo técnico aparece sem explicação, e cada conceito vem com uma analogia de obra ou de fábrica. A ideia não é virar programador; é enxergar a lógica por trás do que a equipe e as IAs constroem, para decidir com segurança.

**Como ler:** um capítulo por vez, sem pressa. Esta parte continua as Partes 1 e 2: lá a ficha do cliente nasceu, ganhou campos, fila, regra testada e memória em arquivo. Aqui o assunto deixa de ser a peça e passa a ser a **fábrica inteira**: quem executa, onde a capacidade mora, como o procedimento é guardado e como o diretor mantém o comando.

---

## Registro honesto de como as aulas foram acompanhadas

Transparência antes do conteúdo, como manda o protocolo PHM.

| Fonte | Como foi acompanhada | Situação |
|---|---|---|
| Claude Academy — MCP, Skills, Subagentes (macrolote 09) | Texto público das aulas lido, sem login | Lido; vídeos não assistidos integralmente; quiz e certificado bloqueados por conta |
| Asimov — "MCPs na prática", 18 aulas (macrolote 10) | Player travado em 0:00: estrutura, quadro inicial e comentários; 3 aulas em texto lidas por completo | Lido; nenhum vídeo assistido nem marcado por nós (2 aulas de texto marcadas automaticamente pela plataforma ao abrir) |
| Claude Academy — Build an MCP server + Claude Code (macrolote 11) | Texto público de 34 de 34 aulas lido, sem login | Lido; vídeos não assistidos integralmente; quizzes bloqueados por conta |

Portanto: **nenhuma aula desta parte foi assistida integralmente em vídeo**. O que esta apostila ensina são os conceitos, validados pela leitura e organizados com exemplos próprios do PHM. Onde o vídeo não foi visto, não afirmamos que foi.

---

## O mapa da Parte 3 em três frases

Guarde estas três frases, Paulo — elas organizam tudo o que vem depois:

1. **MCP é onde a capacidade mora** — um servidor reutilizável que qualquer cliente autorizado conecta.
2. **Skill é como fazer** — o procedimento escrito, carregado só quando precisa.
3. **Subagente é quem executa isolado** — faz o trabalho fora da sua vista e devolve só o resumo.

**Analogia da fábrica:** MCP é o **almoxarifado central com guichê padronizado**: qualquer setor pede a ferramenta do mesmo jeito, sem precisar conhecer o estoque por dentro. Skill é o **procedimento operacional padrão (POP)** afixado na parede: como montar, como conferir, como registrar. Subagente é o **encarregado de frente de serviço**: você passa a ordem, ele toca a frente com a equipe dele e volta com o relatório — você não fica olhando cada parafuso.

---

## Capítulo 1 — Agente: do atendente que responde ao encarregado que executa

### A ideia em uma frase
Um **agente** é uma IA que não só responde: ela **decide o próximo passo, usa uma ferramenta, olha o resultado e decide de novo**, até concluir a tarefa ou pedir ajuda.

**Analogia da obra:** um chatbot comum é o atendente do balcão que responde perguntas. Um agente é o encarregado: recebe a ordem "deixe a frente pronta para concretar", verifica o material, chama a equipe, confere a forma, percebe que falta espaçador, providencia, confere de novo e só então avisa "pode concretar". O ciclo é: **observar → decidir → agir → conferir → repetir**.

Na Parte 2 você viu as peças desse ciclo sem saber: a **ficha** (dicionário) é o que o agente observa; a **regra** (if/else, função com contrato) é parte da decisão; a **fila** (for/while com teto) é a repetição controlada; o **arquivo** é a memória que não some. Agente não é mágica nova: é essas peças trabalhando em ciclo, com um modelo de IA decidindo os passos que não dá para prever em regra fixa.

### O perigo que nasce junto
Quem executa pode executar errado — e rápido, e muitas vezes. Por isso, desde já, três travas de diretor:

- **Teto de passos:** agente sem limite de tentativas é while sem teto (Parte 2): gira para sempre gastando tempo e dinheiro.
- **Aprovação humana no efeito:** ler e consultar, o agente pode sozinho; **escrever, enviar, apagar, pagar** — só com aprovação de quem manda.
- **Registro de tudo:** cada ação anotada, como diário de obra. Sem registro, não há auditoria; sem auditoria, não há confiança.

**O que isso muda no PHM/R11:** quando um agente do PHM consultar documentos, montar relatório ou conferir uma lista de peças, ele estará nesse ciclo. Seu papel de diretor é definir as travas antes, não correr atrás depois.

**Exercício de 2 minutos:** pense numa tarefa repetida da sua semana (conferir pedidos, responder cliente, montar planilha). Quais passos são regra fixa e quais exigem julgamento? Os de regra fixa viram código testado; os de julgamento são onde o agente entra — com teto e registro.

---

## Capítulo 2 — MCP: o guichê padronizado do almoxarifado

### A ideia em uma frase
**MCP** (Model Context Protocol — "protocolo de contexto do modelo") é o **padrão de guichê** pelo qual uma IA pede capacidades a um sistema: o mesmo pedido, do mesmo jeito, para qualquer cliente autorizado.

**Analogia da fábrica:** imagine que cada setor tivesse seu próprio jeito de pedir ferramenta ao almoxarifado — um por bilhete, outro por telefone, outro gritando da porta. Caos. A fábrica resolve com um guichê único e formulário padrão: quem pede, o que pede, para qual ordem de serviço. MCP é esse formulário padrão entre IA e sistemas. Um servidor PHM bem feito atende Claude, Cursor ou um cliente próprio nosso **sem reescrever a integração para cada um** — foi a descoberta central dos macrolotes 09 e 10.

### As três coisas que moram no guichê
Um servidor MCP oferece três tipos de item, e confundir os três é o erro clássico:

| Item | O que é | Analogia | Exemplo PHM |
|---|---|---|---|
| **Tool** (ferramenta) | Ação que a IA decide chamar | O operador que busca e entrega a peça | Buscar documento no acervo permitido |
| **Resource** (recurso) | Leitura endereçável, só consulta | O catálogo afixado no guichê | Catálogo de macrolotes, índice de relatórios |
| **Prompt** (modelo) | Roteiro reutilizável que o usuário dispara | O formulário-modelo de relatório | "Relatório consolidado do lote" |

Regra prática: **catálogo vira resource, ação vira tool, roteiro vira prompt**. Não transformar tudo em ferramenta — seria como exigir operador para ler o catálogo da parede.

### O cliente descobre sozinho
Ao conectar, o cliente **pergunta ao servidor o que ele oferece** e recebe a lista. Trocar ou acrescentar servidor não exige reescrever o cliente — como trocar o almoxarife sem mudar o formulário. E a **descrição de cada ferramenta é a placa do guichê**: é lendo a descrição que a IA decide o que chamar. Placa confusa, pedido errado. Por isso ferramenta boa se descreve dizendo **quando usar e quando NÃO usar**, o que entra e o que sai — o contrato da função, da Parte 2, agora valendo para a IA inteira.

**Exercício de 2 minutos:** se o PHM tivesse um guichê MCP amanhã, liste 3 itens: um catálogo para ler (resource), uma busca para executar (tool) e um relatório-modelo (prompt). Se algum item da sua lista apaga, envia ou altera algo, marque com um X — ele nasce precisando de aprovação humana.

---

## Capítulo 3 — Local ou remoto: onde o guichê fica

### A ideia em uma frase
Servidor **local** roda na sua máquina, sem rede, para dado sensível; servidor **remoto** fica acessível pela internet e **só existe com autenticação** — guichê na rua sem porteiro é convite.

**Analogia da obra:** local é o almoxarifado dentro do canteiro, com a chave no seu bolso. Remoto é abrir um guichê na calçada para fornecedores: útil, mas exige identificação de quem pede, registro de entrada e limite de pedidos. Nos macrolotes, a regra PHM proposta ficou assim:

- **Somente-leitura por padrão.** Escrita é exceção, com aprovação humana, nunca o padrão.
- **Lista permitida de ferramentas.** O servidor oferece só o que foi autorizado — nem uma ferramenta a mais "por via das dúvidas".
- **Segredos fora do código** (Parte 2): chave mora na gaveta do sistema, nunca escrita no programa nem no arquivo compartilhado. Configuração de MCP compartilhada com a equipe é **código executável**: revisa-se como código, e cada pessoa fornece a própria chave.
- **Registro de chamadas:** quem pediu, o quê, quando, com que resultado.
- **Erro que ajuda sem vazar:** mensagem de erro diz o que fazer, nunca expõe chave ou dado interno. E atenção a uma regra de ouro do macrolote 11: **escrita com resultado incerto nunca se repete automaticamente** — se o sistema não sabe se o pedido entrou, repetir pode duplicar. Primeiro consulta o estado, depois decide. É o mesmo cuidado de não concretar duas vezes porque o rádio falhou.

### Quando NÃO fazer MCP
Critério de diretor, direto do macrolote 11: **MCP só se justifica quando há reuso** — vários clientes, vários usuários ou acesso governado a um sistema interno. Para um script único, usado por uma pessoa, uma vez, o caminho direto (API ou comando simples) é mais barato, mais simples e mais auditável. Construir guichê para um único pedido é montar almoxarifado para guardar uma chave de fenda.

**Exercício de 2 minutos:** pegue uma automação que você imagina para o PHM e responda: quantas pessoas/clientes vão usar? O dado é sensível? Se a resposta for "só eu, uma vez", não é MCP — é script. Se for "a equipe toda, toda semana", aí o guichê se paga.

---

## Capítulo 4 — Skills: o POP que só sai da prateleira quando precisa

### A ideia em uma frase
**Skill** é o procedimento escrito de "como fazer" que a IA **carrega sob demanda**: no dia a dia ela só enxerga o título e a descrição; o conteúdo completo só entra quando o assunto aparece.

**Analogia da fábrica:** a estante de POPs. Ninguém decora todos os procedimentos; o encarregado sabe **quais existem e para que servem** (a lombada do manual) e puxa o manual certo quando a tarefa chega. Skill funciona igual — e isso economiza o recurso mais caro da IA, que é a **atenção** (o contexto): manual aberto na mesa o tempo todo rouba espaço de trabalho.

### A descrição é o gatilho
Como a IA decide puxar o manual? Pela **descrição**. Descrição boa diz **o que faz e quando usar, com as frases reais** que você usa no dia a dia ("retorno aos estudos", "prossiga", "minera esse curso"). Descrição vaga, manual nunca puxado — ou puxado na hora errada. E o corpo do procedimento deve ser enxuto: detalhe fino vai para arquivos de apoio, lidos só se necessário. É o mesmo princípio do relatório consolidado: resumo na frente, anexo atrás.

Duas travas úteis aprendidas no macrolote 09:

- Procedimento perigoso (publicar, enviar, apagar) pode ser marcado **só-manual**: a IA nunca dispara sozinha, só quando você manda.
- Skill pode rodar **isolada**, num subagente (próximo capítulo), para não sujar a conversa principal com o rastro do trabalho.

**O que isso muda no PHM:** o jeito PHM de minerar curso, montar relatório e preparar pacote para o SCC/MEC já é, na prática, uma skill — procedimento repetível com critério de aceite. Nomear e guardar o procedimento é o que transforma "o Mestre fez uma vez" em "o PHM sabe fazer sempre".

**Exercício de 2 minutos:** escolha um procedimento seu que se repete (montar proposta, conferir medição, responder orçamento). Escreva a "lombada do manual": uma frase dizendo o que é e quando usar, com as palavras que você realmente fala. Se a frase não dispara na sua cabeça, não dispara na IA.

---

## Capítulo 5 — Subagentes: o encarregado de frente de serviço

### A ideia em uma frase
**Subagente** é um executor isolado que recebe uma ordem fechada, trabalha fora da conversa principal e **devolve só o resumo final**.

**Analogia da obra:** você não acompanha cada frente de serviço pessoalmente. Passa a ordem ao encarregado — "levante o que falta para a laje do segundo pavimento" — e ele volta com a lista. O caminho que ele fez (quem ele chamou, o que mediu, o que descartou) não ocupa a sua mesa. Na IA é igual: a conversa principal é a sua mesa de diretor; subagente protege a mesa do entulho do trabalho intermediário.

### A regra de decisão
Do macrolote 09, adotável como norma PHM: **"o trabalho intermediário importa?"**

- **Não importa** (só o resultado final interessa) → delegue ao subagente.
- **Importa** (você precisa ver cada passo, depurar uma saída completa, seguir uma sequência dependente) → faça na conversa principal.

E um mito derrubado: o ganho do subagente **não é "especialização"** — escrever "você é especialista em X" quase não ajuda. O ganho é **isolamento**: contexto limpo, tarefa fechada, resumo de volta. Revisão, por exemplo, rende mais em subagente porque ele não carrega o histórico de quem fez — é o conferente que não participou da montagem.

Travas de diretor para subagente: **ferramentas restritas** ao necessário (somente-leitura quando for só levantar), **teto de passos**, e ordem com **critério de aceite** — o que o resumo precisa conter para você considerar a frente concluída.

**Exercício de 2 minutos:** lembre a última vez que você pediu um levantamento a alguém e recebeu um calhamaço em vez de resumo. Reescreva a ordem em três linhas: objetivo, o que entregar, o que não fazer. Essa é a ordem ideal para um subagente.

---

## Capítulo 6 — Regras, hooks e verificação: o que não pode depender de memória

### A ideia em uma frase
O que é **sempre válido** fica em arquivo de regras curto; o que é **procedimento** vira skill; o que **não pode falhar** vira trava automática — porque garantia de verdade não depende de alguém lembrar.

**Analogia da fábrica:** o quadro de regras da portaria (sempre válido, curto, todo mundo lê), o POP da estante (procedimento, puxado quando precisa) e o **sensor da prensa** (trava física: a máquina não desce com a mão dentro, não importa quem esqueceu o quê). Na IA:

| Peça | Analogia | Regra de uso |
|---|---|---|
| Arquivo de regras permanente | Quadro da portaria | Curto, específico, verificável. Regra vaga ou longa demais é ignorada |
| Skill | POP da estante | Procedimento carregado sob demanda |
| Hook (trava automática) | Sensor da prensa | Automação determinística que dispara sempre — mas não substitui permissão nem revisão |

Do macrolote 11, três cuidados de diretor:

1. **Modo planejamento não é caixa de areia.** Planejar antes de executar é ótimo — explorar, planejar, executar, registrar, verificando a cada etapa — mas planejar não impede efeito colateral sozinho. Permissão e revisão continuam obrigatórias.
2. **Trava automática se testa dos dois lados:** o caso que deve bloquear **e** o caso que deve passar, no ambiente real. Sensor que nunca foi testado é enfeite.
3. **Automação sem supervisão é funcionário com chave:** escopo mínimo, segredo fora do arquivo compartilhado, teto de custo e de tempo, registro, e **verificação independente** do resultado antes de aceitar. Ninguém confere o próprio trabalho e carimba sozinho.

E a regra de versão, que vale para tudo: **fixar a versão testada, nunca "a mais recente" flutuante**. Trocar de versão é decisão com teste, não deriva. É o mesmo princípio de não trocar o fornecedor do aço no meio da obra sem conferir o certificado.

**Exercício de 2 minutos:** liste três regras do PHM e classifique: quadro da portaria (sempre), POP (procedimento) ou sensor (trava automática)? Se alguma regra crítica estiver só "na cabeça de alguém", ela é o próximo sensor a instalar.

---

## Capítulo 7 — O protótipo PHM: juntando as peças sem risco

Juntando os três macrolotes, o primeiro passo concreto proposto para o PHM é pequeno de propósito — como deve ser todo piloto:

**Servidor MCP local, somente-leitura, de documentos do PHM:**
- 1 **resource**: catálogo de macrolotes e relatórios (só ler);
- 1 **tool**: buscar documento no índice permitido (só buscar, nada de alterar);
- 1 **prompt**: modelo de relatório consolidado do diretor;
- testado **antes** de conectar a qualquer cliente, com entradas certas e erradas;
- conectado a **dois clientes diferentes** sem mudar o servidor — provando o reuso que justifica o MCP;
- com uma **skill de revisão** rodando isolada, somente-leitura, disparada pelas suas frases reais.

**Critérios de aceite (mensuráveis, como manda o protocolo):** a skill dispara nas frases certas e não dispara fora do escopo; a conversa principal recebe só o relatório final; nenhum dado sensível exposto; nenhuma escrita executada; erro tratado sem travar e sem vazar segredo.

Repare, Paulo: nada aqui instala, contrata ou altera sistema oficial. É piloto local, reversível, com dado permitido — o equivalente a montar um trecho de forma para conferir antes de concretar a laje inteira. A decisão de construir, e quais fontes podem entrar no índice, é do diretor.

---

## Vale o diretor assistir?

Seguindo o critério combinado — seu tempo vale onde muda decisão:

- **Vale seu tempo de verdade:** os conceitos desta parte são decisão de arquitetura: o que conectar, o que automatizar, o que nunca automatizar, onde a escrita exige sua aprovação. Se um dia assistir a algo, que sejam as aulas de **MCP e segurança** e os **projetos práticos** — não a sintaxe.
- **Não precisa assistir:** detalhes de instalação, configuração de cliente e passo a passo de ferramenta. Esta apostila e o vídeo entregam o vocabulário de comando; a execução é com a equipe.
- **Fica para quando o player funcionar:** rever em vídeo as aulas práticas longas do "MCPs na prática" (servidor local e remoto), só pela intuição visual de ver o guichê funcionando. Não é obrigação nem pré-requisito para decidir.

---

## Glossário rápido (Parte 3)

| Termo | Em português claro |
|---|---|
| Agente | IA que decide, age com ferramenta, confere e repete até concluir |
| MCP | Padrão de guichê entre IA e sistemas: mesmo pedido, qualquer cliente autorizado |
| Servidor MCP | Quem oferece as capacidades no guichê (mora a capacidade) |
| Cliente MCP | Quem pede no guichê (a IA ou programa que conecta) |
| Tool | Ferramenta: ação que a IA decide chamar |
| Resource | Recurso: leitura endereçável, só consulta (o catálogo) |
| Prompt (MCP) | Modelo de roteiro reutilizável que o usuário dispara |
| Local / remoto | Na sua máquina, sem rede / acessível pela internet, exige autenticação |
| Somente-leitura | Pode consultar, não pode alterar — o padrão seguro |
| Skill | Procedimento "como fazer", carregado só quando precisa (o POP) |
| Descrição-gatilho | A frase que faz a IA puxar a skill certa na hora certa |
| Subagente | Executor isolado que devolve só o resumo (o encarregado de frente) |
| Contexto | A mesa de trabalho da IA: espaço de atenção, caro e limitado |
| Arquivo de regras | Quadro da portaria: só o sempre-válido, curto e verificável |
| Hook | Trava automática determinística (o sensor da prensa) |
| Inspector | Bancada de teste do servidor antes de conectar cliente |
| SDK | Caixa de ferramentas oficial para construir o servidor |
| Fixar versão | Usar a versão testada, nunca "a mais recente" flutuante |
| Idempotência | Repetir sem duplicar: conferir o estado antes de tentar de novo |
| Critério de aceite | O combinado mensurável do que é "pronto e aprovado" |

---

## Fechamento

Paulo, repare no caminho completo: na Parte 1 você aprendeu a dar nome às coisas, comparar, decidir e enfileirar. Na Parte 2, a ficha ficou completa, a regra virou procedimento testado e o resultado ganhou memória. Nesta Parte 3, a fábrica inteira entrou em cena: **MCP é onde a capacidade mora, skill é como fazer, subagente é quem executa isolado** — e o diretor mantém o comando com teto, aprovação no efeito, registro e verificação independente.

As quatro perguntas de comando ganham uma quinta, a desta parte: **qual é a ficha, qual é a regra, onde estão os testes, onde fica guardado — e quem pode chamar o quê, com qual aprovação?** Quem sabe fazer essas cinco perguntas não fica boiando em reunião nenhuma de automação. Que era exatamente o objetivo.
