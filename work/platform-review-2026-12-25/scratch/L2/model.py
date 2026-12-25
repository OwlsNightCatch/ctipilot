import sys; sys.path.insert(0,'work/platform-review-2026-12-25/scratch/L2')
from load import *
okprev=collections.Counter()
A=collections.defaultdict(collections.Counter)
for rid in fires('2026-11-27'):
    rf=W/rid/'iter1.record.json'
    vm=json.load(open(rf)).get('model') if rf.is_file() else '?'
    u=W/rid/'usage.json'; mm=None
    if u.is_file(): mm=next((a.get('model') for a in json.load(open(u))['agents'] if a['type']=='main'),None)
    vm=re.search(r'5\.\d',str(vm)); vm=vm.group(0) if vm else '?'
    sc=scope(rid,1); vd=verd(rid,1); bad=set()
    for f in finds(rid,1):
        if not f['adv'] and f.get('code') in TRUTH: bad|=set(f['cids'][:1])
    c=collections.Counter()
    for i in sc:
        k='prev-ok' if okprev[i] else 'fresh'
        c[k+'_n']+=1; c[k+'_bad']+= i in bad
    A[vm].update(c)
    print(rid[:16],'main',mm,'ver',vm,dict(c), f"fresh {100*c['fresh_bad']/max(1,c['fresh_n']):.1f}% prev-ok {100*c['prev-ok_bad']/max(1,c['prev-ok_n']):.1f}%")
    ns=sorted({int(re.search(r'iter(\d+)',p.name).group(1)) for p in (W/rid).glob('verification.iter*.claims.yaml')})
    for n in ns:
        for i,v in verd(rid,n).items():
            if v.get('verdict')=='ok': okprev[i]+=1
for k,c in A.items(): print(k,dict(c),f"fresh {100*c['fresh_bad']/max(1,c['fresh_n']):.1f}% prev-ok {100*c['prev-ok_bad']/max(1,c['prev-ok_n']):.1f}%")
