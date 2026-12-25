from rule import *
import sys,datetime as dt
sys.path.insert(0,'/tmp/U1/repo/site')
import content_model as cm
hi=lambda x:rk[x['priority']]<2
def res(i,x):
  if floor(x): return True
  return bool(adm(x)) and (hi(x) or x['home']) and lab(i)=='A'
R=[res(i,x) for i,x in enumerate(u)]
print('resurface',sum(R),'floor',sum(bool(floor(x)) for x in u),'of 201; A lost',[i for i in A if not R[i]],len([i for i in A if not R[i]]))
c=Counter((x['priority'],R[i]) for i,x in enumerate(u));print(c)
print('capable (tool upper bound, no composer judgement):',sum(1 for x in u if floor(x) or adm(x) and (hi(x) or x['home'])))
es=cm.collect_entries()
def day(end):
  E=dt.datetime.fromisoformat(end+'+00:00');S=E-dt.timedelta(hours=24)
  rows=[]
  for e in es:
    t=cm.parse_ts(e['discovered_at'])
    if S<t<=E: rows.append(('new',e['priority'],e['headline'],t,e['id'],e))
  ids={r[4] for r in rows}
  ups=[]
  for i,x in enumerate(u):
    t=cm.parse_ts(x['at'])
    if S<t<=E and x['id'] not in ids: ups.append((i,x,t))
  return rows,ups
for end in ('2026-12-17T06:10:00','2026-12-20T18:20:00','2026-12-24T05:40:00'):
  rows,ups=day(end); print('\n=====',end,'new',len(rows),'upd',len(ups),'resurf',sum(R[i] for i,_,_ in ups))
  # entry-level dedupe: last update
  allr=[(rk[p],-t.timestamp(),f"{p[:4]} NEW {h}") for _,p,h,t,_,_ in rows]
  last={}
  for i,x,t in ups:
    if x['id'] not in last or t>last[x['id']][2]: last[x['id']]=(i,x,t)
  allr+=[(rk[x['priority']],-t.timestamp(),f"{x['priority'][:4]} UPD #{i} {x['headline']}") for i,x,t in last.values()]
  print('BEFORE');[print(' ',n+1,r[2]) for n,r in enumerate(sorted(allr))]
  print('AFTER')
  aft=[(rk[p],0,0 if 'switzerland' in e['regions'] else 1,-t.timestamp(),f"{p[:4]} NEW {h}") for _,p,h,t,_,e in rows]
  aft+=[(rk[x['priority']],1,0 if x['home'] else 1,-t.timestamp(),f"{x['priority'][:4]} CHANGED #{i} {adm(x)} {x['headline'][:60]}") for i,x,t in last.values() if R[i]]
  [print(' ',n+1,r[4]) for n,r in enumerate(sorted(aft))]
  print('QUIET',[f"#{i} {x['headline'][:50]}" for i,x,t in last.values() if not R[i]])
