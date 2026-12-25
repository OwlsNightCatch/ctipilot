from common_u2 import *
import collections
for since in ('2026-10-01','2026-12-12'):
    E=load(since); print('\n=====',since,len(E))
    rows=collections.defaultdict(lambda:collections.defaultdict(list))
    for e in E:
        nar,lab,secs,main=parts(e)
        ups=[u for u in e.get('updates') or [] if not u.get('internal')]
        d=dict(title=len((e.get('title')or'').split()),headline=len((e.get('headline')or'').split()),
          summary=len((e.get('summary')or'').split()),narr=sum(map(wc,nar)),narr_r=sum(map(rw,nar)),
          main=wc(main),main_r=rw(main),
          sent=len([s for p in nar for s in sents(p)]),
          note=len((e.get('sourcing_note')or'').split()),
          ia=len(((e.get('immediate_action')or{}).get('action')or'').split()) if isinstance(e.get('immediate_action'),dict) else 0,
          act=sum(len(str(a).split()) for a in e.get('actions') or []),nact=len(e.get('actions') or []))
        for l in ('Exposure','Detection','Triage','Defender takeaway'):
            if l in lab: d[l]=wc(lab[l])
        d['all']=d['title']+d['headline']+d['summary']+d['ia']+d['act']+d['note']+wc(e.get('body')or'')+0
        for s in secs: rows['~sections'][ 'sec'].append(wc(s['body'])); 
        d['secs']=sum(wc(s['body']) for s in secs)
        keys=['ALL','k:'+e['kind'],'p:'+e['priority']]+(['deep'] if e.get('deep_dive') else ['nondeep'])
        for k in keys:
            for f,v in d.items(): rows[k][f].append(v)
    fs=['title','headline','summary','narr','narr_r','sent','Exposure','Detection','Triage','Defender takeaway','main','main_r','act','ia','note','secs','all']
    print('group|n|'+'|'.join(fs))
    for k in rows:
        if k=='~sections': print('sections n',len(rows[k]['sec']),mp(rows[k]['sec']),max(rows[k]['sec']));continue
        r=rows[k]
        print(k,len(r['main']),*[mp(r[f] if f not in('act','ia','note','secs') else [x for x in r[f] if x]) for f in fs],sep='|')
    m=rows['ALL']['main'];nd=rows['nondeep']['main']
    print('nondeep main >550',sum(x>550 for x in nd),'>300',sum(x>300 for x in nd),'>=500',sum(x>=500 for x in nd),len(nd))
