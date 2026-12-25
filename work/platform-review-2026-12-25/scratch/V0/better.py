import sys; sys.path.insert(0,'/tmp/v0'); from estate import *
al={}
for r in recs:
    if str(r['key']).startswith('product:'): al.setdefault(r.get('merged_into') or r['key'],set()).update([r['name'],*(r.get('aliases') or [])])
def strip(n): return re.sub(r'\s+(19|20)?\d+(\.\d+)*$','',n).strip()
def hit(c,p):
    a,b=cm.slugify(strip(c)),cm.slugify(p); return tl._has_words(a,b) or tl._has_words(b,a)
tp=fp=fn=0; M=[]
for i,e in enumerate(v):
    names=set(e.get('affected_products') or [])
    for k in cm.entry_product_keys(e,alias): names|=al.get(k,set())
    h={c['name'] for c in estate if any(hit(c['name'],n) for n in names)}
    t=i in truth
    tp+=bool(h) and t; fp+=bool(h) and not t; fn+=(not h) and t
    if bool(h)!=t: M.append((i,e['_id'],h))
print('improved: tp',tp,'fp',fp,'fn',fn); print(*M,sep='\n')
