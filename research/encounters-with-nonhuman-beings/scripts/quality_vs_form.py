"""Registered analysis: quality of the beings against their form.

Implements synthesis/preregistration_quality_vs_form.md exactly (sections 4-5).
Inputs: assets/quality_codes_A.jsonl (coder A, corpus A), assets/quality_codes_B.jsonl
(coder B, 25% entry sample), assets/form_codes.jsonl (FORM/RECALL coders),
assets/quality_codes_N.jsonl (corpus B, NDE). Prints every number it reports.
"""
import json
import math
import re
import sys
from collections import Counter
from pathlib import Path

from scipy import stats

ROOT = Path(__file__).resolve().parent.parent / "assets"


def load(name):
    rows = [json.loads(l) for l in open(ROOT / name) if l.strip()]
    out = {}
    for r in rows:
        k = norm(r["case"])
        if k in out:
            k = k + "_dup"
        out[k] = r
    return out


def norm(c):
    c = str(c).strip().lower()
    m = re.match(r"^n?(\d{1,3})([a-i]?)", c)
    if c.startswith("n"):
        return c.upper()
    return f"{int(m.group(1)):03d}{m.group(2)}" if m else c


def entry(k):
    m = re.match(r"(\d{3})", k)
    return int(m.group(1)) if m else None


def kappa(a, b):
    cats = sorted(set(a) | set(b))
    n = len(a)
    po = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = Counter(a), Counter(b)
    pe = sum(ca[c] * cb[c] for c in cats) / n**2
    return (po - pe) / (1 - pe) if pe < 1 else float("nan"), po


def fisher_one_sided(table):
    """table = [[a,b],[c,d]]; H: odds ratio > 1. Returns OR (Haldane if zero cell), p."""
    (a, b), (c, d) = table
    _, p = stats.fisher_exact(table, alternative="greater")
    if 0 in (a, b, c, d):
        orr = ((a + 0.5) * (d + 0.5)) / ((b + 0.5) * (c + 0.5))
    else:
        orr = (a * d) / (b * c)
    return orr, p


def holm(ps):
    order = sorted(range(len(ps)), key=lambda i: ps[i])
    adj = [0.0] * len(ps)
    running = 0.0
    for rank, i in enumerate(order):
        val = min(1.0, (len(ps) - rank) * ps[i])
        running = max(running, val)
        adj[i] = running
    return adj


def cramers_v(rows):
    import numpy as np

    t = np.array(rows)
    chi2 = stats.chi2_contingency(t, correction=False)[0]
    n = t.sum()
    k = min(t.shape) - 1
    return math.sqrt(chi2 / (n * k)) if k > 0 else float("nan")


