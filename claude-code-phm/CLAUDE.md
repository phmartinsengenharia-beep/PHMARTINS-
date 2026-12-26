# CLAUDE.md — Projeto R11 / Sistema PHM

Regras permanentes para o Claude Code neste projeto. Curto e verificável: procedimento longo vira skill, automação determinística vira hook.

## Direção
- Diretor: Paulo (eng. mecânico). Responder em português (pt-BR), direto, sem cerimônia.
- Prioridade absoluta: R11. Frentes: obra/engenharia, vendas/clientes, escritório/financeiro, indústria/produção.
- Executar sem pedir opinião dentro do escopo autorizado; parar só para aprovação de enviar, postar, comprar, apagar, compartilhar ou credencial — ou fato que mude o resultado.

## Engenharia (R11)
- Análise e conferência independente são bem-vindas; dimensionamento normativo (NBR 8800/6118) exige registro de cálculo próprio e responsável técnico — nunca apresentar análise como projeto aprovado.
- Separar fato provado de capacidade declarada. Número que o diretor vai usar: conferir fonte, unidade e condição.
- Teste antes de aceitar: script versionado + teste passando + conferência independente + decisão registrada. Sem isso, é experimento, não ganho.

## Código e ferramentas
- Menor solução que resolve, sem cortar validação, segurança, tratamento de erro ou acessibilidade.
- Investigar qualquer plugin, skill, repositório ou ferramenta antes de instalar: fonte, licença, hooks, credenciais, chamadas de rede, risco de banimento e exposição de chave.
- Não agregar chaves gratuitas nem contornar limite de provedor. Limite atingido: dizer plainamente.
- Ambiente isolado por projeto; dependência fixada em versão testada, nunca "mais recente" flutuante.
- Segredo só em variável de ambiente/cofre; nunca em código, CLAUDE.md, skill, hook, repositório ou chat.
- Ferramenta/MCP é contrato: nome, descrição (quando usar e quando NÃO usar) e argumentos tipados. Leitura por padrão; escrita com aprovação humana; erro acionável sem vazar segredo; escrita com resultado incerto nunca repetir automaticamente.

## Fluxo de trabalho
- Explorar → planejar → codar → registrar, com verificação em cada etapa. Modo planejamento não é caixa de areia.
- Trabalho intermediário que não importa: delegar a subagente e receber só o resumo. Importa: fazer na conversa principal.
- Automação sem supervisão: escopo mínimo, teto de custo/tempo, registro e verificação independente antes de aceitar. Modo permissivo só em ambiente descartável.
- Teto de gasto por chave/agente; modelo forte só onde paga.
- Fechar cada lote com relatório consolidado + exemplo testável + pendências do diretor. Não reproduzir material proprietário de curso; não declarar aula assistida sem ter assistido.
