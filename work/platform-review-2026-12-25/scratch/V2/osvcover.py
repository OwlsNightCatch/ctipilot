"""How many of the sampled CVEs OSV knows, and with an evaluable package range."""
import json,sys,urllib.request,urllib.error,concurrent.futures as cf,collections as C
R=json.load(open(sys.argv[1]+'/rows.json'))
def q(c):
    try: d=json.load(urllib.request.urlopen('https://api.osv.dev/v1/vulns/'+c,timeout=40))
    except urllib.error.HTTPError as e: return c,e.code,None
    a=d.get('affected',[]); return c,200,(sorted({(x.get('package') or {}).get('ecosystem','GIT') for x in a}),d.get('aliases'))
with cf.ThreadPoolExecutor(8) as ex: r=list(ex.map(q,R))
k=C.Counter(s for _,s,_ in r); pk=[x for x in r if x[2] and set(x[2][0])-{'GIT'}]; gh=[x for x in r if x[2] and any(a.startswith('GHSA') for a in x[2][1] or [])]
print(len(r),k,'with a package ecosystem',len(pk),'only git or nothing',k[200]-len(pk),'GHSA alias',len(gh)); print(C.Counter(e.split(':')[0] for x in pk for e in x[2][0]).most_common(8))
