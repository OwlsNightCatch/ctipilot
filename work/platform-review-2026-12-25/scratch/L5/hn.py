import json,urllib.request,urllib.parse,time
now=int(time.time());seen={}
for q in ['security incident','data breach','breach','hacked','vulnerability','CVE','RCE','backdoor','exploited','compromised']:
    u='https://hn.algolia.com/api/v1/search_by_date?'+urllib.parse.urlencode(dict(query=q,tags='story',hitsPerPage=100,numericFilters=f'points>40,created_at_i>{now-14*86400}',restrictSearchableAttributes='title'))
    for h in json.load(urllib.request.urlopen(u,timeout=20))['hits']: seen[h['objectID']]=h
r=sorted(seen.values(),key=lambda h:h['created_at'],reverse=True);print(len(r))
for h in r: print(h['created_at'][:16],h['points'],h['title'][:90],'|',(h.get('url') or '')[:80])
