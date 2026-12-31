"""Check the image lists in the built reading file: every verse listed is in the part and contains a
form of the term (in either Ethiopic edition), and every form of the term occurs in a listed verse."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..'))
import yaml
from paths import WORK
from imglist import _has, _norm
d = yaml.safe_load(open(WORK + 'reading.yaml', encoding='utf-8'))
bad = nim = 0
for p in d['parts']:
    T = {v: _norm(x['ethiopic'] + ' ' + x['ethiopic_dillmann']) for v, x in p['source_text'].items()}
    for im in p.get('images', []):
        nim += 1
        forms = [f.strip() for f in im['term'].split(';')]
        for v in im['verses']:
            if v not in T or not any(_has(T[v], f) for f in forms):
                print('VERSE LACKS TERM', p['id'], v, im['term']); bad += 1
        for f in forms:
            if not any(_has(T[v], f) for v in im['verses'] if v in T):
                print('FORM NOT IN VERSES', p['id'], f); bad += 1
print('images', nim, 'problems', bad)
