import shutil
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(REPO), str(REPO / "toolbox")]
import build_index  # noqa: E402
import install  # noqa: E402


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


if __name__ == "__main__":
    unittest.main()
