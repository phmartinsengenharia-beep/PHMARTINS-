# PLANO DE GUERRA — R11 A 80% ATÉ O PRIMEIRO DIA ÚTIL DE JANEIRO/2027

**Data do plano:** sábado, 26/12/2026 · **Diretor:** Paulo · **Frente:** A3 do congelamento (R11 canônico + auditoria cruzada) — este plano é o adendo urgente do diretor a essa frente, não frente nova.
**Travas permanentes:** custo zero · nada contratar/comprar, publicar, enviar a cliente/terceiro, apagar ou usar credencial fora do cofre sem ordem expressa · engenharia **preliminar declarada**, assinatura/responsabilidade humanas · autor ≠ revisor em tudo que conta ponto · sem promessa vazia: percentual só com evidência reproduzível.

## 1. Calendário conferido e data adotada

Conferido com `date` em America/Sao_Paulo:

| Data | Dia |
|---|---|
| 26/12/2026 | sábado (hoje) |
| 27/12/2026 | domingo |
| 28/12/2026 | segunda |
| 29/12/2026 | terça |
| 30/12/2026 | quarta |
| 31/12/2026 | quinta |
| 01/01/2027 | **sexta — feriado (Confraternização Universal)** |
| 02/01/2027 | sábado |
| 03/01/2027 | domingo |
| **04/01/2027** | **segunda — PRIMEIRO DIA ÚTIL DE JANEIRO/2027 (data adotada)** |

**Regra adotada:** o R11 tem de estar **pronto na abertura de segunda 04/01/2027**. Na prática: congelamento técnico na noite de domingo 03/01, apresentação/aceite na manhã de 04/01. Não se conta 01/01 como dia de entrega nem se empurra trabalho para a manhã de 04/01.
Janela real: **9 dias corridos (26/12–03/01)**, dos quais 28–31/12 são dias úteis de calendário (recesso de fim de ano para pessoas — o plano assume agentes produzindo e o diretor só em decisões pontuais listadas; se o diretor estiver indisponível 28–31, vale o Plano B da §7).

## 2. Ponto de partida (fato × relato — não inflar)

- Linhagens fragmentadas **ENG01–03 / DESENV01–03 / REV06**; ninguém declarou ainda qual é o canônico. **Este é o risco nº 1.**
- Relatado pelo lado GPT/DOT (existência/tamanho/hora verificados no Drive; **números de teste são declarados, não reproduzidos pelo Mestre**): viga mista 69/69 declarados; solver3d corrigido (v/Iz, w/Iy, kNm↔Nmm); auditoria achou **parâmetro k ignorado no código** (AUD-ENG-01, impeditivo paramétrico); P-Delta/dinâmica 168/168 declarados; orquestração ENG+DESENV com contrato de 8 testes **sem integração física**; REV06 **sem liberação**, parecer CONFORME COM RESSALVAS, 3 defeitos menores novos; **P05 impeditivo**: âncora antirrollback não obrigatória — pendente de decisão do diretor; candidatas ENG03 (58/58 declarados, corrigindo AUD-ENG-01/02) e DESENV03 **pendentes de revisão independente**.
- **M700 sem fonte** — fora do plano até aparecer fonte.
- Academia steel deck opção B: otimização preliminar (W200x22,2 genérico, 14.832 kg = 22,21 kg/m², f1=9,56 Hz em malha genérica declarada); **vão real pendente** e o perfil genérico **não consta no catálogo lido** (REG-012; W200x22,5 difere). Quantitativo atual é preliminar e precisa revalidação com perfil real.
- Detalhador: 3 defeitos REV06 conhecidos, travas de fabricação declaradas.
- Claude Code produzindo R11+Detalhador local na máquina do diretor (produção local; o que não voltar por GitHub/Drive não existe para o plano).
- Congelamento vigente: A3 é a frente ativa; todo o resto congelado (§6).

**Tradução honesta:** há peças boas e auditadas em separado; **não há ainda um programa único** que receba uma entrada, analise, verifique, quantifique e entregue saída. Os 80% são, essencialmente, **integração + prova**, não física nova.

## 3. Definição operacional de 80% (mensurável)

### 3.1 O que 80% significa — uma frase

> Um **programa único** do R11 canônico executa ponta a ponta **entrada → análise → verificação → quantitativo → saída** sobre o caso Academia (real ou, no teto declarado, fictício), com **suíte conjunta verde**, **zero defeito crítico aberto nos caminhos críticos** e **revisão independente autor≠revisor registrada** — tudo preliminar declarado, sem liberação para fabricação/obra.

