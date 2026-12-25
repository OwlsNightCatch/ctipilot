"""Set B measurements: stability, what the next fortnight hit, the watch replay."""
import sys, json
from pathlib import Path
from datetime import timedelta
ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "site")]
import threat_map as t
tm, cm = t.tm, t.cm
S = t.Store()
days = ["2026-10-30", "2026-11-13", "2026-11-27", "2026-12-11"]
docs = {d: S.build(t.moment(d)) for d in days + ["2026-12-25"]}
keys = {d: tm.snapshot_row(x, "")["top"] for d, x in docs.items()}
seq = days + ["2026-12-25"]
for k in tm.KINDS:
    n = tm.TOP[k]
    print(k, n, [f"{100*len(set(keys[a][k][:n]) & set(keys[b][k][:n]))/n:.0f}%" for a, b in zip(seq, seq[1:])])
tot = {k: [0, 0] for k in tm.KINDS}
for d in days:
    p = t.period(S, {k: v[:tm.TOP[k]] for k, v in keys[d].items()}, t.moment(d), t.moment(d) + timedelta(days=14))
    for k in tm.KINDS:
        tot[k][0] += p["off"][k][0]; tot[k][1] += p["off"][k][1]
print("off map over the four fortnights", {k: f"{a}/{b} {100*a/b:.0f}%" for k, (a, b) in tot.items()})
old, new, seen = [], [], {}
for path in sorted((ROOT / "work").glob("2026-12-*/probe.json")):   # searches before the replay
    if path.parent.name < "2026-12-20":
        seen.update({n.lower(): t.run_time(path.parent.name).strftime("%Y-%m-%dT%H:%M:%SZ")
                     for n in (json.loads(path.read_text()).get("threat_watch") or {}).get("names") or []})
for d in range(20, 26):
    run = f"2026-12-{d}T0355Z-intel"
    old.append(json.loads((ROOT / "work" / run / "probe.json").read_text())["threat_watch"]["names"])
    got = tm.watch_names(S.build(t.run_time(run)), seen)
    seen.update({w["name"].lower(): t.run_time(run).strftime("%Y-%m-%dT%H:%M:%SZ") for w in got})
    new.append([w["name"] for w in got])
    print(run, [f"{w['name']} ({w['why']})" for w in got], "entries", len({w["entry"] for w in got}))
print("distinct names before", len({n for x in old for n in x}), "after", len({n for x in new for n in x}))
print("kept from one fire to the next, before", [len(set(a) & set(b)) for a, b in zip(old, old[1:])],
      "after", [len(set(a) & set(b)) for a, b in zip(new, new[1:])])
print("home names before", len({n for x in old for n in x} & {w["name"] for w in docs["2026-12-25"]["watch"] if w["here"]}),
      "after", len({n for x in new for n in x} & {w["name"] for w in docs["2026-12-25"]["watch"] if w["here"]}))
