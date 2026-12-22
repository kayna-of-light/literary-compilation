"""Tallies assets/challenge_codes.json against the verdict rules of synthesis/reading_protocol_challenge.md; checks quotations.
Usage: challenge_tally.py <structured-data-analysis/data>"""
import collections, json, pathlib, random, re, sys
from math import comb
sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.stdout.reconfigure(encoding='utf-8'); import challenge_search as cs
def fisher(a, n1, b, n2):                      # one-sided: first group higher
    k = a + b; return sum(comb(n1, i)*comb(n2, k-i) for i in range(a, min(k, n1)+1) if k-i <= n2) / comb(n1+n2, k)
if __name__ == '__main__':
    A = pathlib.Path(__file__).parent.parent; C = json.loads((A/'assets/challenge_codes.json').read_text(encoding='utf-8')); G = 'gives way'
    H = {**C['harmful'], **C['harmful_from_baseline']}; K, B = C['kind'], C['baseline_no_act']; cnt = lambda d: dict(collections.Counter(v['next'] if isinstance(v, dict) else v for v in d.values()))
    sel = json.loads((A/'assets/challenge_selection.json').read_text(encoding='utf-8'))['to_read']
    coded = [int(k) for g in ('harmful', 'kind', 'unclear', 'dropped_on_reading') for k in C[g]]; print('all selected coded once:', sorted(coded) == sorted(sel), len(coded))
    h, k, b = (sum((v['next'] if isinstance(v, dict) else v) == G for v in d.values()) for d in (H, K, B))
    print('harmful, acted', len(H), cnt(H)); print('  found by the search only', len(C['harmful']), cnt(C['harmful'])); print('kind', len(K), cnt(K)); print('harmful, not acted', len(B), cnt(B))
    print('C1 false forms challenged:', len(C['false_form'])); print(f'C2 gives way {h}/{len(H)} = {h/len(H):.0%}')
    p3, p4 = fisher(h, len(H), k, len(K)), fisher(h, len(H), b, len(B)); lo, hi = sorted((p3, p4)); hol = {lo: min(1, 2*lo), hi: max(min(1, 2*lo), hi)}
    print(f'C3 {h}/{len(H)} vs {k}/{len(K)} p={p3:.5f} Holm {hol[p3]:.5f}'); print(f'C4 {h}/{len(H)} vs {b}/{len(B)} p={p4:.3f} Holm {hol[p4]:.3f}')
    h0 = sum(v['next'] == G for v in C['harmful'].values()); print(f"check: search only {h0}/{len(C['harmful'])} vs {b}/{len(B)} p={fisher(h0, len(C['harmful']), b, len(B)):.3f}; with B65 as giving way {b+1}/{len(B)} p={fisher(h, len(H), b+1, len(B)):.3f}")
    r = lambda d: sum((v['next'] if isinstance(v, dict) else v) in (G, 'rescue') for v in d.values()); print(f'not registered: gives way or rescue {r(H)}/{len(H)} vs {r(B)}/{len(B)} p={fisher(r(H), len(H), r(B), len(B)):.3f}')
    text = cs.load(sys.argv[1]); skip = set(json.loads((A/'assets/challenge_excluded.json').read_text(encoding='utf-8'))['files']); hits, final = cs.passages(text, skip); src = {str(i): text[f[0]] for i, f in enumerate(final, 1)}
    pool = sorted(f for f, c in text.items() if f not in skip and f not in {x[0] for x in hits} and len(cs.DARK.findall(c.lower())) >= 3)
    one = sorted(random.Random(20261222).sample(pool, 60)); two = sorted(random.Random(20261222).sample([f for f in pool if f not in one], 60)); src.update({f'B{i}': text[f] for i, f in enumerate(one+two, 1)})
    norm = lambda s: re.sub(r"[“”\"'’‘]", '', ' '.join(s.split())).lower(); print('quotes missing:', [q for q, t in C['quotes'].items() if norm(t) not in norm(src[q])])
    md = A/'synthesis/reading_challenge_findings.md'
    if md.exists():
        allt = norm(' '.join(src[x] for x in list(map(str, sel))+[k for k in src if k[0] == 'B'])); q = re.findall(r'"([^"]+)"', md.read_text(encoding='utf-8')); print('quotations in findings', len(q), 'not found', [x for x in q if norm(x).rstrip('.?,!') not in allt])
