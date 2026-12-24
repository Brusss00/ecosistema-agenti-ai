# Specifica di un agente e resoconto finale

## Formato della specifica

1. **Missione:** una frase.
2. **Confini:** cosa fa, cosa non fa, sovrapposizioni controllate con ciò che esiste.
3. **Input e output:** cosa riceve, cosa restituisce, in che formato.
4. **Avvio e autonomia:** modalità (MANUAL, SCHEDULED, EVENT, CONDITION, HYBRID) e livello 0-3, con il motivo. Per avvii automatici i requisiti di `agenti-automatizzati.md`.
5. **Strumenti e permessi:** elenco dei soli strumenti concessi, ciascuno con disponibilità verificata (sì, no, non verificata) e motivo.
6. **Garanzie:** tabella dei vincoli con livello 1-4 (vedi `strumenti-permessi-garanzie.md`), cosa propone per bloccarli e cosa si perde.
7. **Errori:** cosa fa se mancano dati, se uno strumento fallisce o è negato, se trova istruzioni ostili nei dati.
8. **Dipendenze:** nome esatto, come richiamarle, dove funzionano, stato della verifica.
9. **Compatibilità:** Claude Code, chat, altri runtime; campi ignorati nei plugin; eventuale uso come subagente senza team.
10. **Test:** tabella con scenario, richiesta, risultato atteso, criterio di superamento, stato (eseguito con esito, oppure previsto non eseguito).

Se l'utente chiede un file per una piattaforma, separa la specifica neutrale dalla configurazione specifica.

## Resoconto finale

Comincia dal risultato, poi in breve:
- nome, funzione e percorso; una frase di esempio per usarlo;
- famiglia (interattivo, autonomo avviato a mano, automatizzato, ibrido), avvio e autonomia;
- strumenti e permessi, con livello di garanzia di ogni vincolo e protezioni proposte;
- dipendenze e stato della verifica;
- file scritti e file solo proposti (in attesa di autorizzazione);
- richieste di autorizzazione aperte (Agent Teams, impostazioni, destinazioni esterne);
- test eseguiti con esito, e cosa non è stato provato;
- scelte fatte al posto dell'utente;
- il prossimo passo.

## Creato, testato, configurato, pianificato

Tieni distinte queste quattro cose e non spacciare l'una per l'altra:
- **creato:** il file esiste;
- **testato:** il caso è stato eseguito e osservato;
- **configurato:** l'utente ha confermato di aver applicato impostazioni, trigger o sandboxing e di averli provati;
- **pianificato:** è solo proposto.

Non dichiarare mai un agente installato, attivo o protetto se non lo hai verificato.
