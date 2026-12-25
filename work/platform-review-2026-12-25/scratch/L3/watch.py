import re,json,glob
ups=json.load(open('work/platform-review-2026-12-25/scratch/L3/updates.json'))
by={}
for u in ups: by.setdefault(u['run'],set()).add(u['entry'])
tot=0
for d in range(14,26):
    rid=f'2026-12-{d}T0355Z-intel'
    t=open(f'work/{rid}/slice.S1.md').read()
    i=t.find('# Revised advisories'); 
    if i<0: continue
    bl=re.split(r'\n## ',t[i:])[1:]
    f1=open(f'work/{rid}/findings.S1.yaml').read()+open(f'runs/2026-12-{d}/{rid}.md').read()
    sig=0;rec=0;rea=0;un=[]
    for b in bl:
        url=b.split('\n')[0].strip()
        if not re.search(r'^\s+! ',b,re.M): continue
        sig+=1
        ents=re.findall(r'20\d\d-\d\d-\d\d/[a-z0-9-]+',b.split('\n')[1])
        r=any(e in by.get(rid,()) for e in ents)
        key=url.rstrip('/').split('/')[-1]
        m=url in f1 or key in f1
        rec+=r; rea+=(not r and m)
        if not r and not m: un.append(url[:80]+' <- '+(ents[0][:50] if ents else '?'))
    print(rid[:10],'changed',len(bl),'signal',sig,'entry updated same fire',rec,'not updated but named in ledger/record',rea,'silent',len(un)); 
    if d>=20: [print('     ',x) for x in un]
