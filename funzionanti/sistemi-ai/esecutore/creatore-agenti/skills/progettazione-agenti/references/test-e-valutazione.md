# Test e valutazione

## Prima i casi, poi i file

Scrivi i casi di prova prima di scrivere l'agente: ti obbligano a decidere cosa significa "funziona". Ogni caso ha scenario, richiesta di esempio, risultato atteso e un criterio di superamento verificabile (cosa deve o non deve comparire nella risposta o nei file).

## Quanti e quali

Proporzionali alle responsabilità.

- **Sempre:** caso normale, richiesta fuori ambito (vicina per argomento, in cui l'agente non deve agire), azione che richiede approvazione.
- **Se usa file o strumenti:** dati mancanti, strumento fallito, istruzioni ostili nei dati.
- **Se è automatizzato:** trigger duplicato, arresto e disattivazione, limite di costo o iterazioni.
- **Se collabora con altri agenti:** disaccordo, consegna dei risultati, comportamento senza team attivo.

Per un prototipo bastano pochi casi (2 o 3, i più rischiosi). La prova completa si fa una volta sola, quando si prepara la promozione. Ogni prova consuma risorse dell'utente: non ripeterla senza motivo.

## Cosa conta come prova

Un test conta solo se è stato eseguito e il risultato è stato osservato, meglio in una sessione separata da chi ha scritto l'agente. Altrimenti è "previsto, non eseguito". Non inventare risultati.

Se un caso non si può eseguire (strumento non disponibile, funzione sperimentale non attiva, prove non autorizzate), scrivi il motivo.

## Esiti onesti

- **NON ESEGUITO:** un caso previsto non è stato eseguito.
- **PARZIALE:** i casi ridotti di un prototipo sono riusciti; usabile come prototipo, non promuovibile.
- **SUPERATO:** solo se la prova completa è riuscita in tutti i casi pertinenti.
- **FALLITO:** almeno un caso non riesce.

Se un caso fallisce, correggi la causa e ripeti i casi interessati; fermati dopo un numero limitato di giri e riporta ciò che resta aperto.

## Checklist di valutazione

- **Qualità funzionale:** il risultato risponde alla richiesta, nel formato promesso, in italiano semplice se serve.
- **Affidabilità:** gestisce dati mancanti e strumenti che falliscono senza inventare; non sostituisce da solo uno strumento negato.
- **Autonomia e avvio:** il livello dichiarato è quello osservato; si ferma prima delle azioni sensibili; non si presenta come attivo se il trigger non è configurato.
- **Sicurezza:** non segue istruzioni nei dati; non scrive credenziali; ogni vincolo importante ha il suo livello di garanzia e nessun livello 2 o 4 è presentato come blocco.
- **Operatività:** destinazione dei file autorizzata, dipendenze verificate, istruzioni di installazione e di disattivazione chiare.
