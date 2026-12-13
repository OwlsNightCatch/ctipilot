import json,re,sys
src=open('gen.py').read().split("overrides={}\nexec(")[0]
exec(src)
rows=json.load(open('rows.json'))
ent=sys.argv[1]
for r in rows:
    if not r['passage'].startswith('(cited page read') or not r['_entry'].startswith(ent): continue
    c=[x for x in claims if x['claim_id']==r['claim_id']][0]
    urls=c.get('urls') or []
    cand=urls or [u for u,pv in pages.items() if r['claim_id'] in (pv.get('claims') or []) or r['claim_id'] in (pv.get('also') or [])]
    u,p,sc=best2(c['text'],cand)
    print(r['claim_id'],'|',c['text'][:120].replace('\n',' '),'|',(u or '')[-35:],'|',round(sc,1),'|',(p or '')[:170])
