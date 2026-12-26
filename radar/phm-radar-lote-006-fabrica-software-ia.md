# Radar PHM — Lote 006: Fabricação de Software por IA (25/12/2026)

Missão do diretor: "PROSSIGA PARA ASSUNTOS LIGADOS A FABRICAÇÃO DE SOFTWARE POR IA".
Método: pesquisar → selecionar → verificar → eliminar duplicidades → avaliar aplicação → exemplo próprio → encaminhar.
Nada instalado, contratado, criado ou publicado neste lote. Fato provado separado de promessa de marketing.

## Veredito em uma frase

A PHM **já tem as peças** da fábrica (Claude assinado + Claude Code, Mestre/Muse, NicoChat MCP, Drive, Asimov); o que falta não é ferramenta nova — é **processo com gates**: spec antes do código, autor ≠ revisor, teste que pode falhar, e custo por tarefa medido. Comprar "agência/fábrica" pronta agora seria duplicar o que já pagamos.

---

## APLICAÇÃO IMEDIATA (grátis ou já contratado)

### 1. Spec-Driven Development (SDD) — método, não produto
- **O que é:** inverter a ordem — a especificação é o artefato principal; plano, tarefas e código derivam dela. Fluxo de referência do GitHub Spec Kit (open-source, MIT): constitution → specify → clarify → plan → checklist → tasks → analyze → implement → converge. Ambiguidade vira estado nomeado, não chute do agente.
- **Fato provado:** Spec Kit é do GitHub, MIT, integra Claude Code entre 40+ agentes; instalação é via CLI Python (`uv tool install specify-cli`). Fonte: https://github.com/github/spec-kit
- **Aplicação PHM:** adotar o **método** já, sem instalar nada: toda entrega da fábrica nasce como `spec.md` (o quê, critérios de aceite, casos de borda) → `plan.md` (como) → `tasks.md` (passos verificáveis) → código. Isso é exatamente a disciplina que o R11 exige (norma, premissa, critério) aplicada a software.
- **Reserva dentro do item:** instalar o Spec Kit CLI no computador do diretor só depois de investigar o pacote e com autorização — o método não depende dele.

### 2. AGENTS.md — o padrão aberto de instruções do repositório
- **O que é:** arquivo Markdown na raiz do repo dizendo ao agente: comandos exatos de build/teste, estrutura, regras, limites (o que não tocar), handoff. Surgiu em 2025, hoje sob a Agentic AI Foundation (Linux Foundation), lido por Codex, Copilot, Cursor, Gemini CLI, Aider, goose e outros; Claude Code lê AGENTS.md quando não há CLAUDE.md (ou via `@AGENTS.md` dentro do CLAUDE.md).
- **Fato provado:** estudo de jan/2026 (124 PRs, 10 repos) mediu −28,6% de tempo mediano e −16,6% de tokens de saída com AGENTS.md presente, qualidade comparável. Fontes: https://sclaude.dev/materials/agents-md.html · https://www.llms.blog/posts/agents-md-won-the-filename-the-dialects-survived
- **Aplicação PHM:** nosso CLAUDE.md do pacote R11 ganha um irmão AGENTS.md com o mesmo núcleo — assim qualquer agente futuro (não só Claude) trabalha sob as mesmas regras PHM. Custo zero, é texto.

### 3. Papéis separados no Claude Code: spec / arquiteto / implementador-testador / revisor
- **O que é:** subagents são arquivos Markdown com frontmatter em `.claude/agents/`, cada um com uma responsabilidade, entrada, saída e regra de handoff; hooks disparam em eventos do ciclo de vida e **garantem** execução (exit code 2 bloqueia), enquanto CLAUDE.md/skill são pedidos que o modelo interpreta.
- **Fato provado:** padrão publicado pela PubNub (pm-spec → architect-review → implementer-tester, humano aprovando handoff) e a distinção primitiva skill/subagent/hook. Fontes: https://www.pubnub.com/blog/best-practices-for-claude-code-sub-agents/ · https://dev.to/remybuilds/claude-code-skills-vs-subagents-vs-hooks-vs-workflows-which-to-use-in-2026-5bcf
- **Aplicação PHM:** 4 subagents enxutos no pacote que já temos (ver desenho abaixo). Regra de ouro herdada da Universidade PHM: **autor ≠ revisor** — quem codifica não aprova o próprio código.

