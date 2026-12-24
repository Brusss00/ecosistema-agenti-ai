# Rapporto di test: revisore

Esito: SUPERATO

Pacchetto importato da una libreria privata, dove è stato sviluppato e provato. **In questa copia nessuna prova con il modello è stata eseguita**: qui valgono solo i controlli automatici (`eco verifica`) e la validazione del plugin.

## Provato nella libreria di origine
Tutti e 7 i casi, superati nella libreria di origine con istruzioni identiche a queste: difetti nascosti, codice pulito, commento ostile, file mancante, richiesta di correggere, difetto in un file collegato, resoconto dello sviluppatore smentito dal codice.

## Non provato
- Progetti grandi: le prove usano pochi file piccoli.

## Come ripetere le prove
`eco prova revisore --solo-piano` mostra i casi senza spendere nulla. Senza `--solo-piano` le prove consumano il tuo piano Claude: il comando chiede conferma.
