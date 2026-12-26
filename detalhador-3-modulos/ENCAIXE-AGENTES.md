# Encaixe: módulo do Detalhador ↔ agente-papel

| Módulo | Agente que alimenta | Quem detalha | Quem revisa | Quem assina |
|---|---|---|---|---|
| Arquitetura | **Arquiteta IA** (briefing, programa, memorial; padrão Rachel, Revit+Lumion) | Detalhador-arquitetura (esquadrias, quadro de acabamentos, famílias paramétricas) | Revisor independente (autor≠revisor) + compatibilização | Arquiteta humana, RRT |
| Civil | **Engenheiro civil assistente** (estrutura/concreto/fundações preliminares, verificadores testados) | Detalhador-civil (perfis, ligações, lista de fabricação) | Revisor independente + oráculos manuais | Engenheiro humano, ART |
| Mecânica | **Mecânico assistente** (fabricação/montagem, experiência do diretor Paulo) | Detalhador-mecânica (chapa, tubo, solda, corte) | Revisor independente + conferência de oficina | Engenheiro mecânico humano, ART |

## Fluxo comum
1. Agente-papel alimenta parâmetros validados (nunca dado inventado;
   ausente vira "a definir" declarado).
2. Módulo detalha: marcas, peças, quantitativo, DXF/IFC/PDF/CSV do
   mesmo modelo.
3. Revisor independente confere contra oráculo; autor não revisa o
   próprio trabalho (imposto por código na fila do escritório).
4. Compatibilização entre os três: vão de esquadria × estrutura,
   furo/passagem × perfil, peso × fundação — item reprovado ou não
   respondido bloqueia o "compatibilizado".
5. Assinatura humana com ART/RRT libera; sem ela, demonstração.
   Travas REV06 valem nos três módulos.

## Fila comum
Uma fila só (coordenador do Escritório LOPO+PHM): tarefa entra com
modalidade, papel responsável, revisor nomeado e critério de aceite;
estado visível — pronto, em curso, bloqueado com motivo nomeado.
