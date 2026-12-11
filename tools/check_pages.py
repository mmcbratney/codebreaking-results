# Page check for the results page (run: python3 -I tools/check_pages.py). Read-only.
# 1 each cited source file still matches its stamped manifest hash; 2 each traced figure is in its cited file;
# 3 no email addresses; 4 no family-history words; 5 OTHER.md: every item line says lead/null/check, and "find" only in negation;
# 6 every table row / bullet with a digit in CIPHERS, MATHS, OTHER carries a provenance tag.
import hashlib,re,os,sys,json
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); H='/home/claude/'
fails=[]
def stamped_ok(rel):
    f=H+rel; d=os.path.dirname(f)
    while d.startswith(H) and d!=H.rstrip('/'):
        for sd in sorted(os.listdir(d)):
            if sd.startswith('stamps') and os.path.isfile(os.path.join(d,sd,'MANIFEST.sha256')):
                h=hashlib.sha256(open(f,'rb').read()).hexdigest()
                for line in open(os.path.join(d,sd,'MANIFEST.sha256'),errors='ignore'):
                    if line.startswith(h): return os.path.join(d,sd).replace(H,'')
        d=os.path.dirname(d)
    return None
TRACE=[l.rstrip('\n').split('\t') for l in open(D+'/tools/TRACE.tsv') if l.strip() and not l.startswith('#')]
for row in TRACE:
    page,fig,rel=row[:3]; pform=row[3] if len(row)>3 else fig
    st=stamped_ok(rel)
    if not st: fails.append(f'not stamped or changed: {rel}'); continue
    txt=open(H+rel,errors='ignore').read()
    if fig not in txt: fails.append(f'figure "{fig}" not in {rel}')
    if pform not in open(D+'/'+page).read(): fails.append(f'figure "{pform}" not on page {page}')
pages=['README.md','CIPHERS.md','MATHS.md','OTHER.md','GAPS.md']
for p in pages:
    t=open(D+'/'+p).read()
    if re.search(r'[\w.+-]+@[\w-]+\.[\w.]+',t): fails.append(f'email address in {p}')
    for w in ['Raffrey','Killinchy','family history','client']:
        if w.lower() in t.lower(): fails.append(f'"{w}" in {p}')
o=open(D+'/OTHER.md').read()
for line in o.split('\n'):
    if line.startswith('- **') and not re.match(r'- \*\*(Lead|Null|Check)',line): fails.append('OTHER item without lead/null/check: '+line[:60])
    for m in re.finditer(r'\bfinds?\b',line,re.I):
        if not re.search(r'(never|not|None of these is|no) [^.]*\bfinds?\b|\bfinds?\b[^.]*(not|no)\b',line,re.I): fails.append('"find" used: '+line[:80])
for p in ['CIPHERS.md','MATHS.md','OTHER.md']:
    sec=''
    for line in open(D+'/'+p):
        if line.startswith('## '): sec=line
        if 'Sources' in sec or 'How to read' in sec: continue
        if (line.startswith('|') or line.startswith('-') or line.startswith('  -')) and re.search(r'\d',line) and not line.startswith('|---'):
            if line.startswith('| Target') or line.startswith('| Sequence'): continue
            if not re.search(r'\[(measured|sourced|derived)',line): fails.append(f'untagged line in {p}: {line[:70]}')
print('CHECK', 'PASS' if not fails else 'FAIL', f'({len(TRACE)} traced figures, {len(pages)} pages)')
for f in fails: print('  ',f)
sys.exit(1 if fails else 0)
