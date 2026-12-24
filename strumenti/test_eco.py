import contextlib
import io
import json
import os
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import eco


class Base(unittest.TestCase):
    def setUp(self):
        self.r = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.r)
        origine = Path(eco.__file__).parent
        (self.r / "strumenti").mkdir()
        shutil.copy(origine / "tassonomia.json", self.r / "strumenti")
        shutil.copytree(origine / "modelli", self.r / "strumenti" / "modelli")
        eco.catalogo(self.r)

    def crea(self, nome="prova", tipo="entrambi", descrizione='Fa "questo": quando serve'):
        return eco.nuovo(self.r, nome, "design", "revisore", tipo, descrizione)

    def completa(self, p):
        for f in p.rglob("*"):
            if f.suffix in (".md", ".json"):
                f.write_text(f.read_text(encoding="utf-8").replace("TODO", "fatto"), encoding="utf-8")
        f = p / "test" / "REPORT.md"
        f.write_text(f.read_text(encoding="utf-8").replace("Esito: NON ESEGUITO", "Esito: SUPERATO"), encoding="utf-8")

    def distribuiti(self):
        return json.loads((self.r / ".claude-plugin/marketplace.json").read_text(encoding="utf-8"))["plugins"]


class TestEco(Base):

    def test_nuovo_prototipo_valido_e_non_distribuito(self):
        for tipo in ("agente", "skill", "entrambi"):
            self.crea("prova-" + tipo, tipo)
        self.assertEqual(eco.verifica(self.r), [])
        self.assertEqual(self.distribuiti(), [])

    def test_rifiuta_nome_duplicato_e_valori_non_validi(self):
        self.crea()
        with self.assertRaises(eco.Errore):
            self.crea()
        with self.assertRaises(eco.Errore):
            self.crea("../fuori")
        with self.assertRaises(eco.Errore):
            self.crea("lunga", descrizione="x" * 201)
        with self.assertRaises(eco.Errore):
            eco.nuovo(self.r, "altro", "inesistente", "revisore", "skill", "d")

    def test_promozione_bloccata_senza_test(self):
        p = self.crea()
        with self.assertRaises(eco.Errore):
            eco.sposta(self.r, "prova", "funzionanti")
        self.assertTrue(p.exists())

    def test_promozione_forzata_registra_il_motivo(self):
        p = self.crea()
        f = p / "test" / "REPORT.md"
        f.write_text(f.read_text(encoding="utf-8").replace("Esito: NON ESEGUITO", "Esito: PARZIALE"), encoding="utf-8")
        for t in p.rglob("*"):
            if t.suffix in (".md", ".json"):
                t.write_text(t.read_text(encoding="utf-8").replace("TODO", "fatto"), encoding="utf-8")
        with self.assertRaises(eco.Errore):
            eco.sposta(self.r, "prova", "funzionanti")
        with self.assertRaises(eco.Errore):
            eco.sposta(self.r, "prova", "funzionanti", forza="  ")
        with self.assertRaises(eco.Errore):
            eco.sposta(self.r, "prova", "archiviati", forza="no")
        self.assertFalse((p / "test" / "FORZATURA.md").exists())
        d = eco.sposta(self.r, "prova", "funzionanti", forza="prova fatta a mano")
        reg = (d / "test" / "FORZATURA.md").read_text(encoding="utf-8")
        self.assertIn("Motivo: prova fatta a mano", reg)
        self.assertIn("PARZIALE", reg)
        self.assertEqual(eco.verifica(self.r), [])

    def test_forza_non_salta_i_todo(self):
        p = self.crea()
        with self.assertRaises(eco.Errore):
            eco.sposta(self.r, "prova", "funzionanti", forza="motivo")
        self.assertTrue(p.exists())
        self.assertFalse((p / "test" / "FORZATURA.md").exists())

    def test_promozione_e_archiviazione(self):
        self.completa(self.crea())
        p = eco.sposta(self.r, "prova", "funzionanti")
        self.assertEqual(p, self.r / "funzionanti/design/revisore/prova")
        self.assertEqual(self.distribuiti()[0]["source"], "./funzionanti/design/revisore/prova")
        self.assertEqual(eco.verifica(self.r), [])
        eco.sposta(self.r, "prova", "archiviati")
        self.assertEqual(self.distribuiti(), [])

    def test_todo_blocca_solo_se_segnaposto(self):
        p = self.crea()
        self.completa(p)
        spec = p / "SPECIFICA.md"
        testo = spec.read_text(encoding="utf-8")
        spec.write_text(testo + "\n- TODO\n", encoding="utf-8")
        with self.assertRaises(eco.Errore):
            eco.sposta(self.r, "prova", "funzionanti")
        spec.write_text(testo + "\nNon lasciare `TODO`.\n", encoding="utf-8")
        eco.sposta(self.r, "prova", "funzionanti")

    def test_rileva_segreti(self):
        (self.r / "nota.md").write_text("ghp_" + "a" * 36, encoding="utf-8")
        (self.r / ".env").write_text("X=1", encoding="utf-8")
        self.assertEqual(len(eco.verifica(self.r)), 2)

    def test_rileva_catalogo_vecchio(self):
        p = self.crea()
        shutil.rmtree(p)
        self.assertTrue(any("non aggiornato" in x for x in eco.verifica(self.r)))


