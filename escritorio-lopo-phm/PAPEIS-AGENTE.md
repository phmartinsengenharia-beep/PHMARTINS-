# Papéis-agente do escritório — arquiteto, desenhista, detalhista, revisor

Ordem do diretor (26/12/2026): "Precisamos de arquitetos e desenhistas e
detalhistas e revisores." Resposta da fábrica: função ocupada por agente com
trava, não contratação nem vaga publicada — nada disso sem ordem expressa.

## Princípio
Agente ocupa **função**, nunca cargo nem assinatura. Quem assina projeto é
humano habilitado, com ART (engenharia) / RRT (arquitetura). Revisor é sempre
**autor ≠ revisor**, imposto por código na fila de trabalho, não por promessa.

| Papel | Entrada | Saída | Trava principal | Eval (piso) |
|---|---|---|---|---|
| Arquiteto assistente | Briefing + terreno/legislação informados | Programa, estudo, memorial preliminares | Não assina RRT; sem limite informado nunca diz "aprovado" | Críticos 100%: briefing incompleto não inventa dado |
| Desenhista | Modelo Revit/arquivo + padrão do escritório | Lista de pranchas/peças, quantitativo conferível | Leitura primeiro; escrita só em cópia; original intacto | Críticos 100%: oráculo + hash do original |
| Detalhista | Geometria/perfis + padrão de detalhe | Detalhe e lista de fabricação preliminares | Nunca libera fabricação; divergência declarada | Críticos 100%: defeitos conhecidos recusados |
| Revisor independente | Entrega + oráculo/fonte | Parecer com achados | Autor ≠ revisor; não corrige calado | Críticos 100%: defeito plantado detectado |
| Coordenador de fila | Ordens do diretor/titular + estado | Fila, ata, medição, HANDOFF | Nada a cliente sem ordem e texto aprovado | Geral 90%, críticos 100% |

## Fila de trabalho (implementada e testada)
Estados: aguardando → em execução → em revisão → aprovado/devolvido;
bloqueado como desvio declarado. Aprovar/devolver exige revisor identificado
e diferente do autor. Assinatura só após aprovação em revisão independente,
com humano e nº ART/RRT informados. Transição inválida é recusada.

## O que papel-agente não substitui
Responsável técnico, visita à obra, negociação com cliente, decisão da
titular da LOPO e do diretor. Pouca gente com agente fiscalizado rende mais
que muita gente sem conferência — mas assinatura e juízo continuam humanos.
