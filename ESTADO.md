# ESTADO — Agente PHM v1.3 (retomada)
until: 2027-01-31
Atualizado: 2026-12-25 · Origem: v1.2 intacta + Radar PHM lote 010 aplicado.

## O que a v1.3 acrescenta
- Ferramenta chamável `linter_memoria` (25ª do núcleo): checa `until:`
  vencido/ausente/inválido, credencial aparente (valor nunca devolvido) e
  tamanho (HANDOFF < 1.500 tokens estimados; memória <= 200 linhas).
- `HANDOFF-TEMPLATE.md` enxuto + `HANDOFF-EXEMPLO.md` fictício preenchido.
- `until:` aplicado nos arquivos de estado criados nesta versão
  (este ESTADO, HANDOFF-EXEMPLO e MEMORIA.md da v1.3).
- Selftest ampliado com os casos do linter (validade, credencial, tamanho,
  placeholder aceito, arquivos do pacote aprovados no próprio linter).

## Como retomar / provar integridade
1. `python3 -m agente_phm.selftest` → deve terminar "Íntegro".
2. Lint de um HANDOFF: `chamar('linter_memoria', {'texto': <conteudo>,
   'tipo': 'handoff'})` → exigir `ok: true` antes de entregar/retomar.
3. Memória vencida (`UNTIL_VENCIDO`) = revisar ou aposentar, nunca confiar.

## Lacunas herdadas (continuam, nada maquiado)
IC-07 não validado · REV02 sem reteste · engenharia sem norma completa/
2ª ordem completa — verificação preliminar, nunca laudo/ART/projeto aprovado.
Linter é heurística: não prova ausência de segredo nem conta tokens exatos
(estimativa declarada no módulo). Adoção de `until:`/HANDOFF nos DOTs
depende de aprovação do diretor (pendência do Radar 010).

## Travas
Custo zero nesta frente; nada contratado/publicado/enviado/apagado;
sem dado de cliente nem credencial neste pacote.
