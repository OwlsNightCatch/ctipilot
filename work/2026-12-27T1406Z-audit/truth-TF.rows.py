import json, sys, re
path = 'truth-TF.claims.yaml'
alias = {}
out = []
for line in sys.stdin.read().splitlines():
    if not line.strip():
        continue
    if line.startswith('@'):
        k, v = line.split('=', 1)
        alias[k] = v
        continue
    cid, verdict, url, passage = line.split('|', 3)
    url = alias.get(url, url)
    assert len(passage) <= 200, (cid, len(passage))
    out.append('- {claim_id: %s, verdict: %s, source_url: %s, passage: %s}' % (
        json.dumps(cid), verdict, 'null' if url in ('', 'null') else json.dumps(url, ensure_ascii=False), json.dumps(passage, ensure_ascii=False)))
import os
if not os.path.exists(path):
    open(path, 'w').write('claims:\n')
open(path, 'a').write('\n'.join(out) + '\n')
print(len(out), 'rows appended')
