import json,glob,yaml,re,collections
ents=[]
for f in glob.glob('entries/*/*.md'):
    t=open(f).read(); 
    if not t.startswith('---'): continue
    fm=yaml.safe_load(t.split('\n---',1)[0][3:]); fm['_f']=f; ents.append(fm)
json.dump(ents,open('/tmp/ac-C/ents.json','w'),default=str)
first={}
for e in ents:
    base=str(e.get('discovered_at'))
    # cves with their add time: earliest unknown -> use discovered
    for c in e.get('cves') or []:
        i=c.get('id') if isinstance(c,dict) else c
        first.setdefault(i,[]).append((base,e['_f'],e.get('priority')))
r=[json.loads(l) for l in open('state/cve_history.jsonl')]
A=[];B=[]
for x in r:
    d0=x['events'][0]['at']
    es=sorted(first.get(x['id'],[]))
    later=[z for z in es if z[0]>d0]
    earlier=[z for z in es if z[0]<=d0]
    if later or earlier: (A if later and not earlier else B).append((x['id'],d0,es))
print(len(r),'later entry',len(A),'earlier entry',len(B))
bye=collections.defaultdict(list)
for i,d,es in A: bye[es[0][1]].append((i,d,es[0][0],es[0][2]))
for k,v in sorted(bye.items()): print(k,v[0][3],'| drop',min(q[1] for q in v),'| disc',v[0][2],len(v),[q[0] for q in v][:3])
print('--- B')
for i,d,es in B[:60]: print(i,d,es[0][:2])
