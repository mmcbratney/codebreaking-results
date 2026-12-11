# Builds a list of files whose current sha256 equals the hash in a stamped manifest (stamps dir with a .tsr or .ots beside it).
import os,hashlib,sys,json
root='/home/claude'
mans=[l.strip()[2:] for l in open('/tmp/manifests.txt') if l.strip()]
out=[]; seen=set()
for m in mans:
    mp=os.path.join(root,m); md=os.path.dirname(mp)
    stamped=any(f.endswith(('.tsr','.ots')) for f in os.listdir(md))
    if not stamped: continue
    bases=[os.path.dirname(md), md]
    for line in open(mp,errors='ignore'):
        p=line.rstrip('\n').split(None,1)
        if len(p)!=2 or len(p[0])!=64: continue
        rel=p[1].lstrip('*').strip()
        for b in bases:
            f=os.path.normpath(os.path.join(b,rel))
            if f in seen: break
            if os.path.isfile(f):
                try:
                    if os.path.getsize(f)>3_000_000: break
                    if hashlib.sha256(open(f,'rb').read()).hexdigest()==p[0]:
                        out.append((f,m)); seen.add(f)
                except Exception: pass
                break
json.dump(out,open('/tmp/stamped_files.json','w'))
print(len(out))
