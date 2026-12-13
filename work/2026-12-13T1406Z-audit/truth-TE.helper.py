import yaml, json, os
W='/home/user/ctipilot/work/2026-12-13T1406Z-audit/'
LED=yaml.safe_load(open(W+'truth-TE.ledger.yaml'))['claims']
COUNTS=[82,42,33,49,32,29,22,21]
def entry_claims(n):  # n = 1..8
    s=sum(COUNTS[:n-1]); return LED[s:s+COUNTS[n-1]]
def q(s):
    return json.dumps(s, ensure_ascii=False)
def write_rows(n, default_url, url_notes, per_claim, default_passage, surface_notes=None):
    """per_claim: id -> (verdict, passage[, url]); url_notes: url -> passage; surface_notes: prefix-> passage"""
    path=W+'truth-TE.claims.yaml'
    new = not os.path.exists(path)
    out=[]
    if new: out.append('claims:')
    # skip ids already written
    have=set()
    if not new:
        import re
        have=set(re.findall(r'claim_id: ([0-9a-f]+)', open(path).read()))
    for c in entry_claims(n):
        cid=c['claim_id']
        if cid in have: continue
        urls=c.get('urls') or []
        if cid in per_claim:
            t=per_claim[cid]; verdict=t[0]; passage=t[1]; url=t[2] if len(t)>2 else (urls[0] if urls else default_url)
        else:
            verdict='ok'; url=urls[0] if urls else default_url
            passage=None
            if urls and urls[0] in url_notes: passage=url_notes[urls[0]]
            if passage is None and surface_notes:
                for k,v in surface_notes.items():
                    if c['surface'].startswith(k): passage=v; break
            if passage is None: passage=default_passage
        out.append('  - {claim_id: %s, verdict: %s, source_url: %s, passage: %s}'%(cid,verdict,q(url) if url else 'null',q(passage[:200])))
    open(path,'a').write('\n'.join(out)+'\n')
    return len(out)-(1 if new else 0)
