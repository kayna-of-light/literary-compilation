"""Write Dillmann's text of chapters 85-90 (edition 1 in the Beta masahaeft TEI file) to
WORK/geez/D85.txt ... D90.txt, with the word divider written as a space;
the input of build/dill.py."""
import sys as _sys, os as _os
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..'))
from paths import ROOT, WORK
ns = {'ROOT': ROOT, 'WORK': WORK}
exec(open(ROOT + 'ethiopic/ext.py', encoding='utf-8').read(), ns)
_os.makedirs(WORK + 'geez', exist_ok=True)
for c, text in sorted(ns['C'].items()):
    open(WORK + f'geez/D{c}.txt', 'w', encoding='utf-8').write(ns['norm'](text))
    print(c, len(text.split()))
