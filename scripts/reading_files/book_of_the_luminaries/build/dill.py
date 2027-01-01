"""Divide Dillmann 1851 (edition 1 in Beta masahaeft) into the verses of edition 2.

Both editions are split into words; common orthographic variants are normalised for matching
only; the word sequences are aligned with difflib; each verse start of edition 2 is mapped to
Dillmann and snapped to the nearest full stop within five words; Dillmann's own words are cut
at those boundaries. Check: the verses joined again give Dillmann's chapter text exactly.
Writes build/dill.json.
"""
import sys as _sys, os as _os
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..'))
from paths import ROOT, CHAPTERS
_sys.path.insert(0, ROOT + 'ethiopic')
from ext import D, VV, norm as wnorm
import difflib, json

PUNCT = ('።', '፨', '፤', '፣')


def mnorm(w):
    for p in PUNCT:
        w = w.replace(p, '')
    return w.replace('ኲ', 'ኵ').replace('ኊ', 'ኍ').replace('ኁ', 'ኍ')


out = {}
report = []
for c in CHAPTERS:
    text = wnorm(D[c])
    dw = text.split(' ')
    dn = [mnorm(w) for w in dw]
    vs = sorted(v for (cc, v) in VV if cc == c)
    et, bounds = [], []
    for v in vs:
        bounds.append(len(et))
        et += [w for w in (mnorm(x) for x in VV[(c, v)].split()) if w]
    sm = difflib.SequenceMatcher(None, et, dn, autojunk=False)
    m = {}
    for a, b, size in sm.get_matching_blocks():
        for k in range(size):
            m[a + k] = b + k

    def mp(i):
        j = i
        while j < len(et) and j not in m:
            j += 1
        return m.get(j, len(dn))

    starts = [mp(b) for b in bounds] + [len(dw)]
    starts[0] = 0
    for k in range(1, len(starts) - 1):
        s0 = starts[k]
        for d in sorted(range(-5, 6), key=abs):
            j = s0 + d
            if 0 < j < len(dw) and (dw[j - 1].endswith('።') or dw[j - 1] == '።'):
                starts[k] = j
                break
    segs = []
    for k, v in enumerate(vs):
        seg = ' '.join(dw[starts[k]:starts[k + 1]]).strip()
        segs.append(seg)
        out[f'{c}:{v}'] = seg
        if not seg.endswith('።'):
            report.append(f'{c}:{v} …{seg[-25:]}')
        if not seg:
            report.append(f'{c}:{v} EMPTY')
    assert ' '.join(s for s in segs if s) == text, f'chapter {c} does not reconstruct'
    print(c, len(vs), 'verses; match ratio', round(sm.ratio(), 3), '; reconstructs exactly')
json.dump(out, open(ROOT + 'build/dill.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('verses not ending in ። (look at these by eye):', len(report))
for r in report:
    print('  ', r)
