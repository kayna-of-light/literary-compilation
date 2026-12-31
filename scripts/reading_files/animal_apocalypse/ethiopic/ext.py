# Executed with ROOT and WORK in its namespace (see build/build_yaml.py, build/dill.py).
import re,glob
f=ROOT+'sources/LIT1340EnochE.xml'
t=open(f,encoding='utf-8').read()
C={}
for ed,pat in (('D',r'<div[^>]*n="(8[5-9]|90)" xml:id="divLIT1340EnochEed1[^"]*">(.*?)</div>'),):
    for m in re.finditer(pat,t,re.S): C[int(m.group(1))]=re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',m.group(2))).strip()
# edition 2 verse-numbered
V={}
for c in range(85,91):
    m=re.search(r'<div[^>]*n="%d" xml:id="chapter%d">(.*?)(?=<div type="textpart" subtype="chapter"|</body>)'%(c,c),t,re.S)
    if m: V[c]=m.group(1)
def norm(s): return re.sub(r'\s*፡\s*',' ',re.sub(r'\s+',' ',s))
