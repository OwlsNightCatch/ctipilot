import json,random,yaml,re,os
p=json.load(open('/tmp/ac-C/pop.json'))
EX={1,2,3,5,6,7,9,10,27,28,29,63,64,65,69,70,71,72,78,95,96,97,101,102,106,107,115,116,120,125,128,131}
N=[x+['pub'] for x in p['N']]; D=[x+['drop'] for i,x in enumerate(p['D']) if i not in EX]
print(len(N),len(D))
cache={}
def item(run,i):
    d,n=i.split('#'); k=(run,d)
    if k not in cache: cache[k]=yaml.safe_load(open(f'work/{run}/findings.{d}.yaml'))
    return cache[k]['items'][int(n)-1]
rnd=random.Random(20261226)
S=rnd.sample(N,15)+rnd.sample(D,15); rnd.shuffle(S)
key=[];keys=set();out=[]
for n,(run,i,txt,o) in enumerate(S,1):
    it=item(run,i); keys|=set(it)
    key.append(dict(card=n,run=run,item=i,txt=txt,o=o,title=it.get('title')))
    c=dict(card=n,fire=run,title=it.get('title'),summary=it.get('summary'))
    c['claims']=[f"{q.get('owner')}: {q.get('text')}" if isinstance(q,dict) else q for q in it.get('claims') or []]
    for k in ('region_nexus','primary_sector_nexus','sector','verification','affected_products'): c[k]=it.get(k)
    c['sources']=[{k:s.get(k) for k in('publisher','date','role')} for s in it.get('sources') or [] if isinstance(s,dict)]
    c['cve_table']=[{k:v for k,v in r.items() if k!='source'} for r in (it.get('cve_table') or []) if isinstance(r,dict)][:8]
    c['notes']=it.get('extended_notes')
    out.append(yaml.safe_dump(c,allow_unicode=True,sort_keys=False,width=220))
json.dump(key,open('/tmp/ac-C/key.json','w'),indent=1)
open('/tmp/ac-C/cards_raw.yaml','w').write('\n---\n'.join(out))
print(keys); print(len('\n'.join(out)))
for k in key: print(k['card'],k['o'],k['run'][5:10],k['item'],k['title'][:90],'||',k['txt'][:90])
