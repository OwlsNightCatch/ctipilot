from tm import *
import pathlib
es=cm.collect_entries(); reg=cm.load_registry(); idx=cm.product_alias_index(reg)
H=pathlib.Path("/tmp/l10hist/t"); D=["2026-10-30","2026-11-13","2026-11-27","2026-12-11"]
at=lambda d: datetime.fromisoformat(d+"T12:00:00+00:00")
now=at("2026-12-25")
act=lambda e: cm.parse_ts(cm.entry_activity_ts(e))
E180=[e for e in es if e["kind"] not in SKIP and (now-act(e)).days<=180]
home=[e for e in E180 if HOME in e["regions"]]; rest=[e for e in E180 if HOME not in e["regions"]]
print("180d home",len(home),"rest",len(rest))
for dim in("vector","product_class","technique"):
    H_=collections.Counter(k for e in home for k in facets(e,reg,idx)[dim]); R=collections.Counter(k for e in rest for k in facets(e,reg,idx)[dim])
    nh=sum(bool(facets(e,reg,idx)[dim]) for e in home); nr=sum(bool(facets(e,reg,idx)[dim]) for e in rest)
    rows=sorted(((H_[k]+1)/(nh+2)/((R[k]+1)/(nr+2)),k) for k in H_ if H_[k]>=3)[::-1]
    print(dim,"n with facet",nh,nr)
    for l,k in rows[:9]: print(f"   {k:28} home {H_[k]}/{nh} rest {R[k]}/{nr} lift {l:.1f} {(DS.get(k)or{}).get('name','')}")
inc=[e for e in home if e["kind"]=="incident" and SECTOR&set(e["sectors"])]
print("home public incidents 180d",len(inc),"no access vector mapped",sum(not vectors(e) for e in inc),"no technique",sum(not e["techniques"] for e in inc),"no actor",sum(not facets(e,reg,idx)["actor"] for e in inc),"via supplier (T1199/T1195/supply-chain tag)",sum(bool({"T1199","T1195"}&vectors(e) or "supply-chain" in e["tags"]) for e in inc))
print("backtest without T1190 / T1078")
for dim,n in(("vector",3),("technique",20)):
  for g in("home","all"):
    a_=b_=0
    for d in D:
        te=cm.collect_entries(H/d/"entries",root=H/d); tr=cm.load_registry(H/d/"entities/registry.yaml")
        t=set([k for k in top(build(te,tr,at(d),v=2,minn=2),dim,99) if k!="T1190"][:n])
        for e in es:
            if e["kind"] in SKIP or not at(d)<cm.parse_ts(e["discovered_at"])<=at(d)+timedelta(days=14): continue
            if g=="home" and HOME not in e["regions"]: continue
            f=facets(e,reg,idx)[dim]-{"T1190"}
            if f: b_+=1; a_+=bool(f&t)
    print(dim,n,g,a_,b_)
# novelty: actor/campaign/malware/tool keys of the next fortnight first seen in it
for d in D:
    te=cm.collect_entries(H/d/"entries",root=H/d); old={cm.resolve_entity_key(reg,k) for e in te for k in e["entities"]}
    nx=[e for e in es if at(d)<cm.parse_ts(e["discovered_at"])<=at(d)+timedelta(days=14) and e["kind"] not in SKIP]
    ks={k for e in nx for k in facets(e,reg,idx)["actor"]}
    print(d,"entity keys in next 14d",len(ks),"never seen before",len(ks-old), "entries with no known actor key",sum(not(facets(e,reg,idx)["actor"]&old) for e in nx),"/",len(nx))
print("audit-recovered entries since 2026-10-30:")
aud=[e for e in es if e["run_id"].endswith("-audit") and e["discovered_at"]>="2026-10-30" and e["kind"] not in SKIP]
hit=collections.Counter()
for e in aud:
    a=cm.parse_ts(e["discovered_at"]); m=build([x for x in es if x is not e],reg,a,idx=idx,minn=2); f=facets(e,reg,idx)
    on=[d for d,n in(("actor",15),("product_class",8)) if f[d]&set(top(m,d,n))]
    for d in on: hit[d]+=1
    print("  ",e["id"][:70],e["priority"],"home" if HOME in e["regions"] else "-",on)
print(len(aud),hit)
