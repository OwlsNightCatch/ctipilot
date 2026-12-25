#!/usr/bin/env python3
"""Measure whether cited-page changes predict an audit's truth-pass findings.

Item 9 of the 2026-12-02 cost review (docs/measurements/2026-12-02-cost-and-quality.md): a
measurement, not a pipeline step. For every entry an audit's truth passes
checked, it pairs each cited URL with the latest publish-time body an
earlier intel run committed under work/<run>/bodies/ (matched on the body's
`url:` frontmatter), fetches the page's current text with
`tools/fetch_source.py extract`, diffs the two at sentence level and scores
the change against the truth passes' verdicts.

Needs trafilatura (`.claude/hooks/setup-deps.sh`): without it `extract`
falls back to raw HTML and every page looks changed.

    python3 docs/measurements/revision_prepass.py <audit-run-id> [--cache DIR]
"""
from __future__ import annotations
import argparse, hashlib, json, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[2]
TRUTH = {"F1", "F2", "F3", "F4", "F13", "F14", "F15"}
REVISION = re.compile(r"revis|since been|now says|now lists|has since|page now|later update")


def norm(u: str) -> str:
    u = re.sub(r"^https?://(www\.)?", "", u.strip().rstrip(").,;'\"`>"))
    return u.split("#")[0].rstrip("/").lower()


