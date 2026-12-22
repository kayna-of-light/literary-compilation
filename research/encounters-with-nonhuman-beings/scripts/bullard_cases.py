"""Segment Bullard 1987 vol. 2 (AFU scan) into its cases and read Bullard's own marginal motif codes per case.

Text source: assets/bullard_vol2.pdf (not committed), text layer read with PyMuPDF. The segmentation follows
mood_vs_fruits.py; anchors for headers the scan garbled are whitespace-tolerant, so all 314 coded records resolve.
Used by the registered tests of 2026-12-22."""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
SPECIAL = {"051": "061. Carlos Acevedo", "111": "1 1 1 •", "116": "tt6. Fred Reagan", "138": "139. •John Hodges",
           "163": "163~. Patty Roach", "169": "169~ Francisco Nunez", "180a": '190a. "Philip Osborne"',
           "181a": "18ta. HVirginia Horton", "191a": "191 a. WilliaM J. HerrMann", "192i": "1921.", "196c": "196c.",
           "223": '"Jeaaica Rolfe"'}


def text():
    import pymupdf
    d = pymupdf.open(HERE / "assets/bullard_vol2.pdf")
    return "\n".join(p.get_text() for p in d)


def _loose(s):
    return re.compile(r"\s*".join(re.escape(c) for c in s if not c.isspace()))


def records(name):
    out, seen = [], set()
    for l in open(HERE / "assets" / name, encoding="utf-8"):
        r = json.loads(l)
        k = r["case"] if r["case"] not in seen else r["case"] + "_dup"
        seen.add(k)
        out.append((k, r))
    return out


def segments(t):
    A = records("quality_codes_A.jsonl")
    cur, pos, ids = t.find("001. "), {}, []
    for k, r in A:
        c = r["case"]
        if c in SPECIAL:
            m = _loose(SPECIAL[c]).search(t, cur)
            p = m.start() if m else -1
        elif c == "220":
            p = t.find("AnonyMous Man I March 20, 1978", cur)
            if p < 0:
                p = t.find("March 20, 1978", cur) - 40
        else:
            num, let = re.match(r"(\d{3})([a-i]?)$", c).groups()
            digits = r"\s?".join({"1": "[1lIt]"}.get(ch, ch) for ch in num.lstrip("0") or "0")
            pat = re.compile(r"(?<![\w(/<\-])0{0,2}" + digits + (r"\s?" + let if let else "") +
                             r"\s?[\.·~,•:]\s?(?=.{0,300}?(?:Investigation|Rating|\sI\s|Type:|Duration:|CoMplex))", re.S)
            m = pat.search(t, cur)
            p = m.start() if m else -1
        if p < 0 or p - cur > 60000:
            raise ValueError(f"unresolved case {k}")
        pos[k] = p
        ids.append(k)
        cur = p + 5
    end = re.compile(r"NaMe\s+Case").search(t, cur).start()      # the index follows case 270
    return {k: t[pos[k]: pos[ids[i + 1]] if i + 1 < len(ids) else end] for i, k in enumerate(ids)}


# scan variants: 1 as l, I or t; 0 as O; a leading B as 8 and S as 5 are left out (not needed here)
CODE = re.compile(r"(?<![\w\-])([EAXUMWTC])\s?([0-9lIOt])\s?([0-9lIO])\s?([0-9lIO])(?:\s?\.\s?(\d))?(?![\w])")
FIX = str.maketrans({"l": "1", "I": "1", "O": "0", "t": "1"})


def codes(s):
    """Set of codes in a segment: 'A101', and 'A101.4' for a sub-code (sub-codes do not add the parent)."""
    out = set()
    for m in CODE.finditer(s):
        base = m.group(1) + "".join(m.group(i) for i in (2, 3, 4)).translate(FIX)
        out.add(base + ("." + m.group(5) if m.group(5) else ""))
    return out
