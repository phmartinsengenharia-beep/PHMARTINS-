# Agente PHM — preço sugerido e licença (RASCUNHO interno)

> Estado: rascunho para decisão do diretor Paulo. Nenhum valor aqui está autorizado para publicação ou proposta sem ordem expressa.
> Todos os custos são **hipóteses declaradas** para cálculo de margem — não são contabilidade real do Grupo PHM. [DIRETOR CONFIRMA custo-hora interno, impostos e regime antes de precificar de verdade.]

## Hipóteses de custo (declaradas)

| Item | Hipótese | Observação |
|---|---|---|
| Custo interno da hora técnica (diretor/equipe, já com encargos estimados) | R$ 150/h | [DIRETOR CONFIRMA] — é o número que mais muda a margem |
| Deslocamento/reunião por etapa | R$ 300–500 | só se presencial; remoto = R$ 0 |
| Infraestrutura do núcleo | R$ 0/mês | Python local, zero dependências, sem servidor nosso |
| Plataforma de IA (Muse/Claude/Abacus/API) | conta do cliente | custo fora do nosso preço, declarado ao cliente |
| Impostos sobre a receita | **não incluídos** nos cálculos abaixo | [DIRETOR DECIDE] embutir ou declarar "+ impostos" |
| Suporte além do pacote | hora avulsa | ver licença/suporte abaixo |

Margem bruta alvo: 40–60% sobre o preço (antes de imposto), para absorver retrabalho de piloto e evolução do produto sem virar prejuízo.

## Cenários sugeridos (três alternativas)

### A) Enxuta — 1 fluxo, escritório pequeno/autônomo

| Etapa | Escopo | Horas estimadas | Custo estimado | Preço sugerido | Margem bruta |
|---|---|---|---|---|---|
| Piloto (2 semanas) | 1 fluxo (ex.: orçamento+proposta OU triagem) | 9 h | R$ 1.350 | **R$ 2.400** | ~44% |
| Implantação | instalação, memória inicial, treinamento curto | 20 h | R$ 3.000 | **R$ 5.900** | ~49% |
| Mensalidade | suporte até 1,5 h/mês + correções | 1,5 h/mês + reserva | ~R$ 240/mês | **R$ 590/mês** | ~59% |

### B) Padrão — recomendada para o primeiro cliente (2–3 fluxos)

| Etapa | Escopo | Horas estimadas | Custo estimado | Preço sugerido | Margem bruta |
|---|---|---|---|---|---|
| Piloto (3–4 semanas) | 2–3 fluxos + eval antes/depois completo | 16 h + R$ 300 desloc. | R$ 2.700 | **R$ 4.900** | ~45% |
| Implantação | fluxos em produção, adaptador da plataforma do cliente, treinamento da equipe | 40 h + R$ 500 | R$ 6.500 | **R$ 12.900** | ~50% |
| Mensalidade | suporte até 3 h/mês, 1 evolução pequena/mês, revisão de eval trimestral | 3 h/mês + reserva | ~R$ 480/mês | **R$ 1.190/mês** | ~60% |

### C) Premium — operação maior / vários usuários / fluxo sob medida

| Etapa | Escopo | Horas estimadas | Custo estimado | Preço sugerido | Margem bruta |
|---|---|---|---|---|---|
| Piloto (4 semanas) | até 4 fluxos, casos reais anonimizados, relatório executivo | 32 h + R$ 600 | R$ 5.400 | **R$ 9.900** | ~45% |
| Implantação | multiusuário, API local integrada, ferramenta nova sob especificação+oráculo | 80 h + R$ 500 | R$ 12.500 | **R$ 24.900** | ~50% |
| Mensalidade | suporte até 6 h/mês, evolução contínua limitada, eval mensal | 6 h/mês + reserva | ~R$ 1.000/mês | **R$ 2.490/mês** | ~60% |

## Regras comerciais sugeridas [DIRETOR DECIDE cada uma]

1. **Piloto pago, sempre.** Piloto gratuito vira consultoria grátis e não mede compromisso do cliente. Sugestão: abater 50% do piloto na implantação se fechar em até 15 dias após o relatório final.
2. **Pagamento**: 50% na assinatura do piloto/implantação, 50% na entrega do relatório/marco. Mensalidade antecipada, reajuste anual por índice [DIRETOR DECIDE índice].
3. **Sem promessa de ROI.** Vendemos medição (eval antes/depois), não retorno garantido.
4. **Escopo fechado por escrito.** Fluxo fora do escopo = aditivo precificado, nunca "aproveita e faz".
5. **Preço de lançamento**: se o diretor quiser desconto para o primeiro cliente em troca de depoimento/caso (com autorização escrita do cliente), teto sugerido de 20% sobre a tabela, declarado como condição de lançamento — nunca desconto silencioso que vira preço permanente.
6. **Impostos e forma de faturamento** (PJ/PF, nota) definidos pelo diretor/contador antes da primeira proposta.

## Licença simples de uso (resumo para a minuta — não é aconselhamento jurídico)

- **Objeto**: licença de uso, **não exclusiva e intransferível**, do Agente PHM (núcleo, ferramentas, adaptadores e documentação) no ambiente do cliente, para uso interno da empresa licenciada, pelo prazo do contrato e enquanto vigente a mensalidade [DIRETOR DECIDE se a licença sobrevive ao fim da mensalidade na versão instalada ou cessa].
- **Sem transferência de código-fonte** salvo decisão expressa e escrita do diretor, em instrumento próprio e precificação própria. Acesso ao código para auditoria, se concedido, não implica cessão.
- **Propriedade intelectual**: núcleo, método, ferramentas e evoluções genéricas são do Grupo PHM/diretor. Dados, memória, documentos e casos do cliente são do cliente.
- **Uso permitido**: operar os fluxos contratados, com usuários nomeados/quantidade contratada [DIRETOR DECIDE limite]. Vedado: revender, sublicenciar, oferecer como serviço a terceiros, remover avisos de limite de engenharia.
- **Engenharia**: saídas são verificação preliminar; responsabilidade técnica por projeto/execução é do engenheiro responsável do cliente (ou contratado), com ART/RRT quando aplicável. O agente não assina nada.
- **Suporte limitado**: canais e horário [DIRETOR DECIDE], teto de horas por plano (tabela acima), tempo de resposta alvo sem SLA penalizado no início [DIRETOR DECIDE], hora excedente a R$ [DIRETOR DECIDE — sugestão: R$ 250/h] mediante aprovação prévia.
- **Evolução**: correções de defeito dentro do escopo incluídas; ferramenta/fluxo novo é aditivo com especificação e oráculo próprios.
- **Saída sem refém**: ao encerrar, o cliente mantém seus arquivos, memória e dados exportáveis; cessa o direito de uso das atualizações e do suporte [e, conforme decisão acima, da licença]. Nenhuma trava técnica artificial sobre dado do cliente.
- **LGPD**: papéis de controlador/operador, finalidade e subprocessadores (plataforma de IA escolhida pelo cliente) descritos na minuta de contrato; credenciais ficam nas contas do cliente, nunca em arquivo de memória.

## Decisões que restam ao diretor (preço/licença)

1. Custo-hora interno real e tratamento de impostos.
2. Qual alternativa vira a oferta pública (sugestão: Padrão como principal, Enxuta como porta, Premium sob consulta).
3. Abatimento do piloto, desconto de lançamento e condições de pagamento.
4. Licença sobrevive ou não ao fim da mensalidade; limite de usuários.
5. Valor da hora excedente, canais/horário de suporte, índice de reajuste.
6. Publicar faixa de preço na página ou só "piloto com valor fechado por escopo".
