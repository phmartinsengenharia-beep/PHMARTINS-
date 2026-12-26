# SPEC — Radar PNCP PHM v0 (somente leitura)

Diretor: Paulo (autorização nível Adm, 25/12/2026). pt-BR. Sem cadastro,
sem chave, sem instalação: só biblioteca padrão do Python.

## Investigação da fonte (25/12/2026)
- PNCP = Portal Nacional de Contratações Públicas (Lei 14.133/2021,
  art. 174). API pública de **consultas**, sem cadastro nem chave,
  respostas em JSON.
- Base: `https://pncp.gov.br/api/consulta`
- Endpoint usado: `GET /v1/contratacoes/publicacao`
  - Obrigatórios: `dataInicial`, `dataFinal` (formato `yyyyMMdd`),
    `codigoModalidadeContratacao`, `pagina`.
  - Opcionais: `uf`, `codigoMunicipioIbge`, `cnpj` (do órgão),
    `codigoUnidadeAdministrativa`, `tamanhoPagina` (10–50).
  - **Não existe parâmetro de palavra-chave/texto na API.** O recorte
    por assunto é feito aqui, no cliente, sobre o campo `objetoCompra`.
  - Uma modalidade por chamada: cobrir N modalidades = N séries.
- Modalidades (tabela de domínio oficial do PNCP): 4 Concorrência
  Eletrônica, 5 Concorrência Presencial, 6 Pregão Eletrônico,
  7 Pregão Presencial, 8 Dispensa, 9 Inexigibilidade.
  Padrão deste radar (obras/engenharia): **4, 5, 6, 8** — configurável.
- Campos usados da resposta: `numeroControlePNCP`, `objetoCompra`,
  `orgaoEntidade`, `unidadeOrgao.ufSigla`, `unidadeOrgao.municipioNome`,
  `modalidadeNome`, `valorTotalEstimado`, `dataEncerramentoProposta`.
- Página vazia pode vir como HTTP 204; paginação por `totalPaginas`.
- Fontes consultadas: manual/Swagger oficiais do PNCP
  (pncp.gov.br/api/consulta) e literatura técnica aberta que os cita
  (busca web em 25/12/2026). Licença: dados públicos de contratações
  públicas, consulta somente leitura; nenhum código de terceiro copiado
  nem instalado. Regra de participação/prazo/documento está no edital
  de cada contratação e na Lei 14.133/2021 — isto não é orientação jurídica.

## O que o produto faz
`buscar_radar(palavras, uf, data_inicial, data_final, ...)`:
1. Valida UF (27 siglas), datas e modalidades **antes** de qualquer rede.
2. Divide o período em janelas de até 30 dias (guarda nossa, educada
   com a API pública) e percorre modalidades × páginas com teto
   `max_paginas_por_modalidade` (padrão 5) — se truncar, avisa
   (`truncado: true`), nunca finge que viu tudo.
3. Filtra localmente por palavra/frase em `objetoCompra`
   (sem acento/caixa: "estrutura metalica" casa "Estrutura Metálica").
   Sem palavras = tudo que a API devolver no recorte.
4. Remove duplicados por `numeroControlePNCP`.
5. Devolve resumos (objeto, órgão, município/UF, modalidade, valor
   estimado, encerramento da proposta, nº de controle) + metadados
   (chamadas feitas, páginas lidas, truncado).

## Regras travadas
- **Somente leitura:** só GET, só host `pncp.gov.br`, sem autenticação.
- Sem retry automático (429/erro = parar e reportar, não insistir).
- Timeout em toda chamada; `User-Agent` identificado.
- Testes **não usam rede**: transporte injetável com mock fictício.
- Não grava dado pessoal; resultado é para o diretor decidir — nada é
  enviado, publicado ou inscrito automaticamente.
- Valor estimado/prazo são os da API: conferir no edital antes de agir.

## Uso (exemplo — faz chamadas reais de leitura pública)
```
python3 radar_pncp.py --uf RJ --dias 7 \
  --palavra "estrutura metálica" --palavra mezanino --palavra cobertura
python3 radar_pncp.py --uf SP --dias 15 --palavra galpão --json
```
UFs e palavras definitivas são decisão do diretor (pendência registrada).

## Fora do escopo v0
Agendamento/alerta automático, baixar edital/anexos, itens/resultados,
atas/contratos, inscrição em licitação, qualquer escrita.

## Gates
G0 spec · G1 investigação da fonte acima · G2 `rodar_testes.py` verde
sem rede e sem pytest · G3 só stdlib · G4 revisão independente
(REVISAO-INDEPENDENTE-tera.md) · G5 aceite do diretor (UFs/palavras)
