import re,glob,yaml,datetime as D,statistics as st,json
def dt(v):
    if v is None: return None,False
    s=str(v).strip()
    m=re.match(r'(\d{4}-\d\d-\d\d)(?:[T ](\d\d:\d\d(?::\d\d)?)(?:\.\d+)?(Z|[+-]\d\d:?\d\d)?)?$',s)
    if not m: return None,False
    if m[2]:
        t=D.datetime.fromisoformat(s.replace('Z','+00:00')); 
        return (t if t.tzinfo else t.replace(tzinfo=D.timezone.utc)),True
    return D.datetime.fromisoformat(m[1]).replace(tzinfo=D.timezone.utc),False
out=[]
for f in sorted(glob.glob('entries/2026-1[12]-*/*.md')):
    fm=yaml.safe_load(open(f).read().split('---\n')[1])
    d,_=dt(fm['discovered_at'])
    if fm.get('priority') not in('critical','high') or d<D.datetime(2026,11,27,tzinfo=D.timezone.utc): continue
    src=[(dt(s.get('date'))[0],s.get('publisher'),s.get('url'),s.get('role')) for s in fm.get('sources',[]) if dt(s.get('date'))[0]]
    e=min(src,key=lambda x:x[0]) if src else None
    out.append(dict(f=f[8:],p=fm['priority'],k=fm['kind'],d=fm['discovered_at'],ev=str(fm.get('event_date')),run=fm['run_id'],title=fm['title'],e=e and [e[0].isoformat()[:16]]+list(map(str,e[1:])),h=(d-e[0]).total_seconds()/3600 if e else None,src=sorted((x[0].isoformat()[:10],str(x[1])[:40]) for x in src)))
json.dump(out,open('work/platform-review-2026-12-25/scratch/L5/latency.json','w'),default=str)
print(len(out),sum(o['p']=='critical' for o in out))
hs=[o['h'] for o in out if o['h'] is not None]
print('median h',st.median(hs),'q',st.quantiles(hs,n=4))
for o in sorted(out,key=lambda o:-o['h']): print(round(o['h']),o['p'][0],o['k'][:5],str(o['d'])[:16],'ev',o['ev'],o['f'][11:80],'|',o['e'][0][:10],o['e'][1][:35])
