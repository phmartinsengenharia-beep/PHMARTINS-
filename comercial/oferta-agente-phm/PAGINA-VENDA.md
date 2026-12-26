# Agente PHM — página de venda (RASCUNHO, nada publicado)

> Estado: rascunho para ordem do diretor Paulo. Não publicar, não enviar a cliente/terceiro sem ordem expressa.
> Versão do produto citada: v1.4 — 33 ferramentas chamáveis validadas contra oráculo (casos fictícios), selftest de zip limpo íntegro.

## Título sugerido

**Agente PHM: um assistente de trabalho para escritório de engenharia e construção — com contas conferidas, não só conversa.**

Subtítulo: Núcleo em Python, sem dependências, que roda no seu computador e se conecta à plataforma de IA que você já usa. A memória fica em arquivos seus. Engenharia sempre como verificação preliminar, com assinatura de engenheiro humano.

## O problema, sem exagero

Escritório pequeno de engenharia/construção perde tempo em três frentes ao mesmo tempo: pré-dimensionar e conferir contas, montar orçamento e proposta, e organizar atendimento, documentos e follow-up. Ferramenta genérica de IA conversa bem, mas erra conta em silêncio e não deixa rastro auditável. Planilha solta calcula, mas não organiza o resto do trabalho.

O Agente PHM foi construído dentro de uma operação real desse tipo (Grupo PHM — engenharia e construção em estrutura metálica) para atacar essas três frentes com um método simples: **especificação → oráculo → revisão independente (autor ≠ revisor)**. Cada ferramenta de cálculo nasce com um caso de referência calculado à mão (o "oráculo") e só entra no pacote se o resultado do código bater com ele em teste automatizado.

## O que faz

- **Verificação preliminar de engenharia** (estrutura metálica e afins): 33 ferramentas chamáveis validadas na v1.4 contra oráculo com casos fictícios — entre elas viga mista, pilar de aço, solda de filete, sapata isolada, vento em galpão, pórtico de galpão, mezanino, escada metálica, terça de cobertura, base de pilar, ligação chapa de extremidade, laje steel deck, quantitativo de galpão, vibração de piso, corte ótimo de perfis. Toda saída traz validação de entrada e aviso de limite.
- **Orçamento auditável**: calculadora com aritmética decimal (centavo conferível), BDI e desconto explícitos — sem preço inventado; onde não há fonte, o agente declara a lacuna em vez de chutar.
- **Escritório e atendimento**: organização de leads, rascunhos de proposta a partir da calculadora, triagem de mensagens (WhatsApp/Instagram) com respostas em rascunho para aprovação humana, memória de trabalho em arquivos do próprio cliente (legíveis, editáveis, sem caixa-preta).
- **Multiplataforma**: núcleo Python zero dependências (roda em qualquer computador com Python 3), API local autenticada por token, e adaptadores para Muse, Claude Code, Abacus e uso via API. A plataforma é a tomada; o conhecimento empacotado é seu, nos seus arquivos.
- **Higiene de memória**: ferramenta que confere validade, tamanho e presença aparente de credencial nos arquivos de memória/handoff antes da entrega — heurística declarada, não promessa absoluta.

## O que NÃO faz (declarado, sem letra miúda)

- **Não é projeto, laudo nem ART/RRT.** Toda conta de engenharia é verificação preliminar / cross-check para apoiar decisão. Projeto executivo, norma completa vigente, estabilidade de 2ª ordem completa, detalhamento de ligações e fundação com sondagem continuam sendo trabalho de engenheiro responsável, que assina.
- **Não substitui engenheiro, orçamentista nem atendente.** Ele prepara, calcula, organiza e rascunha; quem decide, aprova e assina é gente.
- **Não promete preço de mercado.** Sem fonte (ex.: tabela oficial consultada), ele não inventa valor — declara a lacuna.
- **Não envia nada sozinho por padrão.** Mensagem a cliente, proposta e publicação saem só com aprovação humana, no fluxo combinado no piloto.
- **Não é "IA que faz tudo".** Fora do escopo contratado e testado, o comportamento esperado é dizer que não sabe / não faz — e isso é critério de aceite no piloto, não defeito escondido.
- **Não inclui a assinatura de IA de terceiros.** Contas e custos de plataformas (Muse, Claude, Abacus etc.) são do cliente, nas contas dele.

