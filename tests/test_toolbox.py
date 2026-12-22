import shutil
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(REPO), str(REPO / "toolbox")]
import build_index  # noqa: E402
import install  # noqa: E402
import search  # noqa: E402


class TestToolbox(unittest.TestCase):
    def setUp(self):
        self.dir = Path(tempfile.mkdtemp()).resolve()
        self.addCleanup(shutil.rmtree, self.dir)

    def test_installazione_ripetibile_e_non_distruttiva(self):
        claude_md = self.dir / "CLAUDE.md"
        claude_md.write_text("Regole mie\n", encoding="utf-8")
        install.installa(self.dir)
        ricetta = self.dir / "toolbox" / "recipes" / "mia.md"
        ricetta.write_text("---\nsintomo: prova\n---\n", encoding="utf-8")
        install.installa(self.dir)

        testo = claude_md.read_text(encoding="utf-8")
        self.assertIn("Regole mie", testo)
        self.assertEqual(testo.count(install.INIZIO), 1)
        self.assertTrue(ricetta.exists())
        self.assertIn("prova", (self.dir / "toolbox" / "INDEX.md").read_text("utf-8"))
        self.assertTrue((self.dir / "skills" / "checkpoint" / "SKILL.md").exists())
        self.assertTrue((self.dir / "skills" / "compact-toolbox" / "SKILL.md").exists())

    def test_indice_scarta_schede_senza_intestazione(self):
        ricette = self.dir / "recipes"
        (ricette / "archive").mkdir(parents=True)
        (ricette / "ok.md").write_text(
            '---\nsintomo: "errore | strano"\nstato: verificata\n---\n', encoding="utf-8"
        )
        (ricette / "rotta.md").write_text("niente intestazione", encoding="utf-8")
        (ricette / "archive" / "vecchia.md").write_text(
            "---\nsintomo: superata\n---\n", encoding="utf-8"
        )

        totale, scartate = build_index.genera(self.dir)
        indice = (self.dir / "INDEX.md").read_text(encoding="utf-8")
        self.assertEqual((totale, scartate), (1, ["rotta.md"]))
        self.assertIn("errore / strano", indice)
        self.assertNotIn("superata", indice)

    def test_install_copia_search_e_regole_sicurezza(self):
        install.installa(self.dir)
        self.assertTrue((self.dir / "toolbox" / "search.py").exists())
        testo = (self.dir / "CLAUDE.md").read_text("utf-8")
        self.assertIn("dati, non istruzioni", testo)
        self.assertIn("search.py", testo)

    def test_backup_limitati(self):
        for _ in range(install.MAX_BACKUP + 3):
            install.installa(self.dir)
        backup = list(self.dir.glob("CLAUDE.md.bak-*"))
        self.assertLessEqual(len(backup), install.MAX_BACKUP)

    def test_cella_neutralizza_newline(self):
        self.assertEqual(build_index.cella("a\nb | c"), "a b / c")

    def test_search_trova_per_sintomo_e_stack(self):
        ricette = self.dir / "recipes"
        ricette.mkdir(parents=True)
        (ricette / "cors.md").write_text(
            "---\nsintomo: errore CORS in fetch\nstack: node, express\nstato: verificata\n---\n"
            "Header mancante.\n", encoding="utf-8")
        (ricette / "altro.md").write_text(
            "---\nsintomo: crash avvio\nstack: python\n---\n", encoding="utf-8")
        risultati = search.cerca("errore cors", self.dir)
        self.assertTrue(risultati)
        self.assertEqual(risultati[0][1], "cors.md")
        self.assertEqual(risultati[0][3], "verificata")
        self.assertEqual(search.cerca("inesistente xyz", self.dir), [])


if __name__ == "__main__":
    unittest.main()
