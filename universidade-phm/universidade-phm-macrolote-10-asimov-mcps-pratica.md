# Universidade PHM — Macrolote 10 — Asimov: MCPs na prática
18 aulas percorridas; player travado, vídeos lidos por estrutura/poster/comentários, 3 aulas em texto lidas integralmente. Nada marcado por nós (2 aulas de texto marcadas automaticamente pela plataforma).

## Descobertas → PHM
- MCP padroniza descoberta e chamada de ferramentas entre plataformas: um servidor PHM, vários clientes, sem reescrever integração.
- Começar local e somente-leitura para dado sensível; remoto só com autenticação — curso aprofunda pouco segurança/deploy, lacuna crítica.
- Cliente próprio dá controle de custo, registro e aprovação humana antes de ação com efeito.
- Ferramenta bem descrita (tipos + descrição clara) reduz chamada errada e facilita auditoria.
- Resources para catálogo somente-leitura, prompts para relatório padronizado, tools só para ação/busca.
- Regra PHM proposta: somente-leitura por padrão, lista permitida de ferramentas, segredos fora do código, registro de chamadas, escrita sempre com aprovação humana.

## Protótipo testável proposto
Servidor local somente-leitura de busca em índice permitido + catálogo + prompt de relatório, conectado a dois clientes diferentes sem mudar o servidor.
