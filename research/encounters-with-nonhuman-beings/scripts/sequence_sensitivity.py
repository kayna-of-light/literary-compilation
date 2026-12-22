"""Sensitivity of the replicated set result (tests 6 and 8). Descriptive; the registered verdicts are in the two test scripts."""
import json
import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats
import sequence_test_2 as t

k1 = {k["id"]: k for k in json.load(open(t.A / "sequence_key.json", encoding="utf-8"))}
k2 = {k["id"]: k for k in json.load(open(t.A / "sequence_key_2.json", encoding="utf-8"))}
R = {"test 6, coder 1": ("sequence_codes_1.jsonl", k1), "test 6, coder 2 (60)": ("sequence_codes_2.jsonl", k1),
     "test 8, coder 1": ("replication_codes_1.jsonl", k2), "test 8, coder 2, other model (60)": ("replication_codes_2.jsonl", k2)}


def raw(codes, key):
    d = pd.DataFrame([dict(corpus=key[i]["corpus"], source=key[i]["source"], lw=np.log(key[i]["words"]), other=bool(r["other"]), episode=bool(r["episode"]), **{f: r[f] > 0 for f in t.FN}) for i, r in codes.items()])
    d["n"] = d[t.CORE].sum(axis=1); d["set2"] = d.n >= 2; d["three"] = d[["RECEIVE", "INSTRUCT", "RETURNED"]].sum(axis=1) >= 2
    return d


share = lambda d, c="set2": {x: f"{int(g[c].sum())}/{len(g)} ({g[c].mean():.0%})" for x, g in d.groupby("corpus")}
fr = {}
for lab, (f, k) in R.items():
    d = fr[lab] = raw(t.rd(f), k)
    print(lab, "\n   no filter:", share(d), "\n   filter   :", share(d[d.other & d.episode]))
a = pd.concat([fr["test 6, coder 1"], fr["test 8, coder 1"]])
for lab, d in (("pooled, filter", a[a.other & a.episode]), ("pooled, no filter", a)):
    for y in ("set2", "three"):
        for c in ("abduction", "nde"):
            s = d[d.corpus.isin([c, "dream"])]; m = sm.Logit(s[y].astype(float), sm.add_constant(pd.DataFrame({"x": (s.corpus == c).astype(float), "lw": s.lw}))).fit(disp=0)
            lo, hi = np.exp(m.conf_int().loc["x"]); print(f"{lab} {y}: {c} vs dream OR {np.exp(m.params['x']):.1f} [{lo:.1f}, {hi:.1f}]")
d = a[a.other & a.episode]; x, y = [d[d.corpus == c].three for c in ("abduction", "nde")]
diff = x.mean() - y.mean(); se = np.sqrt(x.mean() * (1 - x.mean()) / len(x) + y.mean() * (1 - y.mean()) / len(y))
print(f"\nset without INSPECT: abduction {x.sum()}/{len(x)} {x.mean():.1%}, nde {y.sum()}/{len(y)} {y.mean():.1%}, difference {diff:+.1%} 90% CI [{diff-1.645*se:+.1%}, {diff+1.645*se:+.1%}]")
q = json.load(open(t.A / "sequence_key.json", encoding="utf-8"))
F = dict((r["case"], r) for r in (json.loads(l) for l in open(t.A / "form_codes.jsonl", encoding="utf-8")))
ab = d[d.corpus == "abduction"].copy(); ab["recall"] = [F[s.replace("_dup", "")]["RECALL"] for s in ab.source]
print("abductions, set by recall:", {r: f"{int(g.set2.sum())}/{len(g)} ({g.set2.mean():.0%})" for r, g in ab.groupby("recall")})
g = ab[ab.recall == "conscious"]; h = d[d.corpus == "dream"]
print("conscious recall only vs dreams, Fisher p:", stats.fisher_exact([[g.set2.sum(), (~g.set2).sum()], [h.set2.sum(), (~h.set2).sum()]])[1])
