# Ecosistema agenti AI

Una squadra di 8 agenti per [Claude Code](https://code.claude.com/docs/it/quickstart), il programma di Anthropic che si usa dal terminale. Scrivi cosa vuoi realizzare in una frase: il direttore di progetto fa le domande giuste, prepara un piano e, solo dopo il tuo sì, assegna il lavoro agli agenti adatti.

La libreria contiene istruzioni e uno strumento di comando, `eco`. **Non contiene account, chiavi o abbonamenti**: ognuno usa il proprio account Claude.

> È una copia di prova condivisa privatamente. I diritti di riuso non sono ancora definiti: non ridistribuirla.

## Gli agenti

| Nome | A cosa serve |
|---|---|
| `project-director` | Parte da una frase, fa domande, propone un piano e coordina gli altri. **Comincia da qui** |
| `art-director` | Direzione visiva: identità, colori, caratteri, interfacce, anteprime in HTML |
| `full-stack-developer` | Scrive e modifica codice, dalle pagine al server |
| `revisore` | Controlla il codice scritto da altri, senza modificarlo |
| `ricercatore` | Ricerche sul web con fonti e link |
| `prompt-engineer` | Migliora prompt e testi, prepara risposte ai messaggi |
| `creatore-agenti` | Crea e mantiene altri agenti in questa libreria |
| `creatore-skill` | Crea e mantiene le skill, cioè istruzioni riutilizzabili |

Rispondono in italiano.

## Cosa serve

Per usare la squadra basta il terminale. L'app desktop di Claude non serve.

| Requisito | Con `eco` (consigliato) | Marketplace di Claude Code | `claude` senza `eco` |
|---|---|---|---|
| **Account Claude** con un piano che include Claude Code: Pro, Max, Ultra, Team o Enterprise, oppure un account Console a consumo. Il piano gratuito non basta ([prezzi](https://claude.com/pricing)) | Sì | Sì | Sì |
| **Claude Code** nel terminale ([passo 1](#1-claude-code)) | Sì | Sì | Sì |
| **Accesso al repository privato**: invito accettato e accesso a GitHub | Sì, per scaricare | Sì | Sì, per scaricare |
| **Libreria scaricata**, con [Git](https://git-scm.com/downloads) o come ZIP | Sì | No, ma allora serve Git collegato a GitHub | Sì |
| **[Python](https://www.python.org/downloads/) 3.9 o successivo** | Sì | No | No |

**Non servono** chiavi API, Basic Memory (è [facoltativo](#memoria-tra-una-sessione-e-laltra-facoltativa)) né altri programmi.

Funziona su Windows 10 (1809) o successivo, macOS 13 o successivo e le principali distribuzioni Linux. Elenco completo nei [requisiti ufficiali](https://code.claude.com/docs/it/setup).

## Modi per usare gli agenti

In ordine di consiglio. Se non sai quale scegliere, usa il primo.

| Modo | Quando sceglierlo | Come |
|---|---|---|
| **1. Tutta la squadra con `eco`** | Hai un progetto da realizzare e vuoi che il direttore coordini gli altri | `eco chat project-director` ([Primo avvio](#primo-avvio)) |
| **2. Un solo agente con `eco`** | Sai già chi ti serve | `eco chat ricercatore`. Per aggiungerne altri: `eco chat full-stack-developer --con art-director` |
| **3. Marketplace** | Vuoi gli agenti sempre disponibili in Claude Code, senza `eco` e senza Python | [Installare dal marketplace](#in-alternativa-installare-dal-marketplace) |
| **4. Agente installato, in una sessione normale** | Stai già lavorando in Claude Code e vuoi affidargli un compito | [Chiamare un agente installato](#chiamare-un-agente-installato) |
| **5. `claude` senza `eco`** | Hai la cartella, ma non Python, e non vuoi installare i plugin | [Avviare senza eco](#avviare-senza-eco) |
| **6. App desktop, editor, web e Cowork** | Preferisci non usare il terminale | [Altri ambienti](#altri-ambienti-non-provati). Non provato con questa libreria |
| **7. Una sola skill su claude.ai** | Ti basta un metodo di lavoro, senza agenti | [Limiti](#limiti). Non provato con questa libreria |

**Dove non funziona:** la squadra non si usa nella normale chat di claude.ai e non è provata con programmi diversi da Claude Code (Codex, Cursor e simili).

## Installazione

### 1. Claude Code

**Windows**, in PowerShell:

```powershell
irm https://claude.ai/install.ps1 | iex
```

**macOS e Linux**, nel terminale:

```bash
curl -fsSL https://claude.ai/install.sh | bash
```

Chiudi il terminale, aprine uno nuovo e controlla:

```
claude --version
```

### 2. Accesso con il tuo account

```
claude
```

Si apre il browser: accedi con il **tuo** account Claude. Se il browser non si apre, premi `c` per copiare l'indirizzo. Per uscire da Claude Code scrivi `/exit`; per cambiare account, `/logout`. Dettagli: [autenticazione](https://code.claude.com/docs/it/authentication).

### 3. Python

- **Windows**: scarica l'installatore da python.org e spunta "Add python.exe to PATH".
- **macOS**: scarica l'installatore da python.org.
- **Linux**: di solito c'è già. Controlla con `python3 --version`.

### 4. La libreria

Al posto di `<proprietario>` scrivi il nome che vedi nell'indirizzo della pagina GitHub da cui stai scaricando. Il repository è privato: ti serve un invito e devi aver fatto l'accesso a GitHub.

```
git clone https://github.com/<proprietario>/ecosistema-agenti-ai.git
cd ecosistema-agenti-ai
```

Senza Git: nella pagina del repository premi **Code**, poi **Download ZIP**, estrai la cartella e apri il terminale lì dentro.

### 5. Il comando `eco`

Dal terminale aperto nella cartella `ecosistema-agenti-ai`, una volta sola:

**Windows**, in PowerShell:

```powershell
[Environment]::SetEnvironmentVariable("Path", [Environment]::GetEnvironmentVariable("Path", "User") + ";$PWD\strumenti", "User")
```

**macOS**:

```bash
echo "export PATH=\"\$PATH:$PWD/strumenti\"" >> ~/.zshrc
```

**Linux**:

```bash
echo "export PATH=\"\$PATH:$PWD/strumenti\"" >> ~/.bashrc
```

Apri un terminale nuovo. Se sposti la cartella, ripeti il comando. Se preferisci non toccare il PATH, vedi [Problemi comuni](#problemi-comuni).

## Primo avvio

Controlla che sia tutto a posto. È gratis e non usa Claude:

```
eco verifica
```

Poi apri il terminale **nella cartella del tuo progetto** (anche vuota) e scrivi:

```
eco chat project-director
```

`eco` mostra cosa sta per avviare e chiede conferma: rispondi `s`. Poi scrivi la tua richiesta, per esempio:

> Voglio una pagina web per il mio corso di ceramica, con orari, prezzi e un modulo per chiedere informazioni.

Il direttore fa qualche domanda e mostra un piano con gli agenti che userebbe. Nessun agente parte prima del tuo sì.

Altri comandi utili:

```
eco                      menu con tutti gli agenti
eco list                 elenco
eco info ricercatore     dettagli di un agente
eco chat ricercatore     parla con un solo agente
```

L'elenco completo è in [COMANDI-ECO.txt](COMANDI-ECO.txt).

## In alternativa: installare dal marketplace

Per avere gli agenti in tutte le tue sessioni di Claude Code, senza usare `eco`:

```
claude plugin marketplace add <proprietario>/ecosistema-agenti-ai
```

Se hai già scaricato la cartella, dal suo interno puoi usare invece `claude plugin marketplace add ./`. Un repository privato richiede che Git sia già collegato al tuo account GitHub su quel computer.

**La squadra**, da installare insieme perché il direttore può chiamare solo gli agenti presenti:

```
claude plugin install project-director@ecosistema-agenti-ai
claude plugin install art-director@ecosistema-agenti-ai
claude plugin install full-stack-developer@ecosistema-agenti-ai
claude plugin install revisore@ecosistema-agenti-ai
claude plugin install ricercatore@ecosistema-agenti-ai
claude plugin install prompt-engineer@ecosistema-agenti-ai
```

Poi, dalla cartella del tuo progetto:

```
claude --agent project-director:project-director
```

**I due creatori** lavorano sui file della libreria: servono solo a chi vuole creare agenti o skill, vanno installati insieme e usati dalla cartella `ecosistema-agenti-ai`.

```
claude plugin install creatore-agenti@ecosistema-agenti-ai
claude plugin install creatore-skill@ecosistema-agenti-ai
```

Guida ufficiale: [plugin](https://code.claude.com/docs/it/plugins/install).

### Chiamare un agente installato

Dopo l'installazione apri una sessione nuova, o scrivi `/reload-plugins` in quella aperta. Poi, dentro Claude Code, puoi:

- chiederlo a parole: "usa il ricercatore per confrontare questi due servizi";
- scrivere `@` e scegliere l'agente dall'elenco, per esempio `ricercatore:ricercatore`.

L'agente svolge il compito e riporta il risultato nella conversazione. Per il direttore è meglio `claude --agent project-director:project-director`: deve farti domande e aspettare il tuo sì. Guida ufficiale: [subagenti](https://code.claude.com/docs/it/sub-agents).

## Avviare senza eco

Claude Code può caricare un agente direttamente dalla cartella scaricata, solo per quella sessione. Dalla cartella `ecosistema-agenti-ai`:

```
claude --plugin-dir ./funzionanti/ricerca/ricercatore/ricercatore --agent ricercatore:ricercatore
```

Per lavorare in un altro progetto, avvia il comando da lì e scrivi il percorso completo della cartella dell'agente. I percorsi sono in [CATALOGO.md](CATALOGO.md). Per avere più agenti ripeti `--plugin-dir` per ognuno: il direttore può chiamare solo quelli caricati. Per la squadra intera è più comodo `eco`.

## Altri ambienti (non provati)

La documentazione ufficiale dice che questi ambienti supportano i plugin. **Nessuno è stato provato con questa libreria.**

| Ambiente | Cosa serve e come si fa |
|---|---|
| [App desktop di Claude](https://code.claude.com/docs/it/desktop), scheda Code | Un abbonamento a pagamento; l'account Console non basta. Nelle sessioni locali: **+**, poi **Add plugins**. Vede anche i plugin già installati dal terminale sullo stesso computer |
| [Estensione VS Code](https://code.claude.com/docs/it/vs-code) | Stesso account di Claude Code. Scrivi `/plugins` nel riquadro dei messaggi. Vede anche i plugin già installati dal terminale |
| [Plugin JetBrains](https://code.claude.com/docs/it/jetbrains) | Claude Code installato: il plugin lo apre nel terminale dell'editor, quindi valgono gli stessi comandi |
| [Claude Code sul web](https://code.claude.com/docs/it/claude-code-on-the-web) | Pro, Max, Ultra, Team o Enterprise. I plugin installati sul computer non ci sono: vanno aggiunti all'account da [claude.ai/customize/plugins](https://claude.ai/customize/plugins) |
| [Cowork](https://claude.com/docs/plugins/overview) | I plugin si aggiungono all'account dalla stessa pagina. Per un repository privato va collegato GitHub; in alternativa si carica lo ZIP della cartella di un agente |

## Quanto consuma

- Ogni conversazione usa il **tuo** piano Claude. Un progetto con più agenti consuma più di una chat semplice. Dentro Claude Code, `/usage` mostra il consumo.
- `eco`, `eco list`, `eco info`, `eco verifica` e `eco garanzie` sono gratis.
- `eco prova` esegue prove vere con il modello e **consuma il tuo piano**. Prima mostra il piano e chiede conferma; `--solo-piano` lo mostra e basta. Serve solo a chi modifica gli agenti.

Guida ufficiale: [costi](https://code.claude.com/docs/it/costs).

## Sicurezza e permessi

- Claude Code chiede il permesso prima di modificare file o eseguire comandi, secondo la modalità scelta. Leggi la richiesta prima di accettare.
- Alcuni agenti (`full-stack-developer`, `creatore-agenti`, `creatore-skill`) possono eseguire comandi. Le loro conferme prima di eliminare, fare push o installare sono **istruzioni, non blocchi tecnici**. `eco garanzie <nome>` mostra cosa può fare ogni agente.
- Non scrivere password o chiavi nelle conversazioni e non tenerle nella cartella del progetto.

**Protezione facoltativa.** Per far chiedere sempre conferma nei casi più delicati, crea nel tuo progetto il file `.claude/settings.json` con questo contenuto (se esiste già, aggiungi le regole a quelle presenti):

```json
{
  "permissions": {
    "ask": [
      "Bash(rm *)",
      "Bash(git push *)",
      "Bash(git reset --hard *)",
      "Bash(npm install *)",
      "Bash(pip install *)",
      "PowerShell(Remove-Item *)",
      "PowerShell(git push *)",
      "PowerShell(npm install *)",
      "PowerShell(pip install *)"
    ],
    "deny": [
      "Read(./.env)",
      "Read(./.env.*)"
    ]
  }
}
```

È una protezione parziale: lo stesso comando scritto in un altro modo può sfuggire alla regola. Vale solo per quel progetto. Guida ufficiale: [permessi](https://code.claude.com/docs/it/permissions).

## Memoria tra una sessione e l'altra (facoltativa)

`project-director` può leggere e salvare note con [Basic Memory](https://docs.basicmemory.com/start-here/quickstart-local), un programma separato. Senza, lo dice in una riga e lavora lo stesso. Se vuoi usarlo, installalo seguendo la sua guida e collegalo **con questo nome**, altrimenti il direttore non lo trova:

```
claude mcp add -s user basic-memory basic-memory mcp
```

Se hai più progetti di note, scrivi nel tuo `CLAUDE.md` quale usare.

## Problemi comuni

| Problema | Soluzione |
|---|---|
| `eco` non viene riconosciuto | Apri un terminale nuovo. Se non basta usa il percorso, dalla cartella della libreria: `.\strumenti\eco.cmd list` su Windows, `sh strumenti/eco list` su macOS e Linux |
| "serve Python 3.9 o successivo" | Installa Python, apri un terminale nuovo e riprova |
| "Claude Code non trovato" | Apri un terminale nuovo e prova `claude --version`. Se non risponde: [guida ufficiale](https://code.claude.com/docs/it/troubleshoot-install) |
| Claude chiede di accedere o dà errore di accesso | Scrivi `claude`, poi `/login`. `/status` mostra l'account in uso |
| `eco` segnala un'altra copia dell'agente | L'agente è anche installato dal marketplace: `eco` chiede quale copia usare |
| Il direttore dice che manca un agente | Avvialo con `eco chat project-director`, che carica tutta la squadra, oppure installa il plugin mancante |
| `git clone` dice "repository not found" | Controlla l'invito al repository privato e di aver fatto l'accesso a GitHub con l'account invitato |

## Aggiornare

- Con Git, dalla cartella della libreria: `git pull`, poi `eco verifica`.
- Con lo ZIP: scarica quello nuovo e sostituisci la cartella.
- Dal marketplace: `claude plugin marketplace update ecosistema-agenti-ai`, poi per ogni plugin `claude plugin update <nome>@ecosistema-agenti-ai`.

## Disinstallare

- Dal marketplace: `claude plugin uninstall <nome>@ecosistema-agenti-ai` per ogni plugin, poi `claude plugin marketplace remove ecosistema-agenti-ai`.
- Elimina la cartella `ecosistema-agenti-ai` e togli `strumenti` dal PATH: su Windows in "Modifica le variabili di ambiente per l'account", su macOS e Linux cancellando la riga aggiunta a `~/.zshrc` o `~/.bashrc`.
- Claude Code si rimuove a parte: [guida ufficiale](https://code.claude.com/docs/it/setup).

## Limiti

- Gli agenti sono fatti per **Claude Code** nel terminale. Per il resto vedi [Modi per usare gli agenti](#modi-per-usare-gli-agenti).
- La chat di claude.ai in genere ignora gli agenti. Le singole skill (le cartelle dentro `skills/`) si possono caricare come ZIP, se il tuo account lo permette ([guida ufficiale](https://support.claude.com/en/articles/12512180-use-skills-in-claude)); lì non sono state provate.
- `eco` è provato su Windows. Per macOS e Linux c'è un avvio dedicato, non ancora provato su quei sistemi.
- Gli agenti sono stati provati in una libreria privata, non in questa copia. Cosa è stato provato e cosa no è scritto nel `test/REPORT.md` di ciascuno.
- Gli agenti possono sbagliare: controlla i risultati prima di usarli.

## Com'è fatta la libreria

| Cartella o file | Contenuto |
|---|---|
| `funzionanti/` | Gli agenti pronti, in `<ambito>/<ruolo>/<nome>/` |
| `prototipi/` | Quelli in sviluppo, compresi quelli che crei tu |
| `archiviati/` | Quelli non più in uso |
| `strumenti/` | Il comando `eco`, i suoi test e i modelli |
| `CATALOGO.md` | Elenco generato con `eco catalogo` |
| `CLAUDE.md` | Regole per chi modifica la libreria con Claude Code |
