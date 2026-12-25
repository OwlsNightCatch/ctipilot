"""Updates where a CVE id new to an entry tagged actively-exploited arrives marked exploited."""
from pathlib import Path
exec((Path(__file__).parent / "moves.py").read_text().split("for i, x in enumerate(u):")[0])
st = lambda e: {str(c["id"]): c.get("status") for c in e.get("cves") or []}
ex = lambda s: bool(set(s or []) & {"exploited", "cisa-kev"})
for i, x in enumerate(u):
    b, a = pair(x["id"], x["at"])
    if b is None: continue
    B, A = er._entry_of(b), er._entry_of(a); sb, sa = st(B), st(A)
    new = [c for c in sa if c not in sb and ex(sa[c])]
    if new and "actively-exploited" in (B.get("tags") or []):
        rec = [r for r in A["updates"] if r["at"] == x["at"]][0]
        print(lab(i), x["priority"], x["at"][:10], x["id"][11:50], "| ids before", len(sb), "exploited", [c for c in sb if ex(sb[c])][:4], "| new:", new, "| need now:", er.change_moves(B, A, "switzerland")[0], "\n    ", " ".join(rec["summary"].split())[:230])