def main():
    A = load("quality_codes_A.jsonl")
    B = load("quality_codes_B.jsonl")
    # coder B's registered sample is at entry level (Deviations 1); cases outside it are dropped
    sample = set(map(int, open(ROOT / "B_sample.txt").read().split(",")))
    dropped = sorted(k for k in B if entry(k) not in sample)
    B = {k: v for k, v in B.items() if entry(k) in sample}
    F = load("form_codes.jsonl")
    N = load("quality_codes_N.jsonl") if (ROOT / "quality_codes_N.jsonl").exists() else {}

    print("== Coverage")
    print("coder A cases:", len(A), "| being present:", sum(bool(r.get("being_present")) for r in A.values()))
    print("form coder cases:", len(F), "| coder B cases:", len(B), "| NDE:", len(N))
    print("A cases without a form code:", sorted(k for k in A if k not in F)[:40])
    print("duplicates in A:", [k for k in A if k.endswith("_dup")])

    # ---- agreement (coder A vs B on the overlap)
    print("\n== Agreement, coder A vs coder B (cases coded by both)")
    both = [k for k in B if k in A]
    print("B cases outside the entry sample, dropped:", dropped)
    print("overlap cases:", len(both), "| B cases not in A:", [k for k in B if k not in A])
    kap = {}
    for code in ["being_present", "END", "CONDUCT", "PAIN", "STANCE", "AFTER"]:
        pairs = [(str(A[k].get(code)), str(B[k].get(code))) for k in both]
        if code != "being_present":
            pairs = [(x, y) for (x, y), k in zip(pairs, both) if A[k].get("being_present") and B[k].get("being_present")]
        if not pairs:
            continue
        k_, po = kappa([x for x, _ in pairs], [y for _, y in pairs])
        kap[code] = k_
        print(f"{code:14s} n={len(pairs):3d} agreement={po:.3f} kappa={k_:.2f}")

    # ---- analysis frame: corpus A, being present
    rows = []
    for k, r in A.items():
        if not r.get("being_present"):
            continue
        f = F.get(k, {})
        rows.append(dict(case=k, END=r.get("END"), CONDUCT=r.get("CONDUCT"), PAIN=r.get("PAIN"),
                         STANCE=r.get("STANCE"), AFTER=r.get("AFTER"), FORM=f.get("FORM"), RECALL=f.get("RECALL"),
                         secondary=r.get("secondary") or []))
    print("\n== Descriptives (corpus A, being present, n=%d)" % len(rows))
    for code in ["FORM", "END", "CONDUCT", "PAIN", "STANCE", "AFTER", "RECALL"]:
        print(code, dict(Counter(r[code] for r in rows)))

    def endbin(e):
        return {"help": "help", "use": "uc", "control": "uc"}.get(e)

    ps, labels, info = [], [], {}

    # H1
    h1 = [r for r in rows if r["STANCE"] in ("reverent", "self_exalting", "hostile") and endbin(r["END"])]
    a = sum(1 for r in h1 if r["STANCE"] != "reverent" and endbin(r["END"]) == "uc")
    b = sum(1 for r in h1 if r["STANCE"] != "reverent" and endbin(r["END"]) == "help")
    c = sum(1 for r in h1 if r["STANCE"] == "reverent" and endbin(r["END"]) == "uc")
    d = sum(1 for r in h1 if r["STANCE"] == "reverent" and endbin(r["END"]) == "help")
    or1, p1 = fisher_one_sided([[a, b], [c, d]])
    print(f"\n== H1  self-exalting/hostile: use-control {a}, help {b} | reverent: use-control {c}, help {d}")
    print(f"OR={or1:.2f} one-sided Fisher p={p1:.4f}")
    info["H1"] = dict(or_=or1, small=(a + b) < 5 or (c + d) < 5, codes=["STANCE", "END"])
    ps.append(p1); labels.append("H1")

    # H2
    h2 = [r for r in rows if r["AFTER"] in ("positive", "negative") and endbin(r["END"]) and r["PAIN"] in ("yes", "no")]
    def tab(pred):
        a = sum(1 for r in h2 if pred(r) and r["AFTER"] == "positive")
        b = sum(1 for r in h2 if pred(r) and r["AFTER"] == "negative")
        c = sum(1 for r in h2 if not pred(r) and r["AFTER"] == "positive")
        d = sum(1 for r in h2 if not pred(r) and r["AFTER"] == "negative")
        return [[a, b], [c, d]]
    t_end = tab(lambda r: endbin(r["END"]) == "help")
    t_np = tab(lambda r: r["PAIN"] == "no")
    or_end, p_end = fisher_one_sided(t_end)
    or_np, _ = fisher_one_sided(t_np)
    _, p_np2 = stats.fisher_exact(t_np, alternative="two-sided")
    print(f"\n== H2  n={len(h2)}  END table (help vs use/control; positive, negative) {t_end}  OR_end={or_end:.2f} one-sided p={p_end:.4f}")
    print(f"       PAIN table (no pain vs pain; positive, negative) {t_np}  OR_nopain={or_np:.2f} two-sided p={p_np2:.4f}")
    info["H2"] = dict(or_=or_end, or_np=or_np, p_np2=p_np2, codes=["END", "AFTER", "PAIN"])
    ps.append(p_end); labels.append("H2")

    # H3 (no p-value in the family; verdict by rule)
    h3 = [r for r in rows if r["FORM"] in ("humanoid", "human", "non_humanoid", "light_or_formless") and endbin(r["END"])]
    by = {}
    for r in h3:
        by.setdefault(r["FORM"], Counter())[endbin(r["END"])] += 1
    print("\n== H3  FORM x END (help, use/control):", {f: dict(c) for f, c in by.items()})
    big = {f: c for f, c in by.items() if sum(c.values()) >= 10}
    both_ok = all(c["help"] > 0 and c["uc"] > 0 for c in big.values())
    extreme = any(max(c["help"], c["uc"]) / sum(c.values()) >= 0.90 for c in big.values())
    v = cramers_v([[c["help"], c["uc"]] for c in big.values()]) if len(big) >= 2 else float("nan")
    print(f"form types with >=10 cases: {list(big)}  both ends in each: {both_ok}  any >=90% one end: {extreme}  V={v:.3f}")
    info["H3"] = dict(both_ok=both_ok, extreme=extreme, v=v, codes=["END"])

    adj = holm(ps)
    print("\n== Verdicts (Holm over H1, H2)")
    for lab, pa in zip(labels, adj):
        i = info[lab]
        low_k = any(kap.get(c, 1) < 0.40 for c in i["codes"])
        if lab == "H1":
            if low_k or i["small"]:
                v_ = "Underdetermined"
            elif i["or_"] > 1 and pa < 0.05:
                v_ = "Hit"
            elif i["or_"] <= 1:
                v_ = "Miss"
            else:
                v_ = "Underdetermined"
        else:
            if low_k:
                v_ = "Underdetermined"
            elif i["or_"] > 1 and pa < 0.05 and i["or_"] > i["or_np"]:
                v_ = "Hit"
            elif i["or_"] <= 1 or (i["p_np2"] < 0.05 and i["or_np"] > i["or_"]):
                v_ = "Miss"
            else:
                v_ = "Underdetermined"
        print(f"{lab}: Holm-adjusted p={pa:.4f} -> {v_}" + ("  (kappa < 0.40 on a code used)" if low_k else ""))
    i = info["H3"]
    low_k = kap.get("END", 1) < 0.40
    if low_k:
        v3 = "Underdetermined"
    elif i["both_ok"] and not (i["v"] >= 0.30):
        v3 = "Hit"
    elif i["extreme"] or i["v"] >= 0.50:
        v3 = "Miss"
    else:
        v3 = "Underdetermined"
    print(f"H3: -> {v3}")

    # H4 consistency check
    if N:
        nrows = [r for r in N.values() if r.get("being_present") and endbin(r.get("END"))]
        aa = [r for r in rows if endbin(r["END"])]
        p_n = sum(endbin(r["END"]) == "help" for r in nrows) / len(nrows)
        p_a = sum(endbin(r["END"]) == "help" for r in aa) / len(aa)
        se = math.sqrt(p_n * (1 - p_n) / len(nrows) + p_a * (1 - p_a) / len(aa))
        print(f"\n== H4 (consistency check)  help share NDE {p_n:.3f} (n={len(nrows)}) vs abduction {p_a:.3f} (n={len(aa)}); "
              f"difference {p_n - p_a:.3f} [95% CI {p_n - p_a - 1.96 * se:.3f}, {p_n - p_a + 1.96 * se:.3f}]")
        print("NDE descriptives:", {c: dict(Counter(r.get(c) for r in N.values() if r.get("being_present"))) for c in ["END", "CONDUCT", "STANCE", "AFTER"]})
        print("NDE being_present:", Counter(bool(r.get("being_present")) for r in N.values()))

    print("\n== Descriptives required by section 5")
    for rc in ["hypnosis", "conscious", "both", "unknown", None]:
        sub = [r for r in rows if r["RECALL"] == rc]
        if sub:
            print("END by RECALL", rc, len(sub), dict(Counter(r["END"] for r in sub)))
    contrast = [(r["case"], r["END"], [s.get("END") for s in r["secondary"]]) for r in rows
                if any(endbin(s.get("END")) and endbin(s.get("END")) != endbin(r["END"]) for s in r["secondary"])]
    print("within-case contrasts (principal END vs secondary END):", len(contrast))
    for c in contrast:
        print("  ", c)


if __name__ == "__main__":
    main()