### 3.2 Placar (100 pontos; 80 = meta; ponto só com evidência)

| # | Bloco | Pts | Evidência que ganha o ponto |
|---|---|---|---|
| 1 | **Canônico único declarado** | 10 | Documento curto nomeando a linhagem canônica (arquivos+hashes), demais linhagens marcadas reserva/quarentena; M700 fora por falta de fonte |
| 2 | **Entrada única validada** | 10 | Um formato de entrada (schema) com validação que rejeita entrada inválida com erro claro; unidades declaradas; nenhum parâmetro aceito e ignorado (regressão do k) |
| 3 | **Integração física análise** | 20 | Solver3d + viga mista rodando **no mesmo programa**, trocando esforço/rigidez de verdade (não orquestração de fachada): mudar a viga muda o pórtico e vice-versa, demonstrado em teste |
| 4 | **Verificação** | 15 | P-Delta e dinâmica/vibração de piso executando sobre o resultado da análise integrada, com limites declarados e reprovação possível (teste que falha quando deve falhar) |
| 5 | **Quantitativo + saída** | 10 | Lista preliminar de perfis/pesos gerada do modelo analisado (perfil de catálogo lido, não genérico) + relatório de saída com premissas, simplificações e carimbo "preliminar — sem liberação" |
| 6 | **Suíte conjunta** | 15 | Um comando roda tudo: testes das peças (69/168/58 declarados **reproduzidos**, não citados) + testes de integração + oráculos independentes; resultado registrado com data/hash |
| 7 | **Caso Academia** | 10 | 5 pts: caso executado ponta a ponta e conferido à mão em pelo menos 1 vão/viga (oráculo humano); +5 pts **só com dado real** do diretor (§7) |
| 8 | **Defeitos críticos zerados + auditoria** | 10 | Zero defeito crítico/impeditivo aberto nos caminhos críticos (k, integração, quantitativo); revisão independente registrada de cada candidata que entrou; defeitos restantes listados com severidade |

### 3.3 Portões eliminatórios (sem eles, não é 80% nem com 80 pontos)

1. Programa único roda ponta a ponta sem intervenção manual no meio.
2. Nenhum parâmetro aceito-e-ignorado; nenhum resultado silenciosamente errado conhecido.
3. Autor ≠ revisor em cada bloco que ganhou ponto.
4. Saída carimbada preliminar, sem liberação de fabricação/obra, sem assinatura do agente.
5. Tudo reproduzível a partir do repositório/Drive (hash/commit citados) — "rodou na minha máquina" não conta.

### 3.4 O que entra / o que NÃO entra nos 80%

**Entra:** uma tipologia só (piso steel deck com vigas mistas, malha regular tipo Academia); perfis de catálogo efetivamente lido; cargas declaradas pelo diretor ou premissa escrita; análise 3D + viga mista + P-Delta + vibração; quantitativo preliminar; relatório.

**Não entra (é os outros 20% ou além):** fundações; ligações/detalhamento de fabricação; desenho/DWG/BIM/Revit; laje especial S3; M700; otimização global automática; conformidade normativa completa alegada (NBR 8800/6118 integrais — verificação é preliminar com simplificações declaradas); interface bonita; uso por terceiro/cliente; qualquer liberação para obra.

## 4. Caminho crítico dia a dia (26/12 → 04/01)

Donos: **Mestre** (integração, suíte, auditoria cruzada do lado GPT), **GPT/SCC-MEC** (física ENG/DESENV, revisão do lado Mestre), **Code** (Claude Code local: produção pesada R11/Detalhador, devolvendo por GitHub/Drive), **Paulo** (decisões e dado real — só os itens marcados).

