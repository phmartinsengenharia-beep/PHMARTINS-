# Escritório LOPO+PHM — pacote de criação (26/12/2026)

Muito serviço, pouca gente: automação testada para escritório de engenharia
e arquitetura, sem tocar produção/banco/cliente real. Dados fictícios,
custo zero, estimativa preliminar declarada em toda saída.

## Conteúdo
- `MAPA-DORES.md` — onde o tempo some × automação já testada
- `PAPEIS-AGENTE.md` — arquiteto assistente, desenhista, detalhista,
  revisor independente, coordenador de fila (autor ≠ revisor por código)
- `PLANO-ONDAS-LOPO-PHM.md` — onda 0 fictício → 1 interno → 2 cliente,
  com aceite da titular da LOPO como gate declarado
- `escritorio/` — 6 módulos Python sem dependência externa:
  acabamentos (alvenaria/piso/pintura), cronograma físico-financeiro,
  medição de obra, ata estruturada, checklist de compatibilização,
  papéis + fila de trabalho
- `testes/test_escritorio.py` — 32 verificações contra oráculo manual

## Rodar
```
python3 testes/test_escritorio.py
python3 -m escritorio.selftest
```

## Travas
Nada publicado/enviado/contratado. Assinatura ART/RRT é humana.
Dado da Rachel/LOPO/cliente fica fora deste pacote vendável.
LOPO: domínio próprio, leitura primeiro, sem escrita em banco.
