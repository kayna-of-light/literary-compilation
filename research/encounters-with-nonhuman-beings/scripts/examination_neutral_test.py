"""Registered test 7 (synthesis/preregistration_examination_neutral.md). Written before the codes were read."""
import json
import sys
from pathlib import Path
import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats
sys.path.insert(0, str(Path(__file__).resolve().parent))
import bullard_cases as b

rd = lambda f: {r["case"]: r for r in (json.loads(l) for l in open(b.HERE / "assets" / f, encoding="utf-8") if l.strip())}
C1, C2 = rd("examination_codes_1.jsonl"), rd("examination_codes_2.jsonl")
F, Q = dict(b.records("form_codes.jsonl")), dict(b.records("quality_codes_A.jsonl"))
seg = b.segments(b.text())
K = ["EXAM", "TAKING", "HARM", "GIVING"]


def kappa(x, y):
    x, y = np.array(x), np.array(y); po = (x == y).mean(); pe = sum((x == v).mean() * (y == v).mean() for v in (True, False))
    return (po - pe) / (1 - pe)


want = [k for k, r in Q.items() if r.get("being_present")]
print("coded", len(C1), "missing", sorted(set(want) - set(C1)), "unknown", sorted(set(C1) - set(want)))
both = sorted(set(C1) & set(C2)); print("Agreement on", len(both))
for c in K:
    x, y = [C1[i][c] == "yes" for i in both], [C2[i][c] == "yes" for i in both]
    print(f"  {c}: κ {kappa(x, y):.2f} (yes {sum(x)}/{sum(y)})")
d = pd.DataFrame([dict(case=k, end=Q[k]["END"], form=F[k].get("FORM"), ll=np.log(len(seg[k])), **{c: C1[k][c] == "yes" for c in K}) for k in want if k in C1])
print("Totals:", d[K].sum().to_dict(), "of", len(d))
u = d[d.end == "use"]; n0 = int((~u.TAKING & ~u.HARM).sum()); s = n0 / len(u); lo, hi = stats.binomtest(n0, len(u)).proportion_ci(method="wilson")
print(f"\nN1: former `use` {len(u)}; neither taking nor harm {n0} = {s:.1%} [{lo:.1%}, {hi:.1%}] ->", "Hit" if s >= .33 else "Miss" if s < .15 else "Underdetermined")
print("   of those, examination:", int((u.EXAM & ~u.TAKING & ~u.HARM).sum()), "| giving as well:", int((u.GIVING & ~u.TAKING & ~u.HARM).sum()))
d["tk"] = d.TAKING | d.HARM
g = d[d.form.isin(["humanoid", "human", "light_or_formless"])].copy(); g["hl"] = (g.form != "humanoid").astype(float)
out = []
for lab, y, x in (("N2 GIVING, human or light vs humanoid", "GIVING", g.hl), ("N3 TAKING or HARM, humanoid vs human or light", "tk", 1 - g.hl)):
    m = sm.Logit(g[y].astype(float), sm.add_constant(pd.DataFrame({"x": x, "ll": g.ll}))).fit(disp=0); lo, hi = np.exp(m.conf_int().loc["x"])
    out.append((lab, np.exp(m.params["x"]), lo, hi, stats.norm.sf(m.tvalues["x"])))
ps = sorted(o[4] for o in out); hol = {ps[0]: min(1, 2 * ps[0]), ps[1]: min(1, max(2 * ps[0], ps[1]))}
for lab, o, lo, hi, p in out:
    print(f"{lab}: OR {o:.2f} [{lo:.2f}, {hi:.2f}] Holm one-sided p {hol[p]:.4f} ->", "Hit" if o > 1 and hol[p] < .05 else "Miss" if o <= 1 else "Underdetermined")
print("\nBy form (share yes, %)"); print((d.groupby("form")[K + ["tk"]].mean() * 100).round(1).assign(n=d.groupby("form").size()).to_string())
print("\nFour ends without the examination, by form")
d["end2"] = np.select([d.GIVING & ~d.tk, d.tk & ~d.GIVING, d.GIVING & d.tk], ["gives", "takes/harms", "both"], "neither")
print(pd.crosstab(d.form, d.end2).to_string())
