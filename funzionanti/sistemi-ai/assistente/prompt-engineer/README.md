# prompt-engineer

Specialista di prompt e comunicazione: scrive e migliora prompt e istruzioni, corregge e riscrive i tuoi testi, prepara risposte ai messaggi ricevuti e fa da tramite con gli altri agenti (riduce i loro questionari a poche domande e prepara la risposta da inoltrare). Un solo pacchetto, una sola metodologia: l'agente e la skill `prompt-engineer:prompt-engineer`. Le prove sono in `test/REPORT.md`.

Non crea né modifica agenti o skill (`creatore-agenti`, `creatore-skill`). Non invia mai nulla: prepara il testo; ogni invio richiede la tua conferma sul testo definitivo, sul destinatario e sull'azione.

## Come richiamarlo

Il metodo è sempre lo stesso; cambia ciò che lo specialista vede.

| Dove | Come | Cosa vede |
|---|---|---|
| **Claude Code, chat dedicata** (anche senza progetto) | `claude --agent prompt-engineer:prompt-engineer` | Solo ciò che scrivi e, se sei in una cartella di progetto, i suoi file. Senza progetto lavora da solo, in modalità individuale |
| **Claude Code, dentro un progetto o una conversazione, come subagente** | Scrivi «Usa il subagente prompt-engineer per…». Si può anche menzionare con `@agent-prompt-engineer:prompt-engineer` (sintassi della documentazione ufficiale, non provata) | **Non vede la conversazione.** Riceve solo il messaggio di delega, i `CLAUDE.md` e i file che può leggere. Chiedi a Claude di passargli la tua richiesta originale, le decisioni prese e il contesto |
| **Claude Code, nella conversazione corrente, come skill** | Scrivi «Usa la skill prompt-engineer» (in modalità interattiva anche `/prompt-engineer:prompt-engineer`) | **Vede la conversazione**, ma non è una sessione separata |
| **Chat su Claude (claude.ai), anche nei Project** | Scrivi «Usa la skill prompt-engineer…» | La conversazione e ciò che Claude vede nel Project. Gli agenti in chat in genere vengono ignorati: lavora solo la skill |

**Avvio leggero** (`"avvio_leggero": true` in `scheda.json`): con `eco chat prompt-engineer` e in `eco prova` si caricano solo il suo agente e la sua skill, senza gli altri plugin, connettori, server MCP e skill incluse in Claude Code; il `CLAUDE.md` personale resta. Caricato con altri agenti (`--con`, `project-director`) l'avvio è normale. Serve a usarlo al volo incollando il contesto; le istruzioni non cambiano.

Tre cose diverse, da non confondere: **richiamare l'agente** (una sessione separata), **caricare la skill** (istruzioni nella sessione corrente) e **passare il contesto** (che il subagente non riceve da solo).

Quando lavora come subagente non può farti domande direttamente: le mette in chiusura, nella sezione «Domande per l'utente», e le riporta chi lo ha chiamato.

## Quando riceve poco contesto

Cerca solo ciò che serve (istruzioni del progetto, decisioni, riepiloghi, file citati) e dice cosa ha trovato e cosa no. Non ha accesso alla cronologia di altre chat né alla memoria dell'account: se serve, ti chiede un riepilogo.

## Limiti

- Strumenti: solo lettura di file (Read, Glob, Grep) e richiamo della skill. Nessuna scrittura, shell, rete o invio.
- La lettura selettiva dei file è un'istruzione, non un blocco tecnico.
- I file di approfondimento della skill (`references/`) stanno fuori dalla cartella di lavoro: nelle prove con i permessi predefiniti la loro lettura è stata negata. Per questo il metodo essenziale e le regole critiche stanno tutte in `SKILL.md`, che si carica sempre; gli approfondimenti sono facoltativi. In una sessione interattiva ti può essere chiesto il permesso di leggerli.
- Le informazioni attuali sui modelli AI non sono verificate (nessun accesso alla rete): le dichiara tali e propone una versione neutra.
- Un prompt è «progettato» o «analizzato», non «provato» su un altro modello, finché non lo provi tu.

## Chiamata automatica (facoltativa)

Per farlo chiamare da Claude quando serve, si può aggiungere una regola nel proprio `CLAUDE.md` globale, per esempio: «Quando chiedo di preparare o migliorare un prompt, una risposta o un incarico per un altro agente, usa il subagente `prompt-engineer:prompt-engineer` e passagli la mia richiesta originale, le decisioni già prese e il contesto pertinente.»
