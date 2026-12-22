"""Registered tests 9 and 10: case texts for the coders. Usage: order_timing_prepare.py <outdir>"""
import json
import random
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import bullard_cases as b

OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
MARG = re.compile(r"(?<![\w\-])(?:[EABUXMWSTC85]|[EABUXMWTC][lIt])\s?[\dlIO]{2,3}(?:\s?\.\s?\d)?(?:\s?[\(<][\d\?]+[\)>])?(?![\w])\s?[,\.]?")
seg = b.segments(b.text())
keys = [k for k, r in b.records("quality_codes_A.jsonl") if r.get("being_present")]
EX = {r["case"] for r in (json.loads(l) for l in open(b.HERE / "assets/examination_codes_1.jsonl", encoding="utf-8")) if r["EXAM"] == "yes"}
INJ = {"A100", "A101", "A102", "A103", "A104", "A106", "A105", "A107", "A108", "A109"}


def case(k):
    s = re.split(r"\n\s*1\s?[\)>]\s", seg[k])[0]
    s = re.sub(r"(\w)-\s*\n\s*(\w)", r"\1\2", MARG.sub(" ", s))
    return f"### CASE {k}\n{re.sub(r'\s+', ' ', s).strip()}\n"


def write(name, ks, parts, second, seed):
    tot = sum(len(case(k)) for k in ks); acc = 0; P = [[] for _ in range(parts)]
    for k in ks:
        P[min(parts - 1, int(acc // (tot / parts)))].append(k); acc += len(case(k))
    for i, p in enumerate(P, 1):
        (OUT / f"{name}_{i}.txt").write_text("\n".join(map(case, p)), encoding="utf-8")
    sec = sorted(random.Random(seed).sample(range(len(ks)), second))
    (OUT / f"{name}_second.txt").write_text("\n".join(case(ks[i]) for i in sec), encoding="utf-8")
    print(name, len(ks), "cases, parts", [len(p) for p in P], "second", second)


write("order", [k for k in keys if k in EX], 3, 40, 20261225)
write("timing", [k for k in keys if b.codes(seg[k]) & INJ], 2, 30, 20261226)
