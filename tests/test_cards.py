"""Verse cards (frontends/workspace/cards.json, shown by vcard.js): the hand-made pieces must be the Kougo-yaku verse
as it stands, their readings must be the source's readings except where a card says so, every word number must be a
word of the verse, and the panel must show a card, mark a draft as a draft and open the word behind a piece.
Needs the built workspace data (and Playwright for the page tests), like test_workspace.py."""
import json
import os
import re
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import test_workspace as tw
from test_workspace import sync_playwright, DATA, SITE

CARDS = json.loads((SITE / "cards.json").read_text(encoding="utf-8"))["cards"]
MARKS = re.compile(r"[、。・「」『』（）\s]")


def kana(s):
    return MARKS.sub("", s)


class CardFile(unittest.TestCase):
    def test_every_card_has_what_the_panel_shows(self):
        self.assertEqual([c["ref"] for c in CARDS], ["Gen.1.1", "Rom.6.23", "Jhn.3.16", "Mat.6.9"])
        for c in CARDS:
            self.assertIn("checked_by", c)
            self.assertEqual(len(c["words"]), 5, c["ref"])
            for p in c["pieces"]:
                self.assertTrue(p["ja"] and p["yomi"] and p["en"] and isinstance(p["o"], list), (c["ref"], p))
            if "hear" in c:
                self.assertTrue(c["hear"]["en"] and c["hear"]["ja"], c["ref"])
        self.assertNotIn(chr(0x2014), json.dumps(CARDS, ensure_ascii=False))

    def test_the_site_holds_the_card_back_until_it_is_named(self):
        sys.path.insert(0, str(tw.ROOT / "scripts"))
        import site_parts
        self.assertEqual(site_parts.HELD_VCARD, ["vcard.js", "cards.json"])
        self.assertNotIn("vcard.js", site_parts.WS_CODE)


@unittest.skipUnless((DATA / "manifest.json").exists(), "run scripts/build_workspace.py first")
class CardsAgainstTheTexts(unittest.TestCase):
    def test_pieces_are_the_verse_unchanged_and_readings_are_the_source_readings(self):
        for c in CARDS:
            book, ch, v = c["ref"].split(".")
            segs = tw.load(f"t/kougo/{book}/{ch}.json")["v"][v]
            self.assertEqual("".join(p["ja"] for p in c["pieces"]), "".join(s[0] for s in segs), c["ref"])
            source = kana("".join(s[1] or s[0] for s in segs))
            ours = kana("".join(p["yomi"] for p in c["pieces"]))
            differs = c.get("yomi_differs", [])
            if not differs:
                self.assertEqual(ours, source, c["ref"])
                continue
            # a card may read a piece differently from the source only where it says so, and says what the source has
            for d in differs:
                piece = c["pieces"][d["piece"]]
                self.assertIn(kana(d["source"]), source, c["ref"])
                ours = ours.replace(kana(piece["yomi"]), kana(d["source"]), 1)
            self.assertEqual(ours, source, c["ref"])

    def test_every_word_number_is_a_word_of_the_verse(self):
        for c in CARDS:
            book, ch, v = c["ref"].split(".")
            ot = tw.load("manifest.json")["books"][book].get("ot")
            verse = [x for x in tw.load(f"t/{'hbo' if ot else 'grc'}/{book}/{ch}.json")["verses"] if x["v"] == int(v)][0]
            have = {w["n" if ot else "i"] for w in verse["w"] if w.get("n" if ot else "i")}
            used = [n for p in c["pieces"] for n in p["o"]]
            self.assertTrue(set(used) <= have, (c["ref"], sorted(set(used) - have)))
            self.assertEqual(len(used), len(set(used)), c["ref"])            # one word stands behind one piece


@unittest.skipUnless(sync_playwright and (DATA / "manifest.json").exists(), "needs Playwright and built data")
class CardPanel(unittest.TestCase):
    setUpClass = tw.Page.__dict__['setUpClass']
    tearDownClass = tw.Page.__dict__['tearDownClass']
    open = tw.Page.__dict__['open']

    def card(self, ref, width=1440):
        page = self.open(width=width, wait=".vs")
        if width > 900:
            tw.rail_open(page, "vcard")
        else:                                                              # a phone keeps the rail in a drawer
            page.evaluate("workspace.ensurePanel('vcard').api.setActive()")
        page.wait_for_selector(".vc h2")
        b, c, v = ref.split(".")
        page.evaluate("([b, c, v]) => workspace.go(b, c, v)", [b, int(c), int(v)])
        return page

    def test_a_verse_without_a_card_lists_the_verses_that_have_one(self):
        page = self.card("Jhn.1.1")
        page.wait_for_selector(".vc [data-vgo]")
        self.assertEqual(page.eval_on_selector_all(".vc [data-vgo]", "ns => ns.map(n => n.dataset.vgo)"), [c["ref"] for c in CARDS])
        page.click('.vc [data-vgo="Jhn.3.16"]')
        page.wait_for_selector(".vc .vc-rows")
        self.assertEqual(page.evaluate("[workspace.state.book, workspace.state.ch, workspace.state.v]"), ["Jhn", 3, 16])
        self.assertEqual(self.errors, [])

    def test_john_3_16_piece_by_piece_says_who_checked_it_and_the_greek_opens_word_study(self):
        page = self.card("Jhn.3.16")
        page.wait_for_selector(".vc .vc-rows > li")
        self.assertEqual(page.locator(".vc .vc-rows > li").count(), 12)
        signed = [c for c in CARDS if c["ref"] == "Jhn.3.16"][0]["checked_by"]
        if signed:                                                         # a card a person signed names that person
            self.assertFalse(page.is_visible(".vc .ows-draft"))
            self.assertIn(signed, page.inner_text(".vc"))
        else:                                                              # no person has signed it: it says so
            self.assertTrue(page.is_visible(".vc .ows-draft"))
        row = page.locator(".vc .vc-rows > li").nth(1)
        self.assertEqual(row.locator(".vc-ja").inner_text(), "そのひとり子を")
        self.assertEqual(row.locator(".vc-yomi").inner_text(), "そのひとりごを")
        self.assertEqual(tw.nfc(row.locator(".vc-o .w").first.inner_text()), tw.nfc("μονογενῆ"))
        self.assertEqual(page.locator(".vc .vc-words li").count(), 5)
        row.locator(".vc-o").first.click()
        self.assertEqual(page.evaluate("workspace.state.strong"), "G3439")
        self.assertEqual(self.errors, [])

    def test_genesis_1_1_shows_the_hebrew_and_english_screens_read_in_english(self):
        page = self.card("Gen.1.1")
        page.wait_for_selector(".vc .vc-rows > li")
        self.assertEqual(page.locator(".vc .vc-rows > li").count(), 5)
        self.assertEqual(page.locator('.vc .vc-o [lang="hbo"]').count(), 5)
        page.locator(".vc .vc-o").first.click()
        self.assertEqual(page.evaluate("WS.hsel"), "H7225G")
        self.assertEqual(self.errors, [])

    def test_a_phone_keeps_the_card_inside_its_tile(self):
        page = self.card("Rom.6.23", width=375)
        page.wait_for_selector(".vc .vc-rows > li")
        self.assertLessEqual(page.evaluate("document.documentElement.scrollWidth"), 375)
        self.assertTrue(page.evaluate("(() => { const e = document.querySelector('.vc'); return e.scrollWidth <= e.clientWidth + 1; })()"))  # no sideways scroll in the tile
        self.assertEqual(self.errors, [])


if __name__ == "__main__":
    unittest.main()
