# Report: size measurement (step 1a)

The measurement is `docs/measurements/2026-12-28-matchable-data-size.md`. This file holds what did not belong there: surprises, limits of the method, and the scripts as a listing. Nothing was committed. No pipeline state was written. The only files written in the repo are that one and this one, plus the build output in `site/_site/`, which is ignored.

## Surprises, by weight

1. **A monthly patch day passes the 4 MiB of one row file in both storage designs.** 2026-12-08 has 2,774 rows. Facts in the row: 5.98 MiB. Facts beside: 5.00 MiB. `vuln_rows.py` refuses a file above `FILE_MAX` and then every row of the day is gone for the rules and the site. A cut does not help (10 of each: 4.83 and 3.85 MiB), because the mass is 1,324 ordinary records of one author with 9.7 products each. The file compresses to 0.12 MiB. This is a reopen condition of ADR 0074, so the change needs a record that amends it.
2. **The 200 MB mark of ADR 0074 falls in any design.** With the facts in July 2027. With no change at all in December 2028. Only "facts beside, kept for 90 days" stays under 300 MB for 24 months, and dropping old fact files is deleting data, which is the operator's call.
3. **The site passes 1 GB inside 24 months with or without the change** (June 2028 against August 2028). The change is 62 MiB once, 5% of the total at 24 months. So "room for at least 24 months" can be given to the change, not to the site. The budget in the measurement says so.
4. **The file count is the nearest mark and has nothing to do with the change.** 15,149 files, 1,200 to 2,000 more a month, 20,000 between mid March and the end of April 2027. The present host has no such stop. It matters if the access restriction of decision 1 means another host.
5. **The date of a score is not in the record.** Only the container's `dateUpdated` is. Stored as `at` it changes on 82% of all record changes, against 27% for the rest of the candidate. Leave `at` out, or make it the day of the first read.
6. **`cpeApplicability` names no product.** It is a block of the container, and 35% of the records carry CPE names only there. Attaching a name to one of several `affected[]` items would be construction. For the size it was counted once per record, on the first product. The design has to say where these names go, for example a `cpe[]` of the record beside `affected[]`.
7. **The record has package URLs** (`packageURL`, 17.7% of the records) and the candidate has no key for them. Counted as `package.purl`. `collectionURL` is a URL, not an ecosystem name: the measurement mapped the well-known registries by host and kept the host otherwise. A real design must not invent an ecosystem.
8. **`kev.due` and `kev.ransomware` are not in the CVE record.** They come from the KEV catalogue, which `vuln_sources.py` reads anyway. Filled with placeholders of the right length for 29 records.
9. **The page `/vulnerabilities/` empties its store above 60 MiB** (`MANY` in `site/assets/js/vulns.js`). Ninety days of day parts with the facts inside are 74 MiB. Publish the facts in parts of their own.
10. **Ranges of commit ids are 12.4% of all bytes** (16.4% of the records, the kernel's). No inventory holds a commit id. The same records also carry version ranges. Whether to keep the commit ranges is a design question.
11. **The engine's plain reader takes 59.7% of the upper bounds.** "Clear" in the measurement means one version token. It does not mean that `vuln_engine` can compare it.
12. **`site/build.py` asks `api.github.com` once per build** (line 6150, best effort). The sandbox refused it and the build was the same. Named only because decision 2 says the site calls nothing.
13. **The comment at `SITE_SIZE_WARN_MIB` is out of date.** It says 382 MiB on 2026-12-26 and 41 to 56 MiB a month. The site is 284.1 MiB today.
14. **`work/` is 73% of the git history** (117.6 of 161.6 MiB) and 93% of the tracked tree. December added 44 MiB of it. The repository reaches the recommended 1 GB in 12 to 26 months because of it, not because of `state/cves/`.
15. **The brief's "19 KB of the smallest CVE pages" is the median.** The smallest is 7.3 KB.
16. **If a change of the new facts counts as "a fact changed" for an older CVE,** the 71 older rows a day become about 100.

## Corrections to the context file

- "About 700 new rows a day": 700 new and 71 older, 771.
- "The site is 284.1 MiB in 15,149 files": confirmed. The copy of the output that lay in the clone was stale, so the first build wrote 6,519 files.

## Limits of the method

- The records are the list as it stood on 2026-12-27 14:00Z, not as first read. A record gains CISA's part after one to three days, so a first read is a little smaller.
- The thirty days hold one patch day of 2,774 rows and three large batches of kernel records. The week holds neither, which is why its mean is 705 bytes against 902.
- The change rate comes from 10,786 records of which the cache holds two versions. 7,394 of them were published before November 2026. It says how late changes behave, not the first days of a record.
- The git figures come from a replay with invented timing (three commits a day, 1% of the rows in ten earlier files changed a day). Today's figure of the replay agrees with ADR 0074, which is the only check it has.
- The site's growth is one line through two points (0 in May, 284.1 MiB now) and a range around it.
- Rows from before the change keep no facts (decision 4), so the published window fills over 90 days.
- Names of record authors stand in the two tables of the largest records, as the CVE records write them. Remove them if decision 5 reads stricter than that.

## Could not be measured

The host's own deployment step. The traffic. The size of the repository on the host. Real fire by fire rewrites (four commits exist). A CSV form. EPSS.

## Left behind

Nothing in the repo. Scratch is in `$TMPDIR/matchable-size/` (the raw records as one file, 10.7 MB, and the scripts below). The local `.git` holds a stray temporary pack of 55 MiB (`git count-objects` calls it garbage). It was there before and was not touched.

## The scripts

Run in this order: `avail.py`, `load.py`, `measure.py`, `churn.py`, `gitsim.py`, `final.py`. `explore.py` and `day1208.py` only count and are left out. All read only, all write only below `$TMPDIR`.

### avail.py

```python
import json, subprocess, os, sys, glob, collections
ROOT = os.getcwd()  # run from the root of the repo
GIT=["git","--git-dir="+ROOT+"/.cache/vuln/days/cvelist.git"]
env={**os.environ,"GIT_NO_LAZY_FETCH":"1"}
days={}
for f in sorted(glob.glob(ROOT+"/state/cves/2026/*.jsonl")):
    d=os.path.basename(f)[:-6]
    days[d]=[json.loads(l)["id"] for l in open(f) if l.strip()]
allids=[c for d in days.values() for c in d if c.startswith("CVE-")]
paths={f"cves/{c.split('-')[1]}/{c.split('-')[2][:-3] or '0'}xxx/{c}.json":c for c in allids}
blob={}
pl=list(paths)
for i in range(0,len(pl),1000):
    out=subprocess.run(GIT+["ls-tree","main","--",*pl[i:i+1000]],capture_output=True,env=env,text=True).stdout
    for line in out.splitlines():
        meta,_,p=line.partition("\t"); blob[paths[p]]=meta.split()[2]
inp="\n".join(blob.values())+"\n"
out=subprocess.run(GIT+["cat-file","--batch-check"],input=inp,capture_output=True,env=env,text=True).stdout
have={}
for (c,o),line in zip(blob.items(),out.splitlines()):
    have[c]=not line.endswith("missing")
for d,ids in days.items():
    n=len(ids); g=sum(1 for c in ids if not c.startswith("CVE-")); t=sum(1 for c in ids if c in blob); h=sum(1 for c in ids if have.get(c))
    print(d,n,"nonCVE",g,"in tree",t,"blob local",h)
json.dump({"blob":blob,"have":have,"days":days},open(os.environ["TMPDIR"]+"/matchable-size/avail.json","w"))
```

### load.py

```python
"""Read raw CVE Record Format 5 records from the local cache of the CVE list. No network."""
import json, subprocess, os, gzip
ROOT = os.getcwd()  # run from the root of the repo
T = os.environ["TMPDIR"] + "/matchable-size"
GIT = ["git", "--git-dir=" + ROOT + "/.cache/vuln/days/cvelist.git"]
ENV = {**os.environ, "GIT_NO_LAZY_FETCH": "1"}

def raw_records():
    """{cve: raw record} of every row whose record the cache holds, cached as one gzip file under TMPDIR."""
    path = T + "/raw.json.gz"
    if os.path.exists(path):
        return json.load(gzip.open(path, "rt", encoding="utf-8"))
    a = json.load(open(T + "/avail.json"))
    todo = [(c, o) for c, o in a["blob"].items() if a["have"].get(c)]
    p = subprocess.Popen(GIT + ["cat-file", "--batch"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, env=ENV)
    out = {}
    import threading
    def feed():
        p.stdin.write(("\n".join(o for _, o in todo) + "\n").encode()); p.stdin.close()
    threading.Thread(target=feed, daemon=True).start()
    for c, o in todo:
        head = p.stdout.readline().split()
        n = int(head[2]); body = p.stdout.read(n); p.stdout.read(1)
        out[c] = json.loads(body)
    json.dump(out, gzip.open(path, "wt", encoding="utf-8"))
    return out

if __name__ == "__main__":
    r = raw_records()
    print(len(r))
```

### candidate.py

```python
"""The candidate record of one CVE from its raw CVE Record Format 5 record. A measurement, not the design."""
import json, re, sys, os, datetime
ROOT = os.getcwd()  # run from the root of the repo
sys.path[:0] = [ROOT + "/tools", ROOT + "/site"]
import vuln_engine as ve
import vuln_names as vn

_OPEN = ve._OPEN | {"unknown", "none", "-"}
_ALL = ve._ALL | {"all", "any", "all versions"}
_TOKEN = re.compile(r"[vVrR]?\d[\w.+:~()-]*|[0-9a-f]{7,40}")
ECO = {"registry.npmjs.org": "npm", "www.npmjs.com": "npm", "npmjs.com": "npm", "pypi.org": "PyPI", "pypi.python.org": "PyPI",
       "repo.maven.apache.org": "Maven", "repo1.maven.org": "Maven", "packagist.org": "Packagist", "crates.io": "crates.io",
       "rubygems.org": "RubyGems", "pkg.go.dev": "Go", "www.nuget.org": "NuGet", "nuget.org": "NuGet", "repo.hex.pm": "Hex",
       "hex.pm": "Hex", "cpan.org": "CPAN", "wordpress.org": "WordPress", "access.redhat.com": "Red Hat", "catalog.redhat.com": "Red Hat"}
day = lambda t: str(t or "")[:10]  # noqa: E731


def clear(text) -> bool:
    """One version, not words. The engine's own reader is stricter and is counted beside it."""
    return bool(_TOKEN.fullmatch(str(text or "").strip()))


def ranges_of(versions):
    """(ranges, fixed versions, complete, stats) in the OSV style, from the versions[] of one product."""
    out, fixed, complete, st = [], [], bool(versions), {"free": 0, "entries": len(versions or []), "engine": 0, "bounds": 0}
    for e in versions or []:
        lo, status = str(e.get("version") or "").strip(), e.get("status")
        hi, closed = (e.get("lessThanOrEqual"), True) if e.get("lessThanOrEqual") else (e.get("lessThan"), False)
        scheme = str(e.get("versionType") or "").lower()
        r = {"scheme": scheme} if scheme else {}
        if status == "unaffected":
            if clear(lo) and lo.lower() not in _OPEN:
                fixed.append(lo)  # "unaffected from 6.1.120": the fix of that branch
            elif lo.lower() not in _OPEN | _ALL:
                complete = False; st["free"] += 1
            continue
        if status != "affected":
            complete = False
            continue
        if hi:
            hi = str(hi).strip()
            st["bounds"] += 1
            st["engine"] += ve.parse("dotted", hi) is not None
            open_hi = hi == "*"
            if not (open_hi or clear(hi) or re.fullmatch(r"\d+(\.\d+)*\.\*", hi)) or not (lo.lower() in _OPEN or clear(lo)):
                complete = False; st["free"] += 1
                continue
            r["introduced"] = "0" if lo.lower() in _OPEN else lo
            if not open_hi:
                r["last_affected" if closed else "fixed"] = hi
                if not closed:
                    fixed.append(hi)
            for ch in e.get("changes") or []:
                if ch.get("status") == "unaffected" and clear(ch.get("at")):
                    fixed.append(str(ch["at"]))
            out.append(r)
        elif lo.lower() in _ALL:
            out.append({**r, "introduced": "0"})
        elif clear(lo) and lo.lower() not in _OPEN:
            done = [str(ch["at"]) for ch in e.get("changes") or [] if ch.get("status") == "unaffected" and clear(ch.get("at"))]
            out.append({**r, "introduced": lo, **({"fixed": done[0]} if done else {"last_affected": lo})})
            fixed += done
        else:
            complete = False; st["free"] += 1
    return out, list(dict.fromkeys(fixed)), complete and bool(out), st


def candidate(raw, names=None, kev_rows=None):
    """(candidate record, facts for the statistics)."""
    meta, boxes = raw["cveMetadata"], raw["containers"]
    cna, adps = boxes.get("cna") or {}, boxes.get("adp") or []
    out, facts = {}, {"free": 0, "entries": 0, "engine": 0, "bounds": 0, "cpe_app": 0, "purl": 0}
    cvss, kev, poc, exploited = [], None, [], []
    for by, box in [("cna", cna)] + [(str((a.get("providerMetadata") or {}).get("shortName") or "adp").lower().removesuffix("-adp"), a) for a in adps]:
        at = day((box.get("providerMetadata") or {}).get("dateUpdated"))
        for m in box.get("metrics") or []:
            for k, v in m.items():
                if k.startswith("cvssV") and isinstance(v, dict) and isinstance(v.get("baseScore"), (int, float)):
                    cvss.append({kk: vv for kk, vv in (("v", k[5:].replace("_", ".")), ("score", v["baseScore"]), ("sev", v.get("baseSeverity")),
                                                       ("vector", v.get("vectorString")), ("by", by), ("at", at)) if vv not in (None, "")})
            other = m.get("other") or {}
            if other.get("type") == "kev":
                c = other.get("content") or {}
                added = day(c.get("dateAdded"))
                row = (kev_rows or {}).get(meta["cveId"]) or {}
                due = row.get("dueDate") or (str(datetime.date.fromisoformat(added) + datetime.timedelta(days=21)) if added else "")
                kev = {"added": added, "due": due, "ransomware": row.get("knownRansomwareCampaignUse") or "Unknown"}
                if c.get("reference"):
                    exploited.append(str(c["reference"]))
        poc += [str(r["url"]) for r in box.get("references") or [] if "exploit" in (r.get("tags") or []) and r.get("url")]
    if cvss:
        out["cvss"] = cvss
    if kev:
        out["kev"] = kev
    refs = {k: list(dict.fromkeys(v)) for k, v in (("exploited", exploited), ("poc", poc)) if v}
    if refs:
        out["refs"] = refs
    app = list(dict.fromkeys(str(m["criteria"]) for box in [cna, *adps] for cfg in box.get("cpeApplicability") or [] for n in cfg.get("nodes") or []
                             for m in n.get("cpeMatch") or [] if m.get("criteria")))
    facts["cpe_app"] = len(app)
    affected = []
    items = [a for a in cna.get("affected") or [] if isinstance(a, dict)]
    for i, a in enumerate(items):
        p = {k: str(a[k]) for k in ("vendor", "product") if a.get(k)}
        cpe = list(dict.fromkeys([str(c) for c in a.get("cpes") or []] + (app if i == 0 else [])))  # the applicability block names no product: counted once
        if cpe:
            p["cpe"] = cpe
        if a.get("packageName") or a.get("packageURL"):
            host = re.sub(r"^https?://", "", str(a.get("collectionURL") or "")).split("/")[0]
            p["package"] = {k: v for k, v in (("ecosystem", ECO.get(host, host)), ("name", str(a.get("packageName") or "")), ("purl", str(a.get("packageURL") or ""))) if v}
            facts["purl"] += bool(a.get("packageURL"))
        rs, fixed, complete, st = ranges_of(a.get("versions"))
        for k in ("free", "entries", "engine", "bounds"):
            facts[k] += st[k]
        if rs:
            p["ranges"] = rs
        if fixed:
            p["fixed_versions"] = fixed
        p["ranges_complete"] = complete
        if names is not None:
            vid, pid = names.vendor_id(a.get("vendor")), names.product_id(a.get("vendor"), a.get("product") or a.get("packageName"))
            if vid:
                p["vendor_id"] = vid
            if pid:
                p["product_id"] = pid
        affected.append(p)
    if affected:
        out["affected"] = affected
    return out, facts


def cut(c, ranges=None, products=None, cpes=None):
    """The record with at most so many ranges and CPE names per product and products per record."""
    c = json.loads(json.dumps(c))
    aff = c.get("affected") or []
    for p in aff:
        if ranges is not None and (len(p.get("ranges") or []) > ranges or len(p.get("fixed_versions") or []) > ranges):
            p["ranges"] = p.get("ranges", [])[:ranges]
            if p.get("fixed_versions"):
                p["fixed_versions"] = p["fixed_versions"][:ranges]
            p["ranges_complete"] = False
            if not p["ranges"]:
                del p["ranges"]
        if cpes is not None and len(p.get("cpe") or []) > cpes:
            p["cpe"] = p["cpe"][:cpes]
            p["cpe_complete"] = False
    if products is not None and len(aff) > products:
        c["affected"] = aff[:products]
        c["affected_complete"] = False
    return c


size = lambda c: len(json.dumps(c, ensure_ascii=False, separators=(",", ":")).encode())  # noqa: E731
```

### measure.py

```python
import json, sys, os, zlib, gzip, statistics, collections
T = os.environ["TMPDIR"] + "/matchable-size"
sys.path.insert(0, T)
from load import raw_records, ROOT
from candidate import candidate, cut, size
sys.path[:0] = [ROOT + "/tools", ROOT + "/site"]
import vuln
names = vuln.load_names(vuln.load_table())
R = raw_records()
A = json.load(open(T + "/avail.json"))
WEEK = ["2026-12-%02d" % d for d in range(14, 21)]
MONTH = sorted(d for d in A["days"] if "2026-11-27" <= d <= "2026-12-26")
rows = {}
for d in A["days"]:
    for line in open(f"{ROOT}/state/cves/2026/{d}.jsonl", encoding="utf-8"):
        if line.strip():
            r = json.loads(line); rows[r["id"]] = (line.rstrip("\n"), d)
dump = lambda c: json.dumps(c, ensure_ascii=False, separators=(",", ":"))  # noqa: E731
gz = lambda s: len(zlib.compress(s.encode(), 9))  # noqa: E731

def pct(xs, q):
    xs = sorted(xs); return xs[min(len(xs) - 1, int(q * len(xs)))]

def line(label, xs):
    return f"{label:34s} n={len(xs):6d} mean={statistics.mean(xs):8.1f} median={statistics.median(xs):7.0f} p95={pct(xs, .95):7d} p99={pct(xs, .99):7d} max={max(xs):8d} sum={sum(xs)/2**20:7.2f} MiB"

VARIANTS = {"a everything": {}, "b ranges<=50": {"ranges": 50}, "b ranges<=20": {"ranges": 20}, "c products<=20": {"products": 20},
            "ranges<=20 products<=20": {"ranges": 20, "products": 20}, "ranges<=20 products<=20 cpe<=20": {"ranges": 20, "products": 20, "cpes": 20},
            "ranges<=10 products<=10 cpe<=10": {"ranges": 10, "products": 10, "cpes": 10}}
res = {}
for label, days in (("WEEK 2026-12-14..20", WEEK), ("MONTH 2026-11-27..12-26", MONTH)):
    ids = [c for d in days for c in A["days"][d]]
    got = [c for c in ids if c in R]
    print(f"\n##### {label}: rows {len(ids)}, records read {len(got)}, rows without a record in the cache {len(ids) - len(got)} ({sum(1 for c in ids if not c.startswith('CVE-'))} are not CVE ids)")
    cand = {c: candidate(R[c], names) for c in got}
    print(line("row today (bytes)", [len(rows[c][0].encode()) + 1 for c in ids]))
    print(line("raw record (bytes)", [len(dump(R[c]).encode()) for c in got]))
    for v, kw in VARIANTS.items():
        cs = {c: cut(cand[c][0], **kw) if kw else cand[c][0] for c in got}
        raw = [size(x) for x in cs.values()]
        print(line(v + " raw", raw))
        print(line(v + " gz each", [gz(dump(x)) for x in cs.values()]))
        # the two storage designs, per day file
        tot_in = tot_side = tot_old = g_in = g_side = g_old = 0
        biggest = (0, "")
        for d in days:
            old = [rows[c][0] for c in A["days"][d]]
            inrow = [(rows[c][0][:-1] + "," + dump(cs[c])[1:]) if c in cs and cs[c] else rows[c][0] for c in A["days"][d]]
            side = [dump({"id": c, **cs[c]}) for c in A["days"][d] if c in cs and cs[c]]
            o, i, s = ("\n".join(x) + "\n" for x in (old, inrow, side))
            tot_old += len(o.encode()); tot_in += len(i.encode()); tot_side += len(s.encode())
            g_old += gz(o); g_in += gz(i); g_side += gz(s)
            biggest = max(biggest, (len(i.encode()), d))
        n = len(ids)
        print(f"   files: today {tot_old/n:7.1f} B/row (gz {g_old/n:6.1f}) | in the row {tot_in/n:7.1f} B/row (gz {g_in/n:6.1f}) | beside: {tot_side/n:7.1f} B/row (gz {g_side/n:6.1f}), with today's file {(tot_old+tot_side)/n:7.1f} (gz {(g_old+g_side)/n:6.1f}) | largest day file in-row {biggest[0]/2**20:.2f} MiB {biggest[1]}")
        res[(label, v)] = {"mean": statistics.mean(raw), "in": tot_in / n, "side": tot_side / n, "old": tot_old / n, "gz_in": g_in / n, "gz_side": g_side / n, "gz_old": g_old / n, "biggest": biggest}
    # shares
    k = collections.Counter(); n = len(got)
    for c in got:
        x, f = cand[c]
        aff = x.get("affected") or []
        k["no score"] += "cvss" not in x
        k["more than one score"] += len(x.get("cvss") or []) > 1
        k["scores by more than one party"] += len({s["by"] for s in x.get("cvss") or []}) > 1
        k["at least one CPE"] += any(p.get("cpe") for p in aff)
        k["  CPE in affected[].cpes"] += any(a.get("cpes") for a in R[c]["containers"].get("cna", {}).get("affected") or [])
        k["  CPE in cpeApplicability"] += f["cpe_app"] > 0
        k["at least one package name"] += any((p.get("package") or {}).get("name") for p in aff)
        k["at least one package URL"] += f["purl"] > 0
        k["at least one clear range"] += any(p.get("ranges") for p in aff)
        k["every product ranges_complete"] += bool(aff) and all(p["ranges_complete"] for p in aff)
        k["only free text versions"] += f["entries"] > 0 and not any(p.get("ranges") or p.get("fixed_versions") for p in aff)
        k["no versions at all"] += f["entries"] == 0
        k["no affected product"] += not aff
        k["empty candidate"] += not x
        k["kev in the record"] += "kev" in x
        k["poc reference"] += bool((x.get("refs") or {}).get("poc"))
        k["a vendor_id"] += any(p.get("vendor_id") for p in aff)
        k["a product_id"] += any(p.get("product_id") for p in aff)
        k["more than 20 products"] += len(aff) > 20
        k["a product with more than 20 ranges"] += any(len(p.get("ranges") or []) > 20 for p in aff)
        k["a product with more than 50 ranges"] += any(len(p.get("ranges") or []) > 50 for p in aff)
        k["a product with more than 20 CPE"] += any(len(p.get("cpe") or []) > 20 for p in aff)
        k["state REJECTED"] += R[c]["cveMetadata"]["state"] != "PUBLISHED"
    for name, v in k.items():
        print(f"   {name:36s} {v:6d} {100*v/n:5.1f}%")
    bounds = sum(cand[c][1]["bounds"] for c in got); eng = sum(cand[c][1]["engine"] for c in got)
    ent = sum(cand[c][1]["entries"] for c in got); free = sum(cand[c][1]["free"] for c in got)
    print(f"   version entries {ent}, free text {free} ({100*free/ent:.1f}%), upper bounds {bounds}, of which the engine's dotted reader takes {eng} ({100*eng/bounds:.1f}%)")
    print(f"   products per record: mean {statistics.mean(len(cand[c][0].get('affected') or []) for c in got):.2f}, max {max(len(cand[c][0].get('affected') or []) for c in got)}")
    # what the bytes are
    part = collections.Counter()
    for c in got:
        x = cand[c][0]
        for key in ("cvss", "kev", "refs"):
            if key in x: part[key] += size(x[key])
        for p in x.get("affected") or []:
            for key, v in p.items(): part["affected." + key] += size(v) + len(key) + 3
    tot = sum(size(cand[c][0]) for c in got)
    print("   share of bytes: " + ", ".join(f"{k2} {100*v/tot:.1f}%" for k2, v in part.most_common()))
    print("   ten largest:")
    for c in sorted(got, key=lambda c: -size(cand[c][0]))[:10]:
        x = cand[c][0]; aff = x.get("affected") or []
        print(f"     {c} {size(x):7d} B gz {gz(dump(x)):6d} | products {len(aff)} ranges {sum(len(p.get('ranges') or []) for p in aff)} cpe {sum(len(p.get('cpe') or []) for p in aff)} fixed {sum(len(p.get('fixed_versions') or []) for p in aff)} poc refs {len((x.get('refs') or {}).get('poc') or [])} | {R[c]['cveMetadata'].get('assignerShortName')} | {(aff[0].get('vendor') if aff else '')} / {(aff[0].get('product') if aff else '')}"[:230])
json.dump({f"{a}|{b}": v for (a, b), v in res.items()}, open(T + "/res.json", "w"))
```

### churn.py

```python
"""How often a change of a record changes the candidate facts, from every version of a record the cache holds."""
import json, subprocess, os, sys, collections, gzip
T = os.environ["TMPDIR"] + "/matchable-size"
sys.path.insert(0, T)
from load import GIT, ENV, ROOT
from candidate import candidate, size
sys.path[:0] = [ROOT + "/tools", ROOT + "/site"]
import vuln_sources as vs
out = subprocess.run(GIT + ["cat-file", "--batch-check", "--batch-all-objects"], capture_output=True, env=ENV, text=True).stdout
oids = [l.split()[0] for l in out.splitlines() if l.split()[1] == "blob"]
p = subprocess.Popen(GIT + ["cat-file", "--batch"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, env=ENV)
import threading
threading.Thread(target=lambda: (p.stdin.write(("\n".join(oids) + "\n").encode()), p.stdin.close()), daemon=True).start()
by = collections.defaultdict(list)
for o in oids:
    head = p.stdout.readline().split(); body = p.stdout.read(int(head[2])); p.stdout.read(1)
    try:
        r = json.loads(body)
        by[r["cveMetadata"]["cveId"]].append(r)
    except Exception:
        pass
print("blobs", len(oids), "CVEs", len(by), "with more than one version", sum(1 for v in by.values() if len(v) > 1))
k = collections.Counter(); grow = []; pubs = collections.Counter()
rowish = lambda t: json.dumps({"cvss": sorted(map(str, t["cvss"])), "ssvc": t["ssvc"], "kev": t["kev"], "poc": t.get("poc"), "title": t["title"], "state": t["state"], "ref": t["ref"],
                               "aff": [(a.get("vendor"), a.get("product")) for a in t["affected"][:1]]}, sort_keys=True)  # noqa: E731
dayfiles = collections.defaultdict(lambda: [set(), set()])
for cve, vs_ in by.items():
    vs_.sort(key=lambda r: r["cveMetadata"].get("dateUpdated") or "")
    for a, b in zip(vs_, vs_[1:]):
        if a["cveMetadata"]["state"] != "PUBLISHED" or b["cveMetadata"]["state"] != "PUBLISHED":
            k["a state other than PUBLISHED"] += 1; continue
        k["pairs"] += 1
        ca, cb = candidate(a)[0], candidate(b)[0]
        k["  candidate.cvss with its date"] += ca.get("cvss") != cb.get("cvss")
        for c in (ca, cb):
            for sc in c.get("cvss") or []:
                sc.pop("at", None)
        pubs[b["cveMetadata"].get("datePublished", "")[:7]] += 1
        ra, rb = rowish(vs.trim(a)), rowish(vs.trim(b))
        row, cand = ra != rb, ca != cb
        k["row facts change (about today's row)"] += row
        k["candidate facts change"] += cand
        k["candidate changes, row does not"] += cand and not row
        k["neither"] += not cand and not row
        for key in ("cvss", "kev", "refs", "affected"):
            k["  candidate." + key] += ca.get(key) != cb.get(key)
        if cand and not row:
            aa, ab = ca.get("affected") or [], cb.get("affected") or []
            k["    only: cvss"] += ca.get("cvss") != cb.get("cvss") and aa == ab
            k["    only: affected"] += aa != ab
        pub, day = b["cveMetadata"].get("datePublished", "")[:10], b["cveMetadata"].get("dateUpdated", "")[:10]
        if pub >= "2026-11-27":
            if row: dayfiles[day][0].add(pub)
            if row or cand: dayfiles[day][1].add(pub)
for name, v in k.items():
    print(f"{name:44s} {v:6d} {100*v/max(1,k['pairs']):5.1f}%")
print("published in:", sorted(pubs.items())[-6:], "before 2026-11:", sum(v for m, v in pubs.items() if m < "2026-11"))
print("day files a day's changes touch (the day of the change: today's row facts / with the candidate facts)")
for d in sorted(dayfiles)[-32:]:
    print(" ", d, len(dayfiles[d][0]), len(dayfiles[d][1]))
```

### gitsim.py

```python
"""How much git history each storage design makes, on the real rows and records of 30 days.
Three commits a simulated day: the day's rows arrive in two halves as first read (without what CISA adds later), then
the rows of the day before get what CISA added, and 1% of the rows in ten earlier files change. Scratch repositories only."""
import json, sys, os, random, shutil, subprocess, copy
T = os.environ["TMPDIR"] + "/matchable-size"
sys.path.insert(0, T)
from load import raw_records, ROOT
from candidate import candidate, cut
sys.path[:0] = [ROOT + "/tools", ROOT + "/site"]
import vuln
names = vuln.load_names(vuln.load_table())
R = raw_records(); A = json.load(open(T + "/avail.json"))
DAYS = sorted(d for d in A["days"] if "2026-11-27" <= d <= "2026-12-26")
dump = lambda c: json.dumps(c, ensure_ascii=False, separators=(",", ":"))
KW = dict(a.split("=") for a in sys.argv[1:])
kw = {k: int(v) for k, v in KW.items()}
thin, fact = {}, {}  # id -> (first, final)
for d in DAYS:
    for line in open(f"{ROOT}/state/cves/2026/{d}.jsonl", encoding="utf-8"):
        r = json.loads(line); i = r["id"]
        first = {k: v for k, v in r.items() if k not in ("auto", "impact") and not (k in ("score", "way") and (r.get("score") or [0, 0, ""])[2] == "cisa")}
        thin[i] = (first, r)
        if i in R:
            raw = R[i]; bare = copy.deepcopy(raw); bare["containers"].pop("adp", None)
            c0, c1 = candidate(bare, names)[0], candidate(raw, names)[0]
            fact[i] = (cut(c0, **kw) if kw else c0, cut(c1, **kw) if kw else c1)
print("rows", len(thin), "with facts", len(fact), "first differs from final: thin", sum(a != b for a, b in thin.values()), "facts", sum(a != b for a, b in fact.values()))

def lines(design, ids, state):
    """{file suffix: text} of one day file."""
    out = {"": [], ".facts": []}
    for i in sorted(ids):
        t = thin[i][state[i]]; f = fact.get(i, ({}, {}))[state[i]]
        if design == "in-row":
            out[""].append(dump({**t, **f}))
        else:
            out[""].append(dump(t))
            if design == "beside" and f:
                out[".facts"].append(dump({"id": i, **f}))
    return {k: "\n".join(v) + "\n" for k, v in out.items() if v}

def git(repo, *a):
    return subprocess.run(["git", "-c", "gc.auto=0", "-c", "maintenance.auto=false", "-c", "user.name=m", "-c", "user.email=m@example.invalid", "-c", "commit.gpgsign=false", *a], cwd=repo, capture_output=True, text=True, check=True).stdout

for design in ("today", "in-row", "beside"):
    repo = f"{T}/sim-{design}"; shutil.rmtree(repo, ignore_errors=True); os.makedirs(repo + "/state/cves/2026")
    git(repo, "init", "-q"); random.seed(7)
    state, shown, written, commits = {}, {d: [] for d in DAYS}, 0, 0
    def commit(days, msg):
        global written, commits
        for d in days:
            for suffix, text in lines(design, shown[d], state).items():
                p = f"{repo}/state/cves/2026/{d}{suffix}.jsonl"
                old = open(p, encoding="utf-8").read() if os.path.exists(p) else None
                if old != text:
                    open(p, "w", encoding="utf-8").write(text); written += len(text.encode())
        git(repo, "add", "-A"); 
        if git(repo, "status", "--porcelain"):
            git(repo, "commit", "-q", "-m", msg); commits += 1
    for n, d in enumerate(DAYS):
        ids = sorted(A["days"][d]); half = len(ids) // 2
        for part in (ids[:half], ids[half:]):
            for i in part: state[i] = 0
            shown[d] += part; commit([d], f"{d} new")
        touched = set()
        if n:
            for i in shown[DAYS[n - 1]]: state[i] = 1
            touched.add(DAYS[n - 1])
            for e in random.sample(DAYS[:n], min(10, n)):
                for i in random.sample(shown[e], max(1, len(shown[e]) // 100)): state[i] ^= 1
                touched.add(e)
        commit(sorted(touched), f"{d} changes")
    before = git(repo, "count-objects", "-v").replace("\n", " ")
    loose = int(before.split("size: ")[1].split()[0])
    tree = sum(os.path.getsize(os.path.join(repo, "state/cves/2026", f)) for f in os.listdir(repo + "/state/cves/2026"))
    git(repo, "gc", "-q")
    pack = int(git(repo, "count-objects", "-v").split("size-pack: ")[1].split()[0])
    print(f"{design:8s} commits {commits} files written {written/2**20:7.1f} MiB ({written/2**20/30:5.2f} MiB a day) | tree {tree/2**20:6.2f} MiB | history unpacked {loose/1024:6.2f} MiB, packed {pack/1024:6.2f} MiB | a year packed {pack/1024*365/30:6.1f} MiB, unpacked {loose/1024*365/30:7.1f} MiB | {before}")
    shutil.rmtree(repo, ignore_errors=True)
```

### final.py

```python
import json, sys, os, statistics, copy, datetime
T = os.environ["TMPDIR"] + "/matchable-size"
sys.path.insert(0, T)
from load import raw_records, ROOT
from candidate import candidate, cut, size
sys.path[:0] = [ROOT + "/tools", ROOT + "/site"]
import vuln
names = vuln.load_names(vuln.load_table())
R = raw_records(); A = json.load(open(T + "/avail.json"))
DAYS = sorted(d for d in A["days"] if "2026-11-27" <= d <= "2026-12-26")
ids = [c for d in DAYS for c in A["days"][d] if c in R]
cand = {c: candidate(R[c], names)[0] for c in ids}
n = len(ids); base = statistics.mean(size(x) for x in cand.values())
print("records", n, "mean", round(base, 1))
for label, kw in (("r20", dict(ranges=20)), ("r50", dict(ranges=50)), ("p20", dict(products=20)), ("r20 p20 c20", dict(ranges=20, products=20, cpes=20)), ("r50 p50 c50", dict(ranges=50, products=50, cpes=50)), ("r100 p100 c100", dict(ranges=100, products=100, cpes=100))):
    cs = [cut(x, **kw) for x in cand.values()]
    touched = sum(a != b for a, b in zip(cs, cand.values()))
    s = [size(x) for x in cs]
    print(f"{label:16s} touched {touched:4d} ({100*touched/n:.2f}%) mean {statistics.mean(s):7.1f} ({100*(statistics.mean(s)/base-1):+.1f}%) p99 {sorted(s)[int(.99*n)]} max {max(s)}")
# leaner spellings of the same facts
def lean(x, at=True, fixed=True, complete=True, eco=False):
    x = copy.deepcopy(x)
    for s in x.get("cvss") or []:
        if at: s.pop("at", None)
    for p in x.get("affected") or []:
        if fixed and set(p.get("fixed_versions") or []) <= {r.get("fixed") for r in p.get("ranges") or []}:
            p.pop("fixed_versions", None)
        if complete and p.get("ranges_complete") is True:
            p.pop("ranges_complete")
    return x
for label, kw in (("without the date of a score", dict(fixed=False, complete=False)), ("fixed_versions only where no range names it", dict(at=False, complete=False)), ("ranges_complete only when false", dict(at=False, fixed=False)), ("all three", {})):
    s = statistics.mean(size(lean(x, **kw)) for x in cand.values())
    print(f"lean: {label:46s} mean {s:7.1f} ({100*(s/base-1):+.1f}%)")
nid = statistics.mean(size({k: [{kk: vv for kk, vv in p.items() if kk not in ("vendor_id", "product_id")} for p in v] if k == "affected" else v for k, v in x.items()}) for x in cand.values())
print(f"without vendor_id and product_id: mean {nid:.1f} ({100*(nid/base-1):+.1f}%)")
# exact single versions as a list
print("ranges that are one exact version:", sum(1 for x in cand.values() for p in x.get("affected") or [] for r in p.get("ranges") or [] if r.get("introduced") == r.get("last_affected")), "of", sum(len(p.get("ranges") or []) for x in cand.values() for p in x.get("affected") or []))
# projections
rows_day = 21005 / 30; older_day = 2128 / 30; R_ = rows_day + older_day
today_b = 8117122; b_row = 344.8
start = datetime.date(2026, 12, 28)
print(f"rows a day: {rows_day:.0f} new + {older_day:.0f} older = {R_:.0f}; a year {R_*365:.0f}")
for label, per in (("no change", 344.8), ("in the row, everything", 1239.4), ("beside, everything", 1264.2), ("in the row, cut 20", 1197.4), ("beside, cut 20", 1222.2), ("beside, facts kept 90 days", None)):
    if per:
        day = R_ * per / 1e6
        m12, m24 = today_b / 1e6 + 365 * day, today_b / 1e6 + 730 * day
        hit = start + datetime.timedelta(days=(200 - today_b / 1e6) / day)
    else:
        day = R_ * 342.7 / 1e6; keep = 90 * R_ * 921.5 / 1e6
        m12, m24 = today_b / 1e6 + 365 * day + keep, today_b / 1e6 + 730 * day + keep
        hit = start + datetime.timedelta(days=(200 - today_b / 1e6 - keep) / day)
    print(f"state/cves {label:28s} {day*30.4:6.1f} MB a month, 12 months {m12:6.0f} MB, 24 months {m24:6.0f} MB, passes 200 MB on {hit}")
```

