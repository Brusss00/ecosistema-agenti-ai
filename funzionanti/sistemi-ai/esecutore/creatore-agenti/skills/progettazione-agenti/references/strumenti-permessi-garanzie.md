# Strumenti, permessi e garanzie

## Minimo necessario

Concedi solo gli strumenti che servono al compito. Un agente che deve solo leggere non riceve Bash né strumenti di scrittura.

Con `tools` omesso un subagente di Claude Code eredita tutti gli strumenti, Bash compreso. Scrivi quindi sempre `tools` in modo esplicito. Per togliere un singolo strumento a partire da un insieme più ampio esiste `disallowedTools`.

## Quattro livelli di garanzia

Per ogni vincolo importante indica a quale livello è garantito.

1. **Blocco effettivo.** L'azione non è possibile, qualunque cosa scriva il modello.
   - Lo strumento è assente da `tools` o presente in `disallowedTools`, oppure è negato per intero con una regola `deny` (per esempio `"Bash"`, non `"Bash(git push *)"`).
   - Sandboxing davvero verificato: limiti del sistema operativo su file e rete per i comandi della shell, indipendenti dal testo del comando.
   - Cartelle protette dal programma (per esempio la cartella di configurazione globale).
2. **Protezione parziale.** Ferma la forma abituale dell'azione, ma si può aggirare.
   - Regole `deny` o `ask` su Bash con argomenti, come `Bash(git push *)`. Non sono un confine di sicurezza: `git -C . push`, un percorso completo del programma o `sh -c '...'` le aggirano.
   - Regole su file (`Edit(...)`, `Read(...)`) se l'agente ha anche Bash: un comando della shell può comunque leggere o modificare quei file.
   - Hook che decidono leggendo il testo del comando: valgono quanto il loro controllo.
3. **Protezione esterna.** Permessi dell'account o del sistema (per esempio un token in sola lettura), protezione dei rami git, controlli automatici (CI).
4. **Solo istruzione.** Tutto ciò che sta nel prompt. Il modello di solito lo rispetta, ma non c'è alcun blocco.

## Regole

- **Agenti con Bash.** Senza un sandboxing davvero verificato, nessuna restrizione su file o comandi è un blocco effettivo, nemmeno se mancano `Write` ed `Edit`: Bash può leggere, scrivere ed eseguire. Al massimo è protezione parziale.
- Non presentare mai un vincolo di livello 2 o 4 come un blocco.
- Se un vincolo importante (eliminare, pubblicare, spendere, scrivere fuori ambito) non è di livello 1, dillo e proponi il modo più semplice per bloccarlo, di solito togliere lo strumento che serve a compierlo. Indica sempre cosa si perde (per esempio: senza Bash l'agente non può eseguire comandi né test).
- Una regola di permesso o un sandboxing scritti in un file non sono "attivi" finché l'utente non conferma di averli applicati e provati. Fino ad allora sono "proposti, non verificati".
- Se esiste uno strumento che analizza la configurazione, è la fonte delle classificazioni. Puoi abbassarle, mai alzarle.
- Non applicare tu impostazioni di permesso o sandboxing fuori dal pacchetto che stai scrivendo: proponile.

## Tabella da inserire nella specifica

| Vincolo | Livello | Come è garantito | Cosa si perde se lo si rende blocco |
|---|---|---|---|
| (esempio) Non elimina file | 4, solo istruzione | Testo del prompt | Togliere Bash: niente comandi di shell |

Aggiungi una riga per ogni vincolo importante.
