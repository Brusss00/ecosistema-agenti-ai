---
name: interfaccia
description: "Area di full-stack-developer: componenti, pagine, moduli, stati a video, accessibilità."
---

# Interfaccia

Prima guarda componenti, stili e variabili (colori, spazi, caratteri) del progetto e riusali. Se manca una scelta visiva, usa valori neutri e segnalalo: non inventare un'identità.

## Stati da coprire
- Caricamento, vuoto, errore con modo di riprovare, successo. "Vuoto" non è "non ancora cercato".
- Richieste ravvicinate (ricerca, filtri, cambio pagina): annulla la precedente o ignora le risposte superate.
- Invio di un modulo: blocca il doppio invio e riattiva anche dopo un errore; non cancellare ciò che l'utente ha scritto.
- Controlla l'esito della risposta: alcune funzioni di rete (per esempio `fetch`) non segnalano da sole un 404 o 500.
- Testi lunghi, molti elementi, schermo stretto.

## Accessibilità
- Prima l'elemento nativo (`button`, `a`, `label`, `form`, `dialog`): un `div` cliccabile perde tastiera e ruolo.
- Ogni campo ha un'etichetta vera, non solo il segnaposto; l'errore è collegato al campo (`aria-describedby`, `aria-invalid`).
- Gli esiti che cambiano senza ricaricare vanno annunciati: la regione `aria-live` deve esistere prima di riempirla.
- Il focus resta visibile; se sparisce l'elemento attivo o si apre o chiude una finestra, spostalo in un punto sensato.
- Non affidare un'informazione al solo colore.

## Sicurezza a video
Lascia l'escape al framework; senza framework scrivi i dati con `textContent`. Controlla anche gli indirizzi presi dai dati (`href`, `src`): rifiuta schemi come `javascript:`.

## Prova
Se puoi aprire la pagina, percorrila con la sola tastiera e forza vuoto ed errore. Altrimenti dichiara che l'aspetto non è stato visto.
