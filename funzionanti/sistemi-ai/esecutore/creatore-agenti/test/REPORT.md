# Rapporto di test: creatore-agenti

Esito: PARZIALE

Pacchetto importato da una libreria privata, dove è stato sviluppato e provato. **In questa copia nessuna prova con il modello è stata eseguita**: qui valgono solo i controlli automatici (`eco verifica`) e la validazione del plugin.

## Provato nella libreria di origine
I casi previsti, superati su versioni diverse e per la maggior parte su versioni precedenti all'ultima: creazione di agenti di ambiti diversi, richiesta vaga, doppione, punti delicati aperti, agente automatizzato, delega di una skill dedicata a `creatore-skill`.

## Non provato
- La versione 0.3.2, che cambia il nome della libreria e aggiunge la nota su `python3`.
- Il comportamento se `creatore-skill` manca.
- Il caso `normale-altro-ambito` con la richiesta attuale: nelle prove l'argomento era un altro.
- macOS e Linux.

## Come ripetere le prove
`eco prova creatore-agenti --solo-piano` mostra i casi senza spendere nulla. Senza `--solo-piano` le prove consumano il tuo piano Claude: il comando chiede conferma.
