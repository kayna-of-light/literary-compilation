"""Registered test 8 (synthesis/preregistration_common_sequence_replication.md). Written before the codes were read."""
import json
from pathlib import Path
import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

A = Path(__file__).resolve().parent.parent / "assets"
rd = lambda f: {str(r["id"]).zfill(3): r for r in (json.loads(l) for l in open(A / f, encoding="utf-8") if l.strip())}
FN = ["RECEIVE", "INSPECT", "PLACE", "INSTRUCT", "RETURNED"]; CORE = [f for f in FN if f != "PLACE"]
PAIRS = [("RECEIVE", "INSPECT"), ("RECEIVE", "INSTRUCT"), ("INSPECT", "INSTRUCT")]
INNER = {"mind", "memory_or_life", "moral_or_spiritual"}; CO = ["abduction", "nde", "dream"]


def kappa(x, y):
    x, y = np.array(x), np.array(y)
    po = (x == y).mean(); pe = sum((x == v).mean() * (y == v).mean() for v in set(x) | set(y))
    return (po - pe) / (1 - pe) if pe < 1 else float("nan")


def holm(p):
    o = np.argsort(p); out, m = np.empty(len(p)), 0
    for r, i in enumerate(o):
        m = max(m, (len(p) - r) * p[i]); out[i] = min(1, m)
    return out


def table(codes, key):
    d = pd.DataFrame([dict(id=i, corpus=key[i]["corpus"], source=key[i]["source"], lw=np.log(key[i]["words"]), episode=bool(r["episode"]),
                           other=bool(r["other"]), **{f: r[f] for f in FN}, obj=set(r["inspect_object"]), about=r.get("message_about")) for i, r in codes.items()])
    d = d[d.episode & d.other].copy(); d["n"] = sum((d[f] > 0).astype(int) for f in CORE); d["set2"] = d.n >= 2
    d["conc"] = d.apply(lambda r: np.mean(v) if (v := [1.0 if r[a] < r[b] else .5 if r[a] == r[b] else 0. for a, b in PAIRS if r[a] and r[b]]) else np.nan, axis=1)
    return d


def settest(d):
    res = []
    for c in CO[:2]:
        s = d[d.corpus.isin([c, "dream"])]
        m = sm.Logit(s.set2.astype(float), sm.add_constant(pd.DataFrame({"x": (s.corpus == c).astype(float), "lw": s.lw}))).fit(disp=0)
        res.append((c, np.exp(m.params["x"]), *np.exp(m.conf_int().loc["x"]), stats.norm.sf(m.tvalues["x"])))
    return res


def order(d, c):
    v = d[d.corpus == c].conc.dropna(); w = v[v != .5] - .5
    return len(v), v.mean(), stats.wilcoxon(w, alternative="greater").pvalue if len(w) else float("nan")


