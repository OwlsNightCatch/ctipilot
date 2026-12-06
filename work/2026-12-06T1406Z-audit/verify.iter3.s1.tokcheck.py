import yaml,re,sys,datetime,html
R="2026-12-06T1406Z-audit"; W="work/"+R
d=yaml.safe_load(open(W+"/scope.iter3.s1.yaml"))
pages=d["pages"]
def rd(p):
    try: return open(p,errors="ignore").read()
    except Exception: return ""
body={u:(rd(v["body"])+"\n"+"\n".join(rd(o) for o in v.get("other",[]))) for u,v in pages.items()}
bypage={}
for u,v in pages.items():
    for c in v.get("claims",[])+v.get("also",[]): bypage.setdefault(c,[]).append(u)
byentry={}
for c in d["claims"]:
    for u in bypage.get(c["claim_id"],[]): byentry.setdefault(c["entry"],set()).add(u)
months=["January","February","March","April","May","June","July","August","September","October","November","December"]
def datevars(s):
    y,m,dd=map(int,s.split("-")); M=months[m-1]
    return [s,f"{dd} {M} {y}",f"{M} {dd}, {y}",f"{M} {dd}",f"{dd} {M}",f"{dd} {M[:3]} {y}",f"{M[:3]} {dd}",f"{dd}. {M}",f"{dd}.{m:02d}.{y}",f"{dd} {M[:3]}",f"{M} {dd}th",f"{M} {dd}st",f"{M} {dd}nd",f"{M} {dd}rd",f"{dd}-{M[:3]}-{y}", f"{M[:3]} {dd}, {y}", f"{dd}/{m:02d}/{y}"]
def has(t,txt):
    if re.fullmatch(r"\d{4}-\d\d-\d\d",t): return any(v in txt for v in datevars(t))
    if t in txt: return True
    if "," in t and t.replace(",","") in txt: return True
    return False
out=[]
for c in d["claims"]:
    txt=c["text"]
    toks=set(re.findall(r"CVE-\d{4}-\d+|\d{4}-\d\d-\d\d|\d+(?:[.,]\d+)+|\d+",txt))
    toks={t for t in toks if not (t.isdigit() and len(t)<=1)}
    urls=list(c.get("urls",[]))+bypage.get(c["claim_id"],[])
    urls=list(dict.fromkeys(urls))
    pool=set(urls)|byentry.get(c["entry"],set())
    own="\n".join(body.get(u,"") for u in urls)
    allp="\n".join(body.get(u,"") for u in pool)
    miss_own=[t for t in toks if not has(t,own)]
    miss_all=[t for t in toks if not has(t,allp)]
    out.append((c["claim_id"],c["entry"].split("/")[-1][:28],c["surface"],c["kind"],len(urls),len(own),miss_own,miss_all))
for o in out: print(*o)
