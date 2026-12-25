"""Which of the 201 labelled updates move a target version, and are quiet (run like moves.py)."""
import io, contextlib, sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
with contextlib.redirect_stdout(io.StringIO()):
    from moves import er, lab, u, pair, rows
from collections import Counter
hit = []
for i, l, prio, need, may in rows:
    b, a = (er._entry_of(t) for t in pair(u[i]["id"], u[i]["at"]))
    t = er.target_moves(b, a)
    if t: hit.append((i, l, prio, t, need))
print("target moved", len(hit), Counter(h[1] for h in hit))
quiet = [h for h in hit if not h[4]]
print("of them not required (NOTE when quiet)", len(quiet), Counter(h[1] for h in quiet), Counter(h[2] for h in quiet))
for h in quiet: print("  ", *h[:4], u[h[0]]["id"])
