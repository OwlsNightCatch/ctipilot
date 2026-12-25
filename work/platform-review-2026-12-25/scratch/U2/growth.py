from common_u2 import *
import yaml,glob,collections
g=[];codes=collections.Counter();f8=[]
for run in sorted(glob.glob(str(R/'work/2026-12-*T*-intel'))):
    run=Path(run)
    if run.name<'2026-12-10': continue
    its=sorted(run.glob('claims.iter*.yaml'),key=lambda p:int(re.search(r'iter(\d+)',p.name).group(1)))
    if len(its)<2: continue
    def W(p):
        d=yaml.safe_load(p.read_text());c=collections.Counter();cur=None
        for x in d['claims']:
            cur=x.get('entry') or cur
            if str(x['surface'])=='body': c[cur]+=len(x['text'].split())
        return c
    a,b=W(its[0]),W(its[-1])
    for e in a:
        if e and e[:10] in run.name[:10] and b.get(e): g.append((b[e]-a[e],a[e],b[e],run.name,e))
    for f in run.glob('verification.iter1*.findings.yaml'):
        for r in yaml.safe_load(f.read_text()) or []:
            codes[r.get('code')]+=1
            if r.get('code')=='F8': f8.append(str(r.get('summary'))[:170])
d=[x[0] for x in g];print('new entries',len(g),'first draft body words',mp([x[1] for x in g]),'final',mp([x[2] for x in g]),'delta median',st.median(d),'mean',round(st.mean(d),1),'grew',sum(x>0 for x in d),'shrank',sum(x<0 for x in d))
print(codes);print(len(f8))
import random;random.seed(3)
for s in random.sample(f8,min(14,len(f8))):print('-',s)
