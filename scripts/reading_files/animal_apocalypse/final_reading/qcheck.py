import sys as _sys, os as _os
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..'))
from paths import ROOT, WORK
import sys,re,glob
sys.path.insert(0,ROOT+'swedenborg'); sys.path.insert(0,ROOT+'images')
import allidx as X
from p4 import clean
W={'Arcana Coelestia':'AC','Apocalypse Revealed':'AR','Apocalypse Explained':'AE','Heaven and Hell':'HH','Divine Wisdom':'Divine Wisdom','Appendix to The White Horse':'WH-App','Divine Providence':'DP'}
QCH='"\u201c\u201d\u2018\u2019\''
def norm(s): return re.sub(r'\s+',' ',''.join(ch for ch in s if ch not in QCH)).strip().lower()
bad=0; ok=0
for f in sorted(glob.glob(ROOT+'final_reading/part_*.md')):
    t=open(f).read()
    for para in t.split('\n'):
        last=None
        # find citations in order
        for m in re.finditer(r'"([^"]{6,})"((?:[^"(]{0,200}?))\((?:\*([^*]+)\* )?§§?([\d, ]+)\)',para):
            q,mid,work,secs=m.groups()
            if work: last=W.get(work,work)
            elif last is None:
                # find work before
                mm=re.findall(r'\*([^*]+)\* §',para[:m.start()])
                last=W.get(mm[-1],mm[-1]) if mm else None
            if work is None and last is None: continue
            w=W.get(work,work) if work else last
            if w not in X.WORKS: print('SKIP work',w,os_:=f[-10:]); continue
            secl=[s.strip() for s in secs.split(',') if s.strip()]
            frags=[x.strip(' .,;') for x in re.split(r'…',q) if len(x.strip(' .,;'))>3]
            found=False
            for s in secl:
                st=X.section_text(w,s)
                if not st: continue
                c=norm(clean(st))
                if all(norm(fr) in c for fr in frags): found=True; break
            if found: ok+=1
            else: bad+=1; print('NOT FOUND',f[-10:],w,secl,'|',q[:110])
print('ok',ok,'bad',bad)
