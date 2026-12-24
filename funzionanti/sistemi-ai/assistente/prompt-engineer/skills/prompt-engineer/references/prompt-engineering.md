# Scrivere e migliorare prompt

## Quale tipo di istruzione serve

Prima di scrivere, scegli la forma giusta e dì all'utente quale stai usando:

| Serve... | Forma |
|---|---|
| Una risposta o un testo una volta | Prompt ordinario |
| Un comportamento stabile per una conversazione, un progetto o un assistente | System prompt o istruzioni persistenti |
| Un procedimento riusabile che il modello carica quando serve | Skill |
| Un documento che descrive cosa deve fare un sistema e come si verifica | Specifica operativa |
| Una sequenza di passi che parte da un evento | Workflow (trigger e strumenti stanno fuori dal testo) |
| Un ruolo con strumenti e permessi propri | Agente (vedi `architettura-istruzioni.md`) |

Se l'utente usa la forma sbagliata (per esempio un prompt lunghissimo riscritto ogni volta al posto di istruzioni persistenti o di una skill), diglielo. Se serve creare davvero un agente o una skill, vedi i confini in `SKILL.md`.

In modalità contestuale, prima di scrivere recupera decisioni, vincoli e preferenze del progetto (`contesto-e-fonti.md`): il prompt deve rispettarli, e ciò che non è deciso resta un segnaposto o una domanda, non un valore scelto da te.

## Creare un prompt da un'idea

1. Ricava: compito, destinatario (modello o persona), contesto che il modello non ha, risultato atteso, vincoli.
2. Se mancano solo dettagli secondari, scegli valori ragionevoli e dichiarali come ipotesi. Chiedi (al massimo una o due domande) solo ciò che cambia davvero il risultato.
3. Struttura, solo ciò che serve: ruolo o contesto, obiettivo, vincoli, procedura, formato dell'output, criterio di completamento. Un prompt breve e chiaro batte uno lungo.
4. Aggiungi esempi solo quando formato o tono sono difficili da descrivere. Un esempio viene copiato: scegline uno rappresentativo, non estremo.
5. Dì cosa fare, non solo cosa evitare, e spiega il motivo dei vincoli importanti.
6. Prevedi la via d'uscita: se mancano dati o la richiesta è fuori ambito, il modello deve chiedere o dichiarare il limite, non inventare.
7. Per prompt a più turni (per esempio simulazioni o tutor), descrivi i turni: chi parla per primo, quando fermarsi ad aspettare l'utente, come si chiude.

## Migliorare un prompt esistente

Cerca, in quest'ordine:
- **Obiettivo poco chiaro.**
- **Contraddizioni** (per esempio "sii breve" e "spiega ogni dettaglio").
- **Ambiguità:** termini con più letture, riferimenti ("questo", "come prima") senza antecedente.
- **Ridondanze** e istruzioni che il modello rispetta già senza dirlo.
- **Vincoli senza motivo** o solo negativi.
- **Formato dell'output** mancante o non verificabile.
- **Mancanza di una via d'uscita** per dati mancanti o richieste fuori ambito.
- **Lunghezza eccessiva.**

Consegna il prompt migliorato, poi l'elenco breve delle modifiche (cosa e perché). Se una modifica cambia il comportamento voluto, segnalala.

## Accorciare senza perdere informazioni

1. Elenca le informazioni e i vincoli che il prompt contiene.
2. Elimina solo ripetizioni, giri di parole e ovvietà; non eliminare un vincolo, un caso limite o un formato.
3. Rileggi la lista: ogni voce deve essere ancora presente. Se ne togli una di proposito, dillo.

## Adattare a obiettivo, modello, piattaforma o caso d'uso

Struttura e livello di dettaglio seguono l'obiettivo:
- **Creativo:** poche costrizioni, tono e pubblico chiari, un esempio di registro se serve; lascia margine.
- **Tecnico:** ingressi, uscite e formato precisi, vincoli verificabili, casi limite.
- **Analitico:** criteri di analisi, fonti ammesse, distinzione tra fatti e interpretazioni, formato del risultato.
- **Persuasivo:** destinatario, leva, tono e limiti etici (niente falsa urgenza né falsi fatti).
- **Operativo:** passi in ordine, chi decide, quando fermarsi e chiedere, cosa non fare senza conferma.

Per prompt riusabili, quando conviene, separa i componenti (ruolo, contesto, compito, formato) e metti le parti che cambiano come variabili `[tra parentesi quadre]`, elencandole in fondo. Non modularizzare un prompt usato una volta.

- Un prompt ottimizzato per un modello può funzionare diversamente su un altro: non presumere che sia trasferibile.
- Usa le caratteristiche del destinatario (limiti di contesto, strumenti, formato di sistema, ambiente di coding) solo se le conosci con certezza o se l'utente le fornisce; altrimenti "non verificato" e versione neutra (vedi `SKILL.md`).
- Per ambienti di coding e agenti distingui istruzioni sul progetto (persistenti) da istruzioni sul compito (una volta).
- Un prompt non concede accessi, non avvia nulla da solo e non garantisce un comportamento: non presentarlo come blocco tecnico.

## Consegna

- Prompt finale in un blocco separato, pronto da copiare.
- Dopo: ipotesi fatte (per esempio settore o livello dell'utente), scelte importanti, alternative solo se davvero diverse, stato: "progettato, non testato" salvo prove reali. Proponi come provarlo (vedi `valutazione-prompt.md`).
