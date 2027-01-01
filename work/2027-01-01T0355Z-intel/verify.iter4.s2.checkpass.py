import glob, json, re, sys
import yaml
d = "/home/user/ctipilot/work/2027-01-01T0355Z-intel"
bodies = {}
for f in glob.glob(d + "/quote-bodies/*.extract.txt"):
    t = open(f, encoding="utf-8", errors="replace").read()
    m = re.match(r"<!-- (\S+) -->", t)
    if m:
        bodies[m.group(1)] = t
rows = yaml.safe_load(open(d + "/verification.iter4.s2.claims.yaml"))["claims"]
for r in rows:
    b = bodies.get(r["source_url"], "")
    if r["passage"] not in b:
        print("NOT FOUND", r["claim_id"], r["source_url"])
print(len(rows), "rows checked")
