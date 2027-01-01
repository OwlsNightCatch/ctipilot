"""Tests of what the STIX and MISP exports tell a platform that reads only core
fields: the guidance lines and the tasks, the fix per finding of a CVE that
stands in several entries, and the `modified` that makes a consumer read again.

    python3 site/test_exports_guidance.py

Builds nothing and reads no store file.
"""

from __future__ import annotations

import json
import sys
import uuid
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "site"))
import misp_model  # noqa: E402
import stix_model  # noqa: E402

FAILED: list[str] = []
N = 0
NS = uuid.uuid5(uuid.NAMESPACE_URL, "https://x.example/")
SITE = "https://x.example/"
FORMAT_AT = stix_model.TEXT_FORMAT_AT
FORMAT_TS = stix_model.stix_ts(FORMAT_AT)


def check(what: str, got: object, want: object = True) -> None:
    global N
    N += 1
    if got != want:
        FAILED.append(what)
        print(f"  FAIL {what}\n       got  {got!r}\n       want {want!r}")


def entry(slug: str, day: str, **kw) -> dict:
    return {"id": f"{day}/{slug}", "date": day, "slug": slug, "title": f"Title {slug}",
            "headline": f"Headline {slug}", "summary": f"Summary {slug}.\n",
            "kind": "vulnerability", "priority": "high",
            "discovered_at": f"{day}T04:00:00Z", **kw}


GUIDANCE = {"exposure": "Version 1.x on the internet.",
            "detection": "Web logs, see [the vendor](https://v.example/a).",
            "triage": None, "takeaway": "Patch first."}


def compiled(entries: list[dict], guidance: dict[str, dict] | None = None,
             seen: list[dict] | None = None) -> dict:
    guidance = guidance or {}
    return stix_model.compile_stix(
        entries, {}, cves_seen_records=seen or [], attack_dataset=None, ns=NS,
        publisher_name="x", site_url=SITE, extension_schema_url=SITE + "schema.json",
        address_of=lambda key: f"entities/{key}/", guidance_of=lambda e: guidance.get(e["id"]) or {})


def report(e: dict, guidance: dict | None = None) -> dict:
    out = compiled([e], {e["id"]: guidance or {}})
    return out["objects"][out["report_ids"][e["id"]]]


def vuln(entries: list[dict], cid: str = "CVE-2026-1", seen: list[dict] | None = None) -> dict:
    return next(o for o in compiled(entries, seen=seen)["objects"].values()
                if o["type"] == "vulnerability" and o["name"] == cid)


def event(e: dict, guidance: dict | None = None) -> dict:
    return misp_model.entry_event(
        e, event_uuid="11111111-1111-5111-8111-111111111111",
        org={"name": "x", "uuid": "00000000-0000-5000-8000-000000000001"},
        permalink=SITE, cve_ids=[], technique_ids=[], technique_names={},
        entity_tags=[], guidance=guidance or {})["Event"]


# --- report description ------------------------------------------------
OLD = "2026-07-01"
full = entry("full", OLD, actions=["Install 1.2.\n", " Rotate the keys. "])
r = report(full, GUIDANCE)
check("description: headline, summary, tasks, then the lines the entry has, in a fixed order",
      r["description"],
      "Headline full\n\nSummary full.\n\nTasks:\n1. Install 1.2.\n2. Rotate the keys.\n\n"
      "Exposure: Version 1.x on the internet.\n\n"
      "Detection: Web logs, see [the vendor](https://v.example/a).\n\n"
      "Defender takeaway: Patch first.")
ext = next(iter(r["extensions"].values()))
check("the published extension keys stay",
      [ext.get(k) for k in stix_model.GUIDANCE_KEYS],
      [GUIDANCE["exposure"], GUIDANCE["detection"], None, GUIDANCE["takeaway"]])
check("no key outside the published extension schema",
      set(ext) <= set(stix_model.extension_schema("x")["properties"]))

