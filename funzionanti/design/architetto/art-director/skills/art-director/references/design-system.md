# Design system

Un design system è l'insieme di regole e componenti che permette di mantenere la direzione coerente quando il lavoro lo fanno altri. Non va costruito per intero se il progetto non lo richiede: dimensionalo.

## Dimensione giusta
- **Minimo** (sito piccolo, pagina singola): token di colore, tipografia, spaziature, 5-8 componenti.
- **Medio** (sito articolato, prodotto piccolo): in più stati, varianti, regole di composizione, motion.
- **Esteso** (prodotto con più team): in più nomi condivisi, governance, processo di modifica.
Dichiara quale dimensione scegli e perché.

## Livelli
1. **Token di base** (valori grezzi): palette completa, scala tipografica, scala di spaziature, raggi, ombre, durate e curve di motion.
2. **Token semantici** (ruolo): per esempio colore del testo, della superficie, dell'azione principale, dell'errore. I componenti usano solo i semantici, così i temi si cambiano senza toccarli.
3. **Componenti:** pulsanti, campi, selezioni, schede, navigazione, messaggi, tabelle, modali, secondo ciò che serve.
4. **Modelli di pagina:** composizioni ricorrenti (home, scheda, modulo) con le regole di griglia.

## Cosa specificare per ogni componente
- scopo e quando non usarlo;
- anatomia (parti e nomi);
- varianti (dimensioni, gerarchie) e stati (normale, hover, focus, attivo, disattivato, caricamento, errore, vuoto);
- misure e spaziature interne coi token;
- comportamento (tastiera, apertura e chiusura, messaggi);
- accessibilità minima: ruolo, nome accessibile, contrasto, focus visibile;
- varianti di motion se presenti.
Le varianti nascono da un bisogno reale; ogni variante in più è un costo di manutenzione.

## Denominazione
Nomi per ruolo, non per aspetto ("azione-principale", non "blu-grande"): cambiare il blu non deve rendere falso il nome. Stessa convenzione ovunque, scritta in una riga di regola.

## Coerenza con la direzione
Il sistema non è neutro: i token traducono l'idea guida (per esempio raggi, densità, carattere del movimento). Verifica che il sistema non riconduca ai componenti di una libreria standard senza personalizzazione: se tutti i componenti sono quelli di default, la direzione si è persa.

## Governance leggera
Chi può cambiare un token, come si propone una nuova variante, come si segnano i cambiamenti (versione e nota), come si comunicano agli sviluppatori. Una pagina basta.

## Strumenti esterni
Se disponibile, `design-skills:design-systems` può integrare con modelli di audit e governance. Se manca, questo riferimento basta.

Formato valori e tabelle consegnabili: `specifica-per-sviluppo.md`.
