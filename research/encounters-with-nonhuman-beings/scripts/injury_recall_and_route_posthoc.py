"""Exploratory, no verdicts. (1) The injury-examination link of test 5 by how the account was recalled (looked at before test 10
was registered). (2) After test 10 was read: harms found on the body or felt afterwards only, leaving out sensations that existed
only inside the experience, which the registered rule had let count and on which the two coders split."""
from collections import Counter
import pandas as pd
import bullard_cases as b
import injury_vs_encounter as t5
from examination_order_test import kappa, rd

d = t5.frame()
for lab, g in (("conscious", d[d.recall == "conscious"]), ("hypnosis or both", d[d.recall.isin(["hypnosis", "both"])])):
    x = pd.crosstab(g.exam, g.expo).reindex(index=[False, True], columns=[False, True], fill_value=0)
    print(f"{lab}: injured without examination {x.iloc[0,1]}/{x.iloc[0].sum()}, with {x.iloc[1,1]}/{x.iloc[1].sum()}")
C1, C2 = rd("timing_codes_1.jsonl"), rd("timing_codes_2.jsonl"); F = dict(b.records("form_codes.jsonl")); seg = b.segments(b.text())
S1 = {c: r for c, r in C1.items() if b.codes(seg[c]) & t5.EXPO}
af = lambda r: [h for h in r["harms"] if h["noticed"] in ("soon", "later")]
print("\nHarms on the body afterwards, by route of the cause")
for lab, C in (("coder 1, main set", S1), ("coder 1, double-coded cases", {c: C1[c] for c in C2}), ("coder 2, double-coded cases", C2)):
    h = [x for r in C.values() for x in af(r)]; print(f"  {lab}: {len(h)} harms", dict(Counter(x["cause_route"] for x in h)), f"no cause told {sum(x['cause_route'] == 'none' for x in h)/len(h):.0%}")
both = [c for c in C2 if af(C1[c]) and af(C2[c])]
for lab, f in (("any cause told", lambda r: any(h["cause_route"] != "none" for h in af(r))), ("known from the start", lambda r: any(h["cause_route"] == "from_start" for h in af(r)))):
    print(f"  κ, {lab}: {kappa([f(C1[c]) for c in both], [f(C2[c]) for c in both]):.2f} (n {len(both)}; {sum(f(C1[c]) for c in both)}/{sum(f(C2[c]) for c in both)})")
print("  by case, main set, coder 1:")
for lab, ok in (("conscious", ("conscious",)), ("hypnosis or both", ("hypnosis", "both"))):
    s = [r for c, r in S1.items() if F[c]["RECALL"] in ok and af(r)]; k = lambda q: sum(any(h["cause_route"] == q for h in af(r)) for r in s)
    print(f"    {lab} (n {len(s)}): known from the start {k('from_start')}, came back unaided {k('returned_unaided')}, first told under hypnosis {k('hypnosis')}, no cause told for any {sum(all(h['cause_route'] == 'none' for h in af(r)) for r in s)}")
