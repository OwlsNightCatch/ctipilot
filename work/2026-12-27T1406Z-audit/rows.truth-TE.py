import sys, json, yaml, re, os
# usage: python3 -I rows.truth-TE.py <jsonfile>   ; jsonfile: list of [claim_id, verdict, source_url, passage]
rows=json.load(open(sys.argv[1]))
p='truth-TE.claims.yaml'
new=not os.path.exists(p)
with open(p,'a') as f:
    if new: f.write('claims:\n')
    for cid,v,u,pa in rows:
        f.write('  - {claim_id: %s, verdict: %s, source_url: %s, passage: %s}\n'%(json.dumps(cid),v,json.dumps(u) if u else 'null',json.dumps(pa[:200],ensure_ascii=False)))
print('appended',len(rows))
