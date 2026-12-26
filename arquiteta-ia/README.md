# Arquiteta IA v0 — apoio preliminar para a Rachel (Fábrica PHM, custo zero)

Pense neste pacote como uma **prancheta com calculadora conferida**: ele ajuda
a organizar o briefing, somar o programa de necessidades, conferir índices
declarados e rascunhar um memorial preliminar. Ele **não projeta, não aprova
e não assina nada** — quem decide e responde tecnicamente (ART/RRT) é a
arquiteta responsável. Conferência aqui é "número informado × limite
informado", nunca consulta à lei nem promessa de aprovação.

## Como rodar (iniciante, qualquer computador com Python 3)
1. Descompacte o zip e entre na pasta `arquiteta-ia-v0`.
2. Prove que está íntegro: `python3 -m arquiteta_ia.selftest`
   → deve terminar "Íntegro — todos os oráculos conferem".
3. Rode os evals fictícios: `python3 testes/evals.py` → "PASSOU no piso".
4. Exemplo rápido (caso fictício):
   `python3 -c "from arquiteta_ia.nucleo import chamar; print(chamar('conferir_indices', {'area_terreno_m2':300,'area_projecao_m2':150,'area_construida_total_m2':240}))"`
   → taxa de ocupação 50%, coeficiente 0,8, com o aviso de limite junto.

## O que tem dentro
- **Briefing guiado** (`perguntas_briefing` → `gerar_ficha`): 8 perguntas
  estruturadas viram ficha; o que falta vira pendência declarada, nunca invenção.
- **Programa de necessidades** (`programa_necessidades`): ambientes e áreas →
  total, área sem circulação e % de circulação.
- **Conferência declarada** (`conferir_indices`): taxa de ocupação, coeficiente
  de aproveitamento e recuos informados × limites informados. Sem limite
  declarado, o resultado diz exatamente isso — nunca "aprovado".
- **Memorial preliminar** (`gerar_memorial`): rascunho a partir da ficha;
  material/sistema/acabamento saem "a definir pela arquiteta responsável".
- **`dado-rachel/`**: separada e **vazia** na v0 (só README). É onde o treino
  futuro com a Rachel vai morar, com dado fornecido por ela — nada inventado.
- **Adaptadores multiplataforma** (mesmo padrão do Agente PHM v1.2):
  Muse (`adaptadores/muse/SKILL.md`), Claude Code
  (`adaptadores/claude-code/CLAUDE.md`), Abacus
  (`adaptadores/abacus/INSTRUCOES-ESPELHO.md`) e API local autenticada
  (`adaptadores/api/servidor.py`, token próprio `ARQUITETA_IA_TOKEN` no
  ambiente; sem token ela recusa subir; só localhost). Plataforma é tomada;
  o núcleo é do produto.

## Oráculos manuais fictícios (conferidos no selftest)
- Programa: sala 20 + quarto 12 + banheiro 4 + circulação 6 = **42 m²**;
  circulação 6/42 = **14,3%**.
- Conferência: terreno 300 m², projeção 150 m² → **taxa 50%**; construída
  240 m² → **coeficiente 0,8**; recuo lateral 1,5 m < mínimo informado 2,0 m
  → **1 divergência declarada**.

## Lacunas da v0 — demonstração, nada como pronto
Sem treino com a Rachel ainda (pasta vazia por desenho) · sem consulta a
legislação/zoneamento real · sem desenho/CAD/BIM (plugin é fase futura do
plano) · sem dado de cliente nem credencial neste pacote · nada contratado,
publicado, enviado ou vendido.


## Módulo elétrico quantitativo v0
Ferramenta `quantitativo_eletrico`: estimativa preliminar declarada (regras simplificadas tipo NBR 5410) de pontos de luz/tomadas, circuitos, metros de fio por bitola, disjuntores e lista de material com orçamento zerado a cotar. Não é projeto elétrico nem ART; queda de tensão, aterramento, DR/DPS e eletrodutos não verificados.
