# Executed with ROOT and WORK in its namespace.
exec(open(ROOT+'ethiopic/ext.py').read())
import sys
vv={}
for c in V:
    for m in re.finditer(r'<l n="(\d+)[^"]*">(.*?)</l>',V[c],re.S): vv[(c,int(m.group(1)))]=re.sub(r'፡\s*',' ',re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',m.group(2)))).strip()
def show(c,a,b=None):
    for x in range(a,(b or a)+1): print(f'{c}:{x}',vv.get((c,x)))
