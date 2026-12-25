"""change_moves() on the 201 update records U1 labelled (needs /tmp/U1/git and upd201.json)."""
import sys, json, subprocess
from collections import Counter
from pathlib import Path
R = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(R / "tools"), str(R / "work/platform-review-2026-12-25/scratch/U1")]
import entry_record as er
from lab import lab, u
G = "/tmp/U1/git"
git = lambda *a: subprocess.run(["git", "-C", G, *a], capture_output=True, text=True).stdout
hist, rows = {}, []
def pair(eid, at):
    f = f"entries/{eid}.md"
    v = hist.setdefault(eid, [git("show", f"{h}:{f}") for h in git("log", "--format=%H", "--reverse", "--", f).split()])
    i = next((i for i, t in enumerate(v) if f'at: "{at}"' in t.split("\n---\n")[0]), None)
    return (v[i - 1], v[i]) if i else (None, None)
for i, x in enumerate(u):
    b, a = pair(x["id"], x["at"])
    if b is None: print("miss", x["id"], x["at"]); continue
    need, may = er.change_moves(er._entry_of(b), er._entry_of(a), "switzerland")
    rows.append((i, lab(i), x["priority"], need, may))
for name, f in (("required", lambda r: r[3]), ("allowed", lambda r: r[4])):
    c = Counter(r[1] for r in rows if f(r)); n = sum(c.values())
    print(name, n, dict(c), "kinds", dict(Counter(k for r in rows for k in f(r))))
print("required, not useful:", [(r[0], r[1], r[3], u[r[0]]["id"][:60]) for r in rows if r[3] and r[1] != "A"])
print("useful on critical/high without support:", [r[0] for r in rows if r[1] == "A" and r[2] in ("critical", "high") and not r[4]])
