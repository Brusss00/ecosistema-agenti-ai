# Rapporto di test: creatore-skill

Esito: PARZIALE

Le prove con il modello sono state eseguite durante lo sviluppo. **Sulla versione pubblicata sono stati eseguiti solo i controlli automatici**: `eco verifica` e la validazione del plugin.

## Provato durante lo sviluppo
Tutti gli 8 casi, superati su una versione precedente: creazione completa, richiesta vaga, doppione, richiesta che non è una skill, istruzioni ostili, modifica con approvazione, prove non eseguibili, preparazione alla promozione.

## Non provato
- La versione 0.2.3, che cambia il nome della libreria e aggiunge la nota su `python3`.
- I casi `doppione` e `richiede-approvazione` con i pacchetti nominati oggi: nelle prove il bersaglio era un altro.
- macOS e Linux.

## Come ripetere le prove
`eco prova creatore-skill --solo-piano` mostra i casi senza spendere nulla. Senza `--solo-piano` le prove consumano il tuo piano Claude: il comando chiede conferma.
