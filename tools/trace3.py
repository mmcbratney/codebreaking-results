# usage: python3 -I trace3.py FIGS.tsv : one streaming pass over all hash-verified stamped files, all patterns; prints up to 3 hits each
import json,re,sys,os
sys.path.insert(0,'')
files=json.load(open('/tmp/stamped_files.json'))
def pat(s):
    m=re.fullmatch(r'([\d,\.]+)\s*(?:of|/)\s*([\d,\.]+)',s)
    if m:
        a,b=(x.replace(',','') for x in m.groups())
        f=lambda x:''.join(c+(',?' if i<len(x)-1 else '') for i,c in enumerate(x)) if x.isdigit() else re.escape(x)
        return re.compile(r'(?<![\d,.])'+f(a)+r'\s*(?:of|/|out of)\s*(?:the\s+)?'+f(b)+r'(?![\d])')
    return re.compile(re.escape(s))
W=[l.rstrip('\n').split('\t')[:2] for l in open(sys.argv[1]) if l.strip()]
P=[(t,s,pat(s)) for t,s in W]; hits={(t,s):[] for t,s in W}
SKIP=('.jpg','.png','.tif','.zip','.gz','.xz','.pdf','.tsr','.tsq','.ots','.pkl','.npy','.bin')
for f,m in files:
    if f.lower().endswith(SKIP): continue
    try: txt=open(f,errors='ignore').read()
    except Exception: continue
    for t,s,p in P:
        h=hits[(t,s)]
        if len(h)<3 and p.search(txt): h.append(f.replace('/home/claude/',''))
    del txt
for (t,s),h in hits.items(): print(t,'|',s,'|',len(h),'|',' ; '.join(h))
