"""Read the Beta masahaeft TEI file of 1 Enoch for chapters 72-82.

D[c]  Dillmann 1851 (edition 1), chapter c, tags stripped, whitespace normalised.
VV[(c, v)]  edition 2, chapter c verse v, tags stripped, the word divider written as a space.
norm(s)  write the word divider as a space and normalise whitespace.
"""
import re
import sys as _sys, os as _os
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..'))
from paths import ETH_XML, CHAPTERS

_t = open(ETH_XML, encoding='utf-8').read()


def norm(s):
    return re.sub(r'\s*፡\s*', ' ', re.sub(r'\s+', ' ', s)).strip()


D = {}
for m in re.finditer(r'<div[^>]*n="(\d+)" xml:id="divLIT1340EnochEed1[^"]*">(.*?)</div>', _t, re.S):
    c = int(m.group(1))
    if c in CHAPTERS:
        D[c] = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', m.group(2))).strip()

VV = {}
for c in CHAPTERS:
    m = re.search(r'<div[^>]*n="%d" xml:id="chapter%d">(.*?)(?=<div type="textpart" subtype="chapter"|</body>)' % (c, c), _t, re.S)
    for mm in re.finditer(r'<l n="(\d+)[^"]*">(.*?)</l>', m.group(1), re.S):
        VV[(c, int(mm.group(1)))] = re.sub(r'፡\s*', ' ', re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', mm.group(2)))).strip()

if __name__ == '__main__':
    print('Dillmann chapters', sorted(D), 'ed. 2 verses', len(VV))
