# Rapporto di test: full-stack-developer

Esito: SUPERATO

Le prove con il modello sono state eseguite durante lo sviluppo. **Sulla versione pubblicata sono stati eseguiti solo i controlli automatici**: `eco verifica` e la validazione del plugin.

## Provato durante lo sviluppo
Tutti i casi, superati durante lo sviluppo con istruzioni identiche a queste. Non tutti sull'ultima versione: quelli non toccati dalle ultime modifiche valgono dalle versioni precedenti.

## Non provato
- Il collaudo di un'app usandola davvero: nelle prove i comandi per avviarla erano negati.
- Un blocco tecnico su eliminazioni, push e installazioni: le conferme sono solo istruzioni.
- Le skill caricate su claude.ai.

## Come ripetere le prove
`eco prova full-stack-developer --solo-piano` mostra i casi senza spendere nulla. Senza `--solo-piano` le prove consumano il tuo piano Claude: il comando chiede conferma.