| Dia | Marco verificável (fim do dia) | Dono | Depende de |
|---|---|---|---|
| **Sáb 26/12** | Este plano entregue (Drive+GitHub); inventário das linhagens com hashes fechado; **proposta de canônico** escrita (qual ENG/DESENV/REV entra, o que é reserva) | Mestre | — |
| **Dom 27/12** | Canônico **declarado** (bloco 1); candidatas ENG03/DESENV03 em revisão independente cruzada iniciada; regressão do parâmetro k escrita (variar k tem de mudar o resultado) | Mestre revisa GPT; GPT revisa Mestre; Code entrega o que tem local | Inventário de 26/12 |
| **Seg 28/12** | Revisões independentes registradas; defeitos críticos triados (corrige × quarentena com trava); **Paulo: decisão P05** (autoridade/fonte âncora) e **dado real Academia** (§7) — ou silêncio vira Plano B em 29/12 | Mestre+GPT; **Paulo (2 decisões)** | Revisão de 27/12 |
| **Ter 29/12** | **GO/NO-GO 1:** integração física solver3d↔viga mista demonstrada em teste (bloco 3 parcial) **ou** corte de escopo da §8. Entrada única com schema+validação pronta (bloco 2). **12h: trava do dado real** — depois disso, caso Academia fecha com o que houver | Mestre+Code | Canônico + candidatas aprovadas |
| **Qua 30/12** | Ponta a ponta v1: entrada→análise→verificação (P-Delta+vibração)→quantitativo→relatório rodando num comando, ainda que com defeitos menores listados (blocos 3–5) | Mestre+Code; GPT audita física | Integração de 29/12 |
| **Qui 31/12** | **GO/NO-GO 2:** suíte conjunta verde ou lista fechada do que falta com dono; caso Academia executado + conferência manual de 1 vão (bloco 7); perfil real de catálogo substituindo o genérico | Mestre; Paulo confere o vão se dado real | Ponta a ponta de 30/12 |
| **Sex 01/01** | Feriado: **sem marco novo**. Só correção de defeito crítico se aparecer; ninguém promete entrega neste dia | — | — |
| **Sáb 02/01** | Auditoria final autor≠revisor sobre o pacote inteiro; defeitos críticos zerados ou declaração honesta de não-fechamento (§8); placar preenchido com evidências | GPT audita Mestre/Code; Mestre audita GPT | Suíte de 31/12 |
| **Dom 03/01** | **Congelamento técnico à noite:** tag/commit final, pacote no Drive+GitHub, relatório de saída do caso Academia, declaração de percentual com placar | Mestre | Auditoria de 02/01 |
| **Seg 04/01** | **Apresentação ao diretor na abertura do dia**; aceite ou ressalvas registradas; fila dos 20% restantes priorizada | Paulo decide; Mestre apresenta | Congelamento de 03/01 |

**Regra de fluxo:** cada dia fecha com artefato (commit/hash/relatório), não com relato. Marco que escorrega 1 dia consome o colchão de 01–02/01; escorregar 2 dias dispara corte de escopo (§8), não hora extra invisível.

## 5. Divisão autor × revisor (inegociável)

- Quem escreveu não revisa: Mestre revisa ENG03/DESENV03/AUD do GPT; GPT revisa integração/suíte do Mestre; Code produz local e **quem revisa é Mestre ou GPT**, nunca o próprio Code.
- Revisão = reproduzir teste + ler o caminho crítico, não "parece bom". Divergência vira defeito registrado com severidade.
- Os 3 defeitos REV06/Detalhador: só entram no caminho se afetarem quantitativo/saída do R11; senão, quarentena com trava de fabricação mantida e registro — não travam os 80%, e não são escondidos.

## 6. O que cortar sem dó (fora do caminho até 04/01)

Tudo que o congelamento já congelou, **sem exceção por empolgação**:

- **Frentes:** Agente PHM (sem ferramenta nova), Arquiteta IA/Rachel, Escritório LOPO+PHM, oferta/kit comercial/LinkedIn, Radar (sem lote novo), Universidade PHM/Asimov, Office PHM, site Grupo PHM (só manter no ar), triagem NicoChat (só manter no ar).
- **Dentro do R11:** S3 (reserva), M700 (sem fonte), Detalhador além da quarentena dos 3 defeitos, REV06 além do que alimenta o canônico, otimização nova, tipologia nova, interface, DWG/BIM, qualquer "já que estamos aqui".
- **Processo:** reunião/documento que não destrave marco do dia; reescrever peça que já passa; perseguir os 20% antes de fechar os 80%.

Corte não é descarte: estado preservado, ponto de retomada documentado, reabertura só pela regra do congelamento (ordem do diretor + critério + entra-uma-sai-uma).

## 7. Academia: validação com dado real × Plano B

### 7.1 Dado real que o diretor entrega (checklist mínimo — foto/croqui serve)

1. Vão real e malha (distâncias entre eixos/pilares) do piso da Academia.
2. Pé-direito e apoios (viga apoiada onde, engaste presumido?).
3. Uso e carga: equipamentos/pessoas por m² ou carga adotada; há carga concentrada relevante?
4. Steel deck: tipo/espessura se já definido; espessura total da laje.
5. Perfis disponíveis/preferidos do fornecedor (para sair do W200x22,2 genérico que não consta no catálogo lido).
6. Qualquer limite do cliente: altura máxima de viga, vibração percebida, prazo de obra.

