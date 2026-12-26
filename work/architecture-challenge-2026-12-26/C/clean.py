import yaml,re
raw=open('/tmp/ac-C/cards_raw.yaml').read().split('\n---\n')
bad=re.compile(r"borderline|earlier fires? dropped|dropped by an earlier|stay dropped|dropped twice|drop reopened|last fire'?s",re.I)
out=[];n=0
def scrub(s):
    global n
    if not isinstance(s,str): return s
    s=re.sub(r'Why borderline:.*?\.(\s|$)','',s,flags=re.S)
    parts=re.split(r'(?<=[.;:])\s+',s); keep=[]
    for q in parts:
        if bad.search(q): n+=1; print('CUT:',q[:200])
        else: keep.append(q)
    return ' '.join(keep)
for r in raw:
    d=yaml.safe_load(r)
    for k in ('summary','notes','title'): d[k]=scrub(d.get(k))
    d['claims']=[scrub(c) for c in d['claims']]
    out.append(yaml.safe_dump(d,allow_unicode=True,sort_keys=False,width=250))
open('work/architecture-challenge-2026-12-26/C/cards.yaml','w').write('\n---\n'.join(out)); print(n)
