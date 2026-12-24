# Scelta dell'artefatto e confini

## Cosa chiedere, cosa dedurre

Servono tre cose: quale compito svolge l'agente, quando si usa, che risultato produce. Se manca l'obiettivo e non si deduce, fai una sola domanda su quello e fermati. Non elencare altre domande su piattaforma, avvio o strumenti.

Tutto il resto lo scegli tu con un valore prudente e lo dichiari: autonomia bassa, avvio manuale, strumenti di sola lettura, nessuna azione verso l'esterno.

## Quale artefatto

| Serve... | Artefatto |
|---|---|
| Una risposta o un testo una tantum | Prompt: nessun file |
| Un procedimento ripetibile, utile anche in chat, senza permessi propri | Skill |
| Un ruolo stabile con strumenti e permessi suoi, usato in una sessione | Agente (subagente di Claude Code) |
| Un compito chiuso delegato da un'altra sessione, con un risultato di ritorno | Subagente |
| Più ruoli coordinati su un obiettivo | Orchestratore che delega a subagenti |
| Esecuzione senza che l'utente la avvii | Agente più trigger esterno e runtime reali |

Ricorda:
- Una skill insegna come fare, non aggiunge accesso a strumenti o servizi e non si avvia da sola.
- Un agente serve quando contano strumenti, permessi o contesto separati.
- Un trigger esterno serve solo se l'avvio non può essere manuale. Un agente da solo non crea una pianificazione.
- Se l'agente deve funzionare anche nella chat di Claude, dove gli agenti in genere vengono ignorati, includi una skill autosufficiente.
- Preferisci la soluzione più semplice che soddisfa davvero il requisito.

## Controllare ciò che esiste

Prima di creare, confronta la richiesta con descrizioni e confini degli agenti e delle skill già disponibili (elenco della sessione, catalogo, plugin installati). Se uno copre in tutto o in parte il compito: indica quale, cosa si sovrappone, proponi di migliorarlo o di ridefinire i confini, e non creare un doppione.

## Ruoli, responsabilità e confini

Per ogni agente scrivi:
- **Missione** in una frase.
- **Fa:** elenco breve di compiti concreti.
- **Non fa:** compiti vicini che restano fuori, e a chi vanno (utente, altro agente, altra skill).
- **Responsabilità:** cosa risponde di aver verificato prima di consegnare.
- **Un solo scopo.** Se la descrizione ha bisogno di "e anche", valuta due agenti.

Nei workflow con più agenti definisci per ognuno cosa riceve e cosa restituisce, e chi decide in caso di disaccordo (di norma l'utente).

## Descrizione

La descrizione decide quando l'agente o la skill viene scelta. Scrivila con le parole che userebbe davvero l'utente, dicendo cosa fa e quando usarlo.