**Prazo:** ideal 28/12, **trava 29/12 às 12h**. Dado que chegar depois só entra se for troca de parâmetro dentro da malha já montada; mudança de malha depois da trava vai para os 20% (pós-04/01), sem reabrir o plano.

### 7.2 Com dado real

Caso Academia roda com o dado, conferência manual de 1 vão com o diretor (oráculo humano), quantitativo revalidado com perfil real, divergências declaradas no relatório. Bloco 7 = 10/10 possíveis. Continua preliminar: validar o caso **não** libera fabricação nem substitui projeto/assinatura.

### 7.3 Plano B completo — sem dado real

- Caso Academia vira **caso fictício declarado**: malha genérica da opção B, premissas escritas na entrada e no relatório, carimbo "CASO FICTÍCIO — NÃO É A ACADEMIA REAL".
- **Teto de declaração:** no máximo **"80% de integração preliminar, caso fictício"** — mesmo que a suíte passe inteira. Bloco 7 trava em 5/10 e **validação real = 0, pendente**, dito com essas palavras em toda apresentação.
- O programa fica pronto para receber o dado real como troca de entrada (é justamente o teste do schema); quando o dado vier, reroda-se o caso e só então se fala em validação.
- Proibido no Plano B: apresentar kg/m², f1 ou perfil do caso fictício como se fossem da Academia; usar o número em proposta/cliente; chamar de "validado".

## 8. Riscos, gatilhos de Plano B e critério de parada honesto

| Risco | Gatilho objetivo | Resposta já decidida |
|---|---|---|
| Integração física não fecha (orquestração de fachada persiste) | 29/12 sem teste solver↔viga demonstrado | Cortar P-Delta/dinâmica para módulo de verificação acoplado simples e declarado; proteger ponta a ponta + suíte. Se nem isso, §8.1 |
| Candidata ENG03/DESENV03 reprovada na revisão | Defeito crítico confirmado 27–28/12 | Volta à última versão aprovada + correção mínima; escopo de física congela no que já passou |
| Dado real Academia não vem | 29/12 12h sem checklist | Plano B §7.3 automático, sem nova reunião |
| P05 sem decisão do diretor | 28/12 sem âncora designada | Âncora manual provisória (manifesto de hashes em GitHub+Drive) declarada **não homologada**; não trava cálculo/integração, trava homologação/liberação — e isso fica escrito |
| Code local não devolve pelo GitHub/Drive | Marco do dia sem commit/arquivo | O que não voltou não conta; Mestre assume o marco com o que existe ou corta escopo |
| Diretor indisponível 28–31/12 | Sem as 2 decisões de 28/12 | Plano B Academia + P05 provisório; apresentação de 04/01 vira decisão |
| Limite de uso/cota dos agentes | Ciclo interrompido | Retomar do último artefato commitado (por isso marco diário é artefato, não conversa) |
| Defeito crítico novo na auditoria final | 02/01 com crítico aberto | Não se declara 80%: §8.1 |

### 8.1 Critério de parada honesto — se os 80% não fecharem

Declara-se, na manhã de 04/01, **com o placar preenchido**:

> "R11 em **X%** pelo placar deste plano (não 80%). Portões que falharam: [lista]. Defeitos críticos abertos: [lista com severidade]. O que roda ponta a ponta hoje: [evidência]. O que falta, com dono e estimativa só depois de inspecionar: [lista]. Nada liberado para fabricação/obra."

Regras: X é o número do placar, sem arredondar para cima; portão eliminatório falho derruba a declaração de 80% mesmo com pontos; nova data só se promete depois de diagnosticar o que faltou — nunca na mesma frase do fracasso. Parar e declarar é sucesso de governança; fingir 80% é o único fracasso proibido.

## 9. O que o diretor recebe em 04/01 (manhã)

1. Programa único do R11 canônico (commit/tag citados) rodando o caso Academia na frente dele.
2. Relatório de saída preliminar do caso (real ou fictício carimbado) + quantitativo com perfil real.
3. Placar dos 80% preenchido com evidências e a declaração honesta do percentual.
4. Lista dos 20% restantes priorizada (inclui P05, defeitos menores, validação real se pendente) para o diretor ordenar a próxima frente.

---
*Engenharia preliminar declarada; assinatura e responsabilidade humanas (diretor). Custo zero; nada contratado, publicado, enviado ou apagado na execução deste plano.*
