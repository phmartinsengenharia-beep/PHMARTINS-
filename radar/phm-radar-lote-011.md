# Radar PHM — Lote 011 (enxuto)
Diretor: Paulo · Data: 2026-12-26 · Custo zero · Nada instalado/contratado/publicado/comentado
Método: pesquisar → selecionar → verificar → eliminar duplicidade (lotes 001–010) → avaliar → exemplo próprio
Regra: só entra novidade que muda decisão. Engenharia preliminar; assinatura humana.

## Veredito em 30 segundos
Lote **não vazio, mas estreito**: 3 decisões mudam hoje — (1) auditar/atualizar servidores MCP de referência,
(2) não precificar agente WhatsApp abaixo do piso Meta nem apostar produto em assistente genérico no BR,
(3) adotar o padrão *propose-only* (agente propõe, humano aplica) como trava PHM. O resto é reserva ou descarte.
A conclusão antiga “não há ferramenta NBR livre madura” **permanece**, mas ganhou um candidato a vigiar:
StructureCraft (v0.1, “não use em projeto real”).

## Tabela de decisão
| # | Item | Fonte / data | Classe | Decisão PHM |
|---|---|---|---|---|
| 1 | MCP: 35 advisories em dez/2026 nos servidores de referência (5 críticas); v2.7.0 05/12, v2.8.0 11/12, v2.9.0 18/12; registry v1.8.36; **sem nova spec** (segue 2026-07-28; próxima 2027-03-30) | aiagentsinfo.com, checado 18/12/2026 contra APIs GitHub/npm/PyPI (secundária) | **APLICAÇÃO IMEDIATA** | Inventariar MCPs PHM (NicoChat e futuros); fixar versão, atualizar só após leitura do changelog, nunca expor filesystem/fetch sem patch; tratar registry como preview |
| 2 | Meta Business Agent (API): US$ 2,00/1M tokens ≈ US$ 0,04–0,05/msg (20–25k tokens/msg), sem tier grátis na API, cobra até na janela gratuita de anúncio | Doc. de preços Meta atualizada 02/12/2026, lida por layer3labs/chatpalbot 05–09/12/2026 (secundária sobre primária) | **APLICAÇÃO IMEDIATA** | Piso de precificação PHM (exemplo abaixo); agente próprio/terceiro pode sair mais barato por resposta — comparar sempre por conversa resolvida, não por token |
| 3 | Cade instaurou processo administrativo contra Meta/WhatsApp (PA 08700.012397/2025-63) + auto de infração pela cobrança a provedores de IA; medida preventiva mantida, sem decisão final | **Primária:** gov.br/cade, 11/12/2026 | **APLICAÇÃO IMEDIATA** (risco) | Não construir produto “assistente genérico no WhatsApp” apoiado na exceção BR (provisória); agente para cliente próprio segue distinto — manter opt-in, handoff humano e LGPD |
| 4 | StructureCraft: BIM+análise+dimensionamento aço/concreto em Rust, GPL-3.0, workspace Brasil (NBR 8681/8800/6118), CLI + MCP em modo `propose`; criado 28/11/2026, v0.1, 6 stars, autor declara “do not use for real projects”, tabelas ilustrativas | **Primária:** github.com/francisreboucas/structurecraft, lido 26/12/2026 | **RESERVA TECNOLÓGICA** (+ padrão imediato) | Não instalar/usar no R11; vigiar maturidade/validação. **Copiar já o padrão:** agente só propõe (`proposals.json` + ghost preview), humano aplica com token — vale p/ Revit, planilha e orçamento PHM |
| 5 | AWS Greenlight (preview 01/12/2026, re:Invent): regras em linguagem natural → políticas determinísticas verificadas, impostas **fora** do agente (AgentCore Gateway/Strands Box), deny-by-default, plugin p/ Claude Code/Codex; 7 regiões, sem sa-east-1, sem preço/GA | Anúncio AWS 01/12/2026 via cobertura que cita aws.amazon.com (secundária) | **RESERVA TECNOLÓGICA** | Não contratar (preview, fora do BR, enterprise). Reforçar trava PHM equivalente e barata: checagem determinística pré-ferramenta (lista branca + aprovação) em vez de confiar no prompt |
| 6 | Precificação agente B2B BR (levantamento 22/12/2026): plataformas R$ 49–997/mês; custo/resposta R$ 0,033–0,082 nas cotas; sob medida citado R$ 4–25 mil setup + R$ 1,2–6 mil/mês | cajunoar.com.br (preços lidos 22/12/2026, câmbio BC 21/12 R$ 5,6759) e aiagencyos (marketing, baixa confiabilidade) | **RESERVA TECNOLÓGICA** | Usar só como ordem de grandeza p/ proposta PHM; validar preço na página do fornecedor antes de qualquer número a cliente. Não repetir como “mercado oficial” |
| 7 | Steltic: agente open-source (MIT) p/ aço AISC 360/341/358 + ASCE 7-22, OpenSees, relatório de cálculo; “not for construction”, bases AISC não abertas | **Primária:** github.com/Steltic/steltic (criado 22/07/2026) | **RESERVA TECNOLÓGICA** | Sem NBR = sem uso direto no R11; aproveitar só a arquitetura (modelo + relatório + viewer + BYO-LLM) como referência de desenho do verificador PHM |
| 8 | Revit/Lumion IA: Lumion 2026 (upscaler 4x, LiveSync, suporte Revit 2027) e Revit MCP/Assistant já cobertos; DynamoMCP é de 10/11/2026 | mgfx.co.za (~190 dias) e aicivilhub, balanço 10/12/2026 | **DESCARTADO** (duplicidade) | Nada muda decisão neste lote; manter posição dos lotes anteriores (write-tools em Tech Preview = testar só em cópia) |
| 9 | IBeam Studio 1.0: verificação de perfis só Eurocode 3 (2005/2022), Windows, gratuito | **Primária:** Zenodo, 10/12/2026 | **DESCARTADO** | Sem NBR e sem código-fonte auditável citado; não serve de cross-check do R11 |
| 10 | Coforge Nuuron ADLC (02/12/2026) e Siemens Mendix headless (beta 18/12/2026): governança enterprise de agentes | unite.ai / tiinside.com.br, dez/2026 | **DESCARTADO** | Mesmo padrão já absorvido (eval antes de construir, gates); custo/escala enterprise incompatíveis com PHM hoje |

