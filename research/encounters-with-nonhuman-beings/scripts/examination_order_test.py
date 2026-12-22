"""Registered test 9 (synthesis/preregistration_examination_order.md). Written before the codes were read."""
import json
from itertools import combinations
import numpy as np
from scipy import stats
import bullard_cases as b

H = {"arms_hands": 1, "legs_feet": 1, "genital_reproductive": 2, "belly_navel": 2, "chest": 3, "back_spine": 3, "shoulders": 3,
     "neck": 4, "mouth_throat": 4, "nose": 4, "ears": 4, "eyes": 4, "face_hair": 4, "head_brain": 4, "mind": 5}
rd = lambda f: {r["case"]: r for r in (json.loads(l) for l in open(b.HERE / "assets" / f, encoding="utf-8") if l.strip())}


def first(r, drop=()):
    s = []
    for p in r["steps"]:
        if p in H and p not in s and p not in drop:
            s.append(p)
    return s


def up(s):
    v = [H[a] < H[c] for a, c in combinations(s, 2) if H[a] != H[c]]
    return np.mean(v) if v else np.nan


def test(C, drop=(), keep=lambda k: True):
    v = np.array([x for k, r in C.items() if keep(k) and not r.get("order_unclear") and not np.isnan(x := up(first(r, drop)))])
    w = v[v != .5] - .5
    p = [stats.wilcoxon(w, alternative=a).pvalue if len(w) else float("nan") for a in ("greater", "less")]
    return len(v), v.mean() if len(v) else float("nan"), p[0], p[1], int((v > .5).sum()), int((v < .5).sum()), int((v == .5).sum())


def kappa(x, y):
    x, y = np.array(x), np.array(y); po = (x == y).mean(); pe = sum((x == v).mean() * (y == v).mean() for v in (True, False))
    return (po - pe) / (1 - pe) if pe < 1 else float("nan")


def main():
    C1, C2 = rd("order_codes_1.jsonl"), rd("order_codes_2.jsonl"); both = sorted(set(C1) & set(C2))
    F = dict(b.records("form_codes.jsonl"))
    print("coded", len(C1), "second coder", len(both), "| order unclear", sum(bool(r.get("order_unclear")) for r in C1.values()))
    odd = {p for r in C1.values() for p in r["steps"]} - set(H) - {"whole_body", "unplaced"}; print("unknown parts:", odd)
    k = kappa([p in first(C1[c]) for c in both for p in H], [p in first(C2[c]) for c in both for p in H])
    ag = []
    for c in both:
        a, d = first(C1[c]), first(C2[c]); com = [p for p in a if p in d]
        ag += [(a.index(x) < a.index(y)) == (d.index(x) < d.index(y)) for x, y in combinations(com, 2) if H[x] != H[y]]
    print(f"agreement: κ on parts {k:.2f}; order of shared pairs {np.mean(ag):.2f} (n {len(ag)})")
    ok = k >= .6 and np.mean(ag) >= .8
    from collections import Counter
    print("parts, cases:", Counter(p for r in C1.values() for p in set(r["steps"])).most_common())
    for lab, drop in (("O1 body parts only", ("mind",)), ("O2 with the mind", ())):
        n, m, pu, pd_, a, d, t = test(C1, drop)
        v = "no verdict (agreement)" if not ok else "Hit" if m > .5 and pu < .05 else "Miss" if m <= .5 else "Underdetermined"
        print(f"{lab}: cases with an order {n}, mean upward share {m:.2f}, up {a} down {d} even {t}, p up {pu:.3g}, p down {pd_:.3g} -> {v}", "| rival (downward) supported" if m < .5 and pd_ < .05 else "")
    print("Sensitivity")
    for lab, drop, keep in (("without arms and hands", ("mind", "arms_hands"), lambda c: True), ("conscious recall only", ("mind",), lambda c: F[c]["RECALL"] == "conscious"),
                            ("hypnosis or both", ("mind",), lambda c: F[c]["RECALL"] in ("hypnosis", "both")), ("without the Hill case", ("mind",), lambda c: c != "136"), ("second coder, body parts", None, None)):
        n, m, pu, pd_, a, d, t = test(C2, ("mind",)) if drop is None else test(C1, drop, keep)
        print(f"  {lab}: n {n}, mean {m:.2f}, up {a} down {d} even {t}, p up {pu:.3g}, p down {pd_:.3g}")
    print("First part attended to, height:", Counter(H[s[0]] for r in C1.values() if len(s := first(r, ("mind",))) > 1 and not r.get("order_unclear") and not np.isnan(up(s))))
    print("Last part attended to, height:", Counter(H[s[-1]] for r in C1.values() if len(s := first(r)) > 1 and not r.get("order_unclear") and not np.isnan(up(s))))
    for c, r in C1.items():
        if not np.isnan(up(first(r, ("mind",)))) and not r.get("order_unclear"): print("  ", c, F[c]["RECALL"], r["steps"])


if __name__ == "__main__":
    main()
