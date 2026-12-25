"""dump.py <root> <out.json>: every claim row of the last five intel fires and the audit, with and without base."""
import sys, json
root, out = sys.argv[1:3]
sys.path[:0] = [root + "/tools", root + "/site"]
from pathlib import Path
import claim_ledger as cl
R = Path(root); doc = {}
for run in ("2026-12-20T1406Z-audit", "2026-12-21T0355Z-intel", "2026-12-22T0355Z-intel", "2026-12-23T0355Z-intel", "2026-12-24T0355Z-intel", "2026-12-25T0355Z-intel"):
    base = (R / "work" / run / "base.sha").read_text().strip() if (R / "work" / run / "base.sha").is_file() else None
    doc[run] = cl.build(run, base, R)
json.dump(doc, open(out, "w"))
