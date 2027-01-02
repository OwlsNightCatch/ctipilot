# The intelligence pipeline: data model (normative)

This document is the single normative specification of the content model:
per-finding **entries** (one living record per finding, with a dated
changelog), the **entity registry**, and per-run **run records**. Every
producer (the run prompts and the tools they call) and every consumer
(`site/build.py`, `tools/check_run.py`, the verifier agents) implements
exactly this contract. If code and this document disagree, this document
wins and the code is the bug.

Two routines write the store: the intel run (`prompts/cti-run.md`, any
cadence) and the weekly quality audit (`prompts/quality-audit.md`). A
finding has exactly **one** entry for its whole life: developments,
corrections and improvements are appended to that entry as timestamped
`updates[]` changelog records with matching body sections, and an update
with a change line returns the entry to the live brief. See § Entry
lifecycle.

## Why this model exists

The product is a **pipeline**, so that intelligence does not wait for a
daily brief: the run prompt (`prompts/cti-run.md`) can fire any number of
times per day, each fire publishes only the *new* verified signal since the
previous fire as individual entry files, and the "brief" is a **rendering**
over a reader-chosen time window (default: last 24 h). Because every finding
is a standalone file with complete structured metadata, downstream automation
(sector feeds, entity timelines, trend analytics) consumes the pipeline
directly, without scraping Markdown. Consumers poll the feeds and data files.
The repository calls no outside system for them.

Two properties are non-negotiable:

1. **More runs must not mean more content.** Entry volume is governed by a
   strict relevance/actionability gate (see § Relevance discipline), not by a
   numeric target or ceiling: the rolling-24-hour window carries exactly the
   entries that clear that gate, however few or many that is. Firing more
   often changes latency, never volume — dedup guarantees a re-scan of the
   same window republishes only the new delta. A run that finds nothing new
   publishes nothing but its run record — that is a healthy outcome.
2. **Everything published passed the same gates** — two-source
   verification, fake-news guard, URL truth, taxonomy validation, the
   mechanical self-check, and the adversarial verifier loop.

## Repository layout

```
entries/YYYY-MM-DD/<slug>.md   # one finding per file; folder = UTC date of discovered_at
entries/README.md              # short contract pointer (this file is normative)
entities/registry.yaml         # global entity registry: actors, campaigns, malware, tools, incidents, reports
entities/README.md             # registry contract pointer
attack/enterprise-attack.json  # pinned MITRE ATT&CK release (see § The ATT&CK layer)
attack/README.md               # ATT&CK dataset contract + update procedure
runs/YYYY-MM-DD/<run-id>.md    # one run record per fire: frontmatter = telemetry, body = verification notes
runs/README.md                 # run-record contract pointer
retros/YYYY-MM-DD/<run-id>.md  # one retrospective per intel fire and audit (§ Run retrospectives)
retros/dispositions/<by>.yaml  # decisions on retro suggestions, one file per deciding run or session
state/cves_seen.json           # flat fast-lookup CVE index
state/source_health.json       # source accessibility snapshots
state/warning_acknowledgments.json  # audit-reviewed ledger of settled-history check_run.py WARNs
state/coverage_backlog.md      # verified-but-unpublished items every fire re-gates
threat-model/                  # requirements, events and scenarios, one file each (§ Threat model)
state/cves/                    # one row for every CVE, files by day of publication (§ Vulnerability rows)
state/cve_facts/               # the scores, products and ranges of a CVE, one line each, beside its row (§ Facts of a CVE)
state/cve_stream.json          # leads and due findings of the last 14 days, and what became of each (§ Vulnerability stream)
state/cve_history.jsonl        # what a fire decided about each CVE, and what brought it back (§ CVE history)
state/threat_model.json        # the audits' threat model snapshots and expiring pins (§ Threat model)
state/legacy_review.json       # the entries that carry the label "not re-verified" (`pending`), and the audit's queue of high
                               # and critical entries of July to September 2026 no audit read claim by claim (`unaudited`)
state/watch_snapshots.json     # the newest snapshot of each watched page, as hashes (§ What work/ keeps)
state/claim_readings.json      # who read each claim ok, against which text of its page (§ What work/ keeps)
state/threat_memory.json       # when a fire last searched a name or asked a question (§ What work/ keeps)
state/audit_results.json       # audits: verdicts without a count, settled claims sampled, claims no pass has read (§ What work/ keeps)
sources/sources.json           # curated source list
work/<run-id>/                 # per-run forensic artefacts of the last 14 days (§ What work/ keeps)
site/content_model.py          # THE shared parser/loader/validator for entries, registry, runs
site/threat_landscape.py       # ranks the threat model's landscape from the entries (§ Threat model)
site/product_classes.yaml      # product class vocabulary: what kind of technology a product is
```

## Run identity — multiple runs per day

```
run_id = <YYYY-MM-DD>T<HHMM>Z-<fire>      fire ∈ { intel, audit }
e.g.     2026-07-03T0412Z-intel           runs/2026-07-03/2026-07-03T0412Z-intel.md
```

- UTC, minute precision. Lexically sortable. Deterministic: a same-minute
  retry computes the same `run_id` and updates the same record in place.
- The suffix names the **fire type** and the frontmatter `kind` carries the
  same value: `intel` or `audit` (`content_model.ACTIVE_RUN_KINDS`).
  `check_run.py` FAILs a new record of another kind. The parser still reads
  the 21 stored records of kind `weekly`, whose routine no longer runs.
  Consumers distinguish run types by `kind`; the run-id suffix stays as the
  human-readable mirror.
- `work/<run-id>/` uses the identical string.
- The oldest run records have other ids (`2026-07-03-04ba8283`,
  `2026-W26-b78503e7`). Consumers treat `run_id` as an opaque sortable string
  and read timing from the frontmatter, never by parsing the id.

## Entry files — the atomic intelligence unit

Path: `entries/<YYYY-MM-DD>/<slug>.md` where the folder date is the UTC date
of `discovered_at` and `<slug>` is kebab-case, `[a-z0-9-]`, ≤ 60 chars,
unique within the day. The **entry id** is path-derived:
`<YYYY-MM-DD>/<slug>` (e.g. `2026-07-03/coolify-cve-2026-34038-rce`).
There is no `id` frontmatter field — the path is the identity.

**One entry per finding, for the finding's whole life.** The entry is the
single living record of the finding: a later run (an intel fire or the
quality audit) that learns something new about it, finds an error in it, or
can make it more precise **edits this same file** — appending a dated
`updates[]` changelog record and a matching `## <Type> — <at>` body section,
bringing the frontmatter to the current truth, and (for a material new
development, a `type: update` record) moving `updated_at`.
There is never a second entry for the same finding, and there is never a
silent edit: every change is a record the reader and the gate can see.
Three things never change once published — the entry id/path,
`discovered_at` (first publication) and `run_id` (the originating fire).
Full contract: § Entry lifecycle.

### Frontmatter — strict YAML subset

The frontmatter block is parsed by `site/content_model.py` (stdlib-only —
no PyYAML). It accepts a strict subset of YAML: 2-space indentation, no
tabs, no flow style except `[]` / inline `[a, b]` lists of plain scalars,
`- ` list items (scalar or mapping, which may hold a list of mappings in turn, as `cves[].affected_ranges` does), one level of nested
mapping for block fields, `>`/`|` block scalars, `null`/`true`/`false`
literals, full-line comments only. Producers MUST stay inside this subset;
`tools/check_run.py` fails the commit on anything the parser rejects.

