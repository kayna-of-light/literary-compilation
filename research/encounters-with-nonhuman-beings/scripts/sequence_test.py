"""Registered test 6 (synthesis/preregistration_common_sequence.md). Written before the codes were read."""
import json
from itertools import combinations
from pathlib import Path
import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

A = Path(__file__).resolve().parent.parent / "assets"
rd = lambda f: {str(r["id"]).zfill(3): r for r in (json.loads(l) for l in open(A / f, encoding="utf-8") if l.strip())}
key = {k["id"]: k for k in json.load(open(A / "sequence_key.json", encoding="utf-8"))}
C1, C2 = rd("sequence_codes_1.jsonl"), rd("sequence_codes_2.jsonl")
FN = ["RECEIVE", "INSPECT", "PLACE", "INSTRUCT", "RETURNED"]
CORE = ["RECEIVE", "INSPECT", "INSTRUCT", "RETURNED"]
PAIRS = [("RECEIVE", "INSPECT"), ("RECEIVE", "INSTRUCT"), ("INSPECT", "INSTRUCT")]
INNER = {"mind", "memory_or_life", "moral_or_spiritual"}
SELF, WORLD = {"living_or_inner_state", "own_task_or_future"}, "world_events"


def kappa(x, y):
    x, y = np.array(x), np.array(y)
    po = (x == y).mean(); pe = sum((x == v).mean() * (y == v).mean() for v in set(x) | set(y))
    return (po - pe) / (1 - pe) if pe < 1 else float("nan")


print("coded", len(C1), "second", len(C2), "missing", sorted(set(key) - set(C1)))
both = sorted(set(C1) & set(C2))
print("\nAgreement on", len(both), "accounts")
for f in ["episode", "other"]:
    print(f"  {f}: κ {kappa([bool(C1[i][f]) for i in both], [bool(C2[i][f]) for i in both]):.2f}")
for f in FN:
    x, y = [C1[i][f] > 0 for i in both], [C2[i][f] > 0 for i in both]
    print(f"  {f}: κ {kappa(x, y):.2f}  agree {np.mean(np.array(x) == np.array(y)):.2f}  (n yes {sum(x)}/{sum(y)})")
bi = [i for i in both if C1[i]["INSPECT"] and C2[i]["INSPECT"]]
print("  inner object of INSPECT, where both saw one:", len(bi), "agree", sum(bool(INNER & set(C1[i]["inspect_object"])) == bool(INNER & set(C2[i]["inspect_object"])) for i in bi))
bt = [i for i in both if C1[i]["INSTRUCT"] and C2[i]["INSTRUCT"]]
for lab, g in (("self topic", lambda r: bool(SELF & set(r["instruct_topic"]))), ("world topic", lambda r: WORLD in r["instruct_topic"])):
    print(f"  {lab}, where both saw INSTRUCT ({len(bt)}): κ {kappa([g(C1[i]) for i in bt], [g(C2[i]) for i in bt]):.2f}")
op = [(C1[i][a] < C1[i][b], C2[i][a] < C2[i][b]) for i in both for a, b in combinations(FN, 2)
      if all(C[i][q] for C in (C1, C2) for q in (a, b)) and C1[i][a] != C1[i][b] and C2[i][a] != C2[i][b]]
print("  order of a pair, where both coders have it:", len(op), "agree", sum(x == y for x, y in op))

d = pd.DataFrame([dict(id=i, corpus=key[i]["corpus"], lw=np.log(key[i]["words"]), episode=bool(r["episode"]), other=bool(r["other"]),
                       **{f: r[f] for f in FN}, obj=set(r["inspect_object"]), top=set(r["instruct_topic"])) for i, r in C1.items()])
print("\nDrawn:", d.corpus.value_counts().to_dict())
d = d[d.episode & d.other].copy()
CO = ["abduction", "nde", "dream"]
print("Analysed (one episode, another being present):", d.corpus.value_counts().to_dict())
d["n"] = sum((d[f] > 0).astype(int) for f in CORE)
d["set2"] = d.n >= 2
print("\nShares present (%)")
print((d.assign(**{f: d[f] > 0 for f in FN}).groupby("corpus")[FN + ["set2"]].mean() * 100).round(1).reindex(CO).to_string())
print("mean number of the four:", d.groupby("corpus").n.mean().round(2).to_dict())

