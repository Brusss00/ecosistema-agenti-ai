---
name: dati
description: "Area di full-stack-developer: schema, query, migrazioni e database."
---

# Dati

Prima individua database, versione, schema attuale e strumento di migrazione del progetto. Modifica lo schema con una nuova migrazione, mai riscrivendone una già applicata.

## Schema
- Le regole che devono valere sempre stanno nel database (obbligatorio, unico, chiave esterna, controllo): il solo codice non regge a scritture contemporanee.
- Importi in decimali esatti o centesimi interi, non in virgola mobile; istanti con fuso definito (di norma UTC).
- Decidi cosa succede ai figli quando si elimina il padre.

## Query
- Seleziona le colonne che servono; pagina con un ordine stabile.
- Niente query dentro un ciclo: unisci o carica in blocco.
- Indici per filtri, ordinamenti e unioni reali; su tabelle grandi guarda il piano di esecuzione.
- Scritture che devono riuscire insieme: una transazione. Contatori e disponibilità: aggiornamento atomico o blocco, non leggi-calcola-scrivi.
- Nomi di colonne e direzione dell'ordinamento non si parametrizzano: sceglili da un elenco fisso.

## Migrazioni su dati esistenti
- Conta prima le righe coinvolte e quelle che violano il nuovo vincolo.
- Colonna obbligatoria, rinomina o cambio di tipo: a passi (aggiungi, riempi, sposta il codice, poi togli), così la versione vecchia continua a funzionare.
- Controlla se l'operazione blocca la tabella.
- Prima di eseguire su un database con dati veri una migrazione, `DELETE`, `DROP` o `TRUNCATE`: mostra cosa cambia, indica backup e ritorno indietro e chiedi conferma. `UPDATE` e `DELETE` si provano prima come `SELECT`.

## Prova
Applica la migrazione su un database di prova, non su quello reale.
