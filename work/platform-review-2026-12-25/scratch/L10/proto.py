"""Prototype artifact + digest in the proposed shape."""
import json
from tm import *
es=cm.collect_entries(); reg=cm.load_registry(); idx=cm.product_alias_index(reg)
now=datetime(2026,12,25,5,tzinfo=timezone.utc); prev=now-timedelta(days=28)
b=build(es,reg,now,use_rel=False,minn=2); p=build(es,reg,prev,use_rel=False,minn=2)
TOP={"actor":25,"technique":40,"vector":11,"product_class":22}
byid={e["id"]:e for e in es}
def nm(d,k): return reg[k]["name"] if d=="actor" else (DS[k]["name"] if d in("technique","vector") else k)
doc={"schema":1,"as_of":now.strftime("%Y-%m-%dT%H:%M:%SZ"),"dimensions":{}}
for d,n in TOP.items():
    pr=top(p,d,9999); rows=[]
    s0=b[d][top(b,d,1)[0]]["score"]
    for i,k in enumerate(top(b,d,n),1):
        r=b[d][k]; ids=[x for _,x in sorted(r["ids"],reverse=True)]
        dates=[byid[x]["discovered_at"][:10] for x in ids]
        old=pr.index(k)+1 if k in pr else None
        rows.append({"key":k,"name":nm(d,k),"rank":i,"weight":round(r["score"]/s0,2),"entries":r["n"],"here":r["home"],
          "first_seen":min(dates),"last_seen":max(cm.entry_activity_ts(byid[x])[:10] for x in ids),
          "trend":"new" if old is None else "rising" if old-i>=3 else "falling" if i-old>=3 else "steady","evidence":ids[:5]})
    doc["dimensions"][d]=rows
open("map.json","w").write(json.dumps(doc,indent=1,ensure_ascii=False)); print("json bytes",len(json.dumps(doc,indent=1,ensure_ascii=False)))
D=doc["dimensions"]
line=lambda d,n: ", ".join(f"{r['name']} ({r['here']})" if r['here'] else r['name'] for r in D[d][:n])
new=[k for k in top(build(es,reg,now,use_rel=False,minn=1),"actor",40) if b["actor"].get(k) is None][:4]
dg=f"""**Threat map** (as of 2026-12-25, from {sum(1 for e in es if e['kind'] not in SKIP)} entries, in brackets the entries that hit Switzerland). It raises a match, it never excludes: absence from this list is no reason to drop anything.
- Access: {line('vector',6)}
- Actors and tools: {line('actor',10)}
- New, one entry each: {', '.join(reg[k]['name'] for k in new)}
- Product classes: {line('product_class',8)}
- Here in the last 90 days: 23 public-sector incidents, 9 through a supplier, 16 with no stated access vector.
- Thin coverage against KEV: telephony, backup and storage, web app servers.
"""
print(dg); print("chars",len(dg),"~tokens",len(dg)//4)
for d in D: print(d,[(r["name"],r["trend"],r["here"]) for r in D[d][:15]])
