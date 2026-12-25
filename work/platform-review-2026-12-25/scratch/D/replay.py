import json,collections
R={'critical':0,'high':1,'notable':2,'routine':3}; L={'switzerland','dach','europe'}
es=json.load(open('/home/user/ctipilot/site/_site/data/briefbook.json'))['entries']
inv=lambda s:''.join(chr(0x10FFFF-ord(c)) for c in s)
runs=collections.defaultdict(list)
for e in es: runs[e['activity_run_id']].append(e)
lens=lambda e:0 if L&set(e['regions']) else 1
def worst(o,p): return any(R[a['priority']]>R[b['priority']] for a,b in zip(o,o[1:]))
f0=f1=t0=t1=nf=nt=c0=c1=0
for r,x in runs.items():
    old=sorted(x,key=lambda e:(e['activity_at'],e['id']),reverse=True); new=sorted(old,key=lambda e:R[e['priority']])
    nf+=len(x)>1; f0+=worst(old,0); f1+=worst(new,0)
    if any(e['priority']=='critical' for e in x):
        c0+=old[0]['priority']!='critical'; c1+=new[0]['priority']!='critical'
    a=[e for e in x if e['actions']]
    if len(a)>1:
        nt+=1; t0+=worst(sorted(a,key=lambda e:(lens(e),R[e['priority']],inv(e['discovered_at']))),0)
        t1+=worst(sorted(a,key=lambda e:(R[e['priority']],lens(e),inv(e['activity_at']))),0)
print('fires with 2+ rows',nf,'out of priority order before/after',f0,f1,'| fires with a critical, not first before/after',sum(any(e['priority']=='critical' for e in x) for x in runs.values()),c0,c1)
print('fires with 2+ entries with tasks',nt,'out of order',t0,t1)
