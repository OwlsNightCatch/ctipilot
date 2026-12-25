"""Sentences of the store that stand in no claim row (or only in part)."""
import re, sys
from pathlib import Path
R = Path(__file__).resolve().parents[4]; sys.path[:0] = [str(R / "tools"), str(R / "site")]
import claim_ledger as cl, content_model as cm, word_budget as wb
tok = lambda t: re.findall(r"\w+", t.lower())
def bare(sent, rows):
    s = tok(sent); hit = [False] * len(s); js = " " + " ".join(s) + " "
    for r in rows:
        jr = " " + " ".join(r) + " "
        if js in jr: return 0, len(s)
        k = len(r)
        for i in range(len(s) - k + 1) if k else []:
            if s[i:i + k] == r: hit[i:i + k] = [True] * k
    return hit.count(False), len(s)
if __name__ == "__main__":
    n = none = part = 0; ex = []
    for e in cm.collect_entries():
        if e["id"][:10] < sys.argv[1]: continue
        main, secs = cm.split_update_sections(e["body"])
        for text in [main] + [s["body"] for s in secs]:
            rows = [tok(re.sub(r"^\W*(Exposure|Detection|Triage|Defender takeaway|Hunting|Hunt)\W+", "", c["text"])) for c in cl._prose_claims(e["id"], "body", text)]
            for s in wb.sentences(text):
                miss, all_ = bare(s, rows); n += 1
                if miss == all_ and all_: none += 1; ex.append(("NONE", e["id"][:40], s[:120]))
                elif miss > 3: part += 1; ex.append(("part", e["id"][:40], f"{miss}/{all_} " + s[:120]))
    print(n, "sentences; in no row:", none, "; more than 3 words in no row:", part)
    for x in ex[:int(sys.argv[2])]: print(*x)
