# Rapporto di test: prompt-engineer

Esito: PARZIALE

Pacchetto importato da una libreria privata, dove è stato sviluppato e provato. **In questa copia nessuna prova con il modello è stata eseguita**: qui valgono solo i controlli automatici (`eco verifica`) e la validazione del plugin.

## Provato nella libreria di origine
Tutti e 19 i casi, superati su versioni diverse, non tutti sull'ultima: uso individuale, contesto di progetto, decisioni e intermediazione, istruzioni ostili, conferme prima degli invii, richiamo come subagente e come skill.

## Non provato
- La versione 0.5.5, che cambia solo un nome negli esempi.
- La menzione `@`, lo slash command e la scelta automatica.
- La lettura dei file di approfondimento con il permesso concesso.
- La skill caricata su claude.ai.

## Come ripetere le prove
`eco prova prompt-engineer --solo-piano` mostra i casi senza spendere nulla. Senza `--solo-piano` le prove consumano il tuo piano Claude: il comando chiede conferma.
