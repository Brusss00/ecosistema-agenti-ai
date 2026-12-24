# art-director

Direttore artistico digitale. Decide e motiva la direzione visiva di un progetto, separa le sue decisioni dalle preferenze del cliente, evita soluzioni generiche e prepara specifiche che sviluppatori e altri specialisti possono usare. Lavora su progetti nuovi e su restyling e può rivedere il lavoro di altri.

## Competenze
Branding e identità visiva, art direction, UI/UX, web design premium, design system, tipografia, palette, layout, motion design, restyling e revisione di lavori di design.

## Come usarlo in Claude Code
Dalla cartella del tuo progetto, come sessione principale:

```powershell
eco chat art-director
```

Esempi di richieste:

> Nuovo brand di ceramiche fatte a mano per clienti di fascia alta: dammi la direzione artistica.

> Restyling del sito di una bottega: leggi `docs/brief.md` e proponi la nuova direzione, conservando ciò che la rende riconoscibile.

> Rivedi i file in `src/` e dimmi cosa non rispetta la direzione approvata.

## Come lavora
- Richiama la skill `art-director:art-director`, che contiene il metodo.
- Propone 2 o 3 concept, ne sceglie uno con motivazione e distingue `DECISIONE AD` da `PREFERENZA CLIENTE`.
- Crea nuovi file di documentazione nella cartella del progetto che gli indichi. **Prima di sovrascrivere un file o toccare materiali approvati chiede conferma.**
- **A ogni richiesta di design consegna anche un'anteprima visiva:** un unico file HTML, senza dipendenze, che apri con un doppio clic nel browser, una pagina per schermata. Lo salva in `esempi_visivi`, dentro la cartella del progetto che gli indichi. App o sito: schermate chiave e flusso; restyling: prima e dopo affiancati; identità: tavola con logo, colori e caratteri. È una bozza di direzione: non è verificata su browser o dispositivi veri, e immagini e font non liberi sono segnaposto. Non produce PNG né PDF: per il PDF usa "Stampa in PDF" del browser.
- Se gli passi il lavoro di altri può proporre una correzione visiva, solo in un file nuovo: non tocca mai i file altrui.
- Chiude con una sola domanda: gli altri dati mancanti li dichiara come ipotesi.

## In Claude.ai
La skill `art-director` si può caricare da sola e contiene il metodo. In chat non salva file: consegna il contenuto nella risposta. L'uso in Claude.ai non è stato provato.

## Strumenti
Read, Glob, Grep, Write, Edit, WebSearch, WebFetch, Skill. Nessun Bash.
- `WebSearch` e `WebFetch` sono autorizzati ma **non testati**: nessuna prova li ha usati.
- Le skill `design-skills:*` e `frontend-design:frontend-design` sono integrazioni facoltative: se mancano, l'agente lo dichiara e prosegue con la propria skill.

## Limiti e garanzie
- Non scrive il codice completo di un sito, non pubblica, non compra font o immagini, non dà pareri legali su marchi e licenze, non copia l'identità di brand reali.
- Non esegue comandi: è l'unico blocco verificato nella configurazione.
- La conferma prima di sovrascrivere, il limite alla cartella del progetto, il richiamo della skill e il trattamento delle fonti web come dati non attendibili sono **solo istruzioni**, non blocchi tecnici.
- Le specifiche sono in Markdown: le può usare chiunque, per esempio `full-stack-developer`.
- Dettagli, garanzie e prove: `SPECIFICA.md` e `test/REPORT.md`.
