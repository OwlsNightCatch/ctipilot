#!/usr/bin/env python3
"""Claim ledger: the exhaustive checklist a verifier pass walks.

Why this exists. Over the 27 intel fires of September 2026 the Phase 5.7 loop
hit its 8-iteration cap 15 times and reached a confirmed double-CLEAN only 4
times. The telemetry analysis of the 2026-09-29 setup review found why: each
cold pass SAMPLES the claims it checks, so iteration 1 surfaced only 23% of all
findings, 40% of flagged entries got their first finding at iteration 2 or
later, and 8 of 14 CLEAN verdicts were refuted by the next pass on defects that
were already in the text the CLEAN pass had read. More passes of a sampler do
not converge; a pass that must answer for every claim does.

This tool turns a run's reader-facing prose into a numbered list of claims:
every inline-citation clause (the text a citation vouches for, per
`check_run._citation_clauses`), every sentence that carries no citation at all
(the F5 surface), and the frontmatter statements a reader or a triage agent
acts on (headline, summary, immediate_action, each action, each cves[] record).
The verifier writes one verdict row per claim; its pass is complete only when
every claim has a row.

    python3 tools/claim_ledger.py <run-id>                 # write work/<run-id>/claims.yaml
    python3 tools/claim_ledger.py <run-id> --iteration N   # also snapshot claims.iterN.yaml
                                                           # and list what changed since N-1
    python3 tools/claim_ledger.py <run-id> --iteration N --role R [--shards K|auto] [--notes-file F]
                                                           # Shards default to auto
                                                           # Also write the pass's exact
                                                           # scope (first | post-fix |
                                                           # confirmation | fix-check) with class tags,
                                                           # fetch mode and cached passages;
                                                           # And the pass's brief,
                                                           # spawn.verify.iterN[.sK].md
    python3 tools/claim_ledger.py <run-id> --coverage N    # compare the verifier's
                                                           # verification.iterN.claims.yaml
                                                           # against the ledger
    python3 tools/claim_ledger.py <run-id> --findings N    # The pass's verdict and
                                                           # model lines, coverage and every
                                                           # finding, numbered for ingest
    python3 tools/claim_ledger.py <run-id> --truth TA <entry.md>...
                                                           # The ledger of audit truth
                                                           # pass TA, truth-TA.ledger.yaml,
                                                           # whole entries without the claims an
                                                           # audit and another fire read ok on the
                                                           # same text and page (listed in
                                                           # truth-TA.settled.yaml)
    python3 tools/claim_ledger.py <run-id> --truth-coverage TA
                                                           # its truth-TA.claims.yaml rows
                                                           # against that ledger
    python3 tools/claim_ledger.py <run-id> --settled-rate  # defect rate of the settled claims
                                                           # the passes read as a sample

Scope: the run's NEW entries (whole entry) and, on entries the run UPDATED,
the sections this run wrote plus every frontmatter field its records declare.
With a base ref (`--base REF`, or `work/<run-id>/base.sha`, which Phase 0 of
both the intel fire and the quality audit writes) an updated entry contributes only the claims that
differ from the entry at that ref: an audit that corrects one sentence of a
long legacy entry answers for that sentence, not for the whole analysis its
truth pass already checked. The same base also lists the sentences a fire
edited inside an EARLIER `## <Type> — <at>` section (a wrong earlier update
fixed where it stands): without it a post-fix pass never saw them, and the
2026-10-20 cleanup wave found one only by reading the diff.
Claim ids are content hashes, so an unchanged claim keeps its id across
iterations and a remediated one gets a new id: `--iteration` lists exactly the
claims a post-fix pass must re-check.

Output is a YAML subset the verifier can Read directly (one mapping per claim).
Stdlib only.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import re
import subprocess
import sys
from datetime import date, timedelta
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "site"))
sys.path.insert(0, str(ROOT / "tools"))

import check_run  # noqa: E402 (one definition of clause, uncited sentence and covering citation)
import content_model as cm  # noqa: E402
import entry_record  # noqa: E402
import threat_records  # noqa: E402
import work_state  # noqa: E402

_LINK_RE = re.compile(r"\[[^\]\n]+\]\((https?://[^)\s]+)\)")
_SENT_RE = re.compile(r"(?<=[.!?])\s+(?=[A-Z(*`\"'\[])")
_LABEL_RE = check_run._LABELLED_RE  # noqa: SLF001


def _cid(entry_id: str, surface: str, text: str, exact: str = "") -> str:
    """`exact` is hashed as it stands: in code an indent or a capital changes
    the meaning, so a rule that was re-indented is a new claim."""
    norm = re.sub(r"\s+", " ", text).strip().lower()
    return hashlib.sha1(f"{entry_id}|{surface}|{norm}{'|' + exact if exact else ''}".encode("utf-8")).hexdigest()[:10]


def _plain(text: str) -> str:
    return re.sub(r"\s+", " ", _LINK_RE.sub(lambda m: "", text)).strip()


_FULL_SENTENCE_RE = re.compile(r"^[^\w]*[A-Z0-9].*\s.*[.!?][)\"'\u201d*\]\s]*(?:\(\s*\)\W*)?$", re.S)


def _is_row(text: str, least: int) -> bool:
    """A whole sentence of two words or more is a claim at any length ("No fix is
    planned." is the kind the budget never cuts), a fragment from `least`
    characters on."""
    return bool(_FULL_SENTENCE_RE.match(text)) or len(text) >= least


def _prose_claims(entry_id: str, surface: str, text: str) -> list[dict]:
    claims = []
    for clause, urls in check_run._citation_clauses(text):  # noqa: SLF001
        t = _plain(clause)
        if not _is_row(t.strip(" (),;:"), 5):  # "No fix ([V](url))"
            continue
        claims.append({"claim_id": _cid(entry_id, surface, t), "entry": entry_id,
                       "surface": surface, "kind": "cited", "text": t, "urls": urls})
    # A sentence with no citation of its own is a row too. The next citation of
    # its paragraph covers it (kind `covered`): the row names that page.
    # With none after it, it is an F5 candidate (`uncited`). In a labelled line
    # it is `derived` analysis, which the verifier checks follows from cited facts.
    for sent, labelled, urls in check_run._uncited_sentences(text):  # noqa: SLF001
        t = _plain(sent).strip(" ;,:")
        # the words after a sentence's last citation open in lower case or behind a mark
        tail = bool(re.match(r"[\s;,:)\]]*[a-z]|[\s)\]]*[;,:]", sent))
        if not _is_row(t, 12 if urls or tail else 25):
            continue
        claims.append({"claim_id": _cid(entry_id, surface, t), "entry": entry_id, "surface": surface,
                       "kind": "derived" if labelled else "covered" if urls else "uncited",
                       "text": t, "urls": urls, **({"covered": True} if urls else {})})
    return claims + (_code_claims(entry_id, text) if surface == "body" else [])


def _code_claims(entry_id: str, main: str) -> list[dict]:
    """One row per block of detection code (docs/adr/0083), with the citation
    of its own item and never a neighbour's: the gate FAILs an item with code
    and no citation. The sentences above read the body without its code, so no
    line of a rule is a row of its own and no row of an entry without code moves."""
    out = []
    for item in entry_record.wb.detection_items(main):
        code = item["code"]
        if code is None:
            continue
        said = f"{code['format']} {code['origin']}" + (f" license={code['license']}" if code["license"] else "")
        head = f"detection code ({said}) under \"{_plain(item['sign'])}\":"
        out.append({"claim_id": _cid(entry_id, "body", head, exact=code["text"]), "entry": entry_id, "surface": "body",
                    "kind": "detection-code", "text": f"{head} {code['text']}", "urls": _LINK_RE.findall(item["sign"])})
    return out


def _field_claims(e: dict, fields: set[str] | None) -> list[dict]:
    eid = e["id"]
    out = []

    def add(surface: str, text: str, kind: str = "frontmatter"):
        t = re.sub(r"\s+", " ", str(text or "")).strip()
        if t:
            out.append({"claim_id": _cid(eid, surface, t), "entry": eid, "surface": surface,
                        "kind": kind, "text": t, "urls": []})

    def wants(name: str) -> bool:
        return fields is None or name in fields

    if wants("title"):
        add("title", e.get("title"))
    if wants("headline"):
        add("headline", e.get("headline"))
    if wants("sourcing_note"):
        # In-place edits of the sourcing note were outside every
        # post-fix scope (2026-12-02 retrospective).
        add("sourcing_note", e.get("sourcing_note"))
    if wants("summary"):
        add("summary", e.get("summary"))
    ia = e.get("immediate_action")
    if isinstance(ia, dict) and wants("immediate_action"):
        add("immediate_action", f"{ia.get('title') or ''}: {ia.get('action') or ''}")
    if wants("actions"):
        for i, a in enumerate(e.get("actions") or []):
            add(f"actions[{i}]", a)
    if wants("cves"):
        for c in e.get("cves") or []:
            if isinstance(c, dict):
                add(f"cves[{c.get('id')}]", json.dumps(
                    # `cvss_version` only where the row has one: a null key would give every
                    # older row a new claim id, and a settled claim is known by its id. The
                    # structured versions the same way, only where the row carries the key:
                    # one claim per row, never one per range (docs/adr/0043)
                    {k: c.get(k) for k in ("id", "cvss", "cvss_version", "status", "affected", "fixed", "auth", "vector",
                                           *cm.RANGE_ROW_KEYS)
                     if (k != "cvss_version" or c.get(k)) and (k not in cm.RANGE_ROW_KEYS or c.get(k) is not None)},
                    ensure_ascii=False))
    # The entry's ratings as one claim, so a fix to any of them changes a
    # claim id and a post-fix or fix-check pass re-reads it (a priority or
    # Admiralty fix used to publish unread: "nothing to re-read").
    if any(wants(k) for k in RATING_FIELDS):
        rating = {k: e.get(k) for k in RATING_FIELDS if e.get(k) not in (None, "", [], {})}
        if rating:
            add("rating", json.dumps(rating, ensure_ascii=False, sort_keys=True, default=str))
    return out


STATE_MOVE_RE = re.compile(r"\bexploit\w*|\bin the wild\b|\bKEV\b|\bpatch\w*|\bfix\w*|\bmitigat\w*|"
                           r"\bworkaround\w*|\bhotfix\w*", re.I)
RATING_FIELDS = ("priority", "classification", "org_triage", "verification", "techniques", "event_date")


def _base_keys(e: dict, base: str, root: Path = ROOT) -> set[tuple] | None:
    """Claim keys of entry `e` as it stood at git ref `base` — None when the
    file did not exist there. A key is (claim_id, urls): a clause whose text
    stayed but whose citation was re-pointed still counts as changed."""
    try:
        text = subprocess.run(["git", "show", f"{base}:{e['path']}"], cwd=root, capture_output=True,
                              text=True, check=True).stdout
        fm_text, body = cm.split_frontmatter(text)
        old = {**cm.ENTRY_DEFAULTS, **cm.parse_yaml_subset(fm_text), "id": e["id"]}
    except (subprocess.CalledProcessError, cm.YamlSubsetError, TypeError):
        return None
    main, sections = cm.split_update_sections(body)
    claims = _field_claims(old, None) + _prose_claims(e["id"], "body", main)
    for sec in sections:
        claims += _prose_claims(e["id"], f"section {sec.get('at')}", sec.get("body") or "")
    for rec in old.get("updates") or []:
        if isinstance(rec, dict):
            claims += _record_claim(e["id"], rec, sections)
    return {(c["claim_id"], tuple(c["urls"])) for c in claims}


def _record_claim(eid: str, rec: dict, sections: list[dict]) -> list[dict]:
    """The claim rows of a changelog record: its change line, the most read
    sentence of the feed (always a row), and its summary."""
    change = rec.get("change")
    line = " ".join(str(change.get("line") or "").split()) if isinstance(change, dict) else ""
    out = []
    if line:
        surface = f"record {rec.get('at')}"
        out.append({"claim_id": _cid(eid, surface, line), "entry": eid, "surface": surface,
                    "kind": "change-line", "text": line, "urls": []})
    return out + _summary_claim(eid, rec, sections)


def _summary_claim(eid: str, rec: dict, sections: list[dict]) -> list[dict]:
    """The claim row of a changelog record's summary, none when the summary is
    a sentence of the record's own section (`entry_record.py` takes it
    from there, and the section's sentences are claims already)."""
    t = re.sub(r"\s+", " ", str(rec.get("summary") or "")).strip()
    own = " ".join(entry_record.plain_prose(s.get("body") or "") for s in sections
                   if str(s.get("at")) == str(rec.get("at")))
    if not t or (own and t in own):
        return []
    surface = f"record {rec.get('at')}"
    return [{"claim_id": _cid(eid, surface, t), "entry": eid, "surface": surface,
             "kind": "record-summary", "text": t, "urls": []}]


def entry_claims(e: dict) -> list[dict]:
    """Every claim of one entry, whole: the frontmatter fields, the
    main analysis, every changelog section and every record summary. The
    quality audit's retrospective truth passes answer for these, except the
    settled ones (`sort_truth_claims`); the eight
    audits from 2026-10-18 built the same set with a script each copied from
    the last one's work directory."""
    main, sections = cm.split_update_sections(e.get("body") or "")
    claims = _field_claims(e, None) + _prose_claims(e["id"], "body", main)
    for sec in sections:
        claims += _prose_claims(e["id"], f"section {sec.get('at')}", sec.get("body") or "")
    for r in e.get("updates") or []:
        if isinstance(r, dict):
            claims += _record_claim(e["id"], r, sections)
    return claims


# --- what earlier passes already read ------------------------------
# The 2026-12-20 audit's truth passes read 309 claims that an earlier audit and
# another fire had read ok on the same page text (critical entries, ratings,
# cves[] rows, actions, labelled lines and what restates them left aside). Two
# were defects (0.6%, against 4.6% for the rest). A truth ledger leaves such a
# claim out and spends the reads on entries no claim-by-claim pass has seen.
RUN_ID_RE = re.compile(r"^\d{4}-\d\d-\d\dT\d{4}Z-[a-z]+$")
ALWAYS_READ = ("title", "headline", "summary", "immediate_action", "actions[", "rating", "cves[")
SETTLED_SAMPLE = 0.1    # share of the settled claims a truth pass reads anyway
_PAGE_MODES = ("extract", "pdf", "jina", "url")   # `html` differs on every fetch
_LEDGER_ID_RE = re.compile(r'^  - claim_id: "?([0-9a-f]{10})"?')
_LEDGER_URLS_RE = re.compile(r"^    urls: (\[.*\])\s*$")


def _ledger_urls(path: Path) -> dict[str, tuple[str, ...]]:
    """claim_id -> the pages the claim cited when a pass's ledger or scope was written."""
    out: dict[str, tuple[str, ...]] = {}
    cid = ""
    for line in path.read_text(encoding="utf-8").splitlines() if path.is_file() else []:
        m = _LEDGER_ID_RE.match(line)
        if m:
            cid = m.group(1)
            out[cid] = ()
        elif cid and (m := _LEDGER_URLS_RE.match(line)):
            try:
                out[cid] = tuple(json.loads(m.group(1)))
            except ValueError:
                pass
    return out


_ROW_ID_RE = re.compile(r"""["']?claim_id["']?\s*:\s*["']?([0-9a-f]{10})""")
_ROW_FIELD_RE = re.compile(r"""["']?\b(verdict|source_url|passage)["']?\s*:\s*"""
                           r"""("(?:[^"\\]|\\.)*"|'(?:[^']|\'\')*'|[>|]-?\s*\n.*|[^,}\n]+)""")


def _verdict_rows(path: Path) -> list[dict]:
    """A claims file's rows, flow or block mappings, by pattern: a YAML load of
    the files one truth ledger looks through took 50 seconds."""
    text = path.read_text(encoding="utf-8")
    hits = list(_ROW_ID_RE.finditer(text))
    rows = []
    for i, m in enumerate(hits):
        row = {"claim_id": m.group(1)}
        for key, value in _ROW_FIELD_RE.findall(text, m.end(), hits[i + 1].start() if i + 1 < len(hits) else len(text)):
            row.setdefault(key, value.strip().strip("\"'"))
        rows.append(row)
    return rows


def _run_readings(work: Path, ids: set[str] | None = None) -> dict[str, list[dict]]:
    """claim_id -> every reading one run's verifier and truth passes gave it, for
    the claims in `ids`. An `ok` row with a note, nothing or a page-wide passage
    in place of the sentence read (`row_hygiene`'s classes) is `weak`."""
    out: dict[str, list[dict]] = {}
    passes = [(p, p.with_name(p.name.replace(".claims.yaml", ".ledger.yaml")), "truth")
              for p in sorted(work.glob("truth-*.claims.yaml"))]
    passes += [(p, p.with_name(p.name.replace("verification.", "scope.").replace(".claims.yaml", ".yaml")), "loop")
               for p in sorted(work.glob("verification.iter*.claims.yaml"))]
    for rows_path, ledger_path, kind in passes:
        if ids is not None and ids.isdisjoint(re.findall(r"\b[0-9a-f]{10}\b", rows_path.read_text(encoding="utf-8"))):
            continue
        urls = _ledger_urls(ledger_path)
        rows = _verdict_rows(rows_path)
        said: dict[str, int] = {}
        for r in rows:
            p = " ".join(str(r.get("passage") or "").split())
            said[p] = said.get(p, 0) + 1
        for r in rows:
            cid = str(r.get("claim_id") or "").strip().strip("\"'")
            verdict = str(r.get("verdict") or "").strip()
            p = " ".join(str(r.get("passage") or "").split())
            if not cid or (ids is not None and cid not in ids):
                continue
            weak = verdict == "ok" and (not p or (p.startswith("(") and p.endswith(")")) or said[p] > REUSE_MAX)
            out.setdefault(cid, []).append({"kind": kind, "pass": rows_path.name.removesuffix(".claims.yaml"),
                                            "verdict": verdict, "url": str(r.get("source_url") or "").strip(),
                                            "urls": urls.get(cid), "weak": weak})
    return out


def readings(before: str = "", ids: set[str] | None = None,
             root: Path = ROOT) -> dict[str, list[tuple[str, list[dict]]]]:
    """claim_id -> [(run id, that run's readings)], newest run first, over every
    fire whose id sorts before `before`: the readings state/claim_readings.json
    keeps, and the claim rows still in work/, which win for their run."""
    got: dict[str, dict[str, list[dict]]] = {}
    for cid, rows in _saved(root)["claims"].items():
        if ids is None or cid in ids:
            got[cid] = {r[0]: [_unpack(r)] for r in rows if not before or r[0] < before}
    for work in sorted((root / "work").iterdir()) if (root / "work").is_dir() else []:
        if RUN_ID_RE.match(work.name) and (not before or work.name < before):
            for cid, rows in _run_readings(work, ids).items():
                got.setdefault(cid, {})[work.name] = rows
    return {cid: sorted(runs.items(), reverse=True) for cid, runs in got.items() if runs}


# --- the readings that outlive a fire's folder ----------------------
# A saved row is what `settled_reason` asks of a reading: [run, pass, pages], where
# pages is the list the claim cited then, or the one page (a text) an uncited claim
# was read on. A fourth item marks a reading whose ledger is gone. [run] alone is a
# run that did not read the claim ok: nothing older counts, so nothing older is kept.
def _pack(run: str, rows: list[dict], cited: list) -> list | None:
    """The saved row of one run's readings of a claim that cites `cited` today."""
    if any(r["verdict"] != "ok" for r in rows):
        return [run]
    rows = [r for r in rows if not r["weak"]]
    if not rows:
        return None
    r = rows[-1]
    return [run, r["pass"], r["url"], "no ledger"] if r["urls"] is None else \
        [run, r["pass"], cited and list(r["urls"]) or r["url"]]


def _unpack(row: list) -> dict:
    if len(row) == 1:
        return {"kind": "saved", "pass": "", "verdict": "not ok", "url": "", "urls": None, "weak": False}
    listed = isinstance(row[2], list)
    return {"kind": "truth" if row[1].startswith("truth-") else "loop", "pass": row[1], "verdict": "ok",
            "url": "" if listed else row[2], "weak": False,
            "urls": tuple(row[2]) if listed else None if len(row) > 3 else ()}


_SAVED: dict[tuple, dict] = {}      # one file version each, so that a prune check of 300 folders parses once
_CLAIMS: dict[tuple, dict[str, dict]] = {}


def _saved(root: Path) -> dict:
    """state/claim_readings.json, parsed once per version of the file."""
    path = root / work_state.READINGS
    key = (str(path), path.stat().st_mtime_ns if path.is_file() else 0)
    if key not in _SAVED:
        _SAVED.clear()
        _SAVED[key] = work_state.load(path, "claims", "pages")
    return _SAVED[key]


def _may_settle(root: Path) -> dict[str, dict]:
    """claim_id -> claim, for the claims of the store `settled_reason` can ever settle."""
    files = sorted((root / "entries").glob("*/*.md"))
    key = (root, len(files), max((p.stat().st_mtime_ns for p in files), default=0))
    if key not in _CLAIMS:
        _CLAIMS.clear()
        _CLAIMS[key] = _read_claims(files, root)
    return _CLAIMS[key]


def _read_claims(files: list[Path], root: Path) -> dict[str, dict]:
    out = {}
    for path in files:
        e = cm.load_entry(path, root)
        labelled = _labelled_texts(e)
        for c in entry_claims(e):
            if not (c["surface"].startswith(ALWAYS_READ) or c["kind"] in ("change-line", "derived", "detection-code")
                    or c["text"] in labelled or any(LIVING_RE.search(u) for u in c["urls"])):
                out[c["claim_id"]] = c
    return out


def fold_work(folders: list[Path], root: Path | None = None) -> tuple[dict, dict]:
    """(state/claim_readings.json, the same with these folders' readings). A claim
    whose text no entry has any more is left out. `pages` keeps the hashes of each
    cited page as each run cached it, which `same_page` compares."""
    root = root or ROOT
    old = _saved(root)
    claims = _may_settle(root)
    got: dict[str, dict[str, list]] = {cid: {r[0]: r for r in rows} for cid, rows in old["claims"].items() if cid in claims}
    for work in folders:
        for cid, rows in _run_readings(work, set(claims)).items():
            if row := _pack(work.name, rows, claims[cid]["urls"]):
                got.setdefault(cid, {})[work.name] = row
    new = {cid: work_state.cut_readings(list(runs.values())) for cid, runs in got.items()}
    live = {w.name: _page_rows(w.name, root) for w in folders}
    pages: dict[str, dict] = {}
    for cid, rows in new.items():
        read = [r for r in rows if len(r) > 1]
        cited = set(claims[cid]["urls"]) or {r[2] for r in read if isinstance(r[2], str)}
        for run, url in ((r[0], u) for r in read for u in cited):
            hashes = {m: [v.get("text_sha256") or None, v.get("sha256"), str(v.get("chars"))]
                      for m, v in live[run].get(url, {}).items() if m in _PAGE_MODES} if run in live \
                else (old["pages"].get(url) or {}).get(run)
            if hashes:
                pages.setdefault(url, {})[run] = hashes
    return old, {**old, "claims": new, "pages": pages}


def save_work(folders: list[Path], root: Path | None = None) -> bool:
    root = root or ROOT
    return work_state.write(root / work_state.READINGS, work_state.dump(fold_work(folders, root)[1]))


def _page_rows(run_id: str, root: Path = ROOT) -> dict[str, dict[str, dict]]:
    """url -> {mode: manifest row} of a run's cached bodies: the live cache of
    the fire that is still running, the bodies.tsv it committed, or what
    state/claim_readings.json keeps of a run whose folder has left work/."""
    tsv = root / "work" / run_id / "bodies.tsv"
    if root != ROOT or not (tsv.parent / "quote-bodies").is_dir():
        if not tsv.is_file():
            return {url: {m: dict(zip(("text_sha256", "sha256", "chars"), v)) for m, v in runs[run_id].items()}
                    for url, runs in _saved(root)["pages"].items() if run_id in runs}
        with tsv.open(encoding="utf-8") as fh:
            rows = list(csv.DictReader(fh, delimiter="\t"))
    else:
        import fetch_source  # noqa: PLC0415 (a 7,000-line module only this path needs)
        rows = fetch_source.cache_manifest(run_id)
    out: dict[str, dict[str, dict]] = {}
    for r in rows:
        out.setdefault(str(r.get("url") or ""), {})[str(r.get("mode") or "")] = r
    return out


def same_page(then: dict[str, dict] | None, now: dict[str, dict] | None) -> bool:
    """Whether two runs cached the same text of a page. The head of an extract
    carries the day it was fetched, so the whole-file hash differs between days
    on an unchanged page: `text_sha256` (without that line) decides where both
    rows have it, else an equal hash or an equal length."""
    for mode in _PAGE_MODES:
        a, b = (then or {}).get(mode), (now or {}).get(mode)
        if a and b:
            if a.get("text_sha256") and b.get("text_sha256"):
                return a["text_sha256"] == b["text_sha256"]
            return a.get("sha256") == b.get("sha256") or str(a.get("chars")) == str(b.get("chars"))
    return False


def _labelled_texts(e: dict) -> str:
    """The prose of an entry's labelled paragraphs (Exposure, Detection, Triage,
    Defender takeaway), cited clauses included: `kind` marks only their uncited ones."""
    paras = [p for p in re.split(r"\n\s*\n", e.get("body") or "") if _LABEL_RE.match(p.strip())]
    # A labelled line written as a list (the Detection part of every newer entry):
    # its items are the line, so they are read like it.
    wb = entry_record.wb
    lists = [wb.strip_code(text) for _, text in wb.labelled(cm.split_update_sections(e.get("body") or "")[0])
             if wb.LIST_ITEM_RE.search(text)]
    return "\n".join(_plain(p) for p in paras + lists)


def _same_citation(c: dict, reading: dict) -> bool:
    """Whether an earlier reading read the claim against the pages it names now.
    Ledgers before v4.159 listed a covered sentence without a page: such a
    reading counts when the page it was read on is the one that covers it."""
    if reading["urls"] == tuple(c["urls"]):
        return True
    return bool(c.get("covered")) and not reading["urls"] and reading["url"] in c["urls"]


def settled_reason(c: dict, entry: dict, seen: list[tuple[str, list[dict]]], pages, now) -> tuple[bool, str]:
    """(left out?, why) for one claim of a truth ledger. It is settled when an
    audit and another fire read it ok, every reading since the older of the two
    was ok, it cites the same pages, and each page is in this run's cache with
    the text one of them read. `pages(run)` and `now` map urls to manifest rows."""
    if entry.get("priority") == "critical":
        return False, "critical entry"
    if c["surface"].startswith(ALWAYS_READ) or c["kind"] == "change-line":
        return False, "always read"
    if c["kind"] in ("derived", "detection-code") or c["text"] in entry["_labelled"]:
        return False, "labelled line"
    ok_runs: list[tuple[str, dict]] = []   # newest first, up to the last reading that was not ok
    for run, rows in seen:
        if any(r["verdict"] != "ok" for r in rows):
            break
        rows = [r for r in rows if not r["weak"]]
        if rows:
            ok_runs.append((run, rows[-1]))
    if len(ok_runs) < 2 or not any(r.endswith("-audit") for r, _ in ok_runs):
        return False, "not read ok twice"
    last = ok_runs[0][1]
    if c["urls"] and not _same_citation(c, last):
        return False, "citation changed"
    cited = c["urls"] or [last["url"]]
    if c.get("fetch") != "cache" or any(LIVING_RE.search(u) or u not in now for u in cited):
        return False, "page not in cache or living"
    if not all(any(same_page(pages(run).get(u), now.get(u)) for run, _ in ok_runs) for u in cited):
        return False, "page changed"
    return True, " + ".join(f"{r} {x['pass']}" for r, x in ok_runs)


FIX_DAYS = 8   # a truth ledger marks the unread fixes of the fires of the audit's window


def unread_changes(e: dict, run: str, seen: dict[str, list[tuple[str, list[dict]]]],
                   root: Path = ROOT) -> list[dict] | None:
    """The claims of entry `e` that `run` changed and no pass of it or of a later
    fire read: the text it wrote after its last verifier pass. A re-pointed
    citation counts, since the claim was read against another page. None when
    the run's base commit is not in this clone or it kept no claim rows."""
    work = root / "work" / run
    base = (work / "base.sha").read_text(encoding="utf-8").strip() if (work / "base.sha").is_file() else ""
    if not base or not any(work.glob("verification.iter*.claims.yaml")) or subprocess.run(
            ["git", "cat-file", "-e", f"{base}^{{commit}}"], cwd=root, capture_output=True).returncode:
        return None
    old = _base_keys(e, base, root) or set()
    return [c for c in entry_claims(e) if (c["claim_id"], tuple(c["urls"])) not in old and not _read_since(c, run, seen)]


def _read_since(c: dict, run: str, seen: dict[str, list[tuple[str, list[dict]]]]) -> bool:
    """Whether a pass of `run` or of a later fire read the claim on the pages it cites now."""
    return any(r["urls"] is None or _same_citation(c, r)
               for at, rows in seen.get(c["claim_id"], []) if at >= run for r in rows)


def unread_by_fire(fires: list[tuple[str, list[str]]], root: Path = ROOT) -> dict[str, list[dict] | None]:
    """run id -> the unread changes on its entries. A fire whose folder has left
    work/, or whose base commit is not in this clone, has the claims that
    state/audit_results.json kept as unread, less what a pass has read
    or a later edit has replaced since. None: neither says it."""
    entries: dict[str, dict] = {}
    for _, eids in fires:
        for eid in eids:
            path = root / "entries" / f"{eid}.md"
            if eid not in entries and path.is_file():
                entries[eid] = cm.load_entry(path, root)
    seen = readings(ids={c["claim_id"] for e in entries.values() for c in entry_claims(e)}, root=root)
    saved = work_state.load(root / work_state.RESULTS, "unread")["unread"]
    out: dict[str, list[dict] | None] = {}
    for run, eids in fires:
        mine = [entries[eid] for eid in eids if eid in entries]
        got = [unread_changes(e, run, seen, root) for e in mine]
        if None not in got:
            out[run] = [c for cl in got for c in cl]
        elif run in saved:
            out[run] = [c for e in mine for c in entry_claims(e)
                        if c["claim_id"] in saved[run] and not _read_since(c, run, seen)]
        else:
            out[run] = None
    return out


def unread_fixes(fires: list[tuple[str, list[str]]], root: Path = ROOT) -> dict[str, list[dict] | None]:
    """`unread_by_fire` with each claim listed once, under the newest fire that made it."""
    got = unread_by_fire(fires, root)
    out: dict[str, list[dict] | None] = {}
    listed: set[str] = set()
    for run in sorted(got, reverse=True):
        out[run] = None if got[run] is None else [c for c in got[run] if c["claim_id"] not in listed]
        listed |= {c["claim_id"] for c in out[run] or []}
    return out


def sort_truth_claims(claims: list[dict], entries: dict[str, dict], run_id: str, batch: str,
                      root: Path = ROOT) -> tuple[list[dict], list[dict], dict[str, int]]:
    """(claims the truth pass reads, settled claims, why each other claim stayed).
    `why: unread-fix` marks text a fire of the window wrote after its last
    verifier pass, `why: settled-sample` the seeded tenth of the settled claims
    the pass reads anyway, which keeps their defect rate measured."""
    import datetime as _dt  # noqa: PLC0415
    import functools  # noqa: PLC0415
    import random  # noqa: PLC0415
    seen = readings(before=run_id, ids={c["claim_id"] for c in claims}, root=root)
    pages = functools.lru_cache(None)(lambda run: _page_rows(run, root))
    since = ""
    if RUN_ID_RE.match(run_id):
        since = (_dt.date.fromisoformat(run_id[:10]) - _dt.timedelta(days=FIX_DAYS)).isoformat()
    unread: set[str] = set()
    for e in entries.values():
        e["_labelled"] = _labelled_texts(e)
        runs = {str(e.get("run_id") or "")} | {str(r.get("run_id") or "") for r in e.get("updates") or []
                                               if isinstance(r, dict)}
        for run in runs:
            if since and since <= run < run_id:
                unread |= {c["claim_id"] for c in unread_changes(e, run, seen, root) or []}
    kept: dict[str, int] = {}
    settled = []
    for c in claims:
        left_out, why = settled_reason(c, entries[c["entry"]], seen.get(c["claim_id"], []), pages, pages(run_id))
        if c["claim_id"] in unread:
            c["why"], why = "unread-fix", "unread fix"
        elif left_out:
            c["read_by"] = why
            settled.append(c)
            continue
        kept[why] = kept.get(why, 0) + 1
    rng = random.Random(f"{run_id}:{batch}:settled")
    for c in rng.sample(settled, k=max(1, round(len(settled) * SETTLED_SAMPLE))) if settled else []:
        c["why"] = "settled-sample"
    return [c for c in claims if "read_by" not in c or c.get("why")], settled, kept


def settled_sample(work: Path) -> tuple[int, int]:
    """(settled claims one audit read as a sample, how many were defects)."""
    n = d = 0
    for ledger in sorted(work.glob("truth-*.ledger.yaml")):
        ids = _why_ids(ledger, "settled-sample")
        rows = ledger.with_name(ledger.name.replace(".ledger.", ".claims."))
        got = {r["claim_id"]: r.get("verdict") for r in _verdict_rows(rows)} if ids and rows.is_file() else {}
        n += len(ids & set(got))
        d += sum(1 for i in ids if got.get(i) not in (None, "ok", "unreadable"))
    return n, d


def settled_rate(root: Path = ROOT) -> str:
    """What the sampled settled claims turned out to be, per audit and in all:
    from state/audit_results.json, then from the folders still in work/."""
    lines, total, bad = [], 0, 0
    rows = {run: tuple(r["settled"]) for run, r in work_state.load(root / work_state.RESULTS, "audits")["audits"].items()
            if r.get("settled")}
    rows.update({w.name: got for w in (root / "work").glob("*-audit") if (got := settled_sample(w))[0]})
    for run, (n, d) in sorted(rows.items()):
        lines.append(f"  {run}: {n} read, {d} defect(s)")
        total, bad = total + n, bad + d
    return "\n".join([f"settled sample: {total} read, {bad} defect(s)"
                      + (f" ({100 * bad / total:.1f}%)" if total else "")] + lines)


def _why_ids(ledger: Path, why: str) -> set[str]:
    out, cid = set(), ""
    for line in ledger.read_text(encoding="utf-8").splitlines():
        if m := _LEDGER_ID_RE.match(line):
            cid = m.group(1)
        elif line == f"    why: {why}":
            out.add(cid)
    return out


def truth_ledger(run_id: str, batch: str, paths: list[str], work: Path, root: Path = ROOT) -> str:
    """Write work/<run-id>/truth-<batch>.ledger.yaml and return the summary line."""
    claims: list[dict] = []
    seen: set[str] = set()
    entries: dict[str, dict] = {}
    for p in paths:
        path = Path(p) if Path(p).is_absolute() else root / p
        if not path.is_file():
            raise SystemExit(f"claim_ledger: {p}: no such entry file")
        e = cm.load_entry(path, root)
        entries[e["id"]] = e
        for c in entry_claims(e):
            if c["claim_id"] not in seen:
                seen.add(c["claim_id"])
                c["tags"] = tags(c["text"])
                claims.append(c)
    # The intel verifier's scope machinery: each claim's read mode on
    # the bodies the audit's cited-page pre-pass cached, the mention lines of
    # an absence claim, and a `pages:` block that walks each page once with
    # its cached body's path. The 2026-12-06 truth passes had URLs only, read
    # entries and pages whole, and every one of the five ran to about 300K
    # tokens of context and compacted. The per-claim passages stay out: they
    # more than doubled a ledger (69K of 146K characters for two entries),
    # and a truth pass greps each page once for all its claims. They stay on
    # the claims for the pages block, which files an unlinked claim (title,
    # summary, cves[] row, rating, record summary) under the page its best
    # passage is on (`also:`): popped first, 39% of a batch sat under no page.
    claims, info = build_scope(claims, run_id=run_id, iteration=1, role="first", work=work, root=root)
    claims, settled, kept = sort_truth_claims(claims, entries, run_id, batch, root)
    by_kind: dict[str, int] = {}
    for c in claims:
        by_kind[c["kind"]] = by_kind.get(c["kind"], 0) + 1
    sampled = sum(1 for c in settled if c.get("why"))
    fixes = sum(1 for c in claims if c.get("why") == "unread-fix")
    settled_name = f"truth-{batch}.settled.yaml"
    (work / settled_name).write_text("\n".join(
        [f"# {len(settled)} settled claims of truth pass {batch}, {sampled} of them read anyway (sampled). read_by: "
         "the fires whose passes read the claim ok on the same page text, newest first", "claims:"]
        + ["  - " + json.dumps({"claim_id": c["claim_id"], "entry": c["entry"], "surface": c["surface"],
                                "sampled": bool(c.get("why")), "read_by": c["read_by"], "text": c["text"]},
                               ensure_ascii=False) for c in settled]) + "\n", encoding="utf-8")
    header = {"run_id": run_id, "batch": batch, "entries": len(paths), "claims": len(claims),
              "by_kind": json.dumps(by_kind, sort_keys=True),
              "cached_pages": f"{info['cached_pages']}/{info['cited_pages']}"}
    (work / f"truth-{batch}.ledger.yaml").write_text(
        _dump(claims, header, bodies=info["bodies"], reread=info["reread"], by_entry=True,
              print_passages=False), encoding="utf-8")
    return (f"truth ledger {batch}: {len(paths)} entries, {len(claims)} claims, "
            f"{info['cached_pages']}/{info['cited_pages']} cited pages cached "
            f"-> work/{run_id}/truth-{batch}.ledger.yaml\n"
            f"  settled: {len(settled)} read ok by an audit and another fire on the same text and page, "
            f"{len(settled) - sampled} left out, {sampled} sampled -> {settled_name}\n"
            f"  kept: " + ", ".join(f"{k} {n}" for k, n in sorted(kept.items(), key=lambda kv: -kv[1]))
            + (f"\n  {fixes} marked `why: unread-fix`: written after a fire's last verifier pass, read by nobody"
               if fixes else ""))


REUSE_MAX = 7   # one passage on more `ok` rows than this is a page note
NOTE_MAX = 3    # more `ok` rows than this with a note instead of a passage


def row_hygiene(rows: list[dict], surfaces: dict[str, str]) -> list[str]:
    """Problems with a pass's `ok` rows: a passage is the sentence the verifier
    read for that claim. The 2026-12-13 audit's truth passes TB and TE
    wrote their rows by script, and every claim they did not flag defaulted to
    `ok` with a word-overlap match, a page-level note repeated on up to 40 rows
    or a placeholder in parentheses: 240 of TB's 311 rows nobody checked one by
    one. No sharded verifier pass of December trips either bound."""
    by_passage: dict[str, list[str]] = {}
    notes: list[str] = []
    for r in rows:
        if not isinstance(r, dict) or str(r.get("verdict") or "").strip() != "ok":
            continue
        cid = str(r.get("claim_id") or "").strip().strip("\"'")
        if surfaces.get(cid, "") == "rating":
            continue
        p = " ".join(str(r.get("passage") or "").split())
        if not p or (p.startswith("(") and p.endswith(")")):
            notes.append(cid)
            continue
        by_passage.setdefault(p, []).append(cid)
    out = []
    for p, ids in by_passage.items():
        if len(ids) > REUSE_MAX:
            more = " ..." if len(ids) > 6 else ""
            out.append(f"one passage on {len(ids)} ok rows ({', '.join(ids[:6])}{more}): \"{p[:80]}\" "
                       "is a page note, not each claim's passage. Quote for each claim the sentence that "
                       "carries it")
    if len(notes) > NOTE_MAX:
        more = " ..." if len(notes) > 8 else ""
        out.append(f"{len(notes)} ok rows carry a note or nothing in place of a passage "
                   f"({', '.join(notes[:8])}{more}): quote the sentence you read for each claim, "
                   "or mark a claim you could not check unreadable")
    return out


def _rows_file(path: Path) -> list[dict]:
    """A claims file's verdict rows, block or flow mappings, quoted keys or not."""
    if not path.is_file():
        return []
    text = path.read_text(encoding="utf-8")
    doc = None
    try:
        doc = yaml.safe_load(text)
    except Exception:  # noqa: BLE001
        try:
            doc = cm.parse_yaml_subset(text)
        except Exception:  # noqa: BLE001
            doc = None
    if isinstance(doc, dict):
        doc = next((v for v in doc.values() if isinstance(v, list)), [])
    return [{str(k).strip("\"'"): v for k, v in r.items()} for r in doc or [] if isinstance(r, dict)]


def _ledger_surfaces(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8") if path.is_file() else ""
    return {m.group(1): m.group(2).strip().strip('"')
            for m in re.finditer(r"^  - claim_id: \"?([0-9a-f]{10})\"?\s*\n(?:    (?!surface:).*\n)*?"
                                 r"    surface: (.*)$", text, re.M)}


def truth_coverage(work: Path, batch: str) -> tuple[int, str]:
    """The truth pass's claim rows against its ledger: every claim answered,
    each `ok` row with its own passage."""
    ledger_path = work / f"truth-{batch}.ledger.yaml"
    ledger = _load_ids(ledger_path)
    if not ledger:
        return 2, f"truth coverage {batch}: no ledger at truth-{batch}.ledger.yaml"
    rows_path = work / f"truth-{batch}.claims.yaml"
    answered = _load_ids(rows_path)
    missing = sorted(ledger - answered)
    extra = sorted(answered - ledger)
    hygiene = row_hygiene(_rows_file(rows_path), _ledger_surfaces(ledger_path)) if answered else []
    lines = [f"truth coverage {batch}: {len(ledger & answered)}/{len(ledger)} claims answered; "
             f"{len(missing)} missing" + (f"; {len(extra)} rows name no ledger claim (a typo in the id?)"
                                          if extra else "")
             + (f"; {len(hygiene)} row problem(s)" if hygiene else "")]
    sample = _why_ids(ledger_path, "settled-sample")
    if sample and answered:
        verdicts = {r["claim_id"]: r.get("verdict") for r in _verdict_rows(rows_path)}
        lines.append(f"  settled sample: {len(sample & set(verdicts))}/{len(sample)} read, "
                     f"{sum(1 for i in sample if verdicts.get(i) not in (None, 'ok', 'unreadable'))} defect(s)")
    lines += [f"  missing {cid}" for cid in missing[:40]]
    lines += [f"  unknown {cid}" for cid in extra[:10]]
    lines += [f"  rows: {h}" for h in hygiene]
    return (0 if not missing and not extra and not hygiene else 1), "\n".join(lines)


def _registry_records(text: str) -> dict:
    doc = cm.parse_yaml_subset(text)
    return {ent["key"]: ent for ent in (doc.get("entities") or [])
            if isinstance(ent, dict) and ent.get("key")} if isinstance(doc, dict) else {}


def _flat(text) -> str:
    return re.sub(r"\s+", " ", str(text or "")).strip()


def registry_claims(fire: dict[str, list], base: str | None, root: Path = ROOT,
                    products: dict[str, list] | None = None) -> list[dict]:
    """The summary and every relation note of a registry record the fire added
    or changed since `base` (2026-12-16 retro R1: they are reader-facing text
    on the entity pages and sat in no ledger, so an unsupported clause in a new
    actor's summary surfaced only at iteration 5). Each claim is bound to the
    fire's entry the relation names as its source, else to the fire's entry
    that lists the record in `entities`. A record no entry of the fire names
    stays out. What a `product:` record says its product is belongs to the
    new entry that names the product in `affected_products[]` (its keys are in
    `fire`), else to an updated entry of the fire that names it (`products`:
    {entry: its `affected_products[]`}), so a summary the fire wrote for a
    product of an entry it only updated is read by a pass although the gate
    refuses it (`check_run.check_product_summaries`). A summary for a product
    that no entry of the fire names has no entry to belong to: the gate FAILs
    it before a verifier is spawned. It is not bound to an entry at random,
    because the registry is held against `base` as it stands today, and for an
    earlier run that would claim what later fires wrote."""
    path = root / "entities" / "registry.yaml"
    if not base or not fire or not path.is_file():
        return []
    try:
        now = _registry_records(path.read_text(encoding="utf-8"))
        old = _registry_records(subprocess.run(
            ["git", "show", f"{base}:entities/registry.yaml"], cwd=root, capture_output=True,
            text=True, check=True).stdout)
    except (subprocess.CalledProcessError, cm.YamlSubsetError, OSError):
        return []
    out: list[dict] = []
    aliases = None

    def add(eid: str, surface: str, text: str, urls: list | None = None):
        out.append({"claim_id": _cid(eid, surface, text), "entry": eid, "surface": surface,
                    "kind": "registry", "text": text, "urls": urls or []})

    for key, rec in now.items():
        was = old.get(key) or {}
        owner = next((eid for eid, keys in fire.items() if key in keys), None)
        summary = _flat(rec.get("summary"))
        if not owner and str(key).startswith("product:") and summary and summary != _flat(was.get("summary")):
            if aliases is None:
                aliases = _product_aliases(root)
            owner = next((eid for eid, raw in sorted((products or {}).items())
                          if key in cm.entry_product_keys({"affected_products": raw}, aliases)), None)
        if owner and summary and summary != _flat(was.get("summary")):
            # what a product is rests on the page its record names, which no entry cites
            page = _flat(rec.get("summary_source"))
            add(owner, f"registry {key}", summary, [page] if page.startswith(("http://", "https://")) else None)
        before = {(r.get("to"), r.get("type"), _flat(r.get("note")))
                  for r in was.get("relations") or [] if isinstance(r, dict)}
        for r in rec.get("relations") or []:
            note = _flat(r.get("note")) if isinstance(r, dict) else ""
            if not note or (r.get("to"), r.get("type"), note) in before:
                continue
            bound = str(r.get("source") or "") if str(r.get("source") or "") in fire else owner
            if bound:
                add(bound, f"registry {key} {r.get('type')} {r.get('to')}", note)
    return out


# A change line the threat model tool writes by itself states nothing about the world.
_TOOL_CHANGE_RE = re.compile(r"^(?:Created from the sources it cites\.|Now \w+ by its date\.|Answer: [^.]*\.|Revised [a-z_, ]+:)\s*")


def threat_records_of(run_id: str, root: Path = ROOT) -> list[dict]:
    """The threat model records this run created, changed or answered."""
    if not (root / "threat-model").is_dir():
        return []
    rows = lambda r: [x for k in ("answers", "changes") for x in r.get(k) or [] if isinstance(x, dict)]  # noqa: E731
    return [r for r in threat_records.load(root / "threat-model")[0]
            if str(r.get("created_by") or "") == run_id or any(str(x.get("by") or "") == run_id for x in rows(r))]


def _threat_name(rec: dict, root: Path) -> str:
    return rec["_path"].relative_to(root).with_suffix("").as_posix()


def _threat_fields(eid: str, rec: dict, gone: dict) -> list[dict]:
    """Every statement of an agent's record, against the pages and entries it
    cites. A forecast and an action follow from them, the rest is stated there."""
    evidence = [str(s["url"]) for s in rec.get("sources") or [] if isinstance(s, dict) and s.get("url")]
    evidence += [f"entries/{i}.md" for i in threat_records.standing(rec.get("evidence"), gone)]
    # the record's sources[] stand for the citations its text does not repeat
    out = [c if c["urls"] else {**c, "urls": evidence, "kind": "cited" if evidence else c["kind"]}
           for c in _prose_claims(eid, "body", rec.get("body") or "")]

    def add(surface: str, value, kind: str = "cited"):
        for text in _SENT_RE.split(_flat(value)) if surface != "matches" else [value]:
            if text.strip():
                out.append(_threat_claim(eid, surface, text, _LINK_RE.findall(text) or evidence, kind))

    add("title", rec.get("title"))
    if rec.get("starts") or rec.get("ends"):
        add("dates", f"{rec.get('starts')} to {rec.get('ends')}")
    for key in ("why", "impact", "motive", "actor_class"):
        add(key, rec.get(key))
    for key in ("hypotheses", "actions"):
        for i, item in enumerate(rec.get(key) or []):
            add(f"{key}[{i}]", item, "derived")
    matches = {k: rec[k] for k in ("actors", "vectors", "techniques", "product_classes", "regions", "tags", "services", "suppliers",
                                   "watch_terms") if rec.get(k)}
    if matches:
        add("matches", json.dumps(matches, ensure_ascii=False, sort_keys=True), "derived")
    return out


def _threat_claim(eid: str, surface: str, text: str, urls: list[str], kind: str) -> dict:
    t = _plain(text).strip()
    return {"claim_id": _cid(eid, surface, t), "entry": eid, "surface": surface, "kind": kind, "text": t, "urls": list(urls)}


def threat_claims(run_id: str, base: str | None, root: Path = ROOT) -> list[dict]:
    """Every statement this run wrote into the threat model, in the shape of an
    entry's claims: an agent's record it created or changed (what stood at
    `base` left out), its answers and its change lines. An operator's own text
    is no claim of a fire. An answer a later one replaced is not shown as fact
    and is out. What was searched and each lead's title stand on the page too:
    the one is a `search-log`, which may state no finding, the other is read
    against its page."""
    records = threat_records_of(run_id, root)
    if not records:
        return []
    out: list[dict] = []
    gone = threat_records.folded(cm.collect_entries(root / "entries", root))
    for rec in records:
        eid = _threat_name(rec, root)
        if rec["origin"] == "agent":
            mine, old = _threat_fields(eid, rec, gone), None
            if base:
                got = subprocess.run(["git", "show", f"{base}:{eid}.md"], cwd=root, capture_output=True, text=True, check=False)
                try:
                    old = threat_records.parse(got.stdout) if got.returncode == 0 else None
                except (cm.YamlSubsetError, ValueError, TypeError):
                    old = None
            was = {(c["claim_id"], tuple(c["urls"])) for c in _threat_fields(eid, old, gone)} if old else set()
            out += [c for c in mine if (c["claim_id"], tuple(c["urls"])) not in was]
        stands = threat_records.current_answer(rec)
        for i, a in enumerate(rec.get("answers") or []):
            if (a is not stands and a.get("outcome") != "nothing-found") or str(a.get("by") or "") != run_id:
                continue
            if _flat(a.get("searched")):
                out.append(_threat_claim(eid, f"answers[{i}].searched", _flat(a["searched"]), [], "search-log"))
            out += [_threat_claim(eid, f"answers[{i}].leads[{j}]", _flat(lead.get("title")), [str(lead.get("url"))], "cited")
                    for j, lead in enumerate(a.get("leads") or []) if isinstance(lead, dict) and _flat(lead.get("title"))]
            urls = [f"entries/{e}.md" for e in threat_records.standing(a.get("entries"), gone)]
            out += [_threat_claim(eid, f"answers[{i}].summary", s, urls, "cited")
                    for s in _SENT_RE.split(_flat(a.get("summary"))) if s.strip()]
        for i, c in enumerate(rec.get("changes") or []):
            text = _TOOL_CHANGE_RE.sub("", _flat(c.get("summary"))) if str(c.get("by") or "") == run_id else ""
            if text:
                named = [f"entries/{e}.md" for e in threat_records.standing(re.findall(r"\b\d{4}-\d{2}-\d{2}/[a-z0-9][a-z0-9-]*", threat_records.URL_RE.sub(" ", text)), gone)]
                urls = [u.rstrip(".,;)") for u in threat_records.URL_RE.findall(text)] + named
                out.append(_threat_claim(eid, f"changes[{i}]", text, list(dict.fromkeys(urls)), "record-summary"))
    return out


def _local(url: str, root: Path = ROOT) -> Path | None:
    """The entry file a threat model claim rests on, None for a page."""
    return root / url if url.startswith("entries/") and (root / url).is_file() else None


def _product_aliases(root: Path) -> dict:
    try:
        return cm.product_alias_index(cm.load_registry(root / "entities" / "registry.yaml"))
    except (OSError, cm.YamlSubsetError):
        return {}


def build(run_id: str, base: str | None = None, root: Path = ROOT) -> list[dict]:
    claims: list[dict] = []
    fire: dict[str, list] = {}
    named: dict[str, list] = {}   # what an updated entry names in `affected_products[]`, read only when needed
    aliases = None
    for e in cm.collect_entries(root / "entries", root):
        is_new = str(e.get("run_id") or "") == run_id
        recs = [r for r in (e.get("updates") or [])
                if isinstance(r, dict) and str(r.get("run_id") or "") == run_id]
        if not is_new and not recs:
            continue
        fire[e["id"]] = [str(k) for k in e.get("entities") or []]
        if is_new and e.get("affected_products"):
            # A product is no key of `entities`: it resolves from `affected_products[]`. The
            # summary a fire writes for a product of its new entry is a claim of that entry.
            aliases = _product_aliases(root) if aliases is None else aliases
            fire[e["id"]] += [k for k in cm.entry_product_keys(e, aliases) if k not in fire[e["id"]]]
        elif e.get("affected_products"):
            named[e["id"]] = list(e["affected_products"])
        main, sections = cm.split_update_sections(e.get("body") or "")
        if is_new:
            claims += _field_claims(e, None)
            claims += _prose_claims(e["id"], "body", main)
            for sec in sections:
                claims += _prose_claims(e["id"], f"section {sec.get('at')}", sec.get("body") or "")
            continue
        fields = {str(f) for r in recs for f in (r.get("fields") or [])}
        mine = _field_claims(e, fields)
        if not fields & set(RATING_FIELDS) and any(
                r.get("type") == "update" and not r.get("internal") for r in recs):
            # An update re-judges the priority even
            # when it leaves it alone, so the rating is in scope. A high entry on a
            # single-victim event four months old stayed high through an update
            # fire and drew F16 only from the fifth pass on, the first passes never
            # having been shown a rating the fire did not change.
            mine += _field_claims(e, {"priority"})
        if "cves" not in fields and e.get("cves"):
            # 2026-12-15 retro R2: an update section that moves the exploitation,
            # fix or mitigation state leaves cves[] rows the record did not name
            # (a `mitigation-only` status after every branch got a fix) in no
            # scope, so its rows are claims of the fire.
            upd = {str(r.get("at")) for r in recs if r.get("type") == "update" and not r.get("internal")}
            if any(STATE_MOVE_RE.search(sec.get("body") or "") for sec in sections
                   if str(sec.get("at")) in upd):
                mine += _field_claims(e, {"cves"})
        if "body" in fields:
            mine += _prose_claims(e["id"], "body", main)
        old = _base_keys(e, base, root) if base else None
        if old is not None:
            # Audit scope: only what this fire changed. The text the
            # entry already carried at the fire's base commit was the truth
            # passes' job, not the closing verifier loop's.
            mine = [c for c in mine if (c["claim_id"], tuple(c["urls"])) not in old]
        claims += mine
        own = {str(r.get("at")) for r in recs}
        for sec in sections:
            sec_claims = _prose_claims(e["id"], f"section {sec.get('at')}", sec.get("body") or "")
            if str(sec.get("at")) in own:
                claims += sec_claims
            elif old is not None:
                # An earlier section edited in place: its changed sentences
                # are this fire's claims, its untouched ones are not.
                claims += [c for c in sec_claims if (c["claim_id"], tuple(c["urls"])) not in old]
        for r in recs:
            claims += _record_claim(e["id"], r, sections)
    claims += registry_claims(fire, base, root, named)
    claims += threat_claims(run_id, base, root)
    seen = set()
    unique = []
    for c in claims:
        if c["claim_id"] in seen:
            continue
        seen.add(c["claim_id"])
        unique.append(c)
    return unique


# --- claim classes, cached passages, verifier scopes ----------------

_MONTHS = (r"(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|June?|July?|Aug(?:ust)?|"
           r"Sep(?:t(?:ember)?)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)")
TAG_RES = {
    "date": re.compile(rf"\b20\d\d-\d\d-\d\d\b|\b{_MONTHS}\.? \d{{1,2}}\b|\b\d{{1,2}} {_MONTHS}\b"
                       rf"|\bmid-{_MONTHS}\b|\b(?:early|late) {_MONTHS}\b", re.I),
    "version": re.compile(r"\b\d+\.\d+(?:\.\d+)+\b|\bversions? \d|\bv\d+\.\d+\b", re.I),
    "cvss": re.compile(r"\bCVSS\b|\bscore[sd]? \d", re.I),
    "count": re.compile(r"\b(?:two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|dozens?|"
                        r"hundreds?|thousands?|millions?)\b|\b\d[\d,]*\s+(?:CVEs?|flaws|"
                        r"vulnerabilit\w+|products|victims|organi[sz]ations|countries|hosts|"
                        r"devices|customers|users|records|versions|bugs|issues|domains|servers|"
                        r"packages|repositories|instances)\b", re.I),
    "scope": re.compile(r"\b(?:all|every|only|none|never|entire|worldwide|globally|mostly|solely|"
                        r"no (?:source|vendor|evidence|public|known|fix|patch))\b", re.I),
    "modality": re.compile(r"\b(?:could|may|might|reportedly|likely|possibly|suspected|alleged(?:ly)?|"
                           r"claims?|claimed|appears?|assess(?:es|ed)?|believes?|probably)\b", re.I),
    "exploitation": re.compile(r"\bexploit\w*|\bin the wild\b|\bKEV\b|\bproof[- ]of[- ]concept\b|"
                               r"\bPoC\b|\bzero-day\b|\b0-day\b", re.I),
    "attribution": re.compile(r"\battribut\w+|\blinked to\b|\boverlap\w*|\btied to\b|"
                              r"\bassociated with\b|\bstate-sponsored\b", re.I),
    "revision": re.compile(r"\brevis\w+|\bnow (?:lists|says|states|reads)\b|\bchange ?log\b|"
                           r"\badvisory (?:version|v)\s?\d", re.I),
    "fix": re.compile(r"\bfix\w*|\bpatch\w*|\breleased?\b|\bshipped\b|\bupgrade\w*", re.I),
}

# Living advisories: pages their publishers revise in place (version tables,
# fixed-release columns, change logs). Every real F4 of the 2026-12-02 fire
# that a post-fix pass would have missed sat on one (Cisco, Splunk, Tenable,
# HPE, Siemens), and the 2026-11-29 audit's Cacti FAQ was revised mid-run.
# The distributions' per-CVE status pages too. NFS2ROOT's "no fixed
# RHEL 9 kernel" stood three days after Red Hat shipped one, because the
# revision watch did not follow Red Hat's, Ubuntu's or Debian's CVE page.
LIVING_RE = re.compile(
    r"(?:/security/advisor|/advisor(?:y|ies)/|securityadvisor|/psirt|psirt\.|/security-bulletin|"
    r"/bulletin|/kb/|/support/|/csaf|/security/center/|/sa-\d|ghsa-|/security-center|"
    r"cert-portal\.siemens|/productcert|/vuldb|/svd-\d|/tenable\.com/(?:security|plugins)|"
    r"/hpesb|/docs/display/|/faq|/security/vulnerabilit|msrc\.microsoft\.com|/update-guide|"
    r"access\.redhat\.com/(?:security/cve/|hydra/rest/securitydata/cve/)|ubuntu\.com/security/cve-|"
    r"security-tracker\.debian\.org/tracker/|suse\.com/security/cve/|"
    r"security-hub\.ncsc\.admin\.ch/#/posts/)",
    re.I)

_PASSAGE_CHARS = 360
_CACHE_MODES = ("extract", "html", "url", "jina", "pdf")
_SHELL_BYTES = 1500
_TOKEN_RE = re.compile(r"CVE-\d{4}-\d{4,7}|\d+(?:\.\d+)+|\d{4}-\d\d-\d\d|[A-Za-z][A-Za-z0-9-]{3,}")
_STOP = {"that", "this", "with", "from", "which", "their", "there", "where", "when", "have",
         "been", "were", "they", "them", "than", "then", "into", "also", "only", "more", "most",
         "such", "these", "those", "would", "could", "about", "after", "before", "under", "over",
         "says", "said", "page", "advisory", "entry", "whether", "belong", "belongs", "below",
         "between", "because", "should", "within", "without", "neither", "either"}


def tags(text: str) -> list[str]:
    return [name for name, rx in TAG_RES.items() if rx.search(text or "")]


def _cache_file(url: str, run_id: str, root: Path = ROOT) -> str | None:
    """The repo-relative path of the run's cached body for `url`, the file a
    verifier greps (printed in the scope so no pass looks it up)."""
    if _local(url, root):
        return url
    key = hashlib.sha1(url.encode("utf-8")).hexdigest()[:16]
    base = root / "work" / run_id / "quote-bodies"
    sized = [(mode, path, path.stat().st_size) for mode in _CACHE_MODES
             if (path := base / f"{key}.{mode}.txt").is_file() and path.stat().st_size > 200]
    if not sized:
        return None
    # 2026-12-19 retro R2: a client-rendered page's extract is the app shell
    # (1206 bytes, the same for every Acronis notice) while the reader's copy
    # holds the text, and four verifier shards read the shell first. A small
    # extract beside a larger reader copy yields the first place to it.
    if sized[0][0] == "extract" and sized[0][2] < _SHELL_BYTES:
        reader = [t for t in sized if t[0] == "jina" and t[2] > 2 * sized[0][2]]
        if reader:
            sized = reader + [t for t in sized if t is not reader[0]]
    found = [str(path.relative_to(root)) for _, path, _ in sized]
    # The raw page beside the extract. A date table, a sidebar timeline
    # or a version table the extract dropped is only in the raw page: on
    # 2026-12-02 two passes read the extract alone and called a dated page undated.
    return found[0] + (f"  # also {', '.join(found[1:])}" if len(found) > 1 else "")


def _entry_pages(entry_id: str, root: Path = ROOT) -> list[str]:
    """Every page an entry cites, in order: its sources[], then its body links."""
    try:
        e = cm.load_entry(root / "entries" / f"{entry_id}.md", root)
    except Exception:  # noqa: BLE001 — a missing or unparsable entry has no pages to offer
        return []
    out: list[str] = []
    for s in e.get("sources") or []:
        u = s.get("url") if isinstance(s, dict) else None
        if isinstance(u, str) and u.startswith("http") and u not in out:
            out.append(u)
    for u in _LINK_RE.findall(e.get("body") or ""):
        if u not in out:
            out.append(u)
    return out


def _verify_began(work: Path) -> float | None:
    """When this fire's verification began (the earliest stamp of its
    first pass, `verify.iter1[.sK].started_at`), or None before it."""
    import datetime as _dt  # noqa: PLC0415
    stamps: list[float] = []
    for path in sorted(work.glob("verify.iter1.started_at")) + sorted(work.glob("verify.iter1.s*.started_at")):
        try:
            stamps.append(_dt.datetime.strptime(path.read_text(encoding="utf-8").strip(),
                                                "%Y-%m-%dT%H:%M:%SZ")
                          .replace(tzinfo=_dt.timezone.utc).timestamp())
        except (OSError, ValueError):
            stamps.append(path.stat().st_mtime)
    return min(stamps) if stamps else None


def reread_this_fire(url: str, run_id: str, since: float | None, root: Path = ROOT) -> bool:
    """A living page some pass of this fire already read again
    (`--fresh` overwrites its cached body, so the body is newer than the
    fire's first verifier pass). Later passes read that copy: on 2026-12-04
    a confirmation shard re-fetched advisories and found the cached copy
    identical. None (no pass has run yet) is never re-read."""
    if since is None:
        return False
    key = hashlib.sha1(url.encode("utf-8")).hexdigest()[:16]
    base = root / "work" / run_id / "quote-bodies"
    return any((path := base / f"{key}.{mode}.txt").is_file() and path.stat().st_mtime >= since
               for mode in _CACHE_MODES)


_META_KEEP = ("date:", "date_published:", "date_modified:", "date_printed:")
_READER_HEAD_RE = re.compile(r"\ATitle: [^\n]{0,400}\n(?:[^\n]*\n){0,8}?Markdown Content:\n")


def _strip_meta_head(text: str) -> str:
    """The cached body without its metadata head (title, url, hostname,
    description, fingerprint, image), keeping only the dates the page itself
    states and the dated lines of its visible text (`dates_in_text`). The head repeats the product name and the headline, so its window
    out-scored the sentence a claim rests on: the 2026-12-04 to 12-06 scopes
    pointed about one passage in thirty at a head, and the audit's verifiers
    re-derived those by hand."""
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4, 8000)
        if end > 0:
            # `dates_in_text` lists dated lines of the visible page that the
            # extract may drop (a status page's own entries): page text, kept
            kept, in_list = [], False
            for ln in text[4:end].splitlines():
                if ln.startswith((" ", "-")):
                    if in_list:
                        kept.append(ln)
                    continue
                in_list = ln.startswith("dates_in_text:")
                if in_list or ln.startswith(_META_KEEP):
                    kept.append(ln)
            return "\n".join(kept + [text[end + 5:]])
        return text
    m = _READER_HEAD_RE.match(text)
    if m:
        kept = [ln for ln in m.group(0).splitlines() if ln.startswith("Published Time:")]
        return "\n".join(kept + [text[m.end():]])
    return text


def _cache_text(url: str, run_id: str, root: Path = ROOT) -> str | None:
    """The run's cached body for `url` (tools/fetch_source.py --run cache):
    the extract first, then raw html (tags stripped), url, jina, pdf."""
    return next(_cache_texts(url, run_id, root), None)


def _cache_texts(url: str, run_id: str, root: Path = ROOT):
    """Every readable cached copy of `url`, in `_CACHE_MODES` order (an
    absence claim's mentions are counted in the raw page too)."""
    if _local(url, root):
        yield _local(url, root).read_text(encoding="utf-8", errors="replace")
        return
    key = hashlib.sha1(url.encode("utf-8")).hexdigest()[:16]
    base = root / "work" / run_id / "quote-bodies"
    for mode in _CACHE_MODES:
        path = base / f"{key}.{mode}.txt"
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        first, _, rest = text.partition("\n")
        text = rest if first.startswith("<!--") else text
        text = _strip_meta_head(text)
        if mode == "pdf":
            try:
                text = json.loads(text).get("text") or ""
            except ValueError:
                pass
        if mode == "html" or text.lstrip()[:15].lower().startswith(("<!doctype", "<html")):
            # An extract that fell back to the raw page is markup too. An
            # empty single-page-app shell strips to its title and the noscript
            # line, under the bound below, so the reader copy behind it is used
            # (the Acronis advisory's passages were the shell's meta tags on
            # every pass of the 2026-12-04 fire)
            text = re.sub(r"(?is)<(script|style|nav|footer|header|noscript)\b.*?</\1>", " ", text)
            text = re.sub(r"<[^>]+>", " ", text)
        text = re.sub(r"\s+", " ", text)
        if len(text) > 200:
            yield text


def scored_passages(claim_text: str, page: str, k: int = 1) -> list[tuple[float, str]]:
    """Up to k (score, window) pairs of the cached page that share the most
    distinctive tokens with the claim. A window scores each distinct claim
    token it holds once, weighted (numbers, versions, dates and CVE ids
    triple) and divided by the root of how often the page repeats it, so a
    list repeating a product and its versions loses to the sentence that
    carries the claim (the 2026-12-02 20:49Z verifiers found pointers
    on a code listing and on an unaffected-platform list)."""
    toks = {t.lower() for t in _TOKEN_RE.findall(claim_text) if t.lower() not in _STOP}
    if not toks or not page:
        return []
    low = page.lower()
    weight: dict[str, float] = {}
    where: dict[int, set[str]] = {}
    for t in toks:
        found, start = [], 0
        while len(found) < 40:
            i = low.find(t, start)
            if i < 0:
                break
            found.append(i // 120)
            start = i + len(t)
        if found:
            weight[t] = (3.0 if re.match(r"^(?:cve-|\d)", t) else 1.0) / len(found) ** 0.5
            for bucket in found:
                where.setdefault(bucket, set()).add(t)
    if not where:
        return []
    # a window of three buckets scores each distinct claim token it holds once:
    # a list that repeats the product and its versions adds nothing per repeat
    def window(b: int) -> float:
        return sum(weight[t] for t in where.get(b - 1, set()) | where[b] | where.get(b + 1, set()))
    scored = sorted(((window(b), b) for b in where), reverse=True)
    out, used = [], set()
    for score, b in scored:
        if len(out) >= k or score < 1.5:
            break
        if any(abs(b - u) < 3 for u in used):
            continue
        used.add(b)
        start = max(0, b * 120 - 120)
        frag = page[start:start + _PASSAGE_CHARS].strip()
        out.append((round(score, 2), ("…" if start else "") + frag + "…"))
    return out


_REVISION_RE = re.compile(
    r"\b(?:Added|Updated|Revised|Corrected|Correction|Update|Revision)\b[ *:,(]{0,3}"
    r"(?:on |in )?(?:\d{1,2}(?:st|nd|rd|th)? (?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*"
    r"(?: \d{4})?|(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* \d{1,2}(?:, \d{4})?"
    r"|\d{4}-\d\d-\d\d)")
_NOTE_CHARS = 300


def revision_notes(claim_text: str, page: str, skip: list[str] | None = None,
                   k: int = 1) -> list[str]:
    """Up to k dated revision notes of the page ("Added 27 November 2026: a
    file dated 19 November counts too") that share at least two distinctive
    tokens with the claim and sit outside the windows already chosen (R2 of the 2026-12-06
    retro: a living page widened a boundary in a dated
    note and in a sentence past the window's cut, the claim kept the old
    boundary, and every pass read the window it was pointed at)."""
    toks = {t.lower() for t in _TOKEN_RE.findall(claim_text) if t.lower() not in _STOP}
    marks = list(_REVISION_RE.finditer(page or ""))
    if not toks or not marks:
        return []
    low = page.lower()
    weight = {t: (3.0 if re.match(r"^(?:cve-|\d)", t) else 1.0) / max(1, low.count(t)) ** 0.5
              for t in toks if t in low}
    ranked = []
    for i, m in enumerate(marks):
        end = min(m.start() + _NOTE_CHARS, marks[i + 1].start() if i + 1 < len(marks) else len(page))
        cell = page.find(" | ", m.end() + 40, end)
        note = page[m.start():cell if cell > 0 else end].strip(" *|")
        if any(note[:60] in frag for frag in skip or []):
            continue
        # the note is scored with what it qualifies: the lead of its table row
        # or the sentences just before it (a note in a check table names the
        # file and the date of the row, not the claim's subject)
        lead = page[max(0, m.start() - 300):m.start()]
        row = lead.rfind(" | | ")
        nlow = (lead[row + 5:] if row >= 0 else lead).lower() + " " + note.lower()
        shared = [t for t in weight if t in nlow]
        score = sum(weight[t] for t in shared)
        if len(shared) >= 2 and score >= 1.0:
            # the note sharing the most of the claim's terms first: on the
            # 2026-12-06 page a note naming the claim's date alone outscored
            # the row of the claim's file, date, product and restart
            ranked.append((len(shared), score, note + ("…" if cell < 0 and end < len(page) else "")))
    ranked.sort(key=lambda x: (-x[0], -x[1]))
    return [f"revision note: {n}" for _, _, n in ranked[:k]]


# A claim about what a living page said at an
# earlier date or revision ("as of 2026-11-18", "revision 1.13", "first
# read") cannot be settled from the cached body, which holds the latest
# revision only. The audit re-attributed Tenable's 2026-11-18 status loosely
# and it became a second-round defect.
_REVISION_BOUND_RE = re.compile(
    r"\b(?:as of (?:\d{4}-\d\d-\d\d|\d{1,2} [A-Z][a-z]+(?: \d{4})?|[A-Z][a-z]+ \d{1,2})"
    r"|as (?:first |it )?read on|when first read|first read|earlier revision|at revision"
    r"|revision \d|version \d[\d.]* of|(?:its|the) (?:[\w-]+ )?update of)", re.IGNORECASE)


def revision_bound(claim_text: str, pages: list[str]) -> bool:
    """A claim naming an earlier state of a page that carries dated revision
    notes."""
    return bool(_REVISION_BOUND_RE.search(claim_text or "")) and any(
        _REVISION_RE.search(pg or "") for pg in pages)


# A claim that says what a page does NOT say (a limit clause). One
# pre-located passage cannot settle it, so verifiers read the page whole (155
# of 2,671 scoped claims from 2026-11-29 to 2026-12-07, and the 2026-12-07
# passes read Gambit's 59K-character post whole three times for two of them).
ABSENCE_RE = re.compile(
    r"\b(?:does|do|did) not (?:say|state|name|tie|link|mention|attribute|confirm|disclose|specify|"
    r"describe|identify|give|list|connect|report|publish|indicate|explain)\b"
    r"|\b(?:not|never) (?:stated|named|disclosed|specified|mentioned|attributed|confirmed)\b"
    r"|\bwithout (?:naming|saying|stating|attributing)\b|\bsays nothing\b|\bis silent\b"
    r"|\bnor\b[^.;]{0,60}\bsays?\b"
    # "the advisory prints no score", "lists no fixed build" (2026-12-10)
    r"|\b(?:prints|lists|names|gives|carries|states|publishes|mentions) no\b", re.I)
_NAME_RE = re.compile(r"\b[A-Z][A-Za-z0-9]*(?:[-.][A-Za-z0-9]+)*\b")
_NAME_SKIP = {"The", "This", "That", "These", "Those", "It", "Its", "Neither", "Nor", "No", "Not", "A", "An",
              "In", "On", "Of", "For", "And", "But", "Or", "As", "At", "By", "To", "With", "Which", "Who",
              "What", "Whether", "Where", "When", "There", "Their", "They", "He", "She", "We", "Our"}
_MONTH_NAMES = {"January", "February", "March", "April", "May", "June", "July", "August", "September",
                "October", "November", "December"}
MENTION_TERMS = 4      # names or words a claim's mention list covers
MENTION_SHOWN = 4      # mentions shown per term, the rest counted
MENTION_BUSY_SHOWN = 2  # shown for a term the page names more often than MENTION_SHOWN
MENTION_LINES = 6      # mention lines a claim keeps, the rarest terms first
MENTION_SIDE = 90      # characters either side of a mention


# YAML (1.1 and 1.2) refuses C1 controls, DEL, lone surrogates and U+FFFE/F
# unescaped, while json.dumps escapes only U+0000-U+001F: one binary cached
# body (a ZIP served under an article URL) made the 2026-12-13 audit's truth
# ledger unparseable. Escape them so every ledger line stays valid YAML.
_YAML_REFUSED = re.compile("[\x7f-\x84\x86-\x9f\ud800-\udfff\ufffe\uffff]")


def _yq(value) -> str:
    """A double-quoted YAML scalar for any string (JSON spelling, YAML-safe)."""
    return _YAML_REFUSED.sub(lambda m: "\\u%04x" % ord(m.group()), json.dumps(value, ensure_ascii=False))


def _binary(text: str) -> bool:
    """A cached copy that is a binary file decoded as text (ZIP, OLE, PDF
    stream): its "mentions" would be byte noise, never a passage."""
    head = text[:4096]
    if not head:
        return False
    noise = sum(1 for ch in head if ch == "\ufffd" or (ord(ch) < 32 and ch not in "\t\n\r"))
    return noise > len(head) * 0.05


def mention_terms(claim_text: str) -> list[str]:
    """The names an absence claim rests on: those after its first limit verb,
    then its others, or where it names none, its longest content words."""
    m = ABSENCE_RE.search(claim_text or "")
    if not m:
        return []
    after, before = claim_text[m.end():], claim_text[:m.start()]
    names: list[str] = []
    for part in (after, before):
        for w in _NAME_RE.findall(part):
            if w not in _NAME_SKIP and w not in _MONTH_NAMES and not w.isdigit() and w not in names:
                names.append(w)
    if len(names) < 2:
        words = sorted({w for w in re.findall(r"[a-z][a-z-]{5,}", after.lower()) if w not in _STOP},
                       key=lambda w: (-len(w), w))
        names += [w for w in words if w not in names][:MENTION_TERMS - len(names)]
    return names[:MENTION_TERMS]


def mentions(claim_text: str, url: str, copies: list[str]) -> list[str]:
    """Every mention of an absence claim's terms on the page's cached body, as
    `<url> :: <term> ×N: «…» | «…»`, with a line where the raw page holds more
    than the extract. The verifier settles "the page does not say X" from
    these lines and reads the page whole only where they are cut short."""
    copies = [c for c in copies if not _binary(c)]
    if not copies:
        return []
    out = []
    for term in mention_terms(claim_text):
        # a name matches whole, a plain word with its endings (retail, retailers)
        # and a name its digit suffix ("SAML ×0" on a page naming SAML2
        # read as an absence on the 2026-12-10 fire)
        rx = re.compile(r"(?<![A-Za-z0-9])" + re.escape(term)
                        + (r"\d*(?![A-Za-z0-9])" if term[:1].isupper() else r"[a-z]{0,3}(?![A-Za-z0-9])"), re.I)
        hits = list(rx.finditer(copies[0]))
        # a term the page names everywhere (the vendor on its own advisory) is
        # plainly there: two windows and the count say so (2026-12-17 retro R2:
        # mention lines were 43% of a 95K scope file)
        cap = MENTION_SHOWN if len(hits) <= MENTION_SHOWN else MENTION_BUSY_SHOWN
        shown = []
        for h in hits[:cap]:
            a, b = max(0, h.start() - MENTION_SIDE), min(len(copies[0]), h.end() + MENTION_SIDE)
            shown.append(("…" if a else "") + copies[0][a:b].strip() + ("…" if b < len(copies[0]) else ""))
        line = f"{url} :: {term} ×{len(hits)}" + (": «" + "» | «".join(shown) + "»" if shown else
                                                  ": not on the cached body")
        if len(hits) > cap:
            line += f" (+{len(hits) - cap} more: grep the page for them)"
        more = max((len(rx.findall(c)) for c in copies[1:]), default=0)
        if more > len(hits):
            line += f" · the raw page has {more}: grep `other` too"
        out.append(line)
    return out


def _mention_hits(line: str) -> int:
    m = re.search(r" ×(\d+)", line)
    return int(m.group(1)) if m else 0


_CVE_SURFACE_RE = re.compile(r"^cves\[(CVE-\d{4}-\d{4,7})\]$", re.IGNORECASE)
# the keys of a cves[] claim's JSON text: every advisory table header carries them
_CVE_KEYS = {"cvss", "status", "affected", "fixed", "auth", "vector", "null", "none", "true", "false"}
# the keys of the structured versions in that text: words of every page, so they find no window
_RANGE_KEYS_RE = re.compile(r'"(?:%s)":' % "|".join((*cm.RANGE_ROW_KEYS, *cm.RANGE_ITEM_KEYS)))


def cve_passages(cve_id: str, claim_text: str, pages: dict[str, str | None],
                 k: int = 2) -> list[str]:
    """Up to k windows across the entry's cached pages for a cves[] claim: the
    window holding the CVE id that shares most of the record's values (score,
    versions, status words) first, an earlier mention on an earlier page
    breaking ties, then the window holding the record's fixed version when
    the first lacks it, else the next window holding the id. Word overlap alone pointed 22 of 26
    such claims of the 2026-11-19 to 12-02 fires at a window without the id:
    the record's keys (cvss, affected, fixed) sit in every table header, and
    four verifier passes of the 2026-12-06 audit looked every row up by hand."""
    cid = cve_id.lower()
    # the tokenizer splits `cvss_version`, and "version" stands in every advisory
    toks = {t.lower() for t in _TOKEN_RE.findall(_RANGE_KEYS_RE.sub("", claim_text.replace('"cvss_version"', "")))
            if t.lower() not in _STOP and t.lower() not in _CVE_KEYS and t.lower() != cid}
    ranked = []
    for u, page in pages.items():
        low = (page or "").lower()
        start = hits = 0
        while hits < 20:
            i = low.find(cid, start)
            if i < 0:
                break
            hits += 1
            start = i + len(cid)
            a = max(0, i - 120)
            frag = page[a:a + _PASSAGE_CHARS]
            fl = frag.lower()
            score = 1.0 + sum(3.0 if re.match(r"^\d", t) else 1.0 for t in toks if t in fl)
            ranked.append((score, u, a, frag))
    ranked.sort(key=lambda x: -x[0])

    def fmt(u: str, a: int, frag: str) -> str:
        return f"{u} :: " + ("…" if a else "") + frag.strip() + "…"

    out: list[str] = []
    used: list[tuple[str, int]] = []
    if ranked:
        _, u0, a0, frag0 = ranked[0]
        out.append(fmt(u0, a0, frag0))
        used.append((u0, a0))
        # the fixed version mostly sits in the advisory's shared resolution or
        # affected-products table, away from the CVE's own paragraph (23 of 25
        # rows): point the second passage at it, on the first passage's page
        # where it is there too
        try:
            fixed = str(json.loads(claim_text).get("fixed") or "")
        except (ValueError, AttributeError):
            fixed = ""
        # The most specific token first, a build (4.8.4813.0) or a KB
        # id before a product version (".NET Framework 4.8"): the first dotted
        # number of the 2026-12-10 NemesIIS rows was the product's own, found
        # beside the CVE id, so no row got a fixed-build passage
        cands = (sorted(set(re.findall(r"\d+(?:\.\d+){2,}", fixed)), key=lambda v: (-v.count("."), -len(v)))
                 + re.findall(r"\bKB\d{6,8}\b", fixed, re.I) + re.findall(r"\d+\.\d+", fixed))
        ver = next((v for v in cands if v not in frag0
                    and any(v.lower() in (pg or "").lower() for pg in pages.values())), "")
        if ver and k > 1:
            best = None
            for u, page in pages.items():
                low = (page or "").lower()
                start = hits = 0
                while hits < 20:
                    i = low.find(ver.lower(), start)
                    if i < 0:
                        break
                    hits += 1
                    start = i + len(ver)
                    a = max(0, i - 120)
                    frag = page[a:a + _PASSAGE_CHARS]
                    fl = frag.lower()
                    score = (sum(3.0 if re.match(r"^\d", t) else 1.0 for t in toks if t in fl)
                             + (3.0 if cid in fl else 0.0) + (0.5 if u == u0 else 0.0))
                    if best is None or score > best[0]:
                        best = (score, u, a, frag)
            if best:
                out.append(fmt(best[1], best[2], best[3]))
                used.append((best[1], best[2]))
    for _, u, a, frag in ranked[1:]:
        if len(out) >= k:
            break
        if any(u == uu and abs(a - aa) < _PASSAGE_CHARS for uu, aa in used):
            continue
        used.append((u, a))
        out.append(fmt(u, a, frag))
    return out


def passages(claim_text: str, page: str, k: int = 1) -> list[str]:
    """The windows of `scored_passages`: a pointer for the verifier, never the
    boundary of what it reads."""
    return [text for _, text in scored_passages(claim_text, page, k)]


_VERSION_RE = re.compile(r"(?<![\w.])\d+(?:\.\d+){1,3}(?![\w.])")


_CVE_RE = re.compile(r"CVE-\d{4}-\d{4,7}", re.I)
_COUNT_RE = re.compile(r"(?<![\w.,'])\d{1,3}(?:[,'\u2019\u202f\u00a0 ]\d{3})+(?![\w.,']?\d)|(?<![\w.,'])\d{4,}(?![\w.,']?\d)")
_GROUP_SEP_RE = re.compile(r"(?<=\d)[,'\u2019\u2009\u202f\u00a0 .](?=\d{3}(?!\d))")
UNPLACED_SHOWN = 12


def _numbers(text: str) -> list[str]:
    """The versions and counts a clause states: what a re-pointed citation
    most often leaves on the wrong page. Years, CVE ids and dates are left out
    (a page writes a date in too many forms to compare)."""
    text = _CVE_RE.sub(" ", text or "")
    text = re.sub(r"\b\d{4}-\d\d-\d\d\b", " ", text)
    out = list(dict.fromkeys(_VERSION_RE.findall(text)))
    for n in _COUNT_RE.findall(text):
        digits = re.sub(r"\D", "", n)
        if len(digits) == 4 and 1990 <= int(digits) <= 2039:
            continue
        out.append(digits)
    return list(dict.fromkeys(out))


def unplaced_numbers(claims: list[dict], run_id: str, root: Path = ROOT) -> list[str]:
    """Cited clauses stating a version or count that none of their cited pages'
    cached copies holds (2026-12-19 retro R4: chained clauses re-pointed to a
    page that states only half of them gave 14, 5 and 2 truth findings on one
    entry). Advisory: a page may write the number another way."""
    out: list[str] = []
    for c in claims:
        if not c.get("urls") or not (c.get("kind") == "cited" or c.get("covered")):
            continue
        nums = _numbers(c.get("text") or "")
        if not nums:
            continue
        texts = [t for u in c["urls"] for t in _cache_texts(u, run_id, root)]
        if not texts:
            continue
        seen = " ".join(texts)
        flat = _GROUP_SEP_RE.sub("", seen)
        missing = [n for n in nums if n not in seen and not (n.isdigit() and n in flat)]
        if missing:
            hosts = ", ".join(dict.fromkeys(re.sub(r"^https?://(?:www\.)?([^/]+).*$", r"\1", u) for u in c["urls"]))
            out.append(f"{c.get('claim_id') or c.get('id')} {c['entry']} ({c['surface']}): {', '.join(missing)} not on {hosts}")
    return out


# words that say nothing about which passage a field restates
_SHEET_STOP = frozenset(
    "which where there their these those about after before would should could might other being under "
    "within without through using allows allow attacker attackers remote vulnerability vulnerabilities "
    "version versions affected update".split())
_RESTATING = ("title", "headline", "summary", "immediate_action")


def _stem(word: str) -> str:
    """A crude stem, enough to match "signed" with "signing" and "forged"
    with "forge" (the 2026-12-25 headline "forge Windows file traffic
    ... signing flaw" restated "could forge validly signed SMB requests")."""
    for suf in ("ing", "ed", "s"):
        if word.endswith(suf) and len(word) - len(suf) >= 4:
            word = word[:-len(suf)]
            break
    return word[:-1] if word.endswith("e") and len(word) > 4 else word


def _content_words(text: str) -> set[str]:
    return {_stem(w) for w in re.findall(r"[a-zà-ü]{5,}", text.lower()) if w not in _SHEET_STOP}


SHEET_PER_FIELD = 4      # passages a field is ranked for
SHEET_PER_ENTRY = 14     # passages an entry block shows
SHEET_CHARS = 320        # characters shown of one passage


def _sheet_fields(claims: list[dict]) -> dict[int, str]:
    """index of a claim -> the restating field it belongs to on the sheet. A
    labelled line's later sentences carry its label: the labelled lines close
    the body, so a label holds until the next one or the end of the body."""
    out: dict[int, str] = {}
    label = entry = None
    for i, c in enumerate(claims):
        s = str(c.get("surface") or "")
        if s != "body" or c.get("entry") != entry:
            label = None
        entry = c.get("entry")
        if c.get("kind") == "change-line":
            out[i] = "change line"
        elif s in _RESTATING or s.startswith(("actions[", "registry ")):
            out[i] = s
        elif s == "body":
            m = _LABEL_RE.match(str(c.get("text") or ""))
            label = m.group(1) if m else label
            if label:
                out[i] = label
    return out


def _skel(text: object) -> str:
    return re.sub(r"[^a-z0-9]+", "", str(text or "").lower())


def sheet_text(claims: list[dict], rows: dict[str, list[str]]) -> str:
    """The restating sheet: per entry, every field that restates its
    sources (title, headline, summary, immediate action, actions, labelled
    lines) over the source passages that come closest to them, for the
    composer to compare modality and scope before the first verifier pass.
    First-pass defects sit on these fields at 12 to 21% of claims, against 10%
    in the body, and the source's own words were mostly on disk already.

    `claims` carry the passages build_scope located. `rows` are the research
    agents' verbatim passages by source URL."""
    fields = _sheet_fields(claims)
    entries: dict[str, dict] = {}
    for i, c in enumerate(claims):
        e = entries.setdefault(str(c.get("entry")), {"fields": [], "pool": {}, "urls": set()})
        for raw in c.get("passages") or []:
            url, sep, text = str(raw).partition(" :: ")
            if sep:
                e["pool"].setdefault(" ".join(text.split()), url.strip())
                e["urls"].add(url.strip())
        e["urls"] |= set(c.get("urls") or [])
        if i in fields:
            e["fields"].append((fields[i], str(c.get("claim_id")), str(c.get("text"))))
    out = ["# Restating sheet: read each field against the source words under it. Carry the source's hedge "
           "(could, may, says), its bound (which versions, platforms, victims) and its owner."]
    for eid, e in entries.items():
        if not e["fields"]:
            continue
        for url in e["urls"]:
            for text in rows.get(url, []):
                e["pool"].setdefault(" ".join(text.split()), url)
        cand = [(text, url, _content_words(text) | set(_numbers(text))) for text, url in e["pool"].items()]
        df: dict[str, int] = {}
        for _, _, ws in cand:
            for w in ws:
                df[w] = df.get(w, 0) + 1
        picked: dict[str, float] = {}
        near: dict[str, list[str]] = {}
        for _, cid, text in e["fields"]:
            words = _content_words(text) | set(_numbers(text))
            ranked = sorted(((sum(1 / df[w] ** 0.5 for w in words & ws), t) for t, _, ws in cand), reverse=True)
            for score, t in [r for r in ranked if r[0] > 0][:SHEET_PER_FIELD]:
                picked[t] = max(picked.get(t, 0.0), score)
                near.setdefault(cid, []).append(t)
        shown = sorted(picked, key=lambda t: -picked[t])[:SHEET_PER_ENTRY]
        # one passage inside another is shown once
        shown = [t for t in shown if not any(t != o and _skel(t) in _skel(o) for o in shown)]
        num = {t: i for i, t in enumerate(shown, 1)}
        out += ["", f"## {eid}"]
        for name, cid, text in e["fields"]:
            refs = sorted(num[t] for t in near.get(cid, []) if t in num)
            out.append(f"- {name}: {text}" + (f"  [{', '.join(map(str, refs))}]" if refs else "  [no source passage found]"))
        for t in shown:
            host = re.sub(r"^https?://(?:www\.)?", "", e["pool"][t]).split("/")[0]
            out.append(f"  [{num[t]}] {host}: {_clip(t, SHEET_CHARS)}")
    return "\n".join(out) + "\n"


def sibling_lines(run_id: str, entries: list[dict], days: int = 14) -> list[str]:
    """Under each entry this run publishes, the other entries active in the
    last `days` that carry one of its product keys, with summary and actions
    (2026-12-27 audit). A new PaperCut entry of that day's fire left out the
    active-attack warning that a critical entry on the same product carried,
    and the first pass had to find it."""
    by_date = lambda e: str(e.get("updated_at") or e.get("discovered_at") or "")[:10]
    products = lambda e: {k for k in e.get("entities") or [] if str(k).startswith("product:")}
    new = [e for e in entries if str(e.get("run_id") or "") == run_id]
    floor = max((by_date(e) for e in new), default="")
    out: list[str] = []
    if not floor:
        return out
    floor = (date.fromisoformat(floor) - timedelta(days=days)).isoformat()
    for e in new:
        for o in sorted(entries, key=by_date, reverse=True):
            shared = products(e) & products(o)
            if o is e or not shared or by_date(o) < floor:
                continue
            out += [f"- {e['id']} shares {', '.join(sorted(shared))} with {o['id']} ({o.get('priority')}, active {by_date(o)})",
                    f"  summary: {' '.join(str(o.get('summary') or '').split())}"]
            out += [f"  action: {a}" for a in o.get("actions") or []]
    return ["", "## Same product, other entry: does yours leave out or contradict what this one tells the reader?"] + out if out else []


def research_rows(work: Path) -> dict[str, list[str]]:
    """source URL -> the research agents' verbatim passages and quotes."""
    out: dict[str, list[str]] = {}
    for path in sorted(work.glob("findings.*.yaml")):
        try:
            doc = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        except Exception:  # noqa: BLE001 (a broken file is the gate's job)
            continue
        for item in doc.get("items") or [] if isinstance(doc, dict) else []:
            if not isinstance(item, dict):
                continue
            for row in list(item.get("claims") or []) + list(item.get("evidence") or []):
                if isinstance(row, dict) and (row.get("passage") or row.get("quote")):
                    out.setdefault(str(row.get("source_url") or ""), []).append(
                        str(row.get("passage") or row.get("original") or row.get("quote")))
    return out


def raw_passages(claim_text: str, firsts: list[str], others: dict[str, list[str]]) -> list[str]:
    """`<url> :: (raw page) <window>` from a page's other cached copy when the
    claim names a version that none of its first copies holds. An
    extract drops the cells a merged table row spans: on the 2026-12-13 audit
    the Atlassian bulletin's fixed builds sat only in the raw HTML copy, and
    two verifier passes found no passage for them."""
    seen = " ".join(firsts)
    missing = [v for v in dict.fromkeys(_VERSION_RE.findall(claim_text)) if v not in seen]
    if not missing:
        return []
    for u, texts in others.items():
        for other in texts:
            hits = [v for v in missing if v in other]
            if not hits:
                continue
            got = [p for _, p in scored_passages(claim_text, other, 4) if any(v in p for v in hits)]
            if not got:
                a = max(0, other.find(hits[0]) - 120)
                got = [("…" if a else "") + other[a:a + _PASSAGE_CHARS].strip() + "…"]
            return [f"{u} :: (raw page) {got[0]}"]
    return []


CODE_CLASSES = {"F13": "attribution", "F14": "count", "F5": "uncited", "F18": "actions"}
CLASS_NAMES = tuple(TAG_RES) + ("uncited", "actions")


def _finding_records(text: str) -> list[str]:
    """The findings file's records as text blocks (one per top-level `- `)."""
    blocks, cur = [], []
    for line in text.splitlines():
        if line.startswith("- ") and cur:
            blocks.append("\n".join(cur))
            cur = []
        if line.strip():
            cur.append(line)
    if cur:
        blocks.append("\n".join(cur))
    return blocks


def _advisory(block: str, code: str) -> bool:
    """F11, `(low confidence)` and non-F4 `(pre-existing)` findings never make
    a verdict NEEDS_FIXES, so they never widen the next pass either."""
    m = re.search(r"^\s*summary:\s*[>|]?[-+]?\s*[\"']?\s*(.*)$", block, re.M)
    summary = m.group(1) if m else ""
    if m and not summary.strip():  # folded scalar: the text starts on the next line
        rest = block[m.end():].lstrip("\n")
        summary = rest.splitlines()[0].strip() if rest else ""
    summary = summary.lstrip("\"' ")
    return (code == "F11" or summary.startswith("(low confidence)")
            or (summary.startswith("(pre-existing)") and code != "F4"))


def _findings_file(path: Path) -> list[dict]:
    """A findings file's records as dicts, whether the verifier wrote block or
    flow (JSON-style) mappings (the 2026-12-10 iteration 2 shard s1
    wrote `- {"code": "F3", ...}`, the block-line regexes read no code, and its
    ten findings added no class to the next sweep). Falls back to the text
    blocks where the file does not parse."""
    text = path.read_text(encoding="utf-8")
    doc = None
    try:
        doc = cm.parse_yaml_subset(text)
    except Exception:  # noqa: BLE001
        try:
            doc = yaml.safe_load(text)
        except Exception:  # noqa: BLE001
            doc = None
    items = doc if isinstance(doc, list) else (doc or {}).get("findings") if isinstance(doc, dict) else None
    # the subset parser keeps a flow mapping's key quotes ('"code"')
    rows = [{str(k).strip("\"'"): v for k, v in f.items()} for f in items or [] if isinstance(f, dict)] \
        if isinstance(items, list) else []
    if rows:
        return rows
    out = []
    for block in _finding_records(text):
        m = re.search(r"[\"']?code[\"']?\s*:\s*[\"']?(F\d+)", block)
        if not m:
            continue
        cls = re.search(r"[\"']?\bclass[\"']?\s*:\s*[\"']?([a-z]+)", block)
        out.append({"code": m.group(1), "class": cls.group(1) if cls else "",
                    "_advisory": _advisory(block, m.group(1))})
    return out


def _advisory_finding(f: dict) -> bool:
    """`_advisory` on a parsed finding: F11, `(low confidence)` in its summary
    or quote, and a non-F4 `(pre-existing)` never widen the next pass."""
    if "_advisory" in f:
        return bool(f["_advisory"])
    code = str(f.get("code") or "")
    lead = " ".join(str(f.get(k) or "").lstrip("\"' ")[:40] for k in ("summary", "url_or_quote"))
    return (code == "F11" or "(low confidence)" in lead
            or ("(pre-existing)" in str(f.get("summary") or "")[:40] and code != "F4"))


def _previous_defect_classes(work: Path, upto: int, *, last_only: bool = False) -> list[str]:
    """Classes an earlier iteration of this run found defective, from two
    places: the finding codes that name a class (F13 attribution, F14 count,
    F5 uncited, F18 actions), and an explicit `class:` key the main agent
    adds to a finding when it remediates it (one of CLASS_NAMES). Classes
    only, never the findings: the next pass sweeps every claim of a class
    cold. Only findings that count. An advisory finding (F11,
    `(low confidence)`, non-F4 `(pre-existing)`) and a remediation line the
    main agent declined add no class: on 2026-12-02 they turned eight classes
    into a sweep of 73 of 81 claims.

    last_only (the post-fix sweep): the classes of iteration upto-1
    alone. That pass already read every claim of the earlier classes cold
    (its own sweep, or every claim on a first or confirmation pass), so a
    class it found clean is not swept again. Cumulative classes swept 101 of
    129 claims on the 2026-12-06 audit's third pass and 69 of 94 claims a
    confirmation pass had just read clean on the 2026-12-04 fire's fifth."""
    classes: set[str] = set()
    for n in range(upto - 1 if last_only else 1, upto):
        for path in sorted(work.glob(f"verification.iter{n}*.findings.yaml")):
            for f in _findings_file(path):
                code = str(f.get("code") or "").strip()
                if not code or _advisory_finding(f):
                    continue
                if code in CODE_CLASSES:
                    classes.add(CODE_CLASSES[code])
                # a verifier may tag a finding with its claim class (`class: version`)
                if str(f.get("class") or "").strip() in CLASS_NAMES:
                    classes.add(str(f["class"]).strip())
        rem = work / f"remediation.iter{n}.txt"
        if rem.is_file():
            # `<finding no> | applied|declined|partial | <class> | <text>`
            for line in rem.read_text(encoding="utf-8").splitlines():
                parts = [x.strip() for x in line.split("|")]
                if len(parts) >= 4 and parts[1] in ("applied", "partial") and parts[2] in CLASS_NAMES:
                    classes.add(parts[2])
    return sorted(classes)


def _ok_readings(work: Path, upto: int) -> dict[str, int]:
    """How many verifier passes of iterations 1 to upto-1 gave each claim an
    `ok` verdict row. A claim id hashes the claim's text, so the
    count follows an unchanged claim and a reworded one starts at zero."""
    key = re.compile(r"""["']?claim_id["']?\s*:\s*["']?([0-9a-f]{10})""")
    verdict = re.compile(r"""["']?verdict["']?\s*:\s*["']?([A-Za-z0-9-]+)""")
    seen: dict[str, int] = {}
    for n in range(1, upto):
        for path in [work / f"verification.iter{n}.claims.yaml"] + sorted(
                work.glob(f"verification.iter{n}.s*.claims.yaml")):
            if not path.is_file():
                continue
            text = path.read_text(encoding="utf-8")
            hits = list(key.finditer(text))
            for i, m in enumerate(hits):
                row = text[m.end(): hits[i + 1].start() if i + 1 < len(hits) else len(text)]
                v = verdict.search(row)
                if v and v.group(1).lower() == "ok":
                    seen[m.group(1)] = seen.get(m.group(1), 0) + 1
    return seen


def _in_class(c: dict, cls: str) -> bool:
    if cls == "uncited":
        return c.get("kind") == "uncited"
    if cls == "actions":
        return str(c.get("surface", "")).startswith(("actions[", "immediate_action"))
    return cls in (c.get("tags") or [])


def _snapshot_claims(path: Path) -> dict[str, dict]:
    """claim_id -> {entry, surface, text, urls} from a ledger snapshot file."""
    out: dict[str, dict] = {}
    if not path.is_file():
        return out
    cur = None
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"\s*- claim_id: \"?([0-9a-f]{10})\"?", line)
        if m:
            cur = {"claim_id": m.group(1)}
            out[cur["claim_id"]] = cur
            continue
        m = re.match(r"    (entry|surface|text|urls): (.*)$", line)
        if m and cur is not None:
            try:
                cur[m.group(1)] = json.loads(m.group(2))
            except ValueError:
                cur[m.group(1)] = m.group(2)
            if m.group(1) == "text":
                cur["tags"] = tags(cur["text"])
    return out


def build_scope(claims: list[dict], *, run_id: str, iteration: int, role: str,
                work: Path, sample: float = 0.25, classes: list[str] | None = None,
                root: Path = ROOT) -> tuple[list[dict], dict]:
    """The exact claim set a verifier pass answers for, with tags, a fetch
    mode and pre-located passages. first / confirmation: every claim.
    post-fix: changed claims, the other claims of every entry a changed
    claim sits in, every claim of a class the previous pass found defective,
    and a seeded random share of the rest, each but a restating field left
    out once two passes have read it ok (the sample and
    the sweeps alike). fix-check (after a rule-5
    early exit's remediation): the changed claims and the claims that restate
    them (the entry's title, headline, summary and immediate action) only,
    no class sweep. Every role reads the fire's
    cached bodies (the text the composer read) and fetches fresh only for a
    living advisory or a page nobody cached (a cold reader's
    independence is its own context, not a new download)."""
    import random  # noqa: PLC0415
    for c in claims:
        c["tags"] = tags(c["text"])
    prev = _snapshot_claims(work / f"claims.iter{iteration - 1}.yaml") if iteration > 1 else {}
    changed_ids = {c["claim_id"] for c in claims if prev and c["claim_id"] not in prev}
    unknown = sorted(set(classes or []) - set(CLASS_NAMES))
    if unknown:
        raise SystemExit(f"claim_ledger: unknown class(es) {unknown}; use {', '.join(CLASS_NAMES)}")
    # a post-fix pass sweeps what the previous pass found. The header of a
    # first or confirmation pass (every claim in scope anyway) lists every
    # class this fire found, for the strict reading
    defect_classes = [] if role == "fix-check" else sorted(
        set(classes or []) | set(_previous_defect_classes(
            work, iteration, last_only=role == "post-fix")))
    info = {"role": role, "changed": len(changed_ids), "defect_classes": defect_classes}
    if role in ("first", "confirmation") or iteration == 1:
        scope = list(claims)
        info["why"] = {"all": len(scope)}
    else:
        # A fix can break what restates it: the same section and the entry's
        # restating fields (title, headline, summary, immediate action).
        touched = {(c["entry"], c["surface"]) for c in claims if c["claim_id"] in changed_ids}
        touched_entries = {e for e, _ in touched}
        restating = ("title", "headline", "summary", "immediate_action")
        reason: dict[str, str] = {}
        oks = _ok_readings(work, iteration)
        settled = 0
        for c in claims:
            cid = c["claim_id"]
            if cid in changed_ids:
                reason[cid] = "changed"
                continue
            # a fix-check reads the fix and what restates it, not the whole
            # surface (a body is one surface: 15 of 19 claims of the 23:29Z fire)
            # a threat model claim restates the entries it rests on
            restates = c["entry"] in touched_entries and (
                c["surface"] in restating or c.get("kind") == "change-line") or any(
                u.startswith("entries/") and u[8:-3] in touched_entries for u in c["urls"])
            same_surface = (c["entry"], c["surface"]) in touched and role != "fix-check"
            swept = role != "fix-check" and any(_in_class(c, cls) for cls in defect_classes)
            if not (restates or same_surface or swept):
                continue
            if not restates and oks.get(cid, 0) >= 2:
                # An unchanged claim two passes of this fire read ok
                # leaves the surface and class sweeps as it left the sample. On the 2026-12-23
                # fire's passes 3 to 5 such reads
                # were 317 of the two sweeps' 443 and found two editorial
                # findings and no truth finding, while changed claims yielded
                # 12% throughout. A restating field of a touched entry stays.
                settled += 1
                continue
            reason[cid] = "remediated-entry" if (restates or same_surface) else "class-sweep"
        info["settled"] = settled
        rest = sorted(c["claim_id"] for c in claims if c["claim_id"] not in reason)
        # The sample is the net for claims no rule sent back to a
        # reader, so a claim two passes of this fire already read ok is out
        # of it. On the 2026-12-10 to 12-12 fires 273 such sample reads found
        # nothing counted (one advisory), against 1 counted finding in 62
        # reads of claims read ok once.
        pool = [cid for cid in rest if oks.get(cid, 0) < 2]
        info["sample_pool"] = (len(pool), len(rest) - len(pool))
        rest = pool
        rng = random.Random(f"{run_id}:{iteration}")
        share = 0 if role == "fix-check" else sample
        for cid in rng.sample(rest, k=round(len(rest) * share)) if rest else []:
            reason[cid] = "random-sample"
        scope = [dict(c, why=reason[c["claim_id"]]) for c in claims if c["claim_id"] in reason]
        why: dict[str, int] = {}
        for c in scope:
            why[c["why"]] = why.get(c["why"], 0) + 1
        info["why"] = why
    page_cache: dict[str, str | None] = {}
    fresh_pages: set[str] = set()
    # A living advisory is read again once per fire, by the first pass
    # that needs it. A later pass reads the copy that pass left in the cache.
    began = _verify_began(work) if iteration > 1 else None
    reread: dict[str, bool] = {}

    def living(u: str) -> bool:
        if u.startswith("entries/") or not LIVING_RE.search(u):
            return False
        if u not in reread:
            reread[u] = reread_this_fire(u, run_id, began, root)
        return not reread[u]

    # the pages each entry cites, for claims that carry no link of their own:
    # the scope's own citations first, then the rest of the entry's sources[]
    # and body links (an updated entry's scope holds only its changed
    # claims, so its record summaries and frontmatter rows found no passage
    # on the pages the entry already cited)
    entry_urls: dict[str, list[str]] = {}
    for c in claims:
        if c.get("kind") == "registry":
            continue  # the page a product summary rests on is no page of the entry
        for u in c["urls"]:
            if u not in entry_urls.setdefault(c["entry"], []):
                entry_urls[c["entry"]].append(u)
    for eid in {c["entry"] for c in scope if not c["urls"] or c.get("covered")}:
        for u in _entry_pages(eid, root):
            if u not in entry_urls.setdefault(eid, []):
                entry_urls[eid].append(u)
    alt_cache: dict[str, list[str]] = {}
    for c in scope:
        for u in c["urls"]:
            if u not in page_cache:
                page_cache[u] = _cache_text(u, run_id, root)
        # A claim a fix changed reads its page from the cache too
        # unless the page is a living advisory: the fix changed the entry, not
        # the page (the 20:49Z post-fix shards re-fetched static blogs read
        # minutes earlier).
        fresh = any(living(u) or not page_cache.get(u) for u in c["urls"])
        c["fetch"] = "fresh" if fresh else "cache"
        if fresh:
            fresh_pages.update(c["urls"])
        found, notes = [], []
        bound = revision_bound(c["text"], [page_cache[u] or "" for u in c["urls"][:2]])
        if bound:
            c["revision_bound"] = True
        shown = c["urls"][:2]
        if c["entry"].startswith("threat-model/") and len(c["urls"]) > 2:
            # a record rests on all its sources: show the two that come closest
            shown = [u for _, u in sorted(((max((s for s, _ in scored_passages(c["text"], page_cache[u] or "")), default=0), u)
                                           for u in c["urls"]), key=lambda x: -x[0])[:2]]
        for u in shown:
            got = passages(c["text"], page_cache[u] or "")
            found += [f"{u} :: {p}" for p in got]
            notes += [f"{u} :: {n}" for n in revision_notes(c["text"], page_cache[u] or "", got,
                                                            k=3 if bound else 1)]
        if not c["urls"] or c.get("covered"):
            # a summary, headline or record sentence restates the body: point
            # at the best window across the pages its entry cites. A
            # covered sentence keeps that window beside its citation's page: the
            # page that covers it may not be the one that supports it
            ranked = []
            for u in entry_urls.get(c["entry"], [])[:16]:
                if u not in page_cache:
                    page_cache[u] = _cache_text(u, run_id, root)
                ranked += [(sc, f"{u} :: {p}") for sc, p in scored_passages(c["text"], page_cache[u] or "")]
            best = [p for _, p in sorted(ranked, key=lambda x: -x[0])[:2]]
            found = list(dict.fromkeys(found[:1] + best))[:2]
        m = _CVE_SURFACE_RE.match(c["surface"])
        if m:
            # A cves[] row is pointed at the windows that hold its id
            pool = c["urls"] or entry_urls.get(c["entry"], [])[:16]
            for u in pool:
                if u not in page_cache:
                    page_cache[u] = _cache_text(u, run_id, root)
            got = cve_passages(m.group(1), c["text"], {u: page_cache[u] for u in pool})
            if got:
                found = got
            else:
                c["cve_uncached"] = True
        if _VERSION_RE.search(c["text"]):
            pool = (c["urls"][:2] or (pool if m else [])
                    or list(dict.fromkeys(str(p).split(" :: ", 1)[0] for p in found)))
            for u in pool:
                if u not in alt_cache:
                    alt_cache[u] = list(_cache_texts(u, run_id, root))[1:]
            found = raw_passages(c["text"], [page_cache.get(u) or "" for u in pool],
                                 {u: alt_cache[u] for u in pool if alt_cache[u]}) + found
        if found or notes:
            c["passages"] = found[:2] + notes[:3 if bound else 1]
        if ABSENCE_RE.search(c["text"]):
            # the claim's own first page; an uncited claim's every entry page
            # whose body names a term, the best passage page first (uncited limit clauses of the
            # 2026-12-10 fire got no mentions
            # where no passage scored, and verifiers read pages whole)
            wide = [] if c["urls"] and not c.get("covered") else (
                [str(p).split(" :: ", 1)[0] for p in found[:1]] + entry_urls.get(c["entry"], [])[:8])
            pool = list(dict.fromkeys(c["urls"][:1] + wide))
            got = []
            for u in pool:
                lines = mentions(c["text"], u, list(_cache_texts(u, run_id, root)))
                got += lines if u in c["urls"] else [ln for ln in lines if " ×0:" not in ln]
            if not got and pool and not c["urls"]:
                got = mentions(c["text"], pool[0], list(_cache_texts(pool[0], run_id, root)))
            if got:
                c["absence"] = True
                # the rarest terms carry the absence: a line with few hits (or
                # none) before one naming a term the page repeats
                c["mentions"] = sorted(got, key=_mention_hits)[:MENTION_LINES]
    # every living page the scope reaches, not only those `living` happened to
    # test: `any` stops at a claim's first fresh page, and a page reached only
    # through an uncited claim's passage is never tested
    for u in page_cache:
        if u not in reread and not u.startswith("entries/") and LIVING_RE.search(u):
            reread[u] = reread_this_fire(u, run_id, began, root)
    info["bodies"] = {u: f for u in sorted(page_cache) if page_cache[u]
                      and (f := _cache_file(u, run_id, root))}
    info["cached_pages"] = sum(1 for v in page_cache.values() if v)
    info["cited_pages"] = len(page_cache)
    info["fresh_pages"] = len(fresh_pages)
    info["reread"] = sorted(u for u, done in reread.items() if done)
    return scope, info


# Verifier cost grows with calls times the context each call re-reads,
# so one verifier over a whole fire costs about twice what two shards of half
# the fire cost together. The 2026-12-01 validation fire ran five unsharded
# passes of 68-77 claims at about 11 M cache reads each.
AUTO_SHARD_CLAIMS = 40   # about one shard per this many claims
# A cap of four put 50 to 71 claims in each shard of the 2026-12-10 to
# 12-12 fires (204 to 280 claims). First-pass shards of 40 claims or fewer
# (2026-12-02 to 12-13) missed 15 defects a later pass found against 91 they
# found themselves, about 14%. Shards over 45 claims missed 59 against 106,
# about 36%, and the misses became the seven- and eight-pass tails.
AUTO_SHARD_MAX = 8
AUTO_SHARD_MIN = 10      # no shard smaller than this: its fixed cost would exceed the saving


def verifier_claims_logged(work: Path, before: int) -> int:
    """The claims the verifier passes of iterations 1 to before-1 were spawned
    over: each spawned iteration's `in_scope` header. An iteration counts once
    a pass of it started (a `verify.iter<m>*.started_at` marker or a verdict
    file), so a scope written and never spawned costs nothing."""
    total = 0
    for m in range(1, before):
        if not (any(work.glob(f"verify.iter{m}.started_at")) or any(work.glob(f"verify.iter{m}.s*.started_at"))
                or any(work.glob(f"verification.iter{m}*.claims.yaml"))):
            continue
        files = sorted(work.glob(f"scope.iter{m}.s*.yaml")) or [work / f"scope.iter{m}.yaml"]
        if not files[0].is_file():
            continue
        hit = re.search(r"^# in_scope: (\d+)", files[0].read_text(encoding="utf-8")[:4000], re.M)
        total += int(hit.group(1)) if hit else 0
    return total


def budget_claims(n_scope: int, budget: int, used: int, role: str = "") -> tuple[bool, str]:
    """An audit's closing-loop budget in claim checks. It counts
    claims and not spawns: a verifier's cost follows the claims it reads, about
    0.045 USD a claim at audit scale whether a shard holds 64 or 207 (2026-12-13:
    64 claims 2.7 to 3.9 USD, 128 claims 4.5 to 5.6, 207 claims 9.3), so a cap on
    spawns saves nothing and only makes shards larger. Shards over 45 claims miss about 36% of
    the defects a later pass finds
    against 14% for shards of 40 or fewer. A pass starts while the
    loop has read fewer claims than the budget; the bound is the budget plus
    one pass. Returns (may start, note).

    A spent budget still admits one `fix-check` pass of at most one
    shard (AUTO_SHARD_CLAIMS claims). The 2026-12-13 audit ended at its budget
    with two date clauses fixed after its last pass, and no verifier read
    them. A fix-check never starts another pass (`cti-run.md` decision rule 5),
    so the bound becomes the budget plus one pass plus one small fix-check.
    A larger fix-check is trimmed to that shard (`trim_fix_check`)
    before this check, never refused whole."""
    if used >= budget:
        if role == "fix-check" and n_scope <= AUTO_SHARD_CLAIMS:
            return True, (f"claim budget spent ({used}/{budget}), a fix-check of {n_scope} claims "
                          "still re-reads the last fixes: the loop ends after it")
        return False, f"the claim budget is spent ({used}/{budget} claim checks logged)"
    note = f"claim budget {used}+{n_scope}/{budget}"
    if used + n_scope >= budget:
        note += ": this pass spends it, the loop ends after it unless it closes"
    return True, note


FIX_CHECK_TRUTH = {"F1", "F2", "F3", "F4", "F13", "F14", "F15"}  # run_record.TRUTH_CODES


def trim_fix_check(scope: list[dict], findings: list[dict],
                   limit: int = AUTO_SHARD_CLAIMS) -> tuple[list[dict], list[dict]]:
    """A fix-check under a spent budget reads at most `limit` claims.
    The 2026-12-20 audit's fix-check over its third pass's 33 fixes held 70
    claims (42 changed), the budget admits 40, and the ledger refused it
    whole, so no verifier read any of them. Kept first: changed claims on
    entries an applied truth finding remediated, then the other changed
    claims, then the restating claims of those entries, then the rest, each
    group in ledger order. Returns (kept, left unread)."""
    if len(scope) <= limit:
        return scope, []
    truth = {str(f.get("entry") or "") for f in findings
             if str(f.get("code") or "") in FIX_CHECK_TRUTH and not _advisory_finding(f)
             and str((f.get("_decision") or ("applied",))[0]).startswith("applied")}

    def rank(c: dict) -> int:
        changed = c.get("why") == "changed"
        return (0 if changed and c["entry"] in truth else 1 if changed
                else 2 if c["entry"] in truth else 3)

    order = sorted(range(len(scope)), key=lambda i: (rank(scope[i]), i))
    keep = set(order[:limit])
    return ([c for i, c in enumerate(scope) if i in keep],
            [c for i, c in enumerate(scope) if i not in keep])


def auto_shards(scope: list[dict]) -> int:
    """The shard count for `--shards auto`: one per about AUTO_SHARD_CLAIMS
    claims, never more than the scope has entries (an entry is never split)
    nor AUTO_SHARD_MAX, and fewer while the balanced split leaves a shard
    under AUTO_SHARD_MIN claims."""
    entries = len({c["entry"] for c in scope})
    k = min(entries, -(-len(scope) // AUTO_SHARD_CLAIMS), AUTO_SHARD_MAX)
    while k > 1 and min(len(p) for p in shard(scope, k)) < AUTO_SHARD_MIN:
        k -= 1
    return max(1, k)


def shard(scope: list[dict], k: int, offset: int = 0) -> list[list[dict]]:
    """Split by entry (an entry is never split), balanced by claim count;
    `offset` rotates the assignment so a confirmation pass gives each entry
    to a different shard than the pass before it."""
    by_entry: dict[str, list[dict]] = {}
    for c in scope:
        by_entry.setdefault(c["entry"], []).append(c)
    bins: list[list[dict]] = [[] for _ in range(k)]
    sizes = [0] * k
    for entry, cl in sorted(by_entry.items(), key=lambda kv: (-len(kv[1]), kv[0])):
        i = min(range(k), key=lambda j: (sizes[j], j))
        bins[i] += cl
        sizes[i] += len(cl)
    if offset:
        bins = bins[offset % k:] + bins[:offset % k]
    return bins


def _dump(claims: list[dict], header: dict, bodies: dict | None = None,
          reread: list[str] | set[str] | None = None, by_entry: bool = False,
          print_passages: bool = True) -> str:
    lines = [f"# {k}: {v}" for k, v in header.items()]
    lines.append("claims:")
    last = None
    # A scope file names an entry on its first claim only and prints a
    # passage once, then points at the claim that shows it (15% of its bytes)
    scope_file = bodies is not None and not by_entry
    shown: dict[str, str] = {}
    for c in claims:
        if by_entry and c["entry"] != last:
            # A truth ledger names each entry once, above its claims,
            # and leaves out `kind` (together a fifth of a 170K ledger)
            last = c["entry"]
            n = sum(1 for x in claims if x["entry"] == last)
            lines.append(f"  # entry: {last} ({n} claims)")
        # quoted (2026-12-13 audit retro R4): an id of digits only
        # loaded as an integer and broke the verifiers' id lookups
        lines.append(f"  - claim_id: \"{c['claim_id']}\"")
        if not by_entry and not (scope_file and c["entry"] == last):
            lines.append(f"    entry: {c['entry']}")
            last = c["entry"]
        lines.append(f"    surface: {_yq(c['surface'])}")
        if not by_entry:
            lines.append(f"    kind: {c['kind']}")
        lines.append(f"    text: {_yq(c['text'])}")
        if c["urls"]:
            lines.append("    urls: [" + ", ".join(json.dumps(u) for u in c["urls"]) + "]")
        if c.get("tags"):
            lines.append("    tags: [" + ", ".join(c["tags"]) + "]")
        if c.get("why"):
            lines.append(f"    why: {c['why']}")
        if c.get("fetch"):
            lines.append(f"    fetch: {c['fetch']}")
        if c.get("revision_bound"):
            lines.append("    revision_bound: true")
        if c.get("cve_uncached"):
            lines.append("    cve_uncached: true  # no cached page of this entry names the CVE")
        for i, p in enumerate((c.get("passages") or []) if print_passages else []):
            if i == 0:
                lines.append("    passages:")
            first = shown.setdefault(p, c["claim_id"]) if scope_file else c["claim_id"]
            if first != c["claim_id"]:
                p = f"{p.partition(' :: ')[0]} :: same passage as claim {first}"
            lines.append(f"      - {_yq(p)}")
        for i, p in enumerate(c.get("mentions") or []):
            if i == 0:
                lines.append("    mentions:  # absence claim: every mention of its terms on the cached body")
            lines.append(f"      - {_yq(p)}")
    if bodies is not None:
        lines += _pages_block(claims, bodies, set(reread or ()))
    return "\n".join(lines) + "\n"


_HEAD_DATE_RE = re.compile(r'^date_(published|modified|printed): "?([0-9-]{7,10})"?', re.M)
_UPDATED_LABEL_RE = re.compile(
    r"(?:last\s+)?(?:updated|revised|modified|aktualisiert|mis à jour|aggiornato)(?:\s+on)?\s*:?\s*"
    r"((?:20\d\d-\d\d-\d\d)|(?:[A-Z][a-z]{2,8}\.? \d{1,2},? 20\d\d)|(?:\d{1,2}\.? [A-Z][a-z]{2,8}\.? 20\d\d))", re.I)
_MSRC_REVISED_RE = re.compile(r"^Released (20\d\d-\d\d-\d\d) \([^)]*\), last revised (20\d\d-\d\d-\d\d)", re.M)


def page_dates(body_path: str, root: Path = ROOT) -> str:
    """The dates a cached page states about itself, for its pages row: the publication and
    modification dates of its metadata head,
    a printed "Updated" label from the first part of its text, and an MSRC
    record's release and revision days. A clause reporting a living page's
    revised figure names that update (2026-12-13 retro R3 and R4: three of
    five passes were paid for such clauses, and the dates sat only in the
    body head)."""
    try:
        with open(root / body_path, encoding="utf-8", errors="replace") as fh:
            head = fh.read(12000)
    except OSError:
        return ""
    found: dict[str, str] = {}
    for key, val in _HEAD_DATE_RE.findall(head[:4000]):
        found.setdefault(key, val)
    m = _MSRC_REVISED_RE.search(head)
    if m:
        found.setdefault("published", m.group(1))
        if m.group(2) != m.group(1):
            found.setdefault("modified", m.group(2))
    m = None if m else _UPDATED_LABEL_RE.search(head)
    parts = [f"{k} {found[k]}" for k in ("published", "printed", "modified") if k in found]
    if m:
        parts.append(f"prints \"{' '.join(m.group(0).split())[:60]}\"")
    return ", ".join(parts)


def _pages_block(claims: list[dict], bodies: dict, reread: set[str] | None = None) -> list[str]:
    """Every page the scope's claims rest on, once, in first-cited
    order, with its cached body, its read mode and the claims to check on it
    (`also`: uncited claims whose best passage is there). The 2026-12-02 20:49Z
    verifiers walked claim by claim and read the same page in two to six
    calls: one call per page, several pages per message, reads each once."""
    order: list[str] = []
    on: dict[str, list[str]] = {}
    also: dict[str, list[str]] = {}
    for c in claims:
        for u in c.get("urls") or []:
            if u not in on:
                order.append(u)
                on[u] = []
            on[u].append(c["claim_id"])
    for c in claims:
        if c.get("urls") or not c.get("passages"):
            continue
        u = str(c["passages"][0]).split(" :: ", 1)[0]
        if u not in on:
            order.append(u)
            on[u] = []
        also.setdefault(u, []).append(c["claim_id"])
    if not order:
        return []
    out = ["pages:  # walk page by page: one call per page greps the passages of all its claims "
           "(several pages in one message). body: the fire's cached text, other: the raw page or another "
           "reader's copy (a date, sidebar or version table the extract dropped is only there), fetch: "
           "fresh = read it again with --fresh, cache = read the body, dates: what the cached page states "
           "about itself (a clause reporting a revised figure names the update)"]
    for u in order:
        cached = bodies.get(u)
        body, _, rest = (cached or "").partition("  # also ")
        live = not u.startswith("entries/") and LIVING_RE.search(u) and u not in (reread or set())
        fields = [f"fetch: {'fresh' if live or not cached else 'cache'}",
                  f"body: {body.strip() or 'null'}"]
        if rest.strip():
            fields.append("other: [" + ", ".join(x.strip() for x in rest.split(",") if x.strip()) + "]")
        dates = page_dates(body.strip()) if cached else ""
        if dates:
            fields.append(f"dates: {json.dumps(dates, ensure_ascii=False)}")
        if on[u]:
            fields.append("claims: [" + ", ".join(on[u]) + "]")
        if also.get(u):
            fields.append("also: [" + ", ".join(also[u]) + "]")
        out.append(f"  {json.dumps(u)}: {{{', '.join(fields)}}}")
    return out


# --- the verifier brief --------------------------------------------

PAGE_CHECKS = ("quote-literal", "citation-cve", "citation-tokens", "field-tokens", "source-date")
ROLE_TEXT = {"first": "every claim in scope",
             "post-fix": "the changed claims, the remediated entries, the defect classes the previous pass found "
                         "and a seeded sample (the scope file's `why` says which)",
             "confirmation": "every claim in scope, read cold",
             "fix-check": "only the claims the early-exit fixes changed and the sentences that "
                          "restate them: is each fix right, and did it add nothing new"}


def run_entries(run_id: str, root: Path = ROOT) -> tuple[list[str], dict[str, list[dict]]]:
    """(new entry ids, {updated entry id: this run's records}) of a run."""
    new, updated = [], {}
    for e in cm.collect_entries(root / "entries", root):
        if str(e.get("run_id") or "") == run_id:
            new.append(e["id"])
            continue
        recs = [r for r in (e.get("updates") or [])
                if isinstance(r, dict) and str(r.get("run_id") or "") == run_id]
        if recs:
            updated[e["id"]] = recs
    return sorted(new), dict(sorted(updated.items()))


# --- the note lines a post-fix pass re-reads ----------------------
# Every post-fix pass used to re-read the whole run record's notes. On the
# 2026-12-12 fire the shard that owned them found two notes that restated a
# source wrongly at iteration 3, when every entry was clean, and two more at
# iteration 7: four of that fire's eight passes.

NOTE_LIST_MAX = 15


def record_note_lines(run_id: str, root: Path = ROOT) -> list[str] | None:
    """The run record's notes, one item per non-empty line with whitespace
    collapsed, headings and the generated facts line left out (`run_record.py
    fill` writes that line). None when the record does not exist yet."""
    path = root / "runs" / run_id[:10] / f"{run_id}.md"
    if not path.is_file():
        return None
    text = path.read_text(encoding="utf-8")
    m = re.match(r"\A---\n.*?\n---\n", text, re.S)
    out = []
    for line in (text[m.end():] if m else text).splitlines():
        line = " ".join(line.split())
        if line and not line.startswith("#") and not line.startswith("- Facts (generated)"):
            out.append(line)
    return out


def note_snapshot_path(work: Path, n: int) -> Path:
    return work / f"run-notes.iter{n}.json"


def save_note_snapshot(work: Path, n: int, lines: list[str] | None) -> None:
    if lines is not None:
        note_snapshot_path(work, n).write_text(json.dumps(lines, ensure_ascii=False, indent=0) + "\n",
                                               encoding="utf-8")


def changed_note_lines(work: Path, n: int, lines: list[str] | None) -> list[str] | None:
    """The note lines that are new or changed since iteration N-1 read them,
    or None when no snapshot of iteration N-1 exists (a file that is
    missing): the brief then hands over the whole notes as before."""
    prev = note_snapshot_path(work, n - 1)
    if lines is None or n < 2 or not prev.is_file():
        return None
    try:
        seen = set(json.loads(prev.read_text(encoding="utf-8")))
    except ValueError:
        return None
    return [ln for ln in lines if ln not in seen]


def gate_lines(work: Path) -> list[str]:
    """The page-check lines and the summary of the last gate run gate.log kept."""
    log = work / "gate.log"
    if not log.is_file():
        return []
    text = log.read_text(encoding="utf-8", errors="replace")
    head = text.rfind("\n=== check_run.py ")
    if head >= 0:  # every logged run opens with this header
        last = text[head + 1:].splitlines()
        label = last[0].strip().strip("=").strip()
    else:  # a log from before the header was written when stdout was the log itself
        start = text.rfind("check_run.py — scope:")
        if start < 0:
            return []
        last = text[start:].splitlines()
        label = "check_run.py, last run in gate.log"
    out = [label]
    pat = re.compile(r"^\s+(?:PASS|WARN|FAIL) (?:" + "|".join(PAGE_CHECKS) + r"):")
    # Every summary line of each check, not the last: quote-literal
    # prints a verified count and a list of quotes it could not read, and the
    # brief kept only one of them. The PASS summaries whole and up to
    # four of the per-item WARN or FAIL lines, which a check prints first
    checks: dict[str, list[str]] = {}
    for ln in last:
        if pat.match(ln):
            checks.setdefault(ln.split(":", 1)[0].split()[-1], []).append(ln.strip())
    for lines in checks.values():
        items = [ln for ln in lines if not ln.startswith("PASS")]
        out += [ln for ln in lines if ln.startswith("PASS")] + items[:4]
        if len(items) > 4:
            out.append(f"  ... and {len(items) - 4} more WARN or FAIL line(s) of this check in gate.log")
    out += [ln.strip() for ln in last if ln.startswith("summary:")][-1:]
    return out


def prior_findings(work: Path, n: int) -> list[dict]:
    """Iteration N's findings in the order `run_record.py verification ingest`
    numbers them (shard files sorted, else the single file), each with the
    decision its line in remediation.iterN.txt records."""
    files = sorted(work.glob(f"verification.iter{n}.s*.findings.yaml"))
    single = work / f"verification.iter{n}.findings.yaml"
    files = files or ([single] if single.is_file() else [])
    out: list[dict] = []
    for path in files:
        out += [f for f in _findings_file(path) if "_advisory" not in f]
    rem: dict[int, tuple[str, str]] = {}
    path = work / f"remediation.iter{n}.txt"
    if path.is_file():
        for line in path.read_text(encoding="utf-8").splitlines():
            parts = [x.strip() for x in line.split("|", 3)]
            if len(parts) >= 3 and parts[0].isdigit():
                rem[int(parts[0])] = (parts[1], parts[-1])
    for i, f in enumerate(out, 1):
        f["_n"] = i
        if i in rem:
            f["_decision"] = rem[i]
    return out


def _clip(text: object, limit: int) -> str:
    t = " ".join(str(text or "").split())
    return t if len(t) <= limit else t[:limit - 1].rstrip() + "…"


# A remediation line said `applied` and named a date the entry never got
# (2026-12-26, Rocket), and only the next verifier saw it. The ledger on both sides
# of a fix shows what each one did to the text.
_NOW_CHARS = 220
FIXES_SHOWN = 12        # unflagged fixes the main agent reads, a flagged one always prints
_MONTHS = ("January February March April May June July August September October November December").split()
# a full name, its three letters or "Sept", with a capital: "3 separate" and "3 may" are no dates
_MONTH_RE = "((?:" + "|".join(f"{w}|{w.upper()}" for m in _MONTHS for w in (m, m[:3])) + r"|Sept)\b)\.?"
# a claim row holds no citation label and no source date, so such a fix is not judged
_LABEL_FIX_RE = re.compile(r"label|\bcit(?:e[sd]?|ations?|ing)\b|sources?\[|\bsource date|re-?pointed|\blinks?\b", re.I)
# a date these logs name is one that went, or the name of a section or an entry
_DATE_GONE_RE = re.compile(r"\b(?:cut|drop\w*|remov\w*|delet\w*|restor\w*|gone|no longer|moot|supersed\w*|"
                           r"references?)\b", re.I)
_DATED_THING_RE = re.compile(r"\b20\d\d-\d\d-\d\d(?:T[\d:]+Z)?(?:\s+\w+){0,2}\s+(?:sections?|entry|entries|records?)\b",
                             re.I)


def _words(text: object) -> str:
    return " ".join(re.findall(r"\w+", _locator_text(text)))


def _named_days(text: str) -> set[frozenset[tuple[int, int]]]:
    """The days a text names, in any order a page writes them, each as the
    (month, day) pairs it can be read as: two for 05/06/2026, one for 22/12/2026."""
    def month(name: str) -> int:
        return next(i for i, m in enumerate(_MONTHS, 1) if m[:3].lower() == name[:3].lower())
    out = [{(int(m), int(d))} for m, d in re.findall(r"\b20\d\d-(\d\d)-(\d\d)", text)]
    out += [{(int(a), int(b)), (int(b), int(a))} for a, b in re.findall(r"\b(\d{1,2})/(\d{1,2})/20\d\d\b", text)]
    out += [{(month(m), int(d))} for d, m in re.findall(rf"\b(\d{{1,2}})(?:\.|st|nd|rd|th)?\s+{_MONTH_RE}", text)]
    out += [{(month(m), int(d))} for m, d in re.findall(rf"\b{_MONTH_RE}\s+(\d{{1,2}})\b(?!:)", text)]
    days = {frozenset((m, d) for m, d in readings if 1 <= m <= 12 and 1 <= d <= 31) for readings in out}
    return days - {frozenset()}


def _window(text: str, at: int, limit: int = _NOW_CHARS) -> str:
    """`limit` characters of a claim around position `at`, whole when it fits."""
    text = " ".join(text.split())
    if len(text) <= limit:
        return text
    start = max(0, min(at - limit // 4, len(text) - limit))
    if start:
        start = text.find(" ", start) + 1
    return ("…" if start else "") + _clip(text[start:], limit)


def _reads_like(old: dict, rows: list[dict], before: dict[str, dict]) -> dict | None:
    """The claim that took the old one's place: the most words in common, one on the
    same surface and one the round changed first."""
    want, best, top = set(_words(old["text"]).split()), None, 0.4
    for c in rows:
        have = set(_words(c["text"]).split())
        score = 2 * len(want & have) / max(1, len(want) + len(have))
        if score < 0.3:
            continue
        score += 0.1 * (c["surface"] == old.get("surface")) + 0.1 * (c["claim_id"] not in before)
        if score > top:
            best, top = c, score
    return best


def judge_fixes(findings: list[dict], before: dict[str, dict], claims: list[dict]) -> list[dict]:
    """Give each finding logged `applied` the text that stands now (`_now`) and
    a `_flag` ("" for none), from the ledger the finding was written on
    (`before`) and the ledger now (`claims`). Two signs that a fix was not made:
    the claim it was logged on reads word for word as before on the same pages,
    or the log names a date that no sentence of the entry carries. Both ask, neither
    proves: a fix may sit in another sentence. Words the finding quotes that
    stand in a changed sentence are no sign, most fixes add to a sentence."""
    for f in findings:
        decision, log = f.get("_decision") or ("", "")
        if decision != "applied":
            continue
        entry = str(f.get("entry") or f.get("item") or "").strip()
        rows = [c for c in claims if c["entry"] == entry]
        f["_flag"] = ""
        if not rows:
            f["_now"] = "(no claim row of this entry)"
            continue
        # the longest piece of a quote that leaves words out
        quote = max(re.split(r"\.\.\.|…", _quoted(f.get("url_or_quote"))), key=len)
        key = _words(quote)
        old = before.get(str(f.get("claim_id") or "").strip("\"'"))
        if not old and len(key) >= 20:
            old = next((c for c in before.values() if c.get("entry") == entry and key in _words(c["text"])), None)
        if not old:
            f["_now"] = "(no claim row held the quoted text: check the file)"
            continue
        same = next((c for c in rows if _words(c["text"]) == _words(old["text"])), None)
        now = same or _reads_like(old, rows, before)
        if not now:
            f["_now"] = "(the sentence no longer stands)"
        else:
            text, was = (" ".join(c["text"].split()) for c in (now, old))
            at = max(0, text.lower().find(" ".join(quote.split()).lower()[:40])) if same else \
                len(os.path.commonprefix([text, was]))
            f["_now"] = f'"{_window(text, at)}"'
        if _LABEL_FIX_RE.search(log):
            continue
        if same:
            if set(same["urls"]) == set(old.get("urls") or []):
                f["_flag"] = "CHECK: this claim is unchanged since the finding"
        elif not _DATE_GONE_RE.search(log):
            # a rating row carries dates of its own, so it counts only where the round changed it
            text = " ".join(c["text"] for c in rows if c["surface"] != "rating" or c["claim_id"] not in before)
            there = {day for readings in _named_days(text) for day in readings}
            missing = [sorted(day) for day in _named_days(_DATED_THING_RE.sub("", log)) if not day & there]
            if missing:
                f["_flag"] = "CHECK: the log names " + ", ".join(
                    " or ".join(f"{d} {_MONTHS[m - 1]}" for m, d in day) for day in sorted(missing)
                ) + ", no sentence of the entry does"
    return findings


def fix_lines(findings: list[dict]) -> list[str]:
    """What the main agent reads before it spawns the next pass: each fix it
    logged `applied` beside the text that stands now, the flagged ones first."""
    rows = sorted((f for f in findings if "_flag" in f), key=lambda f: not f["_flag"])
    return [f"{f['_n']}. {_clip(str(f.get('entry') or f.get('item') or '').rpartition('/')[2], 40)}: "
            f"{_clip(f['_decision'][1], 120)} | now: {f['_now']}" + (f" | {f['_flag']}" if f["_flag"] else "")
            for f in rows]


def fixes_text(findings: list[dict], n: int) -> str:
    """`fix_lines` as the ledger call of iteration N prints them: every flagged
    fix, then up to FIXES_SHOWN others. A long tool result is cut to a preview
    (the 2026-12-20 audit's 109 fixes made 32K characters)."""
    lines = fix_lines(findings)
    if not lines:
        return ""
    flagged = sum(bool(f.get("_flag")) for f in findings)
    shown = lines[:flagged + FIXES_SHOWN]
    ask = ": settle each one first, make the fix or see that it sits elsewhere" if flagged else ""
    more = f"\n  (+{len(lines) - len(shown)} more in deltas.iter{n}.txt)" if len(shown) < len(lines) else ""
    return (f"\nfixes logged applied in remediation.iter{n - 1}.txt beside the text that stands now "
            f"({len(lines)}, {flagged} marked CHECK{ask}):\n  " + "\n  ".join(shown) + more)


def save_deltas(work: Path, n: int, findings: list[dict]) -> None:
    """Every delta line of iteration N: the full list behind `fixes_text`, and
    how `write_briefs` knows its own lines from those edited by hand."""
    path = work / f"deltas.iter{n}.txt"
    if findings:
        path.write_text("\n".join(delta_lines(findings, None, set())) + "\n", encoding="utf-8")
    elif path.is_file():
        path.unlink()


def delta_lines(findings: list[dict], entries: set[str] | None, universe: set[str],
                owns_record: bool = True) -> list[str]:
    """A post-fix shard's deltas: the previous findings on its own entries,
    plus, for the shard that owns the run record (s1, or an unsharded pass),
    those on no entry of the scope, with the decision and, for a fix
    `judge_fixes` read, the text that stands now."""
    lines = []
    for f in findings:
        ent = str(f.get("entry") or f.get("item") or "").strip()
        if entries is not None and ent in universe and ent not in entries:
            continue
        if ent not in universe and not owns_record:
            continue
        dec = f.get("_decision")
        decision = (f"{dec[0]}: {_clip(dec[1], 240)}" if dec
                    else "no decision recorded, see the notes below")
        now = f" | now: {f['_now']}" + (f" | {f['_flag']}" if f["_flag"] else "") if "_flag" in f else ""
        lines.append(f"- {f['_n']}. {f.get('code', '?')} {ent or '(no entry)'}: "
                     f"{_clip(f.get('summary') or f.get('item'), 240)} | {decision}{now}")
    return lines


def brief_text(run_id: str, n: int, role: str, shard_tag: str, entries: set[str] | None,
               new: list[str], updated: dict[str, list[dict]], gate: list[str],
               deltas: list[str] | None = None, notes: str | None = None,
               note_changes: list[str] | None = None, records: list[str] | None = None) -> str:
    """The verifier brief cti-run.md Phase 5.7 § Spawn asks for, from disk.
    `notes` (`--notes-file`) fills `## Notes from the main agent`, so
    the main agent never reads the brief back to append them. `note_changes`: the run record's
    note lines changed since the previous pass,
    which are all a post-fix or fix-check pass re-reads of the notes."""
    name = f"verify.iter{n}{shard_tag}"
    date = run_id[:10]
    keep = (lambda i: True) if entries is None else (lambda i: i in entries)
    # An audit's closing loop also checks the audit report (quality-audit.md
    # § Phases 5.5 → 7), which the generated brief left out: the 2026-11-29 audit's
    # hand-written briefs named it, and its verifier found two count slips there.
    audit = run_id.endswith("-audit")
    report = f"docs/audits/{date}-quality-audit.md"
    lines = [f"# Brief {name}: cold-reader verification, iteration {n}, role {role}", "",
             "Written by `tools/claim_ledger.py`. The main agent adds the deltas of a "
             "post-fix pass and any note the gate cannot give, below.", "",
             f"- Run id: {run_id}",
             f"- Iteration: {n}, role: {role} ({ROLE_TEXT[role]}). Scope file: "
             f"work/{run_id}/scope.iter{n}{shard_tag}.yaml. Write verification.iter{n}{shard_tag}.claims.yaml, "
             f"verification.iter{n}{shard_tag}.findings.yaml and verification.iter{n}{shard_tag}.notes.yaml "
             f"under work/{run_id}/ and close with `python3 tools/verify_close.py {run_id} iter{n}{shard_tag}` "
             f"in the same call: it renders the report and prints the lines you return."]
    mine_new = [i for i in new if keep(i)]
    mine_upd = {i: r for i, r in updated.items() if keep(i)}
    if role == "fix-check":
        # A fix-check re-reads a few changed claims. The 2026-12-03
        # 03:56Z fix-check wrote and read whole review files (52K characters)
        # and ran the whole-run checks for 11 claims: 27 calls, more than the
        # first pass spent on 39.
        held = mine_new + list(mine_upd)
        if held or records:
            lines.append("- Entries holding a changed claim. Read no review file: the scope file carries each "
                         "changed claim with its passages and the deltas say what each fix did. Open an entry "
                         "only for the context a claim needs (the section a record summary must match, the "
                         "sentence around a changed clause), with `grep -n` or a ranged Read:")
            lines += [f"  - entries/{i}.md" for i in held] + [f"  - {i}.md" for i in records or []]
        lines.append(f"- Run record: runs/{date}/{run_id}.md is yours only where a fix moved a fact its notes "
                     "state (a code, count, version or field a remediated finding changed). No whole-run "
                     "checks (19, 20) in a fix-check.")
        lines += _note_change_lines(note_changes, n)
        if audit:
            lines.append(f"- Audit report: {report} is yours only where a fix moved a fact it states.")
        mine_new, mine_upd = [], {}
    if mine_new:
        lines.append("- New entries:")
        lines += [f"  - entries/{i}.md" for i in mine_new]
    if mine_upd:
        lines.append("- Updated entries (check this fire's section and every field its record names, and that "
                     "the record summary states what the section states). One call writes every review: "
                     f"`python3 tools/entry_record.py review <id> --run-id {run_id} --diff --out "
                     f"work/{run_id}/verify.iter{n}{shard_tag}.review.<k>.md` per entry, then Read each file "
                     "whole, once (current state, folded history and this fire's word diff):")
        for i, recs in mine_upd.items():
            desc = "; ".join(f"{r.get('type')}" + (" internal" if r.get("internal") else "")
                             + (f", fields {', '.join(str(f) for f in r.get('fields') or [])}"
                                if r.get("fields") else "") for r in recs)
            lines.append(f"  - entries/{i}.md ({desc})")
    if records and role != "fix-check":
        lines.append("- Threat model records this fire wrote (check only the scope's claims, each against the page or the "
                     "entry file its `urls` name. An operator's own text is context, never a finding):")
        lines += [f"  - {i}.md" for i in records]
    if role == "fix-check":
        pass
    elif role == "post-fix" and shard_tag in ("", ".s1") and note_changes is not None:
        # The first and confirmation passes read the notes whole and run
        # the whole-run checks. A post-fix pass reads what the fixes changed.
        lines.append(f"- Run record: runs/{date}/{run_id}.md is yours only for the deltas on it and the "
                     f"note lines changed since iteration {n - 1}, listed below. No whole-run checks "
                     "(19, 20) in a post-fix pass: the first and confirmation passes run them.")
        lines += _note_change_lines(note_changes, n)
        if audit:
            lines.append(f"- Audit report: {report} (yours: every checkable claim it makes about entries, "
                         "records, findings files and state holds on disk, its counts match the generated "
                         "facts line, check 19)")
    elif shard_tag in ("", ".s1"):
        lines.append(f"- Run record: runs/{date}/{run_id}.md (yours: the truth of its notes and the whole-run "
                     "checks 19 and 20)")
        if audit:
            lines.append(f"- Audit report: {report} (yours: every checkable claim it makes about entries, "
                         "records, findings files and state holds on disk, its counts match the generated "
                         "facts line, check 19)")
    else:
        lines.append(f"- Run record: runs/{date}/{run_id}.md belongs to shard s1 (its notes and the whole-run "
                     "checks 19 and 20). Open it only for a fact one of your claims rests on.")
        if audit:
            lines.append(f"- Audit report: {report} belongs to shard s1. Open it only for a fact one of your "
                         "claims rests on.")
    if gate:
        lines.append(f"- Gate result ({gate[0]}):")
        lines += [f"  - {g}" for g in gate[1:]]
    else:
        lines.append("- Gate result: no logged gate run (the main agent states it)")
    lines.append(f"- Dedup context: `python3 tools/coverage_lookup.py check {run_id} <CVE|name|URL>`.")
    if role in ("post-fix", "fix-check"):
        lines.append(f"- Previous findings and the remediation applied: "
                     f"work/{run_id}/verification.iter{n - 1}*.findings.yaml and "
                     f"work/{run_id}/remediation.iter{n - 1}.txt (check each fix first).")
        lines += ["", "## Deltas", ""]
        if deltas:
            lines += [f"Iteration {n - 1} findings on this brief's entries, numbered as in "
                      f"remediation.iter{n - 1}.txt, each with the decision recorded there. "
                      "`now:` is the text that stands. CHECK marks a fix that may not have been made. "
                      "Check every applied fix against its cited passage before you walk the scope.", ""]
            lines += deltas
        else:
            lines.append(f"No iteration {n - 1} finding falls on this brief's entries: walk the scope.")
    lines += ["", "## Notes from the main agent", "", (notes or "").strip() or "None."]
    return "\n".join(lines) + "\n"


def _note_change_lines(note_changes: list[str] | None, n: int) -> list[str]:
    if note_changes is None:
        return []
    if not note_changes:
        return [f"  - No note line changed since iteration {n - 1}."]
    out = [f"  - {_clip(ln, 300)}" for ln in note_changes[:NOTE_LIST_MAX]]
    if len(note_changes) > NOTE_LIST_MAX:
        out.append(f"  - and {len(note_changes) - NOTE_LIST_MAX} more changed lines: read the notes whole")
    return out


def write_briefs(run_id: str, n: int, role: str, work: Path, parts: list[list[dict]] | None,
                 root: Path = ROOT, notes: str | None = None,
                 scope_entries: set[str] | None = None, claims: list[dict] | None = None) -> list[str]:
    """Write spawn.verify.iterN[.sK].md for each shard unless the main agent
    already did: a brief that exists keeps its text and gets the delta lines
    the tool wrote written anew (a flagged fix made after the first ledger), a
    line edited by hand stays (`save_deltas` holds the tool's). `scope_entries`
    narrows an unsharded brief to the entries its scope holds (a fix-check).
    `claims`, the ledger now, puts the current text beside each applied fix."""
    new, updated = run_entries(run_id, root)
    gate = gate_lines(work)
    out = []
    targets = [("", scope_entries)] if parts is None else [
        (f".s{i}", {c["entry"] for c in part}) for i, part in enumerate(parts, 1)]

    def records(tag: str) -> list[str]:
        """The threat model records whose claims this pass's scope holds. One a
        fire only swept has none."""
        scope = work / f"scope.iter{n}{tag}.yaml"
        text = scope.read_text(encoding="utf-8") if scope.is_file() else ""
        return sorted(set(re.findall(r"^    entry: (threat-model/\S+)$", text, re.M)))
    prior = prior_findings(work, n - 1) if role in ("post-fix", "fix-check") and n > 1 else []
    if claims is not None:
        judge_fixes(prior, _snapshot_claims(work / f"claims.iter{n - 1}.yaml"), claims)
    universe = set(new) | set(updated) | {e for _, ents in targets if ents for e in ents}
    changes = changed_note_lines(work, n, record_note_lines(run_id, root)) \
        if role in ("post-fix", "fix-check") else None
    written = work / f"deltas.iter{n}.txt"
    own = set(written.read_text(encoding="utf-8").splitlines()) if written.is_file() else set()
    for tag, ents in targets:
        path = work / f"spawn.verify.iter{n}{tag}.md"
        owner = tag in ("", ".s1")
        deltas = delta_lines(prior, ents, universe, owner)
        if path.exists():
            fresh = {ln.split(" ", 2)[1]: ln for ln in deltas}   # "- 22. F3 …" by its number
            kept, anew, by_hand = path.read_text(encoding="utf-8").split("\n"), [], 0
            for ln in kept:
                m = re.match(r"- (\d+\.) F\d+ ", ln)
                new_ln = fresh.get(m.group(1), ln) if m else ln
                by_hand += new_ln != ln and ln not in own
                anew.append(new_ln if ln in own else ln)
            moved = sum(a != b for a, b in zip(kept, anew))
            if moved:
                path.write_text("\n".join(anew), encoding="utf-8")
            out.append(f"{path.name} kept" + (f", {moved} delta line(s) refreshed" if moved else "")
                       + (f", {by_hand} edited by hand left as they are" if by_hand else "")
                       + (" (the notes were NOT added: edit it)" if notes else ""))
            continue
        path.write_text(brief_text(run_id, n, role, tag, ents, new, updated, gate,
                                   deltas, notes,
                                   changes if owner else None,
                                   records(tag)),
                        encoding="utf-8")
        out.append(f"{path.name} written")
    save_deltas(work, n, prior)
    # A brief written for another layout names a scope file this pass does not
    # have (a main agent once wrote its own single brief).
    single = work / f"spawn.verify.iter{n}.md"
    if parts is not None and single.exists():
        out.append(f"WARNING {single.name} exists but this pass is sharded: spawn the "
                   f".s1..s{len(parts)} briefs, never {single.name}")
    elif parts is None:
        stale = sorted(p.name for p in work.glob(f"spawn.verify.iter{n}.s*.md"))
        if stale:
            out.append(f"WARNING {', '.join(stale)} exist but this pass is one verifier: "
                       f"spawn {single.name} only")
    return out


def report_lines(path: Path) -> list[str]:
    """A verifier report's **Model:** line and its verdict line, which
    `run_record.py verification ingest` needs, without reading the report."""
    if not path.is_file():
        return [f"{path.name}: no report"]
    text = path.read_text(encoding="utf-8", errors="replace")
    model = re.search(r"^\*\*Model:\*\*.*$", text, re.M)
    verdict = (re.search(r"^\*\*Verdict:\*\*\s*(.+)$", text, re.M)
               or re.search(r"^#+\s*Verdict\s*\n\s*\n?(.+)$", text, re.M))
    return [f"{path.name}: " + (_clip(verdict.group(1), 240) if verdict else "no verdict line"),
            "  " + (model.group(0).strip() if model else "no **Model:** line")]


_MD_LINK = re.compile(r"\[([^\]]*)\]\([^)]*\)")
_UPDATE_AT = re.compile(r"^\s*-\s*\{?\s*at:\s*[\"']?([0-9T:\-Z]+)")


def _locator_text(text: object) -> str:
    """Text as a locator compares it: link targets, emphasis and code marks
    dropped, quotes unified, whitespace collapsed, lower case."""
    t = _MD_LINK.sub(r"\1", str(text or ""))
    t = re.sub(r"[*`]+", "", t).replace("’", "'").replace("''", "'")
    return " ".join(t.split()).lower()


_LABEL = re.compile(r"^\s*\(?(?:low confidence\)\s*)?\*\*([A-Z][A-Za-z ]{1,30}):\*\*")
_FM_KEY = re.compile(r"^\s*\"?([a-z_]{3,30})\"?(?:\[\d+\])?(?:\.[a-z_]+)?\"?\s*:")


def _anchor(lines: list, end: int, anchor: str) -> int | None:
    """The line of a finding whose text no longer reads as quoted (fixed
    since, or a YAML value quoted as JSON): its labelled body line
    (`**Exposure:**`) or its frontmatter key (`classification:`,
    `"status":`, `cves[0].status:`). 12 of 41 findings of the
    2026-12-22 fire printed no line."""
    m = _LABEL.match(anchor or "")
    if m:
        lab = f"**{m.group(1)}:**"
        return next((i for i in range(end + 1 if end else 0, len(lines)) if lines[i].lstrip().startswith(lab)),
                    None)
    m = _FM_KEY.match(anchor or "")
    if m and end:
        key = m.group(1)
        return next((i for i in range(1, end) if re.match(rf"^\s*(?:-\s*)?{key}:", lines[i])), None)
    return None


def locate(entry: str, text: str, root: Path = ROOT, anchor: str = "") -> str:
    """`<path>:<line> § <where>` for the line of an entry (or a report or run
    record named by its path) that holds `text`, where being the body heading
    above it, the frontmatter key or the `updates[]` record it sits in; "" when
    no line holds it (the 2026-12-20 audit's main agent grepped each
    finding's text before every fix round, 209 grep and 146 sed calls)."""
    if entry.endswith(".md"):
        path = root / entry
    elif entry.split("/", 1)[0] in ("runs", "docs", "retros", "entries", "threat-model"):
        # A run record named without its suffix (2026-12-21 fire)
        path = root / f"{entry}.md"
    else:
        path = root / "entries" / f"{entry}.md"
    want = _locator_text(text)
    if not (want or anchor) or not path.is_file():
        return ""
    lines = path.read_text(encoding="utf-8").splitlines()
    plain = [_locator_text(ln) for ln in lines]
    hit = None
    for size in ((60, 30) if want else ()):
        key = want[:size]
        # one line first, then a line and the next (wrapped YAML), so a blank
        # line before the passage never wins
        hit = next((i for i, p in enumerate(plain) if key in p), None)
        if hit is None:
            hit = next((i for i in range(len(plain) - 1) if plain[i] and key in f"{plain[i]} {plain[i + 1]}"),
                       None)
        if hit is not None:
            break
    end = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), 0) \
        if lines and lines[0].strip() == "---" else 0
    if hit is None:
        hit = _anchor(lines, end, anchor)
    if hit is None:
        return ""
    where = "main analysis"
    if hit < end:
        where = "frontmatter"
        for i in range(hit, 0, -1):
            m = _UPDATE_AT.match(lines[i])
            if m:
                where = f"updates[] record {m.group(1)}"
                break
            k = re.match(r"^([A-Za-z_]+):", lines[i])
            if k:
                where = f"frontmatter {k.group(1)}"
                break
    else:
        for i in range(hit, end, -1):
            if re.match(r"^#{1,6} ", lines[i]):
                where = lines[i].strip()
                break
    return f"{path.relative_to(root)}:{hit + 1} § {where}"


def _quoted(value: object) -> str:
    """The entry text a finding's url_or_quote carries: a quoted span when it
    has one, else the text before a trailing (url)."""
    v = str(value or "")
    m = re.search(r"\"([^\"]{20,})", v)
    if m:
        return m.group(1)
    return re.sub(r"\s*\(https?://[^)]*\)\s*$", "", v)


def findings_text(work: Path, n: int) -> str:
    """Iteration N's verdicts, claim coverage and every finding, numbered as
    `ingest` and remediation.iterN.txt number them (one call after the
    wait instead of listing the files and reading each)."""
    reports = sorted(work.glob(f"verification.iter{n}.s*.md")) or [work / f"verification.iter{n}.md"]
    lines = [f"# Verifier iteration {n}"]
    for r in reports:
        lines += report_lines(r)
    found = prior_findings(work, n)
    texts = _snapshot_claims(work / f"claims.iter{n}.yaml")
    lines.append(f"{len(found)} finding(s), numbered for remediation.iter{n}.txt "
                 "(`at:` the line holding the text and its section):")
    for f in found:
        head = " ".join(str(f.get(k)) for k in ("code", "class") if f.get(k))
        lines.append(f"{f['_n']}. {head} {f.get('entry') or f.get('item') or '(no entry)'}")
        for k, v in f.items():
            if k in ("code", "class", "entry", "_n", "_decision") or v in (None, "", [], {}):
                continue
            lines.append(f"   {k}: {' '.join(str(v).split())}")
        entry = str(f.get("entry") or "")
        if entry:
            claim = (texts.get(str(f.get("claim_id") or "").strip("\"'")) or {}).get("text", "")
            uoq = str(f.get("url_or_quote") or "")
            at = (locate(entry, claim) if claim else "") or locate(entry, _quoted(uoq), anchor=uoq)
            lines.append(f"   at: {at or 'not located (grep the entry)'}")
    return "\n".join(lines)


def _load_ids(path: Path) -> set[str]:
    if not path.is_file():
        return set()
    # Verifiers write rows as block or flow mappings, with or without JSON
    # quoting ("claim_id": "…"); accept every YAML spelling of the key.
    return set(re.findall(r"""["']?claim_id["']?\s*:\s*["']?([0-9a-f]{10})""", path.read_text(encoding="utf-8")))


def _scope_files(work: Path, n: int) -> list[Path]:
    shards = sorted(work.glob(f"scope.iter{n}.s*.yaml"))
    single = work / f"scope.iter{n}.yaml"
    return shards or ([single] if single.is_file() else [])


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("run_id")
    ap.add_argument("--iteration", type=int, help="snapshot the ledger for verifier iteration N")
    ap.add_argument("--role", choices=["first", "post-fix", "confirmation", "fix-check"],
                    help="with --iteration: write work/<run-id>/scope.iterN.yaml, the exact "
                         "claim set that pass answers for. A post-fix or fix-check role also prints "
                         "the fixes logged applied beside the text that stands now, with CHECK where the "
                         "fix may not have been made")
    ap.add_argument("--shards", default="auto",
                    help="split the scope by entry into K parallel verifier shards "
                         "(scope.iterN.sK.yaml). Default auto: one shard per about "
                         f"{AUTO_SHARD_CLAIMS} claims, at most {AUTO_SHARD_MAX} and at most one per "
                         "entry. Pass an integer to fix the count (1: one verifier)")
    ap.add_argument("--claim-budget", type=int, default=0,
                    help="the audit's closing-loop budget in claim checks "
                         "(claims, not spawns): sums the in_scope of every iteration already spawned and "
                         "refuses a pass (exit 3, no scope) once that reaches N; shards stay automatic")
    ap.add_argument("--sample", type=float, default=0.25,
                    help="post-fix: seeded random share of the claims outside the "
                         "changed / remediated-entry / class-sweep set (default 0.25)")
    ap.add_argument("--classes", default="",
                    help="post-fix: defect classes to sweep (comma list of "
                         f"{', '.join(CLASS_NAMES)}); the previous pass's F13/F14/F5/F18 findings "
                         "and the `class` column of work/<run-id>/remediation.iter<N-1>.txt add "
                         "theirs automatically (a class an earlier sweep read clean is "
                         "not swept again)")
    ap.add_argument("--coverage", type=int, metavar="N",
                    help="report how many in-scope claims the iteration-N verifier rows answered "
                         "(scope.iterN[.sK].yaml when written, else the full ledger)")
    ap.add_argument("--no-brief", action="store_true",
                    help="with --role: do not write the spawn.verify.iterN[.sK].md brief (--role writes "
                         "it unless the file exists)")
    ap.add_argument("--notes-file", metavar="F",
                    help="put F under `## Notes from the main agent` in every brief of the pass")
    ap.add_argument("--sheet", action="store_true",
                    help="print the restating sheet: every title, headline, summary, immediate "
                         "action, action and labelled line of the fire over the source passages closest "
                         "to it. Reads only, writes nothing")
    ap.add_argument("--findings", type=int, metavar="N",
                    help="print iteration N's verdict and model lines, claim coverage and every finding "
                         "(numbered as ingest numbers them), then exit")
    ap.add_argument("--truth", nargs="+", metavar=("BATCH", "ENTRY"),
                    help="write the ledger of audit truth pass BATCH (TA, TB, ...) over the ENTRY "
                         "files that follow it, without the claims an audit and another fire read ok on "
                         "the same text and page (listed in truth-BATCH.settled.yaml)")
    ap.add_argument("--truth-coverage", metavar="BATCH",
                    help="check truth-BATCH.claims.yaml answers every claim of truth-BATCH.ledger.yaml")
    ap.add_argument("--settled-rate", action="store_true",
                    help="the defect rate of the settled claims the truth passes sampled, per audit "
                         "and in all (no other claim of theirs was read)")
    ap.add_argument("--base", metavar="REF",
                    help="on updated entries keep only claims changed since git REF "
                         "(default: work/<run-id>/base.sha, written in Phase 0)")
    args = ap.parse_args(argv)
    work = ROOT / "work" / args.run_id
    if args.settled_rate:
        print(settled_rate())
        return 0
    if not args.sheet:
        work.mkdir(parents=True, exist_ok=True)
    base = args.base
    if base is None and (work / "base.sha").is_file():
        base = (work / "base.sha").read_text(encoding="utf-8").strip() or None

    if args.truth:
        batch, paths = args.truth[0].removeprefix("truth-").removeprefix("T"), args.truth[1:]
        batch = f"T{batch}"
        if not paths:
            raise SystemExit("claim_ledger: --truth BATCH needs the batch's entry files after it")
        print(truth_ledger(args.run_id, batch, paths, work))
        import run_summary  # noqa: PLC0415
        earlier = work_state.run_folders(ROOT, args.run_id)
        save_work(earlier)
        run_summary.save_work(earlier, unread=False)   # that part takes long and changes only before a prune
        return 0
    if args.truth_coverage:
        rc, text = truth_coverage(work, "T" + args.truth_coverage.removeprefix("truth-").removeprefix("T"))
        print(text)
        return rc
    if args.findings:
        print(findings_text(work, args.findings))
        args.coverage = args.findings
    if args.coverage:
        n = args.coverage
        scope_files = _scope_files(work, n)
        ledger: set[str] = set()
        for f in scope_files:
            ledger |= _load_ids(f)
        source = "scope" if scope_files else "ledger"
        if not ledger:
            ledger = _load_ids(work / f"claims.iter{n}.yaml") or _load_ids(work / "claims.yaml")
        answered: set[str] = set()
        for f in [work / f"verification.iter{n}.claims.yaml"] + sorted(
                work.glob(f"verification.iter{n}.s*.claims.yaml")):
            answered |= _load_ids(f)
        missing = sorted(ledger - answered)
        print(f"claim coverage iteration {n} ({source}): {len(ledger & answered)}/{len(ledger)} "
              f"claims answered; {len(missing)} missing")
        for cid in missing[:40]:
            print(f"  missing {cid}")
        return 0 if not missing else 1

    claims = build(args.run_id, base)
    if args.sheet:
        scope, _ = build_scope(claims, run_id=args.run_id, iteration=1, role="first", work=work)
        print(sheet_text(scope, research_rows(work)), end="")
        siblings = sibling_lines(args.run_id, check_run.collect_entries_tolerant(ROOT / "entries", ROOT)[0])
        if siblings:
            print("\n".join(siblings))
        return 0
    for c in claims:
        c["tags"] = tags(c["text"])
    by_kind: dict[str, int] = {}
    for c in claims:
        by_kind[c["kind"]] = by_kind.get(c["kind"], 0) + 1
    header = {"run_id": args.run_id, "claims": len(claims),
              "by_kind": json.dumps(by_kind, sort_keys=True)}
    if base:
        header["base"] = base
    (work / "claims.yaml").write_text(_dump(claims, header), encoding="utf-8")
    msg = f"claim ledger: {len(claims)} claims {by_kind} -> work/{args.run_id}/claims.yaml"
    if args.iteration:
        n = args.iteration
        snap = work / f"claims.iter{n}.yaml"
        fixes = judge_fixes(prior_findings(work, n - 1), _snapshot_claims(
            work / f"claims.iter{n - 1}.yaml"), claims) if args.role in ("post-fix", "fix-check") and n > 1 else []
        prev = _load_ids(work / f"claims.iter{n - 1}.yaml") if n > 1 else set()
        if prev:
            changed = [c for c in claims if c["claim_id"] not in prev]
            (work / f"claims.changed.iter{n}.yaml").write_text(
                _dump(changed, {**header, "changed_since_iteration": n - 1,
                                "changed": len(changed)}), encoding="utf-8")
            msg += (f"; {len(changed)} new or changed since iteration {n - 1} -> "
                    f"work/{args.run_id}/claims.changed.iter{n}.yaml")
        if args.role:
            scope, info = build_scope(
                [dict(c) for c in claims], run_id=args.run_id, iteration=n, role=args.role,
                work=work, sample=args.sample,
                classes=[x.strip() for x in args.classes.split(",") if x.strip()])
            budget_note = ""
            unread: list[dict] = []
            if (args.claim_budget and args.role == "fix-check"
                    and verifier_claims_logged(work, n) >= args.claim_budget):
                # A spent budget admits a fix-check of one shard, so a
                # larger one reads its most load-bearing claims, not nothing
                scope, unread = trim_fix_check(scope, prior_findings(work, n - 1))
                if unread:
                    why: dict[str, int] = {}
                    for c in scope:
                        why[c["why"]] = why.get(c["why"], 0) + 1
                    info["why"] = why
            if args.claim_budget and (scope or args.role != "fix-check"):
                # Decided before the iteration's old scope files go, so a
                # refused pass leaves an earlier fix-check's scope in place
                may, budget_note = budget_claims(len(scope), args.claim_budget,
                                                 verifier_claims_logged(work, n), role=args.role)
                if not may:
                    print(f"claim_ledger: {budget_note}: write no scope, end the loop on the fail-open path "
                          f"(`run_record.py verification render {args.run_id} --budget-cut \"<reason>\"`)",
                          file=sys.stderr)
                    return 3
            for old in _scope_files(work, n):
                old.unlink()
            unread_path = work / f"fixcheck-unread.iter{n}.txt"
            if unread:
                unread_path.write_text("".join(
                    f"{c['claim_id']} | {c['entry']} | {c['surface']} | {c['why']} | {_clip(c['text'], 160)}\n"
                    for c in unread), encoding="utf-8")
                msg += (f"; fix-check trimmed to {len(scope)} claims under the spent budget, {len(unread)} "
                        f"left unread -> work/{args.run_id}/{unread_path.name} (list them in the report)")
            elif unread_path.is_file():
                unread_path.unlink()
            if args.role == "fix-check" and not scope:
                # Nothing a reader sees moved: there is nothing to re-read, and
                # no iteration N exists, so no claims.iterN snapshot is written.
                save_deltas(work, n, fixes)
                first = "settle the CHECK lines first, then " if any(f.get("_flag") for f in fixes) else ""
                print(msg + f"; fix-check: no claim changed since iteration {n - 1}, nothing to "
                      f"re-read: {first}publish on the early exit (no spawn, no iteration)" + fixes_text(fixes, n))
                return 0
            shead = {**header, "iteration": n, "role": args.role, "in_scope": len(scope),
                     "why": json.dumps(info["why"], sort_keys=True),
                     "defect_classes": ",".join(info["defect_classes"]) or "none",
                     "cached_pages": f"{info['cached_pages']}/{info['cited_pages']}"}
            auto = str(args.shards).strip().lower() == "auto"
            k = auto_shards(scope) if auto else max(1, int(args.shards))
            how = "auto" if auto else "--shards"
            if budget_note:
                how += f", {budget_note}"
            parts = None
            if k == 1:
                (work / f"scope.iter{n}.yaml").write_text(_dump(scope, shead, info["bodies"], info["reread"]),
                                                          encoding="utf-8")
                msg += (f"; scope ({args.role}) {len(scope)} claims {info['why']} -> scope.iter{n}.yaml "
                        f"(one verifier, {how})")
            else:
                offset = 1 if args.role == "confirmation" else 0
                parts = shard(scope, k, offset=offset)
                for i, part in enumerate(parts, 1):
                    (work / f"scope.iter{n}.s{i}.yaml").write_text(
                        _dump(part, {**shead, "shard": f"{i}/{k}", "in_shard": len(part),
                                     "entries": len({c['entry'] for c in part})}, info["bodies"],
                              info["reread"]),
                        encoding="utf-8")
                msg += (f"; scope ({args.role}) {len(scope)} claims {info['why']} in {k} shards ({how}: "
                        f"{', '.join(str(len(p)) for p in parts)}) -> scope.iter{n}.s1..s{k}.yaml, spawn "
                        f"all {k} in one message")
            if info["defect_classes"]:
                msg += f"; class sweep: {', '.join(info['defect_classes'])}"
            if info.get("sample_pool") and info["sample_pool"][1]:
                msg += (f"; sample drawn from {info['sample_pool'][0]} claims, "
                        f"{info['sample_pool'][1]} read ok twice left out")
            if info.get("settled"):
                msg += f"; {info['settled']} unchanged claim(s) read ok twice left out of the sweeps"
            unplaced = unplaced_numbers(scope, args.run_id)
            if unplaced:
                (work / f"unplaced.iter{n}.txt").write_text("\n".join(unplaced) + "\n", encoding="utf-8")
                msg += (f"\nnumbers not on the cited page ({len(unplaced)}, advisory: re-read each clause "
                        "against its page before the spawn and cite the page that states the number, "
                        "a number the page writes another way is no defect):\n  "
                        + "\n  ".join(unplaced[:UNPLACED_SHOWN])
                        + (f"\n  (+{len(unplaced) - UNPLACED_SHOWN} more in unplaced.iter{n}.txt)"
                           if len(unplaced) > UNPLACED_SHOWN else ""))
            if not args.no_brief:
                notes = None
                if args.notes_file:
                    notes = Path(args.notes_file).read_text(encoding="utf-8")
                msg += "; brief: " + ", ".join(write_briefs(
                    args.run_id, n, args.role, work, parts, notes=notes,
                    scope_entries={c["entry"] for c in scope} if args.role == "fix-check" else None,
                    claims=claims))
            else:
                save_deltas(work, n, fixes)
            msg += fixes_text(fixes, n)
            # The notes as this pass reads them, so the next post-fix
            # brief lists only the lines the fixes changed
            save_note_snapshot(work, n, record_note_lines(args.run_id))
        snap.write_text(_dump(claims, header), encoding="utf-8")
    print(msg)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
