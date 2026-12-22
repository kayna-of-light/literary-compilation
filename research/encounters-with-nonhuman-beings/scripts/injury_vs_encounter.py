"""Registered test 5 (synthesis/preregistration_injury_vs_encounter.md): Bullard's own motif codes."""
import sys
from pathlib import Path
import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats
sys.path.insert(0, str(Path(__file__).resolve().parent))
import bullard_cases as b

EXPO = {"A100", "A101", "A102", "A103", "A104", "A106"}
INNER = {"A110", "A111", "A112", "A113", "A115", "A130", "A131", "A133", "A135", "A136", "A138"}
PROC = {"A105", "A107", "A108", "A109"}


def num(c):
    return int(c[1:4])


def frame():
    seg = b.segments(b.text())
    F = dict(b.records("form_codes.jsonl"))
    rows = []
    for k, r in b.records("quality_codes_A.jsonl"):
        if not r.get("being_present"):
            continue
        cs = b.codes(seg[k])
        exam = any(c[0] == "X" and 200 <= num(c) <= 270 for c in cs)
        msg = any(c[0] == "M" and 110 <= num(c) <= 149 for c in cs)
        world = any(c[0] in "WT" for c in cs)
        rows.append(dict(case=k, expo=bool(cs & EXPO), inner=bool(cs & INNER), proc=bool(cs & PROC),
                         outer=any(c[0] == "E" and (400 <= num(c) <= 409 or 500 <= num(c) <= 505) for c in cs),
                         exam=exam, deep=exam + msg + world >= 2, loglen=np.log(len(seg[k])),
                         end=r["END"], form=F[k].get("FORM"), recall=F[k].get("RECALL")))
    return pd.DataFrame(rows)


def fit(d, y, xs):
    X = sm.add_constant(d[xs].astype(float))
    return sm.Logit(d[y].astype(float), X).fit(disp=0)


def main():
    d = frame()
    print("cases with a being:", len(d), {c: int(d[c].sum()) for c in ("expo", "inner", "proc", "outer", "exam", "deep")})
    P = ["outer", "deep", "loglen"]
    me, mi = fit(d, "expo", P), fit(d, "inner", P)
    for name, m in (("EXPOSURE", me), ("INNER", mi)):
        for x in ("outer", "deep"):
            lo, hi = np.exp(m.conf_int().loc[x])
            print(f"{name} ~ {x}: OR {np.exp(m.params[x]):.2f} [{lo:.2f}, {hi:.2f}] two-sided p {m.pvalues[x]:.4f}")
    one = lambda m, x: stats.norm.sf(m.tvalues[x])
    p1, p2 = one(me, "outer"), one(mi, "deep")
    ps = sorted((p1, p2)); adj = {ps[0]: min(1, 2 * ps[0]), ps[1]: min(1, max(2 * ps[0], ps[1]))}
    for lab, m, x, p in (("I1", me, "outer", p1), ("I2", mi, "deep", p2)):
        o = np.exp(m.params[x])
        print(lab, f"OR {o:.2f} Holm p {adj[p]:.4f} ->", "Hit" if o > 1 and adj[p] < .05 else "Miss" if o <= 1 else "Underdetermined")
    D = lambda e, i: (e.params["outer"] - i.params["outer"]) - (e.params["deep"] - i.params["deep"])
    rng, bs = np.random.default_rng(20261222), []
    for _ in range(4000):
        s = d.iloc[rng.integers(0, len(d), len(d))]
        try:
            bs.append(D(fit(s, "expo", P), fit(s, "inner", P)))
        except Exception:
            continue
    lo, hi = np.percentile(bs, [2.5, 97.5]); d0 = D(me, mi)
    print(f"I3 D = {d0:.2f} [{lo:.2f}, {hi:.2f}] ({len(bs)} resamples) ->", "Hit" if lo > 0 else "Miss" if d0 <= 0 else "Underdetermined")
    print("\nDescriptive")
    for y in ("expo", "inner", "proc"):
        for x in ("outer", "deep", "exam"):
            t = pd.crosstab(d[x], d[y]).reindex(index=[False, True], columns=[False, True], fill_value=0)
            print(f"  {y:5s} | {x} no {t.iloc[0,1]}/{t.iloc[0].sum()} ({100*t.iloc[0,1]/t.iloc[0].sum():.1f}%)  yes {t.iloc[1,1]}/{t.iloc[1].sum()} ({100*t.iloc[1,1]/t.iloc[1].sum():.1f}%)  Fisher p {stats.fisher_exact(t)[1]:.4f}")
    for y in ("expo", "proc"):
        m = fit(d, y, ["exam", "outer", "loglen"]); lo, hi = np.exp(m.conf_int().loc["exam"])
        print(f"  {y} ~ exam adjusted OR {np.exp(m.params['exam']):.2f} [{lo:.2f}, {hi:.2f}] p {m.pvalues['exam']:.4f}")
    e = d[d.end.isin(["help", "use", "control"])]
    print("  EXPOSURE by end:", {k: f"{int(g.expo.sum())}/{len(g)}" for k, g in e.groupby(e.end.replace("control", "use"))})
    print("  by recall:", {k: f"{int(g.expo.sum())}/{len(g)}" for k, g in d.groupby("recall")})


if __name__ == "__main__":
    main()