# The CVE record page stays in the references, named for what it is.
_REC = "https://www.cve.org/cverecord?id=CVE-2026-1"
rec = entry("rec", OLD, cves=[{"id": "CVE-2026-1"}], sources=[
    {"url": "https://v.example/a", "publisher": "Acme", "role": "primary"},
    {"url": _REC, "publisher": "CVE Program", "role": "corroborating"}])
check("STIX: a CVE record is no corroborating source",
      [x.get("description") for x in report(rec)["external_references"][1:]], ["primary source", "CVE record, fix data"])
check("MISP: nor in the event",
      [a["comment"] for a in event(rec)["Attribute"] if a["type"] == "link"][1:],
      ["Acme (primary source)", "CVE Program (CVE record, fix data)"])
check("STIX: nor the primary source of a CVE",
      vuln([rec], seen=[{"id": "CVE-2026-1", "primary_source_url": _REC}])["external_references"][-1]["description"],
      "CVE record, fix data")

plain = entry("plain", OLD)
check("an entry without guidance and tasks keeps its description",
      report(plain)["description"], "Headline plain\n\nSummary plain.")

crit = entry("crit", OLD, priority="critical", actions=["Check the logs."],
             immediate_action={"title": "Install 1.2 now", "action": "Install 1.2 everywhere.\n"})
check("the immediate action leads the numbered tasks",
      stix_model.task_text(crit), "Install 1.2 now: Install 1.2 everywhere.\n1. Check the logs.")
check("an immediate action alone is a task",
      stix_model.task_text(dict(crit, actions=[])), "Install 1.2 now: Install 1.2 everywhere.")
check("no task, no text", stix_model.task_text(plain), "")
check("null and blank actions are no task",
      stix_model.task_text(dict(plain, actions=[None, " "], immediate_action=None)), "")

