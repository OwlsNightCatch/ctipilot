import sys,glob,re,json,yaml,collections
start="2026-12-20T14:06"
rows=[]
for f in sorted(glob.glob('entries/*/*.md')):
    t=open(f).read(); fm=yaml.safe_load(t.split('\n---\n',1)[0].lstrip('-\n'))
    d=str(fm.get('discovered_at')); ups=[(str(u['at']),u['type'],u.get('run_id'),bool(u.get('internal'))) for u in (fm.get('updates') or [])]
    iw=[u for u in ups if u[0]>=start]
    if d>=start or iw:
        runs=sorted({u[2] for u in iw})
        rows.append(dict(id=f[8:-3],new=d>=start,prio=fm['priority'],kind=fm['kind'],words=len(t.split()),runs=runs,types=[u[1][:4]+('*' if u[3] else '') for u in iw],claims=None))
json.dump(rows,open(sys.argv[1],'w'),indent=1)
print(len(rows),sum(r['new'] for r in rows))
for r in rows: print(('N' if r['new'] else ' '),r['prio'][:4],r['kind'][:6],r['words'],r['id'][:80],','.join(x[5:13]+x[-5:] for x in r['runs']),','.join(r['types']))
