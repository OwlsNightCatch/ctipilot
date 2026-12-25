import sys; sys.path[:0]=['/home/user/ctipilot/tools','/home/user/ctipilot/site']
from pathlib import Path
import claim_ledger as cl, entry_record as er
cm=cl.cm; R=Path('/home/user/ctipilot')
b="Main.\n\n## Update — 2026-12-21T04:00Z\n\nVendor X fixed the flaw in **2.1** ([Vendor X, 2026-12-21](https://x.example/a)). Install it.\n"
print(cm.split_update_sections(b)); print([er.plain_prose(s['body']) for s in cm.split_update_sections(b)[1]])
es=list(cm.collect_entries(R/'entries',R))
for rid in ['2026-12-23T0355Z-intel','2026-12-24T0355Z-intel','2026-12-25T0355Z-intel']:
    a=[0,0,0]
    for e in es:
        secs=cm.split_update_sections(e.get('body') or '')[1]
        for r in e.get('updates') or []:
            if str(r.get('run_id'))!=rid or not r.get('summary'): continue
            a[0]+=1; a[1]+= not cl._record_claim(e['id'],r,secs)
            own=next((s['body'] for s in secs if str(s['at'])==str(r.get('at'))),'')
            if own: a[2]+= not cl._record_claim(e['id'],{**r,'summary':er.section_summary(own)},secs)
    print(rid,'record summaries',a[0],'removed as written',a[1],'removed if derived',a[2])
