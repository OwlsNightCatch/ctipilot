from tm import *
es=cm.collect_entries(); reg=cm.load_registry(); idx=cm.product_alias_index(reg)
now=datetime(2026,12,25,5,tzinfo=timezone.utc)
m=build(es,reg,now,idx=idx,minn=2)
print("== current headline watch names: entries behind each (14 d activity)")
names={v["name"]:k for k,v in reg.items()}
for n in "Akira,Storm-3429,Shahid Kaveh,CyberAv3ngers,PLUME CASTLE,FLASHHILL,COLDSTART,ARTEX,SyncPress,Storm-0940,UNC7228,Cairn,Ven0m".split(","):
    k=names.get(n); ids=[e["id"] for e in es if k in e["entities"]]
    rk=top(m,"actor",999); print(f"{n:16} {k} entries={len(ids)} latest={ids[-1] if ids else None} map-rank={rk.index(k)+1 if k in rk else '-'}")
print("map headline names:",[reg[k]["name"] for k in top(m,"actor",40) if len(reg[k]["name"].split())<=2][:14])
print("== KEV 60 d (exogenous) vs map product classes")
rows=[l.split(" · ") for l in open("/tmp/l10hist/kev.txt") if l.startswith("CVE-")]
kc=collections.Counter(pclass("product:"+cm.slugify(r[2])) for r in rows)
t=top(m,"product_class",8); allc=top(m,"product_class",99)
print(len(rows),"unclassified",kc[None],"in top8",sum(v for k,v in kc.items() if k in t))
for k,v in kc.most_common(): print("  ",k,v,"map-rank",allc.index(k)+1 if k in allc else "-")
print("unclassified:",[r[2] for r in rows if pclass("product:"+cm.slugify(r[2])) is None])
print("== generic sample surface: rank change of product classes (x2 internet-facing high)")
S={"network-edge":2,"mail-gateway":2,"web-cms":2,"identity":2,"mail-groupware":1.5,"virtualization":1.5,"collaboration-filetransfer":1.5}
a=allc; b=sorted(allc,key=lambda k:-m["product_class"][k]["score"]*S.get(k,1)); print(" before",a[:10]); print(" after ",b[:10])