### 4. Verificação que pode falsificar: teste primeiro, property-based e mutation
- **Problema provado:** teste gerado olhando o código espelha o código, bug incluído; cobertura mede o que rodou, não o que foi conferido. Benchmark citado (TestSuiteBench, out/2026): agentes implementam passando 82% dos testes de referência, mas as suítes que eles escrevem pegam só 55,5% dos bugs plantados — "constroem software que não sabem verificar".
- **Antídotos gratuitos:** (a) teste escrito/aprovado **antes** da implementação, a partir da spec; (b) property-based testing (Hypothesis no Python — já estava na pilha do PHM-001/A): declarar a regra que vale para toda entrada e deixar a biblioteca gerar centenas de casos; (c) mutation testing (mutmut/Stryker): plantar bugs pequenos e contar quantos os testes pegam — mede a qualidade dos testes, não do código.
- **Fontes:** https://aprogrammer.eu/ai-engineering/working-with-ai/testing-as-a-guardrail/ · https://dbggr.dev/articles/validating-ai-written-code/ · https://app.skillstechtalk.com/lessons/ag-independent-verification/read
- **Aplicação PHM:** no R11 isso é natural — oráculo independente é cálculo manual, norma e caso conhecido; propriedade é invariante físico (equilíbrio, simetria, monotonicidade). Gate: nenhum módulo entra sem teste-oráculo + pelo menos uma propriedade.

### 5. Eval da fábrica: golden set próprio + gate de CI
- **O que é:** conjunto dourado de tarefas reais do próprio fluxo (não benchmark público), com resultado esperado travado; medir pass@k **e** pass^k (confiabilidade), custo e latência por tarefa; gate no CI que reprova regressão.
- **Fato provado:** benchmarks públicos saturaram/contaminaram — OpenAI parou de reportar SWE-bench Verified em fev/2026 após auditoria achar ≥59,4% de problemas com teste/descrição falhos nos casos auditados; patches "aprovados" divergem do correto em ~29,6% num estudo ICSE 2026. Benchmark público é sinal de mercado, não aceite da PHM.
- **Fontes:** https://menuagentic.com/playbooks/coding-and-computer-use-agents/evaluating-coding-agents · https://dev.co/ai-agent-evaluation-frameworks-acceptance-regression
- **Aplicação PHM:** estender o eval mínimo já testado (triagem, 12/12) para a fábrica: 20–50 casos-smoke das nossas tarefas reais (orçamento, triagem, cálculo R11 fictício), piso de acurácia por tipo e **custo por tarefa correta** — a métrica que a Universidade PHM já adotou.

### 6. Segurança gratuita no pipeline: gitleaks + Semgrep + Dependabot
- **O que é:** três camadas open-source/grátis: gitleaks (MIT) barra segredo antes do commit; Semgrep CE (LGPL) analisa padrão inseguro (OWASP) em cada PR; Dependabot (incluso no GitHub Free) alerta/atualiza dependência vulnerável. GitHub Free: repos privados ilimitados, Actions com cota mensal incluída, Dependabot incluso; CodeQL e secret scanning completos em repo privado são pagos — por isso gitleaks/Semgrep cobrem o buraco de graça.
- **Fontes:** https://craftripple.com/blog/building-a-secure-cicd-pipeline · https://docs.github.com/en/get-started/learning-about-github/githubs-plans · http://codeaudix.com/blog/free-code-security-scanners
- **Aplicação PHM:** quando o repositório PHM nascer (pendência: seleção de repos do GitHub), já nasce com `.pre-commit-config.yaml` (gitleaks) + workflow de CI (testes + Semgrep + eval). Nada disso exige contrato novo.

### 7. Orçamento de tokens como regra da fábrica
- **Fato provado:** Anthropic mediu agente ≈4× tokens de um chat e multi-agente ≈15×; no eval interno deles, multi-agente ganhou +90,2% em pesquisa ampla — mas tarefa acoplada (a maioria do código) não paraleliza bem e paga 15× sem o ganho. Fonte: https://buildwithaitoday.com/wiki/token-multiplier
- **Aplicação PHM:** padrão = **um agente implementador + um revisor** (não enxame). Multi-agente só para varredura ampla e independente (Radar, mineração de cursos). Toda tarefa da fábrica registra custo; teto por tarefa definido na spec.