def sentences(text: str) -> list[str]:
    text = re.sub(r"\A(# extract:[^\n]*\n)?---\n.*?\n---\n", "", text, flags=re.S)
    out = []
    for s in re.split(r"\n+|(?<=[.!?])\s+", text):
        s = re.sub(r"https?://\S+", "", s)
        s = re.sub(r"\s+", " ", re.sub(r"[*_`#>\[\]()|]", " ", s)).strip().lower()
        if len(s) >= 40:
            out.append(s)
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("audit_run")
    ap.add_argument("--cache", default=None, help="where current bodies go (default: a temp dir)")
    a = ap.parse_args()
    work = ROOT / "work" / a.audit_run
    plan = json.load(open(work / "audit-plan.json"))
    base = (work / "base.sha").read_text().strip()
    cache = Path(a.cache or f"/tmp/revision-prepass-{a.audit_run}")
    cache.mkdir(parents=True, exist_ok=True)

    bodies: dict[str, list[dict]] = {}
    files = subprocess.run(["git", "-C", str(ROOT), "ls-files", "work/*/bodies/*"],
                           capture_output=True, text=True).stdout.split()
    for f in files:
        run = f.split("/")[1]
        if run >= a.audit_run or not (ROOT / f).is_file():
            continue
        m = re.search(r"^url:\s*(\S+)", (ROOT / f).read_text(errors="replace")[:3000], re.M)
        if m:
            bodies.setdefault(norm(m.group(1)), []).append({"run": run, "path": f, "url": m.group(1)})

    labels = {}
    for tf in sorted(work.glob("truth-T*.yaml")):
        for e in (yaml.safe_load(open(tf)) or {}).get("entries") or []:
            fs = e.get("findings") or []
            labels[e["entry"]] = {"verdict": e.get("verdict"),
                                  "truth": any(x.get("code") in TRUTH for x in fs),
                                  "revision": bool(REVISION.search(json.dumps(fs).lower()))}

    pop = []
    for paths in plan["truth_batches"].values():
        for path in paths:
            txt = subprocess.run(["git", "-C", str(ROOT), "show", f"{base}:{path}"],
                                 capture_output=True, text=True).stdout
            urls = {norm(u) for u in re.findall(r"https?://[^\s)\]\"'<>`]+", txt)}
            m = re.match(r"\A---\n(.*?)\n---\n", txt, re.S)
            fm = yaml.safe_load(m.group(1)) if m else {}
            quotes = [(q.get("source_url"), q.get("quote")) for q in fm.get("evidence") or []
                      if isinstance(q, dict) and q.get("source_url") and q.get("quote")]
            pop.append({"entry": path[len("entries/"):-3], "urls": sorted(u for u in urls if u in bodies),
                        "quotes": quotes})

    def fetch(u: str) -> tuple[str, int]:
        last = max(bodies[u], key=lambda c: c["run"])
        out = cache / (hashlib.sha1(u.encode()).hexdigest()[:16] + ".md")
        if not out.exists():
            r = subprocess.run([sys.executable, str(ROOT / "tools/fetch_source.py"), "--max-chars",
                                "400000", "extract", last["url"]], capture_output=True, text=True,
                               timeout=180, cwd=str(ROOT))
            out.write_text(r.stdout)
        old = set(sentences((ROOT / last["path"]).read_text(errors="replace")))
        new = sentences(out.read_text(errors="replace"))
        if sum(map(len, new)) < 400:
            return u, -1
        return u, sum(len(s) for s in new if s not in old) + sum(len(s) for s in old if s not in set(new))

    needed = sorted({u for p in pop for u in p["urls"]})
    with ThreadPoolExecutor(8) as ex:
        change = dict(ex.map(fetch, needed))
    rows = []
    for p in pop:
        vals = [change[u] for u in p["urls"] if change.get(u, -1) >= 0]
        if vals and p["entry"] in labels:
            rows.append({**labels[p["entry"]], "entry": p["entry"], "max_change": max(vals)})
    print(f"entries checked by the truth passes: {len(pop)}; measurable (a publish-time body "
          f"and a readable current page): {len(rows)}; cited pages paired: {len(needed)}")
    for th in (1, 500, 1000, 2000, 4000):
        sel = [r for r in rows if r["max_change"] >= th]
        print(f"changed >= {th:4d} chars: routes {len(sel):2d}/{len(rows)}, "
              f"truth-flagged {sum(r['truth'] for r in sel)}/{sum(r['truth'] for r in rows)}, "
              f"revision-caused {sum(r['revision'] for r in sel)}/{sum(r['revision'] for r in rows)}, "
              f"factual errors {sum(r['verdict'] == 'factual-error' for r in sel)}/"
              f"{sum(r['verdict'] == 'factual-error' for r in rows)}, "
              f"clean {sum(r['verdict'] == 'clean' for r in sel)}/{sum(r['verdict'] == 'clean' for r in rows)}")

    # Predictor 2: does every evidence quote still appear on its page today?
    # Needs no stored body: the quote is the publish-time baseline.
    def flat(s: str) -> str:
        s = s.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
        return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()

    def page(url: str) -> str:
        out = cache / ("q-" + hashlib.sha1(url.encode()).hexdigest()[:16] + ".md")
        if not out.exists():
            r = subprocess.run([sys.executable, str(ROOT / "tools/fetch_source.py"), "--max-chars",
                                "400000", "extract", url], capture_output=True, text=True,
                               timeout=180, cwd=str(ROOT))
            out.write_text(r.stdout)
        return out.read_text(errors="replace")

    qurls = sorted({u for p in pop for u, _ in p["quotes"]})
    with ThreadPoolExecutor(8) as ex:
        pages = dict(zip(qurls, ex.map(lambda u: flat(page(u)), qurls)))
    qrows = []
    for p in pop:
        if p["entry"] not in labels or not p["quotes"]:
            continue
        readable = [(u, q) for u, q in p["quotes"] if len(pages.get(u, "")) >= 400]
        if not readable:
            continue
        gone = [q for u, q in readable if flat(q) not in pages[u]]
        qrows.append({**labels[p["entry"]], "entry": p["entry"], "gone": len(gone), "quotes": len(readable)})
    sel = [r for r in qrows if r["gone"]]
    def cnt(rs, k): return sum(1 for r in rs if (r[k] if k != "fe" else r["verdict"] == "factual-error"))
    print(f"\nevidence quotes: {len(qrows)} entries with a readable quoted page "
          f"({sum(r['quotes'] for r in qrows)} quotes)")
    print(f"a quote no longer on its page: routes {len(sel)}/{len(qrows)}, "
          f"truth-flagged {cnt(sel, 'truth')}/{cnt(qrows, 'truth')}, "
          f"revision-caused {cnt(sel, 'revision')}/{cnt(qrows, 'revision')}, "
          f"factual errors {cnt(sel, 'fe')}/{cnt(qrows, 'fe')}, "
          f"clean {sum(r['verdict'] == 'clean' for r in sel)}/{sum(r['verdict'] == 'clean' for r in qrows)}")
    for r in sorted(qrows, key=lambda r: -r["gone"]):
        print(f"  {r['gone']}/{r['quotes']} gone  {r['verdict']:13s} truth={int(r['truth'])} "
              f"rev={int(r['revision'])}  {r['entry']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