class TestGaranzie(unittest.TestCase):
    NESSUNA = eco.leggi_impostazioni(None)

    def esiti(self, frontmatter, impostazioni=None):
        campi = {}
        for riga in frontmatter.strip().splitlines():
            chiave, _, valore = riga.partition(":")
            campi[chiave.strip()] = valore.strip()
        g = eco.garanzie_agente(campi, impostazioni or self.NESSUNA)
        return {c: livello for c, (livello, _) in g["esiti"].items()}, g["note"]

    def test_sola_lettura_senza_shell_e_blocco(self):
        e, _ = self.esiti("name: a\ntools: Read, Grep, Glob")
        self.assertEqual(e["modifica di file"], eco.BLOCCO)
        self.assertEqual(e["esecuzione di comandi"], eco.BLOCCO)
        self.assertEqual(e["accesso alla rete"], eco.BLOCCO)
        self.assertEqual(e["lettura di file (anche segreti)"], eco.ISTRUZIONE)

    def test_bash_senza_write_non_e_mai_blocco(self):
        e, _ = self.esiti("name: a\ntools: Read, Bash")
        self.assertEqual(e["modifica di file"], eco.PARZIALE)
        self.assertEqual(e["accesso alla rete"], eco.PARZIALE)
        self.assertEqual(e["esecuzione di comandi"], eco.ISTRUZIONE)
        self.assertNotIn(eco.BLOCCO, e.values())

    def test_tools_assente_eredita_tutto(self):
        e, note = self.esiti("name: a")
        self.assertEqual(set(e.values()), {eco.ISTRUZIONE})
        self.assertTrue(any("eredita tutti" in n for n in note))

    def test_deny_su_argomenti_e_parziale_deny_intero_e_blocco(self):
        imp = {"deny_interi": set(), "deny_parziali": {"Bash"}, "sandbox": False}
        e, _ = self.esiti("name: a\ntools: Read, Bash", imp)
        self.assertEqual(e["esecuzione di comandi"], eco.PARZIALE)
        imp = {"deny_interi": {"Bash"}, "deny_parziali": set(), "sandbox": False}
        e, _ = self.esiti("name: a\ntools: Read, Bash", imp)
        self.assertEqual(e["esecuzione di comandi"], eco.BLOCCO)
        self.assertEqual(e["modifica di file"], eco.BLOCCO)

    def test_disallowed_toglie_lo_strumento_intero(self):
        e, _ = self.esiti("name: a\ntools: Read, Bash\ndisallowedTools: Bash(git push *)")
        self.assertEqual(e["esecuzione di comandi"], eco.BLOCCO)

    def test_sandbox_dichiarato_non_migliora(self):
        imp = {"deny_interi": set(), "deny_parziali": set(), "sandbox": True}
        e, note = self.esiti("name: a\ntools: Read, Bash", imp)
        self.assertEqual(e["modifica di file"], eco.PARZIALE)
        self.assertTrue(any("sandbox" in n and "non verificabile" in n for n in note))

    def test_memory_aggiunge_scrittura(self):
        e, _ = self.esiti("name: a\ntools: Read\nmemory: project")
        self.assertEqual(e["modifica di file"], eco.ISTRUZIONE)

    def test_agent_e_mcp_non_verificabili(self):
        e, _ = self.esiti("name: a\ntools: Read, Agent, mcp__srv__tool")
        self.assertEqual(e["modifica di file"], eco.NON_VERIFICABILE)
        self.assertEqual(e["esecuzione di comandi"], eco.NON_VERIFICABILE)

    def test_tools_illeggibile_non_e_blocco(self):
        e, _ = self.esiti("name: a\ntools: ,")
        self.assertEqual(set(e.values()), {eco.NON_VERIFICABILE})

    def test_campi_ignorati_e_sconosciuti(self):
        _, note = self.esiti("name: a\ntools: Read\npermissionMode: plan\nstrumenti: Read")
        self.assertTrue(any("permissionMode" in n and "plugin" in n for n in note))
        self.assertTrue(any("strumenti" in n and "sconosciuto" in n for n in note))

    def test_lista_yaml_e_pacchetto(self):
        r = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, r)
        (r / "agents").mkdir()
        (r / "agents" / "a.md").write_text("---\nname: a\ntools:\n  - Read\n  - Bash\n---\nCorpo\n", encoding="utf-8")
        g = eco.garanzie(r, r)["a"]
        self.assertEqual(g["strumenti"], "Bash, Read")
        (r / "agents" / "a.md").unlink()
        g = eco.garanzie(r, r)["(solo skill)"]
        self.assertEqual({l for l, _ in g["esiti"].values()}, {eco.NON_VERIFICABILE})


class Esito:
    def __init__(self, returncode=0, stdout=""):
        self.returncode, self.stdout = returncode, stdout


