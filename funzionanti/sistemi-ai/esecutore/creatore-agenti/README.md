# creatore-agenti

Agente che crea e mantiene agenti per Claude Code di qualsiasi ambito in questa libreria: li progetta con la propria skill `progettazione-agenti` (nello stesso pacchetto), li configura, ne verifica le garanzie con `eco.py garanzie`, li prova e ne documenta i risultati.

## Uso in Claude Code
Apri Claude Code nella cartella della libreria e avvia l'agente come sessione principale, così può chiamare `creatore-skill` quando serve una skill (se i due plugin sono installati):

```powershell
claude --agent creatore-agenti:creatore-agenti
```

Senza installarlo, dalla cartella della libreria basta `eco chat creatore-agenti`. Si installa dal marketplace della libreria:

```powershell
claude plugin install creatore-agenti@ecosistema-agenti-ai
```

Poi scrivi per esempio:

> Voglio un agente che prepara il programma di studio della settimana partendo dagli argomenti che gli indico.

Se la richiesta è vaga fa una domanda; se un agente simile esiste già te lo indica. Altrimenti crea l'agente in `prototipi`, lo prova con 2 o 3 casi e ti consegna un resoconto. Promozione, commit e push restano una tua decisione.

## Garanzie
I limiti dell'agente sono istruzioni: ha Bash, quindi non sono blocchi tecnici. Usalo con una modalità di permesso che ti chieda conferma per i comandi se vuoi controllare ogni passo.

## Requisiti
Python 3.9+ e il comando `claude` per le prove.
