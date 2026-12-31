import sys,json
out='/home/user/ctipilot/work/2026-12-27T1406Z-audit/truth-TB.claims.yaml'
n=0
with open(out,'a') as f:
    for line in sys.stdin.read().splitlines():
        if not line.strip(): continue
        cid,v,url,passage=line.split('~',3)
        url=None if url in ('','-') else url
        f.write('  - {claim_id: %s, verdict: %s, source_url: %s, passage: %s}\n'%(json.dumps(cid),v,json.dumps(url),json.dumps(passage[:198],ensure_ascii=False)))
        n+=1
print('added',n)
