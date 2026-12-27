import sys, json
P = "/home/user/ctipilot/work/2026-12-27T1406Z-audit/truth-TD.claims.yaml"
import os
new = not os.path.exists(P)
out = []
if new:
    out.append("claims:\n")
for line in sys.stdin:
    line = line.rstrip("\n")
    if not line.strip():
        continue
    cid, verdict, url, passage = line.split(" ~~ ", 3)
    u = "null" if url == "-" else json.dumps(url, ensure_ascii=False)
    out.append('- {claim_id: "%s", verdict: %s, source_url: %s, passage: %s}\n' % (cid, verdict, u, json.dumps(passage[:200], ensure_ascii=False)))
open(P, "a").write("".join(out))
print(len(out))
