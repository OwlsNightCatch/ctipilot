"""What the OpenCVE KB files keep: keys, vendor providers, version ranges. argv[1]: the sample directory of sample.py."""
import json,glob,sys,collections as C
keys=C.Counter(); prov=C.Counter(); wild=tot=anyrng=n=enr=0; mnames=[]
for f in glob.glob(sys.argv[1]+'/*.kb.json'):
    t=open(f).read()
    if t.startswith('ERR'): continue
    b=json.loads(t)
    if 'opencve' not in b: print('no opencve key',f,list(b)); continue
    n+=1
    for k in b:
        for x in (b[k] if isinstance(b[k],dict) else {}): keys[k+'.'+x]+=1
    v=b['opencve'].get('vendors') or {}
    prov[tuple(sorted(v.get('providers') or []))]+=1
    if any(s in t for s in('versionEnd','lessThan','"affected"','version_end','"ranges"')): anyrng+=1; mnames.append(f)
    cp=(b['opencve'].get('cpes') or {}).get('data') or []
    cp=[c if isinstance(c,str) else c.get('criteria',str(c)) for c in cp]
    if cp:
        tot+=1
        if all((c.split(':')+['?']*13)[5] in('*','-') for c in cp): wild+=1
print(n,'files; with any range key:',anyrng,mnames[:3],'; with cpes:',tot,'; every cpe is any-version:',wild)
print(prov); print(sorted(keys.items(),key=lambda x:-x[1]))
