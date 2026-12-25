import sys,re
from pathlib import Path
sys.path.insert(0,'tools')
import claim as cl, coverage_lookup as cov
for rid in sys.argv[1:]:
    drops=cov.recent_drops(rid[:10],14)
    # a fire never sees its own record or a later one
    drops=[d for d in drops if d[0]<rid]
    rows=cl.read_claims(Path('work')/rid/'claimed.tsv')
    print('##',rid,len(rows),'claims',len(drops),'drops')
    for c in rows:
        me=cl.identifiers(c['key'],c['title'])
        old=[]
        for it in [c['key']]+[x for x in cl.CVE_RE.findall(c['title'])]:
            old+=cov.drop_matches(it,drops)
        for r,t in drops:
            subj=t.split(' — ')[0]; th=cl.identifiers(subj,'')
            n=me['names']&th['names']; w=me['words']&th['words']
            if n and (len(w)>=2 or len(n)>=1):
                print(f"{'OLD ' if any(t in o for o in old) else ''}{len(n)}/{len(th['names'])} {len(w)}/{len(th['words'])} {sorted(w)} | {c['agent']} {c['key'][:50]} :: {c['title'][:90]} || {r[:10]} {subj[:110]}")
