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
