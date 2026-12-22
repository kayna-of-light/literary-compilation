"""Registered test 6: draw, clean, mix and number the accounts. Usage: sequence_sample.py <structured-data-analysis> <outdir>"""
import glob
import json
import random
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import bullard_cases as b

SDA, OUT = Path(sys.argv[1]), Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)
rng = random.Random(20261222)
nw = lambda s: len(s.split())
MARG = re.compile(r"(?<![\w\-])(?:[EABUXMWSTC85]|[EABUXMWTC][lIt])\s?[\dlIO]{2,3}(?:\s?\.\d)?(?![\w])\s?[,\.]?")


def clean_case(s):
    s = re.split(r"\n\s*1\s?[\)>]\s", s)[0]                                   # bibliography
    s = re.sub(r"(?s)^.*?Rat\s?i?\s?ng\s?:?\s*[\d\?]?\s*[<\(]?\s*\d?\s*[>\)]?", "", s, count=1) if "Rat" in s[:900] else s
    s = MARG.sub(" ", s)
    s = re.sub(r"(\w)-\s*\n\s*(\w)", r"\1\2", s)
    s = re.sub(r"(?<=[a-z])M|M(?=[a-z]{2})(?<![\.\s]M)", "m", s)
    return re.sub(r"\s+", " ", s).strip()


def load(p):
    fs = sorted(glob.glob(str(SDA / p / "*.json")))
    with ThreadPoolExecutor(16) as ex:
        return [(Path(f).stem, (d.get("content") or "").strip()) for f, d in
                zip(fs, ex.map(lambda f: json.load(open(f, encoding="utf-8")), fs))]


ok = lambda s: 150 <= nw(s) <= 700
seg = b.segments(b.text())
A = [(k, clean_case(seg[k])) for k, r in b.records("quality_codes_A.jsonl") if r.get("being_present")]
A = [x for x in A if ok(x[1])]
N = {}
for src in ("nderf", "iands"):
    for k, s in load(f"data/{src}"):
        if ok(s):
            N.setdefault(s, f"{src}/{k}")
N = [(k, s) for s, k in N.items()]
D = [(f"mallworld/{k}", s) for k, s in load("data/mallworld") if ok(s) and re.search(r"\bdream", s, re.I)]
print("eligible: abduction", len(A), "near-death", len(N), "dream", len(D))
pick = [("abduction", *x) for x in rng.sample(A, 80)] + [("nde", *x) for x in rng.sample(N, 80)] + [("dream", *x) for x in rng.sample(D, 110)]
rng.shuffle(pick)
key = [dict(id=f"{i:03d}", corpus=c, source=k, words=nw(s)) for i, (c, k, s) in enumerate(pick, 1)]
(OUT / "sequence_key.json").write_text(json.dumps(key, indent=0), encoding="utf-8")
fmt = lambda i: f"### ACCOUNT {key[i]['id']}\n{re.sub(r'[ \t]+', ' ', pick[i][2])}\n"
for j in range(5):
    (OUT / f"sequence_{j+1}.txt").write_text("\n".join(fmt(i) for i in range(j, len(pick), 5)), encoding="utf-8")
second = sorted(rng.sample(range(len(pick)), 60))
(OUT / "sequence_second.txt").write_text("\n".join(fmt(i) for i in second), encoding="utf-8")
print("words by corpus (median):", {c: sorted(k["words"] for k in key if k["corpus"] == c)[[80, 80, 110][n] // 2] for n, c in enumerate(("abduction", "nde", "dream"))})
