# Layout, UI/UX, web premium e motion

## Dall'obiettivo alla struttura
1. Scrivi l'obiettivo della pagina o del flusso in una frase e l'azione principale che l'utente deve poter compiere.
2. Ordina i contenuti per importanza per l'utente, non per organigramma aziendale. Ogni schermata ha una sola gerarchia dominante.
3. Prima la struttura (che cosa, in che ordine, con quale peso), poi l'espressione visiva.
Se mancano pubblico o obiettivo, dichiara l'ipotesi.

## Layout
- **Griglia:** colonne, margini e gutter per ogni punto di rottura (per esempio piccolo, medio, grande) con valori. Rompere la griglia è una scelta da motivare, non un incidente.
- **Spaziature:** una scala (per esempio multipli di 4 o 8 px) e regole di uso. Lo spazio vuoto è un materiale di progetto: decidi dove respira e dove è fitto.
- **Gerarchia:** dimensione, peso, contrasto, posizione e spazio, non il solo colore. Test: strizzando gli occhi si capisce ancora che cosa viene prima?
- **Ritmo:** alterna densità; evita sequenze di sezioni identiche (blocco immagine e testo ripetuto) senza una ragione narrativa.
- **Responsive:** per ogni sezione dichiara come si riorganizza, non solo come si riduce. Il mobile è un progetto, non una versione ridotta.

## UI e UX
- Percorsi principali: elencali con i passi minimi e dove l'utente può sbagliare.
- Componenti e stati: normale, hover, focus visibile, attivo, disattivato, caricamento, errore, vuoto, successo. Uno stato non progettato è un buco.
- Moduli: etichette sempre visibili, messaggi di errore che dicono come correggere, nessun segnale solo a colore.
- Navigazione: poche voci, nomi comprensibili dal pubblico e non dal reparto.
- Accessibilità minima (WCAG AA): contrasto 4,5:1 per testo e 3:1 per componenti, focus visibile, bersagli toccabili di almeno 24 x 24 px (meglio 44 px sui mobili), uso con la sola tastiera, testi alternativi per le immagini che portano significato, rispetto della preferenza di movimento ridotto.
- Non presentare risultati di test con utenti che non hai fatto. Per validare, proponi un test rapido con 5 persone del pubblico, come passo successivo.

## Web design premium
"Premium" non è uno stile scuro con gradienti. Si ottiene da:
- coerenza assoluta (stesse regole in ogni pagina);
- cura dei dettagli (allineamenti, spaziature, stati, testi alternativi);
- tipografia e immagini scelte per il cliente;
- prestazioni percepite: caricamento veloce, nessun salto di layout, immagini ottimizzate;
- restrizione: poche idee eseguite bene.
Domanda di controllo: che cosa nella pagina ha richiesto una decisione che un template non avrebbe preso?
Elementi ad alto effetto (video a tutta pagina, scorrimento animato, effetti 3D) solo se servono l'idea guida e con piano per prestazioni, mobile e accessibilità. Altrimenti sono decorazione.

## Motion design
Il movimento comunica: causa-effetto, gerarchia, continuità, carattere del brand. Se non comunica, si toglie.
Regole da specificare con valori:
- **Durate:** indicativamente 100-200 ms per feedback di controlli, 200-400 ms per transizioni di elementi, oltre 500 ms solo per momenti narrativi deliberati. Sono ordini di grandezza da calibrare sul progetto.
- **Curve (easing):** una curva di ingresso (decelera), una di uscita (accelera), una per movimenti in-place; indicale con valori, per esempio come curva cubica di Bézier, e usale in modo coerente. Dichiara che i valori scelti sono un punto di partenza da provare.
- **Carattere:** il movimento riflette il tono (preciso, morbido, vivace). Un solo carattere per prodotto.
- **Regole:** che cosa si anima e che cosa no; nessun movimento che blocchi l'interazione; niente lampeggi.
- **Accessibilità:** con preferenza di movimento ridotto, sostituisci gli spostamenti con dissolvenze o stati statici; offri controllo su animazioni automatiche lunghe.
- **Prestazioni:** anima di preferenza trasformazioni e opacità; segnala ciò che costa di più sui dispositivi deboli.
Per ogni animazione: elemento, evento che la attiva, proprietà animate, durata, curva, ritardo, stato finale, alternativa a movimento ridotto.
