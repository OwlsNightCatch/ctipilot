import sys; sys.path[:0]=['/tmp/v0']
from estate import *
P=pathlib.Path('/tmp/v0/cve'); n=ok=0; miss=[]
idx_e=tl.surface_index({'components':estate}); 
tp=fp=fn=0; ent={}
for i,e in enumerate(v):
    keys=set(cm.entry_product_keys(e,alias)); est=False
    for c in e.get('cves') or []:
        try: r=json.loads((P/(c['id']+'.json')).read_text())
        except Exception: continue
        aff=((r.get('containers') or {}).get('cna') or {}).get('affected') or []
        if not aff: continue
        ks=set()
        for a in aff:
            ven,pr=str(a.get('vendor') or ''),str(a.get('product') or '')
            nm=pr if ven.lower() in('n/a','') or pr.lower().startswith(ven.lower()) else f'{ven} {pr}'
            for cand in (nm,pr):
                k=cm.product_key(cand,alias)
                if k: ks.add(k)
        n+=1
        if ks&keys: ok+=1
        else: miss.append((c['id'],sorted(ks)[:3],sorted(keys)[:2]))
print('CVE records with CNA affected',n,'resolve to a product key of the entry',ok,round(100*ok/n)); 
for m in miss[:25]: print(m)
