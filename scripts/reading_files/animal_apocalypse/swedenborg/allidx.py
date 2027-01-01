import sys as _sys, os as _os
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..'))
from paths import ROOT, WORK
import re,pickle,bisect
S=WORK
A=pickle.load(open(S+'swed.pkl','rb'))          # AC, AE, HH(gutenberg)
B=pickle.load(open(S+'sw/corpus_sf.pkl','rb'))   # SF works + SD
WORKS={}
for (f,w),(t,h) in A.items():
    if w=='HH': continue
    WORKS.setdefault(w,[]).append((t,h))
for (w,_),(t,h) in B.items(): WORKS.setdefault(w,[]).append((t,h))
def _fix_merged(w, key, lo, hi):
    """Arcana Coelestia 6-31 and Apocalypse Explained 1-20 were indexed under one number (AC 31,
    AE 20): the Genesis 1 and Revelation 1 verse lines that open those volumes carry the same
    numbers, so the labels lo..hi resolved to verse lines. Replace those headings by the real
    section headings, found in order inside the merged text."""
    for idx, (t, h) in enumerate(WORKS.get(w, [])):
        for i, (p, l) in enumerate(h):
            if l != key:
                continue
            e = h[i + 1][0] if i + 1 < len(h) else len(t)
            pos, new = p + 1, []
            for k in range(lo, hi + 1):
                m = re.compile(r'(?<=\s)(?<!Verse )(?<!Verses )%d\. (?=[A-Z\u201c\[(])' % k).search(t, pos, e)
                if m:
                    new.append((m.start(), str(k))); pos = m.end()
            if len(new) < (hi - lo) // 2:
                return
            keep = [(pp, ll) for (pp, ll) in h if not (ll.isdigit() and lo <= int(ll) <= hi and pp <= p)]
            WORKS[w][idx] = (t, sorted(keep + new)); return
_fix_merged('AC', '31', 6, 31)
_fix_merged('AE', '20', 1, 20)
NUMRE=re.compile(r'(?:(?<=\n)|^|(?<=[.”"\)] ))\s*(\d{1,5})([a-d])?\.\d?[ ]{1,3}(?=[A-Z“"\[(‘\'])')
def label(t,h,pos):
    ps=[x[0] for x in h]; i=bisect.bisect_right(ps,pos)-1
    if i<0: return None,0
    lab,start=h[i][1],h[i][0]
    lo=int(re.match(r'\d+',lab).group()); hi=int(re.match(r'\d+',h[i+1][1]).group()) if i+1<len(h) else lo+30
    for m in NUMRE.finditer(t,start+1,pos):
        n=int(m.group(1))
        if lo<n<hi: lab,start,lo=m.group(1)+(m.group(2) or ''),m.start(),n
    return lab,start
def section_text(w,lab):
    for t,h in WORKS[w]:
        for i,(p,l) in enumerate(h):
            if l==lab:
                e=h[i+1][0] if i+1<len(h) else len(t); return t[p:e]
    # fall back: search raw for line-start label
    for t,h in WORKS[w]:
        m=re.search(r'(?:\n|^)\s*%s\.[ ]{1,3}(?=[A-Z“"\[(‘\'])'%re.escape(lab),t)
        if m:
            m2=NUMRE.search(t,m.end()); return t[m.start():m2.start() if m2 else len(t)]
    return None
def find(pat,maxn=8,ctx=260,works=None,flags=0):
    out=[]
    pat=pat.replace(' ',r'\s+')
    for w,lst in WORKS.items():
        if works and w not in works: continue
        for t,h in lst:
            for m in re.finditer(pat,t,flags):
                lab,_=label(t,h,m.start())
                out.append((w,lab,re.sub(r'\s+',' ',t[max(0,m.start()-80):m.end()+ctx])))
                if len([o for o in out if o[0]==w])>=maxn: break
    return out
