import sys,json,os
out="/home/user/ctipilot/work/2026-12-20T1406Z-audit/truth-TF.claims.yaml"
new=not os.path.exists(out)
rows=[]
for ln in sys.stdin:
    ln=ln.rstrip("\n")
    if not ln.strip() or ln.startswith("#"): continue
    cid,v,u,ps=[x.strip() for x in ln.split("|",3)]
    rows.append("- {claim_id: %s, verdict: %s, source_url: %s, passage: %s}"%(json.dumps(cid),v,"null" if u=="-" else json.dumps(u),json.dumps(ps[:200])))
with open(out,"a") as f:
    if new: f.write("claims:\n")
    f.write("\n".join(rows)+"\n")
print("TF rows added:",len(rows))
