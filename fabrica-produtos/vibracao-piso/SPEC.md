# SPEC — Verificador de Vibração de Piso PHM v0 (análise/cross-check)

Diretor: Paulo (autorização nível Adm, 25/12/2026). Dados fictícios. pt-BR.

> ⚠️ **AVISO EXPLÍCITO (também na saída do programa):** ferramenta de
> análise/cross-check simplificado. **NÃO substitui projeto, análise dinâmica
> completa nem o responsável técnico.** Não emite laudo nem aprovação de obra.

## Modelo
Frequência natural fundamental de viga biapoiada com massa uniformemente
distribuída (1º modo senoidal):

```
f = (π/2) · sqrt( E·I / (m · L⁴) )     [Hz]
```

Entradas com unidades SI explícitas no nome:
- `E_Pa` — módulo de elasticidade [Pa = N/m²] (aço ≈ 200×10⁹ Pa)
- `I_m4` — momento de inércia da seção [m⁴] (helper: `I_cm4_para_m4`, 1 cm⁴ = 10⁻⁸ m⁴)
- `m_kg_m` — massa por unidade de comprimento [kg/m] (inclui laje/equipamentos
  conforme hipótese de quem usa — o programa não estima massa)
- `L_m` — vão livre [m]
- `uso` — categoria de uso (abaixo)

Limitações do modelo (incerteza declarada): viga isolada biapoiada, sem
continuidade, sem ação composta parcial, sem amortecimento, sem massa de
pessoas, sem modos de laje/placa, apoios ideais. Resultado é triagem:
perto do limite (±15% adotado como faixa de atenção) exige análise dinâmica
de verdade. Frequência sozinha não garante conforto (aceleração importa).

## Limites adotados — NBR 8800:2008, avaliação simplificada (Anexo L)
Fonte verificada em 25/12/2026 via literatura aberta que cita a norma
(SciELO/ABNT NBR 8800:2008; texto da norma não reproduzido aqui):
- Em nenhum caso f < **3 Hz** (piso absoluto).
- Residências/escritórios (caminhada regular): f ≥ **4 Hz**
  → uso `"residencial_escritorio"`.
- Atividade rítmica (academias, salões de dança, ginásios): f ≥ **6 Hz**
  → uso `"ritmica"`.
- Atividade muito repetitiva (ex.: ginástica aeróbica): f ≥ **8 Hz**
  → uso `"ritmica_repetitiva"` (alias `"academia_repetitiva"`).
  É o critério já usado no lote 005 (viga de 7,32 Hz reprovada contra 8 Hz).
- A norma também associa deslocamentos verticais admissíveis (20/9/5 mm);
  v0 NÃO verifica deslocamento — pendência declarada, não escondida.

## Saída
Dict: `f_hz`, `limite_hz`, `uso`, `atende` (bool, triagem), `margem_percentual`
((f/limite − 1)·100), `faixa_atencao` (bool, |margem| ≤ 15%), `aviso` (texto acima).
Entradas ≤ 0, não finitas, booleanas ou uso desconhecido → `ValueError` claro.

## Oráculos (conta manual mostrada)
1. **Caso exato:** E=200×10⁹ Pa; I=2,5×10⁻⁵ m⁴ (2.500 cm⁴) → EI=5,0×10⁶ N·m²;
   m=500 kg/m; L=5 m → L⁴=625; m·L⁴=312.500; EI/(mL⁴)=16; sqrt=4;
   f=(π/2)·4=2π≈**6,283 Hz**. Atende 4 Hz e 6 Hz; NÃO atende 8 Hz.
2. **Caso fictício próximo ao lote 005 (não é reprodução dele — entradas de lá
   desconhecidas aqui):** E=200×10⁹ Pa; I=8×10⁻⁵ m⁴ (8.000 cm⁴) → EI=1,6×10⁷;
   m=305 kg/m; L=7 m → L⁴=2.401; m·L⁴=732.305; razão≈21,849; sqrt≈4,674;
   f≈1,5708·4,674≈**7,34 Hz** → NÃO atende academia repetitiva (8 Hz),
   atende rítmica (6 Hz). Mesmo veredito qualitativo do caso 7,32 Hz do lote 005.
3. Conversões: 8.000 cm⁴ = 8×10⁻⁵ m⁴; 200 GPa = 200×10⁹ Pa.
4. E/I/m/L ≤ 0 ou uso inválido → `ValueError`.

## Fora do escopo v0
Análise modal FEM, aceleração/conforto (ISO 2631/AISC DG11), deslocamento
NBR, laje mista, amortecimento, qualquer assinatura/laudo.

## Gates
G0 spec · G1 oráculos manuais · G2 `rodar_testes.py` verde sem pytest ·
G3 só stdlib · G4 revisão (autocrítica documentada) · G5 aceite do diretor/responsável técnico

## Revisão independente (25/12/2026, REVISAO-INDEPENDENTE-tera.md)
Saída ganha `alertas` (plausibilidade de unidades — ex.: I em cm⁴ sem
converter gera alerta, nunca aprovação silenciosa); cálculo em domínio
log (sem overflow/underflow intermediário); uso normalizado
(acento/caixa/espaço/hífen). Alerta não aprova nem reprova: manda conferir.
