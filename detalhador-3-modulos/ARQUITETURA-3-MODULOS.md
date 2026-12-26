# Arquitetura do Detalhador em 3 módulos

## Núcleo comum (uma vez, serve aos três)
1. **Entrada validada**: esquema por modalidade; tipo estrito —
   quantidade `true`, texto em número e dimensão ≤0 são recusados
   (defeito REV06 conhecido, nunca repetir).
2. **Geometria**: peças paramétricas com marca estável (E01, VS-01,
   P-01); mesma marca = mesmos parâmetros, agrupamento por código.
3. **Peças e quantitativo**: lista por marca, totais conferíveis,
   orçamento zerado a cotar no formato da calculadora PHM.
4. **Saídas**: DXF (desenho), IFC (modelo), PDF (prancha), CSV
   (lista) — geradas do mesmo modelo, nunca digitadas à parte.
5. **Revisor independente**: autor ≠ revisor imposto; contraprova
   com casos-oráculo manuais antes de qualquer liberação.
6. **Travas de liberação para fabricação** (todas obrigatórias):
   - peça maior que a barra/chapa comercial é recusada, não cortada
     calada (defeito REV06 nº 1);
   - todas as barras da mesma marca lidas, folga subtraída uma vez
     (defeito REV06 nº 2);
   - quantidade inteira validada, `true` recusado (defeito REV06 nº 3);
   - plotagem A3 conferida e padrão do cliente (ex. VIAFOR) aplicado;
   - assinatura humana com ART/RRT. Sem isso: demonstração apenas.

## O que muda por modalidade
| | Mecânica | Civil/Estrutura | Arquitetura |
|---|---|---|---|
| Peça | chapa, tubo, eixo, solda | perfil W, chapa de ligação, parafuso, stud | esquadria, acabamento, mobiliário |
| Parâmetro | espessura, furo, tolerância | perfil, comprimento, ligação | largura, altura, folhas, material |
| Quantitativo | massa, corte, solda (m) | kg, kg/m², corte ótimo de barra | un, m² de vidro/piso, tinta |
| Norma-guia | desenho mecânico/tolerância | NBR 8800/6118 (verificação preliminar) | desempenho/esquadria, quantitativo |
| Saída típica | DXF de corte, lista de peças | DXF/IFC, lista de fabricação | quadro de esquadrias/acabamentos, memorial |

## Estado honesto
- Estrutura: REV06 gera DXF/IFC/PDF/CSV com os 3 defeitos acima
  declarados; sem liberação para fabricação.
- Arquitetura: esquadrias + quadro adiantados e testados neste pacote.
- Mecânica: desenho pronto; implementação na fila do Code.
