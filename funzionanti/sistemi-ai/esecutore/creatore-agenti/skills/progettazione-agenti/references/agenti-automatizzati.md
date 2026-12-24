# Agenti automatizzati

Vale per ogni agente con avvio diverso da `MANUAL` o con autonomia 3, **e ogni volta che l'utente chiede un avvio automatico** (orario, evento, condizione), anche se il trigger non è ancora configurato e l'agente per ora resta `MANUAL`. Senza tutti i punti qui sotto non presentare l'agente come pronto all'automazione.

## Come documentarli

Nella specifica scrivi una sezione "Piano di automazione", con scritto "NON attivo" finché il trigger non esiste davvero, e una riga per **ognuno** dei 10 requisiti. Per ogni riga proponi un valore concreto e prudente (per esempio "massimo 15 turni", "0,50 $ a esecuzione"), dicendo quale componente lo applica. Elencare un requisito come "da definire" non basta: se il valore dipende dall'utente, scrivi la proposta e che va confermata. Per la disattivazione scrivi i passi o il comando, non solo che serve.

## Requisiti minimi

1. **Trigger esatto e origine:** quale evento, orario o condizione, e quale sistema lo genera.
2. **Ambito operativo:** su quali dati, cartelle, servizi o progetti può agire, e dove non deve toccare nulla.
3. **Strumenti ammessi:** solo quelli necessari, con il livello di garanzia di ogni vincolo (vedi `strumenti-permessi-garanzie.md`).
4. **Limiti:** durata massima, frequenza massima, costo massimo, numero massimo di iterazioni o di turni.
5. **Condizioni di arresto:** cosa fa fermare l'agente (obiettivo raggiunto, limite superato, errore ripetuto, richiesta di un'azione sensibile).
6. **Retry e deduplicazione:** quanti tentativi, con quale attesa; come riconosce un trigger duplicato (identificativo dell'evento, finestra di tempo) e come lo ignora senza ripetere l'azione.
7. **Log:** cosa registra (trigger ricevuto, azioni eseguite, esito, costo), dove, e senza dati sensibili.
8. **Notifiche:** chi viene avvisato, di cosa e con quale canale: almeno fine lavoro, errore e arresto per limite.
9. **Escalation:** quando e a chi passa la mano; le azioni sensibili restano in attesa di approvazione umana.
10. **Pausa e disattivazione:** passi precisi per mettere in pausa e per spegnere il trigger, e chi può farlo.

## Azioni verso l'esterno

Inviare, pubblicare, pagare, eliminare, modificare produzione: in un agente automatizzato queste azioni di norma restano a livello 1 (preparate e in attesa di approvazione). Se l'utente le vuole autonome, serve un'autorizzazione specifica e limitata, documentata, con un tetto (importo, quantità, destinatari) e un modo per annullarle quando possibile.

## Cosa non promettere

- Che l'agente si accenda da solo senza trigger configurato.
- Che un limite scritto nel prompt sia un blocco: i limiti di costo e di turni sono garantiti solo se li applica il runtime (per esempio un parametro di avvio o un campo come `maxTurns`), e va dichiarato quale.
- Che le notifiche funzionino se il canale non è stato verificato.
