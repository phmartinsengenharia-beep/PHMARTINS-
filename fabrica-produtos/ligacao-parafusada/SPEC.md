# SPEC — Ligação Parafusada v0 (cisalhamento + esmagamento)

Frente de Engenharia PHM · diretor Paulo · 25/12/2026 · dados fictícios · pt-BR

> ⚠️ **Análise preliminar/cross-check, conferir com responsável técnico.**
> Não é laudo, projeto aprovado nem responsabilidade técnica.

## Modelo simplificado DECLARADO (não é transcrição da NBR 8800)
Por parafuso, duas resistências de cálculo e vale a menor:
```
A = π·d²/4                                  [área bruta do fuste, mm²]
F_Rd,cis = planos × 0,40·fu,parafuso·A / γ  [cisalhamento]
F_Rd,esm = 2,4·d·t·fu,chapa / γ             [esmagamento da chapa crítica]
n = teto(Vd / min(F_Rd,cis, F_Rd,esm))      [nº de parafusos]
```
- Coeficientes 0,40 e 2,4 e γ=1,35 são **hipóteses simplificadas declaradas**
  desta v0 (ordem de grandeza das formulações usuais), não valores normativos
  auditados. Quem usa declara fu do parafuso, fu da chapa, t, planos e γ.
- Área bruta ⇒ hipótese **rosca fora do plano de corte** (se a rosca estiver
  no plano, a área resistente é menor — fora do escopo, conferir).
- Distribuição uniforme entre parafusos: cisalhamento puro, **sem
  excentricidade/momento** no grupo, sem tração combinada.
- **Fora**: rasgamento (tear-out) e distâncias de borda/espaçamentos,
  ruptura em bloco, seção líquida da chapa/perfil, deslizamento e
  protensão (ligação por atrito), fadiga, efeito alavanca (prying),
  solda, cantoneira de ligação e sua flexão. Número de parafusos daqui é
  **piso de triagem**, não detalhamento de ligação.

## Oráculo manual (exemplo principal fictício — conferido ao dígito)
Parafuso d=19 mm (≈3/4"), fu,parafuso=825 MPa (hipótese tipo A325),
chapa t=9,5 mm, fu,chapa=400 MPa, 1 plano de cisalhamento, γ=1,35,
esforço de cálculo fictício Vd=250 kN.

1. A = π×19²/4 = π×90,25 = **283,5 mm²**.
2. Cisalhamento: 0,40×825 = 330 MPa; 330×283,5 = 93.564 N = 93,6 kN;
   /1,35 = **69,3 kN/parafuso**.
3. Esmagamento: 2,4×19×9,5×400 = 173.280 N = 173,3 kN;
   /1,35 = **128,4 kN/parafuso**.
4. Governa o **cisalhamento** (69,3 < 128,4 kN).
5. n = teto(250/69,3) = teto(3,61) = **4 parafusos**;
   capacidade do grupo = 4×69,3 = **277,2 kN**;
   utilização = 250/277,2 = **0,902**.

Oráculo 2 (cisalhamento duplo, mesmos dados, 2 planos):
F_cis = 2×69,3 = 138,6 kN > F_esm = 128,4 kN → passa a governar o
**esmagamento** (a chapa vira o elo fraco). Para Vd=250 kN: n=2.

## Limites honestos
Sem excentricidade, rasgamento, bloco, seção líquida, atrito/protensão.
Entradas inválidas (≤0, bool, NaN, planos não inteiro, γ<1, Vd≤0) →
`ValueError`. Alertas: d fora de 10–40 mm (unidade?), t/d<0,3 (chapa fina),
fu,parafuso<fu,chapa (material trocado?), n=1 (sem redundância).

## Gates
G0 spec · G1 oráculos acima · G2 `rodar_testes.py` verde (só stdlib) ·
G3 revisão/autocrítica em REVISAO.md · G4 aceite do diretor/resp. técnico
