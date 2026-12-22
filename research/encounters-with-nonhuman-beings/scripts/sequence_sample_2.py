"""Registered test 8: fresh accounts. Usage: sequence_sample_2.py <structured-data-analysis> <outdir> <keydir>"""
import json
import random
import re
import sys
import time
import urllib.request
from collections import defaultdict
from pathlib import Path
sys.argv, args = [sys.argv[0], sys.argv[1], sys.argv[2]], sys.argv
src = (Path(__file__).resolve().parent / "sequence_sample.py").read_text(encoding="utf-8")
exec(src.split("pick = [")[0].replace("__file__", repr(str(Path(__file__).resolve()))))   # same cleaning and eligibility rules
KEY = Path(args[3])
used = {k["source"] for k in json.load(open(b.HERE / "assets/sequence_key.json", encoding="utf-8"))}
A = [x for x in A if x[0] not in used]
N = [x for x in N if x[0] not in used]
rng = random.Random(20261224)
base = "https://datasets-server.huggingface.co/rows?dataset=DReAMy-lib/DreamBank-dreams-en&config=default&split=train&length=100&offset="
rows = {}
for off in rng.sample(range(0, 22300, 100), 60):
    for t in range(4):
        try:
            for r in json.load(urllib.request.urlopen(base + str(off), timeout=30))["rows"]:
                rows[r["row_idx"]] = r["row"]
            break
        except Exception:
            time.sleep(2 * (t + 1))
by = defaultdict(list)
for i, r in sorted(rows.items()):
    if ok(r["dreams"]):
        by[r["series"]].append((f"dreambank/{r['series']}/{i}", r["dreams"].strip()))
D = [x for s in sorted(by) for x in rng.sample(by[s], min(2, len(by[s])))]
print("fresh eligible: abduction", len(A), "near-death", len(N), "| dreams fetched", len(rows), "series", len(by), "after cap", len(D))
nd = min(90, len(D))
pick = [("abduction", *x) for x in A] + [("nde", *x) for x in rng.sample(N, 60)] + [("dream", *x) for x in rng.sample(D, nd)]
rng.shuffle(pick)
key = [dict(id=f"{i:03d}", corpus=c, source=k, words=nw(s)) for i, (c, k, s) in enumerate(pick, 1)]
KEY.mkdir(parents=True, exist_ok=True)
(KEY / "sequence_key_2.json").write_text(json.dumps(key, indent=0), encoding="utf-8")
fmt = lambda i: f"### ACCOUNT {key[i]['id']}\n{re.sub(r'[ \t]+', ' ', pick[i][2])}\n"
for j in range(4):
    (OUT / f"replication_{j+1}.txt").write_text("\n".join(fmt(i) for i in range(j, len(pick), 4)), encoding="utf-8")
sec = sorted(rng.sample(range(len(pick)), 60))
(OUT / "replication_second.txt").write_text("\n".join(fmt(i) for i in sec), encoding="utf-8")
print("drawn", len(pick), {c: sum(k["corpus"] == c for k in key) for c in ("abduction", "nde", "dream")})
