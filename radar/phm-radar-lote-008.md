# Radar PHM — Lote 008 (25/12/2026)

Método: pesquisar → selecionar → verificar → eliminar duplicidade (lotes 001–007 lidos) → avaliar → classificar. Nada contratado, comprado, assinado, instalado ou publicado. Fato provado separado de marketing; fontes com link.

## 1. PRIORIDADE — Aposentadoria de GPTs customizados e Actions: CONFIRMADO na fonte oficial

**Veredito: não é rumor. É fato oficial da OpenAI, e o prazo padrão JÁ PASSOU.**

Fonte oficial principal: *Custom GPT retirement and migration FAQ* — OpenAI Help Center: https://help.openai.com/en/articles/20001519-custom-gpt-retirement-and-migration-faq (lida em 25/12/2026). Corroborada por *Configuring actions in GPTs* (https://help.openai.com/en/articles/9442513-configuring-actions-in-gpts?silentLogin=done), *Plugins in ChatGPT* (https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) e *Sharing and publishing GPTs* (https://help.openai.com/en/articles/8798878-sharing-and-publishing-gpts?silentLogin=done).

### Fatos provados (texto oficial)

- **GPTs customizados aposentados em todos os planos do ChatGPT.** Prazo padrão: **11/12/2026 às 10h Pacific (18h UTC)** — ou seja, há 14 dias.
- Exceção: workspaces **FedRAMP** e **Enterprise com adiamento aprovado e qualificado** aposentam em **28/02/2027**. Não vale para conta pessoal (Free/Go/Plus/Pro).
- Depois da data aplicável: o GPT **some da barra lateral**, link de GPT não migrado mostra **Not Found**, upgrade de plano **não restaura**. **O histórico de conversas permanece acessível** — não precisa de ação para preservar as conversas.
- **Voz com GPT customizado acabou em 11/12/2026**, mesmo para quem tem adiamento.
- **Migração para plugin:** instruções viram uma *skill* dentro do plugin; arquivos de conhecimento são copiados como arquivos de referência; apps conectados entram como apps. **O modelo escolhido não transfere.** Migração usa a **última versão publicada** (rascunho não transfere); o plugin nasce privado, sem instalar nem dar acesso a ninguém automaticamente.
- **Actions NÃO transferem** — nem na migração no prazo. Funcionalidade que depende de Action **não funciona no plugin** até reconstruir a integração: app conectado equivalente ou **servidor MCP próprio** (exige setup técnico; acesso depende do plano/workspace). A documentação de desenvolvedores diz o mesmo: páginas de GPT Actions hoje abrem com "use só se ainda consegue editar um GPT não migrado; para plugin, substitua a action" (https://developers.openai.com/api/docs/actions/getting-started).
- **Janela de migração já fechou para conta pessoal:** depois de 11/12, migrar pela interface é só para clientes com adiamento. Admin Enterprise pode migrar pelo plugin *ChatGPT Admin* até 28/02/2027 (não prorroga o uso do GPT original).
- Contas pessoais **não criam nem publicam GPT novo** mais. Criação nova em Enterprise afetado acabou em 26/10/2026 (exceto FedRAMP).
- Alternativa oficial sem plugin: **Projeto do ChatGPT** (instruções em *Project settings* + arquivos de referência). Não transfere Actions nem compartilhamento; conversas antigas do GPT não entram no projeto.
- Plugin migrado **pode responder diferente** — a OpenAI manda testar com prompts familiares + um caso difícil antes de confiar.

### Impacto prático para o SCC/MEC (o GPT do diretor)

O que **não** sabemos sem olhar a conta do diretor: como o SCC/MEC está montado hoje. Três cenários:

1. **Era GPT customizado em conta pessoal e não foi migrado** → ele já não existe como GPT desde 11/12; restam as conversas no histórico. Se o diretor conversou com o "SCC/MEC" depois de 11/12 (e conversou — missões de 24/12), então ou já houve migração para plugin/projeto, ou o sistema vive em conversa comum/projeto com instruções coladas — o que é boa notícia: o cérebro não estava só no contêiner aposentado.
2. **Foi migrado para plugin** → instruções e conhecimento sobreviveram como skill + referência; **Actions, se existiam, quebraram silenciosamente** e precisam ser reconstruídas (app ou MCP). Testar qualquer integração que o SCC/MEC alegue ter.
3. **Workspace com adiamento** → prazo real 28/02/2027; migrar com calma, mas migrar.

Em qualquer cenário, a lição PHM é a do lote 007, agora provada: **contêiner de plataforma morre; arquivo próprio sobrevive.** Instrução em Markdown + conhecimento no Drive + skill/MCP portável é a arquitetura certa.

### Plano de contingência PHM (executar já, custo R$ 0)

1. **Inventário (diretor, 10 min no ChatGPT):** o SCC/MEC aparece como plugin, projeto ou conversa? Existe "My GPTs / Migrate to plugin"? Havia Actions configuradas (integração com API externa)? Anotar o cenário (1, 2 ou 3 acima).
2. **Exportar tudo que é exportável:** Settings → Data controls → Export (contas Free/Go/Plus/Pro; pode levar até 7 dias; ZIP com `conversations.json` e arquivos). Fonte oficial: https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt — atenção: export **não** transfere instruções customizadas, memórias nem GPTs (https://help.openai.com/en/articles/9106926-transfer-exported-conversations-between-chatgpt-accounts?silentLogin=done); por isso o passo 3 é manual.
3. **Salvar o cérebro em arquivo próprio, na caixa postal Drive PHM já criada:** instruções completas do SCC/MEC em Markdown, lista e cópia dos arquivos de conhecimento, schemas OpenAPI das Actions (se existiam), *conversation starters*, modelo usado. Sem isso, reconstrução vira arqueologia em histórico de conversa.
4. **Reconstruir em duas casas (redundância):** (a) **Projeto do ChatGPT** com instruções + arquivos — continuidade imediata para o diretor; (b) **skill portável** (formato Claude Code já portado no pacote de 25/12) + memória em Markdown no Drive — a casa que não depende da OpenAI.
5. **Actions → MCP:** se alguma Action fazia trabalho real, reconstruir como servidor MCP próprio (padrão já adotado no NicoChat) ou app conectado equivalente; testar antes de confiar, como manda a OpenAI.
6. **Teste de aceitação:** 5–10 prompts familiares do SCC/MEC (golden set, lote 006) rodados na casa nova e comparados com respostas antigas do histórico. Divergência relevante = ajustar instrução, não torcer.
7. **Regra permanente:** nenhum sistema PHM vive só dentro de recurso fechado de plataforma. Toda instrução/conhecimento nasce ou é espelhado em arquivo no Drive PHM no mesmo ciclo.

**Pendência do diretor:** confirmar o cenário do SCC/MEC (passo 1) e autorizar o export (passo 2) — são ações na conta dele.

---

## 2. Varredura nova (sem repetir lotes 001–007)

### APLICAÇÃO IMEDIATA (grátis ou já contratado)

**1. PackingSolver — corte ótimo de perfis/barras e chapas, MIT, com versão web sem instalar** (indústria/R11)
Fato: solver de corte/packing (fontanf/packingsolver, MIT, ativo em dez/2026, 362 stars) com módulo **1D para barras, tubos, perfis e vigas** — "construção em aço" é caso de uso declarado — minimizando número de barras e mantendo retalhos longos; também nesting 2D irregular para plasma/laser. Disponível como biblioteca C++, CLI, pacote Python (≥3.12) e **página web que roda no navegador** (testar sem instalar nada). Fonte: https://github.com/fontanf/packingsolver
Problema PHM: plano de corte de perfis de 6/12 m a partir da lista de peças do R11/orçamento, com retalho reaproveitável em vez de sucata — economia direta de aço. Agente: R11/fábrica de software (skill de plano de corte). Risco: conferir kerf (largura do corte), ângulos de corte (mitra) e tolerância — solver 1D trata comprimento; validar com um caso real conhecido antes de confiar. Custo: R$ 0.

**2. Gemini Notebook (ex-NotebookLM) gratuito — caderno por obra/edital/norma, com citação** (escritório/construção)
Fato: conta Google sem plano pago tem **100 cadernos, 50 fontes por caderno**, fonte até 500 mil palavras/200 MB (PDF, DOCX, planilha, site, vídeo com legenda); respostas **citam o trecho da fonte**; renomeado para Gemini Notebook em jul/2026. Fontes: https://atraca.com.br/o-que-e-notebooklm/ · https://gruponinja.com.br/blog/notebooklm-o-que-e/ (conferidos nas páginas oficiais do Google em dez/2026).
Problema PHM: um caderno por obra (contrato, memorial, ART, e-mails), um por edital PNCP (lote 007) e um de normas — pergunta respondida com fonte apontada, sem alucinação solta; serve também de estudo dirigido do diretor (resumo em áudio). Agente: escritório/Universidade PHM. Risco: dado de cliente em nuvem Google (já é onde o Drive PHM vive — mesma decisão, não nova); limite de uso renova a cada 5h com teto semanal. Custo: R$ 0 (conta já existente).

**3. Modelo de RDO gratuito sem cadastro (PDF/Word/Excel)** (construção)
Fato: modelo de Relatório Diário de Obra com 22 campos para download grátis, sem e-mail nem cadastro, atualizado em 25/12/2026. Fonte: https://siapp.cc/pt/templates/rdo-relatorio-diario-de-obra
Problema PHM: padronizar o RDO das montagens (efetivo, clima, atividades, paralisações, ocorrências) — prova documental para medição, aditivo e disputa. Agente: obra/escritório. Risco: é modelo de terceiro que vende app (marketing no entorno); usar o formulário como referência e gerar o **modelo próprio PHM** (planilha/Doc no Drive), não depender do site. Custo: R$ 0.

### RESERVA (guardar, não adotar agora)

**4. WhatsApp Flows — formulário de orçamento dentro da conversa** (vendas/clientes)
Fato: recurso oficial da Meta: telas de formulário nativas dentro do WhatsApp (tipo de serviço, medidas, prazo), resposta volta estruturada por webhook; **só na API oficial (Business Platform), exige empresa verificada**; não existe no app WhatsApp Business comum; sem cobrança própria do Flow — paga-se a mensagem que o carrega (dentro das 1.000 de serviço grátis/mês do lote 005). Fontes: https://growsoft.io/whatsapp-flows/ · https://crpro.com.br/blog/formulario-no-whatsapp (conferidos na doc da Meta em dez/2026).
Aplicação PHM: substituir a sequência de perguntas da triagem por um formulário único de pedido de orçamento quando o WhatsApp oficial entrar (decisão pendente do diretor). Verificar antes se o NicoChat suporta Flows — se não, é critério na escolha do provedor. Risco: não abre no WhatsApp Web; formulário longo derruba conversão — 2 telas no máximo.

**5. deepnest-next — nesting true-shape de chapa para plasma, MIT** (indústria)
Fato: fork comunitário mantido do Deepnest (original parado desde 2021), MIT, uso comercial livre, importa SVG/DXF, peça dentro do vazado da outra, common-line, exporta layout de corte (não gera G-code — CAM da máquina continua). Release 1.5.6 (mai/2025), código ativo em out/2026. Fontes: http://github.com:443/deepnest-next/deepnest · https://lapas.io/alternatives/deepnest/
Aplicação PHM: aproveitamento de chapa (gussets, chapas de ligação, base plates) se/quando houver corte CNC próprio ou terceirizado com DXF nosso. Fica em reserva porque o PackingSolver (item 1) cobre parte do problema e instalação exige autorização. Risco: um arquivo do núcleo com GPLv3 segundo uma fonte — uso interno sem problema; não embutir em produto sem revisão.

**6. Google AppSheet — app de campo (RDO/inventário QR) a partir de planilha** (indústria/obra/escritório)
Fato: criar e testar é grátis (até 10 usuários de teste); **publicar para a equipe é pago** (Starter US$ 5, Core US$ 10/usuário/mês), **mas o Core vem incluído na maioria das edições pagas do Google Workspace** (Business Starter/Standard/Plus etc.). Leitura de código de barras/QR e NFC só no Core. Fontes: https://greenwolftechlabs.com/appsheet-pricing/ · https://fastapps.com.br/glide-softr-appsheet-apps-planilhas/ (preços conferidos nas páginas oficiais em dez/2026).
Aplicação PHM: protótipo grátis já de app de inventário de perfis/retalhos com QR e de RDO com foto, sobre planilha Sheets que já usamos. Decisão depende de um fato que não temos: **qual é a edição do Workspace da conta PHM** — se for Business, o app publicado custa R$ 0 adicional. Risco: "grátis" é só protótipo; não prometer app à equipe antes de confirmar a edição.

**7. Playwright MCP + Test Agents (Microsoft, Apache-2.0) — teste de navegador para a fábrica de software** (fábrica de software)
Fato: servidor MCP oficial da Microsoft que dá navegador ao agente (árvore de acessibilidade, sem screenshot), grátis/open-source, Node 20+; o Playwright também traz Test Agents gratuitos (planner/generator/healer) que escrevem e consertam testes E2E. A própria Microsoft recomenda CLI+skills para agente de código (menos tokens) e MCP para loops longos/exploratórios; não é fronteira de segurança — perfil isolado sempre. Fontes: https://corpoagents.com/en/articles/playwright-mcp · https://ficusroot.us/testsprout/vs-playwright-mcp/
Aplicação PHM: quando a fábrica PHM tiver interface web (calculadora de orçamento, site Grupo PHM, triagem), o gate de CI do lote 006 ganha teste de navegador de verdade. Reserva porque instalação no Claude Code do diretor exige autorização e hoje o gargalo é outro. Custo: R$ 0 + tokens.

**8. Atlas CMMS — manutenção preventiva open-source auto-hospedado** (indústria)
Fato: CMMS AGPL-3.0 (ordens de serviço, preventiva, ativos, estoque de peças), Docker + PostgreSQL, ativo (release v1.9.0 set/2026). **Ressalva honesta:** fontes divergem sobre a edição gratuita — marketing fala "ilimitado", análise recente aponta tetos (5 usuários técnicos, 50 ativos, 30 OS abertas) e recursos avançados via chave paga. Fontes: https://ownware.io/guides/best-self-hosted-maintenance-software · https://cgt.octabyte.io/alternatives/limble/
Aplicação PHM: manutenção de máquinas da fabricação (serra, solda, plasma, ponte) quando houver servidor/VPS decidido (pendência antiga). Reserva: sem hospedagem definida, planilha de preventiva ganha de sistema parado. Risco: AGPL + tetos da edição grátis + custo de manter servidor atualizado.

### DESCARTADO (neste lote)

- **Apps de RDO/diário de obra "grátis"** (ObraFácil, Diário de Obra Online, OrçaFascio etc.): o grátis é trial de 30 dias, 1 obra, PDF com marca d'água ou módulo pago — marketing, não gratuidade. O caminho PHM é modelo próprio (item 3) e, se um dia, AppSheet (item 6). Fonte: https://appobrafacil.expertbr.com/pt-br/
- **Cutting-Optimization-Pro e similares de GitHub sem manutenção** (crawl de ~1 ano, README com placeholder): o PackingSolver (item 1) é superior e mantido. Fonte: https://github.com/opestro/Cutting-Optimization-Pro

## Pendências para o diretor

1. **SCC/MEC:** confirmar cenário (plugin/projeto/conversa; havia Actions?) e autorizar o export de dados do ChatGPT — plano de contingência acima.
2. **Workspace Google:** qual a edição da conta PHM? Define se AppSheet publicado é R$ 0 (item 6).
3. **NicoChat suporta WhatsApp Flows?** Perguntar/verificar antes da decisão do WhatsApp oficial (item 4).
4. Autorização futura (não agora): instalar PackingSolver/deepnest/Playwright MCP para teste com caso real.

## Consumo

Lote feito só com buscas e leitura de fontes (sem instalação, sem contratação). GPTs/Actions confirmado na fonte oficial; demais achados com fonte e data de conferência dos terceiros citadas.
