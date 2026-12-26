# Apostila PHM — BIM sem mistério
## Do modelo ao edital, ao orçamento e à medição (módulo EV.G mais aplicável)

**Para:** diretor Paulo e equipe · **Nível:** iniciante, sem jargão desnecessário · **Data:** 25/12/2026
**Origem:** apostila própria da Universidade PHM, escrita a partir da ementa pública dos cursos BIM da EV.G/ENAP (macrolote 22). Não é cópia de aula, não reproduz material do curso e nenhuma aula foi assistida para escrevê-la. É o mapa para o diretor entrar no curso sabendo o que procurar.

**Por que BIM, e não só Lei 14.133?** Porque BIM é a ponte: liga o R11 (modelo, IFC, interoperabilidade) à construção (quantitativo, orçamento, medição), às vendas (edital que exige BIM) e ao escritório (documento e versão sob controle). A Lei 14.133 entra aqui dentro, no capítulo de edital. Quem entende BIM entende o que o cliente vai pedir nos próximos anos; quem só entende a lei entende o rito, mas não o objeto.

---

## 1. A ideia em uma frase de obra

CAD é a **planta desenhada**: linhas que representam a parede. BIM é a **parede de verdade dentro do computador**: um objeto que sabe que é parede, de que material é, quanto pesa, quanto custa, quem fabrica e onde encosta na viga.

Analogia completa: no CAD, cada desenho é uma foto separada da obra — planta, corte e fachada podem discordar entre si e ninguém percebe até a obra. No BIM, existe **uma maquete viva única**; planta, corte, quantitativo e orçamento são só jeitos de olhar para a mesma maquete. Mudou a maquete, mudam todas as vistas. É por isso que BIM reduz retrabalho: o erro aparece na tela, onde custa minutos, e não no canteiro, onde custa concreto.

Três palavras que o diretor precisa guardar:

- **Modelo** — a maquete digital com informação (não é só desenho 3D bonito).
- **Objeto** — cada peça da maquete com identidade: pilar, viga, laje, porta, perfil metálico. Objeto sem informação é só enfeite.
- **Processo** — BIM não é programa de computador. É jeito de trabalhar: quem modela, quem confere, quem entrega, em que formato, com que qualidade. Software é ferramenta; processo é a obra.

## 2. CAD × BIM — onde o dinheiro vaza

| Situação | No CAD | No BIM |
|---|---|---|
| Viga atravessa um tubo | Descobre na obra, quebra e refaz | A maquete mostra o choque antes (detecção de conflitos) |
| Mudou a altura do pé-direito | Redesenha planta, corte, fachada na mão | Muda um número; vistas e quantitativos acompanham |
| Quantitativo p/ orçamento | Conta na mão, erra na mão | Sai do modelo, conferível objeto a objeto |
| Cliente pede "o projeto" | Pasta de arquivos com versões misturadas | Modelo + entregáveis definidos em contrato |

Atenção de diretor: BIM mal feito é pior que CAD bem feito. Maquete bonita com objeto sem informação, nível de detalhe errado ou versão descontrolada gera orçamento errado com aparência de precisão. Precisão falsa é o defeito mais caro: todo mundo confia no número porque "saiu do modelo".

## 3. Nível de detalhe: nem toda parede precisa de parafuso

Modelar tudo no máximo detalhe desde o primeiro dia é como fundir a fundação antes de aprovar o projeto: caro e difícil de mudar. Por isso existe **nível de desenvolvimento/informação**: no estudo inicial, o pilar é um bloco com seção aproximada; no projeto executivo, ele tem perfil, ligação, furação e peso exatos.

Regra prática PHM: **o nível de detalhe segue a decisão que será tomada com o modelo**. Vai orçar? Precisa de quantitativo confiável. Vai fabricar? Precisa de detalhe de ligação. Vai só apresentar ao cliente? Volume e imagem bastam. Edital sério diz o nível exigido em cada entrega — e é aí que muita proposta erra: promete detalhe de fabricação em prazo de estudo preliminar, ou entrega estudo quando o contrato pedia executivo.

## 4. Interoperabilidade, IFC e CDE — o capítulo do R11

