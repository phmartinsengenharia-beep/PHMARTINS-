# Radar PHM — Lote 003 (25/12/2026)

Frentes: fabricação/PCP · financeiro · memória de agentes. Nada contratado, instalado ou publicado.

## APLICAÇÃO IMEDIATA

1. **Padrão de memória PHM confirmado:** arquivo Markdown versionado (o que já fazemos com Drive + memória do Mestre) é o modelo que o Letta adota; Mem0 é camada que se acopla, Zep/Graphiti guarda validade temporal do fato. Decisão PHM: manter arquivo como fonte, avaliar Mem0 só se o atendimento precisar lembrar cliente entre conversas. Risco: benchmark de fornecedor é autorrelatado.
2. **Fluxo do Caixa** (grátis, 50 lançamentos/mês, contas a pagar/receber, importação de boleto/XML): referência de controle financeiro simples para PME. Agente: escritório/financeiro. Risco: dado financeiro em SaaS de terceiro; avaliar antes de lançar dado real.

## RESERVA TECNOLÓGICA

3. **frePPLe Community** (MIT): planejamento e sequenciamento de produção com gargalo (TOC), ao lado do sistema atual, entrada por CSV/API. Problema: PCP da fabricação. Risco: exige cadastro de BOM/roteiro limpo; piloto com dado fictício antes.
4. **ERPNext** (GPL, auto-hospedado) e **Odoo Community MRP**: ERP aberto com ordem de produção. Problema: indústria/escritório integrados. Risco: trocar ERP é projeto grande; só com BSPA e piloto.
5. **Timefold Solver** (Apache 2.0): motor de sequenciamento restrito. Problema: corte/montagem/equipe. Risco: exige desenvolvedor Java/Kotlin ou modelo próprio.
6. **Mem0 / Zep / Letta** como produto: reserva para quando a memória do atendimento virar gargalo medido.

## DESCARTADO

- MES novos sem adoção comprovada em fábrica real (SmartMOM, Virtual Path) para produção PHM agora; AGPL exige revisão jurídica antes de embutir.
- Trocar de ERP por impulso de curso: sem piloto, não.

## Consumo

Lote por busca. Cota semanal em 23% na última conferência.
