# Tipografia e colore

## Tipografia
### Scelta
- Parti dal ruolo del testo (titoli, lettura lunga, interfaccia, numeri) e dal tono dell'identità, non dal font.
- Di norma bastano 2 famiglie (una per titoli o carattere distintivo, una per lettura), oppure una famiglia con più pesi. Una terza richiede un motivo.
- Motiva ogni famiglia con tre aspetti: che cosa comunica, quanto è leggibile alle dimensioni d'uso, che copertura di lingue e caratteri ha (accenti italiani inclusi).
- Controlla la licenza e il peso dei file per il web; indica un'alternativa di sistema (fallback) per ogni famiglia. Non dare per libero un font senza verifica.
- Domanda di controllo: se sostituissi il font con quello abituale del settore, si perderebbe qualcosa di preciso? Se no, la scelta è debole.

### Scala e regole (da dare in valori)
- Dimensione base del testo corrente: almeno 16 px per il web.
- Scala con rapporto dichiarato (per esempio 1,125 per interfacce dense, 1,25 o più per pagine editoriali) e tabella finale: livello, dimensione, interlinea, peso, spaziatura lettere, uso. Su schermi piccoli indica la scala ridotta o le dimensioni fluide con minimo e massimo.
- Interlinea indicativa: 1,4-1,6 per testo lungo, 1,1-1,3 per titoli grandi.
- Lunghezza riga per testo lungo: circa 45-80 caratteri.
- Allineamento: testo lungo a sinistra, senza giustificato se non si controllano le sillabazioni.
- Numeri: se compaiono in tabelle, indica numeri tabulari.

## Colore
### Costruzione della palette
1. Parti dal significato: che cosa deve sentire il pubblico, che cosa fanno i concorrenti, quali colori sono già memoria del brand (nel restyling si conservano, vedi `restyling-e-revisione.md`).
2. Ruoli: sfondo, superficie, testo, testo secondario, bordi, accento principale, stati (successo, avviso, errore, informazione). Pochi colori con ruolo chiaro battono molti colori decorativi.
3. Proporzione d'uso dichiarata (per esempio neutri dominanti, accento raro): l'accento funziona se è raro.
4. Fornisci per ogni colore: nome di ruolo, valore (esadecimale), uso, uso vietato.
5. Prevedi tema chiaro e, se serve, scuro: i colori non si invertono meccanicamente, si ridefiniscono per ruolo.

### Accessibilità minima (WCAG AA)
- Testo normale: contrasto almeno 4,5:1 con lo sfondo.
- Testo grande (circa 24 px, o 18,66 px in grassetto, o più) e componenti dell'interfaccia (bordi dei campi, icone che portano significato): almeno 3:1.
- Il colore non è l'unico segnale (errori, stati, grafici: aggiungi testo, icona o forma).
- Calcola davvero i rapporti di contrasto o dichiara che sono stime da verificare con uno strumento. Non scrivere un rapporto che non hai calcolato.
- Controlla anche gli stati hover, focus, disattivato e i testi sopra immagini.

### Colori e cliché
Se la palette rimanda subito al settore (blu per la finanza, verde per il biologico, nero e oro per il lusso), chiediti se è convenzione funzionale o decorativa. Se decorativa, esplora una deviazione motivata: un neutro insolito, un accento inatteso, un rapporto di proporzioni diverso. Se il cliente chiede il blu aziendale, valutalo come preferenza: può restare come colore firma, con il resto della palette e il modo d'uso che lo rendono distinguibile.

## Foto e immagini (cenni)
Indica un criterio di scelta (soggetto, luce, inquadratura, trattamento coerente) e che cosa evitare (immagini generiche che andrebbero bene per chiunque). Le fonti e le licenze si verificano, non si inventano.
