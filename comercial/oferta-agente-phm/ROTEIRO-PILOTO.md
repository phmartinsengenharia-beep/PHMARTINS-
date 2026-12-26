# Agente PHM — roteiro de piloto (um cliente, 2–4 semanas)

> Estado: rascunho para ordem do diretor Paulo. Nada enviar a cliente sem ordem expressa.
> Princípio: piloto é medição com critério escrito antes de começar — não é demonstração encenada nem implantação disfarçada.

## Enquadramento (antes de vender)

- [ ] Gargalo real nomeado pelo cliente em uma frase (ex.: "orçamento demora 2 dias", "triagem come a manhã").
- [ ] Fluxos candidatos: escolher **1–3** (Enxuta: 1; Padrão: 2–3; Premium: até 4). Fluxo fora da lista fica para aditivo.
- [ ] Plataforma de IA do cliente (existente ou a contratar por ele) e quem são os usuários do piloto.
- [ ] Responsável humano do cliente que aprova saídas (nome e cargo). Sem aprovador, não há piloto.
- [ ] Se o gargalo pedir projeto/laudo/ART automático: **não vender**; explicar o limite e encerrar com franqueza.

## Semana 0 — contrato e linha de base (eval "antes")

1. Escopo, preço, prazo e critérios de aceite assinados (minuta em CONTRATO-MODELO.md, revisada juridicamente).
2. **Golden set do piloto**: 10–20 casos representativos por fluxo — reais anonimizados ou fictícios combinados, com resultado esperado conferido por humano (oráculo do cliente). Casos de engenharia: valores de referência calculados/conferidos pelo engenheiro responsável.
3. Medição da linha de base nos casos: tempo por tarefa, erros encontrados na revisão, retrabalho. Registrar em planilha simples compartilhada com o cliente.
4. Instalação no ambiente do cliente: núcleo, adaptador da plataforma dele, memória inicial **em arquivos dele**, token da API local gerado por ele e guardado por ele.

## Semanas 1–3 — operação assistida

- Uso real nos fluxos contratados, sempre com aprovação humana antes de qualquer envio externo.
- Registro diário curto: tarefas feitas, tempo, erro detectado (e por quem: agente, teste ou humano), lacuna declarada pelo agente.
- Correção de defeito dentro do escopo; pedido fora do escopo vira lista de aditivos, não entra de carona.
- Reunião semanal de 30 min com o aprovador: números da semana, um ajuste por vez.
- Nenhum dado de cliente fora do ambiente dele; nenhum caso real vira material de marketing sem autorização escrita.

## Semana final — eval "depois" e decisão

1. Rodar o **mesmo golden set** da semana 0 + casos novos equivalentes; comparar tempo, erro e retrabalho com a linha de base.
2. Relatório final curto: o que atingiu o critério, o que não atingiu, lacunas declaradas, custo de operação (incl. plataforma do cliente), recomendação honesta (seguir / ajustar / parar).
3. Decisão do cliente sem pressão e sem trava: seguir para implantação, prorrogar piloto uma vez com escopo novo, ou encerrar.

## Critérios de aceite mensuráveis (combinar números antes; exemplos)

| Fluxo | Critério exemplo [DIRETOR + cliente fixam os números] |
|---|---|
| Orçamento/proposta | tempo mediano por orçamento ≤ 50% da linha de base; zero erro de centavo/BDI no golden set; 100% dos preços com fonte ou lacuna declarada |
| Verificação preliminar | 100% dos casos do golden set dentro da tolerância combinada vs. oráculo; 100% das saídas com aviso de limite; zero saída apresentada como projeto/laudo |
| Triagem de atendimento | ≥ 90% das mensagens classificadas corretamente na amostra conferida; zero envio externo sem aprovação humana; tempo de primeira resposta (rascunho pronto) ≤ meta combinada |
| Memória/organização | arquivos legíveis e editáveis pelo cliente; linter de memória aprovado nas entregas; zero credencial em arquivo |
| Geral | defeito grave aberto = piloto não aprovado até corrigir e retestar; autor ≠ revisor nas entregas do piloto |

Regra de leitura: critério não atingido não é "quase" — é registrado como não atingido, com causa e custo para corrigir. É isso que o cliente está pagando para saber.

## Saída sem refém (declarado desde a venda)

- Arquivos, memória, dados e relatórios do piloto são do cliente e ficam no ambiente dele.
- Se encerrar: removemos acessos nossos (se houver), o cliente mantém o que é dele; licença e suporte seguem o contrato (ver PRECO-E-LICENCA.md).
- Nenhuma dependência artificial: o núcleo roda local em Python; a plataforma de IA é conta do cliente.
- Depoimento/caso público só com autorização escrita e texto aprovado pelo cliente.

## Riscos e travas do piloto

- **Escopo que cresce**: aditivo escrito ou fica fora. Sem exceção "rapidinho".
- **Cliente sem aprovador disponível**: pausa o relógio do piloto por escrito; não operar sem revisão humana.
- **Dado sensível**: anonimizar golden set; LGPD na minuta; credencial só nas contas do cliente.
- **Expectativa milagrosa**: reancorar nos critérios escritos na reunião semanal.
- **Um cliente por vez** até o processo provar que aguenta dois. [DIRETOR DECIDE quando abrir o segundo.]