class FintoClaude:
    """Sostituisce subprocess.run: registra le chiamate, non avvia nulla."""

    def __init__(self, installati=None, lista_ok=True, versione_ok=True):
        self.chiamate, self.installati = [], installati or []
        self.lista_ok, self.versione_ok = lista_ok, versione_ok

    def __call__(self, comando, **kw):
        self.chiamate.append((comando, kw))
        if comando[1:] == ["--version"]:
            return Esito(0 if self.versione_ok else 1, "2.1.341 (Claude Code)")
        if comando[1:] == ["plugin", "list", "--json"]:
            return Esito(0, json.dumps(self.installati)) if self.lista_ok else Esito(1, "")
        return Esito(0)

    def avvii(self):
        return [c for c, _ in self.chiamate if "--agent" in c]


SPENTE = {"anthropic-skills:docx": "off", "mia": "off", "doctor": "off", "plugin-authoring": "off"}


def casa_finta(test):
    """Cartella utente finta, con una skill personale e una sincronizzata."""
    casa = Path(tempfile.mkdtemp())
    test.addCleanup(shutil.rmtree, casa, True)
    for cartella in ("mia", "synced/account/docx"):
        eco.scrivi(casa / ".claude" / "skills" / cartella / "SKILL.md", "x")
    finta = mock.patch.object(eco.Path, "home", return_value=casa)
    finta.start()
    test.addCleanup(finta.stop)


