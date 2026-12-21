"""Registered test 3 (synthesis/preregistration_mood_vs_fruits.md).
Segments the raw OCR text of Bullard 1987 vol. 2 (margin motif codes included) into the cases coded by
coder A, extracts Bullard's MOOD+/AFTER+/AFTER- codes per case, and tests H7 and H8 against coder A's END."""
import json
import math
import re
import sys
from collections import Counter
from pathlib import Path

from scipy import stats

HERE = Path(__file__).resolve().parent.parent
RAW = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/tmp/claude-0/cases/full.txt")  # pages.json joined (see mask_form_words.py)
t = RAW.read_text()
A = [json.loads(l) for l in open(HERE / "assets/quality_codes_A.jsonl")]
F = {}
for l in open(HERE / "assets/form_codes.jsonl"):
    r = json.loads(l)
    k = r["case"] if r["case"] not in F else r["case"] + "_dup"
    F[k] = r

# explicit anchors for headers the scan garbled (as resolved by the coders)
SPECIAL = {"051": "061. Carlos Acevedo", "111": "1 1 1 •", "116": "tt6. Fred Reagan", "163": "163~. Patty Roach",
           "169": "169~ Francisco Nunez", "180a": '190a. "Philip Osborne"', "181a": "18ta. HVirginia Horton",
           "191a": "191 a. WilliaM J. HerrMann", "223": '"Jeaaica Rolfe"', "220": None,
           "138": "139. •John Hodges", "192i": "1921.", "196c": "196c."}
start = t.find("001. ")
pos, cur, ids = {}, start, []
for r in A:
    c = r["case"]
    key = c if c not in pos else c + "_dup"
    if c in SPECIAL and SPECIAL[c]:
        p = t.find(SPECIAL[c], cur)
    elif c in SPECIAL:
        p = t.find("AnonyMous Man I March 20, 1978", cur)
        if p < 0:
            p = t.find("March 20, 1978", cur) - 40
    else:
        m = re.match(r"(\d{3})([a-i]?)$", c)
        num, let = m.group(1), m.group(2)
        digits = r"\s?".join({"1": "[1lIt]"}.get(ch, ch) for ch in num.lstrip("0") or "0")
        pat = re.compile(r"(?<![\w(/<\-])0{0,2}" + digits + (r"\s?" + let if let else "") +
                         r"\s?[\.·~,•:]\s?(?=.{0,300}?(?:Investigation|Rating|\sI\s|Type:|Duration:|CoMplex))", re.S)
        mm = pat.search(t, cur)
        p = mm.start() if mm else -1
    if p < 0 or p - cur > 60000:
        print("UNRESOLVED", c, p - cur if p >= 0 else None)
        continue
    pos[key] = p
    ids.append(key)
    cur = p + 5
end = t.find("NaMe Case", cur)
seg = {}
for i, k in enumerate(ids):
    seg[k] = t[pos[k]: pos[ids[i + 1]] if i + 1 < len(ids) else end]

CODE = re.compile(r"(?<![\w\-])([EA])\s?([0-9lIO])\s?([0-9lIO])\s?([0-9lIO])(?:\.\d)?(?![\w])")


def codes(s):
    out = set()
    for m in CODE.finditer(s):
        d = "".join(m.group(i) for i in (2, 3, 4)).replace("l", "1").replace("I", "1").replace("O", "0")
        out.add(m.group(1) + d)
    return out


MOOD = {"E300", "E301", "E302"}
APOS = {"A120", "A125", "A130", "A131", "A133"}
ANEG = {f"A{n}" for n in range(110, 120)} | {"A138", "A139"}

rows = []
bykey = {}
for r in A:
    k = r["case"] if r["case"] not in bykey else r["case"] + "_dup"
    bykey[k] = r
for k in ids:
    r = bykey[k]
    if not r.get("being_present"):
        continue
    e = {"help": "help", "use": "uc", "control": "uc"}.get(r.get("END"))
    if not e:
        continue
    cs = codes(seg[k])
    rows.append(dict(case=k, end=e, mood=bool(cs & MOOD), apos=bool(cs & APOS), aneg=bool(cs & ANEG),
                     form=F.get(k, {}).get("FORM"), nchar=len(seg[k])))
