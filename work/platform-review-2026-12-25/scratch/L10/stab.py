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
for v,mn in ((2,2),):
    maps={d:build(*trees[d][:2],at(d) if d!="2026-12-25" else now,idx=trees[d][2],v=v,minn=mn,use_rel=False) for d in trees}
    ds=list(maps)
    for dim,n in N.items():
        st=[ov(top(maps[a],dim,n),top(maps[b],dim,n)) for a,b in zip(ds,ds[1:])]
        lk=[ov(top(build(es,reg,at(d),idx=idx,v=v,minn=mn,use_rel=False),dim,n),top(maps[d],dim,n)) for d in D]
        print(f"v{v} {dim:14} n={n} fortnight-to-fortnight {[f'{x:.0%}' for x in st]} rebuild-vs-true {[f'{x:.0%}' for x in lk]}")
