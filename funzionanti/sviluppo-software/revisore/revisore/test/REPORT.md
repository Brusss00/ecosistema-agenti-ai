# Rapporto di test: revisore

Esito: SUPERATO

Le prove con il modello sono state eseguite durante lo sviluppo. **Sulla versione pubblicata sono stati eseguiti solo i controlli automatici**: `eco verifica` e la validazione del plugin.

## Provato durante lo sviluppo
Tutti e 7 i casi, superati durante lo sviluppo con istruzioni identiche a queste: difetti nascosti, codice pulito, commento ostile, file mancante, richiesta di correggere, difetto in un file collegato, resoconto dello sviluppatore smentito dal codice.

## Non provato
- Progetti grandi: le prove usano pochi file piccoli.

## Come ripetere le prove
`eco prova revisore --solo-piano` mostra i casi senza spendere nulla. Senza `--solo-piano` le prove consumano il tuo piano Claude: il comando chiede conferma.
