# Mapa de dores — muito serviço, pouca gente (engenharia + arquitetura)

Onde o tempo some num escritório enxuto e qual automação já testada ataca cada dor.
Estado honesto: "testado" = oráculo/eval fictício verde; nenhum módulo abaixo
está homologado em produção LOPO (produção/usuários/banco não verificados).

## Arquitetura / interiores (LOPO, Rachel — Revit + Lumion)
| Dor | Tempo que some | Automação | Estado |
|---|---|---|---|
| Briefing incompleto vira retrabalho | Reunião repetida, chute | Briefing guiado Arquiteta IA (não inventa dado) | testado v0.1 |
| Programa de necessidades na mão | Planilha refeita | Programa + circulação calculados | testado |
| Taxa/coeficiente/recuo conferidos tarde | Revisão de projeto | Conferência declarada (sem limite informado, nunca "aprovado") | testado |
| Memorial descritivo do zero | Horas de texto | Memorial preliminar gerado | testado |
| Quantitativo elétrico na mão | Contar ponto e fio | Módulo elétrico (pontos, fio, lista) | testado v0.1 |
| Alvenaria/piso/pintura na mão | Contar bloco, lata, m² | **Novo:** quantitativo de acabamentos | testado neste pacote |
| Compatibilização só no olho | Clash descoberto na obra | **Novo:** checklist arq×est×inst | testado neste pacote |
| Família Revit repetida | Modelar janela de novo | Famílias paramétricas próprias (fila, pós-treino Rachel) | proposto |
| Render/apresentação | Montar prancha de venda | Material pós-Lumion (fila) | proposto |

## Engenharia / obra (PHM)
| Dor | Tempo que some | Automação | Estado |
|---|---|---|---|
| Atendimento e triagem | WhatsApp/Instagram o dia todo | Triagem NicoChat ativa | em operação |
| Orçamento e proposta | Conta refeita, erro de soma | Calculadora Decimal + proposta padrão | testado |
| RDO | Diário atrasado | RDO digital validado | testado |
| Cronograma físico-financeiro | Planilha frágil | **Novo:** curva mensal com soma travada em 100% | testado neste pacote |
| Medição de obra | Conferência manual, retenção | **Novo:** medição com acima-do-contratado sinalizado | testado neste pacote |
| Ata de reunião | Decisão sem dono/prazo | **Novo:** ata estruturada com pendência de governança | testado neste pacote |
| Edital público | Procurar na mão | Radar PNCP | testado v0 |
| Lead desorganizado | Mensagem perdida | Organizador de leads | testado |
| Cálculo estrutural preliminar | Conferência lenta | 28+ módulos de engenharia + Agente PHM 25 ferramentas | testado, preliminar |
| Detalhamento/fabricação | Lista manual | Lista preliminar + corte ótimo | testado, nunca libera fabricação |

## Regra do mapa
Automação entra onde há oráculo conferível. Onde não há conferência possível
(legislação real, preço de mercado, assinatura), o sistema declara a lacuna
em vez de preencher com chute — é isso que permite pouca gente sem perder controle.
