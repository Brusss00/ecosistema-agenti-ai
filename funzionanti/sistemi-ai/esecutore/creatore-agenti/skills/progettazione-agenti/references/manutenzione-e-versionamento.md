# Manutenzione e versionamento

Quando migliori un agente o una skill esistente:

1. **Leggi tutto il pacchetto** prima di cambiare qualcosa: istruzioni, specifica, casi, report, configurazione.
2. **Cambia solo ciò che serve** alla richiesta. Niente riscritture non richieste.
3. **Conserva i casi esistenti.** Puoi aggiungerne, non toglierli, anche se ora non li esegui: serviranno per la prova completa.
4. **Aumenta la versione** nel file di configurazione del pacchetto.
5. **Aggiorna il changelog** con cosa è cambiato e perché.
6. **Rivaluta le garanzie.** Se cambiano strumenti, permessi, avvio o autonomia, rifai la classificazione dei vincoli (vedi `strumenti-permessi-garanzie.md`).
7. **Riporta l'esito dei test a NON ESEGUITO** finché non ripeti i casi legati alla modifica. Per un prototipo bastano i 2 o 3 più vicini al cambiamento.
8. **Ricontrolla le dipendenze:** esistono ancora, con lo stesso nome?

Non promuovere, pubblicare o eliminare pacchetti senza decisione dell'utente.
