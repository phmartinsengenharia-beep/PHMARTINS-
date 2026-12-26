# Piloto de escada PHM — caso FICTÍCIO ponta a ponta (modelo)

**Preliminar declarado. Sem medida real, sem cliente real. NADA LIBERADO para
fabricação** — ver `LIBERACAO_AGUARDANDO_ASSINATURA.md`. Custo zero, Python
sem dependências. Autor ≠ revisor dentro do próprio pacote.

## Fluxo do piloto

```
medida → croqui → corte → orçamento → conferência → liberação
   │         │        │         │            │             │
entrada_  saidas/  saidas/   saidas/   conferencia_   LIBERACAO_
ficticia  croqui   lista_    orcamento independente   AGUARDANDO_
.json     .svg     corte.csv .csv      .py (manual)   ASSINATURA.md
   └──────────── escada.py (cálculo paramétrico) ───────────┘
```

1. **Medida** — hoje fictícia (`entrada_ficticia.json`): altura 2890 mm, vão
   5100 mm, largura 1100 mm, uso e perfis genéricos declarados. No caso real,
   substituir pela medida de campo assinada (gate 1).
2. **Cálculo + croqui** — `escada.py`: Blondel declarado 2e+p=630 mm →
   17 espelhos × 170 mm, 16 pisos × 290 mm, projeção 4640 mm (sobra 460 mm no
   vão), sem patamar, ângulo 30,38°, longarina diagonal 5466,42 mm, corte
   5667 mm; guarda-corpo declarado 1100 mm, 5 montantes, corrimão 5767 mm.
   Croqui esquemático planta/corte em `saidas/croqui.svg`. Se a projeção não
   couber no vão, o modelo gera 2 lances + patamar (testado) e declara se
   mesmo assim não couber — não maquia.
3. **Corte** — `saidas/lista_corte.csv` (marca/comprimento/quantidade) +
   aproveitamento first-fit decreasing **por perfil** em barra declarada de
   6000 mm, kerf 3 mm: U genérico 2 barras, tubo 4, cantoneira 2 = **8 barras**
   (detalhe barra a barra em `saidas/resultado.json`).
4. **Orçamento** — `saidas/orcamento.csv` na estrutura da calculadora PHM
   (quantidade/unidade/preço), **todos os preços R$ 0,00 A COTAR**, BDI 0% e
   desconto 0% declarados, **total R$ 0,00**. Não é proposta.
5. **Conferência** — `conferencia_independente.py` NÃO importa `escada.py`:
   conta manual declarada no cabeçalho, 26 verificações nomeadas, resultado
   binário em `saidas/conferencia.md/.json`.
6. **Liberação** — pacote AGUARDANDO ASSINATURA com 6 gates pendentes
   (medida real, engenheiro, ART, padrão cliente, cotação, conferência real).

## Como rodar (selftest)

```sh
cd piloto-escada
python3 escada.py                      # gera saidas/ (json, svg, csvs)
python3 conferencia_independente.py    # exit 0 = aprovado no modelo
python3 -m unittest test_piloto -v     # testes-oráculo (inclui ramo patamar)
```

## Arquivos

| arquivo | papel |
|---|---|
| `entrada_ficticia.json` | entrada declarada fictícia + parâmetros do modelo |
| `escada.py` | autor: cálculo, SVG, lista de corte, corte em barra, orçamento |
| `conferencia_independente.py` | revisor: conta manual, 26 verificações, binário |
| `test_piloto.py` | testes-oráculo unittest |
| `saidas/` | resultado.json, croqui.svg, lista_corte.csv, orcamento.csv, conferencia.md/.json |
| `LIBERACAO_AGUARDANDO_ASSINATURA.md` | gates + assinaturas em branco |
| `REGISTRO_TEMPO_E_ERROS.md` | modelo de medição tempo/erros + tempos fictícios declarados |

## Lacunas declaradas (o que este piloto NÃO faz)

- **Não dimensiona estrutura**: perfis são genéricos; longarina, degrau,
  guarda-corpo e fixações precisam de dimensionamento do engenheiro.
- **Não valida norma**: Blondel 630 mm, guarda-corpo 1100 mm e espaçamentos
  são parâmetros declarados do modelo; a norma aplicável ao uso real
  (residencial/comercial, rota de fuga, acessibilidade) deve ser conferida.
- **Croqui é esquemático**: sem detalhamento de ligações, soldas, furações,
  chumbadores, acabamento ou tolerâncias.
- **Orçamento sem preço**: quantidades do modelo, cotação real pendente.
- **Sem medida real**: prumo, esquadro, interferências e apoios desconhecidos.
- Patamar só em 2 lances retos (sem L/U, sem leque, sem caracol).

Próximo passo do piloto real: Paulo indicar uma escada real; trocar só a
entrada, remediar, cotar, conferir e assinar os gates — o fluxo é este.
