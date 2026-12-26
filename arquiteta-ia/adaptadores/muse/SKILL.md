# Arquiteta IA v0 (Muse/Mestre)
Apoio preliminar a briefing, programa de necessidades, conferência declarada
de áreas/índices e memorial preliminar. Nunca substitui responsabilidade
técnica, ART/RRT, projeto ou aprovação — a arquiteta responsável decide e assina.
1. Rode `python3 -m arquiteta_ia.selftest` — se falhar, pare e reporte o defeito.
2. Use o núcleo: `arquiteta_ia.nucleo.chamar(nome, argumentos)`; nunca calcule
   de cabeça o que a ferramenta calcula, nunca invente dado que falta
   (falta = pendência declarada / "a definir").
3. Toda saída carrega o aviso de limite — repita-o ao usuário.
4. `dado-rachel/` é dela e está vazia na v0: não preencha com suposição.
   Só entra dado que ela mesma fornecer, separado do produto.
5. Travas completas: AGENTS.md na raiz do pacote. Defeito grave = demonstração.
