# Entry reference templates

Read by the intel-run and quality-audit routines during their compose phase.
It contains the canonical skeleton for an entry file and a run record, a
worked example of updating an existing entry through its changelog, plus a
worked-good body fragment showing the technical-depth bar. The substantive
editorial / verification / state / publishing rules live in
`prompts/cti-run.md` and `prompts/quality-audit.md`; the NORMATIVE
frontmatter contract is [`docs/pipeline.md`](../docs/pipeline.md) — this
file only shows the rendered shape.

---

## Worked-good body fragment (illustrative, not topic guidance)

The shape and the bounds: `prompts/cti-run.md` Phase 4 § The actionability
contract. The npm package is fictitious. Two actions stand in frontmatter:
update `@org/x-cli` to 4.3.2, and revoke every browser session on a machine
that ran the script.

> A post-install script in `@org/x-cli` starts `osascript` on macOS or `powershell.exe -enc` on Windows and sends each browser's cookies out over DNS-over-HTTPS ([Vendor, YYYY-MM-DD](url)).
>
> **Exposure:** developer machines and CI runners that installed 4.2.7 to 4.3.1 without `--ignore-scripts`. `npm ls @org/x-cli` shows the version ([Vendor, YYYY-MM-DD](url)).
>
> **Detection:**
>
> - Process creation: `osascript` or `powershell.exe -enc` started under `node` or `npm` (Sysmon EID 1, auditd `execve`) ([Vendor, YYYY-MM-DD](url)).
>   ```sigma derived
>   title: Interpreter started by a package install
>   status: experimental
>   logsource:
>     category: process_creation
>   detection:
>     selection_parent:
>       ParentImage|endswith:
>         - '/node'
>         - '\node.exe'
>     selection_child:
>       - Image|endswith: '/osascript'
>       - Image|endswith: '\powershell.exe'
>         CommandLine|contains: ' -enc'
>     condition: all of selection_*
>   ```
> - Network telemetry: DNS-over-HTTPS to a resolver that is not the corporate one.
>
> **Triage:** builds start interpreters under `node` too. The signal is the interpreter and the foreign resolver in one process tree.
>
> **Defender takeaway:** the update is not enough, because stolen sessions stay valid. The machine counts as compromised until they are revoked.

About 120 words, and the rule costs none. The condition (`--ignore-scripts`)
and the insufficient fix stay. The fixed version stands in `cves[]` and the
action. Each Detection item opens with a class of `telemetry_classes` in
`site/taxonomy.yaml`. The rule hangs on its item: directly below it, indented
two spaces, with no empty line before or inside it. It is `derived`, so every
value in it is in the cited sentence, and it names system binaries only. A
rule copied from the cited page opens with `sigma source license=<id>`
instead. Where the sources support no rule, a manual check is a `commands`
block in the same place, and where they support neither, the item stays
prose. An item with a block closes with its own citation. Only a fenced
block is detection code: the `npm ls` span of the Exposure line names one
command in prose, which is legal everywhere. Triage follows from the cited
mechanism, so it carries no citation of its own.

---

## Entry skeleton — vulnerability

`entries/<YYYY-MM-DD>/<slug>.md` — one `Write` per file. Field semantics:
[`docs/pipeline.md`](../docs/pipeline.md). Every taxonomy value from
`site/taxonomy.yaml`; every entity key from `entities/registry.yaml`.

````markdown
---
schema: 1
kind: vulnerability
title: "CVE-YYYY-NNNNN, {Vendor} {Product}: {weakness class, e.g. OS command injection} (CVSS N.N)"   # ≤160 chars, no em dash anywhere a reader sees
headline: "{Vendor} patches {an actively-exploited pre-auth RCE} in {Product}"
summary: >
  First sentence alone: what happens, and to whom (it is the row on the live
  brief). Then who is exposed and what to do. Also the feed description.
discovered_at: "YYYY-MM-DDTHH:MM:SSZ"   # first publication — never changes
updated_at: null                         # == at of the last non-internal `type: update` record; null otherwise
event_date: "YYYY-MM-DD"
run_id: YYYY-MM-DDTHHMMZ-intel           # the originating fire — never changes
priority: high
immediate_action: null
tags: [vulnerabilities, rce, actively-exploited, cisa-kev]
regions: [global]
sectors: [technology]
entities: []
techniques: [T1190, T1505.003]   # every source-supported ATT&CK id (T####[.###]) — the canonical
                                 # mapping surface; ACTIVE ids per attack/enterprise-attack.json;
                                 # the body describes each behavior (inline ids only where
                                 # essential); NEVER [] on threat/incident/vulnerability (the
                                 # access/exploitation vector is almost always mappable — check_run
                                 # FAILs an empty mapping); [] only on kinds with no TTP content
                                 # and on a routine constituency incident whose sources state
                                 # no behavior
