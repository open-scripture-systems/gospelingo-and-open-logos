"""The draft alignment pipeline for a second Japanese text (scripts/kougo_align_prep.py and
scripts/kougo_align_check.py with --text jpnm). The Kougo-yaku stays the default, with its old paths."""
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import kougo_align_prep as prep  # noqa: E402
import kougo_align_check as check  # noqa: E402


class TextChoice(unittest.TestCase):
    def test_default_is_kougo_with_its_old_folder(self):
        tid, d = prep.text_arg([])
        self.assertEqual(tid, "kougo")
        self.assertEqual(d, ROOT / "data" / "kougo-align")
        self.assertEqual(prep.ALIGN_TEXTS["kougo"]["built"], "kougo-nt-alignment.jsonl")

    def test_jpnm_has_its_own_folder(self):
        tid, d = prep.text_arg(["--text", "jpnm"])
        self.assertEqual((tid, d), ("jpnm", ROOT / "data" / "jpnm-align"))

    def test_unknown_text_stops(self):
        with self.assertRaises(SystemExit):
            prep.text_arg(["--text", "sty2026"])

    def test_only_texts_with_a_checked_open_licence(self):
        # research/japanese-strongs-plan.md: a text joins only after its licence is checked. STY2026's gate is closed.
        self.assertEqual(set(prep.ALIGN_TEXTS), {"kougo", "jpnm"})

    def test_renumbered_verses_point_at_greek_refs(self):
        self.assertEqual(prep.JPNM_RENUMBER["Rom.14.24"], "Rom.16.25")
        self.assertEqual(prep.JPNM_JOIN["3Jn.1.14"], ["3Jn.1.15"])


class JpnmDraft(unittest.TestCase):
    D = ROOT / "data" / "jpnm-align"

    def test_manifest_covers_the_new_testament(self):
        manifest = json.loads((self.D / "manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(len({m["batch"][:3] for m in manifest}), 27)

    def test_every_out_file_names_a_batch_in_the_manifest(self):
        names = {m["batch"] for m in json.loads((self.D / "manifest.json").read_text(encoding="utf-8"))}
        outs = {p.stem for p in (self.D / "out").glob("*.tsv")}
        self.assertTrue(outs)
        self.assertLessEqual(outs, names)

    def test_out_files_pass_the_checker(self):
        if not (self.D / "batches").is_dir():
            self.skipTest("run scripts/kougo_align_prep.py --text jpnm first (needs data/raw)")
        check.D, check.BUILT = self.D, "jpnm-nt-alignment.jsonl"
        check._BOOK.clear()
        try:
            for p in sorted((self.D / "out").glob("*.tsv")):
                errors, rows = check.check(p.stem)
                self.assertEqual(errors, [], p.stem)
                self.assertTrue(rows)
        finally:
            check.D, check.BUILT = ROOT / "data" / "kougo-align", "kougo-nt-alignment.jsonl"
            check._BOOK.clear()


if __name__ == "__main__":
    unittest.main()
