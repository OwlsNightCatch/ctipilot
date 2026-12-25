from tm import *
import tm, pathlib, itertools
es=cm.collect_entries(); reg=cm.load_registry(); idx=cm.product_alias_index(reg)
H=pathlib.Path("/tmp/l10hist/t"); D=["2026-10-30","2026-11-13","2026-11-27","2026-12-11"]
at=lambda d: datetime.fromisoformat(d+"T12:00:00+00:00")
N={"actor":15,"technique":20,"vector":4,"product_class":8}
T={d:(cm.collect_entries(H/d/"entries",root=H/d),cm.load_registry(H/d/"entities/registry.yaml")) for d in D}
def split(te,tr,a,dim,n):
    g=top(build(te,tr,a,use_rel=False,minn=2),dim,99); h=top(build([e for e in te if HOME in e["regions"]],tr,a,use_rel=False,minn=1),dim,99)
    q=n//3; out=h[:q]; return set(out+[k for k in g if k not in out][:n-len(out)])
def blend(te,tr,a,dim,n): return set(top(build(te,tr,a,minn=2),dim,n))
def glob(te,tr,a,dim,n): return set(top(build(te,tr,a,use_rel=False,minn=2),dim,n))
for dim,n in N.items():
  for g in("home","high+","all"):
    row=[]
    for nm,fn in(("blended",blend),("pressure only",glob),("1/3 home + 2/3 pressure",split)):
        a_=b_=0
        for d in D:
            t=fn(*T[d],at(d),dim,n)-{"T1190"}
            for e in es:
                if e["kind"] in SKIP or not at(d)<cm.parse_ts(e["discovered_at"])<=at(d)+timedelta(days=14): continue
                if g=="home" and HOME not in e["regions"]: continue
                if g=="high+" and e["priority"] not in("high","critical"): continue
                f=facets(e,reg,idx)[dim]-{"T1190"}
                if f: b_+=1; a_+=bool(f&t)
        row.append(f"{nm} {a_}/{b_}")
    print(f"{dim:14}{g:6}"," | ".join(row))
print("sensitivity of today's top lists to half-life x0.5 / x2")
now=datetime(2026,12,25,5,tzinfo=timezone.utc); b0=build(es,reg,now,use_rel=False,minn=2)
for f in(.5,2):
    b=build(es,reg,now,use_rel=False,minn=2,half={k:v*f for k,v in HALF.items()})
    print(f,{d:f"{len(set(top(b,d,n))&set(top(b0,d,n)))}/{n}" for d,n in N.items()})
rows=[l.split(" · ") for l in open("/tmp/l10hist/kev.txt") if l.startswith("CVE-")]
grp={(r[1],r[2]) for r in rows}; c=collections.Counter(pclass("product:"+cm.slugify(p)) for _,p in grp)
r8=top(b0,"product_class",99); print("KEV product-days",len(grp),[(k,v,r8.index(k)+1 if k in r8 else None) for k,v in c.most_common()])
inc=[e for e in es if e["kind"]=="incident" and HOME in e["regions"] and SECTOR&set(e["sectors"]) and e["discovered_at"]>="2026-09-26"]
for e in inc: print(e["id"][11:60],"supply" if "supply-chain" in e["tags"] else "-",sorted(vectors(e)),bool(re.search(r"provider|supplier|Dienstleister|developer|hosting",e["summary"])))
tot=ar=0
import glob as G
for f in sorted(G.glob("/home/user/ctipilot/work/2026-12-2[0-5]*-intel/slice.S3.md")):
    t=open(f).read().split("## Active-threat press watch")[1]
    for l in t.splitlines():
        if re.match(r"20\d\d-\d\d-\d\d \d\d:\d\dZ",l): tot+=1; ar+=bool(re.search("artex",l,re.I))
print("watch lines",tot,"naming ARTEX",ar)