affected_products: ["{Vendor} {Product}"]   # official product names; [] when not product-specific
cves:
  - id: CVE-YYYY-NNNNN
    cvss: "9.8"
    cvss_version: "3.1" # the version of that score, quoted. null without a score
    type: rce
    vector: zero-click
    auth: pre-auth
    status: [exploited, cisa-kev, patch-available]
    affected: "≤ N.N.N"
    fixed: "N.N.N+1"
    affected_ranges:                 # the same boundaries as data, from the cited page. [] when none states a clear range
      - product: "{Vendor} {Product}"   # a name of affected_products[], as written there
        introduced: "0"              # the start the page states. "0" only for "all versions before N" without a branch.
                                     # No stated start ("11.x before 11.2.3"): no range, the fix goes into fixed_versions.
                                     # Every version quoted, as the page prints it, never a pattern ("11.x")
        fixed: "N.N.N+1"             # the first version without the flaw, or `last_affected: "N.N.N"`, never both
    fixed_versions: ["N.N.N+1"]      # [] when none is stated
    ranges_complete: true            # false when a range is missing, cut or bound to a condition
sources:
  - url: "https://vendor.example/psirt/advisory-id"
    publisher: "Vendor PSIRT"
    date: "YYYY-MM-DD"
    role: primary
  - url: "https://lab.example/blog/exploitation-analysis"
    publisher: "Research Lab"
    date: "YYYY-MM-DD"
    role: corroborating
closed_sources: []
evidence:
  # contiguous verbatim substring of a fetched page — no ellipses, no
  # splicing, no re-hedging; two passages = two records
  - quote: "verbatim exploitation-status quote from a fetched page"
    publisher: "Vendor PSIRT"
    source_url: "https://vendor.example/psirt/advisory-id"   # the page that holds the words
verification: multi-source
sourcing_note: null
confidence: high
references: []                   # entry ids this finding builds on; a distinct finding sharing a
                                 # CVE with an older entry MUST list it here (else the gate FAILs it
                                 # as a duplicate)
deep_dive: false
deep_dive_category: null
org_triage: null                 # triage block when the org profile configures a scheme
classification:                  # with NO triage scheme configured (the shipped default),
  reliability: A                 # vulnerability entries carry the Admiralty block like
  credibility: 1                 # every other kind — no entry ships unrated
surface_hit: false
actions: []                      # do-now bar (cti-run.md Phase 4 § actions[]): empty is the
  # normal case — ship an action ONLY when it is a concrete task the team
  # starts now, derived from this finding's own mechanics; never generic
  # advice, never a restatement of the body's detection/hardening guidance.
  # When one ships: "Patch {Product} to ≥ {version} now and {the
  # rotation / termination / compromise-check the mechanics demand}."
updates: []                      # the changelog — empty on a new entry; see § Updating an existing entry
migrated_from: null
---

{How the attack works and where it stands, one or two short paragraphs, cited.
Then the labelled lines the sources support: **Exposure:**, **Detection:**
(a list of `- <Class>: <sign>` items, as in the worked fragment above),
**Triage:**, **Defender takeaway:**. No metadata footer line.}
````

**Classification — every entry carries exactly one rating, never zero.**
The `vulnerability` skeleton above is a triage kind
(`classification.triage_kinds`): **when the org profile configures a triage
scheme** it carries `org_triage` and `classification: null`; **when no scheme
is configured** (the shipped default) it carries the NATO Admiralty
`classification` block like every other kind — `tools/check_run.py` FAILs an
entry with neither rating. **Every non-triage kind always carries the NATO
Admiralty classification** — a source-reliability letter (A–F) and an
information-credibility number (1–6), assessed independently (the reliability
of the source never inflates the credibility of the item):

```yaml
org_triage: null
classification:
  reliability: B   # A–F — reliability of the sourcing (see the org profile scheme)
  credibility: 2   # 1–6 — truth of the item given corroboration
```