## Exemplo próprio (custo zero, sem instalar nada)
**Piso WhatsApp:** 300 conversas/mês × 7 respostas = 2.100 respostas.
- Meta Business Agent: 2.100 × US$ 0,04–0,05 = **US$ 84–105 ≈ R$ 477–596/mês** (câmbio R$ 5,6759 de 21/12/2026); ≈ **R$ 1,79/conversa**.
- Plataformas BR do levantamento: R$ 147 (2.500 créditos) a R$ 199 (5.000 interações) cobririam o volume — **se** a cota/modelo bastarem.
- Leitura PHM: vender “agente WhatsApp” abaixo de ~R$ 600/mês + suporte/handoff é subsidiar a Meta;
  precificar por conversa resolvida com teto de uso e excedente explícito. Conferir elegibilidade do número/conta antes de prometer.

**Padrão propose-only (StructureCraft → PHM):** toda escrita de agente em modelo/planilha/orçamento nasce como
proposta versionada (quem, o quê, por quê), com prévia e aplicação só por aprovação humana registrada.
É a mesma trava permanente do diretor, agora com desenho concreto e gratuito para copiar.

## O que NÃO mudou
- Nenhuma ferramenta livre madura/auditável p/ NBR 8800/6118 apareceu; StructureCraft é embrião, não exceção.
- Spec MCP não mudou em dezembro; o risco novo é **segurança de implementação**, não protocolo.
- WhatsApp: atendimento ao cliente próprio continua permitido; o litígio é sobre assistente genérico de terceiro.

## Pendências (sem ação externa)
1. Inventário de versões MCP em uso no PHM e conferência contra os advisories de dezembro (leitura, custo zero).
2. Vigiar StructureCraft: releases, validação numérica publicada, cobertura real NBR 8800 (ligações, estabilidade, 2ª ordem).
3. Confirmar na fonte Meta (conta do Paulo) elegibilidade/preço BR do Business Agent antes de qualquer proposta.
4. Acompanhar defesa da Meta no PA do Cade e eventual mudança da medida preventiva.
5. Próximo radar: só reabrir Revit/Lumion se houver GA de write-tools ou preço; MCP na janela da spec 2027-03-30.

## Fontes (URLs como retornadas pela busca)
- https://www.gov.br/cade/pt-br/assuntos/noticias/cade-instaura-processo-administrativo-contra-a-meta-por-restricoes-a-oferta-de-servicos-de-inteligencia-artificial-no-whatsapp
- https://github.com/francisreboucas/structurecraft
- https://github.com/Steltic/steltic
- https://zenodo.org/records/25059102
- https://www.aiagentsinfo.com/research/mcp-december-2026-security-advisories-registry-seps
- https://www.layer3labs.io/guides/meta-business-agent-whatsapp
- https://cajunoar.com.br/blog/quanto-custa-um-agente-de-ia
- https://servernewshub.com/aws-greenlight-preview-2026/
- https://aicivilhub.com/en/articles/ai-bim-autodesk-assistant-mcp-forma/
