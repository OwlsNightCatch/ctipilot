"""Ruling 8 as the prompt asks for it: drop each citation that the next one of its
paragraph repeats, then compare the claim rows. Every sentence must stay a row that names its page."""
import re, sys
from pathlib import Path
R = Path(__file__).resolve().parents[4]; sys.path[:0] = [str(R / "tools"), str(R / "site")]
import check_run as cr, claim_ledger as cl, content_model as cm
runs = {f"2026-12-{d}T0355Z-intel" for d in (21, 22, 23, 24, 25)}
n = dict(entries=0, dropped=0, rows=0, rows_after=0, merged=0, lost=0)
words = lambda t: set(re.findall(r"\w{3,}", t.lower()))
for e in cm.collect_entries():
    if e["run_id"] not in runs and not any(u.get("run_id") in runs for u in e.get("updates") or []): continue
    main = cm.split_update_sections(e["body"])[0]; out = []
    for block, _ in cr._prose_blocks(main):
        g = cr._citation_groups(block); cut = []
        for a, b in zip(g, g[1:]):
            if set(a[2]) <= set(b[2]):
                s, t = a[0], a[1]
                while s and block[s - 1] in "( ": s -= 1
                if block[t:t + 1] == ")": t += 1
                cut.append((s, t))
        for s, t in reversed(cut): block = block[:s] + block[t:]
        n["dropped"] += len(cut); out.append(block)
    A, B = cl._prose_claims(e["id"], "body", main), cl._prose_claims(e["id"], "body", "\n\n".join(out))
    n["entries"] += 1; n["rows"] += len(A); n["rows_after"] += len(B)
    for a in A:
        w = words(a["text"]); best = max(B, key=lambda b: len(w & words(b["text"])) / (len(w) or 1), default=None)
        cover = len(w & words(best["text"])) / (len(w) or 1) if best else 0
        if cover < 0.9 or not set(a["urls"]) <= set(best["urls"]):
            n["lost"] += 1; print("  ", e["id"][:40], round(cover, 2), a["kind"], a["text"][:110], "->", best["kind"], best["text"][:60])
print(n)
