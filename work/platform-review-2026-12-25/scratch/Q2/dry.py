import sys,time; sys.path[:0]=['tools','site']; import claim_ledger as cl
from pathlib import Path
w=Path('work/platform-review-2026-12-25/scratch/Q2/dry'); w.mkdir(exist_ok=True)
ids=sorted({l.split()[2] for l in open(sys.argv[1]) if l.startswith(('- updated 20','- published 20'))})[:20]
t=time.time(); print(cl.truth_ledger('2026-12-27T1406Z-audit','TA',[f'entries/{i}.md' for i in ids],w)); print(time.time()-t, len(cl._why_ids(w/'truth-TA.ledger.yaml','unread-fix')))
