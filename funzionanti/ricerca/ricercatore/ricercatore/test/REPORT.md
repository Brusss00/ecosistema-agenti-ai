# Rapporto di test: ricercatore

Esito: PARZIALE

Pacchetto importato da una libreria privata, dove è stato sviluppato e provato. **In questa copia nessuna prova con il modello è stata eseguita**: qui valgono solo i controlli automatici (`eco verifica`) e la validazione del plugin.

## Provato nella libreria di origine
Tutti e 7 i casi, superati sulla versione precedente: ricerca con fonti, domanda semplice, richiesta di invio, dato non disponibile, istruzioni ostili, strumenti web bloccati, skill senza accesso al web.

## Non provato
- La versione 0.1.7, che cambia un solo esempio nella skill.
- Le richieste di due casi, `normale` e `dato-non-disponibile`, sostituite con argomenti nuovi.
- La skill caricata su claude.ai.

## Come ripetere le prove
`eco prova ricercatore --solo-piano` mostra i casi senza spendere nulla. Senza `--solo-piano` le prove consumano il tuo piano Claude: il comando chiede conferma.
