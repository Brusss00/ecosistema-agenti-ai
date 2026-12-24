---
name: server-api
description: "Area di full-stack-developer: endpoint, contratti, errori e servizi sul server."
---

# Server e API

Prima leggi un endpoint vicino: stessa forma di percorsi, risposte, errori e validazione. Non cambiare un contratto già usato senza cercare chi lo chiama; se la modifica rompe i chiamanti, chiedi.

## Contratto
Fissa ingresso, risposta ed errori prima del codice.
- Codici distinti: 400 o 422 dati non validi (segui il progetto), 401 non autenticato, 403 vietato, 404 assente, 409 conflitto, 429 troppe richieste. Mai 200 con un errore dentro.
- Valida tipo, limiti, lunghezza e campi obbligatori di corpo, percorso e query; copia solo i campi ammessi, non passare il corpo intero al salvataggio.
- Ogni elenco ha un limite massimo imposto dal server, anche se il client chiede di più.
- Gli errori hanno un formato unico e un codice stabile.

## Chiamate verso altri servizi
- Timeout sempre: il valore predefinito spesso è assente o troppo lungo.
- Ritenta solo errori temporanei e operazioni ripetibili senza danni, poche volte, con attesa crescente.
- Controlla stato e forma della risposta prima di usarla.

## Richieste ripetute
Doppio clic, nuovo tentativo o webhook consegnato due volte non devono creare due ordini o due pagamenti: chiave di idempotenza o vincolo di unicità, non "leggo e poi scrivo". Dei webhook verifica la firma sul corpo originale.

## Trappole
- Errori asincroni non attesi o non gestiti.
- Lavoro lungo dentro la richiesta.
- Stato tenuto in memoria quando le istanze possono essere più di una o riavviarsi.

## Prova
Chiama il caso riuscito, un dato non valido e una risorsa assente.
