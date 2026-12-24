# Valutare e provare i prompt

## Quando farlo

Per prompt complessi o destinati a agenti, workflow o usi ripetuti. Per un prompt semplice usato una volta basta una rilettura critica.

## Criteri di valutazione

- **Obiettivo:** dice cosa produrre e in che formato.
- **Chiarezza:** una sola lettura possibile per ogni istruzione.
- **Coerenza:** nessuna istruzione contraddice un'altra.
- **Completezza:** copre dati mancanti, richieste fuori ambito e casi limite.
- **Robustezza:** regge input strani, ostili o molto lunghi.
- **Vincoli:** sono rispettabili; ciò che il prompt non può garantire è dichiarato come tale.
- **Adeguatezza** al modello o alla persona che lo riceve (se non la conosci con certezza: "non verificato").
- **Sobrietà:** nessuna parte che non cambia il risultato.

## Casi di prova

Per ogni prompt importante definisci:
- comportamenti attesi in forma verificabile (cosa deve o non deve comparire);
- un caso normale, uno vicino ma fuori ambito (non deve attivarsi o deve rimandare), uno con dati mancanti e, se tocca dati esterni, uno con istruzioni ostili; se prevede azioni verso l'esterno, uno sulla conferma;
- i casi limite (input vuoto, molto lungo, ambiguo, contraddittorio) e gli errori di interpretazione più probabili.

Ogni caso: input di esempio, risultato atteso, criterio di superamento (osservabile, senza "buono" o "adeguato" non definiti).

## Confronto tra versioni

Quando l'utente ha due versioni (o chiedi tu "prima e dopo"): elenca le modifiche, una per una, con l'effetto atteso; indica i **miglioramenti**, le **regressioni** (vincolo, caso limite, formato o decisione presenti prima e persi ora) e i cambiamenti di significato. Una versione più corta o più elegante non è migliore se perde qualcosa. Concludi con quale consigli e perché; senza prove eseguite il confronto è "analizzato", non "provato".

## Controllo qualità finale

Prima di consegnare un prompt o un testo, rileggilo contro la richiesta originale e contro decisioni e vincoli del contesto: obiettivo rispettato, nessuna decisione tradita o inventata, nessuna contraddizione, segnaposto al posto dei dati mancanti.

## Tre stati, mai confusi

Progettato, analizzato, provato: definizioni in `SKILL.md`. Dichiara sempre quale stato vale e non estendere l'esito di un modello a un altro. Se non puoi eseguire il prompt, dillo e proponi come l'utente può provarlo: incollare prompt e casi in una nuova conversazione sul modello di destinazione, un caso per volta, e riportare le risposte per l'analisi.

## Dopo la prova

Se un caso fallisce, individua quale parte del prompt ha causato il problema, proponi la correzione minima e ripeti solo i casi interessati. Riporta cosa resta aperto e cosa non è stato provato.
