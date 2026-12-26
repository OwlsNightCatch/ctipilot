import json,random
e=json.load(open('/tmp/ac-C/ents.json'))
P=sorted([x for x in e if x['_f'].split('/')[1]>='2026-11-01' and x['priority'] in('notable','routine') and not x.get('migrated_from')],key=lambda x:x['_f'])
print(len(P))
from collections import Counter
print(Counter((x['priority'],x['kind']) for x in P))
S=random.Random(20261226).sample(P,30)
json.dump([x['_f'] for x in S],open('/tmp/ac-C/s3.json','w'))
for i,x in enumerate(sorted(S,key=lambda x:x['_f']),1):
    b=open(x['_f']).read().split('\n---',1)[1]
    import re
    dt=re.search(r'\*\*Defender takeaway:\*\*(.*)',b)
    print(f"\n{i} [{x['priority']}/{x['kind']}] {x['_f'][8:]}\n  T: {x['title']}\n  S: {str(x['summary']).strip()[:420]}\n  A: {[a[:200] for a in x.get('actions') or []]}\n  DT: {dt.group(1)[:330] if dt else None}")
