#!/usr/bin/env python3
"""MISP feed export model for site/build.py.

Compiles the content store into a static MISP feed under /misp/: the
format a MISP instance subscribes to by URL (Sync Actions, Feeds, "MISP
Feed" source format). The markdown store stays the source of truth: this
module is a pure derived layer, no I/O and no identity literals, stdlib
only, like stix_model.py beside it.

Design contract:
  - One event per entry. The event uuid is the uuid part of the entry's
    STIX report id (uuid5 over the entry id under the project namespace),
    so one finding carries one id in both exports and a re-pull is
    idempotent.
  - Knowledge only. The store carries no IOCs (hard gate), so every
    attribute is `to_ids: false` and of a non-indicator type:
    `vulnerability` (one per CVE the entry analyses), `link` (the entry's
    permalink and each cited source) and `text` (the summary, the tasks
    as one numbered list, and the entry's Exposure, Detection, Triage and
    takeaway lines, each only where the entry carries it).
  - Tags use MISP's own taxonomies and galaxies where one fits:
    `type:OSINT`, `admiralty-scale` for the entry's NATO Admiralty rating
    and `misp-galaxy:mitre-attack-pattern="<name> - <id>"` per mapped
    technique (the galaxy's value format). The rest are plain
    `ctipilot:` tags (priority, kind, registry entities, the legacy
    label).
  - Versioning. The event timestamp follows the entry's latest changelog
    record of any type, as the STIX report's `modified` does, so MISP
    refreshes an event after a correction too. It also follows the audit
    that re-verified a migrated entry, because that takes a tag away. An
    event that carries tasks
    is never dated before stix_model.TEXT_FORMAT_AT, so a subscriber that
    pulled it before the feed had tasks reads it again.
  - Fields follow PyMISP's reference feed generator (examples/feed-generator)
    and what MISP's Feed.php reads (checked 2026-12-06). The event carries
    distribution 3, because without one a subscriber whose feed inherits
    distribution imports the event as organisation-only.
  - Deterministic output: attribute uuids are uuid5 over the event uuid,
    the attribute type and value, and files serialise with sorted keys.

Files (feed_files): manifest.json (event uuid to its header), one
<uuid>.json per event and hashes.csv (md5 of each attribute value and its
event uuid, the correlation cache MISP reads before fetching events).
"""

from __future__ import annotations

import hashlib
import json
import uuid
from datetime import datetime, timezone
from typing import Any, Callable

import content_model
from stix_model import GUIDANCE_LABELS, TEXT_FORMAT_AT, exported_change, task_text

THREAT_LEVEL = {"critical": 1, "high": 1, "notable": 2, "routine": 3}
UNDEFINED_THREAT_LEVEL = 4
ANALYSIS_COMPLETED = 2
INHERIT_DISTRIBUTION = "5"
# The content is public OSINT (TLP:WHITE in the STIX export): a subscriber
# whose feed inherits distribution shares the event with all communities.
# Without an event distribution MISP would import it as organisation-only.
ALL_COMMUNITIES = "3"

TAG_COLOURS = {
    "type": "#004646",
    "admiralty-scale": "#0088cc",
    "misp-galaxy": "#0088cc",
    "ctipilot": "#3a3a3a",
}

ENTITY_TAG_TYPES = ("actor", "campaign", "malware", "tool", "incident")


def epoch(ts: Any) -> int:
    """A store timestamp (UTC ISO-8601 with Z) as Unix seconds, 0 when absent."""
    if not isinstance(ts, str) or not ts:
        return 0
    try:
        dt = datetime.strptime(ts[:19], "%Y-%m-%dT%H:%M:%S")
    except ValueError:
        return 0
    return int(dt.replace(tzinfo=timezone.utc).timestamp())


def tag(name: str) -> dict:
    prefix = name.split(":", 1)[0]
    return {"name": name, "colour": TAG_COLOURS.get(prefix, TAG_COLOURS["ctipilot"]),
            "local": False, "relationship_type": ""}


def quoted(value: str) -> str:
    return '"' + value.replace('"', "'") + '"'


def event_tags(entry: dict, *, technique_names: dict[str, str],
               technique_ids: list[str], entity_tags: list[str]) -> list[dict]:
    names = ["type:OSINT"]
    cls = entry.get("classification") if isinstance(entry.get("classification"), dict) else {}
    rel = str(cls.get("reliability") or "").strip().lower()
    cred = str(cls.get("credibility") or "").strip()
    if rel in {"a", "b", "c", "d", "e", "f"}:
        names.append(f"admiralty-scale:source-reliability={quoted(rel)}")
    if cred in {"1", "2", "3", "4", "5", "6"}:
        names.append(f"admiralty-scale:information-credibility={quoted(cred)}")
    for tid in technique_ids:
        name = technique_names.get(tid)
        if name:
            names.append(f"misp-galaxy:mitre-attack-pattern={quoted(f'{name} - {tid}')}")
    if entry.get("priority"):
        names.append(f"ctipilot:priority={quoted(str(entry['priority']))}")
    if entry.get("kind"):
        names.append(f"ctipilot:kind={quoted(str(entry['kind']))}")
    names += entity_tags
    if entry.get("legacy_unverified"):
        names.append('ctipilot:verification="legacy-not-re-verified"')
    seen: set[str] = set()
    out = []
    for n in names:
        if n not in seen:
            seen.add(n)
            out.append(tag(n))
    return out