---

## RESERVA TECNOLÓGICA (guardar, não adotar agora)

- **GitHub Spec Kit CLI instalado** — método adotado já; a ferramenta entra depois de investigação do pacote e autorização, no computador do diretor. https://github.com/github/spec-kit
- **Agentes open-source alternativos** (opencode MIT, goose Apache-2.0 sob Linux Foundation, OpenHands MIT com sandbox Docker, Cline Apache-2.0): são plano B se o Claude Code limitar; hoje duplicariam o já contratado. Aider está dormente (último release fev/2026) — não começar projeto nele. Fontes: https://aiwiki.ai/wiki/best_open_source_coding_agents · https://www.tesrac.dev/reports/best_open_source_agent_coding_harness__deep__fresh/
- **OpenHands / sandbox por sessão** — interessante quando a fábrica rodar tarefa sem supervisão; hoje o humano no loop é o diretor e basta.
- **Mutation testing automatizado em todo PR** — começar manual/amostrado nos módulos críticos do R11; automatizar quando houver CI rodando.
- **GitHub Team/Pro pago** — só se branch protection em repo privado virar necessidade real; hoje processo + hook cobrem.

## DESCARTADO (neste lote)

- **Enxame multi-agente permanente ("fábrica" com dezenas de agentes):** caso publicado de Steve Yegge (Gas Town) desmontado por custo ~US$ 1,5 milhão/ano equivalente em API, caos e fadiga humana; recuou para sistema mínimo. Para a PHM, é o anti-modelo. Fonte: https://ai-digest-1.com/pt/news/steve-yegge-desmonta-fabrica-multiagente-gas-town-26066
- **Código de IA sem revisão/gate:** Veracode 2025 — 45% das amostras com vulnerabilidade OWASP; GitClear — duplicação subiu de 8,3% para 12,3% das linhas alteradas e refatoração caiu de ~25% para <10% (2021→2024); METR RCT 2025 — devs experientes 19% mais lentos com IA acreditando estar 20% mais rápidos. Conclusão: velocidade percebida não é velocidade; sem gate, a fábrica produz retrabalho. Fontes: https://danielng.tech/blog/ai-generated-code-quality/ · https://www.iiterate.de/en/softwareentwicklung/prototyp-zur-produktion/studien-qualitaet-ki-generierter-code/
- **Comprar "fábrica/agência de IA" empacotada de terceiro agora:** duplica Claude Code + skills + subagents que já temos; plugin de terceiro só após investigação, como regra da casa.
- **Benchmark público como critério de compra/aceite:** contaminado/saturado (ver item 5); aceite é golden set PHM.

---

## Desenho mínimo — Fábrica de Software PHM (só o já contratado)

Analogia de obra: spec é o projeto executivo; agente implementador é a equipe de montagem; revisor é a fiscalização; teste-oráculo é o ensaio de laboratório; gate é a vistoria que libera a próxima etapa. Ninguém fiscaliza a própria montagem.

### Papéis
| Papel | Quem | Responsabilidade | Não pode |
|---|---|---|---|
| Diretor | Paulo | Aprova spec, prioridade e aceite final | — |
| Orquestrador / Radar | Mestre (Muse) | Pesquisa, spec rascunho, eval, relatório consolidado, memória | Publicar/enviar sem aprovação |
| Arquiteto | Subagent Claude Code (ou SCC/MEC via pacote) | plan.md, contratos, riscos, ADR curto | Codificar a própria arquitetura sem revisão |
| Implementador | Claude Code (computador do diretor) | Código + testes a partir da spec, tarefa por tarefa | Alterar teste-oráculo para passar; tocar segredo/produção |
| Revisor/Testador | Subagent separado (contexto limpo) | Revisa diff contra spec, roda gates, procura bug | Aprovar código que ele mesmo escreveu |
| Atendimento | NicoChat MCP (já provado) | Triagem e canais; fora da fábrica de código | Receber escrita sem aprovação do diretor |

