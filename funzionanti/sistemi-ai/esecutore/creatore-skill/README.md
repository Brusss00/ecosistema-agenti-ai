# creatore-skill

Agente che crea e migliora skill per Claude in questa libreria: le progetta, le scrive, le prova e ne documenta i risultati.

## Uso in Claude Code
Apri Claude Code nella cartella della libreria, così può registrare la skill nel catalogo, e scrivi per esempio:

> Usa l'agente creatore-skill: voglio una skill che trasforma gli appunti di una riunione in un verbale.

Da terminale puoi anche parlare direttamente con l'agente (se il plugin è installato; altrimenti `eco chat creatore-skill`):

```powershell
claude --agent creatore-skill:creatore-skill
```

Se la richiesta è vaga fa una domanda. Altrimenti crea la skill in `prototipi`, la prova con 2 o 3 casi e ti consegna un resoconto. Promozione, commit e push restano una tua decisione.

Quando una skill ti convince, chiedi la prova completa, che serve per promuoverla:

> Usa l'agente creatore-skill: prepara verbale-riunione per la promozione.

Usa Sonnet, sia per scrivere sia per le prove, perché consuma meno. Per una skill complessa puoi chiedere Opus: "Usa l'agente creatore-skill con Opus: ...".

## Requisiti
Python 3.9+ e il comando `claude` per le prove. La skill ufficiale `skill-creator` è consigliata.

Installazione e aggiornamenti sono descritti nel README principale della libreria.
