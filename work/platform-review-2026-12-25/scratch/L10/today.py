from tm import *
es=cm.collect_entries(); reg=cm.load_registry(); idx=cm.product_alias_index(reg)
now=datetime(2026,12,25,5,tzinfo=timezone.utc)
import time; t=time.time(); m=build(es,reg,now,idx=idx,minn=2); print("build s",round(time.time()-t,2))
g=build(es,reg,now,use_rel=False,idx=idx,minn=2)
for d in HALF:
    print("\n##",d,len(m[d])); gt=top(g,d,999)
    tot=sum(r["score"] for r in m[d].values())
    for k in top(m,d,15):
        r=m[d][k]; print(f"{k:58} {r['score']:7.1f} {r['score']/tot:4.0%} n={r['n']} home={r['home']} norel#{gt.index(k)+1} {(DS.get(k) or {}).get('name','')}")
# unclassified products last 90d
c=collections.Counter(); u=collections.Counter()
for e in es:
    if (cm.entry_activity_ts(e) or '')>='2026-09-26':
        for k in cm.entry_product_keys(e,idx):
            (c if pclass(k) else u)[k]+=1
print("classified",len(c),"un",len(u),sum(c.values()),sum(u.values())); print(u.most_common(40))
pe=[e for e in es if (cm.entry_activity_ts(e) or '')>='2026-09-26' and e['affected_products']]
print("entries with products",len(pe),"with a class",sum(any(pclass(k) for k in cm.entry_product_keys(e,idx)) for e in pe))
