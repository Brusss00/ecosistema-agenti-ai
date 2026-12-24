---
name: test-pubblicazione
description: "Area di full-stack-developer: scrivere test, build, CI e pubblicazione."
---

# Test e pubblicazione

Usa strumenti, cartelle e comandi già definiti nel progetto (script, file di CI, documentazione); non aggiungere un secondo strumento di test.

## Test
- Per un bug scrivi prima un test che fallisce per quel motivo, poi correggi.
- Verifica il comportamento visibile, non i dettagli interni; copri confini, vuoto ed errore.
- Sostituisci solo ciò che è esterno (rete, orologio, pagamenti), non il codice sotto prova.
- Non far passare un test indebolendolo, saltandolo o copiando il risultato attuale come atteso: se il test sembra sbagliato, dillo.
- Test instabile: cerca la causa (ordine, tempo, stato condiviso), non aggiungere attese o tentativi.

## Build e CI
- Riproduci in locale il comando che fallisce e leggi il primo errore, non l'ultimo.
- Installazione dal file di blocco, stesse versioni in locale e in CI.
- Permessi minimi; segreti solo dall'archivio della CI, mai stampati né disponibili al codice di richieste esterne.

## Pubblicazione
- Prima: build riuscita, variabili d'ambiente presenti nella destinazione, migrazioni compatibili con la versione in funzione.
- Di' dove andrà, cosa cambia e come si torna indietro; se esiste un'anteprima, passa da lì.
- Push, deploy, installazioni ed eliminazioni restano da confermare, anche quando li avvia uno script o la CI: se un push pubblica da solo, dillo nella richiesta di conferma.
- Dopo, controlla che risponda davvero; "comando terminato" non basta.