print("\nQ1")
res = []
for c in ("abduction", "nde"):
    s = d[d.corpus.isin([c, "dream"])]
    m = sm.Logit(s.set2.astype(float), sm.add_constant(pd.DataFrame({"x": (s.corpus == c).astype(float), "lw": s.lw}))).fit(disp=0)
    lo, hi = np.exp(m.conf_int().loc["x"]); res.append((c, np.exp(m.params["x"]), stats.norm.sf(m.tvalues["x"]), lo, hi))
ps = sorted(r[2] for r in res); hol = {ps[0]: min(1, 2 * ps[0]), ps[1]: min(1, max(2 * ps[0], ps[1]))}
for c, o, p, lo, hi in res:
    print(f"  {c} vs dream: OR {o:.2f} [{lo:.2f}, {hi:.2f}] Holm one-sided p {hol[p]:.2g}")
print("  ->", "Hit" if all(o > 1 and hol[p] < .05 for _, o, p, _, _ in res) else "Miss" if any(o <= 1 for _, o, *_ in res) else "Underdetermined")

print("\nQ2")


def conc(r):
    v = [1.0 if r[a] < r[b] else 0.5 if r[a] == r[b] else 0.0 for a, b in PAIRS if r[a] and r[b]]
    return np.mean(v) if v else np.nan


d["conc"] = d.apply(conc, axis=1); ok = {}
for c in CO:
    v = d[d.corpus == c].conc.dropna()
    w = v[v != .5] - .5
    p = stats.wilcoxon(w, alternative="greater").pvalue if len(w) else float("nan")
    ok[c] = (v.mean(), p)
    det = {f"{a}<{b}": f"{sum(r[a] < r[b] for _, r in g.iterrows())}/{len(g)}" for a, b in PAIRS for g in [d[(d.corpus == c) & (d[a] > 0) & (d[b] > 0)]]}
    print(f"  {c}: n {len(v)} mean {v.mean():.2f} one-sided p {p:.3g}  {det}")
print("  ->", "Hit" if all(ok[c][0] > .5 and ok[c][1] < .05 for c in CO[:2]) else "Miss" if any(ok[c][0] <= .5 for c in CO[:2]) else "Underdetermined")

print("\nQ3")
for c in CO:
    g = d[(d.corpus == c) & (d.INSPECT > 0)]; k = sum(bool(o & INNER) for o in g.obj); b = sum("body" in o for o in g.obj)
    print(f"  {c}: INSPECT {len(g)}, inner object {k}, body {b}, both {sum(bool(o & INNER) and 'body' in o for o in g.obj)}")
    if c == "abduction" and len(g):
        s = k / len(g); lo, hi = stats.binomtest(k, len(g)).proportion_ci(method="wilson")
        print(f"  -> share {s:.2f} [{lo:.2f}, {hi:.2f}]", "Hit" if s >= .25 else "Miss" if s < .10 else "Underdetermined")

print("\nQ4"); V = {}
for c in CO:
    g = d[(d.corpus == c) & (d.INSTRUCT > 0)]
    s, w = np.array([bool(t & SELF) for t in g.top]), np.array([WORLD in t for t in g.top])
    b1, b2 = int((s & ~w).sum()), int((w & ~s).sum()); p = stats.binomtest(b1, b1 + b2, .5, alternative="greater").pvalue if b1 + b2 else float("nan")
    V[c] = (s.mean(), w.mean(), p); print(f"  {c}: INSTRUCT {len(g)}, person {s.sum()} ({s.mean():.0%}), world events {w.sum()} ({w.mean():.0%}), McNemar one-sided p {p:.3g}")
print("  ->", "Hit" if all(V[c][0] > V[c][1] and V[c][2] < .05 for c in CO[:2]) else "Miss" if any(V[c][0] <= V[c][1] for c in CO[:2]) else "Underdetermined")
