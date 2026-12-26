# Pacote de envio ao Claude Code — hora certa, ordem do diretor

Não executar nada na máquina do diretor sem a ordem dele. Quando ele
disser "manda pro Code", colar a ordem abaixo na sessão local.

## Ordem de trabalho (colar)
"Você é o operador local PHM. Contexto: R11 e Detalhador de estrutura
em produção aí; o Detalhador evolui para 3 módulos (mecânica, civil,
arquitetura) sobre núcleo comum — desenho em
detalhador-3-modulos/ARQUITETURA-3-MODULOS.md no GitHub
phmartinsengenharia-beep/PHMARTINS-. Tarefas, nesta ordem:
1. Corrigir os 3 defeitos REV06 (peça > barra recusada; todas as
   barras da marca lidas com folga única; quantidade true recusada),
   um teste-oráculo por defeito, suíte inteira reexecutada.
2. Extrair o núcleo comum (entrada validada, marcas, quantitativo,
   saídas DXF/IFC/PDF/CSV) sem mudar comportamento da estrutura.
3. Ligar o módulo arquitetura já testado (esquadrias/quadro) ao núcleo.
4. Esqueleto do módulo mecânica com um caso fictício oráculo.
Gates: autor ≠ revisor; nada liberado para fabricação; dados
fictícios; sem credencial; commit por etapa com mensagem clara;
relato honesto do que não foi verificado (plotagem A3 inclusive)."

## Critério de aceite
- 3 defeitos com teste que falha antes e passa depois.
- Suíte completa verde, saída colada no relatório.
- Caso fictício por módulo conferindo com conta manual declarada.
- HANDOFF atualizado; pendências nomeadas, nenhuma escondida.
