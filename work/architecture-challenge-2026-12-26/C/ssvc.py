import json,glob,os,re,collections
kev={v['cveID']:v['dateAdded'] for v in json.load(open('/tmp/ac-C/net/kev.json'))['vulnerabilities']}
def rec(i):
    p=f'/tmp/ac-C/net/cve/{i}.json'
    if not os.path.exists(p): return None
    d=json.load(open(p)); c=d['containers']; out={'id':i,'kev':kev.get(i),'ss':None,'vec':None,'score':None,'pub':d['cveMetadata'].get('datePublished','')[:10]}
    for a in [c.get('cna',{})]+c.get('adp',[]):
        for m in a.get('metrics',[]):
            for k,v in m.items():
                if k.startswith('cvss') and isinstance(v,dict) and v.get('vectorString') and not out['vec']: out['vec']=v['vectorString']; out['score']=v.get('baseScore')
            o=m.get('other') or {}
            if o.get('type')=='ssvc':
                q={}; [q.update(z) for z in o['content'].get('options',[])]; out['ss']=(q.get('Exploitation'),q.get('Automatable'),q.get('Technical Impact'),o['content'].get('timestamp','')[:10])
    return out
def unauth(r):
    v=r['vec'] or ''; return 'AV:N' in v and 'PR:N' in v and ('UI:N' in v)
D=json.load(open('/tmp/ac-C/drops.json'))
cv=re.compile(r'CVE-\d{4}-\d{4,}')
e=json.load(open('/tmp/ac-C/ents.json'))
pubV=[x for x in e if x['_f']>='entries/2026-12-01' and x['kind']=='vulnerability']
E_=[]
for x in pubV:
    rs=[r for r in (rec(c['id']) for c in x['cves'] if isinstance(c,dict)) if r]
    E_.append((x['_f'][8:],x['priority'],rs,x))
def tier(rs):
    # rule on public fields: exploited / poc+auto / auto+total / rest
    if any(r['kev'] or (r['ss'] and r['ss'][0]=='active') for r in rs): return 'active'
    if any(r['ss'] and r['ss'][1]=='yes' and r['ss'][2]=='total' for r in rs): return 'auto+total'
    if any(r['ss'] and r['ss'][0]=='poc' for r in rs): return 'poc'
    if not any(r['ss'] for r in rs): return 'no-assessment'
    return 'none'
if __name__=='__main__':
    print('published vuln entries',len(E_),collections.Counter((p,tier(rs) if rs else 'no-cve') for _,p,rs,_x in E_))
    dl=[]
    for run,t in D['L']:
        h=re.split(r' — | – ',t)[0]; ids=cv.findall(h)
        if ids: dl.append((run,t,[r for r in map(rec,ids) if r]))
    print('drop lines w CVE',len(dl),collections.Counter(tier(rs) if rs else 'no-rec' for _,_,rs in dl))
    print('unauth network no UI in drop lines',sum(any(unauth(r) for r in rs) for _,_,rs in dl),'published',sum(any(unauth(r) for r in rs) for _,_,rs,_x in E_))
    for run,t,rs in dl:
        if tier(rs) in('active','auto+total'): print(run[:10],tier(rs),[(r['id'][4:],r['kev'],r['ss'],r['score']) for r in rs][:2],'|',t[:230])
