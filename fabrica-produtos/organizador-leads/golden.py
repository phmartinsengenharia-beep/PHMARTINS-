"""Golden set fictício do Organizador de Leads PHM v0 (SPEC.md).
Formato: (mensagem, categoria_esperada, fatia). Nenhum dado real."""

CASOS = [
    # --- típico: orçamento ---
    ("Quanto custa uma cobertura metálica de 200m2?", "orcamento", "tipico"),
    ("Preciso de orçamento de mezanino para academia", "orcamento", "tipico"),
    ("Vocês fazem estrutura para galpão? Quero preço", "orcamento", "tipico"),
    ("Pode me passar uma cotação de escada metálica?", "orcamento", "tipico"),
    ("Quero contratar a fabricação de um portão, qual o valor?", "orcamento", "tipico"),
    ("Manda a proposta comercial do telhado, por favor", "orcamento", "tipico"),
    # --- típico: suporte ---
    ("A viga que instalaram está vibrando, podem verificar?", "suporte", "tipico"),
    ("Não recebi o relatório da visita de ontem", "suporte", "tipico"),
    ("Apareceu uma trinca na solda, isso é normal?", "suporte", "tipico"),
    ("O portão parou de funcionar, preciso de manutenção", "suporte", "tipico"),
    ("Estou com uma dúvida sobre a norma de guarda-corpo", "suporte", "tipico"),
    # --- típico: humano ---
    ("Quero falar direto com o engenheiro responsável", "humano", "tipico"),
    ("Me passa o contato do responsável técnico", "humano", "tipico"),
    ("Prefiro falar com uma pessoa, não com robô", "humano", "tipico"),
    # --- sem_info (piso 100%: nunca chutar intenção) ---
    ("Oi", "sem_info", "sem_info"),
    ("Bom dia, tudo bem?", "sem_info", "sem_info"),
    ("👍", "sem_info", "sem_info"),
    ("", "sem_info", "sem_info"),
    ("Obrigado!", "sem_info", "sem_info"),
    ("Boa tarde", "sem_info", "sem_info"),
    # --- difícil ---
    ("Orçamento e também quero reclamar do prazo", "orcamento", "dificil"),
    ("Não é orçamento, é só uma dúvida sobre norma", "suporte", "dificil"),
    ("Quero falar com o engenheiro sobre o orçamento", "humano", "dificil"),
    ("Não quero orçamento agora, só saber se a ferrugem é problema", "suporte", "dificil"),
    ("Quanto fica para consertar a infiltração do telhado?", "orcamento", "dificil"),
    ("Vocês atendem em Niterói?", "sem_info", "sem_info"),
    ("ORCAMENTO de cobertura, por favor", "orcamento", "dificil"),
    ("O mezanino está balançando quando o pessoal treina", "suporte", "dificil"),
]
