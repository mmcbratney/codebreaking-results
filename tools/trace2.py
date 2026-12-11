# usage: python3 -I trace2.py FIGS.tsv OUT.tsv
# For each (target, figure): search hash-verified stamped files whose path names the target
# (plus the stamped upstream README.md / SOLVED_CATALOGUE.md snapshot at commit a613365). Streams files; low memory.
import json,re,sys,collections
files=json.load(open('/tmp/stamped_files.json'))
SNAP='/home/claude/gerlach_source185/check_v1_0/src_gerlach/repo/'
extra=[(f,m) for f,m in files if f in (SNAP+'README.md',SNAP+'SOLVED_CATALOGUE.md')]
def pat(s):
    m=re.fullmatch(r'([\d,\.]+)\s*(?:of|/)\s*([\d,\.]+)',s)
    if m:
        a,b=(re.escape(x.replace(',','')) for x in m.groups())
        a=r'\D'.join([]) or a
        fa=''.join(c+(',?' if i<len(a)-1 else '') for i,c in enumerate(a)) if a.isdigit() else a
        fb=''.join(c+(',?' if i<len(b)-1 else '') for i,c in enumerate(b)) if b.isdigit() else b
        return re.compile(r'(?<![\d,.])'+fa+r'\s*(?:of|/|out of)\s*(?:the\s+)?'+fb+r'(?![\d])')
    return re.compile(re.escape(s))
want=collections.defaultdict(list)
for line in open(sys.argv[1]):
    if line.strip() and not line.startswith('#'):
        t,s=line.rstrip('\n').split('\t')[:2]; want[t].append(s)
out=open(sys.argv[2],'w')
SKIP=('.jpg','.png','.tif','.zip','.gz','.xz','.pdf','.tsr','.tsq','.ots','.pkl','.npy','.bin')
for t,figs in want.items():
    cand=[(f,m) for f,m in files if t in f and not f.lower().endswith(SKIP)]+extra
    res={s:None for s in figs}; pats={s:pat(s) for s in figs}
    for f,m in cand:
        if all(res.values()): break
        try: txt=open(f,errors='ignore').read()
        except Exception: continue
        for s in figs:
            if res[s] is None and pats[s].search(txt): res[s]=(f,m)
        del txt
    for s in figs:
        r=res[s]; out.write(f"{t}\t{s}\t{r[0] if r else 'NONE'}\t{r[1] if r else ''}\n")
out.close()
