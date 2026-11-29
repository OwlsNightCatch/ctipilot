"""Audit plan: in-scope entries, out-of-scope list, balanced truth batches (by claim count)."""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "site")); sys.path.insert(0, str(ROOT / "tools"))
import content_model as cm
import claim_ledger as cl
RUN = "2026-11-29T1406Z-audit"
W = ROOT / "work" / RUN
inv = json.loads((W / "inventory.json").read_text())
prev_audit = "2026-11-22T1407Z-audit"
inscope, out = [], {prev_audit: []}
for x in inv["inscope"]:
    p = f"entries/{x['id']}.md"
    if x["run_id"] == prev_audit and not x["recs"]:
        out[prev_audit].append(p); continue
    inscope.append(p)
for eid, _ in inv["out"]:
    out[prev_audit].append(f"entries/{eid}.md")
def nclaims(p):
    e = cm.load_entry(ROOT / p)
    main, sections = cm.split_update_sections(e.get("body") or "")
    c = cl._field_claims(e, None) + cl._prose_claims(e["id"], "body", main)
    for s in sections: c += cl._prose_claims(e["id"], f"s {s.get('at')}", s.get("body") or "")
    return len(c)
sizes = {p: nclaims(p) for p in inscope}
names = ["TA", "TB", "TC", "TD", "TE", "TF"]
batches = {n: [] for n in names}; load = {n: 0 for n in names}
for p in sorted(inscope, key=lambda p: -sizes[p]):
    n = min(names, key=lambda n: load[n]); batches[n].append(p); load[n] += sizes[p]
for n in names: batches[n].sort()
plan = {"run_id": RUN,
        "window": {"start": "2026-11-22T14:07:07Z", "end": "2026-11-29T14:06:51Z", "window_hours": 170},
        "last_full_audit": "runs/2026-11-22/2026-11-22T1407Z-audit.md", "partial_audits_after": [],
        "open_partial_claim": "2026-10-21T1147Z-audit partial 2026-10-21T11:47:42Z wave=05 (ignored per Phase 0 step 2; older than 48 h)",
        "calibration_due": False, "calibration_note": "2026-11-01 report carries ## Priority calibration (November done)",
        "attack_pin": "up to date: local v20.1 == upstream latest v20.1",
        "out_of_scope": out,
        "out_of_scope_note": f"{len(out[prev_audit])} entries whose only in-window activity is records of the 2026-11-22 audit, plus its two recovered entries (Synology-SA-26:21, Huntress timeroasting), verified by that audit's own closing loop (v4.22)",
        "inscope": sorted(inscope), "truth_batches": batches, "batch_claims": load,
        "extra_leads": {}, "main_agent_leads": []}
(W / "audit-plan.json").write_text(json.dumps(plan, indent=1))
print(len(inscope), "in scope;", len(out[prev_audit]), "out;", load)
for n in names: print(n, [p.split('/')[-1][:40] for p in batches[n]])
