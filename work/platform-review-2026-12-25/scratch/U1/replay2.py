# Replay with the entry versions of that day (git), not today's.
import subprocess,io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from replay import *
import yaml
def git(*a): return subprocess.run(['git','-C','/tmp/U1/git',*a],capture_output=True,text=True).stdout
def at(end,eid):
    sha=git('rev-list','-1','--before='+end+'Z','origin/main').strip()
    raw=git('show',f'{sha}:entries/{eid}.md')
    if not raw: return None
    return yaml.load(raw.split('\n---',1)[0].lstrip('-\n'),yaml.CSafeLoader)
import json
ch=json.load(open('/tmp/U1/proto/changes.json'))
for end in ('2026-12-17T06:10:00','2026-12-20T18:20:00','2026-12-24T05:40:00'):
    rows,ups=day(end); b=[];a=[];q=[]
    lim=(dt.datetime.fromisoformat(end)+dt.timedelta(minutes=50)).isoformat()
    V={}
    def ver(eid,cur):
        if eid not in V: V[eid]=at(lim,eid) or dict(cur,_miss=1)
        return V[eid]
    for _,_,_,t,eid,e in rows:
        v=ver(eid,e);p=v['priority'];b.append((rk[p],-t.timestamp(),f"{p:8} NEW {v['headline']}"));a.append((rk[p],0,0 if 'switzerland' in v['regions'] else 1,-t.timestamp(),f"{p:8} NEW     {v['headline']}"))
    last={};hot={}
    for i,x,t in ups:
        if x['id'] not in last or t>last[x['id']][2]: last[x['id']]=(i,x,t)
        if R[i] and (x['id'] not in hot or t>hot[x['id']][2]): hot[x['id']]=(i,x,t)
    for eid,(i,x,t) in last.items():
        v=ver(eid,x);p=v['priority'];b.append((rk[p],-t.timestamp(),f"{p:8} UPD {v['headline']} (#{i})"))
        if eid in hot:
            i,x,t=hot[eid];k=ch.get(eid,{}).get(x['at'],{});a.append((rk[p],1,0 if x['home'] else 1,-t.timestamp(),f"{p:8} CHANGED {k.get('kind','?')}: {k.get('line',x['summary'][:120])} [{v['headline'][:60]}] (#{i})"))
        else: q.append(f"{v['headline'][:70]} (#{i})")
    print('\n==',end,'miss',[k for k,v in V.items() if v.get('_miss')])
    print('BEFORE',len(b));[print(n+1,r[-1]) for n,r in enumerate(sorted(b))]
    print('AFTER',len(a));[print(n+1,r[-1]) for n,r in enumerate(sorted(a))]
    print('QUIET',len(q));[print('-',x) for x in q]
