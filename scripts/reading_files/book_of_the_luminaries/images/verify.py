"""Check every Swedenborg quotation in the built reading file: verbatim in its section (cleaned as in
sw.clean), and no later section heading (N+1. ... N+5.) between the section start and the quotation."""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..'))
import yaml
from paths import WORK
import sw
d = yaml.safe_load(open(WORK + 'reading.yaml', encoding='utf-8'))
ok = bad = 0; flags = set(); seen = set(); nim = 0; none = 0
for p in d['parts']:
    for im in p.get('images', []):
        nim += 1; none += not im['swedenborg']
        for q in im['swedenborg'] + im.get('rules', []):
            w, lab = q['ref'].rsplit(' ', 1)
            if (w, lab, q['text']) in seen: continue
            seen.add((w, lab, q['text']))
            raw = sw.X.section_text(w, lab)
            if raw is None: print('MISSING', q['ref']); bad += 1; continue
            t = sw.clean(raw)
            if q['text'] not in t: print('NOT VERBATIM', q['ref'], q['text'][:70]); bad += 1; continue
            ok += 1
            n = int(re.match(r'\d+', lab).group()); pos = t.find(q['text'])
            for k in range(n + 1, n + 6):
                m = re.search(r'(?:^| )%d\. (?=[A-Z“])' % k, t[:pos])
                if m and m.start() > 5: flags.add((q['ref'], f'heading {k}. before the quote'))
print('images', nim, 'without statement', none, 'verbatim', ok, 'bad', bad, 'distinct quotes', len(seen))
for f in sorted(flags): print('FLAG', f)
