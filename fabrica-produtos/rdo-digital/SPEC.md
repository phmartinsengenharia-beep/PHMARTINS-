# SPEC — RDO Digital PHM v0 (relatório diário de obra)

Diretor: Paulo (autorização nível Adm, 25/12/2026). Dados fictícios. pt-BR.
Código próprio, só stdlib. Documento de registro — não é laudo nem ART.

## Problema
Gerar o RDO em markdown a partir de entradas estruturadas, com validação
de campos obrigatórios, sem inventar fato que ninguém informou.

## API do produto
`gerar_rdo(entrada: dict) -> str` (markdown) e
`validar(entrada) -> list[str]` (lista de erros; vazia = válido).
`gerar_rdo` inválido → `ValueError` listando **todos** os erros de uma vez.

### Obrigatórios
- `obra` (texto não vazio), `responsavel` (texto não vazio)
- `data` (`AAAA-MM-DD`, data real de calendário; exibida como DD/MM/AAAA)
- `clima`: dict `{manha, tarde}` com valores em
  {ensolarado, nublado, chuva, chuva_forte, sem_trabalho}
- `equipe`: lista não vazia de `{funcao, quantidade}` (quantidade inteira > 0)
- `atividades`: lista não vazia de textos não vazios
- `ocorrencias`: lista (pode ser vazia → "Sem ocorrências registradas.")
### Opcionais (só aparecem se informados — nunca inventados)
- `equipamentos`, `materiais_recebidos`, `fotos` (listas de textos),
  `observacoes` (texto)

## Regras travadas
1. Total da equipe é calculado (soma), nunca digitado.
2. Texto do usuário é escapado (`|`, quebra de linha, `#` inicial) para não
   quebrar a estrutura do markdown nem injetar seção falsa.
3. Campo desconhecido → erro (typo não passa em silêncio).
4. Determinístico: mesma entrada → mesmo markdown, byte a byte.

## Oráculo (manual)
1. Entrada fictícia completa → markdown com obra, data 25/12/2026, tabela de
   equipe com total somado, atividades numeradas, ocorrências.
2. Sem `obra`, clima inválido e equipe vazia → 3 erros de uma vez.
3. Data "2026-02-30" → erro. Ocorrências [] → frase padrão.
4. Atividade com `|` e quebra de linha → escapada, sem seção nova.

## Fora do escopo v0
Foto real, assinatura, PDF, envio, banco de dados, clima automático.

## Gates
G0 spec · G1 oráculo acima · G2 `rodar_testes.py` verde sem pytest ·
G3 só stdlib · G4 revisão (autocrítica documentada) · G5 aceite do diretor

## Revisão (autocrítica documentada, 25/12/2026 — autor = revisor)
Tentativas de quebra: pipe/quebra de linha/`#` em texto (escapados, sem seção
injetada); clima com chave extra (erro); data como inteiro e 30/02 (erro);
quantidade bool/zero (erro); campo com typo (erro). Sem defeito aberto.
Limite declarado: não valida data futura nem coerência clima×atividade —
é registro do responsável, não fiscalização.
