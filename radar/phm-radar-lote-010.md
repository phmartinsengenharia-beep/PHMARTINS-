# Radar Permanente PHM — Lote 010 (25/12/2026)
Diretriz: não ficar pra trás nem obsoleto; burburinho -> investigar, testar pequeno, aprimorar o nosso.
Método: pesquisar -> selecionar -> verificar -> deduplicar vs lotes 001-009 -> classificar.
Nada instalado/contratado/publicado. Custo novo R$ 0.

## APLICAÇÃO IMEDIATA
1. **Memória portátil virou padrão de mercado** — Prefy portable-agent-memory (MIT, 16/12/2026):
   AGENTS.md + MEMORY.md <=200 linhas + memory/<tema>.md com `until:` (validade) + HANDOFF.md
   <1.500 tokens + linter offline que flagra memória vencida, inchaço e credencial vazada.
   Athena-Public e MarkdownLLM vão na mesma direção: "own the state, rent the intelligence".
   É exatamente a arquitetura PHM — validação externa do nosso caminho.
   Aplicação: adotar `until:` e HANDOFF curto nos DOTs; exemplo próprio testado neste lote
   (linter mínimo nosso, 3/3: validade, credencial, tamanho).
2. **MCP dezembro/2026: segurança e aprovação exata** — servidores de referência v2.7-v2.9
   corrigiram 35 advisories (5 críticos); SDK Python 2.4 traz OAuth embutido e Skills
   provisórias; OpenAI Agents JS bloqueia argumento alterado depois da aprovação humana.
   Aplicação: nosso MCP/API já exige token e aprovação; registrar regra "aprovação vale
   para o argumento exato" e não construir sobre Skills provisórias sem camada fina própria.
3. **WhatsApp: IA genérica proibida na API, Brasil exceção temporária** — Meta baniu
   assistentes de propósito geral na WhatsApp Business API em 14/12/2026 na maioria dos
   países; Brasil/UE/Turquia fora por regulação, sem compromisso de manter. Atendimento
   especializado da própria empresa continua permitido. Mensagens de serviço pagas desde
   01/10/2026 (1.000 grátis/mês/número); marketing na Cloud API termina 13/10/2027.
   Aplicação: triagem PHM é especializada (orçamento/suporte/humano) — manter escopo
   declarado, canal reserva (site/Instagram/e-mail) e nunca depender só do WhatsApp.
4. **CAD/BIM por MCP amadureceu e oficializou** — 2026: servidores oficiais McNeel (Rhino),
   Trimble (SketchUp), Autodesk (Revit 2027 com MCP embutido); comunidade forte em
   freecad-mcp (MIT, ~3,8k stars), Blender MCP, Bonsai-MCP e IfcMCP oficial do IfcOpenShell
   (LGPL, consulta/edição IFC em memória). Padrão: plugin no app + porta local + MCP.
   Aplicação Arquiteta IA da Rachel: começar FreeCAD/Bonsai (aberto), leitura primeiro,
   cópia do projeto, humana aprova — plugin próprio depois, sobre o mesmo padrão.

## RESERVA TECNOLÓGICA
- **Interoperable Context** (OpenAI/Notion/Microsoft/NVIDIA, 07/12/2026): carta por contexto
  portátil entre agentes; sem spec nem prazo, memória pode ficar privada. Direção certa,
  nada pra implementar hoje além do que já fazemos.
- **Hermes Agent v1.0** (Nous, 08/12/2026): runtime aberto, memória snapshot com teto de
  caracteres + SQLite FTS5, skills auto-escritas, 18+ provedores. Estudar o teto de
  memória e o FTS5 local; não trocar nosso núcleo por ele.
- **Cálculo estrutural open-source novo**: Open CalcSheet Studio (LGPL, cálculo em texto
  com unidades e relatório, inspirado no Calcpad); PyNiteFEA 3.3.0 (12/12/2026, pushover
  validado contra McGuire); StructureCraft (Rust, BIM+análise+MCP, v0.1, não usar em
  projeto real); SAEngine (AGPL, plataforma completa feita dirigindo agente de IA).
  Reserva: cross-check futuro; nenhum substitui oráculo nem norma BR.
- **Remnic** (MIT): memória markdown local-first, um acervo pra todos os agentes via MCP.
  Reserva se a caixa postal precisar de busca melhor.

## DESCARTADO
- BIM StressSim 3D: norma coreana KDS 41, sem NBR; hype de app, fora.
- Qualquer MCP de CAD com execução de código sem salvaguarda em projeto real: só cópia
  e leitura primeiro, conforme os próprios catálogos alertam.
- Construir produto sobre Skills/extensões provisórias do MCP sem camada própria.

## Pendências
- Diretor: aprovar adoção `until:`/HANDOFF nos DOTs e escopo declarado da triagem.
- Investigar freecad-mcp e IfcMCP (licença, código, rede) antes de qualquer instalação.
- Acompanhar exceção Brasil do WhatsApp e spec MCP 2027-03-30 (freeze 15/01/2027).

Fontes: aiagentsinfo.com (MCP dez/2026), github.com/Prefy-ai/portable-agent-memory,
github.com/JanoshMoshiri/MarkdownLLM, awesome-aeco.org/tags/mcp, arch-control.ifnotfor.com,
pypi.org/project/PyNiteFEA/3.3.0, github.com/OpenAEC-Foundation/Open-CalcSheet-Studio,
sendseven.com/pt/blog/novidades-whatsapp-business-meta-mudancas.
