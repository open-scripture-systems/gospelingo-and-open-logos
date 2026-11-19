"""Lexicon and commentary data for the study workspace, from public-domain works with a recorded source.

Lexicon     G. Abbott-Smith, A Manual Greek Lexicon of the New Testament (1922), the TEI edition of
            translatable-exegetical-tools (text and markup public domain). Where it has no entry under a
            Strong's number, the brief STEPBible entry (TBESG, CC BY 4.0, itself edited from Abbott-Smith) is
            used and says so.
Commentary  Jamieson, Fausset and Brown (1871) and Adam Clarke (1810 to 1826), as served by the Free Use Bible
            API under the Public Domain Mark (scripts/fetch_commentary.py).

Everything is turned into a small, fixed set of HTML tags here, with all text escaped, so the page can show an
entry as it is. A verse reference inside the New Testament becomes a button the page can follow.
"""
import html
import json
import re
import xml.etree.ElementTree as ET

LANG = {"grc": "grc", "heb": "he", "arc": "arc", "lat": "la", "hbo": "he"}
XML_LANG = "{http://www.w3.org/XML/1998/namespace}lang"

LEXICONS = {
    "as": {"en": "Abbott-Smith, Manual Greek Lexicon of the New Testament (1922)",
           "ja": "アボット＝スミス『新約聖書ギリシア語小辞典』（1922年、英語）", "source": "abbott-smith"},
    "tb": {"en": "STEPBible brief lexicon (TBESG), edited from Abbott-Smith",
           "ja": "STEPBible 簡略辞書（TBESG、Abbott-Smith を編集、英語）", "source": "tbesg"},
}
COMMENTARIES = {
    "jamieson-fausset-brown": {"short": "JFB", "en": "Jamieson, Fausset and Brown (1871)",
                               "ja": "ジェイミソン・フォーセット・ブラウン注解（1871年、英語）", "source": "jfb"},
    "adam-clarke": {"short": "Clarke", "en": "Adam Clarke's Commentary (1810 to 1826)",
                    "ja": "アダム・クラーク注解（1810〜1826年、英語）", "source": "clarke"},
}
SOURCES = [
    {"id": "abbott-smith", "name": "G. Abbott-Smith, A Manual Greek Lexicon of the New Testament (New York: Scribner's, 1922)",
     "used": "Lexicon panel: the entry for the word in view",
     "license": "Public domain, the text and its TEI markup", "license_url": "https://github.com/translatable-exegetical-tools/Abbott-Smith#source-and-copyright",
     "url": "https://github.com/translatable-exegetical-tools/Abbott-Smith",
     "credit": "Marked up in TEI by the Abbott-Smith project (translatable-exegetical-tools). The scanned PDF in that repository is not used.",
     "changes": "Entries reduced to simple HTML; page breaks and occurrence counts left out; verse references made into links."},
    {"id": "tbesg", "name": "STEPBible TBESG (Translators Brief lexicon of Extended Strongs for Greek)",
     "used": "Lexicon panel: the entry where Abbott-Smith has none under that Strong's number",
     "license": "CC BY 4.0", "license_url": "https://creativecommons.org/licenses/by/4.0/",
     "url": "https://github.com/STEPBible/STEPBible-Data",
     "credit": "Data created by www.STEPBible.org based on work at Tyndale House Cambridge. Source: STEPBible.github.io/STEPBible-Data",
     "changes": "Reduced to the entry text; verse references made into links."},
    {"id": "jfb", "name": "Jamieson, Fausset and Brown, Commentary Critical and Explanatory on the Whole Bible (1871)",
     "used": "Commentary panel, New Testament",
     "license": "Public domain by age (1871); served under the Public Domain Mark 1.0", "license_url": "https://creativecommons.org/publicdomain/mark/1.0/",
     "url": "https://bible.helloao.org/api/c/jamieson-fausset-brown/books.json",
     "credit": "Digitized text from the Free Use Bible API (bible.helloao.org), which does not name the printing it was keyed from.",
     "changes": "None to the wording. Split into paragraphs by verse."},
    {"id": "clarke", "name": "Adam Clarke, The Holy Bible with a Commentary and Critical Notes (1810 to 1826)",
     "used": "Commentary panel, New Testament",
     "license": "Public domain by age (1826); served under the Public Domain Mark 1.0", "license_url": "https://creativecommons.org/publicdomain/mark/1.0/",
     "url": "https://bible.helloao.org/api/c/adam-clarke/books.json",
     "credit": "Digitized text from the Free Use Bible API (bible.helloao.org), which does not name the printing it was keyed from.",
     "changes": "None to the wording. Split into paragraphs by verse."},
]
# the API's USFM book ids, in the order of the 27 books
USFM = "MAT MRK LUK JHN ACT ROM 1CO 2CO GAL EPH PHP COL 1TH 2TH 1TI 2TI TIT PHM HEB JAS 1PE 2PE 1JN 2JN 3JN JUD REV".split()


def esc(text):
    return html.escape(text or "", quote=True)


def strong_key(raw):
    m = re.match(r"^G0*(\d+)$", raw.strip())
    return "G%04d" % int(m.group(1)) if m else None


def local(tag):
    return tag.rsplit("}", 1)[-1] if isinstance(tag, str) else ""


