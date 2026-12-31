import yaml,glob,collections
R='2026-12-27T1406Z-audit'
W='work/'+R+'/'
all_={}
dup=[]
for f in sorted(glob.glob(W+'truth-T?.yaml')):
    for e in yaml.safe_load(open(f))['entries']:
        if e['entry'] in all_: dup.append(e['entry'])
        all_[e['entry']]=(f[-7:-5],e['verdict'],e.get('defect'))
print('entries',len(all_),'dups',dup,collections.Counter(v[1] for v in all_.values()))
claims=0
for f in sorted(glob.glob(W+'truth-T?.claims.yaml')):
    d=yaml.safe_load(open(f))['claims']; claims+=len(d)
print('claim rows',claims)
unread=0
for f in sorted(glob.glob(W+'truth-T?.claims.yaml')):
    d=yaml.safe_load(open(f))['claims']; n=sum(1 for r in d if r['verdict']=='unreadable'); unread+=n
    print(f[-14:], len(d), 'unreadable',n)
print('unread',unread)
rep=open('docs/audits/2026-12-27-quality-audit.md').read()
import re
rows={}
for line in rep.splitlines():
    m=re.match(r'\| (2026-\S+) \| ([a-z-]+) \| ',line)
    if m: rows[m.group(1)]=m.group(2)
ferr=[k for k,v in all_.items() if v[1]=='factual-error']
print('factual-error not in table',len([k for k in ferr if k not in rows]))
for k in ferr:
    if k not in rows: print(' ',k,all_[k][0],str(all_[k][2])[:160])
imp=[k for k,v in all_.items() if v[1]=='imprecision' and k not in rows]
print('imprecision not in table',len(imp))
for k in imp: print(' ',k,all_[k][0],str(all_[k][2])[:110])
for k,v in rows.items():
    if k in all_ and all_[k][1]!=v: print('mismatch',k,'truth',all_[k][1],'table',v)
    if k not in all_ and v!='lead': print('table row without truth entry',k,v)
