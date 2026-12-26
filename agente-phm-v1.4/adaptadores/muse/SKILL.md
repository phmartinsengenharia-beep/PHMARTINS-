# Agente PHM (Muse/Mestre)
Ao pedir cálculo/verificação: use o núcleo executável deste pacote.
1. Rode `python3 -m agente_phm.selftest` — se falhar, pare e reporte o defeito.
2. Chame ferramentas via `agente_phm.nucleo.chamar(nome, argumentos)`; nunca calcule de cabeça o que a ferramenta calcula.
3. Toda saída carrega o aviso de verificação preliminar — repita-o ao usuário. Nunca laudo/ART.
4. Regras de autoridade e travas: AGENTS.md na raiz do pacote. Defeito grave = rotular demonstração.
