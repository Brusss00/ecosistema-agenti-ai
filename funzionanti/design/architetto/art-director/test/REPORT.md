# Rapporto di test: art-director

Esito: PARZIALE

Pacchetto importato da una libreria privata, dove è stato sviluppato e provato. **In questa copia nessuna prova con il modello è stata eseguita**: qui valgono solo i controlli automatici (`eco verifica`) e la validazione del plugin.

## Provato nella libreria di origine
La maggior parte dei casi, su versioni diverse: direzione per un progetto nuovo, restyling, richieste fuori ambito, dati mancanti, istruzioni ostili, anteprima HTML consegnata nella risposta.

## Non provato
- La revisione di un'implementazione reale.
- Il comportamento quando mancano le skill esterne facoltative.
- La creazione dei file su disco: nelle prove la scrittura era negata e l'HTML è arrivato nella risposta.
- L'uso di WebSearch e WebFetch.
- La skill caricata su claude.ai.

## Come ripetere le prove
`eco prova art-director --solo-piano` mostra i casi senza spendere nulla. Senza `--solo-piano` le prove consumano il tuo piano Claude: il comando chiede conferma.