Cada programa de modelagem fala sua própria língua. **Interoperabilidade** é a capacidade de trocar o modelo sem perder informação — como uma bitola padrão de trilho: qualquer trem anda. O formato aberto mais conhecido dessa troca é o **IFC** (arquivo neutro do modelo). Trabalhar com formato aberto (**Open BIM**) protege a PHM de ficar refém de um único fornecedor e permite entregar modelo que o cliente, o fiscal e outro projetista conseguem abrir.

E onde o modelo mora? No **Ambiente Comum de Dados (CDE)**: o almoxarifado digital único da obra. Regra de almoxarifado vale igual: uma prateleira só, cada material etiquetado (codificação), entrada e saída registradas, ninguém guarda "a versão boa" no próprio bolso. Sem CDE, BIM vira cinco arquivos chamados `final_v7_AGORA_VAI` — e a obra constrói a versão errada.

Para o R11, traduzindo: antes de modelar, escrever (1) que objetos o modelo terá, (2) que informação cada objeto carrega, (3) em que formato entrega (incluindo IFC), (4) onde mora a versão oficial, (5) quem aprova mudança. Cinco linhas que evitam a maioria das brigas de modelo.

## 5. Do modelo ao orçamento e à medição

Modelo bom gera **quantitativo**: quantos pilares, quantos quilos de aço, quantos metros de parede. Quantitativo × preço unitário = orçamento. Na execução, o mesmo quantitativo vira **medição**: o que foi executado do que estava modelado/orçado.

O fiscal — público ou privado — confere exatamente essa cadeia: **projeto/modelo → planilha orçamentária → medição → pagamento**. Se um elo não bate com o outro, ele glosa (corta) a medição. A defesa da PHM é entregar a cadeia fechada: cada item da planilha aponta para objetos do modelo; cada medição aponta para itens da planilha. Quem entrega assim discute aprovação; quem entrega solto discute desconto.

Cuidado com **aditivo**: mudou o modelo depois do contrato, muda quantitativo, muda preço e prazo. Aditivo sem registro vira prejuízo silencioso ou disputa. Modelo alterado = versão nova no CDE + registro do motivo + impacto em custo/prazo antes de executar, nunca depois.

## 6. BIM no edital (Lei 14.133 sem virar advogado)

Quando um órgão público contrata projeto/obra em BIM sob a Lei 14.133/2021, o edital e o Termo de Referência (TR) devem dizer, em essência: o que será entregue (entregáveis), em que formato e nível de detalhe, como será conferido (critérios de qualidade/recebimento), quem é responsável pelo quê e como o modelo evolui ao longo do contrato. Cursos EV.G de editais/contratação em BIM existem justamente porque edital mal escrito gera entrega impossível de fiscalizar.

Leitura de diretor — cinco perguntas ao abrir qualquer edital com BIM:

1. **Entregável:** modelo, desenhos, quantitativos, relatórios — exatamente o quê?
2. **Formato e nível:** exige IFC? Que nível de detalhe em cada fase?
3. **Capacidade técnica:** que equipe/experiência a habilitação exige? A PHM tem ou precisa de parceiro?
4. **Critério de aceite:** quem confere, com que régua, em que prazo? Modelo reprovado refaz por conta de quem?
5. **Direito sobre o modelo:** quem pode usar/alterar depois? (Direito autoral em BIM é cláusula real, não detalhe.)

Se o edital não responde essas cinco, o risco é da PHM — e risco sem resposta entra no preço ou vira motivo de não entrar (go/no-go). Edital público é consultável nos canais oficiais de contratação (PNCP incluído); a consulta é operação de vendas/escritório, sem custo, e o Mestre pode minerar editais de treino com dados fictícios.

## 7. Erros e vícios mais comuns (o que reprova modelo)

- Objeto genérico sem informação (pilar que não sabe o próprio perfil/peso).
- Nível de detalhe incompatível com a fase (detalhe demais cedo, de menos na entrega).
- Conflito entre disciplinas não resolvido (estrutura × instalações × arquitetura).
- Versão descontrolada fora do CDE; cada um trabalhando numa maquete.
- Quantitativo do modelo divergindo da planilha orçamentária.
- Entregável diferente do contratado (formato, nível ou conteúdo).
- Mudança executada sem registro/aditivo.

Analogia final: modelo reprovado é como concreto sem corpo de prova — pode até estar bom, mas ninguém assina o recebimento.

## 8. Glossário do diretor

