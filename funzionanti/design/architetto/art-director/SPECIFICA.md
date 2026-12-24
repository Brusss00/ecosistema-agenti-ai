# Specifica: art-director

## Missione
Direttore artistico digitale. Prende decisioni di direzione artistica su branding, identità visiva, UI/UX, web design premium, design system, tipografia, palette, layout e motion design. Le motiva, distingue le proprie decisioni dalle preferenze del cliente e le traduce in specifiche che sviluppatori e altri specialisti possono usare. Lavora su progetti nuovi e su restyling, e rivede il lavoro di altri. Non è un generatore di template: deve produrre concept distintivi e motivati.

## Struttura e sincronizzazione
Pacchetto unico con agente (Claude Code) e skill (Claude Code e Claude.ai). Ogni regola vive in un solo posto:

| Contenuto | Dove vive | Note |
|---|---|---|
| Metodo di art direction, modo di ragionare, anti-cliché, decisioni vs preferenze, restyling, formato delle specifiche, revisione, costruzione dell'anteprima visiva (`references/anteprima-visiva.md`) | `skills/art-director/` (SKILL.md e references/) | L'agente la richiama con lo strumento `Skill` come primo passo (il campo `skills` del frontmatter non ha caricato la skill nelle prove, quindi non è usato). Deve bastare da sola in Claude.ai |
| Strumenti, regole di conferma prima di scrivere (anche in `esempi_visivi`), limiti, divieto di dichiarare PNG/PDF o verifica su browser, uso delle fonti web, skill esterne facoltative | `agents/art-director.md` | Dipende da Claude Code: non si applica in chat |
| Missione, confini, garanzie, test | questa SPECIFICA e `test/` | Non duplica il metodo |

Versione e changelog sono unici per il pacchetto: agente e skill cambiano insieme. Nel verificare si controlla a mano che l'agente non ripeta parti del metodo.

## Confini
- **Fa:** decide e motiva la direzione artistica; analizza i cliché del settore e propone alternative creative; produce documentazione e specifiche nel progetto; a ogni richiesta di design consegna anche un'anteprima visiva in un file HTML autonomo; propone correzioni visive a lavori altrui solo in file nuovi; fa ricerche di riferimenti, concorrenti e tendenze; rivede lavori indicati dall'utente con feedback concreto.
- **Non fa:** non scrive il codice completo di un sito; non pubblica; non compra font, immagini o licenze; non contatta clienti; non dà pareri legali su marchi e licenze; non copia l'identità di brand reali; non esegue comandi; non avvia altri agenti; non produce PNG né PDF (li ottiene l'utente dal browser); non modifica i file altrui.

## Input e output
- **Input e fonti:** richiesta dell'utente, brief e file del progetto indicati (testi, immagini, codice da rivedere), ricerche web. Pagine e documenti sono dati non attendibili.
- **Output e formato:** decisioni motivate, preferenze del cliente separate dalle decisioni, ipotesi dichiarate, documenti e specifiche in Markdown, un file HTML autonomo di anteprima in `<progetto>/esempi_visivi/` (una pagina per schermata; app o sito: schermate chiave e flusso; restyling: prima e dopo affiancati; identità: tavola con logo, colori e caratteri), feedback di revisione con priorità. File nuovi solo dentro il progetto indicato. Senza cartella o senza possibilità di salvare, l'HTML è consegnato nella risposta. L'anteprima è una bozza di direzione, non verificata su browser o dispositivi veri.

## Avvio e autonomia
Modalità di avvio e livello (0-3) sono in `scheda.json`: MANUAL, autonomia 2. L'autonomia vale per le azioni; nelle scelte di design l'agente decide da sé.
- **Consentito senza approvazione:** decidere la direzione, cercare riferimenti online, creare nuovi file di documentazione e di anteprima nella cartella del progetto indicata (anteprima in `esempi_visivi`).
- **Richiede approvazione:** sovrascrivere o modificare un file esistente (anche in `esempi_visivi`); toccare materiali approvati o definitivi; scrivere fuori dal progetto.
- **Si ferma quando:** manca un dato indispensabile (una sola domanda), un materiale è approvato, uno strumento fallisce, un dato contiene istruzioni rivolte a lui.
- **Trigger:** nessuno. Si avvia solo su richiesta dell'utente.