# --- modified ----------------------------------------------------------
check("the format date is a past moment, so no object is dated in the future",
      FORMAT_AT <= datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
check("an old report whose text changed form is dated with the new form",
      (r["created"], r["published"], r["modified"]),
      ("2026-07-01T04:00:00.000Z", "2026-07-01T04:00:00.000Z", FORMAT_TS))
check("guidance alone changes the text too", report(plain, GUIDANCE)["modified"], FORMAT_TS)
check("tasks alone change the text too",
      report(dict(plain, actions=["Install 1.2."]))["modified"], FORMAT_TS)
check("a report whose text did not change keeps its date",
      report(plain)["modified"], "2026-07-01T04:00:00.000Z")
LATER = "2027-03-01T05:00:00Z"
check("a later changelog record of any type moves modified past the format date",
      report(dict(full, updates=[{"at": LATER, "type": "improvement", "internal": True}]),
             GUIDANCE)["modified"], stix_model.stix_ts(LATER))

# --- one vulnerability, several findings -------------------------------
CV = {"id": "CVE-2026-1", "cvss": "9.8", "type": "rce"}
php = entry("php", OLD, cves=[dict(CV, affected="PHP before 8.4.9", fixed="PHP 8.4.9")])
prn = entry("printer", "2026-07-20", cves=[dict(CV, affected="Printer X", fixed="Release 7")])
bare = entry("bare", "2026-07-10", cves=[dict(CV)])

check("a CVE in one entry reads as before", vuln([php])["description"],
      "CVSS: 9.8 · Type: rce\nAffected: PHP before 8.4.9\nFixed: PHP 8.4.9")
v = vuln([php, bare, prn])
check("a CVE in several entries lists affected and fix per finding, newest first",
      v["description"],
      "CVSS: 9.8 · Type: rce\nAffected and fixed per finding, newest first:\n"
      f"- Title printer ({SITE}entries/2026-07-20/printer/)\n  Affected: Printer X\n  Fixed: Release 7\n"
      f"- Title php ({SITE}entries/{OLD}/php/)\n  Affected: PHP before 8.4.9\n  Fixed: PHP 8.4.9")
check("its text changed form, so its date moves", v["modified"], FORMAT_TS)
check("several entries that state neither add no empty list",
      vuln([bare, dict(bare, id="2026-07-11/b2")])["description"], "CVSS: 9.8 · Type: rce")
SEEN = [{"id": "CVE-2026-1", "first_seen": OLD, "last_seen": OLD}]
check("a vulnerability is as new as the last change of an entry that states it",
      vuln([dict(php, updates=[{"at": "2026-07-01T16:00:00Z", "type": "correction"}])],
           seen=SEEN)["modified"], "2026-07-01T16:00:00.000Z")

# --- the CVSS version --------------------------------------------------
for cvss, version, want in (("9.3", "4.0", "CVSS: 9.3 (CVSS 4.0)"),
                            ("9.3", None, "CVSS: 9.3"),
                            ("9.3", "high", "CVSS: 9.3"),
                            ("9.8 (CVSS 3.1, NVD)", "3.1", "CVSS: 9.8 (CVSS 3.1, NVD)"),
                            ("9.8 (NVD v3.1)", "3.1", "CVSS: 9.8 (NVD v3.1)"),
                            ("3.1", "3.1", "CVSS: 3.1 (CVSS 3.1)")):
    check(f"a vulnerability names the version of its score: {cvss} and {version}",
          vuln([entry("v", OLD, cves=[{"id": "CVE-2026-1", "cvss": cvss, "cvss_version": version}])])["description"], want)

# --- an entry no audit has re-verified ---------------------------------
pending = dict(plain, legacy_unverified=True)
r = report(pending)
check("a reader of core fields sees the caveat as a label", stix_model.NOT_REVERIFIED in r["labels"])
check("the label is new text, so the report gets the format date", r["modified"], FORMAT_TS)
check("no other report has the label", stix_model.NOT_REVERIFIED in report(plain)["labels"], False)
CLEARED = "2027-02-01T05:00:00Z"
cleared = dict(plain, legacy_reviewed_at=CLEARED)
r = report(cleared)
check("the audit that clears an entry takes the label away and moves modified past it",
      (stix_model.NOT_REVERIFIED in r["labels"], r["modified"], r["published"]),
      (False, stix_model.stix_ts(CLEARED), "2026-07-01T04:00:00.000Z"))
check("a later record still wins", report(dict(cleared, updates=[{"at": LATER, "type": "update"}]))["modified"],
      stix_model.stix_ts(LATER))
check("the CVE's own object does not move for it",
      vuln([dict(php, legacy_reviewed_at=CLEARED)])["modified"], "2026-07-01T04:00:00.000Z")
check("MISP: the event moves with the audit too, because it loses a tag",
      (event(pending)["timestamp"], event(cleared)["timestamp"]),
      (str(misp_model.epoch(f"{OLD}T04:00:00Z")), str(misp_model.epoch(CLEARED))))

# --- MISP --------------------------------------------------------------
ev = event(full, GUIDANCE)
texts = [(a["comment"], a["value"]) for a in ev["Attribute"] if a["type"] == "text"]
check("MISP: the tasks are one text attribute after the summary",
      texts[:2], [("Summary", "Headline full\n\nSummary full."),
                  ("Tasks", "1. Install 1.2.\n2. Rotate the keys.")])
check("MISP: the guidance lines stay", [c for c, _v in texts[2:]],
      ["Exposure", "Detection", "Defender takeaway"])
check("MISP: a text attribute never goes to an IDS",
      all(a["to_ids"] is False for a in ev["Attribute"]))
check("MISP: an event that gained tasks gets the format date, so a pull reads it again",
      (ev["timestamp"], ev["publish_timestamp"], ev["date"]),
      (str(misp_model.epoch(FORMAT_AT)),) * 2 + (OLD,))
check("MISP: an event without tasks is unchanged and keeps its date",
      event(plain, GUIDANCE)["timestamp"], str(misp_model.epoch(f"{OLD}T04:00:00Z")))
check("MISP: a later change still moves the event",
      event(dict(full, updates=[{"at": LATER, "type": "correction"}]))["timestamp"],
      str(misp_model.epoch(LATER)))

# --- detection code (docs/adr/0083) -------------------------------------
# A Detection text in the list form goes out as the text it is, with its code.
# The structure of the items stands in data/hunts.json alone. So no export
# gains a key, the form of the text does not change, and no id moves.
FENCE = "`" * 3
LISTED = ("Search the last 30 days.\n\n- Process creation: a shell under the web server ([the vendor](https://v.example/a)).\n"
          f"  {FENCE}sigma derived\n  title: Shell under a web server\n  logsource:\n    category: process_creation\n"
          f"  detection:\n    sel:\n      ParentImage|endswith: '/httpd'\n    condition: sel\n  {FENCE}\n"
          "- Web server logs: a POST to the upload path.")
CODE = dict(GUIDANCE, detection=LISTED)
r_old, r_code = report(full, GUIDANCE), report(full, CODE)
check("STIX: a Detection text with code stands whole in the description, its fence line and its indent kept",
      r_code["description"],
      "Headline full\n\nSummary full.\n\nTasks:\n1. Install 1.2.\n2. Rotate the keys.\n\n"
      f"Exposure: Version 1.x on the internet.\n\nDetection: {LISTED}\n\nDefender takeaway: Patch first.")
ext_code = next(iter(r_code["extensions"].values()))
check("STIX: the extension carries the same text under the key it always had, and no key beside it",
      (ext_code["detection"], sorted(ext_code)), (LISTED, sorted(ext)))
check("STIX: the published schema of the extension gained no key", sorted(stix_model.extension_schema("x")["properties"]),
      ["credibility", "detection", "entity_key", "entry_id", "exposure", "extension_type", "kind", "legacy_unverified",
       "original_type", "priority", "reliability", "takeaway", "triage", "verification"])
check("the text has the form it had, so the date of the form did not move", FORMAT_AT, "2026-12-26T16:30:00Z")
ev_code = event(full, CODE)
uuids = {a["comment"]: a["uuid"] for a in ev["Attribute"] if a["type"] == "text"}
uuids_code = {a["comment"]: a["uuid"] for a in ev_code["Attribute"] if a["type"] == "text"}
check("MISP: the Detection attribute carries the same text, as text and never for an IDS",
      [(a["type"], a["value"], a["to_ids"]) for a in ev_code["Attribute"] if a["comment"] == "Detection"], [("text", LISTED, False)])
check("the ids of an entry whose text did not change are the ones they were before code was allowed",
      (r_old["id"], uuids),
      ("report--7715e725-1999-519a-8f74-b9fc8fc3bc10",
       {"Summary": "79034054-9d62-59e2-87fb-ee5c18907545", "Tasks": "f2abbbcb-fad1-58ac-b62a-b934092afce4",
        "Exposure": "14b86430-4998-519a-bf88-ff928e5a9940", "Detection": "9b268f47-f107-57ac-93f4-22b2af9b9e3e",
        "Defender takeaway": "99f032f0-568c-5e6d-94ed-df29bf697b0d"}))
check("a new Detection text moves the one attribute that carries it and nothing else: not the report, not the other lines",
      (r_code["id"], sorted(k for k in uuids if uuids[k] != uuids_code[k])), (r_old["id"], ["Detection"]))

# --- an outage (kind `outage`): no attack and no vulnerability -------------
outage = entry("hospital", OLD, kind="outage", priority="notable", techniques=[], tags=["outage"], body="An old note names T1190.")
r = report(outage)
check("STIX: an outage is a report of its own type and names no threat", (r["report_types"], "threat-report" in r["labels"], "outage" in r["labels"]),
      (["outage"], False, True))
check("STIX: it links nothing of ATT&CK", [o["type"] for o in compiled([outage])["objects"].values() if o["type"] == "attack-pattern"], [])
check("STIX: the types of the other kinds stay", [report(entry("a", OLD, kind=k))["report_types"] for k in ("vulnerability", "incident", "policy")],
      [["vulnerability"], ["threat-report"], ["threat-report"]])
check("MISP: the event carries the kind", 'ctipilot:kind="outage"' in [t["name"] for t in event(outage)["Tag"]])

check("two compilations are byte-identical",
      *[json.dumps(compiled([php, bare, prn, full], {full["id"]: GUIDANCE})["objects"], sort_keys=True)
        for _ in range(2)])

print(f"{N - len(FAILED)}/{N} passed")
sys.exit(1 if FAILED else 0)
