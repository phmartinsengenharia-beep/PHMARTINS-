# Retorno financeiro PHM 001 — laje Academia conferida + pré-ART atacadas (25/12/2026)

Verificação preliminar/cross-check. Nada é laudo, ART ou projeto aprovado.
Zero alteração em motores R09/R10/R11. Custo novo R$ 0.

## 1. Números da laje S3 REV06 — conferidos no Drive, não só relato
Fontes lidas: `PHM_GRELHA_S3_EVIDENCIAS_GEMINI_REV07.zip` (relatorio_s3_REV07
.csv/.json + log) e `PHM_GRELHA_S3_GEMINI_V3_CANDIDATA_AUD.zip` (log v3,
config, NOTA_ASSESSOR). Código de terceiros NÃO executado.

Aritmética que FECHA (recalculada):
- Área 21,90×30,50 = 667,95 m² ✓
- Perfis laje líquidos 7.461,00 + 5.483,76 = 12.944,76 kg ✓
- ×1,05 perda = 13.592,0 kg; ×1,08 acessórios = 14.679,36 kg compra ✓
- Taxa laje 14.679,36/667,95 = 21,98 kg/m² ✓
- Pilares 24×22,5 kg/m×3,0 m = 1.620 kg; ×1,134 = 1.837,08 kg ✓
- Total obra 16.516,44 kg; taxa 24,73 kg/m² ✓
- Reações: (g+q)=(5,492+8,0)×667,95 = 9.011,98 kN = soma relatada 9.012,0 ✓;
  ELU ×1,4 = 12.616,77 kN ✓ (equilíbrio global do log v3)
- Flecha máx 11,37 mm vs L/350=20,86 mm (L=7,30 m) → utilização 0,545 ✓
- Frequência modo 1 = 6,94 Hz < meta 8,0 Hz → ALERTA_PISO_FLUTUANTE ✓
  (utilização de frequência 8/6,94 = 1,153)
- Pilha vertical 297/300 mm, folga 3 mm ✓ (geometria, não pé-direito livre)

NÃO verificado (sem fonte no Drive localizado): economia R$ 43.933,53
(−18,7% vs REV04) e custos R$ 519.470,77 / R$ 477.567,96 da vistoria —
busca fullText por esses valores não retornou documento. Ficam como relato.
Implicação aritmética do relato: R$ 31,45/kg e R$ 28,91/kg sobre 16.516 kg.

ALERTA GRAVE do log v3 (não estava na vistoria): barras Y em W200x22,5 com
utilização ELU de flexão positiva até **115,02%** (EY_089) e 28 barras W
acima de 80% (limite declarado na config). A NOTA_ASSESSOR confirma e lista
não verificados: resistência negativa, nervuras, cortante/torção, ligação,
punção, fases, vento, P-Delta e conforto. Ou seja: "fechamento" é de
quantitativo/geometria/flecha — a flexão Y ainda reprova no próprio modelo.
Pré-ART real inclui resolver isso (bitola Y ou redistribuição), além das
3 pendências citadas.

## 2. Piso flutuante/vibração academia v1 — `piso_flutuante_academia.py`
Frequência + aceleração de triagem (critério declarado a_lim=0,50 m/s²,
não normativo). Caso fictício calibrado na ordem da S3 (f1=6,94 Hz,
excitação rítmica 7,0 Hz, F_h=1.471 N, M*=25.000 kg, ζ=3%):
- Sem flutuante: D=15,88; a=0,935 m/s² (9,5%g); utilização 1,869 REPROVA.
- Manta acústica comum (k'=10 MN/m³, m=100 kg/m²): f0=50,33 Hz, T=1,02 —
  NÃO isola vibração de 7 Hz; utilização 1,906. Manta é ruído de impacto,
  não solução estrutural de academia.
- Sistema massa-mola projetado f0=3,5 Hz: T=0,356; a=0,332 m/s²;
  utilização 0,665 passa a triagem — mas flecha estática da camada
  20,3 mm: apoios resilientes projetados, não manta de obra.
- Honestidade: f0=f_exc amplifica T≈5,1. Testes com oráculo manual OK.

## 3. P-Delta/vento pórtico v1 — `pdelta_vento_portico.py`
Theta/B2 de pavimento ligando H (vento) e Delta lateral (pórtico):
- Galpão fictício (P=240 kN, H=30 kN, Δ=42,3 mm, h=6 m): θ=0,0564,
  B2=1,060, classe pequena; M 339,6→359,9 kN·m. Drift 42,3 mm vs H/300
  declarado = utilização 2,115 (rigidez de serviço governa, não P-Delta).
- Sensibilidade: mesmo pórtico com P=2.000 kN (carga tipo academia):
  θ=0,470, B2=1,887, classe alta — MEF 2ª ordem + enrijecer.
- θ≥1 recusa. Oráculos manuais OK. Triagem não substitui MEF/norma.

## 4. Candidata canônica R11 — proposta (decisão do diretor)
Inventário localizado no Drive (nome/data; conteúdo não auditado aqui):
| Linhagem | Evidência no Drive | Estado aparente |
|---|---|---|
| V13 motor | r11_motor_v13.py (07–08/12) + Arquitetura V13 REV00 (22/12) | congelado, referência histórica |
| L0–L5 | pastas L02–L09 (28/11) | antigo, sem pacote recente |
| M05 | R11_M05_CARGAS_DISTRIBUIDAS (21/11) | módulo isolado antigo |
| OBS08 | pacote auditoria REV00 (11/12) | integração pontual |
| Integrada REV01 | R11_INTEGRACAO_CORRETIVO_INTEGRADO_REV01 (11/12) | corretivo, não motor |
| OTM T001 | REV00/REV01 + auditoria REV02 (12/12) | otimização auditada, antiga |
| S3 grelha v3 | candidata auditada documentalmente (22/12) | caso Academia, flexão Y 115% |
| Diretriz geral | PHM_COM005_DIRETRIZ_GERAL_R11 25/12 REV00+errata | governança mais recente |

Critérios: (a) evidência executável com oráculo, (b) auditoria independente,
(c) recência, (d) não depender de contêiner de IA, (e) servir ao retorno
(Academia) sem reescrever motor.
Recomendação única: **canônica = S3 grelha v3 como candidata de cálculo da
Academia** (única com log, equilíbrio fechado, config e nota de auditoria),
sob a Diretriz Geral 25/12, com V13 congelado como referência e as demais
linhagens arquivadas como histórico — nada apagado. Condição de promoção:
corrigir flexão Y >100%, fortalecer critérios da NOTA_ASSESSOR e rodar
P-Delta/vento/conforto. Decisão e congelamento são do diretor.

## 5. Agente PHM v1.2
24 ferramentas (22 + piso_flutuante_academia + pdelta_vento_portico),
selftest íntegro reexecutado, zip no Drive PHM.

## Lacunas
Economia/custos REV04 sem fonte; flexão Y 115% por resolver; borda/pé-direito
livre não conferível sem arquitetura; conforto normativo, MEF 2ª ordem,
ligações/punção/fases e ART seguem fora desta triagem.
