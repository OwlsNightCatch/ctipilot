from tm import *
es=cm.collect_entries(); reg=cm.load_registry(); idx=cm.product_alias_index(reg); byid={e["id"]:e for e in es}
def ok(k):
    n=" ".join(str(reg[k]["name"]).split()); return len(n.split())<=2 and len(n)<=24 and not re.search(r"[()\[\]:,]",n)
def pick(day):
    now=datetime.fromisoformat(day+"T04:00:00+00:00"); b=build(es,reg,now,use_rel=False,minn=1)["actor"]
    first={k:min(byid[i]["discovered_at"][:10] for _,i in r["ids"]) for k,r in b.items()}
    order=sorted((k for k in b if ok(k)),key=lambda k:(-b[k]["score"],k)); used=set(); out=[]
    def take(cands,n,why):
        for k in cands:
            if n==0: return
            e=max(b[k]["ids"])[1]
            if k in [x for x,_ in out] or e in used: continue
            used.add(e); out.append((k,why)); n-=1
    take([k for k in order if b[k]["n"]>=2],5,"map")
    take([k for k in order if first[k]>=(now-timedelta(days=14)).strftime("%Y-%m-%d")],3,"new")
    dorm=sorted(k for k in order if b[k]["home"] and k.split(":")[0]=="actor" and (now-cm.parse_ts(max(cm.entry_activity_ts(byid[i]) for _,i in b[k]["ids"]))).days>14)
    s=now.toordinal()*2%max(1,len(dorm)); take(dorm[s:]+dorm[:s],2,"home, rotating")
    return out,len(dorm)
prev=None
for d in ("2026-12-20","2026-12-21","2026-12-22","2026-12-23","2026-12-24","2026-12-25"):
    o,n=pick(d); print(d,n,[(reg[k]["name"],w) for k,w in o]); 
    if prev: print("   kept from the day before",len({k for k,_ in o}&prev),"/",len(o))
    prev={k for k,_ in o}