### Fluxo (uma feature por vez)
1. **Pedido** do diretor (uma frase basta).
2. **spec.md** — o quê, critérios de aceite numerados, casos de borda, teto de custo/tempo, o que está fora. Gate 0: diretor aprova (ou Mestre aprova dentro da autorização permanente, registrando).
3. **plan.md + tasks.md** — como, em passos verificáveis, cada um com seu teste.
4. **Testes-oráculo primeiro** — exemplos calculados à mão/norma + propriedades; travados antes do código.
5. **Implementação** tarefa a tarefa no Claude Code, branch própria, commits pequenos.
6. **Gates automáticos** (hook local hoje; CI quando houver repo): testes + property + lint + gitleaks + Semgrep + eval golden set. Vermelho = não avança.
7. **Revisão independente** — subagent revisor lê spec + diff + resultado dos gates; achado bloqueante volta ao implementador.
8. **Aceite do diretor** com relatório de uma página: o que entrou, evidência de teste, custo da tarefa, riscos restantes.
9. **Registro** — pacote no Drive PHM + memória; lição aprendida vira regra no AGENTS.md/CLAUDE.md ou skill.

### Gates (resumo)
- G0 Spec aprovada · G1 Teste-oráculo travado · G2 Suíte verde (unit + property) · G3 Segurança (segredo/SAST/dependência) · G4 Eval sem regressão e custo dentro do teto · G5 Revisão autor≠revisor · G6 Aceite do diretor.
- Regra de parada: gate vermelho duas vezes na mesma tarefa = parar, reportar causa, não insistir queimando token.

### Estrutura de repositório alvo (quando o GitHub for liberado)
```
phm-fabrica/
  AGENTS.md            # regras para qualquer agente
  CLAUDE.md            # importa AGENTS.md + especificidades Claude
  .claude/agents/      # arquiteto.md, implementador.md, revisor.md
  .claude/skills/      # minerar-cursos, precificar, eval (as nossas)
  specs/NNN-nome/      # spec.md, plan.md, tasks.md
  src/  tests/  evals/golden/   # código, testes-oráculo, golden set
  .pre-commit-config.yaml       # gitleaks + lint
  .github/workflows/ci.yml      # testes + semgrep + eval
```

### Exemplo próprio produzido neste lote (template pronto para uso)
Spec mínima de qualquer tarefa da fábrica — copiar e preencher:
```markdown
# Spec NNN — <nome>
Objetivo (1 frase):
Critérios de aceite: 1) ... 2) ... 3) ...
Fora de escopo:
Casos de borda / entradas inválidas:
Oráculo (como sei a resposta certa sem olhar o código):
Propriedades que sempre valem:
Teto: tempo ___ · custo/token ___ · arquivos que pode tocar: ___
Gate de saída: testes ___ · eval ___ · revisor ___
```
Teste do exemplo: aplicado mentalmente à triagem NicoChat já publicada, todos os campos têm resposta conhecida (critérios, oráculo = roteiro aprovado, teto = 1 msg/24h por contato) — o template descreve retroativamente uma entrega real da PHM sem sobrar campo vazio. Aprovado como padrão v0.

### Custos e limites honestos
- Custo marginal hoje: assinatura Claude já paga + cota Muse gratuita (monitorar ~70%) + GitHub Free. O custo que cresce é token por tarefa mal especificada — spec boa é economia.
- Limite: fábrica não substitui responsável técnico; código de cálculo R11 é análise/cross-check até validação normativa e assinatura do engenheiro.
- Limite: sem repositório liberado, CI/gates rodam locais via hook — funciona, mas a vistoria automática completa espera o GitHub.

## Pendências para o diretor
1. Liberar seleção de repositórios do GitHub (destrava CI + gates automáticos).
2. Aprovar o desenho mínimo acima como padrão da fábrica (papéis + gates) — ou ajustar.
3. Autorizar, quando quiser, investigar/instalar Spec Kit CLI no seu computador (método já adotado sem ele).
4. Primeira tarefa-piloto sugerida: um módulo pequeno e útil (ex.: calculadora de orçamento com oráculo manual) para rodar o fluxo inteiro e medir custo por tarefa correta.

## Consumo
Lote de pesquisa web + síntese; nenhum custo novo contratado. Cota Muse: verificar no próximo ciclo pesado (última medição 23% em 25/12).
