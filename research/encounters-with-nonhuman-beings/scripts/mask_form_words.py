# Segment Bullard 1987 vol. 2 (AFU scan, text extracted to pages.json) into five chunks at entry boundaries,
# strip Bullard's marginal motif codes, and mask appearance words per the registration (section 3).
# Mask list is in /tmp/claude-0/cases/build.py at run time; copied here:
import json,re,sys
sys.path.insert(0,'/tmp/claude-0/cases')
t=open('full.txt').read(); seq=json.load(open('seq.json')); pos={}
for k,p in seq: pos.setdefault(k,p)
start=seq[0][1]; end=t.find('NaMe Case',seq[-1][1]); end=t.rfind('•',0,end)
c180=t.rfind('C-',0,t.find('The next 12 cases, nos. 180-191'))
c197=pos['197']
bounds=[start,pos['097'],pos['143'],c180,c197,end]
src=open('build.py').read()
code=re.compile(r'(?<![\w\-])(?:[EABUXMWS8]|Al|El|Ul|Wl|Xl|Bl|Ml)\s?\d{2,3}(?:\.\d)?(?![\w])\s?,?')
mw=re.search(r"mask_words=(\[.*?\])\n",src,re.S).group(1); mask_words=eval(mw)
mp=re.compile(r'\b(?:'+'|'.join(mask_words)+r')\b',re.I)
for i in range(5):
    raw=t[bounds[i]:bounds[i+1]]
    clean=re.sub(r'\s{2,}',' ',code.sub(' ',raw))
    open(f'out/chunk{i+1}_unmasked.txt','w').write(clean)
    open(f'out/chunk{i+1}_masked.txt','w').write(mp.sub('[LOOK]',clean))
    print(i+1,len(clean.split()),clean[:80].replace('\n',' '),'...',clean[-60:])
# mask_words=[r'humanoids?',r'human-like',r'human-looking',r'normal-looking',r'gr[ae]y-skinned',r'gr[ae]ys?',r'nordics?',r'blonde?',r'hairless',r'bald',r'large heads?',r'big heads?',r'large eyes',r'big eyes',r'slanted',r'wrap-?around',r'slit mouths?',r'tall',r'taller',r'tallest',r'short',r'shorter',r'small',r'smaller',r'little',r'tiny',r'dwarfs?',r'giants?',r'midgets?',r'robots?',r'robotic',r'monsters?',r'reptil\w*',r'insect\w*',r'mantis',r'lizards?',r'hairy',r'furry',r'(?:\d+(?:\.\d+)?|\w+)\s?(?:feet|foot|ft\.?|inches|in\.)\s?(?:\d+\s?(?:inches|in\.)\s?)?tall',r'angel-like',r'angelic in appearance']
