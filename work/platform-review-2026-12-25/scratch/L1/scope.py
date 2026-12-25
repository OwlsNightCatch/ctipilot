import yaml,glob,collections,json,os
# composition of scope files (chars) since 12-18 intel
C=collections.Counter();N=0;files=0;dup=0
for f in sorted(glob.glob('work/2026-12-*-intel/scope.iter*.yaml')):
    if f<'work/2026-12-18': continue
    t=open(f).read(); files+=1
    d=yaml.safe_load(t); C['file']+=len(t); 
    for k,v in d.items():
        if k!='claims': C['top:'+k]+=len(yaml.safe_dump(v,allow_unicode=True,width=9999))
    seen=set()
    for c in d['claims']:
        N+=1
        for k,v in c.items():
            L=len(yaml.safe_dump(v,allow_unicode=True,width=9999)); C[k]+=L
            if k=='passages':
                for p in v:
                    C['npass']+=1
                    if p in seen: dup+=len(p)
                    seen.add(p)
print(files,'files',N,'claims',C,'dup passage chars',dup)