def entry_event(entry: dict, *, event_uuid: str, org: dict, permalink: str,
                cve_ids: list[str], technique_ids: list[str],
                technique_names: dict[str, str], entity_tags: list[str],
                guidance: dict[str, Any]) -> dict:
    """One entry as a MISP event document ({"Event": {...}})."""
    tasks = task_text(entry)
    ts = str(epoch(max(exported_change(entry), TEXT_FORMAT_AT) if tasks else exported_change(entry)))
    ev_uuid = uuid.UUID(event_uuid)
    attributes: list[dict] = []
    by_value: dict[tuple[str, str], dict] = {}

    def add(atype: str, value: str, comment: str) -> None:
        value = value.strip()
        if not value:
            return
        # MISP refuses a second attribute with the same type, category and value
        # in one event (valueIsUnique): a source cited by several changelog
        # records merges into one attribute, its comments joined. The uuid stays
        # seeded with the first comment, so it never moves for an attribute
        # that was already unique.
        same = by_value.get((atype, value))
        if same is not None:
            if comment not in same["comment"].split(" | "):
                same["comment"] += " | " + comment
            return
        attributes.append({
            "uuid": str(uuid.uuid5(ev_uuid, f"{atype}|{comment}|{value}")),
            "type": atype,
            "category": "External analysis",
            "value": value,
            "comment": comment,
            "to_ids": False,
            "disable_correlation": False,
            "distribution": INHERIT_DISTRIBUTION,
            "timestamp": ts,
        })
        by_value[(atype, value)] = attributes[-1]

    summary = "\n\n".join(p.strip() for p in (entry.get("headline"), entry.get("summary"))
                          if isinstance(p, str) and p.strip())
    add("text", summary, "Summary")
    add("text", tasks, "Tasks")
    for key, label in GUIDANCE_LABELS:
        v = guidance.get(key)
        if isinstance(v, str):
            add("text", v, label)
    for cid in cve_ids:
        add("vulnerability", cid, "CVE analysed in this entry")
    add("link", permalink, "Entry permalink")
    for s in entry.get("sources") or []:
        if isinstance(s, dict) and s.get("url"):
            who = str(s.get("publisher") or "source")
            role = (f" ({content_model.CVE_RECORD_LABEL})" if content_model.is_cve_record(s["url"])
                    else f" ({s['role']} source)" if s.get("role") else "")
            add("link", str(s["url"]), f"{who}{role}")

    return {"Event": {
        "uuid": event_uuid,
        "info": str(entry.get("title") or entry.get("id") or ""),
        "date": str(entry.get("discovered_at") or "")[:10],
        "threat_level_id": str(THREAT_LEVEL.get(str(entry.get("priority") or ""),
                                                UNDEFINED_THREAT_LEVEL)),
        "analysis": str(ANALYSIS_COMPLETED),
        "timestamp": ts,
        "publish_timestamp": ts,
        "published": True,
        "protected": False,
        "extends_uuid": "",
        "distribution": ALL_COMMUNITIES,
        "Orgc": org,
        "Tag": event_tags(entry, technique_names=technique_names,
                          technique_ids=technique_ids, entity_tags=entity_tags),
        "Attribute": attributes,
    }}


def manifest_row(doc: dict) -> dict:
    ev = doc["Event"]
    return {
        "Orgc": ev["Orgc"],
        "Tag": ev["Tag"],
        "info": ev["info"],
        "date": ev["date"],
        "analysis": int(ev["analysis"]),
        "threat_level_id": int(ev["threat_level_id"]),
        "timestamp": int(ev["timestamp"]),
    }


def serialize(doc: Any) -> str:
    return json.dumps(doc, indent=1, sort_keys=True, ensure_ascii=False) + "\n"


def feed_files(entries: list[dict], *, event_uuid_of: Callable[[dict], str],
               org: dict, permalink_of: Callable[[dict], str],
               cve_ids_of: Callable[[dict], list[str]],
               technique_ids_of: Callable[[dict], list[str]],
               technique_names: dict[str, str],
               entity_tags_of: Callable[[dict], list[str]],
               guidance_of: Callable[[dict], dict]) -> dict[str, str]:
    """The whole feed as {relative path: text}: one <uuid>.json per entry,
    manifest.json and hashes.csv."""
    files: dict[str, str] = {}
    manifest: dict[str, dict] = {}
    hash_rows: list[str] = []
    for e in entries:
        ev_uuid = event_uuid_of(e)
        doc = entry_event(
            e, event_uuid=ev_uuid, org=org, permalink=permalink_of(e),
            cve_ids=cve_ids_of(e), technique_ids=technique_ids_of(e),
            technique_names=technique_names, entity_tags=entity_tags_of(e),
            guidance=guidance_of(e) or {},
        )
        files[f"{ev_uuid}.json"] = serialize(doc)
        manifest[ev_uuid] = manifest_row(doc)
        for a in doc["Event"]["Attribute"]:
            digest = hashlib.md5(a["value"].encode("utf-8"), usedforsecurity=False).hexdigest()
            hash_rows.append(f"{digest},{ev_uuid}")
    files["manifest.json"] = serialize(manifest)
    files["hashes.csv"] = "".join(f"{r}\n" for r in sorted(set(hash_rows)))
    return files
