import yaml, re, glob, sys, unicodedata
base="/home/user/ctipilot/work/2026-12-27T1406Z-audit/"
scope=yaml.safe_load(open(base+"scope.iter1.s5.yaml"))
pages=scope["pages"]
def norm(s):
    s=s.replace("\\/","/")
    s=unicodedata.normalize("NFKD",s)
    for a,b in (("’","'"),("‘","'"),("“",'"'),("”",'"'),("–","-"),("—","-"),("\\-","-"),("\\_","_"),("\\[","["),("\\]","]")):
        s=s.replace(a,b)
    s=re.sub(r"\]\([^)]*\)","]",s)
    s=re.sub(r"[\*\_\[\]\"'`]","",s)
    return re.sub(r"\s+"," ",s).strip().lower()
d=yaml.safe_load(open(base+"verification.iter1.s5.claims.yaml"))["claims"]
cache={}
for r in d:
    u=r.get("source_url")
    if u not in cache:
        p=pages.get(u) or {}
        txt=""
        for f in [p.get("body")]+(p.get("other") or []):
            if f:
                try: txt+=" "+open("/home/user/ctipilot/"+f,errors="replace").read()
                except Exception: pass
        cache[u]=norm(txt)
    parts=[x for x in re.split(r"\s*(?:\.\.\.|;)\s*",r["passage"]) if x]
    whole=norm(r["passage"]) in cache[u]
    if not whole:
        miss=[x for x in parts if norm(x) not in cache[u]]
        print(r["claim_id"], r["verdict"], "cache" if cache[u] else "NOCACHE", "| missing:", miss[:3])