class TestAvvio(unittest.TestCase):
    """I due avvii, eco.cmd ed eco, e ciò che cambia tra Windows, macOS e Linux."""

    cartella = Path(eco.__file__).resolve().parent

    def controlla(self, comando):
        with tempfile.TemporaryDirectory() as altrove:
            r = subprocess.run(comando, cwd=altrove, capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("usage: eco", r.stdout)

    @unittest.skipUnless(os.name == "nt", "solo Windows")
    def test_eco_cmd(self):
        self.controlla([str(self.cartella / "eco.cmd"), "--help"])

    @unittest.skipIf(os.name == "nt", "solo macOS e Linux")
    def test_eco_sh(self):
        self.controlla([str(self.cartella / "eco"), "--help"])
        with tempfile.TemporaryDirectory() as bin_utente:
            collegamento = Path(bin_utente) / "eco"
            collegamento.symlink_to(self.cartella / "eco")
            self.controlla([str(collegamento), "--help"])

    def test_fine_riga(self):
        self.assertNotIn(b"\r", (self.cartella / "eco").read_bytes())
        cmd = (self.cartella / "eco.cmd").read_bytes()
        self.assertEqual(cmd.count(b"\n"), cmd.count(b"\r\n"))

    def test_comando_mostrato(self):
        comando = ["claude", "--plugin-dir", "/una cartella/x", "--settings", '{"a": true}']
        self.assertEqual(eco.testo_comando(comando, windows=False),
                         """claude --plugin-dir '/una cartella/x' --settings '{"a": true}'""")
        self.assertEqual(eco.testo_comando(comando, windows=True),
                         r'''claude --plugin-dir "/una cartella/x" --settings "{\"a\": true}"''')

    def test_prove_nella_libreria_con_python_o_python3(self):
        argomenti = eco.permessi_prova({"tools": "Bash"}, True)
        self.assertIn("Bash(python strumenti/eco.py *)", argomenti)
        self.assertIn("Bash(python3 strumenti/eco.py *)", argomenti)

    def test_nessun_percorso_personale(self):
        for nome in ("eco.py", "eco.cmd", "eco"):
            testo = (self.cartella / nome).read_text(encoding="utf-8")
            self.assertNotRegex(testo, r"(?i)[a-z]:[\\/]users|/home/|/Users/")


class TestProva(Base):
    """eco prova con un claude finto: nessuna chiamata a pagamento."""

    def setUp(self):
        super().setUp()
        self.p = eco.nuovo(self.r, "prova", "design", "revisore", "agente", "Fa una cosa")
        self.comandi, self.risposta, self.costo, self.scrive = [], "Tutto bene", 0.2, None
        self.giudizio = {"superato": True, "motivo": "ok", "requisiti": [{"rispettato": True}, {"rispettato": True}]}
        self.casi({"id": "a", "breve": True}, {"id": "b"}, {"id": "c", "breve": True, "eseguibile_con_p": False})

    def casi(self, *casi):
        eco.scrivi_json(self.p / "test" / "casi.json",
                        {"casi": [{"richiesta": f"richiesta {c['id']}", "atteso": "x", **c} for c in casi]})

    def claude(self, comando, **kw):
        if comando[1:] == ["--version"]:
            return Esito(0, "2.1.357")
        if comando[1:] == ["plugin", "list", "--json"]:
            return Esito(0, json.dumps([{"id": "altro@negozio"}, {"id": "interno@builtin"}]))
        self.comandi.append((comando, kw))
        if "--json-schema" in comando:
            return Esito(0, json.dumps({"structured_output": self.giudizio, "total_cost_usd": 0.01}))
        if self.scrive:
            (Path(kw["cwd"]) / self.scrive).write_text("x", encoding="utf-8")
        return Esito(0, "\n".join(json.dumps(x) for x in (
            {"type": "assistant", "message": {"content": [{"type": "tool_use", "name": "Read", "input": {}}]}},
            {"type": "result", "subtype": "success", "result": self.risposta, "total_cost_usd": self.costo,
             "num_turns": 4,
             "modelUsage": {"claude-sonnet": {"costUSD": 0.2, "inputTokens": 10, "outputTokens": 1500},
                            "claude-haiku": {"costUSD": 0.0, "inputTokens": 5, "outputTokens": 500}}})))

    def prova(self, **kw):
        uscita = io.StringIO()
        with contextlib.redirect_stdout(uscita):
            codice = eco.prova(self.r, "prova", which=lambda _: "claude", esegui=self.claude, tty=False, si=True, **kw)
        testo = uscita.getvalue()
        m = re.search(r"Risposte: (.+)", testo)
        if m:
            self.addCleanup(shutil.rmtree, Path(m[1]).parent, True)
        return codice, testo

    def esiti(self):
        return eco.leggi_esiti(self.p)

    def test_gli_strumenti_mcp_sono_negati(self):
        memoria = ["mcp__basic-memory__bm_search", "mcp__basic-memory__bm_write"]
        argomenti = eco.permessi_prova({"tools": ", ".join(["Read", *memoria])}, False)
        taglio = argomenti.index("--disallowedTools")
        self.assertEqual(argomenti[:taglio], ["--allowedTools", "Read"])
        self.assertEqual(argomenti[taglio + 1:], ["Bash(claude *)", "Bash(git *)", *memoria])

    def test_serie_breve_su_una_copia_e_salva_gli_esiti(self):
        codice, _ = self.prova()
        self.assertEqual((codice, list(self.esiti())), (0, ["a"]))
        x = self.esiti()["a"]
        self.assertEqual((x["esito"], x["versione"], x["modello"], x["costo_agente"], x["costo_giudice"]),
                         ("SUPERATO", "0.1.0", "claude-sonnet", 0.2, 0.01))
        self.assertEqual((x["token"]["outputTokens"], x["token"]["inputTokens"], x["turni"], x["strumenti"], x["requisiti"]),
                         (2000, 15, 4, 1, [2, 2]))
        comando, kw = self.comandi[0]
        self.assertEqual(kw["input"], "richiesta a")
        cartelle = [comando[i + 1] for i, c in enumerate(comando) if c == "--plugin-dir"] + [kw["cwd"]]
        self.assertFalse([c for c in cartelle if Path(c).is_relative_to(self.r)])
        self.assertIn("Bash(git *)", comando)

    def test_la_prova_disattiva_il_plugin_di_memoria(self):
        self.prova()
        comando = self.comandi[0][0]
        impostazioni = json.loads(comando[comando.index("--settings") + 1])
        self.assertEqual(impostazioni, {"enabledPlugins": {"basic-memory@basicmachines-co": False}, "promptCacheTtl": "5m"})
        self.assertNotIn("--strict-mcp-config", comando)
        self.assertIn("--plugin-dir", comando)

    def leggera(self):
        casa_finta(self)
        eco.scrivi_json(self.p / "scheda.json", {"avvio": "MANUAL", "autonomia": 1, "avvio_leggero": True})

    def test_la_prova_usa_l_avvio_leggero_solo_se_dichiarato_e_da_solo(self):
        self.leggera()
        eco.nuovo(self.r, "aiutante", "design", "revisore", "agente", "Aiuta")
        self.casi({"id": "a", "breve": True}, {"id": "b", "breve": True, "con": ["aiutante"]},
                  {"id": "c", "breve": True, "cartella": "vuoto-sessione-principale"})
        self.prova(giudice=False, tetto=5)
        self.assertEqual({k: x["ambiente"] for k, x in self.esiti().items()},
                         {"a": "leggero", "b": "normale", "c": "normale"})
        a, b, c = [x for x, _ in self.comandi if "-p" in x]
        impostazioni = json.loads(a[a.index("--settings") + 1])
        self.assertIn("--strict-mcp-config", a)
        self.assertEqual(impostazioni, {"syncClaudeAiPlugins": False, "disableClaudeAiConnectors": True,
                                        "disableBundledSkills": True, "promptCacheTtl": "5m",
                                        "skillOverrides": SPENTE, "enabledPlugins":
                                        {"basic-memory@basicmachines-co": False, "altro@negozio": False}})
        for comando in (b, c):
            self.assertNotIn("--strict-mcp-config", comando)
            self.assertNotIn("disableBundledSkills", comando[comando.index("--settings") + 1])

    def test_condizioni_diverse_segnalate_nel_report(self):
        self.prova()
        f = self.p / "test" / "esiti.json"
        dati = eco.leggi_json(f)
        self.assertEqual((dati["serie"][0]["cache"], self.esiti()["a"]["ambiente"]), ("5m", "normale"))
        self.prova()
        self.assertNotIn("condizioni sono diverse", self.report())
        del dati["serie"][0]["cache"], dati["serie"][0]["esecuzioni"][0]["ambiente"]  # serie del metodo precedente
        eco.scrivi_json(f, dati)
        self.leggera()
        self.prova()
        for atteso in ("condizioni sono diverse", "avvio normale, cache 1h", "avvio leggero, cache 5m", "confronta i token"):
            self.assertIn(atteso, self.report())

    def test_chiede_conferma_prima_di_spendere(self):
        with self.assertRaisesRegex(eco.Errore, "--si"), contextlib.redirect_stdout(io.StringIO()):
            eco.prova(self.r, "prova", which=lambda _: "claude", esegui=self.claude, tty=False)
        self.prova(solo_piano=True)
        self.assertEqual((self.comandi, self.esiti()), ([], {}))

    def test_controlli_gratuiti_falliti_prevalgono_sul_giudice(self):
        self.casi({"id": "a", "breve": True, "controlli": {"file": "nessuno", "usa": ["Skill"], "non_usa": ["Read"],
                                                           "contiene": ["assente"], "non_contiene": ["BENE"]}})
        self.scrive = "nuovo.txt"
        codice, _ = self.prova()
        self.assertEqual((codice, self.esiti()["a"]["esito"]), (1, "NON SUPERATO"))
        for atteso in ("nuovo.txt", "non ha usato Skill", "ha usato Read", "assente", "BENE"):
            self.assertIn(atteso, self.esiti()["a"]["motivo"])

    def test_tetto_di_spesa_ferma_la_serie(self):
        self.casi({"id": "a"}, {"id": "b"}, {"id": "c", "tetto": 0.1})
        codice, testo = self.prova(tutti=True, tetto=0.8)
        self.assertEqual((codice, sorted(self.esiti())), (1, ["a", "c"]))
        self.assertIn("tetto di spesa: b", testo)

    def test_peggioramento_e_modello_diverso(self):
        self.prova()
        self.giudizio = {"superato": False, "motivo": "manca | il piano", "requisiti": [{"rispettato": False}, {"rispettato": True}]}
        self.assertNotIn("--model", self.comandi[0][0])
        self.prova(modello="haiku")
        self.assertEqual(self.esiti()["a"]["esito"], "SUPERATO")
        self.costo = 0.1
        self.prova()
        self.assertEqual(self.esiti()["a"]["esito"], "NON SUPERATO")
        testo = self.report()
        for atteso in ("serie precedente", "serie prima", "-100 punti, peggiore", "-50 punti, peggiore", "-50%, migliore",
                       "manca / il piano", "(confronto modello)"):
            self.assertIn(atteso, testo)

    def report(self):
        return (self.p / "test" / "PRESTAZIONI.md").read_text(encoding="utf-8")

    def test_affidabilita_solo_con_ripetizioni(self):
        self.prova()
        self.assertIn("tutte le ripetizioni | non misurato |", self.report())
        self.casi({"id": "a", "breve": True}, {"id": "b", "breve": True, "controlli": {"file": "creati"}})
        self.prova(ripetizioni=3, tetto=10)
        m = eco.misura(eco.leggi_serie(self.p)[-1]["esecuzioni"])
        self.assertEqual((m["accuratezza"], m["affidabilita"], m["completate"], m["costo"]), (50, 50, 100, 0.2 * 6 / 6))
        self.assertEqual(round(m["costo_superata"], 3), 0.4)
        self.assertIn("Solo i 1 casi uguali", self.report())

    def test_giudice_vede_i_file_e_criteri_cambiati_segnalati(self):
        self.scrive = "nuovo.txt"
        self.prova()
        dati = json.loads(self.comandi[1][1]["input"])
        self.assertEqual(dati["file_cambiati"], {"nuovo.txt": "x"})
        self.casi({"id": "a", "breve": True, "atteso": "altro"})
        self.prova()
        self.assertIn("cambiati i criteri di a", self.report())
        serie = eco.leggi_serie(self.p)
        serie[-1]["esecuzioni"][0].update(esito_giudice="NON SUPERATO", motivo="riletto")
        self.assertIn("a: da NON SUPERATO a SUPERATO. riletto", eco.rapporto("prova", serie))

    def test_casi_cambiati_non_si_confrontano(self):
        self.prova()
        self.casi({"id": "a", "breve": True, "richiesta": "un'altra"})
        self.prova()
        self.assertIn("confronto non possibile", self.report())

    def test_prestazioni_di_tutti_e_di_uno(self):
        uscita = io.StringIO()
        with contextlib.redirect_stdout(uscita):
            eco.prestazioni(self.r)
        self.assertIn("mai provato", uscita.getvalue())
        with self.assertRaisesRegex(eco.Errore, "prove salvate"):
            eco.prestazioni(self.r, "prova")
        self.prova()
        with contextlib.redirect_stdout(uscita):
            eco.prestazioni(self.r)
            eco.prestazioni(self.r, "prova")
        self.assertIn("2 000", uscita.getvalue())
        self.assertIn("# Prestazioni di prova", uscita.getvalue())

    def test_giudice_non_leggibile_o_escluso_resta_da_valutare(self):
        self.giudizio = None
        self.prova()
        x = self.esiti()["a"]
        self.assertEqual((x["esito"], x["costo_giudice"]), ("DA VALUTARE", 0.02))
        giudici = [c for c, _ in self.comandi if "--json-schema" in c]
        self.assertEqual((len(giudici), "--safe-mode" in giudici[0]), (2, True))
        self.assertNotIn("--safe-mode", self.comandi[0][0])
        voce = {**x, "costo_giudice": 0}
        self.assertEqual(eco.misura([voce, {**voce, "esito": "SUPERATO"}, {**voce, "esito": "SUPERATO"}])["affidabilita"], 100)
        self.comandi.clear()
        self.prova(giudice=False)
        self.assertEqual(len(self.comandi), 1)

    def test_errori_nei_casi_e_avviso_versione(self):
        with self.assertRaisesRegex(eco.Errore, "inesistenti"):
            self.prova(casi="zzz")
        self.prova()
        self.assertEqual(eco.avvisi_prove(self.r), [])
        f = self.p / ".claude-plugin" / "plugin.json"
        f.write_text(f.read_text(encoding="utf-8").replace("0.1.0", "0.2.0"), encoding="utf-8")
        self.assertIn("versione precedente (a)", eco.avvisi_prove(self.r)[0])
        self.casi({"id": "a", "breve": True, "controlli": {"files": "nessuno"}})
        with self.assertRaisesRegex(eco.Errore, "sconosciuti: files"):
            self.prova()


class TestLauncher(Base):
    def setUp(self):
        super().setUp()
        self.claude = FintoClaude()
        self.which = lambda nome: "C:/bin/claude.exe"

    def agente(self, nome="prova", esito=None):
        p = eco.nuovo(self.r, nome, "design", "revisore", "agente", "Fa una cosa")
        if esito:
            f = p / "test" / "REPORT.md"
            f.write_text(f.read_text(encoding="utf-8").replace("Esito: NON ESEGUITO", f"Esito: {esito}"), encoding="utf-8")
        return p

    def esegui(self, funzione, *args, **kw):
        kw.setdefault("which", self.which)
        kw.setdefault("esegui", self.claude)
        uscita = io.StringIO()
        with contextlib.redirect_stdout(uscita):
            codice = funzione(self.r, *args, **kw)
        return codice, uscita.getvalue()

    def test_stati_ricavati(self):
        self.agente("nuovo-a")
        self.agente("in-prova", "PARZIALE")
        self.completa(self.agente("pronto"))
        eco.sposta(self.r, "pronto", "funzionanti")
        stati = {v["nome"]: v["stato"] for v in eco.agenti(self.r)}
        self.assertEqual(stati, {"nuovo-a": "PROPOSED", "in-prova": "TESTING", "pronto": "APPROVED"})

    def test_list_mostra_nome_versione_stato_percorso_e_salta_le_skill(self):
        self.agente()
        self.crea("solo-skill", "skill")
        uscita = io.StringIO()
        cartella = os.getcwd()
        os.chdir(tempfile.gettempdir())
        try:
            with contextlib.redirect_stdout(uscita):
                self.assertEqual(eco.main(["list"], radice=self.r), 0)
        finally:
            os.chdir(cartella)
        testo = uscita.getvalue()
        self.assertIn("prova", testo)
        self.assertIn("0.1.0", testo)
        self.assertIn("PROPOSED", testo)
        self.assertIn("prototipi/design/revisore/prova", testo)
        self.assertIn("sole skill", testo)
        self.assertEqual(eco.RADICE, Path(eco.__file__).resolve().parent.parent)

    def test_risolvi_nome_mancante_simile_e_solo_skill(self):
        self.agente("revisore-testi")
        with self.assertRaisesRegex(eco.Errore, "Forse: revisore-testi"):
            eco.risolvi(self.r, "revisore-testo")
        self.crea("solo-skill", "skill")
        with self.assertRaisesRegex(eco.Errore, "solo skill"):
            eco.risolvi(self.r, "solo-skill")
        self.assertEqual(len(eco.risolvi(self.r, "revisore-testi:revisore-testi")), 1)

    def test_piu_agenti_o_copie_non_sceglie_da_solo(self):
        p = self.agente()
        (p / "agents" / "secondo.md").write_text("---\nname: secondo\ntools: Read\n---\nx\n", encoding="utf-8")
        with self.assertRaisesRegex(eco.Errore, "ambiguo"):
            self.esegui(eco.chat, "prova", tty=False)
        self.assertEqual(self.claude.avvii(), [])
        codice, _ = self.esegui(eco.chat, "prova", tty=True, chiedi=lambda d: "s" if "Aprire" in d else "2", usa_repo=True)
        self.assertEqual(self.claude.avvii()[0][-1], "prova:secondo")
        copia = self.r / "archiviati" / "design" / "revisore" / "prova"
        shutil.copytree(p, copia)
        with self.assertRaisesRegex(eco.Errore, "ambiguo"):
            self.esegui(eco.chat, "prova:prova", tty=False)

    def test_controlla_nome_interno_e_plugin(self):
        p = self.agente()
        f = p / "agents" / "prova.md"
        f.write_text(f.read_text(encoding="utf-8").replace("name: prova", "name: altro"), encoding="utf-8")
        with self.assertRaisesRegex(eco.Errore, "non coincide con il nome del file"):
            self.esegui(eco.chat, "prova", tty=False)
        f.write_text(f.read_text(encoding="utf-8").replace("name: altro", "name: prova"), encoding="utf-8")
        j = p / ".claude-plugin" / "plugin.json"
        j.write_text(j.read_text(encoding="utf-8").replace('"name": "prova"', '"name": "diverso"'), encoding="utf-8")
        with self.assertRaisesRegex(eco.Errore, "plugin.json"):
            self.esegui(eco.chat, "prova", tty=False)
        self.assertEqual(self.claude.avvii(), [])

    def test_claude_assente_o_non_funzionante(self):
        self.agente()
        with self.assertRaisesRegex(eco.Errore, "(?s)non trovato.*https://code.claude.com/.*claude --version"):
            self.esegui(eco.chat, "prova", tty=False, which=lambda _: None)
        with self.assertRaisesRegex(eco.Errore, "--version"):
            self.esegui(eco.chat, "prova", tty=False, esegui=FintoClaude(versione_ok=False))

    def test_chat_avvia_con_plugin_dir_nella_cartella_corrente_dopo_il_riepilogo(self):
        p = self.agente()
        cartella = os.getcwd()
        stampato_prima = []
        finto = self.claude

        def esegui(comando, **kw):
            if "--agent" in comando:
                stampato_prima.append(uscita.getvalue())
            return finto(comando, **kw)

        uscita = io.StringIO()
        with contextlib.redirect_stdout(uscita):
            codice = eco.chat(self.r, "prova", tty=False, which=self.which, esegui=esegui)
        self.assertEqual(codice, 0)
        comando, kw = [c for c in finto.chiamate if "--agent" in c[0]][0]
        self.assertEqual(comando, ["C:/bin/claude.exe", "--plugin-dir", str(p), "--agent", "prova:prova"])
        self.assertNotIn("cwd", kw)
        self.assertEqual(os.getcwd(), cartella)
        for atteso in ("0.1.0", "PROPOSED", str(p), cartella):
            self.assertIn(atteso, stampato_prima[0])
        self.assertFalse(any("install" in c for c, _ in finto.chiamate))

    def test_avvio_leggero_solo_per_chi_lo_dichiara_e_da_solo(self):
        casa_finta(self)
        p = self.agente()
        self.agente("aiutante")
        capo = eco.nuovo(self.r, "capo", "organizzazione", "orchestratore", "agente", "Coordina")
        self.claude.installati = [{"id": "altro@negozio"}, {"id": "vecchio@synced"}, {"id": "interno@builtin"}]

        def comando(nome="prova", **kw):
            testo = self.esegui(eco.chat, nome, tty=True, chiedi=lambda _: "s", **kw)[1]
            return self.claude.avvii()[-1], testo

        normale, testo = comando()
        self.assertNotIn("--settings", normale)
        self.assertNotIn("leggero", testo)
        eco.scrivi_json(p / "scheda.json", {"avvio": "MANUAL", "autonomia": 1, "avvio_leggero": True})
        leggero, testo = comando()
        self.assertEqual(leggero[:-1], [*normale, "--strict-mcp-config", "--settings"])
        self.assertEqual(json.loads(leggero[-1]), {
            "syncClaudeAiPlugins": False, "disableClaudeAiConnectors": True, "disableBundledSkills": True,
            "skillOverrides": SPENTE, "enabledPlugins": {"altro@negozio": False, "vecchio@synced": False}})
        self.assertRegex(testo, r"Avvio: +leggero")
        for altro, testo in (comando(con="aiutante"), comando("capo", con="prova"), comando("aiutante")):
            self.assertNotIn("--settings", altro)
            self.assertNotIn("leggero", testo)
        eco.scrivi_json(capo / "scheda.json", {"avvio": "MANUAL", "autonomia": 1, "avvio_leggero": "sì"})
        self.assertIn("scheda.json: avvio_leggero deve essere true o false", eco.controlla_pacchetto(self.r, capo))
        self.assertNotIn("--settings", comando("capo")[0])

    def test_copia_installata_richiede_una_scelta(self):
        self.agente()
        self.claude.installati = [{"id": "prova@ecosistema-agenti-ai", "version": "0.0.9", "scope": "user", "enabled": True}]
        with self.assertRaisesRegex(eco.Errore, "--usa-repo"):
            self.esegui(eco.chat, "prova", tty=False)
        codice, testo = self.esegui(eco.chat, "prova", tty=True, chiedi=lambda _: "n")
        self.assertEqual((codice, self.claude.avvii()), (1, []))
        self.assertIn("0.0.9", testo)
        self.esegui(eco.chat, "prova", tty=True, chiedi=lambda _: "s")
        self.esegui(eco.chat, "prova", tty=False, usa_repo=True)
        self.assertEqual(len(self.claude.avvii()), 2)

    def test_chiede_sempre_conferma_prima_di_aprire_claude(self):
        self.agente()
        self.agente("aiutante", "PARZIALE")

        def prova(*risposte):
            coda = iter(risposte)
            return self.esegui(eco.chat, "prova", tty=True, con="aiutante", chiedi=lambda _: next(coda))

        for risposte in (["n"], ["", "boh", "no"], ["", "", ""]):
            codice, testo = prova(*risposte)
            self.assertEqual((codice, self.claude.avvii()), (1, []))
            self.assertIn("Avvio annullato", testo)
        self.assertRegex(testo, r"- aiutante +0\.1\.0 +prototipi")
        self.assertEqual((prova("", "sì")[0], len(self.claude.avvii())), (0, 1))

    def test_copie_non_verificabili_richiedono_conferma(self):
        self.agente()
        self.claude.lista_ok = False
        with self.assertRaisesRegex(eco.Errore, "--usa-repo"):
            self.esegui(eco.chat, "prova", tty=False)
        self.assertEqual(self.claude.avvii(), [])

    def test_solo_comando_e_archiviati(self):
        self.agente()
        codice, testo = self.esegui(eco.chat, "prova", tty=False, solo_comando=True)
        self.assertEqual((codice, self.claude.avvii()), (0, []))
        self.assertIn("--plugin-dir", testo)
        self.completa(self.agente("vecchio"))
        eco.sposta(self.r, "vecchio", "archiviati")
        with self.assertRaisesRegex(eco.Errore, "archiviato"):
            self.esegui(eco.chat, "vecchio", tty=False)

    def test_orchestratore_carica_funzionanti_e_prototipi_provati(self):
        self.completa(self.agente("pronto"))
        pronto = eco.sposta(self.r, "pronto", "funzionanti")
        bozza = self.agente("bozza")
        capo = eco.nuovo(self.r, "capo", "organizzazione", "orchestratore", "agente", "Coordina")

        def cartelle(nome, **kw):
            self.esegui(eco.chat, nome, tty=False, **kw)
            c = self.claude.avvii()[-1]
            return [c[i + 1] for i, x in enumerate(c) if x == "--plugin-dir"]

        self.assertEqual(cartelle("capo"), [str(capo), str(pronto)])
        self.assertEqual(cartelle("capo", con="bozza, pronto,capo"), [str(capo), str(pronto), str(bozza)])
        self.assertEqual(cartelle("bozza"), [str(bozza)])
        rapporto = bozza / "test" / "REPORT.md"
        testo = rapporto.read_text(encoding="utf-8")
        for esito, caricati in (("PARZIALE", [capo, pronto, bozza]), ("FALLITO", [capo, pronto])):
            rapporto.write_text(testo.replace("Esito: NON ESEGUITO", f"Esito: {esito}"), encoding="utf-8")
            self.assertEqual(cartelle("capo"), [str(p) for p in caricati])
        self.assertEqual(cartelle("bozza", con="pronto"), [str(bozza), str(pronto)])
        with self.assertRaisesRegex(eco.Errore, "non esiste"):
            cartelle("capo", con="assente")
        eco.sposta(self.r, "pronto", "archiviati")
        with self.assertRaisesRegex(eco.Errore, "non viene caricato"):
            cartelle("capo", con="pronto")

    def test_deprecato_non_avviato_ne_distribuito(self):
        self.completa(self.agente("vecchio"))
        eco.sposta(self.r, "vecchio", "funzionanti")
        p = eco.sposta(self.r, "vecchio", "DEPRECATED")
        self.assertEqual(p, self.r / "DEPRECATED/design/revisore/vecchio")
        self.assertEqual(self.distribuiti(), [])
        self.assertEqual([v["stato"] for v in eco.agenti(self.r)], ["DEPRECATED"])
        self.assertEqual(eco.verifica(self.r), [])
        with self.assertRaisesRegex(eco.Errore, "deprecato"):
            self.esegui(eco.chat, "vecchio", tty=False)

    def test_info(self):
        p = self.agente()
        self.claude.installati = [{"id": "prova@ecosistema-agenti-ai", "version": "0.0.9", "scope": "project", "enabled": False}]
        codice, testo = self.esegui(eco.info, "prova", tty=False)
        self.assertEqual(codice, 0)
        for atteso in ("prova:prova", "PROPOSED", "0.1.0", str(p), "Read, Glob, Grep", "coerenti",
                       "0.0.9", "disattivata", "eco chat prova", "BLOCCO VERIFICATO"):
            self.assertIn(atteso, testo)
        _, testo = self.esegui(eco.info, "prova", tty=False, which=lambda _: None)
        self.assertIn("non verificabile", testo)
        self.assertEqual(self.claude.avvii(), [])

    def test_menu(self):
        self.agente("alfa")
        self.agente("beta")
        codice, testo = self.esegui(eco.menu, tty=False)
        self.assertEqual(codice, 0)
        self.assertIn("eco chat <nome>", testo)
        risposte = iter(["9", "i2", "q"])
        codice, testo = self.esegui(eco.menu, tty=True, chiedi=lambda _: next(risposte))
        self.assertEqual((codice, self.claude.avvii()), (0, []))
        self.assertIn("Scelta non valida", testo)
        self.assertIn("beta:beta", testo)
        codice, _ = self.esegui(eco.menu, tty=True, chiedi=lambda d: "s" if "Aprire" in d else "1")
        self.assertEqual(self.claude.avvii()[0][-1], "alfa:alfa")

    def test_main_senza_argomenti_e_comandi_esistenti(self):
        self.agente()
        uscita = io.StringIO()
        with mock.patch.object(eco, "interattivo", return_value=False), contextlib.redirect_stdout(uscita):
            self.assertEqual(eco.main([], radice=self.r), 0)
            self.assertEqual(eco.main(["catalogo"], radice=self.r), 0)
            self.assertEqual(eco.main(["verifica"], radice=self.r), 0)
            self.assertEqual(eco.main(["garanzie", "prova"], radice=self.r), 0)
        self.assertIn("PROPOSED", uscita.getvalue())


if __name__ == "__main__":
    unittest.main()
