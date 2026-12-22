"""Registered test 10 (synthesis/preregistration_injury_timing.md). Written before the codes were read."""
import json
from collections import Counter
import numpy as np
from scipy import stats
import bullard_cases as b
from examination_order_test import kappa, rd

EXPO = {"A100", "A101", "A102", "A103", "A104", "A106"}
OUT_ = {"beings", "light_or_craft"}
wil = lambda k, n: stats.binomtest(k, n).proportion_ci(method="wilson")


def main():
    C1, C2 = rd("timing_codes_1.jsonl"), rd("timing_codes_2.jsonl"); both = sorted(set(C1) & set(C2))
    F = dict(b.records("form_codes.jsonl")); seg = b.segments(b.text()); rec = lambda c: F[c]["RECALL"]; hyp = lambda c: rec(c) in ("hypnosis", "both")
    fs = lambda r: any(h["cause_route"] == "from_start" for h in r["harms"]); body = lambda r: any(h["noticed"] in ("soon", "later") for h in r["harms"])
    hr = lambda r: any(h["cause_route"] == "hypnosis" for h in r["harms"]); ot = lambda r: any(h["cause"] in OUT_ for h in r["harms"])
    print("coded", len(C1), "second coder", len(both)); K = {}
    for lab, f in (("found on the body", body), ("cause known from the start", fs), ("cause first told under hypnosis", hr), ("cause: beings, light or craft", ot)):
        K[lab] = kappa([f(C1[c]) for c in both], [f(C2[c]) for c in both]); print(f"  {lab}: κ {K[lab]:.2f} ({sum(f(C1[c]) for c in both)}/{sum(f(C2[c]) for c in both)})")
    nv = lambda *l: any(K[x] < .6 for x in l)
    main_ = {c: r for c, r in C1.items() if b.codes(seg[c]) & EXPO and r["harms"]}; rest = {c: r for c, r in C1.items() if c not in main_ and r["harms"]}
    print("main set", len(main_), "| marks only", len(rest), "| no harm coded", [c for c, r in C1.items() if not r["harms"]])
    for lab, S in (("main set", main_), ("marks only", rest)):
        B = {c: r for c, r in S.items() if body(r)}; k, n = sum(map(fs, B.values())), len(B)
        if not n: continue
        lo, hi = wil(k, n); print(f"\n{lab}: found on the body or felt afterwards {n}; cause known from the start {k} = {k/n:.0%} [{lo:.0%}, {hi:.0%}]")
        if S is main_: print("  J1 ->", "no verdict (κ)" if nv("found on the body", "cause known from the start") else "Hit" if hi < .5 else "Miss" if k / n >= .5 else "Underdetermined")
        for g, f in (("conscious", lambda c: rec(c) == "conscious"), ("hypnosis used", hyp)):
            s = [c for c in B if f(c)]; print(f"    {g}: cause known from the start {sum(fs(B[c]) for c in s)}/{len(s)}")
        print("  route of cause, all harms:", Counter(h["cause_route"] for r in S.values() for h in r["harms"]), "\n  noticed:", Counter(h["noticed"] for r in S.values() for h in r["harms"]), "\n  cause:", Counter(h["cause"] for r in S.values() for h in r["harms"]))
        if S is main_:
            s = [c for c in S if hyp(c) and ot(S[c])]; k = sum(any(h["cause"] in OUT_ and h["cause_route"] == "hypnosis" for h in S[c]["harms"]) and not any(h["cause"] in OUT_ and h["cause_route"] in ("from_start", "returned_unaided") for h in S[c]["harms"]) for c in s)
            lo, hi = wil(k, len(s)) if s else (0, 1); print(f"  J2: hypnosis used and cause given as beings, light or craft {len(s)}; first told under hypnosis {k} = {k/max(1,len(s)):.0%} [{lo:.0%}, {hi:.0%}] ->", "no verdict (κ)" if nv("cause first told under hypnosis", "cause: beings, light or craft") else "Hit" if lo > .5 else "Miss" if k / max(1, len(s)) <= .5 else "Underdetermined")
            a, d = [c for c in S if hyp(c)], [c for c in S if rec(c) == "conscious"]; x, y = sum(ot(S[c]) for c in a), sum(ot(S[c]) for c in d); p = stats.fisher_exact([[x, len(a) - x], [y, len(d) - y]], alternative="greater")[1]
            print(f"  J3: that kind of cause given: hypnosis {x}/{len(a)}, conscious {y}/{len(d)}, one-sided p {p:.3f} ->", "no verdict (κ)" if nv("cause: beings, light or craft") else "Hit" if p < .05 else "Miss" if x / len(a) <= y / len(d) else "Underdetermined")
            j = [c for c in a if any(h["noticed"] in ("soon", "later") and True for h in S[c]["harms"])]; q = [c for c in a if all(h["noticed"] == "inside_only" for h in S[c]["harms"])]
            print(f"  J4 (check): hypnosis cases with the harm noticed on the body or afterwards {len(j)}/{len(a)}; only inside the told experience {len(q)}: {q}")


if __name__ == "__main__":
    main()
