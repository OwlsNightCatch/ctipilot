"""Stability and backtest: true store trees of four dates (git history), next 14 days as outcome."""
from tm import *
import pathlib
es=cm.collect_entries(); reg=cm.load_registry(); idx=cm.product_alias_index(reg)
H=pathlib.Path("/tmp/l10hist/t"); D=["2026-10-30","2026-11-13","2026-11-27","2026-12-11"]
def at(d): return datetime.fromisoformat(d+"T12:00:00+00:00")
trees={}
for d in D:
    te=cm.collect_entries(H/d/"entries",root=H/d); tr=cm.load_registry(H/d/"entities/registry.yaml")
    trees[d]=(te,tr,cm.product_alias_index(tr))
now=at("2026-12-25"); trees["2026-12-25"]=(es,reg,idx)
def ov(a,b): return len(set(a)&set(b))/max(1,len(b))
N={"actor":15,"technique":20,"vector":5,"product_class":8}
print("STABILITY overlap of top-N with the next snapshot, and leakage (rebuild from today's store as of that date vs the true tree)")
for v,mn in ((1,1),(2,2)):
    maps={d:build(*trees[d][:2],at(d) if d!="2026-12-25" else now,idx=trees[d][2],v=v,minn=mn) for d in trees}
    ds=list(maps)
    for dim,n in N.items():
        st=[ov(top(maps[a],dim,n),top(maps[b],dim,n)) for a,b in zip(ds,ds[1:])]
        lk=[ov(top(build(es,reg,at(d),idx=idx,v=v,minn=mn),dim,n),top(maps[d],dim,n)) for d in D]
        print(f"v{v} {dim:14} n={n} fortnight-to-fortnight {[f'{x:.0%}' for x in st]} rebuild-vs-true {[f'{x:.0%}' for x in lk]}")
print("\nBACKTEST share of the next 14 days' entries carrying the facet that hit the prior top-N")
def variants(d):
    te,tr,ti=trees[d]; a=at(d)
    yield "map v2",build(te,tr,a,idx=ti,v=2,minn=2)
    yield "no relevance",build(te,tr,a,idx=ti,v=2,minn=2,use_rel=False)
    yield "no decay 365d",build(te,tr,a,idx=ti,v=2,minn=2,half={k:9999 for k in HALF})
    yield "14d count",build([e for e in te if any((a-t).days<14 for t,_ in events(e,a))],tr,a,idx=ti,v=2,use_rel=False,half={k:9999 for k in HALF})
res=collections.defaultdict(lambda: collections.defaultdict(lambda:[0,0]))
for d in D:
    a=at(d); nx=[e for e in es if a<cm.parse_ts(e["discovered_at"])<=a+timedelta(days=14) and e["kind"] not in SKIP]
    groups={"home":[e for e in nx if HOME in e["regions"]],"high+":[e for e in nx if e["priority"] in("high","critical")],"all":nx}
    print(d,{g:len(x) for g,x in groups.items()})
    for name,m in variants(d):
        for dim,n in N.items():
            t=set(top(m,dim,n))
            for g,x in groups.items():
                for e in x:
                    f=facets(e,reg,idx)[dim]
                    if not f: continue
                    r=res[(dim,g)][name]; r[1]+=1; r[0]+=bool(f&t)
for k,v in sorted(res.items()): print(k,{n:f"{a}/{b}={a/b:.0%}" for n,(a,b) in v.items()})