Set the reliability letter from the reporting source's nature (a national CERT
for its own jurisdiction or a vendor PSIRT for its own product is A; original
research labs and large corroborating outlets are typically B; sources that
mainly re-report are C or lower — weight primary sources over aggregators). Set
the credibility number from corroboration: two independent sources agreeing → 1;
a single uncorroborated but plausible claim from a reliable source → 2, not 1.

Variants:

- **due finding of the vulnerability stream**: the skeleton above plus the
  `rule_admission` block of `prompts/rule-admitted.md`. Only for an id in
  `due[]` of `work/<run-id>/cve-stream.json`. You set the priority.
- **computed advisory**: the skeleton above plus the `rule_advisory` block
  of `prompts/computed-advisory.md`. Only for an id in `work/<run-id>/advisories.json`.
- **threat / incident** — same skeleton with `kind: threat` (campaign /
  actor activity) or `kind: incident` (breach / disclosure), usually
  `cves: []`, `org_triage: null` + a `classification` block (above), and the
  same labelled lines.
- **outage** — `kind: outage` when a service failed and no source states an
  attack: usually `cves: []`, `techniques: []`, the tag `outage`, no actor, campaign,
  malware or tool key, the Admiralty block. The body says who rules out an
  attack and as of when, or "cause not stated", and closes with
  `**Defender takeaway:**` (`prompts/cti-run.md` Phase 4 § The incident floor).
- **critical entry** — `priority: critical` plus:

  ```yaml
  immediate_action:
    title: "{short imperative title}"
    action: >
      At most two sentences: the situation, and the first step with its
      fixed version or update name.
  ```

- **deep dive** — `deep_dive: true` + `deep_dive_category: <rotation slug>`;
  the same short entry plus a closing `## Depth` part (`prompts/cti-run.md`
  Phase 3).
- **policy** — `kind: policy` for a regulatory action, deadline or authority
  guidance that changes what the constituency is obliged or advised to do;
  same skeleton, usually `cves: []`, `techniques: []` allowed, Admiralty
  block, body names the obligation and its date.
- **closed-source entry** — `closed_sources: [{title, provider, date, ref}]`,
  inline attribution in the body as plain text
  `(Provider, YYYY-MM-DD, closed source)`, never a fabricated URL. There is
  no TLP gate: intel/ material is processed like any other source (a legacy
  `tlp` key, if present, is ignored). The classification block still applies —
  a single closed-source document is usually reliability `B`/`A` (per the
  provider) and credibility `2` until publicly corroborated.

---

## Updating an existing entry — the changelog (worked example)

A finding has ONE entry for its whole life. A development, correction or
improvement on covered ground is appended to that entry — never a second
file (`prompts/cti-run.md` Phase 4 § Updating an existing entry; normative:
`docs/pipeline.md` § Entry lifecycle). `Read` the entry, bring its
frontmatter and analysis to the current state, then write the record with
`python3 tools/entry_record.py add <entry-id> <type> --run-id "$RUN_ID" --fields <from diff> --section-file F`
(`cti-run.md` Phase 4 § Updating an
existing entry, step 4): it stamps `at`, writes the `## <Type> — <at>`
section, takes the record's `summary` from the section's first sentence
and moves `updated_at`, never by hand.

The frontmatter after three changes: a KEV listing (an `update`), a later
audit correction of the fixed version, and a metadata-only fix with nothing
to tell the reader (an `internal: true` record, no section):

````yaml
discovered_at: "2026-07-03T04:21:09Z"      # unchanged
updated_at: "2026-07-05T04:40:12Z"         # == the last non-internal type:update record; corrections, improvements
                                           # and internal records never move it
run_id: 2026-07-03T0412Z-intel             # unchanged — updating fires appear in updates[]
priority: high                             # moved from notable by the 07-05 record
cves:
  - id: CVE-YYYY-NNNNN
    cvss: "9.8"
    cvss_version: "3.1"
    type: rce
    vector: zero-click
    auth: pre-auth
    status: [exploited, cisa-kev, patch-available]   # current state — moved by the 07-05 record
    affected: "≤ 4.2.1"
    fixed: "4.2.2"                                   # corrected by the 07-11 record (was "4.3.0")
actions:                                   # the CURRENT do-now set — replaced, never accumulated
  - "Patch {Product} to ≥ 4.2.2 now."
  - "On every {Product} instance that was reachable from the internet, look for {the artifact the exploitation reporting names}."
