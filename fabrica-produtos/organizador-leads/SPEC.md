# SPEC — Organizador de Leads PHM v0 (triagem determinística)

Diretor: Paulo (autorização nível Adm, 25/12/2026). Dados fictícios. pt-BR.
Espírito do eval mínimo (`~/workspace/your_files/phm-eval-minimo/eval_triagem.py`):
grader por código, acurácia por fatia, piso travado antes de medir.
Diferenças: categoria `sem_info` (nome do pedido; no eval era `unknown`),
golden set maior, motivos auditáveis por classificação.

## Problema
Classificar a primeira mensagem fictícia de um lead em UMA categoria,
com regras determinísticas pt-BR (sem IA externa, sem rede):
- `orcamento` — quer preço/proposta/contratar serviço novo
- `suporte` — problema, dúvida técnica, reclamação, pós-obra
- `humano` — pede explicitamente falar com pessoa/responsável/engenheiro
- `sem_info` — saudação/emoji/vazio/genérico: NÃO chutar intenção

## Regras travadas
1. Normalização: minúsculas + remoção de acentos (orçamento=orcamento).
2. Pedido explícito de humano vence as demais ("falar com o engenheiro
   sobre o orçamento" → `humano`): quem pediu pessoa não quer robô.
3. Negação explícita de orçamento ("não é orçamento, é dúvida") → não é
   `orcamento`; cai para a outra intenção presente ou `sem_info`.
4. Fora isso, pontuação por sinais (termos/frases) de orçamento × suporte;
   maior pontuação vence; empate com termo explícito de orçamento → `orcamento`
   (herdado do caso difícil do eval: "Orçamento e também quero reclamar do prazo").
5. Sem nenhum sinal → `sem_info`. Nunca inventar intenção.
6. `classificar_detalhado` devolve categoria + motivos (termos casados) +
   pontuações, para auditoria. `classificar` devolve só a categoria.
7. Entrada não-texto → `TypeError`; texto vazio → `sem_info`.

## Golden set e pisos (travados ANTES de rodar)
- ≥ 20 casos fictícios em `golden.py`, fatias: `tipico`, `dificil`, `sem_info`.
- Piso: **≥ 90% geral** e **100% na fatia sem_info** (mesmo piso do eval v0).
- Resultado real reportado em `rodar_testes.py` (acertos/total e falhas listadas);
  se abaixo do piso, o teste FALHA — não se ajusta o piso para passar.

## Fora do escopo v0
IA/LLM, WhatsApp real, envio de resposta, CRM, dados reais de clientes.
v0 só classifica; quem responde é o diretor (ou fluxo futuro aprovado).

## Gates
G0 spec · G1 golden+piso travados · G2 `rodar_testes.py` verde sem pytest ·
G3 só stdlib · G4 revisão (autocrítica documentada) · G5 aceite do diretor

## Revisão independente (25/12/2026, REVISAO-INDEPENDENTE-tera.md)
Negação de humano ("não me liga", "não quero falar com uma pessoa")
cancela só o termo negado; negação de contratar zera orçamento;
negação de suporte zera suporte. Vocabulário geral ampliado
(suporte/reparo/quebrado/goteira; fazem/trabalham com/instalar).
Golden congelado intacto: 28/28.
