import json,urllib.request,urllib.parse,time,re
now=int(time.time());seen={}
for q in ['security incident','breach','hacked','compromised','backdoor','CVE','critical vulnerability']:
    u='https://hn.algolia.com/api/v1/search_by_date?'+urllib.parse.urlencode(dict(query=q,tags='story',hitsPerPage=100,numericFilters=f'points>40,created_at_i>{now-28*86400}',restrictSearchableAttributes='title',typoTolerance='false'))
    for h in json.load(urllib.request.urlopen(u,timeout=20))['hits']: seen[h['objectID']]=h
r=sorted(seen.values(),key=lambda h:h['created_at'],reverse=True);print(len(r),'in 28 d')
for h in r: print(h['created_at'][:16],h['points'],h['title'][:95],'|',(h.get('url') or '')[:60])