print("cases segmented:", len(ids), "of", len(A), "| analysed (END help/use/control):", len(rows))
print("segment length median chars:", sorted(r["nchar"] for r in rows)[len(rows) // 2])
allc = Counter()
for k in ids:
    allc.update(codes(seg[k]))
print("code sanity: E300", allc["E300"], "E301", allc["E301"], "E302", allc["E302"], "A131", allc["A131"], "A115", allc["A115"], "A138", allc["A138"])


def tab(pred, outcome):
    a = sum(1 for r in rows if pred(r) and r[outcome]); b = sum(1 for r in rows if pred(r) and not r[outcome])
    c = sum(1 for r in rows if not pred(r) and r[outcome]); d = sum(1 for r in rows if not pred(r) and not r[outcome])
    return [[a, b], [c, d]]


help_ = lambda r: r["end"] == "help"
uc = lambda r: r["end"] == "uc"
nh = sum(help_(r) for r in rows); nu = sum(uc(r) for r in rows)
for o in ["mood", "apos", "aneg"]:
    print(f"{o}: help {sum(r[o] for r in rows if help_(r))}/{nh}  use-control {sum(r[o] for r in rows if uc(r))}/{nu}")

# H7
t7 = tab(help_, "mood")
p1 = t7[0][0] / nh; p2 = t7[1][0] / nu
d = p1 - p2
se = math.sqrt(p1 * (1 - p1) / nh + p2 * (1 - p2) / nu)
ub90 = d + 1.645 * se
_, p7 = stats.fisher_exact(t7, alternative="greater")
v7 = "Hit" if ub90 < 0.15 else ("Miss" if (p7 < 0.05 and d >= 0.15) else "Underdetermined")
print(f"\nH7: d = {d:.3f} (help {p1:.3f} - use/control {p2:.3f}); 90% CI upper {ub90:.3f}; one-sided p (help higher) {p7:.4f} -> {v7}")

# H8
ta = tab(help_, "apos")
_, pa = stats.fisher_exact(ta, alternative="greater")
tb = tab(uc, "aneg")
_, pb = stats.fisher_exact(tb, alternative="greater")


def orr(tb_):
    (a, b), (c, d_) = tb_
    return ((a + .5) * (d_ + .5)) / ((b + .5) * (c + .5)) if 0 in (a, b, c, d_) else a * d_ / (b * c)


ora, orb = orr(ta), orr(tb)
adj = sorted([pa, pb])
ha = min(1, 2 * min(pa, pb)); hb = min(1, max(ha, max(pa, pb)))
pa_adj, pb_adj = (ha, hb) if pa <= pb else (hb, ha)
print(f"H8a AFTER+ help vs use/control: table {ta} OR {ora:.2f} one-sided p {pa:.4f} Holm {pa_adj:.4f}")
print(f"H8b AFTER- use/control vs help: table {tb} OR {orb:.2f} one-sided p {pb:.4f} Holm {pb_adj:.4f}")
if ora > 1 and orb > 1 and pa_adj < .05 and pb_adj < .05:
    v8 = "Hit"
elif ora <= 1 or orb <= 1:
    v8 = "Miss"
else:
    v8 = "Underdetermined"
print("H8 ->", v8)

print("cases with any coded lasting aftereffect:", sum(1 for r in rows if r["apos"] or r["aneg"]), "of", len(rows))
g = [r for r in rows if r["form"] == "humanoid" and r["end"] == "uc"]
print(f"\nDescriptive, humanoid use/control (n={len(g)}): MOOD+ {sum(r['mood'] for r in g)}, AFTER+ {sum(r['apos'] for r in g)}, AFTER- {sum(r['aneg'] for r in g)}")
both = sum(1 for r in g if r["mood"] and r["aneg"])
print(f"  humanoid users with MOOD+ and AFTER- both: {both}")
