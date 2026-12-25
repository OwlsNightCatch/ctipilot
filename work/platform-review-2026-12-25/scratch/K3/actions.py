"""For each labelled update: the lowest share of a new action's words that any old action holds."""
import sys, re, json
sys.argv = ["x"]
from pathlib import Path
R = Path(__file__).resolve().parents[4]
src = (Path(__file__).parent / "moves.py").read_text().split("for i, x in enumerate(u):")[0]
__file__ = str(Path(__file__).parent / "moves.py"); exec(src)
W = lambda t: set(w.strip(".-") for w in re.findall(r"[a-z0-9.\-]{2,}", str(t).lower())) - {""}
def text(e):
    ia = e.get("immediate_action") or {}
    return [a for a in e.get("actions") or []], (f"{ia.get('title')} {ia.get('action')}" if ia else "")
rows = []
for i, x in enumerate(u):
    b, a = pair(x["id"], x["at"])
    if b is None: continue
    B, A = er._entry_of(b), er._entry_of(a)
    (ab, ib), (aa, ia) = text(B), text(A)
    share = lambda n, olds: max([len(W(n) & W(o)) / max(1, len(W(n))) for o in olds] or [0])
    s = min([share(n, ab) for n in aa if n not in ab] or [9]); si = share(ia, [ib] if ib else []) if ia and ia != ib else 9
    if min(s, si) < 9:
        rows.append((round(s, 2), round(si, 2), lab(i), x["priority"], len(ab), len(aa), x["at"][:10], x["id"][11:55], er.change_moves(B, A, "switzerland")[0]))
for r in sorted(rows): print(*r)
if "--text" in __import__("os").environ.get("K3", ""):
    for i, x in enumerate(u):
        if not any(k in x["id"] for k in ("nginx2root", "juniper-session", "drupal-core-sa-core-2026-020", "micollab-misa-2026-0012", "zammad-cve", "keycloak")): continue
        b, a = pair(x["id"], x["at"]); B, A = er._entry_of(b), er._entry_of(a)
        for n in A.get("actions") or []:
            if n in (B.get("actions") or []): continue
            o = max(B.get("actions") or [""], key=lambda o: len(W(n) & W(o))); s = len(W(n) & W(o)) / max(1, len(W(n)))
            if s < .55: print("\n", lab(i), round(s, 2), x["id"][11:50], x["at"][:10], "\n OLD", o[:420], "\n NEW", n[:420])
