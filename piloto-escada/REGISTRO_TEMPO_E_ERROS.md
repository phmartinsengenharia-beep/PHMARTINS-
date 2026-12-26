# Registro de tempo e erros — modelo de medição do piloto

Objetivo: no piloto real, medir quanto tempo cada etapa leva e quantos erros
aparecem em cada conferência, para saber onde a Fábrica PHM ganha ou perde.
A tabela 1 é o modelo vazio (usar no caso real). A tabela 2 traz os tempos
desta execução fictícia, declarados como modelo — são tempos de produção do
pacote-modelo, NÃO tempos medidos de obra/oficina e NÃO servem como padrão.

## Tabela 1 — modelo vazio (caso real)

| etapa | início | fim | minutos | responsável | erros encontrados | retrabalho (min) | observação |
|---|---|---|---|---|---|---|---|
| Medida em campo | | | | | | | |
| Croqui paramétrico | | | | | | | |
| Lista de corte | | | | | | | |
| Orçamento cotado | | | | | | | |
| Conferência independente | | | | | | | |
| Liberação/assinatura | | | | | | | |
| Fabricação | | | | | | | |
| Montagem | | | | | | | |

## Tabela 2 — execução fictícia (modelo declarado, 2026-12-26)

| etapa | minutos (modelo) | erros | observação |
|---|---|---|---|
| Entrada fictícia + cálculo paramétrico | 10 | 0 | caso montado para fechar conta manual exata (17×170=2890) |
| Croqui SVG planta/corte | 5 | 0 | esquemático, sem detalhamento de ligação |
| Lista de corte + corte em barra | 5 | 0 | 8 barras declaradas de 6000 mm |
| Orçamento zerado a cotar | 3 | 0 | estrutura pronta, preços pendentes de cotação real |
| Conferência independente (26 verificações) | 7 | 0 | conta manual separada do código do autor |
| Pacote de liberação + registro + README | 5 | 0 | todos os gates pendentes |
| Selftest + zip + Drive/GitHub | 5 | 0 | ver README |
| **Total modelo** | **40** | **0** | tempo de script (selftest) medido na execução: ver saída do comando |

## Registro de erros — modelo

| # | etapa onde nasceu | etapa onde foi achado | descrição | gravidade | correção | tempo perdido (min) |
|---|---|---|---|---|---|---|
| EX-01 (exemplo fictício) | medida | conferência | altura divergente da medida de campo | alta | remediar antes de cortar | — |
| | | | | | | |

Regra do piloto: erro achado na conferência conta como ganho do processo;
erro que chega à fabricação conta como falha do processo. Meta do piloto
real: zero erro de medida/corte chegando à oficina.