def main():
    key = {k["id"]: k for k in json.load(open(A / "sequence_key_2.json", encoding="utf-8"))}
    C1, C2 = rd("replication_codes_1.jsonl"), rd("replication_codes_2.jsonl"); both = sorted(set(C1) & set(C2))
    print("coded", len(C1), "missing", sorted(set(key) - set(C1)), "| second coder, other model:", len(both)); kap = {}
    for f in ("episode", "other"):
        print(f"  {f}: κ {kappa([bool(C1[i][f]) for i in both], [bool(C2[i][f]) for i in both]):.2f}")
    for f in FN:
        x, y = [C1[i][f] > 0 for i in both], [C2[i][f] > 0 for i in both]; kap[f] = kappa(x, y); print(f"  {f}: κ {kap[f]:.2f} (yes {sum(x)}/{sum(y)})")
    kap["set2"] = kappa(*[[sum(C[i][f] > 0 for f in CORE) >= 2 for i in both] for C in (C1, C2)]); print(f"  two or more of four: κ {kap['set2']:.2f}")
    bt = [i for i in both if C1[i]["INSTRUCT"] and C2[i]["INSTRUCT"]]
    kap["person"] = kappa([C1[i]["message_about"] == "person" for i in bt], [C2[i]["message_about"] == "person" for i in bt])
    print(f"  message about the person ({len(bt)}): κ {kap['person']:.2f}")
    d = table(C1, key); print("\nAnalysed:", d.corpus.value_counts().to_dict())
    print((d.assign(**{f: d[f] > 0 for f in FN}).groupby("corpus")[FN + ["set2"]].mean() * 100).round(1).reindex(CO).to_string())
    r = settest(d); h = holm([x[4] for x in r])
    for x, p in zip(r, h): print(f"R1 {x[0]} vs dream: OR {x[1]:.2f} [{x[2]:.2f}, {x[3]:.2f}] Holm p {p:.2g}")
    print("  ->", "no verdict (κ)" if kap["set2"] < .6 else "Hit" if all(x[1] > 1 and p < .05 for x, p in zip(r, h)) else "Miss" if any(x[1] <= 1 for x in r) else "Underdetermined")
    cell, ps = [], []
    dr = d[d.corpus == "dream"]
    for c in CO[:2]:
        g = d[d.corpus == c]
        for f in CORE:
            a, b_ = int((g[f] > 0).sum()), int((dr[f] > 0).sum()); cell.append((c, f, a / len(g), b_ / len(dr)))
            ps.append(stats.fisher_exact([[a, len(g) - a], [b_, len(dr) - b_]], alternative="greater")[1])
    h = holm(ps); print("\nR2")
    for x, p in zip(cell, h): print(f"  {x[0]:9s} {x[1]:8s} {x[2]:.0%} vs dream {x[3]:.0%} Holm p {p:.2g}")
    wrong = sum(x[2] <= x[3] for x in cell); sig = {c: sum(p < .05 for x, p in zip(cell, h) if x[0] == c) for c in CO[:2]}
    print("  ->", "Hit" if wrong == 0 and min(sig.values()) >= 3 else "Miss" if wrong >= 2 else "Underdetermined", sig, "functions with κ < .60:", [f for f in CORE if kap[f] < .6])
    print("\nR3"); V = {}
    for c in CO:
        g = d[(d.corpus == c) & (d.INSTRUCT > 0)]; a, w = int((g.about == "person").sum()), int((g.about == "world").sum())
        V[c] = (a, w, stats.binomtest(a, a + w, .5, alternative="greater").pvalue if a + w else 1); print(f"  {c}: INSTRUCT {len(g)} {g.about.value_counts().to_dict()} p {V[c][2]:.2g}")
    print("  ->", "no verdict (κ)" if kap["person"] < .6 else "Hit" if all(V[c][0] > V[c][1] and V[c][2] < .05 for c in CO[:2]) else "Miss" if any(V[c][0] <= V[c][1] for c in CO[:2]) else "Underdetermined")
    print("\nR4"); O = {c: order(d, c) for c in CO}
    for c in CO: print(f"  {c}: n {O[c][0]} mean {O[c][1]:.2f} p {O[c][2]:.3g}")
    print("  ->", "Hit" if all(O[c][1] > .5 and O[c][2] < .05 for c in CO[:2]) else "Miss" if any(O[c][1] <= .5 for c in CO[:2]) else "Underdetermined")
    k1 = {k["id"]: k for k in json.load(open(A / "sequence_key.json", encoding="utf-8"))}
    p = pd.concat([table(rd("sequence_codes_1.jsonl"), k1), d], ignore_index=True)
    print("\nPooled tests 6 and 8, no verdict:", p.corpus.value_counts().to_dict(), {c: f"{p[p.corpus == c].set2.mean():.1%}" for c in CO})
    for c in CO:
        g = p[(p.corpus == c) & (p.INSPECT > 0)]
        print(f"  {c}: order n {order(p, c)[0]} mean {order(p, c)[1]:.2f} p {order(p, c)[2]:.3g} | INSPECT {len(g)}, inner {sum(bool(o & INNER) for o in g.obj)}, body {sum('body' in o for o in g.obj)}")
    # how much genuine overlap: the set by whether the account contains any INSPECT at all
    print("  without INSPECT in the set (RECEIVE, INSTRUCT, RETURNED, two or more):", {c: f"{(sum((p[p.corpus == c][f] > 0).astype(int) for f in ('RECEIVE', 'INSTRUCT', 'RETURNED')) >= 2).mean():.1%}" for c in CO})


if __name__ == "__main__":
    main()
