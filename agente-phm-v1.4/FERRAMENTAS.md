# FERRAMENTAS.md — módulos testados da Fábrica (verificação preliminar)
Código-fonte mora na fábrica do diretor (fabrica-phm/); aqui vai o inventário e o limite.
## Chamáveis pelo núcleo na v1.2 (16; validação + aviso; oráculo fictício no selftest)
viga_mista · pilar_aco · solda_filete · sapata_isolada · vento_galpao ·
corte_otimo · orcamento · vibracao_piso · portico_galpao
(caso_galpao_ficticio) · mezanino_r11 (analisar_mezanino_ficticio) ·
escada_metalica · terca_cobertura · base_pilar · ligacao_chapa_extremidade ·
laje_steel_deck · quantitativo_galpao. Módulos em agente_phm/ferramentas/,
registro em agente_phm/nucleo.py. Pórtico/mezanino rodam o caso fictício
declarado do módulo (não é análise de estrutura real do diretor).
## Engenharia (oráculo manual conferido, casos fictícios)
Viga mista v0/v1/v2 (flexão, flecha composta, studs, FLT/FLM preliminares, fluência
simplificada) · pilar aço + flexo-compressão · pórtico galpão (deslocamentos próprio) ·
mezanino/vibração de piso · escada metálica · terça cobertura · solda filete ·
base de pilar · ligação chapa extremidade e parafusada · steel deck · quantitativo
galpão kg/m2 · corte ótimo de perfis · vento simplificado · sapata isolada ·
perfil/quantitativo · SINAPI consulta (sem preço inventado) · RDO digital.
## Operação
Calculadora de orçamento (Decimal, BDI/desconto, centavo auditável) · proposta
comercial a partir da calculadora · organizador de leads · radar PNCP leitura pública ·
triagem de atendimento (fluxo publicado pelo diretor).
## Limites
Simplificações declaradas em cada módulo. Falta pra projeto: norma completa vigente
(NBR 8800/6118/6120/6123/8681), 2ª ordem/estabilidade, FLT completa, dinâmica de piso
com aceleração, ligações detalhadas, fundação com sondagem, executivo + ART.
IC-07, REV02 e 3D Oficina: DEMONSTRAÇÃO (ver README/LACUNAS).

## Barramento PHM-COM-001 (relato ESPELHO-04/05 — DEMONSTRAÇÃO)
Ciclo Emitir → Enfileirar → ACK → Registrar, INBOX/OUTBOX local, SHA-256 de integridade.
REV02 relatada (130 arquivos/1,7 MB) sem reteste nesta extração; API sem autenticação;
IC-07 não validado (teste usa dados sintéticos, não lê despacho real).

## v1.2 — total 22 ferramentas
Integradas da fábrica: portico_galpao, mezanino_r11, escada_metalica,
terca_cobertura, base_pilar, ligacao_chapa_extremidade, laje_steel_deck,
quantitativo_galpao. Engenharia nova: contraventamento_x, trelica_plana,
muro_arrimo, reservatorio_metalico, plataforma_guarda_corpo, ponte_rolante.
Todas com validação de entrada, aviso de verificação preliminar e caso
fictício no selftest contra oráculo manual. Nunca laudo/ART/projeto aprovado.


## v1.2 (25/12/2026) — pendências pré-ART Academia, triagem
- `piso_flutuante_academia`: frequência + aceleração; expõe que manta acústica comum (f0~50 Hz) NÃO isola vibração estrutural de ~7 Hz; isolar exige sistema massa-mola f0<=~3,5 Hz.
- `pdelta_vento_portico`: theta/B2 de pavimento ligando vento e deslocamento lateral; classificação de triagem declarada.
Total: 24 ferramentas chamáveis validadas. Verificação preliminar, nunca laudo/ART/projeto aprovado.

## v1.3 — total 25 ferramentas
Nova: `linter_memoria` (Radar lote 010) — validade `until:`, credencial
aparente e tamanho de HANDOFF/memória; casos fictícios no selftest.
Verificação preliminar de higiene de memória, nunca laudo/ART.
## v1.4 — total 33 ferramentas
Novas (módulos copiados, zero dependência externa; oráculo fictício de
origem + recusas no selftest): quantitativo_acabamentos (alvenaria/piso/
pintura por cômodo, orçamento zerado a cotar) · cronograma_fisico_financeiro
(curva mensal, distribuição deve somar 100%) · medicao_obra (período,
retenção, acima do contratado sinalizado) · ata_reuniao (decisão sem
responsável/prazo = pendência de governança; minuta, nada enviado) ·
checklist_compatibilizacao (incompleto nunca declarado compatibilizado) ·
papeis_escritorio (consulta somente-leitura dos 5 papéis-agente) ·
lista_esquadrias (marcas paramétricas, vidro/ferragem declarados) ·
quadro_acabamentos (material ausente = 'a definir', quantitativo interno).
Exclusão declarada: FilaTrabalho (classe com estado) não vira ferramenta do
núcleo; módulo copiado para uso programático com trava autor≠revisor.
Preliminar declarado; nunca projeto/laudo/ART/RRT nem compromisso contratual.
