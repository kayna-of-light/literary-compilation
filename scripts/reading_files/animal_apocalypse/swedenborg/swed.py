import sys as _sys, os as _os
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..'))
from paths import ROOT, WORK
import re,glob,bisect,pickle,os
S=WORK
def load():
    if os.path.exists(S+'swed.pkl'): return pickle.load(open(S+'swed.pkl','rb'))
    D={}
    files=[(f,'AC') for f in sorted(glob.glob(S+'ae/ac*.txt'))]+[(f,'AE') for f in sorted(glob.glob(S+'ae/ae*.txt'))]+[(S+'hh/hh.txt','HH')]
    for f,w in files:
        t=open(f,errors='replace').read()
        t=re.sub(r'-\s*\n\s*','',t); t=re.sub(r'\s+',' ',t)
        t=re.sub(r'(ARCANA COELESTIA|APOCALYPSE EXPLAINED) \d+ ',' ',t)
        C=[(m.start(),int(m.group(1)),m.group(1)+(m.group(2) or '')) for m in re.finditer(r'(?<=[\s.”"])(\d{1,5})([a-d])?\. (?=[A-Z“"\[(])',t)]
        def greedy(i0):
            prev=C[i0][1]; hs=[(C[i0][0],C[i0][2])]
            for p,n,lab in C[i0+1:]:
                if prev<n<=prev+25 or (n==prev and lab[-1:].isalpha()):
                    prev=n; hs.append((p,lab))
            return hs
        starts=[i for i in range(len(C)-2) if 0<C[i+1][1]-C[i][1]<=3 and 0<C[i+2][1]-C[i+1][1]<=3]
        best=[]
        tried=set()
        for i in starts[:400]:
            if C[i][1] in tried: continue
            tried.add(C[i][1]); hs=greedy(i)
            if len(hs)>len(best): best=hs
        heads=best
        D[(f.split('/')[-1],w)]=(t,heads)
    pickle.dump(D,open(S+'swed.pkl','wb')); return D
D=load()
def sec(key,pos):
    t,h=D[key]; i=bisect.bisect_right([x[0] for x in h],pos)-1
    return h[i][1] if i>=0 else '?'
def find(pat,maxn=6,ctx=230,works=('AC','AE','HH')):
    out=[]
    for key,(t,h) in D.items():
        if key[1] not in works: continue
        for m in re.finditer(pat,t):
            out.append((key[1],sec(key,m.start()),t[max(0,m.start()-60):m.end()+ctx]))
            if len(out)>=maxn*4: break
    return out[:maxn]
