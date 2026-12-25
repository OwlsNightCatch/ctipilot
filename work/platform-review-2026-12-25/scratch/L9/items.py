import yaml,glob,os,json,sys
R='/home/user/ctipilot'
out=[]
for f in sorted(glob.glob(R+'/work/2026-12-*-intel/findings.S*.yaml')):
    rid=f.split('/')[-2]
    if rid<'2026-12-11': continue
    d=yaml.safe_load(open(f)); dom=d.get('domain') or os.path.basename(f)[9:11]
    dom=os.path.basename(f)[9:11]
    for n,i in enumerate(d.get('items') or [],1):
        out.append(dict(rid=rid,id=f'{dom}#{n}',title=i.get('title'),novelty=i.get('novelty'),borderline=bool(i.get('borderline')),br=i.get('borderline_reason'),products=i.get('affected_products') or [],ents=i.get('entity_keys') or [],cves=[c if isinstance(c,str) else c.get('id') for c in (i.get('cves') or [])],sector=i.get('sector'),rn=i.get('region_nexus'),sn=i.get('primary_sector_nexus'),summary=i.get('summary'),nclaims=len(i.get('claims') or []),chars=len(yaml.safe_dump(i))))
json.dump(out,open(R+'/work/platform-review-2026-12-25/scratch/L9/items.json','w'),default=str)
print(len(out))
for o in out:
    print(o['rid'][5:10],o['id'],'B' if o['borderline'] else '-',(o['novelty'] or '')[:3],(o['title'] or '')[:150])