```yaml
---
schema: 1
kind: vulnerability            # see § Kinds
title: "CVE-2026-34038, Coolify: authenticated command injection to RCE (CVSS 9.9)"
headline: "Coolify ships an emergency fix for a CVSS 9.9 authenticated command-injection RCE"
summary: >
  At most 45 words. The first sentence stands alone (at most 30): what
  happens, and to whom. It is the entry's row on the live brief. Then who is
  exposed and what to do. Also the feed description and the notification text.
discovered_at: "2026-07-03T04:21:09Z"   # UTC moment the finding was FIRST published — never changes
updated_at: null               # == `at` of the last NON-INTERNAL `type: update` record; null while there is
                               # none (corrections, improvements and internal records never move it).
                               # The latest of discovered_at, updated_at and the `at` of a correction that
                               # returned the entry is its activity moment. The live
                               # brief sorts by the feed moment (§ Entry lifecycle)
event_date: "2026-07-02"                # date of the underlying event / primary publication
run_id: 2026-07-03T0412Z-intel          # the ORIGINATING fire — never changes; updating runs appear in updates[]
priority: high                 # critical | high | notable | routine — see § Priority
immediate_action: null         # or the block below — presence ⇔ priority: critical
# immediate_action:
#   title: "Patch Coolify to ≥ v4.0.0-beta.469 now"
#   action: >
#     At most two sentences and 45 words: the situation, and the first step
#     with its fixed version or update name.
tags: [vulnerabilities, rce, patch-available]   # taxonomy themes ∪ nexus
regions: [global]              # taxonomy regions
sectors: [technology]          # taxonomy sectors (may be empty)
entities: []                   # registry keys, e.g. [actor:shinyhunters, campaign:fortibleed]
techniques: []                 # MITRE ATT&CK ids the sources support (T####[.###]) — the
                               # CANONICAL mapping surface (active ids per the pinned
                               # attack/enterprise-attack.json); every id must name a behavior
                               # a cited source supports and the body does not contradict
                               # (inline T-ids only where essential); [] when the entry maps none
affected_products: []          # official product names ("Vendor Product" strings — what an
                               # alert or asset inventory would name); [] when not
                               # product-specific
cves:                          # [] when the entry carries no CVE
  - id: CVE-2026-34038
    cvss: "9.9"                # the base score alone, quoted, from a cited page. null when no record scores it ("n/a" and annotated values stand on old entries only, the site outputs the leading score)
    cvss_version: "3.1"        # the version of that score, quoted: "4.0", "3.1", "3.0" or "2.0". On entries
                               # null without a score (`cvss-version` WARNs). The site shows
                               # it as "CVSS 3.1: 9.9"
                               # `epss` stands on old entries only: a FIRST.org probability in [0, 1]. New entries carry
                               # none, because the value changes daily. `cve-epss` checks the range where
                               # an older entry has one
    type: rce                  # taxonomy cve_types
    vector: zero-click         # taxonomy cve_vectors
    auth: post-auth            # taxonomy cve_auth
    status: [patch-available]  # taxonomy cve_status
    affected: "≤ 4.0.0-beta.462"   # the reader's text, in the vendor's words
    fixed: "4.0.0-beta.469"
    affected_ranges:           # the same boundaries as data. On entries first published by a fire of
                               # v4.172 or later, never added to an older one. [] when no cited
                               # page states a clear range
      - product: "Coolify"     # a name of affected_products[], as written there
        introduced: "0"        # "0": from the first version
        fixed: "4.0.0-beta.469"    # the first version without the flaw, or `last_affected`, the
                               # last version with it. Never both, neither for an open range.
                               # `scheme` is optional, as on a facts line of a CVE
    fixed_versions: ["4.0.0-beta.469"]   # every first fixed version once, [] when none is stated
    ranges_complete: true      # false when a range is missing, cut or bound to a condition
sources:
  - url: "https://github.com/coollabsio/coolify/security/advisories/GHSA-qqrq-r9h4-x6wp"
    publisher: "coollabsio GHSA"
    date: "2026-07-02"
    role: primary              # primary | corroborating — first source is the most primary
closed_sources: []             # [{title, provider, date, ref}] — intel/ drop citations, never URLs (no TLP gate)
evidence:                      # quotes binding claims to fetched sources — quote is ALWAYS English
  - quote: "An authenticated remote command injection vulnerability (CWE-78) in Coolify…"
    publisher: "coollabsio GHSA"
    source_url: "https://github.com/coollabsio/coolify/security/advisories/GHSA-qqrq-r9h4-x6wp"
                               # the page the quote is from — expected on every web-sourced
                               # quote (the gate's quote-literal check searches it first)
  - quote: "first reported a data leak on 7 August (translated from German)"    # non-English source:
    original: "erstmals am 7. August einen Datenabfluss gemeldet"               # quote = marked English
    publisher: "Der Tagesspiegel"                                               # translation; original =
                                                                                # verbatim source text (the
                                                                                # verifier greps THIS)
verification: multi-source     # multi-source | single-source | single-source-national-cert |
                               # single-source-victim | contradicted
sourcing_note: null            # human clause, e.g. "victim-own SEC 8-K disclosure carve-out"
confidence: high               # high | medium | low: the composer's overall word, no defined scale (§ Field semantics)
rule_advisory: null            # only on kind vulnerability: a rule about the organization's products admitted it (§ Rule advisory)
rule_admission: null           # a rule about any CVE admitted this entry (§ Rule admission)
references: []                 # entry ids this entry builds on (a distinct finding that shares a CVE
                               # with an older entry MUST list it here — the explicit, gate-checked
                               # statement that it is not a duplicate; see § Dedup)
requirements: []               # optional: ids of the threat model questions (PIR-…, RFI-…) this entry answers
deep_dive: false               # true ⇒ this entry IS the deep-dive treatment
deep_dive_category: null       # taxonomy-free rotation slug when deep_dive: true (see prompt)
org_triage: null               # or {category: P1, rationale: "…"} on triage-kind entries when a scheme is defined
classification:                # NATO Admiralty code. Vulnerability is a triage kind: it carries
  reliability: A               # org_triage + classification: null ONLY while the profile configures a
  credibility: 1               # triage scheme; with none configured (the shipped profile) it carries
                               # this block like every other kind, e.g. {reliability: B, credibility: 2}
                               # reliability A–F (of the sourcing) + credibility 1–6 (of the item),
                               # assessed independently — config/org-profile.yaml `classification:`.
surface_hit: false             # true only when the entry is in because it names something of the profile's
                               # attack_surface
actions: []                    # imperative, entry-specific defender actions (strings) — feed § Action Items
updates: []                    # the changelog — append-only, oldest first (§ Entry lifecycle):
# updates:
#   - at: "2026-07-05T04:40:12Z"          # UTC; > discovered_at and > the previous record's at
#     run_id: 2026-07-05T0410Z-intel      # the fire that made the change
#     type: update                        # update | correction | improvement
#     summary: >                          # 1–3 self-contained sentences: what changed and why —
#       CISA added CVE-2026-34038 to KEV on 2026-07-04; status moved to exploited.   # the history row
#     change:                             # returns the entry to the feed: on an `update`, and on a
#                                         # `correction` only as § The change line says
#       kind: exploited                   # exploited | priority | fix | withdrawn | action | affected | check
#       line: "Exploited since 2 July. Patch today."   # at most 25 words, no citation
#     fields: [cves, priority, summary]   # optional: frontmatter fields changed in place ("body" for
#                                         # an edit to the main analysis)
#     merged_from: null                   # the entry id(s) folded into this one by
#                                         # tools/fold_entries.py (a list, on old records one id)
migrated_from: null            # the daily brief an old entry came from. New entries: null
---

Body: the main analysis in Markdown, followed, when the entry has been
updated, by one `## <Type> — <at>` section per non-internal `updates[]`
record, in the same order (§ Entry lifecycle). Inline source links at the
point of claim (`([Publisher, YYYY-MM-DD](URL))`). A citation also vouches
for the uncited sentences before it in its paragraph or labelled line.
A short narrative says how the attack works and where it stands, as
observable behavior in vendor-neutral terms with platform artifacts as
examples, so that an analyst or a triage agent can match an alert against
it. ATT&CK mappings live in `techniques[]`. Then the labelled lines the
sources support, in this order: `**Exposure:**`, `**Detection:**`,
`**Triage:**` (only with an honest benign-lookalike discriminator) and
`**Defender takeaway:**` (optional beside `actions[]`). A deep dive adds a
closing `## Depth` part. No IOCs, no vanity metrics, English only. Every part
has a word bound (§ The word budget). On an entry of a fire from v4.171 on,
`**Detection:**` is a list below the label, each item `- <Class>: <sign>`
with its citation, the class a value of `telemetry_classes` in
`site/taxonomy.yaml`. An item may carry one fenced block of detection code
directly below it, the only fenced block in an entry (§ Detection code).
```

### Field semantics and hard rules

- **`title`**: one line, ≤ 160 chars (the gate WARNs above 160 on a new entry or a title this fire lengthened): the CVE or name, vendor and product, the flaw or event, CVSS for a vulnerability. Versions, exploitation status and counts live in `summary`, `headline` and the body. Lists, feeds, graph labels and the entry page heading show it, the live brief's cards show `headline`.
- **`headline`** — bold-lead TL;DR headline, ≤ 120 chars (the gate WARNs above 120 on a new entry; 160 is the parser's hard limit), no trailing period.
- **`summary`** — the load-bearing standalone digest. Never empty.
- **`discovered_at`** — the moment *this pipeline* first published the
  finding, set once, never backdated, never changed by an update. The folder
  date MUST equal its UTC date.
- **`updated_at` / `updates[]`** — the entry's changelog (§ Entry
  lifecycle). `updates[]` is append-only, oldest first; `updated_at` MUST
  equal the `at` of the last non-internal `type: update` record (null while
  there is none: corrections, improvements and internal records never move
  it). The entry's
  **activity moment** is the latest of `discovered_at`, `updated_at` and the
  `at` of a correction that returned the entry (§ The change line)
  (`content_model.entry_activity_ts`). It orders the briefbook, the feeds
  and the coverage index. The live brief uses the **feed moment**
  (§ Entry lifecycle), which a quiet update does not move.
- **`event_date`** — recency anchor of the underlying event: the publication
  date of an advisory or report, the incident's date where the primary gives
  one, never a later article's date (PD-6, PD-7). Drives staleness checks,
  while `discovered_at` drives windows.
- **`entities`** — every value MUST resolve to a key in
  `entities/registry.yaml`. New entities are added to the registry in the
  same commit. Never invent a second key for a known entity — check aliases.
- **`cves[]`** — one record per CVE, always with `type`/`vector`/`auth`/
  `status` from the taxonomy. Multi-CVE items carry one record per CVE.
  Axis semantics: `vector` encodes the victim-interaction requirement (`zero-click` = attacker-
  initiated, no victim interaction — independent of auth state), `auth`
  encodes the authentication precondition; an authenticated, no-interaction
  bug is correctly `vector: zero-click` + `auth: post-auth`.
  **Structured versions.** `affected` and `fixed` are text for a reader. A
  row of an entry first published by a fire of v4.172 or later also carries
  the versions as data, for a machine that matches an inventory:
  `affected_ranges[]`, `fixed_versions[]` and `ranges_complete`, always the
  three together. A range is `{product, introduced, fixed}` or `{product,
  introduced, last_affected}`, with the keys of a CVE's facts line
  (§ Facts of a CVE, [0084](adr/0084-the-facts-of-a-cve-stand-in-a-store-beside-the-rows.md)):
  `product` is one of the entry's `affected_products[]` verbatim (the build
  resolves it to the `product:` key, the entry stores none), `introduced` is
  the start the page states, `fixed` is the first version without the
  flaw and `last_affected` the last version with it. A range has one end or
  none (an open range, no fix yet), and `scheme` is optional. One single
  affected version has the same `introduced` and `last_affected`.
  **A range needs a start that the page states.** `introduced` is `"0"`
  only where the page gives the bound for the product without naming a
  branch ("all versions before 41.3"). A bound for a branch whose start the
  page does not state ("11.x before 11.2.3", "the 42 train before 42.2")
  gives no range: its fix goes into `fixed_versions`, and `ranges_complete`
  is `false`. A start is never computed and never written as a pattern
  (`"11.x"` FAILs). About a quarter of the `affected` texts on file are
  bounds per branch without a start, so a consumer often gets fixed
  versions and no range. An empty `affected_ranges` with `ranges_complete:
  false` then says that the reader's text holds the boundary, never that no
  version is affected
  ([0085](adr/0085-new-entries-carry-their-versions-as-data-and-a-fire-says.md)). Every version
  is one quoted string as the cited page prints it: an unquoted `42.10` is
  the number 42.1, so a YAML number FAILs, and so does an unquoted version
  that another YAML reader takes as a date or a number (`2024-06-01`,
  `1:2`). The values are transcribed from
  the cited page and never computed. A range rests on a cited advisory,
  never on the CVE record, and a fixed version may rest on either
  ([0055](adr/0055-the-cve-record-may-be-cited-for-fixed-versions-and.md)).
  What no cited page states stays empty: `[]`, `[]` and `ranges_complete:
  false`. `ranges_complete: true` says that the ranges hold everything the
  cited page says about affected versions, and needs at least one. It is
  `false` when a range is missing, when a version table stayed on its page,
  or when a condition limits who is affected: the condition, "no fix
  planned" and every other word stay in `affected` and `fixed`. It never
  says that a version outside the ranges is safe. The keys are one claim
  with their row for the verifier. A row without the keys says nothing: no
  entry from before them gets them, and `entry_record.py` and the gate
  refuse a backfill.
- **`techniques[]`** — the entry's MITRE ATT&CK technique ids, validated
  against `T####`/`T####.###` (format — FAIL) and against the pinned
  ATT&CK dataset `attack/enterprise-attack.json` (existence + lifecycle:
  FAIL on the run's own entries, WARN store-wide; see § The ATT&CK layer). This is the **canonical mapping
  surface**: the machine retrieval layer for alert-triage consumers
  (given an alert mapped to a technique, the matching entries are a field
  lookup), and the sole input to the derived entity/CVE TTP profiles, the
  `/attack/` matrix and the Navigator-layer exports — a technique missing
  here is invisible to all of them. Use active ids only (revoked ids
  resolve forward via `revoked_by`, but new entries reference survivors).
  Every id must name a behavior a cited source supports and the body does
  not contradict: the mapping follows the sources, not the length of the
  prose, so a short entry maps a source-stated chain as completely as a long
  one. Inline T-ids in the body appear only where essential, and a bare ID
  list in prose is a defect. An id no cited source supports is a
  hallucination. A `threat`/`incident`/`vulnerability` entry never ships
  with an empty mapping (FAIL), except a `routine` incident whose victim is
  in the constituency (the profile's home region and sector) and whose
  sources state no behavior at all: the incident floor keeps it
  rather than drop it or invent an access vector. An `outage` always has an
  empty mapping. Entries older than this field carry their mappings as in-prose T-ids only; consumers derive
  their effective set via `content_model.entry_technique_ids` (frontmatter
  ∪ dataset-known prose ids) — the tail is not bulk-rewritten, so that
  derivation path stays.
- **`affected_products[]`** — official vendor product names as plain
  strings (`"Citrix NetScaler ADC"`, `"Adobe ColdFusion"`), the names an
  alert, asset inventory, or CMDB would carry. Generalizes the CVE-only
  `affected`/`fixed` version fields to campaign/threat entries; empty when
  the entry is not product-specific.
- **`sources[]`** — ≥ 1 unless `closed_sources` is non-empty. First entry is
  the most primary, `role: primary` (PD-12: the vendor advisory, CERT
  advisory, research post, regulator filing or victim disclosure is the
  substance and news is discovery, and for a CVE the order is vendor advisory >
  national CERT > ENISA EUVD > researcher write-up > aggregator, and NVD and
  MITRE per-CVE pages are never cited). Homepage / listing / category / per-CVE-database URLs
  are FAIL-blocked (the pattern list is in `tools/check_run.py`), with one
  exception
  ([0055](adr/0055-the-cve-record-may-be-cited-for-fixed-versions-and.md)): the
  page `https://www.cve.org/CVERecord?id=CVE-…` may stand in `sources[]` for
  **fixed versions and workarounds only**. Its role is `corroborating`, the
  entry has another source that is primary, and the CVE id in the address is
  one of the entry's `cves[]`. An entry first published before v4.163 may not
  cite it, also when a later fire updates it. It never counts toward the
  two-source rule or `multi-source`. NVD pages, `cve.mitre.org` and the API
  addresses of both stay blocked. The gate checks these conditions. The
  verifier checks what the citation supports: a claim that cites the CVE
  record for anything else is a finding.
- **`closed_sources[]`** — `{title, provider, date, ref}`, a closed document
  the entry rests on, cited without a link. It traces to a file under
  `intel/<date>/` whose name holds the `ref`, which the verifier reads as
  ground truth (the gate check `closed-source` WARNs without one). Two things
  put a file there ([`intel/README.md`](../intel/README.md)): the operator's
  script drops a document, or a fire writes what an entry cites from the
  answer of an intel provider, as `provider-<id>-<ref>.md` with the fire's
  id under `run` in its front matter, which tells it from a drop
  ([0086](adr/0086-an-intel-provider-is-named-in-the-profile-and-asked-over-mcp.md)).
  A provider is closed source intelligence behind an MCP server, named in
  `intel_providers` of `config/org-profile.yaml`, empty as shipped. The agent
  that asks writes each call to `work/<run-id>/providers/calls.tsv` and each
  answer it uses to a file beside it, and the main agent copies the cited
  ones to `intel/`. The provider's default reliability letter is the default
  for an entry that rests on it alone. A query carries a CVE id, a product, an
  actor or a technique, and nothing of the organization's own systems, people
  or cases. No indicator of an answer reaches an entry, and a provider that
  fails never stops a fire.
- **`evidence[]`** — required when any CVE `status` includes `exploited` and
  on every `immediate_action` entry. Each quote must be a verbatim substring
  of a page fetched this run, attributed to a listed source's publisher.
  **English-only:** a non-English
  source is quoted as a marked English translation in `quote` ("… (translated
  from German)"), with the verbatim source-language text in the optional
  `original` field — the verification surface. The renderer shows only
  `quote`; reader-facing prose quotes the same way and never carries
  untranslated non-English text.
- **`verification`/`sourcing_note`** — renderers show the `single-source*` values as badges.
  `multi-source` says that a second party observed or assessed the finding
  itself. Credibility 2 says "not independently confirmed", so the two do not
  stand together on a new entry (`source-label` WARNs).
- **`confidence`** is the composer's own word on the entry as a whole: `high`,
  `medium` or `low`. No prompt and no tool defines what separates the three,
  so the field has no scale of its own. It is not the Admiralty credibility:
  that digit rates how well the reported information is confirmed, on six
  defined steps, and it is one half of the entry's rating. `check_run.py`
  only checks that the value is one of the three, and the entry page shows it
  in the part "Rating". A missing field counts as `high`. Nothing else reads it: no
  filter, feed, data file or export.
  The `confidence` of a STIX report comes from the credibility digit, not from
  this field. A consumer that weighs an entry uses `classification` and
  `verification`.
- **No second entry.** The gate FAILs a non-null `update_of`: developments and corrections are `updates[]` records on the existing
  entry, never a second entry. (A long-running campaign's routine drip is
  consolidated, typically about one update record a week; every material
  development ships when it lands.)
- **`references[]`** — entry ids this entry builds on. It is also the
  explicit dedup statement: a genuinely distinct finding whose `cves[]`
  intersect an existing entry's MUST list that entry here, or the gate
  FAILs the new entry as a duplicate (§ Dedup across runs).
- **`requirements[]`** (optional): ids of the requirements in `threat-model/requirements/`
  the entry answers. It never changes the entry's relevance, priority or
  sourcing, and each id must name an existing record.
- **`actions[]`** — only actions derived from this entry's own content,
  held to the do-now bar (`prompts/cti-run.md` Phase 4 § `actions[]`):
  concrete, self-contained, start-now tasks — never generic advice, never a
  restatement of the body's detection/hardening guidance. **Empty is the
  normal case for many entries.** The rendered brief's § Action Items is the
  union over the window, so every marginal action dilutes it for the reader.
- **`migrated_from`** — non-null marks an entry made from an old daily brief. Such entries
  may carry placeholder `evidence[]`, empty `entities`/`actions`/
  `techniques`, and news-register bodies; **machine consumers (triage
  agents, exporters) should treat `migrated_from != null` as a
  lower-fidelity tier** and prefer native entries when both cover a topic.
  An audit may lift a migrated entry through an `improvement` record like
  any other entry; the provenance flag itself never changes.
- **`org_triage` / `classification`** — every entry carries exactly one
  classification scheme, selected by kind. Triage kinds
  (`classification.triage_kinds` in `config/org-profile.yaml`, default
  `vulnerability`) carry `org_triage: {category, rationale}` and
  `classification: null` **only while the profile configures a triage
  scheme**; with none configured (the shipped profile) they carry the
  Admiralty block like everything else. Every other kind carries the NATO Admiralty
  `classification: {reliability, credibility}` (letter A–F for the sourcing,
  number 1–6 for the item, assessed independently) and `org_triage: null`.
  Both schemes and the kind split are config-driven; the gate FAILs an
  out-of-vocabulary code and the verifier flags mis-placement (F16 / F17).
  There is no TLP gate anywhere — everything under `intel/` is processable.
- **`priority` + `immediate_action`** — see next section.

### Priority — the notification surface

| value | meaning | rendering |
|---|---|---|
| `critical` | "stop reading and act now", an extremely high bar on purpose | first group of the live brief and of the day page, `immediate_action` REQUIRED, the operator's notification, once a channel is in use (below) |
| `high` | leads the window: a reader with one minute must see it | second group |
| `notable` | standard item | third group |
| `routine` | hygiene a responder still acts on, held short (incl. the incident floor for a constituency incident whose sources state no behaviour) | last group |

`priority: critical` ⇔ `immediate_action` present (both directions —
enforced by `tools/check_run.py`). The bar for `critical` is ALL of: newly
disclosed or newly weaponised; actively exploited right now or mass
exploitation imminent / campaign underway with confirmed impact; defender
action time-critical to the hour or day. Criticals are rare *by
construction* — that bar is extreme, not because a count caps them. Two
`critical` entries in a rolling 24 h is legitimate only when each
independently clears every element of the bar.

`tools/publish_run.py live` builds the operator's notification for a critical
entry the run published or raised, from the title, the title of
`immediate_action` and the entry's address. The agent sends it, and the run
record stores the outcome (`publish_notifications`, § Run records). **The channel
is not in use yet:** while `deployment.notify` in `config/org-profile.yaml` is
empty, `live` says so in one line, writes no row, and nothing is sent. There is no
other push: every other consumer polls the feeds and data files.

### Kinds: what a finding is about

The pages group findings by priority and show the kind as a label and a filter.
The section names below group the body of an item in the daily feed (`feed.xml`).

| `kind` | section of the daily feed (`content_model.KIND_DAILY_SECTION`) | writable |
|---|---|---|
| `threat` | § Active Threats, Trending Actors, Notable Incidents, Outages & Disclosures | yes |
| `incident` | § Active Threats (incident / disclosure flavour) | yes |
| `outage` | § Active Threats: a service failed and no cited source states an attack. `techniques: []`, no actor, campaign, malware or tool key, the tag `outage` ([0065](adr/0065-an-outage-without-an-attacker-has-a-kind-of-its-own.md)). It never counts as an attack in the threat model, the hunt list or the ATT&CK pages | yes |
| `vulnerability` | § Trending Vulnerabilities | yes |
| `research` | § Research, Reports & Policy | yes |
| `annual-report` | § Research, Reports & Policy (one-time treatment per PD-9) | yes |
| `policy` | § Research, Reports & Policy — a regulatory action or deadline with a transferable obligation for the constituency (PD-11 c) | yes |

`check_run.py` FAILs an entry of any other kind. Orthogonal flags
move an entry in that feed: `deep_dive: true` ⇒ § Deep Dive (and not
its kind section); an entry with a changelog record dated inside the
day additionally appears in § Updates to Prior Coverage
(rendered from that record — see § Rendering).

## Entry lifecycle — one living entry per finding

A finding is published once and then **maintained in place**. The same
file carries the original analysis, every later development, every
correction and every improvement, each as a dated, attributed changelog
record. A reader, human or triage agent, opens one URL and sees the current state of the finding *and* how
it got there. An update that changes what a defender does returns the entry to
the live brief with one line that says so, on an entry older than 30 days only
when it is newly exploited, raised or its fix is withdrawn. So does a correction
that moves a task or the priority of a critical or high entry at most 30 days
old. Every other record is quiet.

### The changelog record

```yaml
updates:
  - at: "2026-07-05T04:40:12Z"      # UTC; strictly later than discovered_at and than the previous record
    run_id: 2026-07-05T0410Z-intel  # the fire that made the change — resolves to a run record
    type: update                    # update | correction | improvement (vocabulary below)
    summary: >                      # what changed, self-contained, taken from the section's first
      …                             # sentence: the text the entry's history, the day page's § Updates
                                    # and the feed item show
    change:                         # the change line that returns the entry to the feed: on a
      kind: fix                     # non-internal `update`, and on a `correction` only as
                                    # § The change line says
      line: "…"                     # at most 25 words, plain text, no citation
    fields: [cves, priority]        # optional: the frontmatter fields this record changed in place;
                                    # "body" when the main analysis itself was edited (corrections)
    internal: false                 # optional: true = a pipeline-internal fix (metadata /
                                    # frontmatter hygiene, structured-field corrections with no
                                    # reader-facing delta). It never shortens an entry for its
                                    # length: nobody does (docs/adr/0066).
                                    # Internal records have NO body section,
                                    # are never rendered anywhere on the site, and never move
                                    # updated_at — the changelog documents them for the operator only
    merged_from: null               # optional: a list of the duplicate ids tools/fold_entries.py
                                    # folded into this record (on old records one id)
updated_at: "2026-07-05T04:40:12Z"  # == at of the last `type: update` non-internal record; null when none
```

Every **non-internal** record pairs **1:1, in order, by `at`** with a body
section headed exactly `## <Type> — <at>` (`Update`, `Correction` or
`Improvement`, an em dash, the record's `at` verbatim —
`content_model.update_section_heading`); an `internal: true` record has no
section. The section carries the **delta only**, inline-cited like any other
prose, never a recap of the entry — and never pipeline internals: field
names, run mechanics and record-keeping narration ("this entry's cves[]
record carried …") do not belong in reader-facing text; a change with
nothing to tell the reader is an internal record. The main analysis is
everything above the first such heading and must remain a complete,
readable entry on its own.

**Only `type: update` moves `updated_at`.** It mirrors the last non-internal `type: update` record and is
`null` when the entry has none. A `correction` or `improvement` changes the
entry in place, and its section renders on the entry page and in the day
page's § Updates. A correction that returns its entry to the brief (§ The
change line) does not move `updated_at` either: the site reads the record's
`change` and its `at`.

| `type` | when | what changes |
|---|---|---|
| `update` | a **material new development** on the finding — new actor, victim, CVE in the chain, patch shipped, exploitation-status change (incl. a KEV listing of a not-yet-exploited CVE), confirmed law-enforcement action | the section states the development; the frontmatter moves to the **new current state**: `cves[].status`/`fixed`, `affected_products`, `entities`, `techniques`, `tags`, `actions[]` (replace, never accumulate — the list is the *current* do-now set), and `priority`/`immediate_action` when the bar changes in either direction; `headline`/`summary` are revised only when a reader who sees only the summary must now know something different (e.g. now exploited) |
| `correction` | the entry **stated something wrong** — a claim its source does not support, an inverted mechanism, a wrong version/date/score/id, a mis-attributed quote | the wrong statement is **fixed where it stands** (frontmatter and/or body — `fields` names them, `"body"` included) so the entry never asserts something known to be false, AND the section records what was wrong, what is right, and the ground-truth source. The reader can see both the corrected text and the correction note; git carries the exact diff |
| `improvement` | precision or depth added **without reversing a claim** — a second independent source, a technique mapped that the body already described, a `**Triage:**` line the mechanism supports, a fixed version stated to vendor precision, a Background paragraph | the section states what was added and on what basis; touched frontmatter listed in `fields` |

Rules, all enforced by `tools/check_run.py` (`entry-updates`, `silent-edit`, and `entry-schema` for the record shape, the section pairing and the `updated_at` mirror) unless noted:

1. **Provenance never moves.** The entry id/path, `discovered_at`, `run_id`
   and `migrated_from` are never edited. Folder date == `discovered_at` date
   forever, whatever `updated_at` says.
2. **No silent edits.** Every change to a published entry's file — any field,
   any prose — ships with a changelog record whose `run_id` is the editing
   fire. At the gate, an entry modified in the working tree relative to
   `HEAD` that carries neither `run_id == <this run>` (new) nor an
   `updates[]` record with `run_id == <this run>` FAILs (`silent-edit`).
3. **One record per fire per entry.** A fire that changes an entry in
   several ways writes one record covering all of them; two fires write two
   records. Records are append-only and strictly increasing in `at`; a
   record is never edited or removed by a later fire — the changelog is
   the audit trail. The entry's *content* carries no such immutability:
   a later fire may revise the
   frontmatter, the main analysis, and the text of earlier `## <Type> —
   <at>` sections alike — a wrong earlier update is fixed where it stands —
   provided the fire's own record cleanly declares the change (a further
   `correction` record whose `fields` name what moved, `body` included).
4. **Sources travel with the change.** A section's inline citations are
   `sources[]` records like any other claim's — new sources are appended to
   `sources[]` (the first record stays the original primary), new verbatim
   quotes to `evidence[]`. The verifier reads the whole entry and checks the
   new section and every changed field against them.
5. **The main analysis stays current.** An `update` that supersedes a
   statement in the main analysis (a "no patch" claim after the patch
   shipped, "PoC only" after exploitation) edits that statement too — a
   minimal, `fields: [body]`-declared edit — so the entry never contradicts
   itself; the section explains the change. Developments are never
   *absorbed* into the analysis silently: the section is where the reader
   learns what happened when.
6. **Who may update.** Any intel run (its own dedup decision, PD-8) and the
   quality audit (soundness corrections, completeness improvements).
7. **Cadence discipline.** A long-running campaign's routine drip is
   consolidated, typically about one `update` record a week, and every
   material development ships when it lands; bookkeeping
   that changes nothing a reader would act on (a `cisa-kev` flag on a CVE
   the entry already calls exploited) is never a reader-facing record. That
   flag is still written, through one internal record
   (`tools/entry_record.py kev-tag`), because `data/cves.json` and the site's
   KEV filters read it.

#### The change line

`updated_at` says when the finding last moved. The **feed moment** says when
it last changed what a defender does: the later of `discovered_at` and the
last record that carries `change`
([0042](adr/0042-an-update-returns-to-the-feed-only-with-a-change-line.md)).
The live brief sorts and windows by it. An `update` without `change` is
**quiet**: it shows in the entry's history, in the closed list under the feed
and on `/changes/`.

| `change.kind` | The record's own diff must show |
|---|---|
| `exploited` | a CVE not marked exploited before gained `exploited` or `cisa-kev`, or an entry without one gained the tag `actively-exploited` |
| `priority` | the priority went up |
| `fix` | `cves[].fixed` or the patch status moved |
| `withdrawn` | a CVE that had a fix has another `fixed` text or lost `patch-available`. The composer declares that the vendor withdrew the fix or reissued it because the earlier one did not hold, and the verifier checks it |
| `action` | `actions[]` or `immediate_action` moved |
| `affected` | `cves[].affected`, `affected_products` or the home region moved, or five words of the Exposure line |
| `check` | five words of the Detection or Triage line moved |

- **The entry's age decides first**
  ([0067](adr/0067-an-update-returns-an-entry-older-than-30-days-only-when-it.md)).
  When `discovered_at` lies more than 30 days before the record's `at`
  (`UPDATE_RETURN_DAYS`), an `update` carries a line in three cases only:
  `exploited` and a raised `priority`, which require it, and `withdrawn`, which
  allows it. The tool and the gate refuse any other kind, and the update is
  written quietly. A record that adds an id to `rule_advisory.ids` keeps its
  `action` line at any age. The rule judges records from v4.165 on. The points
  below hold for an `update` on a younger entry.
- **Required** on four moves: a CVE newly exploited, the priority raised, a
  fix where there was none (a first version in `cves[].fixed` counts), a new
  action. Neither a `cisa-kev` flag on a CVE the entry already calls
  exploited nor the first CVE id of an entry tagged `actively-exploited` is
  one of them. A second exploited flaw is. An action that replaces an old one
  counts as new when no old action shares 60% of its words: then the line is
  allowed at every priority, and required when the list also grew or the
  share is below the lower one `tools/entry_record.py` sets.
- A **moved target** allows a line at every priority and requires none: a task
  names another version than the old task closest to it (kind `action`), or a
  fix the entry named is replaced (kind `fix`) or withdrawn (kind `withdrawn`).
  A quiet `update` that moves one gets a NOTE, on an older entry only for the fix.
- **A correction** carries a change line in one case, and there it is required
  ([0060](adr/0060-a-correction-that-moves-a-task-or-the-priority-of-a-critical.md)):
  the record is not `internal`, the entry is critical or high before or after
  it, its `discovered_at` lies at most 30 days before the record's `at`, and
  the record changed `actions`, `immediate_action` or the priority. The kind
  is `action` or `priority`, the latter also when the priority went down, or
  another kind that the diff supports. The brief and the entry page then say
  that it is a correction, so the reader sees that the earlier task or
  priority was wrong and not that the threat developed. In every other case a
  correction carries none, and the tool and the gate refuse one. A correction
  on an older entry is such a case (`CORRECTION_RETURN_DAYS` in
  `tools/entry_record.py`): the reader finds it on the entry page, in the
  closed list and in the feeds. The rule judges records from v4.163 on.
- At any age, a correction that changes a task or the priority of a critical or
  high entry is never `internal`, unless only the wording of the task changed.
  That is the composer's duty: the gate FAILs an `internal` record only when it
  makes one of the four moves. An `improvement`, or a correction outside the
  case above, that makes one gets a NOTE, which is no warning.
- **Allowed** for each kind the diff supports. The composer
  then decides whether a team that already worked the entry has to do, check
  or conclude something else.
- A `notable` or `routine` entry returns only on one of the four moves or a
  moved target, unless its `regions` hold the home region.
- The tool refuses a record that breaks these rules (`entry_record.py`).
- The section states and cites the same fact, and the verifier checks the
  line like any claim.
- Records written before v4.159 carry no `change`. The site derives their
  state from the fields they moved: the priority, a task, or `cves` when the
  summary also reports exploitation, a released fix or a proof of concept. No
  entry file is changed for it.

### The word budget

Bounds in reader words, citations not counted. The rules around them are in
`prompts/cti-run.md` Phase 4 § The actionability contract, the reasons in
[0043](adr/0043-every-part-of-an-entry-has-a-word-bound.md), and the one
table and counting function in `tools/word_budget.py`. On entries first
published by a fire of v4.159 or later the gate notes a part above its bound,
WARNs above 1.25 times the bound and never FAILs. The margin exists only for
the facts that are never cut.

| Part | Bound |
|---|---|
| `summary` | 45, its first sentence 30 |
| Main analysis, labelled lines included | `routine` 100, `notable` 220, `high` and `critical` 280 |
| Exposure, Triage | 80 each |
| Detection | 110, a list above 40 (always a list from v4.171 on). Code is not counted |
| Defender takeaway | 40 |
| Changelog section | 80 |
| One action · `immediate_action` · `sourcing_note` | 60 · 45 · 35 |
| Sentence or list item | 40 |
| Change line | 25 |
| `## Depth` of a deep dive | 600, outside the main analysis |

A `threat` or `incident` entry with at least four Detection list items gets
80 words more for the main analysis and for Detection.

### Detection code

Code is allowed in one place of an entry: a fenced block under an item of the
`**Detection:**` list
([0083](adr/0083-detection-code-is-allowed-in-the-detection-part-of-an-entry.md)).

- **Place.** At most one block per item, on the line directly below it and
  indented into it, with no empty line before or inside it. The item closes
  with its own citation. An inline span that names a command, a path or a
  field is prose and stays legal everywhere: only a fenced block is code.
- **Fence line.** `<format> derived`, written from behaviour the item's cited
  page states, or `<format> source license=<id>`, taken over from that page
  under the license it states. Without a clear license the page is linked
  and nothing is copied.
- **Formats.** `sigma` and `commands` (the steps of a manual check, which look
  for signs of the behaviour and never for whether a product is installed),
  and every format `detection.formats` of `config/org-profile.yaml` names.
- **Content.** No hash, address, domain or attacker-chosen name, and no exploit
  code, payload or proof of concept steps. A literal is a system name the
  behaviour runs through. The gate refuses every host-shaped name, a
  provider's service name and a dotted type or field name included, because
  no pattern tells them from an attacker's domain: the sign names the service
  and the code does not. A name passes by a file ending of one short list in
  `tools/check_run.py`, as one component of a path, or as a type name in
  square brackets.
- **Optional.** An item without code is complete. No bound counts code.

`detection_items()` in `tools/word_budget.py` is the one reader of the form:
per item the class, the sign and the block with its format, origin, license
and text. The gate, `entry_record.py outline`, the claim ledger and the site
(`reader_view.detection_items`, for the pages and `data/hunts.json`) use it.
The ledger gives the verifier one claim per block (`kind: detection-code`),
with the citation of its own item, beside the claims of the prose, whose ids
a block never moves. The id of a block's claim is hashed over the code as it
stands, so a rule that was re-indented is a new claim. A truth ledger never
leaves out a block or an item of a Detection list.

### How the pipeline reacts to an update

- **Live brief** (the landing page `/`, `data/briefbook.json`, brief.js):
  the entry is in the window iff its **feed moment** is. A returned entry
  shows its change line and the finding's name, never its whole card again.
  Quiet updates of the window stand in one closed list under the feed. An
  entry appears once.
- **Day pages** (`/daily/<date>/`): the layout of the live brief over one UTC
  day. An update or correction that returned its entry to the feed is a row that
  leads with the change, in the entry's priority group. Quiet updates, and the
  other corrections and improvements, stand in closed lists below, one line each. Every row links the
  record on the entry page.
- **Entry permalink**: "published" and "updated" dates in the status line,
  then the last change that returned the entry and a correction newer than
  it, each with a link to its record.
  § History is the changelog as one list, newest first: date, what moved,
  one line. Each record opens to its section, the run and the changed
  fields. A long history shows its newest three rows, the rest behind "earlier". The anchors
  `#updates`, `#revision-history` and `#update-<at>` stay, and a jump to a
  folded record opens it. Quotes and the numbered sources stand in folds.
- **Feeds**: `feed-items.xml` and the sector feeds emit one item per entry
  (`pubDate` = `discovered_at`) **and one item per changelog record**
  (`guid` = `<entry url>#update-<at>`, `pubDate` = `at`, title prefixed by
  the type, description = the record's `summary`, content = the section).
- **`data/alerts.json`**: an entry enters the 7-day window by activity
  moment and carries `updated_at` + a compact `updates[]` (`at`, `type`,
  `summary`), so a consumer that polls it can alert on a critical/high
  entry's update.
- **Folded ids**: an id in a record's `merged_from` (a string or a list) has no
  page. A link to it, in an entry, a run record or a document, leads to the
  living entry. The site has no redirect (operator, 2026-12-27).
- **Run records**: `entries_updated` counts the entries a fire appended a
  record to and `updated_entry_ids[]` names them (§ Run records); the run's
  detail page and the ops dashboard list them beside its new entries.

**Duplicate folding.** A second entry for a finding that already has one is
folded, never left standing. The composer brings the survivor to the
current verified state with one record for the fire (material facts only the
duplicate held are carried over with their citations; unverified text
is not), then `python3 tools/fold_entries.py --run <run-id> --into <survivor>
<duplicate>…` adds the ids to that record's `merged_from`, re-points
`references[]` in other entries (each gets an internal record, or its existing
record for the fire gains `references`) and registry `relations[].source`,
and deletes the duplicate files. `check_run.py` `silent-edit` FAILs any other
deleted entry file. The quality audit owns consolidation (Phase 3 item 13,
for pairs touching its window). The store-wide duplicate scan runs only in a
partial audit that the operator orders (`prompts/quality-audit.md` § Secondary
work). The entries made from old daily briefs that no audit re-verified are not
queued for work. They keep their label
([0026](adr/0026-legacy-entries-stay-labelled.md)).

## Relevance discipline — volume follows relevance, not cadence or a count

Entry volume is **not fixed** — there is no per-run, per-day, or
rolling-24-hour target or ceiling. The rolling 24-hour window across all
runs carries exactly the entries that clear the intel run's strict
relevance/actionability gate (`prompts/cti-run.md` PD-11), however few or
many the window's genuine signal turns out to be. A quiet day is a handful
of entries or none; a day with several unrelated actively-exploited edge
RCEs plus a home-region incident is legitimately larger. The reader is
protected from overflooding by the **gate**, not by a quota: every entry
must earn its place, and a marginal item is dropped no matter how much room
a numeric budget would have allowed.

A rule of `config/vulnerability-rules.yaml` with the action `entry` admits an
entry beside the gate
([0072](adr/0072-rules-in-a-config-file-decide-what-becomes-an-entry-and-what.md)):
a rule about any CVE (§ Rule admission), or a rule about the organization's own
products (§ Rule advisory). Such an entry is composed and never triaged, and
everything else in this document applies to it.

The gate is applied for two properties whose weight differs by severity:

- **Sound** — everything published is relevant, accurate, and actionable;
  very low false positives; no marginal, off-scope, or unverified item.
  Applies with full force to every entry.
- **Complete** — everything genuinely relevant to the reader's job is
  published; very low false negatives; a reader relying on ctipilot.ch alone
  has no blind spot on anything that matters to their work. Applies with
  full force to the **critical and high-severity signal** (an exploited
  exposure, an active campaign or confirmed incident touching the
  constituency); below that bar, completeness yields to quality and a
  marginal awareness item is better dropped or held to two sentences.

A missed critical or high item is the worst failure the brief can have,
and a silent one, since the reader never sees what they were not told, so
completeness is verified deliberately (the intel run's Phase 2 completeness
sweep; the verifier's coverage + missed-angle checks), not assumed.

- Each `vulnerability` entry must demand action **beyond the regular patch
  cycle** (PD-11 b in `prompts/cti-run.md`): exploited in the wild, mass
  exploitation imminent (pre-auth RCE on an exposed edge plus a public PoC
  plus verified scanning), or otherwise forcing an out-of-band response
  through its own mechanics. A CVE
  the normal patch cadence already handles, with no exploitation or
  exposure-driven urgency, is out of scope even at high CVSS, unless a
  rule with the action `entry` admits it.
- **Deep-dive treatment** is reserved for an item that earns the long form
  (see the intel prompt's Phase 3 criteria); it is rare by construction, not
  by quota. Category rotation is derived from the last 30 days of
  `deep_dive: true` entries. A day may carry none or several, each on its
  own merit.
- **`priority: critical`** is governed by its own extreme bar (§ Priority),
  not by a count — criticals stay rare because the bar is high.
- Every run reads the window's already-published entries first (including
  earlier runs the same day) and publishes only the delta — so more runs
  mean lower latency, never more content. An empty run publishes only its
  run record.
- `tools/check_run.py` reports the rolling-24-hour composition (operational
  count, deep dives today, criticals) for the operator's awareness; it does
  **not** flag a count as an exceedance.

## Entity registry — `entities/registry.yaml`

The global controlled list of *named things* the pipeline tracks, so every
entry links the same real-world entity to the same key and duplicates
cannot creep in. Research and verification agents read it; the main agent
extends it (same commit as the entries that need the new key).

```yaml
schema: 1
entities:
  - key: actor:shinyhunters
    type: actor                # actor | campaign | malware | tool | incident
                               # | report | trend | policy | product
    name: "ShinyHunters"
    aliases: ["UNC6240"]       # every public alias; dedup checks match against these too
    # ambiguous_labels: []     # optional: own name/aliases that never
                               # phrase-match prose (see below)
    nexus: null                # taxonomy nexus value when publicly attributed, else null
    summary: >
      One-to-three sentence definition: who/what this is, first public
      reporting, why the pipeline tracks it.
    first_seen: "2026-05-12"   # first pipeline coverage (entry date)
    relations:                 # optional: typed, directed, evidence-bound
                               # graph edges (§ Relationships below)
      - to: "tool:shinysp1d3r-ransomware"
        type: uses             # controlled vocabulary — direction matters
        source: "2026-06-14/some-entry-slug"   # entry that establishes the edge
        note: "one-clause basis (optional)"
    # merged_into: <key>       # optional: tombstone — this record was merged
                               # into the named canonical entity (see below)
```

Entity types: `actor | campaign | malware | tool | incident | report |
trend | policy | product` (`trend` tracks named vulnerability/technique waves,
`policy` tracks named regulatory items; `product` records are derived from `affected_products[]`, § Products).

Rules: `key` is `<type>:<kebab-slug>`, globally unique, never renamed once
published (entries reference it). Aliases must not collide with another
entity's key, name, or aliases (`check_run.py` FAILs). CVEs are NOT
registry entities — `state/cves_seen.json` and per-entry `cves[]` carry the
CVE model. Regions, sectors and theme tags stay in `site/taxonomy.yaml`.
Definitions follow sourcing rules: the `summary` states only what cited
public reporting supports (attribution stays claim-attributed).

**Naming convention (uniform across the registry):** `name` is the concise
canonical entity name only — the name of the actor/campaign/tool itself,
never the reporting vendor, never a headline sentence, never a list of
alternates. Every other public name goes in `aliases` (which feeds both
dedup matching and the site's phrase-based entry↔entity attachment).
`summary` is the 1–3-sentence English definition carrying the
who/what/so-what plus the attributing source and date.

**Ambiguous labels: explicit-key attachment only.** The site attaches an
entry to an entity when the entry keys it in `entities[]` *or* when the
entity's name or an alias appears in the entry's title, headline or body
(word-boundary match, single-token labels case-sensitive). That second path
breaks when a label is also ordinary vocabulary or another thing's name:
the actor that calls itself "fingerprint" collected 24 unrelated entries
about TLS and device fingerprinting before this rule existed, UNC6671's
alias "Falcon" matched every CrowdStrike Falcon mention, "Troy" matched
Troy Hunt and "Everest" matched Everest Forms. Casing cannot separate
them ("Payload delivery:" opens a sentence). Such labels go in the record's
`ambiguous_labels` list: they stay the entity's display and dedup labels,
but they never phrase-match, so only an explicit `entities[]` key attaches
an entry through them (`content_model.prose_match_labels`, and the same rule
governs `check_run.py`'s relation-evidence check). Every value must be the
record's own `name` or one of its `aliases` (compared case-insensitively, and
`validate_registry` FAILs anything else). Set it when registering a name
that is an English word, a person's first name, or another vendor's product
name, and make sure every entry about the entity keys it explicitly.
`coverage_lookup.py entity` prints a `SHARES THE NAME` line for every other
live record whose name or alias carries the looked-up name, so a
composer keys the record the source describes and says which one is meant
where a reader could take it for the other.

**Merging duplicates — `merged_into` tombstones.** A key that an entry
names is permanent, and hundreds of published entries reference entities by
key, so a duplicate entity is never deleted while any entry references it. Instead the losing record becomes a
tombstone: it keeps its key and gains `merged_into: <canonical-key>`.
Semantics enforced by `content_model.validate_registry` (surfaced as FAILs
by `check_run.py`): the target must exist and must not itself be a
tombstone (no chains); tombstones are exempt from the name/alias collision
check (their labels legitimately move to the canonical record). Consumers
resolve through tombstones via `content_model.resolve_entity_key`: the site
attaches a tombstone's entries to the canonical entity's page (the
tombstone has no page of its own, and a link to its key leads to the
canonical page), and cross-run dedup
treats old and canonical keys as the same entity. New entries MUST
reference the canonical key, never a tombstone. When tombstoning, move the
losing record's `relations[]` onto the canonical record (dropping edges the
canonical record already carries, and retargeting registry-wide edges that
pointed at the loser); a tombstone carries no relations, and no relation
targets one.

**Deleting an orphan.** A record that no entry names in `entities[]` is an
orphan: a duplicate nobody keyed, a tombstone whose entries are gone, a
record left behind by entries that were folded or removed. An orphan may be
deleted (operator, 2027-01-02, `docs/adr/` 0092). Before the record goes:
fold the names of a duplicate into the canonical record's `aliases`, move or
remove its `relations[]` and every edge of another record that points at it,
and check that no tombstone's `merged_into` and no threat model record names
it. `validate_registry` FAILs an edge or a tombstone that points at a
missing key. Deleting is allowed, not owed: a record whose aliases resolve a
name that is likely to return (a named actor, a malware family) is usually
worth keeping. A `product:` record is never deleted by hand, because
`tools/sync_products.py` owns those records. A key is never renamed, with
or without entries.

## Products — affected software as entities

`affected_products[]` names the software an entry concerns, at the precision
a responder needs: "Microsoft SharePoint Server 2019", "Microsoft SharePoint
Server Subscription Edition". That is exactly the wrong granularity for a
pivot — nobody wants one page per release — so every string ALSO resolves to
a **product entity**, and a product then sits beside actors, malware and
campaigns: its own permalink under `/entities/product:<slug>/`, a list of
every vulnerability, incident and campaign that touched it, an
aggregated ATT&CK profile, and a node in `/graph/`.

**The entry is never rewritten.** Resolution happens at render time, in two
stages (`content_model.product_key`):

1. **the registry's own `product:` records** — their `name` and `aliases` are
   the curated merge surface. Six spellings of SharePoint fold onto
   `product:microsoft-sharepoint` because that record lists them as aliases;
2. **a mechanical fallback** — drop a trailing release year, dotted version
   or edition word, then slugify. Bare integers are never stripped, so
   "Microsoft 365" and "Dynamics 365" survive intact while "…Server 2019"
   and "ColdFusion 2025" fold.

`tools/sync_products.py` keeps the registry's product block in step with the
store: it reads every `affected_products[]` string, upserts one record per
product, and **preserves every curated field** it finds (name, summary,
summary_source, aliases, relations, merged_into). `--check` reports drift and exits 1;
`check_run.py --all` warns when a spelling resolves to no record.

Two consequences worth stating plainly:

- **Merging two products is an edit, not a migration.** Add the loser's
  spelling to the winner's `aliases` (or tombstone it with `merged_into`) and
  re-run the tool. Every entry that named the old spelling follows, because
  none of them ever stored the key.
- **A name with or without its leading vendor word is one product.**
  A new spelling ("LiteLLM 1.80") resolves to the record that already holds
  the other form ("BerriAI LiteLLM"), and the tool tombstones a record of the
  bare name onto the vendor-qualified one unless it carries a summary or
  relations or another record's edge points at it. Only one leading word is
  dropped, and a bare name two vendors' records share folds onto neither.
- **Products never phrase-match prose.** A product name is ordinary technical
  vocabulary — an entry that says "a PHP deserialization bug" is not coverage
  *of* PHP — so unlike every curated entity type, a product attaches only
  where the entry itself declared it in `affected_products[]`. That keeps the
  actor/campaign graph from drowning in generic software nodes.

**What a product is.** A product name often says nothing, so the `summary`
of a product record says what the product is and what it does: one or two
plain sentences of at most 35 words without the closing "(Publisher,
YYYY-MM-DD)", no marketing words. `summary_source` holds the address of the
page it rests on, the vendor's own product page or documentation. One source
is enough. A fire writes both keys in Phase 5 for each product of its new
entries whose record has no summary, from what the research worker returned
with its passage. Where no page of the vendor says what the product is, the
summary stays empty: it is never written from the name. Nothing is
backfilled, so a record gets its summary when a new entry names its product,
and the summaries on file from before the key stay as they are, without it.
The gate holds a fire to that: it FAILs every other change of `summary` or
`summary_source` on a product record by a run, a summary on file rewritten
or removed and one given to a product that no new entry of the run names.
The rule holds for every run id, an audit's too, which names a wrong
summary in its report. Correcting one is the operator's, in a commit
outside a fire: such a commit has no run id, and the store gate reads only
the form of a record.
The summary is a claim of the entry that names the product: the ledger
hands it to the verifier with its page
(`registry product:<slug>`). A record without a summary is legal and is a
derived index node, not an analytical claim. Vendor-only strings
("Microsoft", "Linux") never become entities — a node attached to a third of
the store is not a pivot. Products are absent from the STIX export: the
faithful STIX shape is the `software` SCO, which carries none of the SDO
properties the export writes.

## Relationships — the threat graph

Entity relationships are **typed, directed, evidence-bound edges** carried
in each registry record's optional `relations[]` list. They replaced the
untyped `related: []` key list (removed without backward compatibility);
`validate_registry` FAILs a record that still carries `related`. The graph
has exactly two edge classes, and every edge's derivation is explicit:

1. **Curated edges** (`relations[]` in the registry) — a connection a
   cited source *states*: "this actor operates this campaign", "this
   campaign deploys this malware". Each edge names its relationship type
   from the controlled vocabulary below and cites the entry whose sourced
   reporting establishes it.
2. **Derived edges** (computed by `site/build.py`, never stored) — a
   connection the entry store *implies*: two entities referenced by the
   same entry (co-occurrence, weight = shared-entry count), an entity and
   a CVE carried by the same entry, an entity and an ATT&CK technique via
   the derived TTP profiles (§ The ATT&CK layer). Derived edges are
   recomputed on every build and always carry their supporting entry ids —
   they can never drift from the store. **Evidence-quality gate**
   (`build.derived_edge_qualified`): only focused reporting creates a
   derived edge — `annual-report` treatments are excluded, because they
   mention many unrelated entities by construction: two names sharing a
   quarterly ransomware ranking is summarization, not a connection.
   Curated edges
   are unaffected (each carries its own establishing entry).

Curated edges assert *what happened*; derived edges surface *what the
store connects*. Renderers keep the two visually distinct (curated edges
carry their type label; derived edges are labelled by their derivation),
and an analyst reading any edge can always answer "why does this edge
exist?" — either "entry X's cited source states it" or "these N entries
reference both".

### Curated edge shape

```yaml
relations:
  - to: "actor:shinyhunters"      # target registry key — MUST exist, MUST be
                                  # canonical (never a tombstone)
    type: attributed-to           # controlled vocabulary below
    source: "2026-06-14/<slug>"   # entry id whose cited reporting establishes
                                  # the connection — MUST resolve; the entry's
                                  # date doubles as the edge's first-seen date
    note: "GTIG attributes the wave to ShinyHunters"   # optional one-clause basis
```

### Relationship vocabulary (controlled — `content_model.RELATION_TYPES`)

Directed types read **subject → object**: the edge lives on the *subject's*
record and `to` names the object. Renderers show every edge from both ends
(the object's page shows the inverse reading). Symmetric types are stored
**once**, on either endpoint — declaring the mirror edge too is a FAIL
(duplicate), and renderers/exports surface it on both endpoints anyway.

| `type` | subject types → object types | reading (inverse reading) |
|---|---|---|
| `attributed-to` | campaign, incident, malware, tool → actor | subject is attributed to actor (actor's attributed activity) |
| `uses` | actor, campaign, incident → malware, tool | subject deploys/operates the malware or tool (used by) |
| `exploits` | actor, campaign, incident → trend, product | subject exploits the named vulnerability/technique wave, or the product itself (exploited by). CVE-level exploitation is a **derived** edge — the entry that carries both the entity and the `cves[]` record is the evidence; CVEs are not registry entities. |
| `affects` | campaign, incident, malware, tool, trend → product | subject reaches the named software (affected by). A product is the thing attacked, never the attacker: nothing points *out* of one except `related-to` / `documented-in`. |
| `part-of` | incident, campaign → campaign, trend | subject belongs to the larger campaign/wave (includes) |
| `variant-of` | malware, tool → malware, tool | subject is a variant/fork/derivative of the object (has variant) |
| `successor-of` | actor→actor, campaign→campaign, malware→malware, tool→tool, policy→policy | subject continues/rebrands/replaces the object (succeeded by) |
| `collaborates-with` | actor ↔ actor (symmetric) | the two actors cooperate (shared operations, hand-offs) |
| `overlaps-with` | actor, campaign, malware, tool ↔ same set (symmetric) | cited reporting states technical/infrastructure/TTP overlap **short of** attribution or identity |
| `documented-in` | any non-report type → report | the report profiles the subject (documents) |
| `related-to` | any ↔ any (symmetric) | fallback — a source-stated connection none of the typed relations fits; prefer a typed relation whenever one applies |

Semantics guardrails: `attributed-to` is for *responsibility claims* (keep
the claim attributed in the `note`/entry, per the sourcing rules);
`overlaps-with` is the honest middle ground when researchers report shared
infrastructure or tooling without asserting identity — never upgrade an
overlap claim to `attributed-to` or `successor-of` beyond what the cited
source states. A suspected *same entity* is not a relation at all — that is
an alias or a `merged_into` tombstone.

### Hard rules (enforced by `content_model.validate_registry`, surfaced as FAILs by `check_run.py`)

- `type` must be in the vocabulary; subject/object entity types must
  satisfy the type's endpoint constraints.
- `to` must exist, must be canonical (not a tombstone), and must not be
  the record itself. Tombstones must not carry `relations[]` — move edges
  to the canonical record when merging.
- `source` is REQUIRED and must be a valid entry id (`YYYY-MM-DD/<slug>`)
  that resolves to an existing entry — this is what makes every curated
  edge evidence-bound and dates it. `check_run.py` additionally WARNs when
  the source entry references neither endpoint in its `entities[]` (the
  edge is still legal — the establishing entry may predate one endpoint's
  registration — but the mismatch is worth an operator's glance).
- No duplicate edges: the same `(subject, type, object)` — for symmetric
  types the same unordered pair — appears once in the whole registry. New
  corroboration of an existing edge does not add a second edge; material
  evolution of the *relationship* (e.g. overlap upgraded to attribution by
  new reporting) **replaces** the edge's `type`/`source`/`note` in place —
  relations are registry state, not immutable entries.
- Relations are otherwise append-only in spirit: edges are added when a
  cited source establishes a connection, in the same commit as the entry
  that carries the evidence.

### The graph rendering — `/graph/` + `data/graph.json`

The full graph ships as `data/graph.json` (all canonical entities, covered
CVEs, mapped ATT&CK techniques, curated + derived edges) and renders at
`/graph/` as an interactive, self-contained (strict-CSP, no external
libraries) canvas exploration surface. Exploration is **seeded**: the
analyst names one or more starting nodes (search, an entity-page deep link
`?focus=<id>`, or the most-connected directory), and the view renders
exactly the subgraph the analyst has grown from those seeds — the direct
neighbourhood by default (`?hops=` widens to 2 hops or the full connected
component), extended node by node via expand — and nothing else: nodes
outside the grown view are not drawn at all, not even dimmed; with no
seed, nothing is drawn. The page searches `data/graph-names.json` (id, label,
type, connections) and loads `data/graph.json` with the first pick. A node without a
page of its own carries `at`, the address where its name stands. Within the view:
type-filtering (entities / CVEs / techniques as a toggleable layer),
curated/derived edge toggles (both also bound reachability), hover
neighborhoods, a node detail panel (summary, typed relations, supporting
entries — including connections outside the current view), re-seeding from
any node, and shortest-path tracing between two nodes — "how is this actor
connected to this CVE?" answered visually, every hop backed by an edge
whose provenance is one click away. Entity pages render the same edges in
prose form: typed curated relations grouped by relationship reading, each
with its source entry link, followed by the derived co-occurrence list.

## The ATT&CK layer — pinned dataset + derived TTP mappings

CVEs, actors, campaigns and every other entity get their MITRE ATT&CK
technique profile **by derivation, never by assertion**: an entity maps a
technique exactly when a published entry ties them together. The layer has
three parts:

1. **The pinned dataset — `attack/enterprise-attack.json`** (contract:
   [attack/README.md](../attack/README.md); writer: `tools/attack_data.py`).
   A compact, committed extraction of one specific ATT&CK Enterprise
   release: technique id → name, tactics, first-paragraph definition,
   sub-technique parentage, platforms, and lifecycle flags. Pinning matters
   because releases drift — v19 renamed Defense Evasion into Stealth +
   Defense Impairment (new TA0112) and every release revokes ids.
   Revoked/deprecated techniques are **kept, flagged**, with `revoked_by`
   forwarding — the ATT&CK analogue of the registry's `merged_into`
   tombstones, and for the same reason: the store is not rewritten when the
   pin moves, so an id cited before MITRE revoked it must keep resolving
   (`content_model.resolve_technique_id`). Updating the pin is an explicit,
   diff-reviewed act: `tools/attack_data.py --check` (drift detection;
   quality-audit duty) / `--update` (rewrite + change summary for the commit
   body) / `--selftest` (offline invariants; also enforced by
   `check_run.py`).
2. **Per-entry effective techniques —
   `content_model.entry_technique_ids`.** The union of the entry's
   `techniques[]` frontmatter (canonical) and dataset-known T-ids
   in its body prose (the only mapping surface of the oldest entries, which
   is not bulk-rewritten), revoked ids resolved forward. Exposed per entry in
   `data/briefbook.json` and `data/alerts.json` as `techniques[]`.
3. **Derived aggregations (`site/build.py`).** Per entity AND per CVE:
   `{technique id: [supporting entry ids]}` — evidence-bound, rendered as
   the entity page's ATT&CK section (collapsed by default, grouped by
   tactic in official matrix order, definitions from the pin, entry links)
   and exported as a
   per-entity **ATT&CK Navigator layer** (`entities/<key>/attack-layer.json`,
   layer format 4.5, score = supporting-entry count), and every entry that
   maps a technique exports its own layer beside its permalink
   (`<permalink>attack-layer.json`, score 1 per technique, linked from the
   techniques of its page). `/attack/` also writes three static layers of the
   brief's own coverage, `attack/layer-7d.json`, `layer-30d.json` and
   `layer-all.json` (score = entries mapping the technique whose latest
   activity falls in the window), to lay over a team's detection coverage
   layer. The `/attack/` page
   shows the matrix with the number of findings for each technique, of the last
   30 days or of all time, and lists the definitions with their findings. Under
   "Compare" the reader picks up to eight names and sees which techniques any,
   two or more, or all of them share (`data/attack.json`), and saves the result
   as a Navigator layer.
   **Only entries ABOUT the entity contribute** (an `entities[]` key, an
   `affected_products[]` string for a product, a `cves[]` id for a CVE).
   An entry that names the entity in passing ("sells footholds to Qilin,
   Akira and Rhysida") still stands in the entity page's fold of mentions,
   but it lends the entity none of its techniques, and
   none of its products, CVEs, sectors or action items either: it
   documents someone else's behavior.

## Threat model

The threat model says what the organization wants to know, what is coming up for it, how it expects to be attacked, and what the entry store says presses on it. Every fire reads it and collects against it, and what the fire publishes improves the next one. The reasons for its design are in [decision record 0034](adr/0034-threat-model-directs-collection.md).

**The rule above all others: the model admits nothing and excludes nothing.** A match is an argument a composer may cite. The item still clears the inclusion gate on its own facts. No tool, prompt or agent may drop, shorten or lower an item because the model lacks it or ranks it low.

| Part | Where it lives | Who writes it |
|---|---|---|
| Organization | `config/org-profile.yaml` | the operator. Nothing scans or probes an organization |
| Requirements | `threat-model/requirements/` | the operator: `PIR-NNN` standing questions, `RFI-YYYY-NNN` requests with a deadline |
| Events | `threat-model/events/` | operator or agent: `EVT-YYYY-<name>` |
| Scenarios | `threat-model/scenarios/` | operator or agent: `SCN-<name>` |
| Landscape | derived from `entries/` on every call | nobody. `state/threat_model.json` keeps the audits' snapshots and pins |

**The model shows everything the repository holds.** The digest, the research tasks and the site carry the whole organization part (attack surface, services, suppliers, scope exclusions) and every record, so readers and fires work from the same facts. The public example is safe because it ships empty. An organization's fork hosts its site where only its readers may see it. The fires collect against the configured products, vendors, suppliers and services.

`python3 tools/threat_model.py` is the one command line for all parts.

### Records

One markdown file per record, named `<id>.md`, frontmatter in the strict subset of § Entry files. The field tables, the defaults and one example per type are in [`threat-model/README.md`](../threat-model/README.md), the operator's contract. `python3 tools/threat_model.py check` validates every record. The rules behind the fields:

- **State follows from dates, on reading.** An event is over after `ends`, a request has expired after `ltiov`, a question is due again after `every_days` from the last fire that searched it (a question that was only printed, without a trace in the findings, does not count). A missed fire therefore makes nothing stale. `sweep` writes the change into the file for its human reader, and no tool depends on it.
- **An operator's record stays the operator's.** A record without `origin: agent` keeps every byte its author wrote. Tools only append to `evidence`, `answers` and `changes`.
- **Agents add events and scenarios, never requirements.** An agent's event needs a page and the verbatim quote that dates it. An agent's scenario needs an entry that shows it. The audit confirms, corrects or retires each one.
- **Evidence is a decision.** `match` proposes, the agent decides from the entry. An entry can match on a named actor, on a vector or technique together with a product class, or on a theme tag of a home incident.
- **An answer says only what its entries say.** Each `answers[]` row names the published entries that carry it (`answered`, `partial`) or what was searched (`nothing-found`, at most one a week). A finding below the inclusion gate is a lead: title and URL, no claim. `--why` replaces a wrong answer, and both stay in the file (`supersedes`).
- **What a fire writes into a record is verified like an entry**: `claim_ledger.py` puts each statement into the verifier's scope.
- **No IOCs**, as everywhere.

An entry that answers a question names it in its optional `requirements` field.

### Landscape

`site/threat_landscape.py` ranks what the entries say. The same store always gives the same landscape. `build` prints it, `--as-of YYYY-MM-DD` rebuilds a past one.

| Ranking | What a row is | Entry field |
|---|---|---|
| `exposure` | an access vector at a product class | `techniques[]`, `affected_products[]` |
| `sector_technique` | a technique in entries of the organization's sectors | `techniques[]`, `sectors` |
| `incident` | what home-region incidents have in common | `tags` |
| `vector`, `technique` | an initial-access technique (T1204 included), any technique | `techniques[]` |
| `product_class` | a class id of `site/product_classes.yaml` | `affected_products[]` |
| `actor` | an actor, campaign, malware or tool, tombstones resolved | `entities[]` |

- **Rows that generalize lead.** Exposures, sector techniques and incident themes come first in the digest. Actor names carry the note "weak evidence", because names rarely repeat.
- **One vote per entry and ranking.** An entry counts at its latest dated fact: its discovery or its last reader-facing `update`. The vote is the priority (4, 3, 2, 1), raised for the home region (2), the organization's sectors (1.5) and its configured attack surface (1.5 for a class it runs, 2 for a named or internet-facing component), halved every half-life (45 to 90 days by ranking) and shared by the keys the entry names. An entry falls out after a year. `policy` and `annual-report` entries do not vote.
- **Confidence.** `high` needs five entries, two of them with a fact in the last 30 days, `medium` three, one of them in the last 90 days.
- **Evidence.** Each row names up to five entry ids, its count in the home region and its trend against 28 days before.

### The loop

| When | Who | What |
|---|---|---|
| Phase 0 of every fire | `sweep`, then `plan_sweep.py` | writes the digest `work/<run-id>/threat-model.md`, puts the due questions at the top of the slices and picks the headline watch's names and event terms |
| Phase 1 | research agents | answer the questions, mark an item with `requirements`, report a dated event or a way of attack the model lacks |
| Phase 4 | the main agent | `match`, then `evidence`, `answer` and `add` |
| the audit | the audit agent | `review`, then `confirm`, `revise`, `status`, pins and `snapshot` |
| any time | the operator | adds, changes or ends a record by hand. The next fire picks it up |

A question is due by elapsed time: the fire's `probe.json` and `state/threat_memory.json` keep when a fire last carried it, so two fires on one day ask a daily question once, and a fire after a gap looks back to the last time it was asked.

The configured surface becomes tasks too: `ORG-products` (S1), `ORG-suppliers` and `ORG-services` (S4). A supplier press watch searches up to ten supplier names a fire beside incident words, the longest unsearched in turn.

The headline watch searches ten names a fire (five ranked, three new or rising, two actors with a home-region entry by rotation) and up to six terms of the events in their lead window. A name or term the last fire did not search is searched back to its last search.

`state/threat_model.json` is written by the audit alone: the last 26 snapshots and at most five active pins. A pin (`kind`, `key`, `reason`, `since`, `until`, `run_id`) says that a threat is coming which the store does not show yet. Its reason cites a URL or an entry id, it ends after at most 90 days, and it moves no rank.

**How it is measured.** `review` and `hit-rate` print the share of targets (critical and high entries and home incidents) that a top row carried on the day their week began, beside the same share of all other entries. A longer list raises both, so only the difference counts.

**What the model does not show.** The landscape describes this pipeline's coverage, not the world, and its home counts follow what victims publish. Agents add only the dates they read, so known dates belong in an operator's event. The review's comparison with KEV additions by product class exists because the store cannot see its own blind spots.

## Vulnerability stream

Six public sources give a row for every CVE. The rules of [`config/vulnerability-rules.yaml`](../config/vulnerability-rules.yaml) read the rows. Each has an action: `entry` (a finding that gets an entry without triage), `lead` (an agent looks at it) or `ignore` (no lead). No script holds a rule, no model picks a row, and the rules about any CVE need no configured product. The decisions are [0071](adr/0071-every-cve-is-a-row-and-a-rule-chooses-the-leads.md) (rows and leads), [0072](adr/0072-rules-in-a-config-file-decide-what-becomes-an-entry-and-what.md) (the rules and their actions), [0073](adr/0073-six-public-sources-feed-one-row-github-without-a-token.md) (sources) and [0074](adr/0074-the-rows-are-files-by-day-of-publication.md) (files). [vulnerability-layer.md](vulnerability-layer.md) explains the stream, [vulnerability-rules.md](vulnerability-rules.md) the rules. This section is the normative text.

**Three stores, one meaning each.** A row holds what public records say. The history holds what this platform decided. An entry holds what it published. None repeats another.

| File | Written by | Holds |
|---|---|---|
| `state/cves/<YYYY>/<YYYY-MM-DD>.jsonl`, `state/cves/older/<YYYY-MM>.jsonl` | `stream-close`, `tools/vuln.py watch`, once `seed` | the rows (§ Vulnerability rows) |
| `state/cve_facts/<YYYY>/<YYYY-MM-DD>.jsonl`, `state/cve_facts/older/<YYYY-MM>.jsonl` | the same three, each before it writes the rows | what the sources state about a CVE for a matcher: every score, the KEV listing, the products with their ranges (§ Facts of a CVE) |
| `state/cve_stream.json` | `stream-close`, `watch` | leads of the last 14 days, the due findings, what is carried, how far each source was read, `reads[]`. Nothing from the profile |
| `state/cve_history.jsonl` | `stream-close`, `watch`, `history` | what was decided about each CVE (§ CVE history) |
| `work/<run-id>/cve-stream.json` | `stream` (Phase 0), `due` and `stream-drop`, `stream-close` (Phase 5) | this fire's due findings and leads, the state of each source, the known holes |
| `work/<run-id>/slice.S8.md`, `slice.S8.json` | `stream` | what the research agent S8 reads, at most 40 KB, and the source records it answers for |
| `work/<run-id>/cve-rows.jsonl` | `stream` | the rows `stream-close` will write, and after them the facts lines as `{"facts": <file>, "line": {…}}`. Not in git |

### Vulnerability rows

One JSON object a line, sorted by id. A key without a value is left out. A CVE published before 2026-11-27 stands under `older/`, by month of publication, and only once a fact in its record changed or a source called it exploited.

| Key | Meaning |
|---|---|
| `id` | `CVE-…`, or `GHSA-…` for an advisory of GitHub without a CVE id |
| `pub` | Day of publication. It decides the file |
| `seen`, `mod` | Day of the first read, and the newest change read. A change of `mod` alone writes nothing |
| `vendor`, `product`, `more` | One affected product as the record writes it, a listed one first, and how many more there are. An advisory of GitHub has `ecosystem:package` and no vendor |
| `title` | As the record writes it, without tags, with its comparison signs, at most 120 characters. A longer one ends after a whole word with "…" |
| `score` | `[number, CVSS version, by]`. `by` is `cna` (the record's author), `cisa` or `euvd`, the first of these that gives one, in its newest version (4.0, 3.1, 3.0, 2.0). Never the highest of several |
| `way` | Three letters of that score's vector: network, login, user. `NNN` needs neither a login nor a user |
| `exploited` | `{by, since}`. `by` from `kev`, `cisa`, `euvd`, `msrc`. `since` is the first day a source gives, or the day of the read. It is never the day of the first attack |
| `poc` | Who names a public exploit: `cisa`, `cna` (the author's text), `ref` (a reference tagged so) |
| `auto`, `impact` | CISA's assessment: `yes` or `no`, `total` or `partial`. The words `automatable` and `total` of a rule read them |
| `ref` | The address of the vendor's advisory |
| `src` | Who named the flaw: `cve`, `kev`, `euvd`, `msrc`, `github` |
| `known` | The first group of the product in `config/well-known-products.yaml`. Absent for a product in no group or in `vendor-run` |
| `rule`, `rule_at` | The name of the rule it met first, and the day. It never holds the action. Absent on a row that the seed wrote |
| `same_as` | On a `GHSA-…` row: the CVE id the advisory got later |
| `gone` | The day the record was rejected or withdrawn. The row stays and meets no rule |
| `no_action` | Microsoft says that customers have nothing to do |

EPSS is not in the row, because it changes for every CVE every day. It stands on leads and due findings, and a rule that asks for `epss` gets the value of the read.

**The status** is computed and stored nowhere (`vuln_rows.status`). The first line that holds counts:

| Status | Holds when |
|---|---|
| `entry` | An entry has the id in `cves[]` |
| `lead` | The last decision is `lead`, `returned` or `admitted`, or the id waits in `state/cve_stream.json` |
| `dropped` | The last decision is `dropped` |
| `tracked` | Everything else |

**When several rules hold,** the strongest action wins: `entry`, then `ignore`, then `lead`. Within one action the first rule in the file wins. An `ignore` rule never applies to an exploited flaw. A `gone` row meets no rule.

**When a row meets a rule.** Only when it starts to: it does now and did not at the last read, judged by the same rules on the same day. So another day alone raises nothing, and neither does an edit of the rules or of the product groups. One thing else starts a rule: an EPSS value that reaches the bar of a rule raises a flaw once, while its row is on file, no rule ever raised it and no fire decided about it ([0089](adr/0089-a-score-alone-makes-a-lead-only-for-a-product-on-the-list.md)). A flaw from before the first day of the rows is never asked so. A flaw starts a second time when it is newly exploited, or when a stronger action holds now, for example an entry after a lead. While a finding or a lead waits, each read asks its rules again. `python3 tools/vuln.py status <CVE>` prints row, status, rule and history.

When two branches changed a file, the merge joins it row by row. The side with the later `mod` gives the text and the score, the marks of both sides add up, and the earliest `seen`, `since` and `rule_at` stay. No side ever removes a row.

### Facts of a CVE

A row is what the rules read: one score, one product. A project that matches an inventory needs every score, the products and their version ranges. They stand in `state/cve_facts/`, in the file with the name of the row's file, one JSON object a line, sorted by id ([0084](adr/0084-the-facts-of-a-cve-stand-in-a-store-beside-the-rows.md)). Computed from the same reads as the row, without a model and without a further request. Not reviewed.

**Which CVE has a line.** A line is written when a row is put on file that was not there. A row that has a line gets it again with every read that makes the row again, and it is written when a fact differs. A row from before the store has no line and never gets one. **A row without a line says nothing**: not "no score", not "no product". No day in the code decides this. The first day of the store is the earliest `seen` of a row with a line, and the code reads it from the store. A row first seen on or after that day without a line is owed one: its line could not be made or written. It gets the line in the read that reads its record again. Until then `python3 tools/vuln.py check` names it, and beside it each line that does not hold the score of its row.

A key without a value is left out, except `ranges_complete`.

| Key | Meaning |
|---|---|
| `id` | As on the row |
| `cvss` | Every score a source states: those of the record in its order, then those of the other sources. Each `{score, version, severity, vector, by}`. `severity` only where the source writes one, in its spelling. `by` is `cna`, `cisa`, `other` (another party in the record) or `euvd`. No date, because the record gives none for a score. No score is computed from a vector |
| `kev` | `{added, due, ransomware}` as the KEV catalogue states them, while it lists the flaw. `added` and `due` are days, and one that is no day is left out. `ransomware` is the catalogue's own word. When CISA changes a detail or takes the listing back, the line follows at the next read of the catalogue |
| `links` | The addresses a source states behind a claim. `kev`: the address in CISA's part of the record, only while `kev` stands. `ref`: the references the record tags `exploit`, three at most. No address is built |
| `affected` | The products of the record in its order, see below. A product that names nothing is left out |
| `cut` | How many products the record names beyond the 50 that are kept. Absent when none |
| `unstated` | What is not on the line because nobody stated it where the code reads. `cvss`: no source that was read gives a score. `affected`: the author's part of the record names no product, or the record was not read (`src` of the row is without `cve`). The products that another party adds to a record are not read, and a row can carry a product name from another source. A line always has `cvss` or names it here, and the same for `affected` |

A product of `affected`:

| Key | Meaning |
|---|---|
| `vendor`, `product` | As the record writes them, the first 60 and 80 characters, as on the row. A longer name is cut there without a mark. `n/a` and the like are left out |
| `vendor_id`, `product_id` | The ids of the naming table (`config/product-names.yaml`), each only where the table knows exactly one |
| `cpe` | The CPE names of the record's `cpes`, as written, in either form, 50 at most. None is converted or built |
| `cpe_cut` | How many CPE names the record gives beyond the 50. Absent when none. With it, a name that is not in `cpe` is not "not listed" |
| `package`, `purl`, `collection` | The record's `packageName`, `packageURL` and `collectionURL` |
| `default` | The record's `defaultStatus`: `affected`, `unaffected` or `unknown`. It says what the record holds about every version that no range names |
| `ranges` | One `{scheme, introduced, fixed}` or `{scheme, introduced, last_affected}` for each affected entry with an upper bound. `scheme` is the record's `versionType`, absent when it gives none. `introduced` is `"0"` when the record starts at the first version. An open end gives `introduced` alone. 50 at most |
| `ranges_cut` | How many ranges the record gives beyond the 50. Absent when none |
| `versions` | The single versions the record calls affected, 50 at most |
| `versions_cut` | How many single versions the record gives beyond the 50. Absent when none |
| `fixed_versions` | Every exclusive upper bound of an affected range, and every version at which a range turns to unaffected |
| `ranges_complete` | Always written. `true`: every statement of the record about affected versions of this product stands in `ranges` and `versions`. `false`: the record says more than they hold, or less than a matcher needs |

`ranges_complete` is `false` when the product has no versions, when its `default` is `affected`, when an entry has the status `unknown`, gives a version in words, with a wildcard or not at all, or names a `versionType` that is no plain word, when a list was cut at 50, and when the guard masked a version. It is `false` as well when an item of `versions` may hold two versions in one text, as many authors write a range (`3.1.9-3.6.3`, `V2.0~V3.1.1`, `2.2+`): the item stays as the record writes it, nothing is split, and a revision or a build such as `2.0-1` is taken with them, because nothing can tell it from a range. An entry with `changes[]` keeps the range of its own bounds. Where the one change only repeats the fix (`unaffected` at the version the range ends before), the range is clear. Every other change sets `ranges_complete` to `false`: the range on the line is then wider than what the record states, and `fixed_versions` holds the versions inside it at which the record turns to unaffected. An entry whose bounds are no plain versions gives no range. It never says that a version outside the ranges is safe: `default` says what the record holds about the rest. No version is compared with another, so a range is the record's word and not a checked one. A `scheme` names how the author orders versions, and a consumer that does not know a scheme cannot order them.

Every string comes from a record that anybody can write. Each fits a pattern and a length (a CPE name 200 characters, a version 80, an address 200), or it is left out. A string in the shape of a key is masked.

One file holds at most 16 MiB. A file that would pass the mark is not written, which costs the lines of that day and no row. `python3 tools/vuln.py status <CVE>` prints the line, `check` names a line without a row, a file that is none of the store, the rows that are owed a line and the first day of the store, and `readback` reads every line back against its bytes. A damaged line costs that line, in a read, a write and a merge. When two branches changed a file, the merge joins it by id and a line is one unit: a line that one side changed is that side's, and of two changed lines the longer one stays. A line has no date, so the longer one can be the older one: a score or a product that the author took back between the two reads stays on the line until the record changes again. A listing of the KEV catalogue does not, every read of the catalogue corrects it.

Not in a line: EPSS, the record's `cpeApplicability`, `platforms`, `modules`, `programFiles`, `programRoutines` and `repo`, the products that another party adds to a record, entries with the status `unaffected`, a CPE name made from another form, and an address made from an id. A range of the scheme `git` therefore stands without its repository.

**On the site.** `data/vulns/` holds the rows in parts, and `index.json` names each part with its `bytes` and the `sha256` of the file. The facts go out beside them and never inside a row part: `data/vulns/facts/day/<YYYY-MM-DD>.json` for the CVEs published on a day, and `data/vulns/facts/older/<YYYY-MM>.json` for a month of CVEs published before the first day of the rows. These are the files of the store, so the day of publication alone says where the line of a CVE stands. A part is `{schema, part, lines[], unread[]}` with each line as the store holds it, in the order of the ids, cut at 4 MiB like a row part. The site holds the line of every row that stands in a row part, and of no other row, so the facts follow the window of the rows: every CVE published in the last 90 days, every decided row, and the older rows that changed in that time. `FACTS_ON_SITE` in `site/cve_stream.py`, beside the window of the rows, is the one setting for it: `"listed"` as shipped, or `"all"` for every line of the store, which is about 261 MiB after 12 months against about 70 MiB. A text of a line loses the marks of direction, the characters without a width and the separators of lines on the way, so the site's copy can differ from the store's by these characters. `index.json` lists the parts in `facts_parts[]` (`file`, `kind` `day` or `older`, `pub`, `lines`, `bytes`, `sha256`, `rows_listed`: how many of the lines belong to a row that a row part holds) and names the first day of the store in `facts_since`, null while no row has a line. A line that cannot be read, or that holds a number which is no JSON number, is left out and never reads as "no facts": its id stands in `unread[]` of the part, the part counts it in `unread`, a part is `damaged` where no id could be read, and `facts_unread` of the index counts all of them. Such a line does not move the first day. Its `coverage` is the coverage statement as data: `computed: true`, `reviewed: false`, the `sources` that are read, `rows_from` (the first day of the rows), `row_absent` and `facts_absent` (both `no statement`: a missing row is no all-clear, and a row without a line says nothing about scores or products), `facts_on_site` (`listed` or `all`), `facts_complete_from` (the day of publication from which the site holds the line of every CVE that has one: the first day of the row window, null with `all` and while there are no facts), `facts_store` (`state/cve_facts/`, the folder of the repository that holds every line in the same files by day: a consumer who needs a line the site no longer holds reads it there), and the same in words under `text[]`. On `/vulnerabilities/` a reader who enters a CVE id sees its row and under it the line in words. The page loads the facts part of that CVE's day only then, for a row without a line it says that no facts are on file and since which day there are any, and for a line that could not be read it says that (`site/cve_stream.py`, `site/assets/js/vulns.js`).

### Leads

**A lead is not an entry.** It is one vendor, product, day and rule with its CVEs, raised by a rule with the action `lead`. The research agent S8 reads it, and it passes PD-11 and the verifier like any candidate, or is dropped. A score alone never admits one ([0028](adr/0028-a-drop-names-its-precondition.md)). At most `leads_per_fire` open leads (30 as shipped) reach one fire, exploited ones first. The rest are carried over and counted.

Every lead ends with one disposition, and the gate WARNs `stream-leads` on one without:

| Disposition | Meaning |
|---|---|
| `entry:<entry-id>` | this fire published it |
| `update:<entry-id>` | this fire wrote a changelog record for it |
| `covered:<entry-id>` | earlier entries carry all its CVEs. An exploited lead whose entry does not say so (`store.says_exploited: false`) is still a status change for that entry |
| `dropped:<reason>` with a `note` | `gate` (fails PD-11), `scope` (a scope rule of the profile), `no-detail` (no source beyond the CVE record), `duplicate` (another lead or candidate carries it), `carried` (not researched, stays for the next fire) |

The tool fills the first three, `covered` already in Phase 0, and the fire sets the drops with `stream-drop`. The audit reads the leads without an entry (`stream --review`).

### Rule admission

A rule about any CVE with the action `entry` admits a flaw without triage. As shipped there is one: an exploited flaw in a well-known product, published at most 90 days ago, unless only the vendor runs the product or Microsoft says that customers have nothing to do. The file is the only place that says so, and an organization may set others. A score alone admits nothing in the shipped rules. [`config/well-known-products.yaml`](../config/well-known-products.yaml) holds the named groups of products that a rule can ask for (`known-product`, `group = <key>`). It says nothing about what happens with a flaw. It is no attack surface: nothing that decides about the organization reads it. A `GHSA-…` row is in no group.

What such a rule admits is a **due finding** in `due[]` of `work/<run-id>/cve-stream.json`: `id` (`due-` and eight hex digits), `rule` (the name of the rule), `family` (the product's first group, or null), `vendor`, `product`, `cves`, `facts`, `refs`, `covered_by`, `history`, `first_day`, `carried`, `wait` and `disposition`. It has no priority. Rows of one vendor, group and day are one finding, and so are rows that share an advisory. At most `due_per_fire` (8 as shipped) reach one fire, exploited ones first. The rest stand in `due_carried[]` and come back in the next fire.

The main agent composes each one by [`prompts/rule-admitted.md`](../prompts/rule-admitted.md) and sets the priority by the same bars as for every entry. The entry carries:

```yaml
rule_admission:
  ids: ["due-1a2b3c4d"]            # the due findings this entry covers. Several of one release are one entry
  rule: "exploited-in-a-well-known-product"   # its name in config/vulnerability-rules.yaml
  family: "network-edge"           # the key of the product's group, or null
  computed_at: "2026-12-28T03:57Z"
```

- Optional, on any kind, with the CVEs of the finding in `cves[]`. It replaces the relevance decision and nothing else: sources, citations, rating, verification and the changelog are those of every entry.
- A flaw that an entry covers gets an `update` with the block (`fields: [rule_admission]`), `internal: true` when a reader learns nothing. An entry may carry `rule_advisory` as well.
- `rule` holds a name of the rules file, or one that an event of `state/cve_history.jsonl` holds, so an entry stays valid after its rule left the file.
- Unlike `rule_advisory`, the block gives an update on an entry older than 30 days no right to a change line.

Every due finding ends with one disposition:

| Disposition | Set by | Meaning |
|---|---|---|
| `entry:<entry-id>`, `update:<entry-id>` | `stream-close`, from the block | this fire wrote it |
| `covered` | the tool, or `due … covered` | entries have every CVE of it, and say so where one is exploited. The command refuses while a CVE is missing, or while an exploited CVE does not have `exploited` in the entry's `cves[].status` |
| `wait` | `due … wait` | no page can be cited. The note says what was tried, and the next fire gets it again |
| `mismatch` | `due … mismatch` | the record is about another product than the list means. It becomes a lead of the same fire |
| `scope` | the tool | a scope exclusion of the profile covers it in full. Never on an exploited flaw |
| `withdrawn` | the tool | the record of every CVE was withdrawn |
| `rule-no-longer-met` | the tool | a later read changed a fact, and no rule with the action `entry` holds any more. The note names the rule and the word that fails. When a `lead` rule holds, the flaw goes on as a lead. A waiting lead that no rule raises any more ends with the same word (`ended[]`, below) |

No word says that a finding is not relevant. The gate check `rule-admissions` WARNs on a due finding of this fire without a disposition, and on one whose entry lacks a CVE of it in `cves[]`: an entry settles a finding only when every CVE stands in `cves[]` of an entry. It FAILs an id in a block that this fire added and that its `cve-stream.json` does not hold. A finding that was carried three times, or that waits for a page for 14 days, is named under `Coverage gaps:` in the run record.

**Two more keys of the fire's file** `cve-stream.json`. `ended[]` lists each waiting lead about any flaw that no rule raises any more, or that an `ignore` rule sets aside now. The history gets its end. A waiting lead about one of the organization's own products just leaves the queue and gets no such end yet. `rules_error` stands there only when the rules or the product groups could not be read, with the reason. Then no rule made an entry or a lead, what waited still waits, and the gate WARNs under `stream-leads`.

### The state file

A source that cannot be read keeps its cursor and leaves a hole. Without the CVE list or KEV the read has `status: source-unread`, and the next one starts at the last good read. A single changed record that could not be read waits in `cursor.unread`: up to five reads ask for it again, then a note gives it up.

Fields of `state/cve_stream.json` that other tools may read:

| Field | Meaning |
|---|---|
| `version` | 2. Version 1 is read, and the next write brings it up to date |
| `leads[].rule`, `why` | The name of the rule, and the fact behind it: `exploited`, `public-exploit`, `critical` (a rule that asks for a score) or `rule`. On a CVE that came back `why` is the new fact. The oldest leads have another word in `rule` |
| `leads[].product_id`, `vendor_id` | The ids of this platform, null when unknown |
| `leads[].cpe`, `purl`, `vendor_cpe` | The standard names, lists and one word. Never used to match |
| `leads[].found_at` | When a run between two fires found it (`run_id` ends with `-watch`, id `W01` and up), else null |
| `leads[].returned`, `history` | Why a dropped CVE came back, with up to five of its earlier events, the last drop first. Such a lead holds one CVE |
| `due[]` | The due findings, open and settled ones of 14 days, in the shape of § Rule admission with their `run_id` |
| `cursor`, `sources` | How far each source was read, and the state of the last read |
| `reads[]` | One row a read for 90 days: `at`, `by` (the run), `read`, `met`, `leads`, `rows` (rows written), `due` |
| `kev` | `read_at` is the last full read of the KEV catalogue. `listed` maps each CVE that an entry or `state/cve_history.jsonl` names to the day CISA added it. A failed read leaves both as they were. A CVE that is missing there was not in the catalogue at that time, which does not say that nobody exploits it |

When two branches changed the file, the merge keeps the higher `version`, the leads and due findings of both sides, the decision over the open copy, every row of `reads[]`, and carries over no id that one side has decided. Open due findings that share a CVE become one, with the older id and first day and the facts of the newest read, so no flaw is due under two ids. Each read does the same.

**The rows stay apart from the entries.** The rows, the stream and an instance's computed advisories (`state/vuln/advisories.json`) are marked computed and not reviewed. They enter the feed only as an entry: a lead after the relevance gate, a due finding through a rule with the action `entry`, an advisory through its rule (§ Rule advisory). Leads and advisories that rest on the profile's products stay under `state/vuln/`, never in `state/cve_stream.json`. A flaw without a public record or advisory is invisible to the stream.

### CVE history

`state/cve_history.jsonl` keeps what was decided about a CVE, one CVE a line, sorted by id. What it is for, and when a dropped CVE returns: [vulnerability-layer.md](vulnerability-layer.md#the-history-of-a-cve). The decision is [0050](adr/0050-a-dropped-cve-keeps-its-history-and-returns-on-a-new-fact.md).

```json
{"id": "CVE-2026-1234", "events": [
  {"at": "2026-12-18T04:31Z", "run": "2026-12-18T0355Z-intel", "what": "dropped", "why": "gate",
   "note": "Needs an administrator login.",
   "facts": {"score": 8.6, "by": "cna", "cisa": "none", "auto": "no", "impact": "partial", "kev": null, "scored": false}}]}
```

| `what` | Written when | `why` | By |
|---|---|---|---|
| `lead` | A rule with the action `lead` raised the CVE for the first time | `exploited`, `public-exploit`, `critical` (a rule asked for a score), `rule` (none of these) | `stream-close`, `watch` |
| `admitted` | A rule with the action `entry` took it, so an entry follows without triage | `exploited`, `score`, `rule` | `stream-close`, `watch` |
| `dropped` | A fire dropped its lead for good, or the entry that came from the lead does not name it (`not-in-entry`, the note holds the entry id), or a `borderline-drop:` line of the run record names it in its subject. A waiting lead that no rule raises any more, or that an `ignore` rule sets aside (`rule-no-longer-met`), or whose record was withdrawn (`no-detail`). For a due finding: a scope exclusion (`scope`), a withdrawn record (`no-detail`), or no `entry` rule that holds any more and no lead either (`rule-no-longer-met`) | `gate`, `scope`, `no-detail`, `duplicate`, `not-in-entry`, `borderline` or `rule-no-longer-met` | Leads and due findings: `stream-close`. Lines of the notes: `history <run-id>`, called by `publish_run.py push` |
| `returned` | A dropped CVE met a new fact, and a rule holds for it | `exploited`, `public-exploit`, `critical` | `stream-close`, `watch` |
| `exploited` | It is exploited now and an entry says so already, so no lead was due | `kev`, `cisa`, `euvd`, `msrc` | `stream-close`, `watch` |
| `weaker` | A source took back what it said, so the row says less than the row on file did. Written for any CVE with a row, also one that no rule ever raised | `kev-removed` (CISA KEV no longer lists it), `cisa-not-active` (CISA's assessment no longer says exploited), `no-public-exploit` (no source names a public exploit any more). One event names the strongest, its note the others | `stream-close`, `watch` |

- `at`, `run` and `what` identify an event. A second call for the same run adds nothing, and an event is never edited or removed.
- `facts` is the public record at that moment. `by` says who gave the score, `scored` whether a rule that asks for a score held. `exploited` is there only when EUVD or Microsoft said it. `facts` is null where the record was not read, and for drops from before the history was kept.
- `rule`, optional, is the name of the rule. The oldest events have none.
- `name`, optional, is the product as the public record or the drop line writes it, never a component of the profile.
- A lead that is carried over is no event. An entry that was published, updated or corrected is not stored either: the site derives it from the entry.
- An id is a CVE id or a `GHSA-…` id. An event stays under the id it was written for, also when the advisory gets a CVE id later.
- The last of `lead`, `returned`, `admitted` and `dropped` decides the status (§ Vulnerability rows). An `exploited` or `weaker` event changes none, and a CVE with `weaker` events alone is `tracked`. Two `weaker` events are two facts: a merge takes the event of a watch and that of a fire for one only when they give the same reason on the same day.
- Two branches merge by CVE and event. Leads that rest on the profile's products have the same file under `state/vuln/`.
- `publish_run.py push` writes it before the gate, the build and the commit, so all three see it. A failure prints a line and never stops a publish. `state/cves_seen.json` stays the index the gate checks.

On the site the history gives the status on `/vulnerabilities/`, the block "What was decided" on the page of a CVE, a page for a CVE that was only a lead or a drop, and `data/cve-history.json` (every CVE with its state and events, `status: incomplete` when a part of the state file could not be read). In `data/cves.json` each CVE has `triage` with `state`, `since` and `came_back`. `data/cves.csv` has the columns `state` and `came_back`. It holds only CVEs that an entry carries, so its `state` is always `entry`. In the data files the fourth state is `named`: a text or `state/cves_seen.json` has the id, and nothing was decided about it. The fifth is `weaker`: no entry holds or names the CVE and no rule raised it, and a source took back what it said (`reason` says what, `since` when). It claims no finding and no decision, and `python3 tools/vuln.py history <CVE>` says the same. On `/vulnerabilities/` such a CVE is `tracked`.

### Rule advisory

A rule of `config/vulnerability-rules.yaml` about the organization's own products (the words of `attack_surface`) with the action `entry` admits a flaw without triage ([0072](adr/0072-rules-in-a-config-file-decide-what-becomes-an-entry-and-what.md)). `tools/vuln.py advisories` lists what is to be written, a research agent reads the sources, and the main agent composes a normal entry ([`prompts/computed-advisory.md`](../prompts/computed-advisory.md), in words: [vulnerability-layer.md](vulnerability-layer.md#from-a-rule-to-an-entry)). The entry carries:

```yaml
rule_advisory:
  ids: ["adv-1a2b3c4d"]              # append only: a new target update gives a new id
  component: "Example Gateway"       # the name in the profile
  product_id: "product:example-gateway"   # or null
  rule: "own-affected-exposed-and-severe"   # its name in config/vulnerability-rules.yaml
  computed_at: "2026-12-26T03:57Z"
```

- Optional, on `kind: vulnerability` only. It replaces the relevance decision and nothing else: sources, citations, rating, verification and the changelog are those of every entry.
- `work/<run-id>/advisories.json` holds the fire's list. It exists only when there is one. `state` is `new` (no entry has its id), `changed` (an entry of the component has some of its CVEs under another id), `written` or `waiting` (no page could be cited, set by `advisory-wait`). It has no priority: the agent sets it by the same bars as for every entry. `held_by` names the entries about the product that hold its CVEs, `references` the other entries on them.
- An entry that holds all its CVEs gets an `update` with the block. A changed advisory gets an `update` on its own entry. Otherwise it is a new entry that names the entries in `held_by` and `references` under `references[]`.
- In that file `entry` is only the advisory's own entry.
- The gate WARNs `rule-advisories` when one of the first ten advisories that are not `written` has neither an entry or update of this fire nor a note of this fire on what was tried. It FAILs the same check when an entry this fire wrote or updated has an id in `rule_advisory.ids` that this fire's `advisories.json` does not have.
- The block names a component of the organization. An instance with real values stays private.

## Run records — `runs/YYYY-MM-DD/<run-id>.md`

One file per fire: `run_record.py init` writes its skeleton before Phase 1, and the tools complete it through Phase 6. Frontmatter is the
complete machine-readable telemetry record; the body is the human-readable **verification & coverage
notes**.

Run records are immutable once their fire completes (unlike entries, which
are living records — a run record is telemetry about one fire and has no
"current state" to maintain), with exactly two same-fire in-place updates
permitted: the same-minute retry (idempotent run_id) and the **Phase 7
publish-status amendment** — after the publish poll, the fire updates
`publish_status`/`publish_checked_at`/`publish_note` in place, commits
`run: <run-id> publish-status`, and re-pushes the feature branch
(fire-and-forget; auto-merge promotes it). The amendment also covers
`publish_notifications`: `live` writes it, and `publish_run.py <run-id>
notified` commits the outcomes as `run: <run-id> notifications`
([0057](adr/0057-every-notification-leaves-a-record.md)), only while
`deployment.notify` names a channel. No other field is ever edited
after commit, and no later fire edits an earlier fire's record.

An optional `stood_down: <reason>` field (non-empty string) marks a fire that
legitimately aborted **before Phase 1** spawned any research/verification
workers — e.g. the quality audit's duplicate-audit guard (gap since the last
audit < 72 h). Such a fire still writes a run record (run-record-per-fire is
never waived) but carries an empty `sub_agents` block, since no sub-agents
ran; the mechanical gate exempts the `sub_agents` requirement only when
`stood_down` is set. The mandatory verification iteration still runs (scoped
to the run record). Normal fires omit `stood_down`.

```yaml
---
schema: 1
run_id: 2026-07-03T0412Z-intel
kind: intel                    # intel | audit (matches the run-id suffix)
date: "2026-07-03"
started: "2026-07-03T04:12:03Z"
completed: "2026-07-03T04:31:40Z"
duration_seconds: 1177
harness: opencode              # only on a local run (claude-code | opencode), from CTIPILOT_HARNESS. A record without it is the cloud routine on Claude Code
model: "…"                     # main-agent friendly name (self-ID: harness prompt line; env vars as marked fallback). On a local run model and model_id are the launcher's CTIPILOT_MODEL_* values
model_id: "…"
prompt_version: "v4.17"
window_hours: 24               # recency window this run covered: gap_hours + 2, at least 24 (tools/cadence.py)
gap_hours: 7                   # hours since the previous intel run that swept (PD-7, an audit never anchors it)
entries_published: 3           # NEW entry files this run (run_id == this run)
entries_updated: 1             # existing entries this run appended an updates[] record to
updated_entry_ids:             # their ids — len == entries_updated; [] when none
  - 2026-07-01/some-earlier-entry
deep_dive: null                # entry id of a deep-dive entry published this run, or null
sub_agents:                    # S1 to S4, S5 to S9 when there is work for them. Audit fires: truth-pass and re-sweep workers
  S1:
    model: "…"
    model_id: "…"
    started_at: "…"
    ended_at: "…"
    duration_seconds: 279
    sources_attempted: [cisa-kev, bsi-de]
    sources_used: [cisa-kev]
    items_returned: 2
    returned: true
    telemetry: {webfetch_calls: 8, websearch_calls: 0, bridge_fetches: 14}
    subagent_tokens: 412000    # from the completion notification (`run_record.py subagent`)
probe:                         # what `fill` takes from the planner and from the stream
  probed: 350                  # source records the planner read
  quiet: [bsi-de, enisa-euvd]  # swept by a tool, so no agent has to: feeds without news, and
                               # the records whose source the vulnerability stream read (EUVD, GitHub).
                               # `essential-coverage` counts them as attempted
  new: 37                      # items in the feeds that had some
  failed: []                   # records whose feed failed or is outdated. An agent gets them
fetch_failures: []             # {id, url_tried, fetch_method, status_code,
                               #  error_class, error_message, attempted_methods, mitigation_applied, covered_anyway}
bridge_uses: []                # {id, method, outcome}. Optional: since v4.170 no fire is asked for it
sources_changed: []            # {id, change, from, to, reason}
entities_added: []             # registry keys added this run
entries_dropped_by_verification: 0
publish_status: pending        # pending | ok | main-only — machine-auditable publish outcome.
                               # Written `pending` at the Phase 6 commit; the SAME fire amends
                               # it in place after Phase 7's poll (ok = the confirmation that
                               # `deployment.confirm` asks for succeeded, by default the record on
                               # main and the run on the site, or none is configured. main-only =
                               # record on main but the site rebuild never confirmed) and pushes the
                               # amendment. A record still `pending` on main means the fire died
                               # before Phase 7 or the amendment push failed — an operator signal
                               # either way.
publish_checked_at: null       # UTC timestamp of the Phase 7 poll that set publish_status
publish_note: null             # free-text reason detail (e.g. "site polling disabled",
                               # "auto-merge pending at deadline")
publish_notifications:         # optional: one row per entry, and one per message about a broken
                               # pipeline. `live` writes `owed` in the same amendment,
                               # `publish_run.py <run-id> notified` the outcome, committed as
                               # `run: <run-id> notifications`. Absent when there was nothing to
                               # notify, while no channel is in use (`deployment.notify`)
  - about: 2026-12-25/some-entry   # an entry id, or `pipeline`
    outcome: sent              # owed (printed, no outcome yet) | sent | withheld | failed
    reason: "…"                # on withheld and failed only
    at: "2026-12-25T05:10:00Z"
truth_entries_read: 89         # audits only: entries the truth passes read
truth_entries_factual_error: 9 # audits only: of these, with a factual error by the audit's final verdict
verification_iterations: 2
verification_residual_count: 0 # never 0 when the final iteration was NEEDS_FIXES
verification:
  confirmation_waived: null    # optional: non-null string ONLY when the run published
                               # on a CLEAN that no second pass confirmed (single CLEAN at the
                               # iteration cap, confirmation spawn blocked) — the reason, verbatim. Normal confirmed-CLEAN
                               # publishes omit it. `check_run.py` FAILs an unconfirmed final
                               # CLEAN unless this (or the cap) explains it,
                               # or it is a `fix-check` after a NEEDS_FIXES (rule 5).
  budget_cut: null             # optional (audits only): the reason an audit's verifier budget
                               # (claims) ended the loop, written by `run_record.py verification render
                               # --budget-cut`, and it explains an unconfirmed final CLEAN as a WARN
  iterations:                  # a CLEAN publish requires the final TWO iterations both CLEAN,
                               # each a cold pass of the one `cti-verification` definition
    - n: 1
      role: first              # first | post-fix | confirmation | fix-check (the scope claim_ledger.py wrote)
      shards: 1                # parallel verifiers that together formed this iteration
      model: "…"
      model_id: "…"
      subagent_type: cti-verification   # the verifier definition spawned
      started_at: "…"
      ended_at: "…"
      duration_seconds: 240
      verdict: CLEAN           # CLEAN | NEEDS_FIXES
      truth: 0                 # F1–F4 + F13–F15
      editorial: 0             # F5–F10 + F12 + F16–F18
      advisory: 0              # F11
      claims_in_scope: 214     # the claim-ledger claims this pass had to answer for
      claims_checked: 214      # rows in verification.iter<N>.claims.yaml (== in-scope
                               # for a complete pass; an incomplete pass's CLEAN never counts)
      complete: true           # every in-scope claim answered
      subagent_tokens: 520000  # summed over the iteration's shards
      findings: []             # rich per-finding records; a `(low confidence)`
                               # finding (and on audits a non-F4 `(pre-existing)` one) counts
                               # as advisory
    - n: 2                     # the confirmation pass — an independent cold read, also CLEAN
      role: confirmation
      model: "…"
      model_id: "…"
      subagent_type: cti-verification
      started_at: "…"
      ended_at: "…"
      duration_seconds: 210
      verdict: CLEAN
      truth: 0
      editorial: 0
      advisory: 0
      findings: []
---

## Verification & coverage notes

Per run: borderline drops with reasons, single-source
items and their carve-outs, reduced-confidence inclusions, contradictions,
out-of-window drops, stalled sub-agents, and the parseable lines —
`Coverage gaps: …`, `Attack surface: …`, `Closed-source intake: …`,
`Essential-coverage: …`. While the profile names an intel provider, the
generated facts line says for each one whether the fire read it, and why not
(`intel providers: <id> read (<n> of <limit> calls), <id> not read
(<reason>)`), from `work/<run-id>/providers/calls.tsv`.
```

A note records a decision, not the facts behind it: it names
the entry it concerns by id and says what was decided, a dropped or held
item gives the rule it failed and the one fact the decision turns on, and
no note retells what an entry or its sources say. The generated facts line
already lists every new entry and record. A finding on the notes is fixed by
cutting the note and never on its own keeps the verifier loop going
(`prompts/cti-run.md` Phase 5.7 § Decision rules).

Every count, clock and id in the record is generated, never
typed: `tools/run_record.py fill` writes the counters (`entries_published`,
`entries_updated`, `updated_entry_ids`, `entities_added`), `restamp` the
clock (`completed`, `duration_seconds` from `main.started_at`), `subagent`
each `sub_agents` block from the agent's own header lines, `verification
ingest` / `render` the iteration records and the `verification` block, and
`publish` and `notify` the Phase 7 amendment, both through `publish_run.py`.
In an audit's record `fill` also writes how many entries the truth passes read
and how many held a factual error
([0058](adr/0058-latency-runs-from-timestamps-and-the-audit-s-error-count-is.md)).
`facts` prints a `- Facts (generated): …`
line (records by type, internal count, updated ids, registry keys added,
`cves_seen` adds and bumps, KEV-window dispositions, open backlog rows with
hold dates, probe stats, the numbers of the vulnerability stream (`CVE stream:
read <n> records, <n> leads, <n> dropped, <n> due findings (…)`, with the due
findings by outcome and those carried) also at zero, and on audits the G-sweep
and truth-pass counts),
and `fill` writes that line under the notes heading and refreshes it on
every run. `check_run.py` WARNs (`run-facts`) when the
line drifts from disk.

Each day page ends with one line for each run of that day, and
`/runs/<run-id>/` shows one run's notes whole. The landing page shows
none. The run tables of the Ops dashboard are built from `runs/**`
frontmatter, its cost rows from `retros/**`.

## Run retrospectives — `retros/YYYY-MM-DD/<run-id>.md`

Every intel fire and every audit ends with the agent's own account of the
fire, written in Phase 6 step 0 after the verifier loop and committed with
the run. It answers the operator's standing questions as eight required
`##` sections: what went well, what needs improvement, what the agent
would have liked to know from the start, what would make the setup better,
what it is unsure about, what cost the most tokens and resources, what took
long, and how to run it cheaper at the same or better quality.

The frontmatter carries `retro_of`, `run_kind`, `prompt_version`,
`written_at`, a generated `facts` block (`tools/retro.py template` reads the
run record and `work/<run-id>/`: duration, window and gap, entry counts,
per-agent minutes, tokens, tool uses and web searches, verifier roles and
verdicts, gate runs, probe counts), an optional `usage.operator` block the
operator adds from the session's usage report (`retro.py usage`, `retro.py
digest` prints its figure beside the estimate), and
`suggestions[]`:

```yaml
suggestions:
  - id: R1                      # R<n>, unique in the file
    area: research              # research sources triage composition verification gate state publish tooling prompt cost content other
    target: tools/plan_sweep.py # the file, phase or source it would change
    problem: "…"                # one or two sentences
    evidence: "…"               # a file, line or number from this fire
    proposal: "…"
    effect: [tokens, time]      # tokens time quality recall reliability
    confidence: medium          # high medium low
    from: S2                    # optional: the sub-agent that raised it
```

Research sub-agents add a `retro:` block (friction, cost, suggestion) to
their findings file and verifiers close their report with `## Retro`;
`template` folds both into a generated `## Sub-agent notes` section.

A retro is the fire's claim about itself, not a change. The quality audit
decides every suggestion (Phase 3 item 14): it checks the claim against the
artefacts, then adopts it as a fix, rejects it with the evidence, defers it
with a condition, or marks it a duplicate, recording the decision with
`retro.py dispose`. Decisions are appended to
`retros/dispositions/<by>.yaml`, one file per deciding run or session, so
two writers never touch one file; the latest decision per suggestion wins
and the retro file itself is never rewritten by a decision. `retro.py
digest` lists what is open across retros, most-named targets first, and
with `--prompt` prints a brief for an improvement agent. The gate FAILs an
intel or audit run without a well-formed retro (full gate only, not
`--pre-verify`), WARNs a facts block that drifted from the run record, and
under `--all` WARNs every suggestion undecided after 21 days.

## Dedup across runs — how overlap is prevented

1. **Preflight scan.** Every run builds
   `work/<run-id>/prior_coverage.json` by scanning `entries/` for the last
   14 days, longer by the length of a pause, earlier fires of the same day
   included. Records carry: entry id, title,
   headline, `summary`, kind, CVE ids, entity keys, primary URL,
   `discovered_at`, `updated_at`, the record count and the last record's
   summary. The file is the tools' index, never read whole by an agent.
2. **Compose-time dedup (14 days, by lookup).** `tools/coverage_lookup.py
   brief` renders the index as a compact coverage brief, one line per entry
   (id, last activity, headline, CVE ids, entity keys, latest development),
   which the main agent reads once (research agents read its slim
   `prior_coverage_brief.research.md` view).
   `coverage_lookup.py check <run-id> <CVE…> "<name>" <url>` (or `--file`
   with the run's candidate list) prints the full record of every entry a
   candidate matches (a name more than three in-window entries carry
   prints its three most relevant whole and a line for each other, and
   an entry appears whole once per call). The main agent never writes a new entry for a
   candidate whose CVE ids or entity keys match an in-window entry from
   **any** run in those 14 days: the candidate is either an `updates[]`
   record on that entry (material delta) or nothing.
3. **Metadata check (store-wide, older than 14 days).** `coverage_lookup.py
   check` also consults the store-wide CVE index (`state/cves_seen.json`),
   so an old CVE re-surfacing is still recognised and handled the same way
   (a record on the existing entry). Entity names resolve through
   `coverage_lookup.py entity` against `entities/registry.yaml` (keys,
   aliases, tombstones followed), never by reading the registry whole. A
   name the registry never got resolves to nothing, so the weekly audit
   runs `coverage_lookup.py unkeyed` and keys or aliases every actor
   designation two or more entries name.
4. **Fetch-time dedup.** Research sub-agents read the coverage brief before
   fetching and run `coverage_lookup.py check` on anything close, skipping
   already-covered items unless they hold a material delta (returned as
   `novelty: update-of:<entry-id>`). Within one fire, agents claim a story
   with `tools/claim.py` (ledger `work/<run-id>/claimed.tsv`) before
   drilling it, so two domains never research the same item: a shared CVE
   id, URL or key refuses the claim, and a claim whose words match another
   agent's asks the agent to compare them.
5. **Mechanical gate.** `tools/check_run.py` FAILs a new entry whose CVE set
   intersects **any** existing entry (store-wide, any age) unless the new
   entry lists that entry in `references[]` — the explicit, reviewable
   statement that this is a distinct finding building on the older one, not
   a duplicate — and WARNs on entity-key overlap inside 14 days, except
   where both entries carry their own disjoint CVEs and share only
   `product` entities (a shared Debian or Ubuntu product is no
   relation between two different flaws). Entries updated by the run are
   exempt (the record IS the dedup decision).

## Rendering: the brief is a query

- **`/` (the landing page)**: the live rolling brief, grouped by
  **priority**. A finding stands in it when it was first published in the
  window (new), or when an update or correction with a change line falls in it
  (changed, § The change line). Inside a group new comes before changed, then the home
  region, then the latest. A new row carries the headline, the first sentence
  of the summary and the facts. A changed row leads with the change line and
  then names the finding. Quiet updates wait in a closed list under the feed,
  with the other corrections that moved a task or the priority.
  The reader picks the last 24 hours, 2, 3 or 7 days, and a button under the
  feed adds one more day. The default is **24 h**, server-rendered and readable without
  JavaScript. For any other window JS picks the rows from
  `data/timeline.json` (last ~35 days of entries by activity + run records,
  `data/briefbook.json` without the card HTML and the `guidance` lines, plus
  each entry's rows and tasks as `feed`). The filter bar also orders the feed
  by run.
  The tab **Tasks** lists the do-now tasks of the findings shown, in feed
  order. Each has a done mark kept in the reader's browser only
  (`localStorage` `cti-actions-done`, keyed by the entry id and a hash of the
  task text, so a rewritten task reopens, pruned after 45 days), the tab
  counts them, and *Copy as checklist* writes done tasks as `- [x]`.
- **`/changes/` + `data/changes.json`**: every reader-facing changelog record,
  newest day first. Records that returned a finding stand open, the rest of
  each day folds. The JSON holds the last 35 days, each record with
  `returns`, `kind`, `line` and `derived` (true when the build read kind and
  line from an older record's fields and summary). `type: correction` with
  `returns: true` says that the earlier task or priority was wrong. The
  `change` and `latest_change` of the other data files carry
  `type: "correction"` for such a record only.
- **`/daily/YYYY-MM-DD/`** — one settled page per **completed** UTC day
  (the still-rolling day lives only in the landing-page brief), in the layout of the
  live brief: the rows by priority, the critical group first, smaller updates and
  corrections behind folds, the tasks on their own tab, and one line for each run of
  that day at the end, with a link to its page. `/daily/` is the
  newest-first archive; daily RSS keys on these.
- **`/entries/YYYY-MM-DD/<slug>/`**: the entry permalink, decision first.
  Title and last change, "Do now", the facts a responder checks first (product,
  CVE, exploitation, fix), what happened, the labelled lines as Affected, Detect,
  Triage and Decide, then the reference part: sources, quotes, techniques,
  rating, history and the record. A long analysis shows its summary with the
  full text behind a fold, and `## Depth` and quotes fold too. Order and folds are
  decided at render time (`site/reader_view.py`), so an entry of any age gets
  the same page and no file changes.
- **Feeds** — `feed-items.xml` (one item per entry, `<pubDate>` =
  `discovered_at` — true discovery latency, not commit time — **plus one
  item per changelog record**, `<pubDate>` = its `at`) + the sector
  slices from `config/branding.yaml` `feeds.sector_slices` (this
  deployment: `feed-public-sector.xml`) + the act-now slice
  `feed-signal.xml` (critical, high or exploited) + the daily digest feed.
  The first category of an item in a per-entry feed is
  its finding's priority (`priority:critical`, `priority:high`,
  `priority:notable`, `priority:routine`). Filter on it, not on the title.
- **`data/alerts.json`** — last 7 days (by activity moment) of
  `critical`/`high` entries with headline, summary, immediate_action,
  entities, CVEs, techniques, `updated_at`, compact `updates[]` and
  `guidance` (the entry's Exposure, Detection, Triage and Defender
  takeaway lines as separate Markdown fields, null where absent, so a
  triage agent reads them field by field): the file an alerting consumer
  polls. The STIX property extension carries the same four lines on each
  report that has them. The report's `description` carries them too, with the
  tasks, because most platforms skip a foreign extension.
- **`data/cves.json`, `data/cves.csv`**: one row per covered CVE. No row takes
  one entry's fix for all. Where the entries of a CVE differ, `by_entry[]`
  holds each entry's `{entry_id, title, priority, products[], affected,
  fixed}`, and `affected` and `fixed` read `<product>: <text> | <product>:
  <text>`. `cvss_version` is the CVSS version of the score or null, and the last
  column of the CSV.
- **`data/entries.json`**: every entry for a tool that matches an inventory,
  in the order of the ids: `id`, `headline`, `kind`, `priority`,
  `legacy_unverified` (the key of the other data files, see the label "not
  re-verified" below), `discovered_at`,
  `updated_at`, `last_changed_at`, `permalink`, `markdown_url`,
  `affected_products[]` as `{name, product_id, vendor_id}` (an id is null
  where the name resolves to none) and `cves[]` as `{id, affected, fixed}`. A
  row of an entry with structured versions (§ Field semantics) also has
  `affected_ranges[]`, each range with the `product_id` of its product,
  `fixed_versions[]` and `ranges_complete`. A row without them has none of
  the three keys, never an empty list. `products{}` maps every `product:` key
  to `name`, `vendor_id` and, where the record has them, `aliases[]`, `cpe[]`,
  `purl[]`, `summary` and `summary_source`, and a folded key to `merged_into`.
  The file holds the whole store and is written with every build.
- **`schema` and the schemas.** Every data file with an object at the top
  carries `schema` (`1`): while the number stays, keys are added and none is
  renamed or removed. `data/search.json` is a list and `data/cves.csv` a
  table, so they carry none. `data/schemas/` holds a JSON Schema for each file
  a matcher reads (`entries`, `cves`, `vulns-index`, `vulns-rows`,
  `vulns-facts`), from `site/schemas/`. A schema allows a key it does not
  name. [matching.md](matching.md) is the contract for such a tool: which file
  for what, how to match, and what an absent value means.
- **`/hunt/` + `data/hunts.json`**: the hunt backlog, every entry with a
  Detection line whose last reader-facing change falls in the last 30
  days, by priority then newest first, with its Detection and Triage
  lines (Triage null where the entry has no honest discriminator), the
  techniques it maps, its resolved product keys and its Navigator layer.
  The detection engineer's queue, beside the responder's Action Items.
  An incident that maps no technique is left out, since its sources state
  no behaviour and its Detection line could only say so. `detection` is the
  Markdown text of the line and never changes its form. A record whose
  Detection part is a list of items (§ Detection code) carries
  `detection_items[]` beside it, the same list as data: `{telemetry, text,
  code}` per item. `telemetry` is the value of `telemetry_classes` the item
  opens with, or `null` where it opens with none (only an older entry that
  gained code has such an item, the gate holds every new one to a class).
  `text` is the sign as Markdown with its citation. `code` stands
  only on an item with a block: `{format, origin, license, text}`, `origin`
  `derived` or `source`, `license` only on a block taken from a source,
  `text` the code without its fence and its indent. The key is optional: a
  record of an entry from before the list form does not have it, and
  `site/data_keys.json` names it with `?`, as it names `code` and
  `license`. This is the one file that holds
  the items as data. `data/alerts.json`, the guidance of `data/briefbook.json`,
  the STIX report and the MISP event carry the Detection text as it is, with
  its code, so no id of an older entry moves and `TEXT_FORMAT_AT` stays.
  The text and the items of one record say the same: where an entry in the
  list form has a second Detection line (the gate warns), the text is both
  lines and the items are those of both, in order. An older entry keeps the
  text it had, its first Detection line.
  Wherever a block is shown as HTML, it stands once per item, under its sign,
  with one line that names its format, its origin and how far it was checked:
  "structure checked, not tested on live data" for `sigma`, "not checked, not
  tested" for any other format. That holds for the finding page, `/hunt/`,
  the page of a name, a changelog block, and the card of an entry, which is
  the item of the daily feed, the first half of an item of the item feeds
  and `html` of `data/briefbook.json`. The line comes from one function
  (`components.code_line`). The labelled lines that follow the card in an
  item feed name the signs and do not repeat the code.
- **`/threat-model/` + `data/threat-model.json`**:
  the threat model (§ Threat model), one payload for the page and the JSON. It
  shows the whole organization part (attack surface, services, suppliers,
  scope exclusions), every requirement, event and scenario, the landscape
  with its evidence and confidence, what is moving, the trend against the
  audit's snapshot, the audit's active pins and what the model does not know.
- **The label "not re-verified"**: an entry `state/legacy_review.json` lists as
  `pending` (made from an old daily brief, and no audit re-verified it) renders the
  verification label "not re-verified" on every card and a caveat on its
  page, and carries `legacy_unverified: true` in `data/briefbook.json`,
  `data/alerts.json`, `data/actions.json`, `data/entries.json` and the STIX
  property extension,
  and the label `not-re-verified` on its STIX report.
  The store text is untouched.
- **`/attack/` + `data/attack.json` + `entities/<key>/attack-layer.json`**
  — the ATT&CK coverage matrix, its client-side overlap dataset, and the
  per-entity, per-entry and per-window Navigator layer exports (§ The
  ATT&CK layer).
- **`/graph/` + `data/graph.json`** — the interactive threat graph over
  all canonical entities, covered CVEs and (toggleable) ATT&CK techniques:
  curated typed edges + derived co-occurrence/CVE/technique edges, each
  with its provenance (§ Relationships).
- **`/stix/` — STIX 2.1 bundle endpoints** (`site/stix_model.py`) — the
  store compiled to STIX 2.1 on every build, pulled like the RSS feeds:
  `bundle.json` (full corpus), `recent.json` (briefbook-window activity,
  reference-closed — the poll target for threat intelligence platforms),
  `entities.json` (core entity graph), `sector-<slug>.json` (the RSS
  sector slices), `extension-schema.json`, and one `stix.json` beside every
  entry permalink (that entry's report, reference-closed, for a manual TIP
  import). One `report` per entry; the
  registry as intrusion-set/campaign/malware/tool/incident (+ trend →
  grouping, policy/report → report); one shared `vulnerability` per CVE;
  `techniques[]` as MITRE's canonical attack-patterns; `relations[]` as
  SROs. Every id is uuid5 over the permanent store key (entry id,
  registry key, CVE id) under the branding-URL namespace, so one finding
  keeps one object forever, the shared-object graph carries the
  cross-brief connections, and re-ingestion is idempotent. A report's `modified` is
  its latest changelog record of any type, or the audit that re-verified an
  old entry when that came later (such a report carries the label
  `not-re-verified` until then), a vulnerability's the last change of
  an entry that states it (or its `last_seen`, when later). An object whose text
  form changed, or that carries that label, is never dated before
  `stix_model.TEXT_FORMAT_AT`
  ([0062](adr/0062-the-exports-carry-tasks-and-guidance-in-core-fields-and-a.md)).
  A CVE in several entries lists affected and fix per finding. Deliberately
  no TAXII server: a static host cannot satisfy the TAXII 2.1 media-type
  / header / filtering MUSTs.
- **`/misp/`: the MISP feed** (`site/misp_model.py`). The
  store as a static feed a MISP instance subscribes to by URL (source
  format "MISP Feed"): `manifest.json`, one `<uuid>.json` event per entry
  and `hashes.csv`. The event uuid is the uuid of the entry's STIX report
  id. Attributes are `vulnerability` (each CVE), `link` (the permalink and
  every cited source) and `text` (the summary, the tasks, and the Exposure,
  Detection, Triage and takeaway lines where the entry has them), all `to_ids: false`
  because the store is IOC-free. Tags: `type:OSINT`, the `admiralty-scale`
  taxonomy for the rating, the `mitre-attack-pattern` galaxy per mapped
  technique, and plain `ctipilot:` tags for priority, kind, registry
  entities and that label. The event timestamp follows the latest
  changelog record of any type, like the STIX report's `modified`, and the
  audit that re-verified an old entry when that came later. An event
  with tasks is never dated before `stix_model.TEXT_FORMAT_AT`.
- **Entity pages, trends, ops, search** — all derived from entries +
  registry + runs. An entity, CVE or product page is for
  the analyst who has to decide what to do: "Do now", the facts, then every
  entry about the entity as the same row the landing page uses, the newest
  open, older ones and passing mentions in folds. The guidance lines, the
  techniques, the connections, the cited sources and the record follow. Covered techniques are searchable.

## What `work/` keeps

A fire commits its folder `work/<run-id>/`. The weekly audit removes the folders older than 14 days with `tools/prune_work.py` ([0077](adr/0077-work-folders-keep-14-days-and-state-keeps-what-later-fires.md)). The history of git keeps them: `git log --oneline -- work/<folder>` finds the commits, `git show <commit>:work/<folder>/<file>` prints a file. A shallow clone needs `git fetch --deepen` first.

**The bound.** The days count back from the start of the newest intel fire that swept, not from today, and a gap before that fire adds its length. While no fire runs, nothing leaves.

**The age of a folder.** A name that begins with a run id, a day or an ISO week has that date. Any other name (a review, a program) has the later of the day in its name and its last commit. Where a shallow clone does not know that commit, the day in the name counts, and a folder without one stays. No name is kept for good. A run that is still open, a folder younger than a day and one with uncommitted changes always stay.

**What `state/` remembers.** Later fires need five things beyond the 14 days. The tool that owns each one writes it, reads it first and takes the folders of `work/` as the newer addition:

| File | Holds | Written by |
|---|---|---|
| `state/watch_snapshots.json` | The newest snapshot of each watched page: hashes, no text | `revision_watch.py check`, every fire |
| `state/threat_memory.json` | When a fire last searched a name or asked a question (up to 100 days) | `threat_model.py`, called by the planner of every fire |
| `state/claim_readings.json` | Which run read a claim as correct and the hash of the page it read | `claim_ledger.py --truth`, the audit |
| `state/audit_results.json` | The verdicts of audits whose run record has no count, the settled claims each audit sampled, and the claims a fire changed that no pass has read since | `claim_ledger.py --truth` through `run_summary.py`, the audit. The unread claims only by `prune_work.py --save` |
| `state/legacy_review.json` (`answered`, `verdicts`) | Which audit answered an entry's claims, and its verdict on the entry | `legacy_review.py --unaudited --done`, the audit |

`python3 tools/prune_work.py --save` folds every folder into all five and may run again at any time. The prune compares them with the folders that would leave and removes nothing while one fact is missing. `tools/merge_state.py` merges each file record by record.

## The mechanical gate

`tools/check_run.py`: read-only, exit 0 required
before the verifier spawns and before every commit. Validates: frontmatter
parses and every field is schema- and taxonomy-valid; folder-date/
discovered_at/slug consistency; source-URL block-list + liveness (honouring
`work/<run-id>/url-liveness.tsv`); evidence shape/presence; evidence quotes
literal-searched on their cited page (`quote-literal`, WARN on a quote
that is not a contiguous passage of the page) and every CVE id in a cited
clause found on that clause's cited page (`citation-cve`, WARN), both
over the direct transports only with bodies cached under
`work/<run-id>/quote-bodies/` (`--page-checks-since DATE` runs the pair over
a date range, the audit's pre-pass; every full run-scope invocation before the record is
committed also appends its output to `work/<run-id>/gate.log` (`--fast` runs are not logged), so a later audit can tell a page the
gate could not read from a quote the verifier missed); priority ⇔
immediate_action consistency; entity refs resolve; registry integrity
(incl. typed-relation vocabulary, endpoint constraints, canonical targets
and source-entry resolution — § Relationships);
the entry lifecycle (`updates[]` shape, `updated_at` mirror, strictly
increasing `at`, 1:1 body-section pairing, record `run_id` resolution, no
silent edit — an entry modified without a record for the modifying run
FAILs, a non-null `update_of` FAILs); `references[]` resolution;
cross-run dedup (store-wide CVE overlap FAILs unless declared in
`references[]`); run counters vs disk (`entries_published`,
`entries_updated` + `updated_entry_ids`, `deep_dive`); rolling-24 h
composition (reported, not gated on a count); CVE sync with
`cves_seen.json`; IOC scan; detection code (`detection-code`, below);
run-record completeness (incl. verification
counters and prompt-version cross-check against `prompts/CHANGELOG.md`);
`sources/sources.json` shape (incl. Admiralty A–F `reliability_codes`);
closed-source citation traceability to `intel/` (no TLP gate); org-triage and
Admiralty-classification vocabulary/placement; the ATT&CK layer (pinned
dataset present + invariant-clean — FAIL; `techniques[]` ids unknown /
revoked / deprecated in the pin — FAIL on the run's own entries,
WARN store-wide; prose-mapped ids missing from the frontmatter — WARN); and
the site smoke tests (`site/test_build.py`). A link into `work/` FAILs, because
the folder leaves the tree (`work-link`): `--all` reads `README.md`, `docs/` and
`prompts/`, the gate on one run only the documents among them that this run
changed.

Checks of what a fire wrote (run scope):
`changelog-fields` (a record's `fields` must name every frontmatter field
its fire changed, plus `body` for an analysis edit; an analysis edit of more
than 12 words carried only by `internal: true` records FAILs, since an
internal record may only re-point a citation or re-word a few words. No published
entry is shortened for its length); `dedup-extended` (two new entries
of one fire sharing a CVE, or a new entry sharing another entry's primary
source URL plus an entity or most of its title, FAIL unless declared in
`references[]`); `run-integrity` (iteration counter vs iterations listed,
`duration_seconds` vs the stamps, a NEEDS_FIXES final pass with no truth or
editorial finding); `entry-shape` (a new body with no inline citation FAILs;
headline over 120 characters, a part over its bound of § The word budget
(entries of earlier versions keep 550 words, 1,100 for a deep dive, judged
when a fire grows the analysis past it), a title over 160 characters on a new entry or lengthened by this fire, a new entry's slug cut inside a word or ending on a stopword, an uncited `sources[]` URL, an inline citation date differing from
its `sources[]` record, an inline citation whose URL has no `sources[]`
record, `no-patch` beside a fixed version, a critical
`immediate_action` naming no fixed version — WARN); `exploitation-consistency`
(WARN on a sentence denying exploitation of a CVE the entry marks exploited);
`reader-text-internals` extended to em dashes, KEV remediation deadlines and
pipeline vocabulary across every reader-facing field; defanged indicators in
the IOC scan; `cves_seen.json` duplicate records and duplicate registry keys
FAIL; an exception inside any check is a `check-crashed` FAIL rather than a
crashed script.

Threat model checks: `threat-model-records` (a broken record FAILs when the fire
wrote it, and WARNs when it did not, so an operator's typo never costs a fire),
`entry-requirements` (FAIL on an id that names no record) and
`threat-model-state`.

Vulnerability stream checks: `stream-leads` (WARN on a lead without a disposition,
§ Leads), `rule-admissions` (WARN on a due finding without one or with a CVE that
no entry holds, FAIL on an id in `rule_admission` that this fire's stream does not
have, § Rule admission) and
`rule-advisories` (WARN on an advisory nobody wrote or explained, FAIL on a made-up
id, § Rule advisory). A run without the file gets no warning. `backlog-ids` warns when a row
that this fire closed in `state/coverage_backlog.md` names an entry id that does
not exist.

Checks against the cited pages and the disk: `citation-tokens` (WARN when a date, version or CVSS score
in a cited clause the run added or changed is absent from that clause's
cited page, and when a "released / fixed / patched on <date>" clause finds
the date only in the page's revision history; absence clauses are exempt);
`run-facts` (WARN, pre-commit, when the record's pasted `- Facts
(generated): …` line differs from what `run_record.py facts` computes from
disk); `fetch-failure-ids` (WARN on a `fetch_failures[].id` that names no
`sources.json` record and is not `unregistered`); `entry-future-timestamp`
(FAIL on a new entry's `discovered_at` or this run's record `at` later than
the clock at gate time); the IOC scan exempts four-part versions the entry's
`cves[].affected` / `fixed` name. `--fast` reads page bodies only from the
fire's cache and skips the site and tool test suites, for fix loops; the
full gate still runs before every verifier spawn and before commit.

`source-date` (WARN when a `sources[].date` a run wrote is the
page's update stamp or two or more days from the publication date the page
marks and prints, while the page prints the cited date nowhere or only as an
update stamp; a URL cited once per revision is exempt). `--page-checks-since`
runs it with the other page checks.

`field-tokens` (WARN when a version that `cves[].fixed`,
`cves[].affected`, `actions[]` or `immediate_action` states appears on none
of the entry's cited pages; a new entry's fields and an updated entry's
changed fields, a version left unverifiable while one of the entry's cited
pages is unreadable). These fields carry no inline citation, so
`citation-tokens` never read them. `--page-checks-since` runs it too.
It also checks the `cves[].cvss` score the same way (the CNA
or EUVD record is cited when the advisory prints none), and every version
of `cves[].affected_ranges` and `cves[].fixed_versions` as it stands, a
version of two parts included (the start `"0"` is no version of a page).
Such a version matches as a whole: `1.1` is not on a page that prints
`1.1.5`.

`structured-versions` (FAIL when a `cves[]` row of an entry first published
by a fire of v4.172 or later carries no `ranges_complete`, a row that a
later update adds too, when a fire gives the
three keys to an entry that was published before them and did not have
them, and when a version of the keys stands without quotes and another
YAML reader takes it as a date or a number, on a run and on `--all`).
Their shape is part of `entry-schema` wherever they stand, on a run,
on `--all` and in the site build (`content_model.range_defects`): the three
keys together, a list of mappings with known keys, `product` one of
`affected_products[]`, every version a quoted string that is one version,
a bound of a range never a pattern for a branch, no fixed version twice,
never both ends, `ranges_complete` a boolean that needs a range when true,
and no key that only looks like one of the three. `findings_close.py
--check` runs the same check over a worker's `cve_table` rows.
`product-summary` (FAIL when a product record with `summary_source` has no
http or https address there, no summary, no closing "(Publisher,
YYYY-MM-DD)" or more than 35 words before it, on a run and on `--all`. FAIL
on a run when `summary` or `summary_source` of a product record differs
from the commit the fire started from, unless the record had neither and a
new entry of the run names the product, and then when the record names no
`summary_source`. A note, which counts as nothing, names every product of
the new entries of a run of v4.172 or later without a summary, and
`python3 tools/sync_products.py --no-summary <run-id>` prints the same
list).

`labelled-lines` (FAIL on a new entry without a
`**Defender takeaway:**` paragraph in its main analysis, WARN on an updated
one; WARN when a new entry with an exploited or KEV-listed CVE has no
`**Detection:**` paragraph, and when the labelled lines are out of the
Exposure, Detection, Triage, Defender takeaway order or repeated).

`detection-items` (FAIL when an entry first published by a fire of v4.171 or
later writes its `**Detection:**` part as a paragraph, gives it a lead-in of
more than one sentence, opens an item with no class of `telemetry_classes`,
writes the label in another form than `**Detection:**`, or has a second
Detection part, by the gate's reading of labels or by the site's. An older
entry is never held to the form, whatever updates it, and keeps the warning
on a repeated label).
`detection-code` (FAIL, on the run and on `--all`, wherever a fence appears:
a block outside a Detection item, in any text of the frontmatter or in a
changelog section, an empty line before or inside it, a second block on one
item, a fence line without format and origin, a license word that names no
license, a format the deployment does not read, a block on an item without
its own citation, a `sigma` block that is not one mapping with `title`,
`logsource`, `detection` and a `condition` that names only its own
selections, and any hash, IPv4 or IPv6 address, start of an IPv4 address,
host-shaped name or link in a block, also where a dot is escaped for a
regex. The scan of a block exempts no version string. A `sigma` rule may
name the entry's own `sources[]` pages under `references` and its tags.
The check also refuses what the site build stops or warns on, in a block
and in every other text of the entry: a key-shaped string, `http-equiv=refresh`
without a quote, a tracking parameter, a renderer placeholder, and an em
dash in a block or in an inline span of a labelled line. It asks every row
of `table()` in `site/build_stops.py`, the list the build's self check
runs, and the key scan of `site/text_guard.py`, never a copy, on the text
as written and as the build loads it. On the entries of a run it also asks
the build's `entry_feed_warnings`, so Markdown that would reach a feed as
written (two asterisks, a link) is refused before the build warns on it. A
test fails when the table gets a row the gate does not refuse a case of.
An entry that passed the gate does not stop the build. A control
character or a direction override, which the site removes at load, is
refused in any text of the entry, and in a block every character a reader
cannot see, a zero width character and a mark of direction included).

`word-budget` (WARN when a part of an entry first published
by a fire of v4.159 or later runs past 1.25 times its bound, § The word
budget, when a labelled line stands below `## Depth`, or when a citation label
runs past 12 words before its date. On an entry an earlier fire published, only
what this fire's record made longer is judged, growth of up to 12 words is a
note, and the published text is never cut),
`lead-facts` (WARN when its headline or summary states a number, date,
version or CVE id that neither the body nor a field holds),
`change-line` (FAIL when a reader-facing `update` makes one of the four moves
without a change line or an `internal` record makes one, or a line breaks the
rules of § The change line, which also hold for a correction that
returns its entry and refuse most lines on an entry older than 30 days, WARN above 25 words, NOTE on any other `correction` or
`improvement` that makes one of the moves and on a quiet `update` that moves
a target). The takeaway is optional beside
`actions[]`. `citation-cve` and `citation-tokens` also read the uncited
sentences a citation covers: first against the covering page, then against the
entry's other pages (WARN "cite that page"). A labelled line passes when any
page of the entry states the value, and an unread covering page leaves the
value to the verifier.

`outage-form` (FAIL on an `outage` with a technique in
`techniques[]` or an `actor:`, `campaign:`, `malware:` or `tool:` key, WARN when
its main analysis names an ATT&CK id).

`incident-floor` (WARN when a `routine` constituency
incident kept with an empty `techniques[]` runs more than 120 words before
its labelled lines: the floor is two sentences plus the transfer ground).

`status-as-of` (WARN when a run's new or changed text states
an open fix status that can change, such as "no patch yet" or "a fix is
pending", without the date it was read).

On new entries and runs only: `source-label` (WARN on
`multi-source` beside credibility 2, § Field semantics), `cvss-version` (WARN
on a score without a version, another value than the four, or a version without
a score), the CVE record as a source for fix data (FAIL outside the conditions
of `sources[]`), `publish_notifications` (FAIL on a row of another shape, WARN
on one still `owed` a day later, both with `--all` only), and one more
question in `drop-reasons` (WARN when an exploited flaw was dropped because no
use in the constituency is known,
[0054](adr/0054-a-guess-about-the-estate-never-decides-the-drop-of-an.md)).
`check_run.py <run-id> --drops` runs the drop check alone over
`work/<run-id>/triage.json` and the notes of `stream-drop … gate`, in Phase 2
and before anything is written. It prints `QUESTION` for a reason the rules refuse and `NO REASON` for a drop
without one, and ends with exit 2 when it finds no drop to read.

The full gate also runs `tool-tests`: every `tools/test_*.py` suite offline
(FAIL on any failing suite, skipped by `--fast`).
The suites run in an organization's instance as well, so none asserts on the
live profile, branding or threat model. `tools/test_filled_profile.py` runs them
over a filled copy, and a pin of the public example skips where
`config/instance.yaml` exists (`tools/suite_profile.py`).
