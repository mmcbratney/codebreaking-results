# usage: python3 -I trace.py FIGS.tsv  -> for each id and pattern, first stamped files whose text contains the pattern
import json,re,sys
files=json.load(open('/tmp/stamped_files.json'))
texts=[]
for f,m in files:
    if f.lower().endswith(('.jpg','.png','.tif','.zip','.gz','.xz','.pdf','.tsr','.tsq','.ots','.pkl','.npy')): continue
    try: texts.append((f,m,open(f,errors='ignore').read()))
    except Exception: pass
def pat(s):
    # "546 of 764" also matches 546/764, 546 / 764, commas optional
    m=re.fullmatch(r'([\d,\.]+)\s*(?:of|/)\s*([\d,\.]+)',s)
    if m:
        a,b=[re.escape(x).replace(',', ',?') if ',' in x else re.escape(x) for x in (m.group(1),m.group(2))]
        a=a.replace(r'\,',',?'); b=b.replace(r'\,',',?')
        return re.compile(r'(?<![\d,])'+a+r'\s*(?:of|/)\s*'+b+r'(?![\d])')
    return re.compile(re.escape(s))
for line in open(sys.argv[1]):
    if not line.strip() or line.startswith('#'): continue
    tid,s=line.rstrip('\n').split('\t')[:2]
    p=pat(s); hits=[(f,m) for f,m,t in texts if p.search(t)]
    pref=[h for h in hits if tid.split(':')[0] in h[0]] or hits
    print(f"{tid}\t{s}\t{len(hits)}\t{pref[0][0] if pref else 'NONE'}\t{pref[0][1] if pref else ''}")
