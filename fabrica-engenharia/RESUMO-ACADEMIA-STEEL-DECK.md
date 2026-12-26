# Academia — steel deck + vigas mistas (solucao vigente) — 25/12/2026
Correcao do diretor: pe-direito mudou; laje nervurada S3 fica pra depois
(reserva tecnologica documentada). Verificacao preliminar, nunca laudo/ART.
Caso hipotetico na ordem da Academia: 667,95 m2, g=5,492/q=8,0 kN/m2 e
fck=40 reaproveitados da config S3 como ordem de grandeza — nao e dado da
obra nova. Codigo: caso_academia_steel_deck.py (modulos da fabrica).

## Resultado
- Deck h=15 cm, As=8 cm2/m: vao governante generico 2,93 m >= espacamento
  2,7375 m. Tabela do fabricante manda no vao real; fase construtiva do
  deck nao verificada aqui.
- Opcao A W310x38,7 vao 6,1 m: flexao 62,6%, FLT construcao 52,4%, flecha
  longa 9,74 mm (55,9% de L/350), 28 studs/viga, f1 viga 8,10 Hz —
  raspando a meta 8 Hz de academia repetitiva, sem margem.
- Opcao B W200x35,9 vao 4,575 m: flexao 48,1%, flecha 5,44 mm, 26 studs,
  f1 11,07 Hz — vibracao folgada, perfil mais baixo (pe-direito agradece).
- Aceleracao triagem (opcao A, massa modal declarada total/4, excitacao
  7 Hz): 20 pessoas util 0,089; 100 pessoas util 0,446 do limite declarado
  0,50 m/s2. Sensibilidade a hipotese; conforto normativo nao verificado.
- Quantitativo: A 19.196 kg = 28,74 kg/m2; B 18.898 kg = 28,29 kg/m2
  (secundarias + transversais + aco do deck + 8% ligacoes; sem pilares,
  sem perda de corte). Orcamento: 18.898 kg x R$ 0,00 a cotar (opcao B).

## Comparacao honesta com a S3 (reserva)
S3: 24,73 kg/m2 de obra e f1=6,94 Hz, com flexao Y reprovando na v3
(115,02%) e V4 registrada em 87,77% sem auditoria independente concluida
(interrompida por ordem do diretor). Escopos de quantitativo diferentes
(S3 compra com perdas; aqui sem pilares/perda) — nao e comparacao direta
de custo. Steel deck sai mais pesado nesta triagem, mas atende frequencia
na opcao B e usa sistema convencional com pe-direito novo.

## Nao verificado
Tabela/fase construtiva do deck, momento negativo, ligacoes, pilares e
fundacoes, incendio, conforto normativo (DG11/ISO), geometria real da obra.
