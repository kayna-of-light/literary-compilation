import re,json
txt=''.join(open(f'out/chunk{i}_masked.txt').read().replace('\n',' ')+' ' for i in range(1,6))
sample=list(map(int,open('out/B_sample.txt').read().split(',')))
hdr=re.compile(r'(?<![\w(/<\-])(\d{3}|62|1 1 1|tt6|18t)([a-i]?)\s?[\.·~,•:]\s?(?=["•\'A-Z\w])')
H=[]
for m in hdr.finditer(txt):
    d=m.group(1).replace(' ','').replace('tt','11').replace('18t','181')
    p=m.start(); look=txt[p:p+260]
    if re.search(r'Investigation|Rating|\sI\s|Type:|Duration:|CoMplex',look):
        H.append((int(d),m.group(2),p))
# keep monotone non-decreasing numbers (drop stray matches)
keep=[];last=0
for d,l,p in H:
    if 1<=d<=270 and d>=last and d<=last+6: keep.append((d,l,p)); last=d
print(len(keep),'headers; numbers missing:',[n for n in range(1,271) if n not in {d for d,_,_ in keep}])
out=[]
for n in sample:
    ps=[p for d,l,p in keep if d==n]
    if not ps: out.append((n,None)); continue
    a=ps[0]; nxt=[p for d,l,p in keep if d>n]; b=nxt[0] if nxt else len(txt)
    out.append((n,txt[a:b]))
print([(n,len(s.split()) if s else None) for n,s in out])
json.dump(out,open('out/B_extract.json','w'))
json.dump(keep,open('out/headers_masked.json','w'))
