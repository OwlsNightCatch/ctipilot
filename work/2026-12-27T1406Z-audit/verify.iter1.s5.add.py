import yaml, sys, json
P="/home/user/ctipilot/work/2026-12-27T1406Z-audit/verification.iter1.s5.claims.yaml"
def add(rows):
    s=yaml.safe_load(open(P))["claims"]
    have={r["claim_id"] for r in s}
    for c,v,u,p in rows:
        assert c not in have,c
        assert len(p)<=200,(c,len(p))
        s.append({"claim_id":c,"verdict":v,"source_url":u,"passage":p}); have.add(c)
    open(P,"w").write("claims:\n"+"".join("- "+yaml.safe_dump(r,default_flow_style=True,width=10000,allow_unicode=True,sort_keys=False).strip()+"\n" for r in s))
    print(len(s))
