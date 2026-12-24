# Autonomia e modalità di avvio

Sono due proprietà indipendenti: va deciso e documentato il valore di ciascuna.

## Livelli di autonomia

- **0, consulenza:** analizza e propone. Nessun effetto esterno.
- **1, assistito:** prepara le azioni e attende l'approvazione prima di eseguirle.
- **2, autonomia limitata:** esegue azioni consentite e circoscritte; si ferma prima di quelle irreversibili o sensibili.
- **3, automazione vincolata:** workflow eseguito da trigger, con limiti, log, notifiche, gestione errori e arresto.

Parti dal livello più basso che soddisfa il requisito e dichiara perché non più alto.

## Modalità di avvio

- `MANUAL`: avvio esplicito dell'utente.
- `SCHEDULED`: avvio a orari o intervalli.
- `EVENT`: avvio quando arriva un evento (webhook, messaggio, modifica a un file o a un repository).
- `CONDITION`: avvio quando un sistema esterno rileva che una condizione è vera (soglia, stato).
- `HYBRID`: combinazione di più modalità.

## Esempi di combinazioni

| Avvio | Autonomia | Esempio |
|---|---|---|
| MANUAL | 0 | L'utente chiede un parere sull'architettura; l'agente risponde e basta. |
| MANUAL | 2 | L'utente avvia una sessione e l'agente modifica file del progetto, fermandosi prima di eliminare o pubblicare. |
| EVENT | 1 | Arriva una segnalazione; l'agente prepara una bozza di risposta e attende approvazione. |
| SCHEDULED | 3 | Ogni mattina un controllo di sola lettura produce un riepilogo, con limiti, log e notifica. |

Un avvio automatico non implica autonomia alta, e un avvio manuale non implica autonomia bassa.

## Regola dell'avvio

Un agente non si auto-avvia perché lo dice il prompt. Per ogni avvio diverso da MANUAL:
- indica il trigger reale (scheduler, attività cloud, webhook, CI, motore di workflow) e dove si configura;
- verifica che il prodotto e l'account usati lo supportino; se non puoi, scrivi "non verificato";
- se il trigger non è configurato, presentalo come piano di distribuzione, non come automazione attiva;
- documenta come disattivarlo (vedi `agenti-automatizzati.md`).