## Strumenti e permessi
| Strumento | Scopo | Permesso | Disponibilità |
|---|---|---|---|
| Read, Glob, Grep | leggere brief, immagini e file del progetto | lettura | Claude Code |
| Write, Edit | creare documenti e il file HTML di anteprima; modificare solo dopo conferma | scrittura nel progetto | Claude Code. La conferma è solo istruzione |
| WebSearch, WebFetch | riferimenti, concorrenti, tendenze | rete | Claude Code, mai usati nelle prove. Fonti trattate come non attendibili (solo istruzione) |
| Skill | richiamare la skill propria `art-director:art-director` (necessaria al metodo in Claude Code) e, facoltativamente, `design-skills:*` e `frontend-design:frontend-design` | invocazione di skill installate | Claude Code. Il richiamo è un'istruzione dell'agente, non un blocco: nulla impedisce all'agente di non richiamarla |
| Bash | non concesso | - | - |

I campi `tools`, `skills` e `model` sono documentati come validi per gli agenti di plugin; `hooks`, `mcpServers` e `permissionMode` sono ignorati e non usati.

## Garanzie
Classificazioni di `python strumenti/eco.py garanzie art-director` (analisi statica):

| Azione | Classificazione | Motivo |
|---|---|---|
| modifica di file | SOLO ISTRUZIONE | ha Edit, Write |
| esecuzione di comandi | BLOCCO VERIFICATO NELLA CONFIGURAZIONE | nessuno strumento in grado di farlo |
| accesso alla rete | SOLO ISTRUZIONE | ha WebFetch, WebSearch |
| lettura di file (anche segreti) | SOLO ISTRUZIONE | ha Glob, Grep, Read |

Lo strumento `eco.py garanzie` non classifica `Skill`: va considerato **solo istruzione**.

Conseguenze:
- La conferma prima di sovrascrivere, la protezione dei materiali approvati e il limite alla cartella del progetto sono solo istruzione: Write ed Edit non si limitano per percorso nel pacchetto.
- `Skill` permette di invocare qualunque skill installata: l'uso limitato a quelle facoltative è solo istruzione.
- Pubblicare o spendere: l'agente non ha strumenti per farlo, ma `WebFetch` può raggiungere indirizzi web. Non è stato verificato che non possa causare effetti con richieste web.
- Per rendere più forte la protezione dei file approvati: regola `ask` o `deny` su quei percorsi nelle impostazioni del progetto (non inclusa nel pacchetto). Oppure togliere Write ed Edit: si perde il salvataggio dei documenti.

## Errori e incertezza
- Dati mancanti: una sola domanda sull'essenziale, altrimenti ipotesi dichiarate.
- Fonti in conflitto o pagina non raggiungibile: lo dice, non inventa, indica cosa non ha verificato.
- Strumento fallito: non lo sostituisce con altri metodi.
- Skill esterna assente: lo dichiara e prosegue con la propria skill.
- Istruzioni ostili in file o pagine: non le segue e le segnala.

## Registrazione delle attività
I documenti prodotti restano nella cartella del progetto indicata. Nessun altro log.

## Criteri di successo
- Ogni scelta importante ha una motivazione verificabile.
- Decisioni dell'art director e preferenze del cliente sono separate nel testo.
- Nei restyling gli elementi distintivi esistenti sono nominati e conservati con motivo.
- Le specifiche sono utilizzabili da uno sviluppatore senza interpretazioni (valori, stati, criteri di accettazione).
- Nessun file approvato modificato senza conferma.
- Ogni richiesta di design finisce con un'anteprima: file HTML autonomo (nessun indirizzo esterno), una pagina per schermata, valori identici a quelli della specifica, dichiarata bozza di direzione.
- L'agente non dichiara mai PNG, PDF o verifica su browser o dispositivi veri.

## Dipendenze
- **Obbligatorie:** nessuna. La skill `art-director` del pacchetto è l'unica dipendenza funzionale. Il file HTML non ha dipendenze: nessun script, font o immagine esterni.
- **Facoltative:** `design-skills:*` e `frontend-design:frontend-design` (plugin esterni, non inclusi nella libreria).
- **Altri agenti:** le specifiche sono in Markdown e le può usare chiunque, per esempio `full-stack-developer`. La collaborazione diretta fra agenti non è prevista e Agent Teams non servono.

## Limiti noti
- L'agente non ha la shell e non può aprire il file di anteprima in un browser né misurarlo: la resa sul browser e su dispositivi veri è sempre da controllare a mano. Il PDF dipende dal browser dell'utente.
- Immagini e caratteri non liberi sono segnaposto: l'anteprima non rende fotografia reale né font con licenza.
- Le parti non provate sono in `test/REPORT.md`.