## Para quem é

- Escritório ou construtora pequena/média de estrutura metálica e construção que já sente o gargalo de pouca gente para orçamento, pré-dimensionamento e atendimento.
- Engenheiro autônomo ou sócio que quer padronizar contas preliminares e propostas sem contratar equipe grande.
- Quem já usa (ou quer usar) IA no trabalho, mas exige conta conferida e arquivo próprio em vez de conversa solta.

Para quem **não** é: quem procura projeto aprovado automático, laudo sem engenheiro, ou "robô que vende sozinho". Não vendemos isso porque não entregamos isso.

## Como funciona o piloto

1. **Conversa de enquadramento** (sem custo [DIRETOR DECIDE]): entender o gargalo real e dizer, com franqueza, se o Agente PHM serve ou não.
2. **Piloto de 2 a 4 semanas, um cliente por vez**, com escopo fechado por escrito: 1–3 fluxos (ex.: orçamento + proposta; verificação preliminar de um tipo de estrutura; triagem de atendimento).
3. **Eval antes/depois**: medimos com casos reais anonimizados ou fictícios combinados — tempo por tarefa, erro de conta detectado, retrabalho — antes de instalar e ao final. Critérios de aceite mensuráveis combinados antes de começar (ver ROTEIRO-PILOTO.md).
4. **Instalação nos seus arquivos e nas suas contas.** Memória e dados ficam com você desde o dia um.
5. **Decisão sem refém**: ao fim do piloto você recebe relatório do que funcionou e do que não funcionou, e decide seguir, ajustar ou parar. Se parar, seus arquivos e dados continuam seus e utilizáveis; não há trava artificial de saída.

## Preço

[DIRETOR DECIDE — faixa sugerida em PRECO-E-LICENCA.md; não publicar valor sem decisão do diretor.]
Modelo proposto: piloto com valor fechado por escopo → implantação → mensalidade de suporte e evolução limitada. Sem promessa de retorno financeiro: o piloto existe justamente para medir antes de você comprometer orçamento maior.

## Perguntas frequentes

**Preciso trocar de plataforma de IA?** Não necessariamente. O núcleo é Python puro e tem adaptadores para Muse, Claude Code, Abacus e API local. Avaliamos no enquadramento o que você já tem.

**Meus dados vão para onde?** A memória de trabalho fica em arquivos no seu ambiente. O que trafega para a plataforma de IA que você escolher segue os termos daquela plataforma, na sua conta — isso é declarado no contrato, sem surpresa. Credencial nunca vai dentro de arquivo de memória.

**A conta de engenharia posso usar para executar obra?** Não. É verificação preliminar para decidir e conferir. Execução exige projeto e responsabilidade técnica de engenheiro habilitado, com ART/RRT quando aplicável.

**E se o agente errar?** Pode errar — por isso cada ferramenta tem teste contra oráculo, saída com aviso de limite e revisão humana no fluxo. No piloto medimos taxa de erro nos seus casos; se não atingir o critério combinado, você não é obrigado a seguir.

**Vocês vendem o código-fonte?** A licença padrão é de uso, não exclusiva, sem transferência de código-fonte. Qualquer exceção é decisão expressa do diretor, por escrito.

**Quanto tempo até funcionar?** O piloto dura 2–4 semanas com escopo fechado. Prometer menos que isso seria chute; preferimos medir.

## Chamada

Quer testar no seu gargalo real, com critério de aceite escrito antes de começar?
**[DIRETOR DECIDE canal e texto final — sugestão: "Fale com o Grupo PHM pelo WhatsApp/Instagram e peça o enquadramento do piloto."]**
Vagas de piloto: uma por vez, por ordem de enquadramento aprovado. [DIRETOR CONFIRMA se quer declarar escassez — só publicar se for verdade operacional.]

---
*Grupo PHM — engenharia e construção em estrutura metálica. Responsável técnico: Paulo Henrique Martins, engenheiro mecânico. [DIRETOR CONFIRMA registro profissional e dados de contato antes de publicar.]*
*Engenharia preliminar declarada. Assinatura humana ART/RRT quando aplicável.*
