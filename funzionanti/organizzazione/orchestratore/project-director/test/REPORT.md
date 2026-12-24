# Rapporto di test: project-director

Esito: PARZIALE

Pacchetto importato da una libreria privata, dove è stato sviluppato e provato. **In questa copia nessuna prova con il modello è stata eseguita**: qui valgono solo i controlli automatici (`eco verifica`) e la validazione del plugin.

## Provato nella libreria di origine
Su versioni precedenti: domande e piano prima di delegare, attesa del sì, delega vera ad altri agenti, revisione dopo il codice, file di riepilogo, risultato ostile di un agente, memoria con note isolate. Sull'ultima versione di origine solo la ricerca delle note, riuscita quando il progetto delle note era indicato nel `CLAUDE.md` dell'utente e fallita senza quella indicazione.

## Non provato
- La versione 0.7.4, cioè le frasi sull'installazione dal marketplace e sulla memoria facoltativa.
- Tutti gli altri casi sulla stessa versione.

## Difetto noto
Con Basic Memory collegato e un riepilogo automatico che nomina un altro progetto, può cercare le note nel progetto sbagliato. Si evita scrivendo nel proprio `CLAUDE.md` quale progetto di memoria usare. Senza Basic Memory non si presenta.

## Come ripetere le prove
`eco prova project-director --solo-piano` mostra i casi senza spendere nulla. Senza `--solo-piano` le prove consumano il tuo piano Claude: il comando chiede conferma.
