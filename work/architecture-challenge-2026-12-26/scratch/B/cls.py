import json,re
from collections import Counter,defaultdict
s=json.load(open('sources/sources.json')); L=s if isinstance(s,list) else s['sources']
ids={x['id']:x for x in L}
print(Counter(str(x.get('category')) for x in L).most_common(30))
first=json.load(open('/tmp/ac-B/first.json'))
best={}
un=[]
for r,v in first.items():
    for dom,ti,tr,hit,nov in v:
        for h in hit: best.setdefault(h,(tr,dom))
def host(u): return re.sub(r'^www\.','',re.sub(r'https?://([^/]+).*',r'\1',u))
hid={}
for x in L:
    if x.get('url'): hid.setdefault(host(x['url']),x['id'])
def cl(tr):
    low=tr.lower()
    m=re.match(r"[\"'`]?([a-z0-9][a-z0-9-]+)",tr)
    if m and m[1] in ids: return m[1]
    for i in ids:
        if re.search(r'(?<![a-z0-9-])'+re.escape(i)+r'(?![a-z0-9-])',low[:90]): return i
    if re.search(r'neighbour|home[- ]press|press sweep|news-search|google news|swiss press|home region|press line',low): return '~press-sweep'
    if 'websearch' in low or 'web search' in low: return '~websearch'
    if 'cve-stream' in low or 'euvd' in low: return 'enisa-euvd'
    if 'kev' in low: return 'cisa-kev'
    m=re.search(r'https?://[^\s,)]+',tr)
    if m and host(m[0]) in hid: return hid[host(m[0])]
    return '?'
C=Counter();K=Counter();un=[]
ent={}
for h,(tr,dom) in best.items():
    c=cl(tr); C[c]+=1
    k=str(ids[c].get('category')) if c in ids else c
    K[k]+=1
    if c=='?': un.append((h[11:50],tr[:110]))
print(len(best),C.most_common(60)); print(K.most_common()); 
for u in un: print(u)
json.dump({h:cl(tr) for h,(tr,d) in best.items()},open('/tmp/ac-B/firstsrc.json','w'))
