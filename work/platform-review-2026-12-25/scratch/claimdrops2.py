import sys,glob
from pathlib import Path
sys.path.insert(0,'tools')
import claim as cl, coverage_lookup as cov
real=cov.recent_drops; tot=h=o=0
for p in sorted(glob.glob('work/2026-12-*/claimed.tsv')):
    rid=p.split('/')[1]
    if rid<sys.argv[1]: continue
    cov.recent_drops=lambda t,d,r=rid:[x for x in real(t,d) if x[0]<r]
    rows=cl.read_claims(Path(p)); 
    for c in rows:
        tot+=1
        nm=cl._names_the_drop; cl._names_the_drop=lambda *a:False
        old=cl.prior_drops(rid,c['key'],c['title']); cl._names_the_drop=nm
        new=cl.prior_drops(rid,c['key'],c['title']); o+=bool(old); h+=bool(new)
        for l in new:
            if l not in old: print(rid[:16],c['agent'],c['key'][:45],'::',c['title'][:90],'||',l.split('DROPPED by ')[1][:10],l.split('holds): ')[1][:120])
print('claims',tot,'with a drop before',o,'now',h)
