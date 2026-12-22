"""Tallies assets/notmine_codes.json by the rules of synthesis/reading_protocol_not_mine.md; checks quotations.
Usage: notmine_tally.py <structured-data-analysis/data>"""
import collections, json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.stdout.reconfigure(encoding='utf-8'); import challenge_search as cs, notmine_search as ns
if __name__ == '__main__':
    A = pathlib.Path(__file__).parent.parent; J = lambda f: json.loads((A/'assets'/f).read_text(encoding='utf-8')); C = J('notmine_codes.json')
    coded = [int(k) for g in ('harmful', 'kind', 'unclear', 'same_account') for k in C[g]]; print('all selected coded once:', sorted(coded) == J('notmine_selection.json')['to_read'], len(coded))
    for g in ('harmful', 'kind', 'unclear'):
        s = collections.Counter(v['sign'] for v in C[g].values()); r = sum(s.values()) - s['known at once']
        print(f"{g:8} {sum(s.values())} cases, reason told in {r}, mismatch {s['mismatch']}", dict(s), '' if r >= 10 else '-> too few')
    text = cs.load(sys.argv[1]); _, final = ns.passages(text, set(J('notmine_excluded.json')['files'])); src = {str(i): text[f[0]] for i, f in enumerate(final, 1)}
    norm = lambda s: re.sub(r"[“”\"'’‘]", '', ' '.join(s.split())).lower(); print('quotes missing:', [k for k, q in C['quotes'].items() if norm(q) not in norm(src[k])])
    md = A/'synthesis/reading_not_mine_findings.md'
    if md.exists():
        allt = norm(' '.join(src[str(k)] for k in coded)); q = re.findall(r'"([^"]+)"', md.read_text(encoding='utf-8')); print('quotations in findings', len(q), 'not found', [x for x in q if norm(x).rstrip('.?,!') not in allt])
