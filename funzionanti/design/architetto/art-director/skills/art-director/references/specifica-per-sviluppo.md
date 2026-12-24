# Specifica per lo sviluppo

Obiettivo: dare al Senior Web Developer o ad altri specialisti ciò che serve per realizzare la direzione senza interpretarla. Si consegnano valori, regole e criteri verificabili. Non si scrive il codice completo del sito: frammenti brevi (per esempio un elenco di variabili) sono accettabili solo come illustrazione del formato.

## Struttura della specifica
1. **Sintesi della direzione:** idea guida, 3 attributi, che cosa non deve succedere.
2. **Ambito e priorità:** pagine e componenti coperti, ordine di realizzazione, che cosa è fuori ambito.
3. **Token** (tabelle):
   - colore: nome di ruolo, valore, uso, uso vietato, rapporto di contrasto verificato con lo sfondo previsto;
   - tipografia: famiglia, fallback, peso, dimensione, interlinea, spaziatura lettere, uso, per ogni livello e punto di rottura;
   - spaziature, raggi, ombre, bordi: scala con valori;
   - motion: nome, durata, curva, uso.
4. **Griglia e layout:** colonne, margini, gutter, larghezza massima, punti di rottura, regole di riorganizzazione per sezione.
5. **Componenti:** per ognuno anatomia, varianti, stati, misure coi token, comportamento (vedi `design-system.md`).
6. **Motion:** per ogni animazione elemento, evento, proprietà, durata, curva, ritardo, stato finale, alternativa a movimento ridotto (vedi `layout-ui-ux-e-motion.md`).
7. **Immagini e asset:** formati, proporzioni, trattamento, testi alternativi, licenze da verificare e a carico di chi.
8. **Accessibilità minima (WCAG AA):** contrasto, focus visibile, uso da tastiera, bersagli adeguati, etichette dei campi, movimento ridotto, struttura dei titoli.
9. **Criteri di accettazione.**
10. **Ipotesi, rischi, punti aperti.**

## Criteri di accettazione verificabili
Ogni criterio ha un modo di controllo che una persona terza può eseguire. Formato:
- "Il testo corrente è 16 px con interlinea 1,5 su tutti i punti di rottura" (si misura).
- "Il contrasto fra testo secondario e sfondo è almeno 4,5:1" (si calcola con uno strumento).
- "Tutti gli elementi interattivi mostrano un focus visibile con tastiera" (si prova).
- "Il pulsante principale ha 6 stati definiti e implementati" (si conta).
- "Con movimento ridotto attivo, nessun elemento si sposta" (si prova).
Evita criteri non misurabili come "elegante", "moderno", "pulito". Se un aspetto è di gusto, descrivilo con regole osservabili (rapporto di scala, spazio minimo, numero di pesi tipografici).

## Esempio della forma dei valori
Illustrativo, da non copiare come contenuto:

| Token | Valore | Uso |
|---|---|---|
| testo-primario | #1A1A1A su sfondo #FAFAF7 | testo corrente |
| titolo-1 | 40/44, peso 700, -0,5% lettere | titolo di pagina, da 768 px in su |
| movimento-ingresso | 280 ms, cubic-bezier(0.2, 0, 0, 1) | comparsa di pannelli |

I valori reali vanno scelti per il progetto. Quelli che non hai verificato (contrasti, prestazioni) li segni come "da verificare".

## Comunicazione con gli specialisti
- Un solo documento di verità, con versione e data; i cambiamenti si annotano.
- Se lo sviluppatore propone un'alternativa tecnica, valutala sul criterio: preserva l'intento? In caso di dubbio chiedi un confronto, non vietare in blocco.
- Per altri specialisti (copy, fotografia, motion, front-end) separa le istruzioni per ciascuno, con lo stesso nucleo di direzione.
- Se è disponibile `design-skills:ux-writing`, può aiutare per i testi dell'interfaccia; altrimenti indica solo tono e vincoli.

## Consegna e file
Se puoi salvare file, controlla se il file esiste e chiedi conferma prima di sovrascrivere o toccare materiali approvati; proponi una nuova versione separata. Se non puoi salvare, consegna la specifica nella risposta, senza promettere di averla salvata.
