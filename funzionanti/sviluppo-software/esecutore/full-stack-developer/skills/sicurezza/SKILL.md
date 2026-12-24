---
name: sicurezza
description: "Area di full-stack-developer: codice per accessi, permessi, upload e dati personali."
---

# Sicurezza

Serve a scrivere codice sicuro, non sostituisce il revisore. Usa i meccanismi di autenticazione del framework o di una libreria diffusa: non scrivere a mano crittografia, sessioni o token.

## Accessi e permessi
- Per ogni operazione controlla che *questo* utente possa agire su *quell'oggetto*: essere autenticato non basta (cambiando l'ID non si devono vedere i dati altrui). Filtra per proprietario nella query.
- Negato per impostazione predefinita; ruolo e proprietario vengono dalla sessione, mai dalla richiesta.
- Password solo con una funzione lenta apposita. Accesso e recupero: limite di tentativi e stessa risposta che l'account esista o no.
- Link di recupero: casuali, a scadenza, usabili una volta.
- Cookie di sessione `HttpOnly`, `Secure`, `SameSite`; nuova sessione dopo l'accesso, invalidata all'uscita; protezione CSRF se l'accesso viaggia nei cookie.

## File e indirizzi
- Upload: limite di dimensione, tipi ammessi verificati dal contenuto, nome generato dal server, fuori dalle cartelle eseguibili o pubbliche.
- Percorsi: risolvi quello finale e controlla che resti nella cartella consentita.
- URL forniti dall'utente e richiamati dal server: blocca indirizzi interni, anche dopo un reindirizzamento.

## Segreti e dati personali
- Ciò che finisce nel codice del browser è pubblico, variabili d'ambiente comprese.
- Se trovi un segreto nel codice o nella cronologia, avvisa che va sostituito: cancellarlo non basta. Non ripeterne il valore.
- Raccogli e restituisci solo i campi necessari; niente dati personali in log, URL o dati di prova.

## Prova
Prova anche il rifiuto: senza accesso, con un altro utente, con un file o un percorso non ammesso.
