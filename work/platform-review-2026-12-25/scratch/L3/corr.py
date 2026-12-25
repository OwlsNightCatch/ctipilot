import yaml,glob,re,collections,json,sys
rows=[]
for f in sorted(glob.glob('entries/2*/*.md')):
    t=open(f).read()
    m=re.match(r'---\n(.*?)\n---\n',t,re.S)
    if not m: continue
    d=yaml.load(m.group(1),Loader=getattr(yaml,'CSafeLoader',yaml.SafeLoader))
    for u in d.get('updates') or []:
        at=str(u.get('at'))
        if at>='2026-11-27':
            rows.append(dict(entry=f[8:-3],kind=d.get('kind'),disc=str(d.get('discovered_at')),erun=d.get('run_id'),at=at,run=u.get('run_id'),type=u.get('type'),internal=bool(u.get('internal')),fields=u.get('fields'),summary=u.get('summary'),verification=d.get('verification'),priority=d.get('priority'),merged=u.get('merged_from')))
json.dump(rows,open('work/platform-review-2026-12-25/scratch/L3/updates.json','w'),default=str)
C=collections.Counter
print(len(rows),C((r['type'],r['internal']) for r in rows))
c=[r for r in rows if r['type']=='correction']
print('per fire',sorted(C(r['run'] for r in c).items()))
print('audit vs intel',C(r['run'].split('-')[-1] for r in c))
print('kind',C(r['kind'] for r in c)); print('all kinds of entries touched',C(r['kind'] for r in rows))
print('per entry',C(r['entry'] for r in c).most_common(15))
print('fields',C(x for r in c for x in (r['fields'] or [])).most_common(30))
print('creator',C(str(r['erun']).split('-')[-1] for r in c))
