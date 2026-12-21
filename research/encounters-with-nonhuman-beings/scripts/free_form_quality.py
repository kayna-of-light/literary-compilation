"""Registered test 2 (synthesis/preregistration_form_corresponds_to_quality.md) on the FREE Phase 1
per-type ratings, parsed from assets/free_phase1/FREE_phase1_per_type_ratings.md."""
import math
import re
from pathlib import Path

MD = Path(__file__).resolve().parent.parent / "assets/free_phase1/FREE_phase1_per_type_ratings.md"
text = MD.read_text()


def parse(source_header):
    sec = text.split(source_header, 1)[1].split("\n## Source", 1)[0]
    out = {}
    for m in re.finditer(r'### B\. (.+?) — .*?\n(.*?)Answered: ([\d,]+)', sec, re.S):
        name, body, n = m.group(1).strip(), m.group(2), int(m.group(3).replace(",", ""))
        rows = dict((a.strip(), int(c.replace(",", ""))) for a, _, c in re.findall(r'\| (.+?) \| ([\d.]+%) \| ([\d,]+) \|', body))
        pos = rows["mainly positive"]
        neg = rows["mainly negative"]
        assert sum(rows.values()) == n, (name, sum(rows.values()), n)
        out[name] = dict(n=n, pos=pos, neg=neg)
    return out


L = ["Human looking", "Spirit Form including Ghost-like"]
D = ["Reptilian", "Insectoid"]


def run(label, data):
    print(f"\n=== {label}")
    for k, v in data.items():
        g = "L" if k in L else "D" if k in D else "-"
        print(f"{g} {k:34s} n={v['n']:4d}  P+={v['pos'] / v['n']:.3f}  P-={v['neg'] / v['n']:.3f}")
    pl = [data[k]["pos"] / data[k]["n"] for k in L]
    pd = [data[k]["pos"] / data[k]["n"] for k in D]
    nl = sum(data[k]["n"] for k in L); xl = sum(data[k]["pos"] for k in L)
    nd = sum(data[k]["n"] for k in D); xd = sum(data[k]["pos"] for k in D)
    p1, p2 = xl / nl, xd / nd
    se = math.sqrt(p1 * (1 - p1) / nl + p2 * (1 - p2) / nd)
    lo, hi = p1 - p2 - 1.96 * se, p1 - p2 + 1.96 * se
    print(f"H5: lowest L P+ {min(pl):.3f} vs highest D P+ {max(pd):.3f}; pooled L {p1:.3f} ({xl}/{nl}) vs D {p2:.3f} ({xd}/{nd}); "
          f"difference {p1 - p2:.3f} [95% CI {lo:.3f}, {hi:.3f}] (approximate: shared respondents)")
    mean_l, mean_d = sum(pl) / 2, sum(pd) / 2
    if min(pl) > max(pd) and lo > 0:
        v5 = "Hit"
    elif mean_d >= mean_l:
        v5 = "Miss"
    else:
        v5 = "Underdetermined"
    print("H5 verdict:", v5)
    big = {k: v for k, v in data.items() if v["n"] >= 30}
    allok = all(v["pos"] / v["n"] >= 0.10 and v["neg"] / v["n"] >= 0.10 for v in big.values())
    miss = [k for k, v in big.items() if v["pos"] / v["n"] < 0.05 or v["neg"] / v["n"] < 0.05]
    under10 = [k for k, v in big.items() if v["pos"] / v["n"] < 0.10 or v["neg"] / v["n"] < 0.10]
    v6 = "Hit" if allok else "Miss" if miss else "Underdetermined"
    print(f"H6: types with n>=30: {len(big)}; below 10% on P+ or P-: {under10}; below 5%: {miss} -> {v6}")


run("Primary: SlideShare COMPLETE Phase 1 (n Q80 = 1,470)", parse("## Source 2:"))
run("Secondary: Scribd Phase 1 snapshot (n Q80 = 1,410)", parse("## Source 1:"))
