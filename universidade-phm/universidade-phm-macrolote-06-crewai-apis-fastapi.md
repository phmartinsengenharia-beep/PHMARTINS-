# Universidade PHM — Macrolote 06 — CrewAI, APIs e FastAPI
75 aulas mapeadas por estrutura/posters/comentários; nenhum vídeo assistido, nenhum quiz respondido.

## Descobertas → PHM
- Multiagente útil = agente (papel) + tarefa (entrega verificável) + ferramenta permitida + processo. Sem critério de aceite, vira agente genérico.
- Observabilidade é o módulo mais transferível: sem registro de chamadas/custo/erro, multiagente é caixa-preta.
- Agente que executa código exige isolamento antes de qualquer ferramenta de escrita.
- HTTP é contrato: método + status + parâmetros. Tratar 400/401/429 separadamente; validar status antes de ler JSON; chave em .env, nunca compartilhada.
- FastAPI + validação de entrada é a ponte para expor agente PHM como API própria testável.
- Critério R11: padrão só entra no PHM depois de teste local passar (payload válido, inválido e sem autenticação).
