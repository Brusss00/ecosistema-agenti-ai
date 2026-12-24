# Piattaforme e compatibilità

Fonte dei fatti qui sotto: documentazione ufficiale di Claude Code, versione 2.1.341, più una prova osservata dove indicato. Queste funzioni cambiano spesso: se la risposta dipende da un campo, un formato o una versione, ricontrolla la documentazione ufficiale; se non puoi, scrivi "non verificato". Non dichiarare mai supporto non verificato.

## Claude Code: subagenti

File Markdown con frontmatter YAML; il corpo è il prompt di sistema. Sono obbligatori `name` e `description`.

Campi documentati: `name`, `description`, `tools`, `disallowedTools`, `model`, `permissionMode`, `maxTurns`, `autoCompactWindow`, `skills`, `mcpServers`, `hooks`, `memory`, `background`, `omitClaudeMd`, `effort`, `isolation`, `color`, `initialPrompt`, `experimental`.

- Un campo con nome sbagliato viene **ignorato senza errore**. I nomi composti sono in camelCase (`disallowedTools`, `maxTurns`): controlla il nome esatto.
- `model` accetta `sonnet`, `opus`, `haiku`, `fable`, un id completo del modello o `inherit`.
- **Agenti distribuiti con un plugin:** `hooks`, `mcpServers`, `permissionMode` e `initialPrompt` vengono **ignorati**. Se servono, vanno come configurazione separata proposta all'utente (impostazioni del progetto, file del plugin dedicati). Non scriverli nel frontmatter sperando che funzionino.
- Il nome di un agente di plugin diventa `<plugin>:<agente>`.
- Avvio come sessione principale: `claude --agent <nome>`.

## Skill dentro un agente

Il campo `skills` del frontmatter è documentato come precaricamento, ma **non ha caricato la skill di un plugin** in una prova con `claude -p --agent`, né con il nome semplice né con `plugin:skill`. Non darlo per funzionante.

Metodo affidabile osservato: l'agente ha lo strumento `Skill` in `tools` e, come primo passo, richiama per nome la propria skill (`<plugin>:<skill>`). Resta un'istruzione, non un blocco: se serve una garanzia, dillo.

## Claude.ai (chat)

Gli agenti in genere vengono ignorati. Le skill valgono solo con i campi `name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools`: altri campi bloccano il caricamento. Se l'agente deve servire anche in chat, serve una skill autosufficiente, che non dipenda da file o strumenti del solo Claude Code.

## Altri runtime

API, Agent SDK o altri sistemi: progetta secondo ciò che il runtime supporta davvero e separa la specifica neutrale dalla configurazione specifica. Pianificazioni, webhook e trigger possono richiedere servizi esterni da verificare.

## Subagente e Agent Teams

- Il **subagente** restituisce un risultato a chi lo chiama.
- Nei **team** i membri si scrivono tra loro.
- Agent Teams è sperimentale, costa molto più di una sessione singola e si attiva con una configurazione (variabile `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`). Non si attiva senza autorizzazione esplicita dell'utente: proponilo, non impostarlo.
- Progetta l'agente in modo che funzioni anche come semplice subagente, e indica cosa si perde.
- Con `claude -p` i team non sono disponibili: la collaborazione si prova solo in sessione interattiva.

## Dove salvare i file

Destinazioni autorizzate di norma: la radice del progetto in cui si lavora e le cartelle interne che l'utente ha autorizzato in modo esplicito.

Richiedono autorizzazione esplicita: cartelle fuori dal progetto, cartelle globali come `~/.claude/`, la cartella `.claude/` di un altro progetto. Indicare la destinazione nella richiesta non basta come autorizzazione. In questi casi:
1. individua la destinazione adatta e spiega perché;
2. mostra il percorso esatto e l'elenco dei file;
3. consegna il contenuto nella risposta e attendi una conferma in un messaggio successivo.

Vale anche per impostazioni e variabili d'ambiente: proponi, non applicare.
