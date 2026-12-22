"""Descriptive, after test 7 and after reading Arcana Coelestia §§5380-5384: who are the beings that examine and do no more?
No verdicts. Codes: examination_codes_1.jsonl (blind), quality_codes_A.jsonl (blind, conduct), form_codes.jsonl, Bullard's motif codes."""
import json
from collections import Counter
import pandas as pd
import bullard_cases as b

C = {r["case"]: r for r in (json.loads(l) for l in open(b.HERE / "assets/examination_codes_1.jsonl", encoding="utf-8"))}
Q, F = dict(b.records("quality_codes_A.jsonl")), dict(b.records("form_codes.jsonl")); seg = b.segments(b.text()); n = lambda c: int(c[1:4])
d = pd.DataFrame([dict(case=k, conduct=Q[k]["CONDUCT"], form=F[k]["FORM"], recall=F[k]["RECALL"], motif=b.codes(seg[k]), **{x: C[k][x] == "yes" for x in ("EXAM", "TAKING", "HARM", "GIVING")}) for k in C])
e = d[d.EXAM].copy(); e["tk"] = e.TAKING | e.HARM
e["kind"] = ["both" if g and t else "gives" if g else "takes or harms" if t else "examines only" for g, t in zip(e.GIVING, e.tk)]
print("cases with an examination:", len(e), Counter(e.kind))
print("\nconduct toward distress, by kind\n", pd.crosstab(e.kind, e.conduct).to_string())
print("\nform, by kind\n", pd.crosstab(e.kind, e.form).to_string())
print("\nrecall, by kind\n", pd.crosstab(e.kind, e.recall).to_string())
has = lambda c, a, z: any(x[0] == "X" and a <= n(x) <= z for x in c)
m = d[[any(x[0] == "X" and 200 <= n(x) <= 270 for x in c) for c in d.motif]]
hd, rp = m.motif.map(lambda c: has(c, 240, 257)), m.motif.map(lambda c: has(c, 260, 265))
print(f"\nBullard's own codes: examination in {len(m)}; head, nerves or mind {hd.sum()}; reproductive {rp.sum()}; either {(hd | rp).sum()}")
t = d.motif.map(lambda c: bool(c & {"B905", "B910"})); print("instruction to keep silent or forget (M118, M119):", int(d.motif.map(lambda c: bool(c & {"M118", "M119"})).sum()), "of", len(d))
