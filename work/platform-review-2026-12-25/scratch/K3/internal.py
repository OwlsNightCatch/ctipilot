"""Records of the last 30 days that are no reader-facing update but make a floor move."""
import sys, subprocess
from pathlib import Path
R = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(R / "tools"), str(R / "site")]
import entry_record as er, content_model as cm
G = "/tmp/U1/git"
git = lambda *a: subprocess.run(["git", "-C", G, *a], capture_output=True, text=True).stdout
n = 0
for e in cm.collect_entries():
    recs = [r for r in e.get("updates") or [] if r["at"] >= "2026-11-25" and (r.get("internal") or r["type"] != "update")]
    if not recs: continue
    f = f"entries/{e['id']}.md"
    v = [git("show", f"{h}:{f}") for h in git("log", "--format=%H", "--reverse", "--", f).split()]
    for r in recs:
        i = next((i for i, t in enumerate(v) if f'at: "{r["at"]}"' in t.split("\n---\n")[0]), None)
        if not i: continue
        n += 1
        need, _ = er.change_moves(er._entry_of(v[i - 1]), er._entry_of(v[i]), "switzerland")
        if need: print(r["type"], "internal" if r.get("internal") else "", need, e["id"], r["run_id"], r.get("fields"))
print(n)
