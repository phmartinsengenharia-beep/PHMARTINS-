# Revisão v0 — 3 produtos da Fábrica PHM (25/12/2026)

**Modo:** autocrítica documentada. O pedido era 1 subagente revisor
(autor ≠ revisor), mas este agente roda em profundidade 2/2 sem permissão
de spawn — registrado como pendência para o coordenador, se quiser revisão
independente de verdade antes do aceite do diretor.
**Método:** sondagem adversarial fora dos oráculos/golden + leitura crítica.
**Veredito: APROVADO COM RESSALVAS — todas aplicadas e retestadas.**

## Ressalvas encontradas na sondagem e aplicadas
1. **Proposta — forja de linha:** cliente com quebra de linha permitia injetar
   uma linha falsa de total no texto. → Campos de texto agora são de uma
   linha só (`_texto_limpo`), com regressão em teste.
2. **Proposta — condições como texto único** eram iteradas letra a letra.
   → `condicoes` string agora é erro explícito.
3. **Proposta — `formatar_brl(NaN)`** levantava `InvalidOperation` (não
   `ValueError`). → Valor não finito/inválido vira `ValueError` claro.
4. **Vibração — overflow** (unidade errada, ex.: I em cm⁴ sem converter em
   escala extrema) quebrava com `ZeroDivisionError`. → Erro claro pedindo
   conferência de unidades. Uso com caixa/acento ("RÍTMICA") agora normaliza.
5. **Leads — furos de vocabulário:** "vazou", "cancelar contrato",
   "comprovante", "cadê o responsável?", "vocês fazem mezanino?" caíam em
   `sem_info`; reclamação sobre preço caía em `orcamento`. → Sinais/pesos
   ajustados por regra geral (não por caso), golden congelado, 9 casos
   adversariais viraram regressão em `rodar_testes.py`.

## Limitações honestas (não escondidas)
- **Golden 28/28 = 100% é otimista:** casos escritos pelo mesmo autor das
  regras. Vale como trava de regressão, NÃO como acurácia de campo.
  Próximo passo real: casos reais anonimizados aprovados pelo diretor.
- **Vibração:** limites 3/4/6/8 Hz conferidos em literatura aberta que cita
  a NBR 8800:2008 (SciELO), não no texto da norma; conferir edição vigente
  e o critério de deslocamento (20/9/5 mm) — v0 não verifica deslocamento.
  Modelo é viga isolada biapoiada: triagem/cross-check, nunca projeto.
- **Proposta:** depende de `../calculadora-orcamento/` ao lado; copiar a
  pasta sozinha quebra o import (documentado na SPEC). Sem PDF/envio (v0).
- **Leads:** ambíguos ("Preciso de ajuda", "Vocês atendem em Niterói?")
  vão para `sem_info` por desenho — não chutar intenção. Quem responde
  continua sendo o diretor; nada é enviado automaticamente.

## Resultado numérico final (reteste após ressalvas)
- proposta-comercial: **28/28** testes OK
- vibracao-piso: **20/20** testes OK (oráculos 6,283 Hz exato e ≈7,34 Hz)
- organizador-leads: golden **28/28 (100%)**, sem_info **7/7 (100%)**,
  adversariais **9/9** — pisos 90%/100% atendidos
- Só stdlib; sem pytest; sem rede; dados fictícios; nada enviado/publicado.
