import sys,json,subprocess,re
sys.path.insert(0,'/tmp/U1/repo/site')
import content_model as cm
from datetime import *
G='/tmp/U1/git'
def git(*a): return subprocess.run(['git','-C',G,*a],capture_output=True,text=True).stdout
es=cm.collect_entries(); 
from pathlib import Path
def parse(txt):
  try:
    fm,b=cm.split_frontmatter(txt); fm=cm.parse_yaml_subset(fm) if isinstance(fm,str) else fm
    fm['body']=b; return fm
  except Exception as x: print('ERR',x,file=sys.stderr); return None
s=datetime(2026,11,25,5,30,tzinfo=timezone.utc)
LAB=['Exposure','Detection','Triage','Defender takeaway']
def lines(body):
  m,_=cm.split_update_sections(body); o={}
  for l in LAB:
    x=re.search(r'\*\*%s:?\*\*:?\s*(.*?)(?=\n\s*\n|\Z)'%l,m,re.S)
    if x: o[l]=re.sub(r'\(\[[^\]]*\]\([^)]*\)[^)]*\)','',x.group(1)).strip()
  return o
def words(s): return set(re.findall(r'[A-Za-z0-9.\-]{2,}',(s or '').lower()))
EXP={'exploited','cisa-kev'}
def deltas(o,n):
  d={}
  rk={'critical':0,'high':1,'notable':2,'routine':3}
  if o['priority']!=n['priority']: d['priority']=(o['priority'],n['priority'])
  oc={c['id']:c for c in o.get('cves') or []};nc={c['id']:c for c in n.get('cves') or []}
  oe=any(EXP&set(c.get('status') or []) for c in oc.values()) or 'actively-exploited' in (o.get('tags')or[])
  ne=[i for i,c in nc.items() if EXP&set(c.get('status') or []) and not EXP&set((oc.get(i)or{}).get('status')or[])]
  nx='actively-exploited' in (n.get('tags')or[]) and 'actively-exploited' not in (o.get('tags')or[])
  if ne or nx: d['exploited-first' if not oe else 'exploited-more']=ne or ['tag']
  if set(nc)-set(oc): d['cve-added']=sorted(set(nc)-set(oc))
  for i in nc:
    if i in oc:
      a,b=set(oc[i].get('status')or[]),set(nc[i].get('status')or[])
      if 'patch-available' in b-a or 'no-patch' in a-b or 'mitigation-only' in a-b: d.setdefault('patch-status',[]).append(i)
      if (oc[i].get('fixed') or None)!=(nc[i].get('fixed') or None): d.setdefault('fixed',[]).append((i,oc[i].get('fixed'),nc[i].get('fixed')))
      if (oc[i].get('affected') or None)!=(nc[i].get('affected') or None): d.setdefault('affected',[]).append((i,oc[i].get('affected'),nc[i].get('affected')))
      if {'poc-public'}&(b-a): d.setdefault('poc',[]).append(i)
  if set(n.get('affected_products')or[])!=set(o.get('affected_products')or[]): d['products']=(sorted(set(n.get('affected_products')or[])-set(o.get('affected_products')or[])),sorted(set(o.get('affected_products')or[])-set(n.get('affected_products')or[])))
  ot,nt=o.get('tags')or[],n.get('tags')or[]
  if set(ot)!=set(nt): d['tags']=(sorted(set(nt)-set(ot)),sorted(set(ot)-set(nt)))
  oi,ni=o.get('immediate_action') or {},n.get('immediate_action') or {}
  if oi.get('title')!=ni.get('title'): d['ia-title']=(oi.get('title'),ni.get('title'))
  elif oi!=ni: d['ia-text']=1
  oa,na=o.get('actions')or[],n.get('actions')or[]
  if oa!=na:
    if len(na)>len(oa): d['action-added']=(len(oa),len(na))
    else: 
      A,B=words(' '.join(oa)),words(' '.join(na)); d['action-changed']=(len(oa),len(na),round(len(A&B)/max(1,len(A|B)),2))
  if 'switzerland' in (n.get('regions')or[]) and 'switzerland' not in (o.get('regions')or[]): d['home']=1
  if set(n.get('techniques')or[])-set(o.get('techniques')or[]): d['techniques']=sorted(set(n.get('techniques')or[])-set(o.get('techniques')or[]))
  a,b=lines(o['body']),lines(n['body'])
  for l in LAB:
    if a.get(l)!=b.get(l) and b.get(l):
      A,B=words(a.get(l)),words(b.get(l)); d['L:'+l]=(l not in a, len(B-A), len(A-B))
  return d
if __name__=='__main__':
  log=[l.split() for l in git('log','--format=%H %ct','--reverse').splitlines()]
  out=[];miss=0
  # map run -> commit adding runs/<date>/<run>.md
  for e in es:
    f=f"entries/{e['id']}.md"
    recs=[r for r in e.get('updates')or[] if not r.get('internal') and cm.parse_ts(r['at'])>=s]
    if not recs: continue
    hist=git('log','--format=%H','--reverse','--',f).split()
    vers=[(h,parse(git('show',f'{h}:{f}'))) for h in hist]
    for r in recs:
      new=next((i for i,(h,v) in enumerate(vers) if v and any(u['at']==r['at'] for u in v.get('updates')or[])),None)
      if new is None or new==0: miss+=1; print('MISS',e['id'],r['at'],new); continue
      d=deltas(vers[new-1][1],vers[new][1])
      out.append(dict(id=e['id'],at=r['at'],run=r['run_id'],type=r['type'],priority=vers[new][1]['priority'],kind=e['kind'],home='switzerland' in (e.get('regions')or[]),fields=r.get('fields'),summary=' '.join(r['summary'].split()),d=d,title=e['title'],headline=vers[new][1]['headline'],disc=e['discovered_at'],n=len(out)))
  json.dump(out,open('/tmp/U1/deltas.json','w'),indent=1,default=str); print(len(out),miss)
