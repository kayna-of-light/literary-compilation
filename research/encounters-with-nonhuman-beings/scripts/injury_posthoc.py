"""Post hoc, after test 5 was read. Does the link between exposure injury and examination survive how thoroughly a case
was investigated, how much of everything the report records, and how it was recalled? No verdicts."""
import re
import sys
from pathlib import Path
import numpy as np
import pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parent))
import bullard_cases as b
import injury_vs_encounter as t5

d = t5.frame(); seg = b.segments(b.text())


def rating(s):
    m = re.search(r"Rat\s?i?\s?ng\s?[:;]?\s*([0-5])\s*[<\(]\s*([0-5])", s)
    return (int(m.group(1)), int(m.group(2))) if m else (np.nan, np.nan)


d["inv"], d["rel"] = zip(*[rating(seg[k]) for k in d.case])
excl = t5.EXPO | t5.INNER | t5.PROC
d["rich"] = [np.log1p(len([c for c in b.codes(seg[k]) if c not in excl and not (c[0] == "X" and 200 <= t5.num(c) <= 270)])) for k in d.case]
d["hyp"] = d.recall.isin(["hypnosis", "both"]).astype(float); d["uncon"] = [("E202" in b.codes(seg[k])) for k in d.case]
print("ratings read:", d.inv.notna().sum(), "of", len(d))
for lab, xs in (("length", ["loglen"]), ("length, richness", ["loglen", "rich"]), ("length, richness, investigation, reliability, hypnosis", ["loglen", "rich", "inv", "rel", "hyp"])):
    s = d.dropna(subset=[x for x in xs])
    for y in ("expo", "inner"):
        m = t5.fit(s, y, ["exam", "outer"] + xs); lo, hi = np.exp(m.conf_int().loc["exam"])
        print(f"  {y:5s} ~ exam | {lab}: OR {np.exp(m.params['exam']):.2f} [{lo:.2f}, {hi:.2f}] p {m.pvalues['exam']:.3f} (n {len(s)})")
m = t5.fit(d, "expo", ["uncon", "exam", "loglen"]); lo, hi = np.exp(m.conf_int().loc["uncon"])
print(f"  exposure ~ witness unconscious (E202), with exam and length: OR {np.exp(m.params['uncon']):.2f} [{lo:.2f}, {hi:.2f}] p {m.pvalues['uncon']:.3f}; E202 in {int(d.uncon.sum())}")