class AbbottSmith:
    """entries: Strong's number -> HTML. osis_to_code: {'Matt': 'Mat', ...} to make references followable."""

    def __init__(self, path, osis_to_code):
        self.codes = osis_to_code
        self.entries = {}
        for _, el in ET.iterparse(str(path), events=("end",)):
            if local(el.tag) != "entry":
                continue
            keys = [strong_key(k) for k in (el.get("n") or "").split("|")[1:]]
            body = re.sub(r"\s+", " ", self.inner(el)).strip()
            for k in keys:
                if k and body:
                    self.entries[k] = (self.entries[k] + '<hr class="lx-more">' + body) if k in self.entries else body
            el.clear()

    def ref(self, osis):
        m = re.match(r"^([0-9A-Za-z]+)\.(\d+)\.(\d+)", osis or "")
        code = self.codes.get(m.group(1)) if m else None
        return f"{code}.{int(m.group(2))}.{int(m.group(3))}" if code else None

    def inner(self, el):
        out = esc(el.text)
        for child in el:
            out += self.render(child) + esc(child.tail)
        return out

    def render(self, el):
        tag = local(el.tag)
        if not tag or tag == "pb" or (tag == "note" and el.get("type") == "occurrencesNT"):
            return ""
        body = self.inner(el)
        if tag == "orth":
            return f'<b lang="grc">{body}</b>'
        if tag == "form":
            return f'<span class="lx-form">{body}</span>'
        if tag == "foreign":
            lang = LANG.get(el.get(XML_LANG, ""), "")
            return f'<span lang="{lang}">{body}</span>' if lang else body
        if tag == "etym":
            return f'<span class="lx-etym">{body}</span>'
        if tag == "sense":
            n = el.get("n")
            return '<div class="lx-sense">' + (f'<span class="lx-n">{esc(n)}</span> ' if n else "") + body + "</div>"
        if tag == "gloss":
            return f"<b>{body}</b>"
        if tag in ("emph", "hi", "title"):
            return f"<i>{body}</i>"
        if tag == "re":
            return f'<div class="lx-re">{body}</div>'
        if tag == "ref":
            to = self.ref(el.get("osisRef"))
            return f'<button class="lx-ref" data-ref="{to}">{body}</button>' if to else body
        return body


def read_tbesg(path, prefix="G"):
    """extended Strong's -> (gloss, HTML of the entry). prefix "H" reads TBESH, the Hebrew brief lexicon, the same way."""
    out = {}
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        cols = line.split("\t")
        if len(cols) < 8 or not re.match(r"^" + prefix + r"\d{4}", cols[0]):
            continue
        key = cols[1].split("=")[0].strip()
        parts = []
        for piece in re.split(r"(<[^>]*>)", cols[7].strip()):
            low = piece.lower().replace(" ", "")
            if not piece.startswith("<"):
                parts.append(esc(piece).replace("__", " "))
            elif low in ("<b>", "</b>", "<i>", "</i>"):
                parts.append(low)
            elif low.startswith("<br"):
                parts.append("<br>")
            elif low.startswith("<ref="):
                m = re.search(r"([1-3]?[A-Za-z]{2,3})\.(\d+)\.(\d+)", piece)
                parts.append(f'<button class="lx-ref" data-ref="{m.group(1)}.{int(m.group(2))}.{int(m.group(3))}">' if m else "<span>")
            elif low == "</ref>":
                parts.append("\0")          # closes whichever of the two the opening tag was
        text, stack = "", []
        for p in parts:
            if p.startswith("<button"):
                stack.append("</button>")
            elif p == "<span>":
                stack.append("</span>")
            if p == "\0":
                text += stack.pop() if stack else ""
            else:
                text += p
        out[key] = (cols[6].strip(), text + "".join(reversed(stack)))
    return out


def lexicon_shards(lex, abbott, tbesg, books):
    """shard name -> {Strong's: {"as": html} or {"tb": html}} for every Strong's number in the build."""
    shards, stats = {}, {"as": 0, "tb": 0, "none": 0}
    for s in lex:
        base = s[:5]
        entry = None
        if base in abbott.entries:
            entry = {"as": abbott.entries[base]}
        elif s in tbesg or base in tbesg:
            entry = {"tb": (tbesg.get(s) or tbesg[base])[1]}
        stats["as" if entry and "as" in entry else "tb" if entry else "none"] += 1
        if entry:
            # keep only references to books that are built
            entry = {k: re.sub(r'<button class="lx-ref" data-ref="([^."]+)[^"]*">(.*?)</button>',
                               lambda m: m.group(0) if m.group(1) in books else m.group(2), v) for k, v in entry.items()}
            shards.setdefault(s[:3], {})[s] = entry
    return shards, stats


def commentary_chapter(folder, work, book_index, ch):
    """{"intro": [paragraphs], "v": [[verse, [paragraphs]], ...]} for one chapter, or None if there is no file."""
    path = folder / work / USFM[book_index] / f"{ch}.json"
    if not path.exists():
        return None
    d = json.loads(path.read_text(encoding="utf-8"))["chapter"]

    def paras(text):
        return [re.sub(r"\s+", " ", p).strip() for p in re.split(r"\n\s*\n|\n", text or "") if p.strip()]

    out = {"intro": paras(d.get("introduction")), "v": []}
    for item in d.get("content", []):
        if item.get("type") != "verse":
            continue
        text = [p for part in item.get("content", []) if isinstance(part, str) for p in paras(part)]
        if text:
            out["v"].append([item["number"], text])
    return out