updates:
  - at: "2026-07-05T04:40:12Z"
    run_id: 2026-07-05T0410Z-intel
    type: update
    summary: >
      CISA added CVE-YYYY-NNNNN to the Known Exploited Vulnerabilities catalog on 2026-07-04, and
      {Lab} reports exploitation of internet-exposed {Product} instances since 2026-07-02.
    change:                                # this update returns the entry to the feed; absent on a quiet one
      kind: exploited                      # exploited | priority | fix | withdrawn | action | affected | check
      line: "Exploited since 2 July. Patch today, then look for {the artifact} on every exposed instance."
    fields: [cves, priority, tags, actions, summary]
  - at: "2026-07-11T14:40:12Z"
    run_id: 2026-07-11T1435Z-audit
    type: correction
    summary: >
      The first fixed release is 4.2.2, as the vendor advisory's fix table names it, not 4.3.0
      as first published.
    change:                                # required: a correction that moves a task of a high entry at most 30 days old (step 3a)
      kind: action
      line: "The first fixed release is 4.2.2, not 4.3.0. Systems on 4.2.2 need no further update."
    fields: [cves, actions, body]
  - at: "2026-07-12T04:31:02Z"
    run_id: 2026-07-12T0409Z-intel
    type: improvement
    internal: true
    summary: >
      Added the second affected-product spelling the vendor uses to affected_products; nothing
      the reader acts on changed.
    fields: [affected_products]
````

The body: the main analysis first (corrected where it was wrong; the
correction record's `fields` says `body`), then one section per
non-internal record, same order, heading exactly `## <Type> — <at>` (the
heading's em dash is the one sanctioned exception: the renderer turns it
into a timestamped block). The internal record has no section:

````markdown
{The main analysis: a complete, readable entry on its own. Where the
07-11 correction applies, this text now says 4.2.2, not 4.3.0.}

## Update — 2026-07-05T04:40:12Z

CISA added CVE-YYYY-NNNNN to the Known Exploited Vulnerabilities catalog on 2026-07-04
([CISA, 2026-07-04](https://…)), and {Lab} reports exploitation of internet-exposed {Product}
instances since 2026-07-02 ([{Lab}, 2026-07-04](https://…)). {The observable behaviour the
source describes, telemetry class first, cited.} The delta only: no recap of the original
analysis.

## Correction — 2026-07-11T14:40:12Z

The first fixed release is 4.2.2, as the vendor advisory's fix table names it, not 4.3.0
as first published ([Vendor PSIRT, YYYY-MM-DD](https://…)). Systems already on 4.2.2 need
no further update.
````

Rules the gate enforces: every non-internal record ⇔ one section, in order,
same `at`; an `internal: true` record has none; `at` strictly later than
`discovered_at` and than the previous record; `updated_at` mirrors the last
non-internal `type: update` record (null when none); every new source cited in a section is
appended to `sources[]`; `discovered_at` / `run_id` / the path never change;
an entry file modified in the working tree without a record for the modifying
run FAILs (`silent-edit`). The updating run lists the entry id in its run
record's `updated_entry_ids[]` and counts it in `entries_updated`.

---

## Run-record skeleton

`runs/<YYYY-MM-DD>/<run-id>.md`, written by `run_record.py init` (the command is in `cti-run.md` Phase 1)
(every key in its place). Frontmatter telemetry per
[`docs/pipeline.md`](../docs/pipeline.md) § Run records (schema, run_id,
kind, timing, models, window/gap hours, entry counters — `entries_published`
for new files, `entries_updated` + `updated_entry_ids[]` for the entries this
fire appended a changelog record to — sub_agents blocks, fetch_failures,
sources_changed, entities_added, verification iterations). Body:

````markdown
## Verification & coverage notes

- {borderline-drop: <title> — <reason>. Reopen on <the fact that would change the call>.}
- {Single-source: <entry id> — <carve-out or [SINGLE-SOURCE] note>}
- {Contradiction: <topic> — A says X; B says Y; entries report <framing>.}
- {out-of-window: <title> — primary source <date>, window_hours=<N>}
- Coverage gaps: source-id (reason); source-id (reason); source-a, source-b — not fetched in this run.
- Attack surface: components checked=N, hits=N; suppliers checked=M, hits=M   *(only when configured)*
- Closed-source intake: files=N, items=M, folded-into-entries=K  *(only when intel present)*
- Essential-coverage: missed=source-id (reason)                          *(only on a miss)*
````
