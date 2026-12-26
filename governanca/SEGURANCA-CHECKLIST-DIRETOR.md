# SEGURANÇA — CHECKLIST DO DIRETOR (PHM)

**Data:** 26/12/2026 · **Natureza:** só relato e checklist. **Nada foi trocado, revogado, apagado ou alterado** na elaboração deste documento. Trocas e revogações são atos do diretor, pelos canais oficiais de cada serviço. Nenhum valor de senha/token consta aqui.
**Leitura do Drive feita em 26/12/2026 (somente leitura):** primeiras 100 pastas retornadas (há mais páginas — inventário parcial, declarado), das quais 50 compartilhadas; busca por visibilidade "qualquer pessoa com o link" retornou 10 itens. Contas citadas só pela parte local do e-mail, para não expor endereço completo no GitHub.

## 🔴 Crítico — tratar primeiro

- [ ] **Pasta `projeto final` aberta para qualquer pessoa com o link, com permissão de EDITAR** (`anyone:writer`; dona: conta da Rachel; também editam `estudio.lopo` e `phmartinsengenharia`). Contém PDFs do "apê encontro" (revestimentos, construtivo, marcenaria, itens, marmoraria — também eles com link aberto). **Ação do diretor/Rachel:** restringir o compartilhamento para pessoas nomeadas ou, no mínimo, somente leitura. Quem tiver o link hoje pode alterar/apagar conteúdo.
- [ ] **Senha Asimov exposta em chat em 24/12/2026** (valor não registrado). Tratar como comprometida: **trocar a senha** no canal oficial e usar só o cofre seguro daqui em diante. Verificar se a mesma senha é reusada em outro serviço — se for, trocar lá também.

## 🟠 Alto — revisar compartilhamentos do Drive

Padrão encontrado: compartilhamento amplo com permissão de **editor (writer)**, herdado das pastas-mãe. Editor pode alterar e apagar; leitor (reader) não. Onde a pessoa só precisa ver, rebaixar para leitor.

- [ ] **BIBLIOTECA PHM — CENTRO DE INFORMAÇÕES** e tudo dentro dela (incl. pasta `MESTRE (MUSE) — SISTEMA PHM — 24-12-2026`, R11, SCC-MEC, históricos, acervo de obras, orçamentos de referência): editores `phmpaulo10` (conta do diretor) e `rachellonguearquiteta` (Rachel), herdado. Confirmar se Rachel precisa editar **tudo** ou só pastas dela (ex.: `06 — LOPO e Revit`); se não, restringir por pasta.
- [ ] **Pastas com editor `estudio.lopo`** (conta da LOPO): `DETALHADOR_REV07_SEM_LIBERACAO_2026-12-24`, árvore do Assessor LOPO (`00_GOVERNANCA_E_INDICE`, `01_ORIGINAIS_NAO_ALTERAR` — atenção: originais "não alterar" com editor externo —, entradas/saídas/entregas, `01_LOPO_1.8.0_REFERENCIA` etc.) e pastas de orçamentos/Revit. Confirmar se é o acesso combinado com a LOPO; originais deveriam ser somente leitura.
- [ ] **Pastas de terceiros onde o PHM é editor** (`0. ARQUIVOS PARA IA`, `ASSESSOR LOPO - Memória Institucional`, `Acessor - Gestão & Financeiro`, donas `estudio.lopo`): nada a fazer, só saber que o conteúdo é da LOPO e pode mudar/sumir sem aviso.
- [ ] Completar o inventário além das 100 primeiras pastas (há página seguinte) quando o diretor quiser — leitura somente, custo zero.

## 🟡 Tokens e acessos — trocar/confirmar (genérico, sem valores)

Segundo parecer do Code, há tokens a trocar. Regra: token que já apareceu fora do cofre (chat, arquivo, print) = trocar; token só no cofre/variável de ambiente = manter e rotacionar por rotina.

- [ ] **Tokens apontados pelo parecer do Code:** trocar os indicados, um a um, gerando o novo no serviço oficial, atualizando o cofre/ambiente e revogando o antigo. Não colar token novo em chat.
- [ ] **API do Agente PHM:** token lido **via variável de ambiente** (correto — não vai no código nem no GitHub). Confirmar que nenhum arquivo commitado contém token; se algum dia contiver, trocar o token (apagar do repo não basta).
- [ ] **NicoChat MCP** (conectado ao Muse em 25/12, 175 ferramentas, workspace PHM): confirmar escopo mínimo necessário; se a chave já circulou fora do cofre, regenerar no painel NicoChat e reconectar.
- [ ] **GitHub App `meta-muse-ai`** (conta `phmartinsengenharia-beep`, repo `PHMARTINS-`): confirmar que o App está instalado **só** nos repositórios necessários; acesso de escrita é o que permite commits como os deste pacote.
- [ ] **`coderabbitai` suspenso:** manter suspenso; não reativar nem conceder acesso novo sem decisão expressa — revisão de código segue autor≠revisor dentro do PHM.
- [ ] **Contas conectadas ao Muse** (Drive, GitHub, Gmail, Docs, Sheets, Instagram/Mensagens, Facebook): revisar periodicamente em Configurações → Conectores e desconectar o que não estiver em uso.

## 🟢 Já está certo — manter

- Credenciais só pelo cofre seguro; senha exposta não foi registrada em memória nem neste documento.
- Token da API do Agente PHM via ambiente, fora do código.
- Triagem NicoChat com fluxo mínimo publicado (boas-vindas, orçamento/suporte/humano); nada de dado de cliente em documento de governança.
- Travas permanentes: nada publicar/enviar/contratar/apagar sem ordem expressa.

## Ordem sugerida (30–60 min do diretor)

1. Restringir `projeto final` (🔴) — 2 min.
2. Trocar senha Asimov + checar reuso (🔴).
3. Decidir editores da BIBLIOTECA PHM e dos originais LOPO (🟠).
4. Trocar tokens do parecer do Code e confirmar NicoChat/GitHub App (🟡).
5. Avisar o Mestre o que foi feito — registro sem valores, só "feito em tal data".
