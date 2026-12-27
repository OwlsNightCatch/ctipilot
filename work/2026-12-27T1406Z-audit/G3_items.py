import json,sys
d=json.load(open('work/2026-12-27T1406Z-audit/probe.json'))
p=d['probes']
src={x['id']:x for x in json.load(open('sources/sources.json'))['sources']}
start='2026-12-20T14:00'
ids=[k for k in p if 'research' in (src.get(k,{}).get('category') or [])]
want=sys.argv[1:]
if want: ids=want
out=[]
for k in sorted(ids):
    v=p[k]
    its=[i for i in v.get('items',[]) if (i.get('published') or 'z')>=start]
    out.append((k,v.get('state'),v.get('note','')[:80],its))
for k,st,note,its in out:
    if not its:
        print(f"## {k} [{st}] 0 in window :: {note}")
        continue
    print(f"## {k} [{st}] {len(its)}")
    for i in its:
        m = 'seen:'+i['seen_in'][:40] if i.get('seen_in') else ('tri:'+i['triaged_in'][:10] if i.get('triaged_in') else 'NEW')
        print(f"  {(i.get('published') or 'undated')[:10]} {i.get('title','')[:120]} <{i.get('link')}> [{m}]")
