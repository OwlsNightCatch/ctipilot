"""Old against new claim rows: no row and no evidence may disappear."""
import json, re
from collections import Counter
o, n = json.load(open("/tmp/K3_a.json")), json.load(open("/tmp/K3_b.json"))
tot = Counter()
for run in o:
    A, B = {c["claim_id"]: c for c in o[run]}, {c["claim_id"]: c for c in n[run]}
    gone = [A[i] for i in A if i not in B]; more = [B[i] for i in B if i not in A]
    lost = [i for i in A if i in B and not set(A[i]["urls"]) <= set(B[i]["urls"])]
    gained = [i for i in A if i in B and not A[i]["urls"] and B[i]["urls"]]
    prose = [c for c in o[run] if c["kind"] in ("uncited", "derived") and c["surface"][:4] in ("body", "sect")]
    left = [c for c in n[run] if c["kind"] in ("uncited", "derived", "covered") and not c["urls"] and c["surface"][:4] in ("body", "sect")]
    print(f"{run}: rows {len(A)} -> {len(B)}, gone {len(gone)}, new {len(more)}, lost a url {len(lost)}; uncited prose rows {len(prose)}, now with a page {len(gained)}, without {len(left)}")
    for c in gone[:4]: print("   gone:", c["kind"], c["surface"], c["text"][:140])
    for c in more[:4]: print("   new :", c["kind"], c["surface"], c["text"][:140])
