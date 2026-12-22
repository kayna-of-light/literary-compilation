"""Tallies assets/disguise_codes.json against the verdict rule of synthesis/reading_protocol_disguise.md and checks quotations.
Usage: disguise_tally.py <structured-data-analysis/data>"""
import collections, json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.stdout.reconfigure(encoding='utf-8')
import disguise_search as ds, glob, os
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
def passages(D):
    fs = sorted(glob.glob(D+'/nderf/*.json') + glob.glob(D+'/iands/*.json'))
    with ThreadPoolExecutor(8) as ex: rows = list(ex.map(ds.read, fs))
    seen, uniq = set(), []
    for f, c in rows:
        if c and c not in seen: seen.add(c); uniq.append((os.path.relpath(f, D).replace('\\', '/'), c))
    with ProcessPoolExecutor(8) as ex: hits = sorted(h for b in ex.map(ds.scan, [uniq[i::8] for i in range(8)]) for h in b)
    text, merged, final, keys = dict(uniq), [], [], set()
    for f, a, b, k, t in hits:
        if merged and merged[-1][0] == f and a - merged[-1][2] < 300: merged[-1][2] = b; continue
        merged.append([f, a, b])
    for f, a, b in merged:
        core = (f, text[f][max(0, a-60):b+60])
        if core not in keys: keys.add(core); final.append(f)
    return {str(i): text[f] for i, f in enumerate(final, 1)}
if __name__ == '__main__':
    A = pathlib.Path(__file__).parent.parent
    C = json.loads((A/'assets/disguise_codes.json').read_text(encoding='utf-8')); S = json.loads((A/'assets/disguise_selection.json').read_text(encoding='utf-8'))
    r = C['recognised']; T = passages(sys.argv[1]); norm = lambda s: re.sub(r"[“”\"'’‘]", '', ' '.join(s.split())).lower()
    print('selection covered once:', sorted(list(r)+list(C['no_disguise_recognised'])) == sorted(S['keep']), len(r), 'recognised,', len(C['no_disguise_recognised']), 'not')
    print('quotes missing:', [k for k, v in r.items() if norm(v['quote']) not in norm(T[k])])
    p1 = {k: v for k, v in r.items() if v['sign'] != 'not told'}; p2 = {k: v for k, v in r.items() if v['after'] != 'none told'}
    print('Part 1 speaking', len(p1), dict(collections.Counter(v['sign'] for v in p1.values())))
    lib = {k for k, v in p1.items() if v['sign'] == 'surroundings'} | set(C['liberal']['surroundings_also'])
    print('  surroundings: strict', sum(v['sign'] == 'surroundings' for v in p1.values()), '| generous', len(lib), 'of', len(p1))
    print('Part 2 speaking', len(p2), dict(collections.Counter(v['after'] for v in p2.values())))
    for a in (True, False): print('  person acted' if a else '  did not act', dict(collections.Counter(v['after'] for v in p2.values() if v['acted'] == a)), [k for k, v in p2.items() if v['acted'] == a])
    print('quality', dict(collections.Counter(v['quality'] for v in r.values())))
    print('harmful, sign told, surroundings (generous):', [(k, k in lib) for k, v in p1.items() if v['quality'] == 'harmful'], '| caring:', [(k, k in lib) for k, v in p1.items() if v['quality'] == 'caring' and k in lib])
    md = A/'synthesis/reading_disguise_findings.md'
    if md.exists():
        allt = norm(' '.join(T[k] for k in S['keep'])); q = [x for x in re.findall(r'"([^"]+)"', md.read_text(encoding='utf-8'))]
        print('quotations in the findings', len(q), 'not found:', [x for x in q if norm(x).rstrip('.?,') not in allt])