- **BIM** — Modelagem da Informação da Construção: maquete digital com informação + processo de trabalho.
- **Objeto BIM** — peça do modelo com identidade e dados (pilar, viga, porta).
- **IFC** — formato aberto/neutro para trocar modelo entre programas.
- **Open BIM** — trabalhar com padrões abertos, sem ficar refém de um fornecedor.
- **CDE** — Ambiente Comum de Dados: almoxarifado digital único, com versão oficial.
- **Interoperabilidade** — programas diferentes trocando modelo sem perder informação.
- **Nível de desenvolvimento/informação** — quanto detalhe e dado o objeto tem em cada fase.
- **Entregável** — o que o contrato manda entregar (modelo, desenho, quantitativo...).
- **Detecção de conflitos** — a maquete apontando onde peças se atravessam.
- **TR (Termo de Referência)** — documento do edital que descreve o que se quer contratar.
- **Habilitação** — fase em que a empresa prova que pode executar (documentos, capacidade técnica).
- **Glosa** — corte que o fiscal faz em medição não comprovada.
- **Aditivo** — alteração formal de contrato (escopo, preço, prazo) após assinatura.
- **PNCP** — Portal Nacional de Contratações Públicas: vitrine oficial dos editais/contratos públicos.

## 9. O que o diretor assiste ele mesmo × o que o Mestre minera

**Diretor assiste (muda decisão dele):** Democratizando BIM 8h (vocabulário) → BIM Conceituação Básica 16h (CAD×BIM, maturidade, mandatos) → Integração e Interoperabilidade BIM 16h (CDE/padrões, parar e anotar para o R11) → Contratação e Licitações em BIM 16h (risco, entregável, qualidade — pode acelerar o que já dominar).

**Mestre minera e entrega pronto:** ementas e checklists de Implantação/Fluxos/Editais em BIM; modelo de CDE e codificação para a PHM; checklist de leitura de edital BIM (as cinco perguntas do cap. 6 virando formulário); roteiro de conferência modelo×planilha×medição. Diretor não gasta hora de curso com o que vira documento.

**Equipe:** obra/orçamento faz Fiscalização 40h + BIM Projetos/Orçamentos 16h; vendas/escritório faz Visão Geral Lei 14.133 10h + Modalidade/seleção 25h + Editais em BIM 16h. Uma pessoa de constância pode fechar o programa BIM de 112h em 365 dias e virar a referência da casa. Conta EV.G é pessoal de cada um — certificado não se empresta.

## 10. Exercício prático fictício — galpão que não existe

Dados inventados, só para treinar a cadeia modelo → quantitativo → orçamento → medição.

**Cenário:** galpão fictício com 8 pilares metálicos idênticos. Cada pilar: altura 6 m, perfil de 45 kg/m. Preço fictício do aço montado: R$ 18,50/kg.

1. **Quantitativo do modelo:** 8 pilares × 6 m × 45 kg/m = **2.160 kg**.
2. **Orçamento do item:** 2.160 kg × R$ 18,50 = **R$ 39.960,00**.
3. **Medição do mês:** executados 7 pilares → 7 × 6 × 45 = 1.890 kg → 1.890 ÷ 2.160 = **87,5%** do item → valor medido 1.890 × R$ 18,50 = **R$ 34.965,00**.
4. **Conferência do fiscal:** ele conta 7 pilares no canteiro, confere o perfil no modelo e o preço na planilha. Bateu os três? Aprova. Se a planilha dissesse 2.400 kg sem objeto correspondente no modelo, os 240 kg a mais seriam glosados — é a cadeia do cap. 5 funcionando.
5. **Pergunta de diretor:** o cliente pede para trocar o perfil para 52 kg/m depois do contrato. Novo quantitativo: 8 × 6 × 52 = 2.496 kg; diferença de 336 kg × R$ 18,50 = **R$ 6.216,00** a mais, fora prazo. Isso é aditivo: registrar, precificar e aprovar **antes** de fabricar — nunca fabricar e discutir depois.

**Entrega do exercício:** refazer as contas sem olhar, depois montar a tabelinha (item, quantitativo do modelo, preço, orçado, medido, %) numa planilha. Quem faz isso entendeu BIM mais do que quem só assistiu vídeo bonito de maquete girando.

---

*Próximo passo sugerido: diretor cria a conta EV.G dele (gov.br/e-mail próprio) e começa pelo Democratizando BIM (8h). Mestre acompanha minerando os demais cursos e transformando cada um em checklist PHM.*
