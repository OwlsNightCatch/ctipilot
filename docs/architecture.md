# Architecture

A single, end-to-end map of every component in the repository: what it is,
what it reads, what it writes, and how it talks to the others. If you are
debugging an unexpected commit or onboarding a new operator, start here.

The **data model** (entry files, entity registry, run records) is specified
normatively in [`docs/pipeline.md`](pipeline.md) — this file maps the moving
parts and defers to that spec for every field-level question.

## One picture

```
                      ┌────────────────────────────────────┐
                      │  Claude Code routines (cloud)      │
                      │                                    │
                      │  intel run — operator cadence:     │
                      │   "Read prompts/cti-run.md and     │
                      │    execute it."                    │
                      │  quality audit — operator cadence: │
                      │   "Read prompts/quality-audit.md   │
                      │    and execute it."                │
                      └─────────────────┬──────────────────┘
                                        │ git push
                                        ▼
   reads ┌──────────────────────────────────────────────────────────┐
 ──────► │                       repository                         │
         │                                                          │
         │  prompts/                  entries/YYYY-MM-DD/<slug>.md  │
         │   ├ cti-run.md             entities/registry.yaml        │
         │   ├ quality-audit.md       runs/YYYY-MM-DD/<run-id>.md   │
         │   ├ CHANGELOG.md                                         │
         │   ├ verification.md        state/                        │
         │   ├ entry-template.md       ├ cves_seen.json             │
         │   └ check-run-fixes.md      └ source_health.json         │
         │                            sources/sources.json          │
         │  docs/pipeline.md          work/<run-id>/                │
         │   (NORMATIVE data model)                                 │
         │  docs/audits/              (quality-audit reports)       │
         │  site/content_model.py     tools/                        │
         │   (shared parser)           ├ check_run.py (Phase 5.5)   │
         │                             ├ build_prior_coverage.py    │
         │  .claude/agents/            ├ run_summary.py             │
         │   ├ cti-research.md         └ fetch_source.py            │
         │   └ cti-verification.md                                  │
         └──────────────────────────────┬───────────────────────────┘
                                        │
                                        │ git push (claude/** branches only)
                                        ▼
                           ┌────────────────────────────┐
                           │ auto-merge-claude.yml      │
                           │  ff-merges (or merges and  │
                           │  resolves the shared state │
                           │  files with merge_state.py │
                           │  record by record)         │
                           └────────────┬───────────────┘
                                        ▼
                                      main
                                        │
                                        ▼ workflow_run (success only)
                           ┌────────────────────────────┐
                           │ deploy-site.yml            │
                           │  runs site/build.py        │
                           │  force-pushes to gh-pages  │
                           └────────────┬───────────────┘
                                        ▼
                              GitHub Pages reader
                              / (landing) renders the entry store
                              over a reader-chosen time window,
                              grouped by priority (an update with
                              a change line returns the entry)
                              (real HTML pages — no SPA)
```

## Components

### `docs/pipeline.md` — the normative data model

The single normative specification of the content model (v4): entry-file
frontmatter (kinds, priority, verification enum, the `updates[]` changelog +
`updated_at`, `cves[]`, `evidence[]`, `org_triage`, …), the entry lifecycle
(one living entry per finding), run-id shape, the entity-registry contract,
run-record telemetry, relevance discipline, cross-run dedup, and what
`tools/check_run.py` validates. **If any code or doc disagrees with it, the
spec wins and the code is the bug.** Nothing in this file restates its field
tables — read it once before touching any producer or consumer.

### `prompts/` — everything the routines load at runtime

The two master prompts (intel run, quality audit) plus the runtime-policy / template / debug docs they reference. Each master prompt is the *entire* runtime contract for a routine; the routine is invoked with a one-line wrapper ("Read this prompt and execute it"). The supporting files live under `prompts/` because the master prompts `Read` them at runtime — they are part of the prompt machinery, not operator-facing documentation.

- [`prompts/cti-run.md`](../prompts/cti-run.md) — the intel run, **fired
  on the operator's cadence** (the prompt is
  cadence-agnostic — the recency window derives from the gap since the
  previous intel fire that swept). Phases 0–7: preflight (run id, dedup index, state
  digest, registry read) → parallel research (S1–S4, conditional S5 intake)
  → verification & triage → deep-dive selection → compose entries + run
  record → state update → 5.5 mechanical gate → 5.7 verifier loop →
  commit/sync/push → publish verification. Output: zero or more entry
  files plus exactly one run record per fire.
- [`prompts/quality-audit.md`](../prompts/quality-audit.md) — the
  *quality-audit* run, fired on an operator-chosen cadence (weekly is
  typical; the window is always the gap since the previous full audit, the
  last one that ran coverage re-sweeps).
  **Builds on `cti-run.md`** — it instructs a runtime `Read` of the
  intel-run prompt and defines only the audit lens over the window since
  the previous full audit, so shared machinery lives in exactly one file
  and cannot copy-drift: retrospective
  truth verification of every published entry against its primary sources
  (batched cold-reader passes on the verifier sub-agents), independent
  coverage re-sweeps diffed against the store (G1 vulns / G2 incidents +
  watch-item corroboration / G3 research-blog listing sweeps), a
  systemic/operational drift review (runaway runs, publish follow-through,
  dark-but-green sources, discipline decay), effectiveness checks on the
  previous audit's fixes, and — first fire of each calendar month — the
  priority-calibration review (priority distribution vs verifier F16 drift).
  Root-causes every confirmed defect and ships the fix under the versioning
  rule (or a numbered operator recommendation). Also owns the ATT&CK-pin
  freshness check (`tools/attack_data.py --check`). Output: an audit report
  under `docs/audits/`, one run record (`-audit` run-id suffix, `kind:
  audit`), audit-recovered entries where a gap still clears PD-11, and
  `correction` / `improvement` changelog records appended to the entries it
  found wrong or thin, and `update` records for developments it found. (The weekly strategic routine that used to sit
  beside these two — `prompts/weekly-summary.md` — was retired on
  2026-08-27, and its entries were deleted on 2026-08-29.)
- [`prompts/CHANGELOG.md`](../prompts/CHANGELOG.md) — the version history of
  the prompts. Treat as the audit trail for editorial-policy changes.
- [`prompts/verification.md`](../prompts/verification.md) — the editorial /
  fake-news verification policy; the two-source rule and its carve-outs
  (now the structured `verification` frontmatter enum).
- [`prompts/entry-template.md`](../prompts/entry-template.md) — canonical
  entry + run-record skeletons per kind plus a worked-good depth fragment.
  Phase 4 `Read`s it before composing.
- [`prompts/research-missions.md`](../prompts/research-missions.md): the four
  research domains' missions, which `tools/plan_sweep.py` puts at the top of
  their slices.
- [`prompts/platform-review.md`](../prompts/platform-review.md) and
  [`prompts/cleanup-coordinator.md`](../prompts/cleanup-coordinator.md):
  programs an interactive session runs, never a routine. The cleanup program
  is on hold by operator order of 2026-12-04.
- [`prompts/check-run-fixes.md`](../prompts/check-run-fixes.md) — fix
  recipes for common `tools/check_run.py` FAILs, keyed to the checker's
  output labels.

### `threat-model/`: what the organization wants to know and expects

One file per requirement, event and scenario
([`threat-model/README.md`](../threat-model/README.md) is the operator's
contract, [docs/pipeline.md](pipeline.md) § Threat model the design). Operators
write all three types, agents only events and scenarios. `tools/threat_model.py`
joins the records with the landscape of
[`site/threat_landscape.py`](../site/threat_landscape.py). `plan_sweep.py` puts
the due questions into the research slices and the digest into
`work/<run-id>/threat-model.md`, Phase 4 records matches and answers, the audit
reviews, and `site/build.py` renders `/threat-model/`.

### `entries/` — the content store

One Markdown file per verified finding at `entries/<YYYY-MM-DD>/<slug>.md`
(folder = UTC date of `discovered_at`; entry id = `<YYYY-MM-DD>/<slug>` —
the path is the identity, there is no `id` field). Frontmatter carries the
complete metadata contract (headline, summary, priority + optional
`immediate_action`, taxonomy tags/regions/sectors, entity keys, per-CVE
records, sources, evidence quotes, verification flags, `actions[]`); the
body is the analysis in the same technical register as a v2 brief item.

**One living entry per finding.** New information — including a same-day
development between two runs — is appended to the finding's own entry as a
timestamped `updates[]` changelog record with a matching
`## Update — <at>` body section; corrections fix the wrong statement where
it stands and record a `correction`; added precision is an `improvement`.
The frontmatter always reflects the current state, `discovered_at` /
`run_id` / the entry id never change, `updated_at` mirrors the last non-internal `type: update` record,
and the gate FAILs any edit that ships without a record for the editing
fire (no silent edits — `docs/pipeline.md` § Entry lifecycle). Volume
follows a strict relevance/actionability gate rather than a count — no
per-run, per-day, or rolling-24 h target or ceiling; the window carries
exactly the entries that earn their place, and more runs mean lower
latency, never more content (dedup). Everything the site renders — the
dynamic brief (grouped by priority, where an update returns an entry only
with a change line), day archives, feeds (one item per entry and per update), entity
pages, trends, `data/alerts.json` — is derived from these files. Contract pointer:
[`entries/README.md`](../entries/README.md); spec: [`docs/pipeline.md`](pipeline.md).

### `entities/registry.yaml` — the global entity registry

The single controlled list of named things the pipeline tracks — actors,
campaigns, malware families, tools, incidents, reports (plus `trend` and
`policy`). Every entry references entities by registry key
(`actor:shinyhunters`); research agents read keys + aliases before naming
anything; the dedup gate matches candidates against keys *and* aliases, so
"UNC6240" and "ShinyHunters" can never become two separately-tracked
things. The main agent appends new entities in the same commit as the
entries that first reference them; keys are permanent (extend aliases,
never rename). Each record may carry typed, directed, evidence-bound
`relations[]` edges (`{to, type, source, note}` — controlled vocabulary,
`source` = the establishing entry id; `docs/pipeline.md` § Relationships);
derived edges (entry co-occurrence, entity↔CVE, entity↔technique) are
computed at render time, never stored. Alias collisions, unresolved keys,
and malformed relations FAIL `tools/check_run.py`. The site renders
`/entities/<key>/` pages from it and the interactive threat graph at
`/graph/` (`data/graph.json`).
Contract pointer: [`entities/README.md`](../entities/README.md).

### `attack/enterprise-attack.json` — the pinned MITRE ATT&CK dataset

The one ATT&CK Enterprise release every consumer renders and validates
against — a compact, committed extraction (technique id → name, tactics,
definition, sub-technique parentage, lifecycle flags with `revoked_by`
forwarding) from the official `mitre-attack/attack-stix-data` STIX
releases. `tools/attack_data.py` is the only writer (`--check` compares the
pin against the upstream latest, `--update` rewrites it, `--selftest`
verifies invariants — also enforced by `check_run.py`). Entry
`techniques[]` frontmatter is validated against it; `site/build.py`
derives evidence-bound entity/CVE → technique profiles from entries
(frontmatter ∪ legacy in-prose T-ids via
`content_model.entry_technique_ids`), renders the entity-page ATT&CK
sections and the `/attack/` overlap matrix, and exports per-entity ATT&CK
Navigator layers. Revoked techniques are kept and forwarded — the ATT&CK
analogue of registry tombstones, because the store is not rewritten when
the pin moves and older entries keep citing old ids. Normative: [`docs/pipeline.md`](pipeline.md) § The ATT&CK layer;
contract: [`attack/README.md`](../attack/README.md).

### `runs/` — per-run records

One file per fire at `runs/<YYYY-MM-DD>/<run-id>.md`, with
`run_id = <YYYY-MM-DD>T<HHMM>Z-<intel|audit>` (UTC, minute precision,
lexically sortable; a same-minute retry updates the same record —
idempotent; `-weekly` records are legacy history from the retired routine). **The run record is the mandatory artifact of every fire** —
zero entries is a healthy quiet window; a missing record is an operational
failure. Frontmatter is the machine-readable telemetry (models per role,
gap/window hours, per-sub-agent allocation, fetch failures, entry counters
— `entries_published` for new files, `entries_updated` +
`updated_entry_ids[]` for the existing entries the fire appended a
changelog record to — the full verification-loop breakdown — the v2
`run_log.json` entry, relocated); the body is the human-readable verification & coverage notes
(the v2 brief § 7, relocated), including the parseable `Coverage gaps:` /
`Watchlist:` / `Closed-source intake:` / `Essential-coverage:` lines the
next run's preflight reads. The Ops dashboard at `/ops/` is built entirely
from `runs/**` frontmatter; the rendered brief concatenates the in-window
record bodies as its § Verification Notes. Records migrated from v2 keep
their historical run ids as filenames. Contract pointer:
[`runs/README.md`](../runs/README.md).

### `site/content_model.py` — the shared parser

The single reference implementation for parsing, serialising and
schema-validating all three content types (entries, registry, runs).
Stdlib-only — no PyYAML; it accepts the strict YAML subset defined in
`docs/pipeline.md` § "Frontmatter — strict YAML subset" and refuses
anything outside it. Consumed by `site/build.py` and `tools/check_run.py`
(and the other tools that read the store), so the producer (the run prompts) and every
consumer literally share one parser and cannot drift on parsing rules —
the v3 equivalent of v2's "check_brief imports the footer parser from
build.py" discipline, promoted to a first-class module.

### `config/org-profile.yaml` + `tools/compose_prompts.py` — organization parameterization

The deployment's organization-specific values live in one config file:
organization (name, short name, sector, additional sectors, region focus,
home region, description, audience), watchlists (products with
vendor/exposure/criticality, suppliers with relationship/criticality,
standing free-text interests), what the organization runs and does not run
(`attack_surface` and `scope_exclusions`, both shipped empty and filled by the
organization alone), the vulnerability-triage scheme
(categories with id/name/criteria/response + a default), the
national-CERT single-source carve-out list (`national_certs` — required
key, no in-code default, `[]` = carve-out disabled), the standing
policy/regulatory watch the intel run's S2 worker sweeps (`policy_watch`),
the `classification:`
scheme (the NATO Admiralty code + the `triage_kinds` split), and the
`deployment:` section (`site_url`, `main_branch`, `confirm`: there is no
visibility or TLP flag).
The defaults reproduce the historical Swiss-federal-SOC deployment;
watchlists and triage ship empty/disabled, which makes those profile-driven
behaviours no-ops.

`tools/compose_prompts.py` (stdlib-only; `--check` / `--write` / `--dump` /
`--selftest`; `--get dotted.key` for single values) renders the profile
into `ORG-PROFILE:BEGIN/END` managed marker blocks inside five files:
[`prompts/cti-run.md`](../prompts/cti-run.md) (mission + audience, the
§ Organization profile & watchlists data block, and the `org-policy-watch`
block that tasks S2), `prompts/verification.md` (the
`org-certs` carve-out list), the `cti-research` definition (mission,
audience, watchlist values, `org-certs`), and the `cti-verification` definition
(§ Organization context). The static policy text around the blocks
(anti-overshoot rules, sweep ownership, the `org_triage` frontmatter
spec) lives in the prompts, is deliberately org-neutral, and follows the
normal versioning rule; the generated blocks carry values only and are
exempt from version bumps. In entry output the profile surfaces as
structured frontmatter: `org_triage: {category, rationale}` when a triage
scheme is configured, `classification: {reliability, credibility}` (the NATO
Admiralty code) on every non-triage entry, `watchlist_hit: true` + the
`watchlist` tag when a watchlist match drove inclusion. `site/build.py`
reads the profile's `classification:` block directly at build time (NATO
doctrine fallback when absent) so the rating badge on every finding card,
its tooltip, the `/sources/` legend and the entry-detail assessment panel
render the configured scheme's own name and definitions — the published
badges can never drift from what the agents were instructed to assess.

[`tools/scope_rules.py`](../tools/scope_rules.py) reads the two scope blocks for
the other tools. `check` lists the active, expired and conflicting rules, `match`
says whether a rule covers a finding, and `replay` shows what a rule set would have
removed from past fires. A rule marks and the agent decides. It covers a finding
only when every affected product is excluded, and never a `critical` one or a
`high` one whose exploitation is confirmed or suspected. `plan_sweep.py` and
`coverage_lookup.py check` print the marks, and the threat model reads the attack
surface.

The same decoupling exists on the site side: `config/branding.yaml`
(loaded by `site/branding_config.py` into `site/build.py`) owns the
published site's identity, theme overrides, logos, chart palettes, feed
slices, trend cohorts, and analytics; `site/branding/` holds downstream
asset files. The shipped config equals the loader's defaults and builds a
byte-identical site. Fork contract: [docs/customization.md](customization.md).

Enforcement is three-layered: the `compose-profile` workflow (below)
composes or fail-louds on push; `python3 tools/compose_prompts.py --check`
reports stale composition (the gate checks only that the config loads, the
`org-profile` FAIL); and CLAUDE.md forbids hand-editing the generated blocks.

The `deployment:` section says where a fire publishes and how it confirms it:
`main_branch` is the branch a fire syncs with, and `confirm` is `site` (the run
shows on the site at `site_url`), `main` (the record is on the main branch) or
`none`. Empty values keep the default: `main`, and `site` while `site_url` is
set. There is no TLP or visibility gate.

**Another organization's instance.** [`config/fork-manifest.yaml`](../config/fork-manifest.yaml)
says which paths belong to the platform and which to an instance.
[`tools/fork_sync.py`](../tools/fork_sync.py) turns a copy into an empty
instance (`init`) and later pulls the platform's changes without upstream's
intelligence (`status`, `pull`, `check`). Guide:
[`docs/private-deployment.md`](private-deployment.md).

### `intel/` — closed-source drop folder

Operator-owned feed scripts commit dated folders (`intel/<YYYY-MM-DD>/`)
of front-mattered text documents; the runs detect in-window content in
Phase 0 and spawn a conditional intake sub-agent (S5) that extracts items with mandatory verbatim evidence quotes and
public-corroboration pivots. Entries cite the documents via
`closed_sources` frontmatter records (`{title, provider, date, ref}`
— referenced, never a fabricated URL). There is no TLP gate — everything
under `intel/` is fair game to process; `check_run.py` only traces citations
back to drop files (`closed-source` WARN), and the verifier `Read`s the drop
files as ground truth for every closed-source claim. Contract:
[`intel/README.md`](../intel/README.md). Empty/absent `intel/` — the
normal state — costs nothing.

### `.claude/agents/` — custom sub-agent definitions

- [`cti-research.md`](../.claude/agents/cti-research.md) — isolated context,
  per-role model bound by the agent definition's YAML frontmatter (operator
  rebindable). Phase 1 parallel research workers — S1–S4 + conditional S5
  intake per intel run; the audit's G1–G3 coverage re-sweeps; also reused
  for verification follow-ups (max 3 per iteration). Embeds the
  `WebFetch` outbound-links template, the `tools/fetch_source.py` contract
  for known-403 hosts, the intelligence-methodology tradecraft, the
  findings-YAML return contract, and the mandatory `**Model:**`
  self-identification line (primary source: the harness-injected model line
  in the agent's own system prompt, which sees the definition's `model:`
  pin; env vars `CLAUDE_FRIENDLY_NAME` / `CLAUDE_MODEL_ID` as marked
  container-default fallback). Before fetching, each
  worker reads the slim research view of the coverage brief
  `work/<run-id>/prior_coverage_brief.research.md` (one line per entry of the last
  14 days by activity, including entries earlier runs published *today*, so
  an afternoon fire never re-researches the morning's entries) and checks
  candidates with `tools/coverage_lookup.py check` (full matching records,
  a busy name's three most relevant whole, store-wide CVE index included, an entry that only names a CVE in its text marked `NAMED`) and names with `coverage_lookup.py entity`
  (registry keys, aliases, tombstones). It never reads the coverage index
  or `entities/registry.yaml` whole. Genuinely new entities return as
  `new_entity` suggestions, covered stories as
  `novelty: update-of:<entry-id>`. Appends one TSV line
  per successful fetch to `work/<run-id>/url-liveness.tsv` so
  `tools/check_run.py` can skip redundant HEAD/GETs.
- [`cti-verification.md`](../.claude/agents/cti-verification.md) — read-only,
  isolated context, pinned to the generic `sonnet` alias — gatekeeper of the publish
  gate. The Phase 5.7 cold-reader verifier; its scope is **this run's new entries,
  every existing entry it appended a changelog record to (the whole entry —
  the new section and every changed field against the sources), plus the
  run record**. Runs AFTER `tools/check_run.py` exits 0 (cheap
  mechanical gate first), looped iteratively (cap 8, fresh spawn each time,
  no shared memory; each iteration re-runs `check_run.py` between fix and
  re-spawn; publish requires a confirmed CLEAN — two consecutive CLEAN
  verdicts from independent cold passes; v4.1 retired the
  `cti-verification-alt` rotation variant and the two-model requirement, so
  the single definition runs every iteration). Finding categories
  F1–F18 include frontmatter ⇔ body agreement, priority calibration (a
  false `critical` fires notification hooks), classification drift and
  action-item discipline. Same self-identification contract.

### `state/` — the surviving flat state files

v3 retired most of `state/`: coverage is now derived by scanning
`entries/` (was `covered_items.json`), deep-dive rotation from entries
with `deep_dive: true` (was `deep_dive_history.json`), and run telemetry
lives in `runs/**` (was `run_log.json`). The one-shot conversion tool,
`tools/migrate_briefs.py`, was removed on 2026-10-20 and lives on in git
history. These remain:

- [`state/cves_seen.json`](../state/cves_seen.json) — flat fast-lookup CVE
  index (`{id, title, primary_source_url, first_seen, last_seen}`) for
  sub-agent dedup and the CVE-sync check. Kept flat because a CVE-id
  lookup must not require scanning the entry store.
- `state/cve_stream.json`: the CVE stream's leads of the last 14 days, what is
  carried over and how far was read ([pipeline.md](pipeline.md#cve-stream)).
  Written only by `tools/vuln.py stream-close`.
- `state/warning_acknowledgments.json` — the zero-warning discipline's
  ledger (v3.28): audit-reviewed acknowledgments of `check_run.py` WARNs
  whose subjects are settled history on run records — which stay immutable
  — (a published record's runaway duration, an era-correct confirmation
  waiver). `check_run.py` reports matching warnings separately
  (`N acknowledged`) and counts them as zero, so `--all` is held at
  0 warn · 0 fail. Written only by the quality audit (or an
  operator-directed session), never by a run for its own fresh warnings.
- `state/source_health.json` — written by
  [`tools/source_health.py`](../tools/source_health.py): bounded history
  (12 runs) of per-source accessibility probes via each source's *actual
  recipe*. Fired by the [`source-health.yml`](../.github/workflows/source-health.yml)
  Action (a weekly cron, independent of the routines) and in each intel
  fire's Phase 5 with `--if-older-than 20` (at most one full sweep per
  20 h); rendered on `/ops/`. Lets
  demotion logic key off a stable failing pattern instead of one fire's
  luck.
- [`state/coverage_backlog.md`](../state/coverage_backlog.md): the queue of
  verified-but-unpublished items (an overtaken fire's findings, a held
  leak-site claim) that every fire re-gates in Phase 0 step 6; rows are
  published, struck with a reason, or held on a named, dated condition.
- [`state/legacy_review.json`](../state/legacy_review.json): two
  re-verification queues of `tools/legacy_review.py`. `pending` holds the
  v2-migrated entries (the store cleanup program that works them down is on
  hold). `unaudited` holds critical and high entries of July to September 2026
  no audit read claim by claim, which the weekly audit takes in batches
  (`--unaudited`). `site/build.py` reads
  the `pending` rows to label those entries "not re-verified" and flag
  them `legacy_unverified` in the JSON and STIX exports, and
  `tools/fold_entries.py` marks a folded id `folded`.

### `sources/` — the curated source list

[`sources/sources.json`](../sources/sources.json) — about 365 records spanning
national CERTs, vendor TI, vulnerability research, journalism, breach
trackers. Schema:

```jsonc
{
  "id": "stable-id-never-changes",        // referenced from run records
  "publisher": "Display name",
  "url": "https://...",
  "category": ["ch-eu", "vulns", ...],
  "tier": "essential | standard",         // essential = attempted every intel run
  "reliability": "A | B | C | D | E | F",  // NATO Admiralty source-reliability letter
  "language": ["en", "de", ...],
  "status": "active | candidate | demoted",
  "fetch_method": "rss | webfetch | api | bridge",
  "last_successful_fetch": "YYYY-MM-DD | null",
  "consecutive_failures": 0,
  "notes": "history of changes, dated — the record is the recipe"
}
```

`tier: essential` records (national CERTs, CISA, ENISA, …) go into every
intel run's sub-agent slices — a miss is disclosed in the run record and
WARNed by `check_run.py`; `standard` records rotate on a staleness
ranking. The agent maintains the file autonomously per the lifecycle in
the top-level [README](../README.md#source-lifecycle-all-transitions-autonomous);
every edit is recorded in the run record's `sources_changed[]`.

### `tools/` — pipeline and operator helpers

- [`tools/check_run.py`](../tools/check_run.py) — the institutionalised
  Phase 5.5 mechanical gate. Stdlib-only, read-only; **exit 0 is required
  before the verifier spawns and before every commit** that adds entries or
  a run record. `python3 tools/check_run.py <run-id>` validates that run's
  scope (no arg = latest run; `--all` validates the whole content store;
  `--no-link-check` for offline use). Checks (full list in
  [`docs/pipeline.md`](pipeline.md#the-mechanical-gate--toolscheck_runpy)):
  entry schema + taxonomy + registry linkage via `content_model.py`,
  folder-date/`discovered_at`/slug consistency, blocked-URL patterns +
  liveness (honouring `work/<run-id>/url-liveness.tsv`), evidence
  presence/binding, `priority` ⇔ `immediate_action`, the entry lifecycle
  (`updates[]` shape, `updated_at` mirror, 1:1 body-section pairing,
  record `run_id` resolution, no silent edit: `entry-schema` for the shape,
  mirror and pairing, `entry-updates` for run ids and one record per fire,
  `silent-edit`; `update_of` retired), store-wide CVE dedup (FAIL unless
  the older entry is declared in `references[]`) + entity-key dedup (WARN),
  `references[]` resolution, run counters vs disk (`entries_published`,
  `entries_updated` + `updated_entry_ids`), rolling-24 h composition report
  (informational), CVE sync with
  `cves_seen.json`, IOC scan, closed-source traceability to `intel/` (no TLP
  gate), org-triage + Admiralty-classification vocabulary/placement,
  run-record completeness + prompt-version cross-check
  against `prompts/CHANGELOG.md`, `sources.json` shape (incl. Admiralty A–F
  `reliability_codes`), essential-coverage, the ATT&CK layer (pinned
  dataset present + invariant-clean is a FAIL; unknown/revoked
  `techniques[]` ids and an empty mapping on a threat, incident or
  vulnerability entry FAIL on the run's own entries and WARN store-wide,
  prose-mapped ids missing from the frontmatter are WARNs), and the `site/test_build.py`
  smoke tests. Fix
  recipes: [`prompts/check-run-fixes.md`](../prompts/check-run-fixes.md).
- [`tools/build_prior_coverage.py`](../tools/build_prior_coverage.py) —
  Phase 0 helper: scans `entries/` for the last N days (14 on the intel run
  and the audit) **including entries earlier runs published today** and
  writes `work/<run-id>/prior_coverage.json` (full records incl. each
  entry's `summary`, `updated_at`, its changelog record count and the last
  record's summary) +
  `prior_coverage_keys.json` (lean keys-only metadata index). Agents never
  read these whole (v4.26): they are the index behind
  [`tools/coverage_lookup.py`](../tools/coverage_lookup.py), which prints
  the compact coverage brief (`brief`, one line per entry, about 10k
  tokens), the full matching records for a candidate (`check`, by CVE,
  name or URL, with the store-wide CVE index for coverage older than the
  window) and registry resolution (`entity`, which since v4.116 also
  names every other live record carrying the name, so a codename two
  things share is seen before an entry keys one). This machinery is the
  mechanical heart of the no-repetition discipline.
- [`tools/plan_sweep.py`](../tools/plan_sweep.py) — Phase 0 helper (v4.26):
  writes the S1 to S4 source slices `work/<run-id>/slice.S*.md` and a
  mechanical feed probe `probe.json` (feeds with nothing new in the window
  are skipped, and since v4.35 a feedless blog is probed through its sitemap
  when its record's `health_cmd` is `sitemap <URL> --prefix <path>`, so workers spend their budget on sources that moved). Since
  v4.31 it also remembers triage: an item a fire of the last 48 hours showed
  its agent under an attempted record, and that no entry cites, is only
  counted, so intraday fires do not triage the same titles again. Since
  v4.34 each slice opens with its domain's mission from
  `prompts/research-missions.md`, so a research agent carries only its own
  (the S5 intake procedure lives there too and is read only by S5).
  Since v4.40 it also runs the revision watch and closes `slice.S1.md`
  with the cited advisories that changed since an earlier fire read them,
  reads 60 items per feed, and never calls a feed quiet whose oldest item
  is still inside the lookback (the slice says where such a feed stops).
  `fetch_source.py news-search` keeps the same 48 h memory for article
  lines (v4.41, `work/<run-id>/news-seen.tsv`). Since v4.42 a sitemap
  probe with eight or more slugs on one lastmod day is reported as a
  site-wide re-save, with three slugs shown. Since v4.56 a record's
  `--feed` listing recipe (BSI's, which backfills the weekday batch from
  the WID portal API) or `sitemap` health_cmd (a news sitemap that reaches
  further than the feed) goes ahead of its feed, a WordPress feed that
  stops short of the lookback is paged, and an undated feed is quiet once
  an earlier fire saw its newest item. Since v4.62 a feed whose reach falls
  short of the lookback is quiet where earlier fires' probes of the same
  source swept the hours before it, and every page of a sitemap a fire read
  is remembered as a short hash (`work/<run-id>/sitemap-known.json`, kept
  out of `probe.json`), so a site-wide re-save of old posts drops out.
  Since v4.63 a sitemap without dates (bacs.admin.ch, the EDÖB, hunt.io,
  Synacktiv) is compared with that memory: the probe lists the pages added
  since an earlier fire's read, and a first read only records them
  (`baseline`). The memory holds eight-digit keys joined per source, and a
  source that read the same sitemap as another points at it. Since v4.89 a
  lastmod sitemap's unseen page that an earlier fire's probe already listed
  is marked as an old page whose lastmod moved and goes after the new
  ones, and a row whose every unseen page is one, all on one lastmod, is
  quiet (a re-save below the eight-page bar).
  Since v4.64 the probe also reads MSRC's own CVEs released or revised in
  the last seven days (`msrc recent --feed`, every row of the window since
  v4.115, exploited, publicly disclosed and pre-auth network rows at CVSS
  9.0+ first, so a Patch Tuesday's zero-day tops the twelve rows the slice
  shows, and `msrc triage <YYYY-Mon>` prints a release's bar in one call,
  suite [`tools/test_fetch_source_msrc.py`](../tools/test_fetch_source_msrc.py)),
  Oracle's security RSS (each advisory it lists in the window carries a
  pointer to `oracle triage <URL>`, which prints the counts and the rows at
  the bar of its 600 to 1,300 risk-matrix rows in one call since v4.117,
  suite [`tools/test_fetch_source_oracle.py`](../tools/test_fetch_source_oracle.py)),
  8-K filings that report Item 1.05
  (`sec-edgar 8k --feed`) and the deployment country's ransomware.live
  claims (`ransomware-live claims --country CH --feed`), so CERT-EU and
  MSRC, both essential, cost S1 no call on a quiet day. A PSIRT with no feed
  (VMware, Mitel, WatchGuard, Apple, Android and others) is probed through
  its EUVD records at any score, one item per advisory they cite
  (`enisa-euvd vendor <name> --days 7 --feed` as its health_cmd), and one
  record (`euvd-exploited-vendor-watch`) probes seventeen exploited-prone
  vendors that have no record of their own. An advisory whose every CVE an
  entry covers or a recent fire dropped is folded like the EUVD window's
  records, unless EUVD lists it exploited. A recipe's own span (`--days`,
  `--hours`) widens to the record's lookback, and a recipe that read its
  whole span says so (`complete_since`), so its quiet stretch is never
  reported as a short feed. Since v4.65 an intel fire's planner also runs
  the home country's press sweep (one OR-joined incident query per
  language on its Google News edition, the window only, home outlets
  first, `PRESS_SWEEP` keyed by the profile's `home_region`) and closes
  `slice.S4.md` with it (S4's alone since v4.146, `slice.S2.md` says so). Since v4.98 a
  query over more than a day that comes back at Google's cap of a hundred
  is asked term by term as well, because the cap keeps the most relevant
  articles of the whole span, not the newest. Since v4.114 the planner
  also closes `slice.S3.md` with an active-threat press watch: one English
  OR query on Google News' US edition for the ten actor, campaign, malware
  and tool names the window's threat, incident and research entries carry
  most (a key on a high or critical entry weighing more), the window only,
  a line only where its title names a watched name (an ordinary word such
  as Coruna only beside a security word), at most eight lines a name and
  twenty in all. The same release keeps a route fragment (`#/posts/13298`)
  in the planner's, the coverage lookup's and the claim tool's URL keys:
  dropping every fragment had made each NCSC.ch security hub post the bare
  host, which 91 entries cite, so the hub's new advisories read as cited.
  A general-press
  feed with 15 or more unseen headlines and no security word is quiet, and
  one with few shows its security headlines and three others. Since
  2026-12-06 that trim also applies to a `general-news` press feed under
  the slice cap or with no security headline at all, and polizeiticker-ch
  (a relay of every canton's communiques) is classed as press. Since v4.69
  an unseen probe item whose title or link names a story an in-window entry
  carries is marked `[covered? <term> → <entry>]`
  (`coverage_lookup.title_matcher`: a CVE id, a whole registry name or
  alias, or a distinctive product word, with the v4.71 to v4.75 rules that keep
  ordinary words, platforms, descriptive names and another vendor's
  same-named product out), and since v4.72 the
  press sweep's lines and `news-search --run` carry the same marks. A mark
  is a pointer and never hides a line. A press or news lead missing from a
  full publisher news sitemap whose span covers its Google date is marked
  as probably re-dated (v4.69), never when the lead is under three hours
  old or newer than the sitemap's own newest article (v4.89).
- [`tools/threat_model.py`](../tools/threat_model.py): the threat model's one
  command line. [`tools/threat_records.py`](../tools/threat_records.py) reads
  and writes the records under `threat-model/`, and
  [`site/threat_landscape.py`](../site/threat_landscape.py) ranks the landscape
  with the product classes of
  [`site/product_classes.yaml`](../site/product_classes.yaml). `pin`, `unpin`,
  `snapshot` and `confirm` belong to the weekly audit, the only writer of
  `state/threat_model.json`. The model raises an item and never excludes one.
  Normative: [docs/pipeline.md](pipeline.md) § Threat model.
- [`tools/cadence.py`](../tools/cadence.py): the one clock. Windows, memories
  and lookbacks are due by elapsed time since the last fire that swept or the
  last good read, so any cadence and any pause work. Run alone it prints the
  window the next fire will take.
- [`tools/revision_watch.py`](../tools/revision_watch.py) — revision watch
  (v4.40): `check` re-reads every vendor or CERT advisory an entry active in
  the last 14 days cites, compares it with the newest earlier snapshot
  (`work/*/advisory-watch.json`, line hashes only) and writes the changed
  pages with their added lines to `work/<run-id>/revisions.json`;
  `snapshot` (Phase 6) records the fire's own reads as the next baseline.
  Since v4.42 the watched pages include the distributions' per-CVE pages
  (Red Hat, Ubuntu, SUSE, the Debian tracker), and a page where almost no
  line survives (a new layout or reader) is re-seeded, not reported.
  Since v4.53 a GitHub advisory read without GitHub's API record is kept
  out of the comparison (partial), and since v4.54 cited NCSC.ch hub posts
  are watched through their API record, with multi-line JSON fields
  compared line by line. Since v4.68 it also watches advisories that revise
  in place outside the verifier's living-page pattern (`WATCH_RE`: EUVD,
  NCSC-NL, CERT-EU, Cyber Centre, hyphenated security-advisories paths) and
  the first-party pages of active incident entries (status pages, newsroom
  notices), whose changes close `slice.S4.md`. Since v4.88 the advisories
  behind any non-legacy entry that still marks a CVE `no-patch` are watched
  whatever the entry's age (the vendor's fix is the revision that matters),
  and CISA ICS advisories are read through their CSAF record. Files in
  GitHub disclosure and vulnerability-tracker repositories (Mandiant's MNDT
  disclosures, Rapid7's Zimbra tracker) are watched as well (2026-12-06).
  Since v4.89 a page that answers HTTP 404 or 410 is listed as `gone`,
  apart from the unreadable ones: a dead citation the quality audit
  repoints (step 15). Since v4.124 a page whose update log, revision line
  or metadata modification date names a day after every citing entry's
  discovery and latest reader-facing record is listed once under
  "Dated after its entry last moved", first read included: a revision older
  than the page's first snapshot shows in no comparison (the snapshot row
  keeps the date it showed, so the next fire is quiet). Since v4.126 the
  S4 section also lists the home-region incident entries of the last 72 h
  that cite no page of the victim's own, which S4 looks up once each: the
  watch follows a victim only through a page an entry cites. Every page on
  the vendor's own site that an active critical or high entry cites is
  watched too, whatever its path: a status incident, a notice or a revision
  history matched no pattern before (2026-12-25, SEPPmail).
- [`tools/claim.py`](../tools/claim.py) — the Phase 1 claim ledger
  (v4.40): a research agent claims a story before drilling it, and under
  one file lock the tool appends to `work/<run-id>/claimed.tsv` or refuses
  (another agent's claim shares a CVE id, URL or key) or asks (another
  claim reads like the same story, or from v4.89 shares two proper names
  with it). `--release` frees a dropped story.
- [`tools/wait_agents.py`](../tools/wait_agents.py) — the wait after every
  spawn batch (v4.28): blocks inside one tool call until the named
  sub-agents returned (their `.ended_at` marker) or stalled (60 minutes
  with no write under their name), and exits 3 after nine minutes so the
  main agent re-issues it instead of ending the turn.
- [`tools/retro.py`](../tools/retro.py) — run retrospectives (v4.30):
  `template` writes `retros/<date>/<run-id>.md` in Phase 6 step 0 with a
  generated facts block and the sub-agents' retro notes; the main agent
  answers the operator's standing questions and lists suggestions; the
  quality audit reads `digest` and records a decision per suggestion with
  `dispose` (`retros/dispositions/<by>.yaml`).
- [`tools/claim_ledger.py`](../tools/claim_ledger.py) — Phase 5.7 helper:
  writes the exact claim scope each verifier pass answers for
  (`first` and `confirmation`: every claim; `post-fix`: changed claims,
  remediated surfaces, the previous pass's defect classes (v4.113) and a
  seeded quarter of the rest, which leaves out claims two passes already
  read ok (v4.134);
  `fix-check`, v4.60, after a low-residual early exit: the changed claims
  and the entry fields that restate them; since v4.39 every pass reads the
  fire's cached bodies, and since v4.53 fetches fresh only for living
  advisories and uncached pages, since v4.85 a living advisory only until
  one pass of the fire has re-read it), shards it by entry (v4.48:
  one shard per about 40 claims, at most eight since v4.122, on an audit
  too since v4.129, whose `--claim-budget` refuses a pass once the passes
  already spawned have read that many claims, except one `fix-check` of at
  most 40 claims that re-reads the last fixes, v4.132), writes each
  shard's brief with its own post-fix deltas (since v4.122 a post-fix brief
  lists only the run-record note lines the fixes changed), and
  reports coverage so an incomplete pass's CLEAN never counts. Since v4.53
  the scope groups its claims by cited page (`pages:`), so a verifier reads
  each page once. Since v4.90 a claim that says what a page does not say
  carries `mentions:`, every mention of its names on that page's cached
  body, so the verifier settles the absence without reading the page whole.
  Since v4.97 a `cves[]` row points at the window holding its CVE id and the
  window holding its fixed version, and is marked `cve_uncached` when no
  cached page of its entry names the CVE. The audit's truth ledger (`--truth`)
  leaves out settled claims, which an independent pass read ok while their text
  and source stayed the same, and `--settled-rate` prints how often such a
  claim was wrong after all.
  Since v4.94 `--truth TA <entry file>…` writes the quality audit's
  whole-entry ledger for truth pass TA (every claim of every listed entry,
  grouped by entry) and `--truth-coverage TA` checks the pass's claim rows
  against it. Since v4.104 that ledger closes with the same `pages:` block,
  so a truth pass walks each cited page once, reads the cached body and
  re-reads only the pages marked `fetch: fresh`. Since v4.123 the coverage
  check and `verify_close.py` refuse `ok` rows a script filled: one passage
  on more than seven rows, or more than three rows with a note in place of
  a passage. Since v4.125 a claim naming a version that none of its first
  cached copies holds gets a `(raw page)` passage from the page's raw HTML
  copy (an extract drops the cells a merged table row spans), and
  `fetch_source.py cve-record <CVE…>` prints the CVE Program's record (CNA
  and CISA ADP scores, SSVC, affected ranges, references) as a lookup for a
  `cves[]` row, never a citation.
- [`tools/findings_close.py`](../tools/findings_close.py) — Phase 1 helper
  (v4.55): a research agent closes its sweep with one call, which checks
  every claim passage and evidence quote against the fire's cached bodies
  (the gate's letters-and-digits comparison), the ledger against the slice
  and the findings file's shape, then stamps `<name>.ended_at` and the
  file's clock fields and prints the compact return. A gap writes nothing.
- [`tools/verify_close.py`](../tools/verify_close.py) — Phase 5.7 helper
  (v4.53): a verifier pass writes its per-claim verdicts, findings and notes
  as YAML and closes with one call, which checks every claim in scope has a
  verdict row and every failing verdict a finding, stamps `ended_at`, renders
  `verification.<tag>.md` with ingest's counts and prints the return block.
  A gap writes nothing. Since v4.93 a `rating` claim also takes F12, F16 and
  F17 and an action claim F18, so a calibration finding names a row that
  carries its code.
- [`tools/findings_digest.py`](../tools/findings_digest.py) — Phase 2 (v4.43)
  helper: the main agent triages the research agents' findings through it
  instead of reading the YAML files whole (per item: novelty,
  verification, CVEs, entities, primary, nexus and summary, per domain:
  open ledger rows, gaps and candidate sources; `--items` prints chosen
  items whole).
- [`tools/kev_window_diff.py`](../tools/kev_window_diff.py) — every CISA
  KEV addition in the window with its coverage state (covered, covered but
  stale, mention only, not covered) and the KEV ransomware flags a covered
  entry never mentions: the completeness check on the exploited signal.
  Since v4.88 a covered row names the entries whose CVE record says
  exploited but not `cisa-kev`, and `--store-untagged` (the audit) lists
  them store-wide, legacy entries left out.
- [`tools/recall_check.py`](../tools/recall_check.py): the audit's outside
  yardstick: which of NCSC-NL's highest-rated advisories and CERT-EU's
  advisories of a date range the store covers, and at which priority.
- [`tools/fire_review.py`](../tools/fire_review.py): what the window's verifier
  loops say about the platform, with the hours from event to entry (the audit's
  Phase 3 item 16).
- [`tools/lookup.py`](../tools/lookup.py): one question to the store from a
  shell (CVE, product, actor, technique, words), for an analyst or a triage
  agent. Read-only.
- [`tools/vuln.py`](../tools/vuln.py): the computed vulnerability layer, which
  gives each fire leads from the public CVE records (`stream`) and checks every
  public CVE against the products in the profile, without a model or a review.
  It stays apart from the entries
  ([vulnerability-layer.md](vulnerability-layer.md)).
- [`tools/prompt_section.py`](../tools/prompt_section.py): prints one section
  of a prompt by its heading, for the re-read after a compaction.
- [`tools/publish_run.py`](../tools/publish_run.py) — Phases 6 and 7 in
  three calls (v4.44): `close` fills and restamps the run record, writes
  `bodies.tsv`, the revision snapshot and the measured token use and prints
  the retro template, `push` runs the retro check and the full gate,
  commits the fire's paths, syncs, re-gates and pushes the feature branch,
  and `live` polls `origin/main` and the site for the record and commits
  the publish-status amendment.
- [`tools/session_usage.py`](../tools/session_usage.py) — measures a
  fire's token use from its own transcripts (v4.45): per agent, API calls,
  cache reads and writes, output, peak context, estimated cost and the
  costliest context additions weighted by the calls that re-read them.
  `publish_run.py close` writes it to `work/<run-id>/usage.json`, the retro
  carries it as `facts.usage`, and `retro.py digest` prints a cost line per
  fire.
- [`tools/window_review.py`](../tools/window_review.py) — the audit's
  Phase 3 window metrics in one print (v4.100): priority mix and `high`
  share, the `actions[]` distribution, classification codes, `techniques[]`
  density of behaviour kinds, entries with three or more reader-facing
  records, run records whose publish amendment never landed, non-relevant
  source verdicts, essential sources no window entry cites, backlog rows
  past expiry, window-active analyses over their bound (v4.101) and
  entries sharing a CVE with no link. Facts and lists, no
  verdicts: the audit judges what each listed item needs.
- [`tools/run_record.py`](../tools/run_record.py) — run-record plumbing:
  `facts` / `fill` generate counts, clocks and the generated meta-claims,
  `subagent` records each spawn, `verification ingest|render` turns the
  verifier's files into the verification block, `restamp` and `publish`
  handle the clock and publish-status amendments. Nothing in a run record
  that a tool can compute is typed by hand. `fill` also refreshes the
  facts line an audit report carries (v4.128).
- [`tools/run_summary.py`](../tools/run_summary.py) — Phase 0 helper:
  compact state digest (known CVE ids, active sources, last run + gap
  anchor, fetch-gap rotation candidates, and the rolling-24 h budget
  snapshot — what earlier runs already consumed). `--unconfirmed-since
  DATE` (v4.32) lists the fires that published without a confirmed CLEAN,
  with the final verifier findings whose fixes no pass re-read: the
  quality audit's truth-pass leads (Phase 0 step 6a). `--sweep-gaps
  START --now NOW` (v4.120) lists the intel fires since START and every
  stretch no fire's window swept (the tail after the last fire, and any
  stretch with no fire, `LONG` past 30 h): the audit's re-sweep ships an
  item dated there only at the critical/high bar and never counts it as
  a miss.
- [`tools/attack_data.py`](../tools/attack_data.py) — builds and updates
  the pinned MITRE ATT&CK dataset `attack/enterprise-attack.json` from the
  official `mitre-attack/attack-stix-data` releases: `--check` (pin vs
  upstream latest — a quality-audit duty), `--update [--version X.Y]`
  (rewrite + printed change summary for the commit body), `--selftest`
  (offline invariants), `--info`. See § `attack/enterprise-attack.json`.
- [`tools/fetch_source.py`](../tools/fetch_source.py) — stdlib-only HTTP
  bridge that re-issues requests with a current desktop-Chrome UA +
  matching client-hint headers. Solves the recurring 403 / 302-to-login on
  high-signal publishers (CISA, the Swiss NCSC Cyber Security Hub) that
  filter the routine's default UA. **The structured recipes are mandatory every run for
  CISA + NCSC.ch** (`cisa-kev`, `cisa csaf-recent`, `ncsc-csh`); cisa.gov pages
  with no structured recipe are read with `WebFetch`, which runs outside the
  walled container (v4.18). Structured subcommands
  (`cisa-kev`, `ncsc-csh`, `enisa-euvd`, `bsi-rss/csaf`, `ncsc-nl`,
  `cert-eu`, `cert-fr`, `ico`, `ico-uk`, `sec-edgar`, `feed`, `msrc`) wrap
  JS-rendered listing pages. `pdf <URL>` extracts the text of a PDF-only
  advisory — the shape multi-agency joint advisories and national-authority
  reports routinely take, and previously unreadable here at all (no
  `pdftotext`, no PDF library in the routine container), which is why the
  2026-08-19 five-agency Siemens S7 advisory shipped from an outlet's
  reading instead of its own primary. Stdlib `zlib` extraction covering
  Flate content streams, PDF string escapes, `Tj`/`TJ` operators, simple
  fonts and CID fonts via their ToUnicode CMap; no OCR, so an image-only
  PDF reports *no text objects found* rather than an empty document, and a
  CMap-approximated decode is labelled as an approximation. Offline test
  suite: [`tools/test_fetch_source_pdf.py`](../tools/test_fetch_source_pdf.py).
  `extract <URL>` is the article reader (trafilatura over the bridge's
  transport, v3.33); since v4.56 it serves an EUVD record page and an MSRC
  Security Update Guide page, both script shells, from their APIs and
  caches the text under the page URL, so the human page is what an entry
  cites (the gate's `record-api-citation` WARN names it when a new entry
  cites the API).
  Read-only by design: https-only, resolved-IP deny list, redirect
  re-validation, body-size cap.
- [`tools/source_candidates.py`](../tools/source_candidates.py) — walks the
  last 30 days of entries, counts outbound-link hosts, subtracts hosts
  already in `sources.json` + the aggregator allowlist, outputs the top-N
  cited-but-untracked domains. Operator-run, post-hoc, read-only.
- [`tools/source_health.py`](../tools/source_health.py) — the accessibility
  probe behind `state/source_health.json` (see § `state/`). Probes every
  source via its actual recipe — `feed` discovery for RSS, the documented
  bridge subcommand for `api`/`bridge`, browser-UA HEAD→GET for
  `webfetch` — judges the content (`relevant`, `stale`, `irrelevant`, `shell`,
  `unreadable`, or `webfetch-only` for a walled host whose reader is the
  agent-side WebFetch; a challenge page is a wall, a 404 or parked page is
  not) and derives an `action` (`none | needs-bridge | needs-demote |
  needs-content-fix | stale-content`) the Ops Health panel floats. Offline
  suite: [`tools/test_source_health.py`](../tools/test_source_health.py).
- [`tools/entry_record.py`](../tools/entry_record.py): appends one fire's
  changelog record to a published entry (`add`: strictly later `at`, the
  `## <Type> — <at>` section for a non-internal record and none for an
  internal one, `updated_at` moved only by a non-internal `update`, one
  record per fire per entry), rewrites that record's summary or `fields`
  before it is published (`amend`), and lists the fields a record must name
  (`diff`, the `changelog-fields` rule). `kev-tag` (v4.88) adds `cisa-kev`
  to CVEs the entry already calls exploited, cites CISA's catalogue feed
  with each listing's title as an evidence quote (v4.121), and writes one
  internal record or joins the fire's record. `review` (v4.53) prints an updated entry for
  its verifier: the current state whole, unchanged `updates[]`,
  `evidence[]` and `sources[]` records and untouched earlier sections
  folded to a line each, and with `--diff` the fire's word diff, trimmed
  since v4.105 to the changed words and their nearby context. `apply`
  (v4.127) works a round of fixes over several entries from one batch file:
  exact replacements per entry plus this fire's record (added, or amended
  where the fire already has one, none on the fire's own new entries), every
  block checked before the first write and every entry restored when a write
  fails, `fields` written from the diff against HEAD. `outline` takes several
  entries in one call. Edits the
  frontmatter as text and re-parses the result. Offline suite:
  [`tools/test_entry_record.py`](../tools/test_entry_record.py).
- [`tools/state_edit.py`](../tools/state_edit.py) (v4.26): the one writer
  of `state/cves_seen.json` and `sources/sources.json`. `cve` adds a record
  or bumps `last_seen` (an existing title or source stays unless
  `--replace`), `cve-remove` drops an invalid id, `source` sets fields and
  appends a dated note, `source-add` appends a candidate record, `promote`
  flips the candidates that published entries of three or more runs cite
  (`publish_run.py close` runs it) and `check` confirms both files are in
  their canonical serialization. Every write leaves the rest of the file
  byte-identical. Offline suite:
  [`tools/test_state_edit.py`](../tools/test_state_edit.py).
- [`tools/sync_products.py`](../tools/sync_products.py): upserts one
  `product:` record in `entities/registry.yaml` per `affected_products[]`
  name the store carries, in one marked block at the end of the file. It
  keeps every curated field and never renames a key, and Phase 5 runs it
  after the registry edits. A name with or without its leading vendor word
  ("LiteLLM" and "BerriAI LiteLLM") is one product: a new spelling resolves
  to the record that already exists, and an uncurated record of the bare
  name is tombstoned onto the vendor-qualified one (v4.116). `--check`
  reports drift (the gate's `product-entities` check names the same
  command), `--report` shows what resolved where.
- [`tools/compose_prompts.py`](../tools/compose_prompts.py) — see
  § `config/org-profile.yaml` above.

### `docs/` — operator-facing documentation

System reference for operators, contributors, and curious readers. With one exception nothing here is loaded by the prompts at runtime (that material lives under `prompts/`); the exception is [`docs/pipeline.md`](pipeline.md), which the run prompts reference as the normative data model.

- [`docs/pipeline.md`](pipeline.md) — the normative data model (see the top of this file).
- [`docs/goals.md`](goals.md): what ctipilot is for, for whom, and what it will not do.
- [`docs/adr/`](adr/README.md): architecture decision records: what was decided, why, and what would reopen it. `tools/adr.py` creates, indexes and checks them.
- [`docs/architecture.md`](architecture.md) — this file. End-to-end map of every component.
- [`docs/operating.md`](operating.md) — operator runbook: routine setup, GitHub App, Pages, ops dashboard, troubleshooting.
- [`docs/customization.md`](customization.md) — downstream fork / rebrand guide (two-config model, upstream-merge workflow).
- [`docs/private-deployment.md`](private-deployment.md): run your own instance: copy, personalize, choose the publishing path, take upstream's improvements. [`docs/deploy-examples/`](deploy-examples/README.md) has deploy files for other hosts.
- [`docs/analytics.md`](analytics.md) — public-facing privacy disclosure (what we measure, what we don't).
- [`docs/measurements/`](measurements/): dated measurement notes. The current cost review is [`2026-12-06-cost-review.md`](measurements/2026-12-06-cost-review.md) (per-fire trend, before and after, per-agent split), and the v4.26 review ([`2026-12-02-cost-and-quality.md`](measurements/2026-12-02-cost-and-quality.md), with [`revision_prepass.py`](measurements/revision_prepass.py)) is historical.

### `.github/workflows/` — CI

- [`auto-merge-claude.yml`](../.github/workflows/auto-merge-claude.yml) —
  triggers on push to `claude/**`. The **only** path commits land on `main`;
  fast-forwards when the feature branch is a strict descendant, falls back
  to a regular merge on a true divergence, whose conflicts on the shared
  state files (`state/cves_seen.json`, `state/source_health.json`,
  `state/coverage_backlog.md`, `entities/registry.yaml`,
  `sources/sources.json` and the other files it knows) are resolved
  record by record by `tools/merge_state.py resolve`, so neither side's
  CVEs, entities or source fixes are lost (the former whole-file `--ours` /
  `--theirs` resolution dropped them). Entry and run-record files are
  per-run unique paths and cannot conflict. Deletes
  the feature branch on success; conflicts outside the auto-resolved paths
  fail loud with `::error::`. **Belongs to the publishing chain; do not
  edit unless you understand the resolution rules in
  [`docs/operating.md`](operating.md#publishing-chain--feature-branch-only).**
- [`deploy-site.yml`](../.github/workflows/deploy-site.yml) — rebuilds the
  site when the build's inputs change: direct pushes to `main` touching
  `entries/**`, `runs/**`, `entities/**`, `state/**`, `sources/**`,
  `docs/**`, `prompts/**`, `README.md`, `site/**`, or the workflow itself
  — plus a `workflow_run` chain from every successful auto-merge (pushes
  by `GITHUB_TOKEN` don't retrigger workflows, so the chain is explicit).
  Runs `site/build.py`, force-pushes `site/_site/` to `gh-pages`.
- [`source-health.yml`](../.github/workflows/source-health.yml) — a weekly
  cron (Sundays 04:30 UTC) + `workflow_dispatch`, independent of the routines. Runs
  [`tools/source_health.py`](../tools/source_health.py) and commits
  `state/source_health.json` directly to `main` (that path sits in the
  auto-merge auto-resolution allowlist, so a concurrent claude/* push
  won't race). Independent of the routines.
- [`compose-profile.yml`](../.github/workflows/compose-profile.yml) —
  triggers on push touching `config/org-profile.yaml`, the compose script,
  or any composed target. Selftests the compose script, then: on operator
  branches with drift, runs `--write` and commits the composed prompts
  back to the branch; on `main` and `claude/**`, is check-only and fails
  loud (`::error::`) — auto-committing on `claude/**` would race
  `auto-merge-claude.yml`, so the Claude session that edits the config is
  required to compose in the same commit instead.

The four workflows are independent. The site is a *consumer* of the
pipeline's output and never writes back.

### `site/` — the public reader

A stdlib-only Python static-site generator (`site/build.py`, on top of
`site/content_model.py`) emits a real HTML page for every URL. **The brief
is a query, and the landing page IS the brief**: `/` renders the live
rolling brief, the findings that are new or changed in the last 24 h, grouped
by priority. `site/reader_view.py` decides which update returns a finding and
what an entry page shows first, and `site/cve_stream.py` renders `/stream/` and
`data/cve-stream.json` from `state/cve_stream.json` and
`state/vuln/advisories.json`
(`/live/` survives only as a noindex redirect stub for legacy inbound
links). The default window ships
server-rendered and fully no-JS-readable; `assets/js/brief.js` picks the rows
client-side from `data/timeline.json` (the last ~35 days of entries,
`data/briefbook.json` without the card HTML and the `guidance` lines, plus
each entry's rows and tasks as HTML in the key `feed`) when the reader
changes the window (6 / 12 / 24 / 48 / 72 h or 7 days), loads one more day or
orders the feed by run, where a run without a finding still has its line.
Page inventory:

- `/` the landing page = the live rolling brief. Each entry stands at its
  feed moment: its first publication, or its last update with a change line,
  which then leads the row. Other updates wait in a closed list under the
  feed, the do-now tasks on their own tab, and the machine-endpoint links
  below · `/daily/YYYY-MM-DD/` one settled page per **completed** UTC day
  in the classic editorial section order, with § Updates to Prior Coverage
  rendered from that day's changelog records (the still-rolling day lives
  only on the landing page) · `/daily/` the newest-first completed-day
  archive · `/changes/` the store-wide changelog: every visible
  changelog record, newest first, deep-linked to its entry section, with
  the updates that returned a finding open and the rest folded.
- `/entries/YYYY-MM-DD/<slug>/` per-entry permalinks (title, last change,
  the facts, "Do now", what happened, the labelled lines, § History with one
  fold per `## <Type> — <at>` section, then quotes and numbered sources in
  folds, and Details with the other metadata and the producing run); the
  old URLs of the v3 update entries folded on 2026-08-27 are meta-refresh
  redirect stubs to the living entry (`merged_from`). Every permalink also
  publishes the entry's raw Markdown source at `<permalink>index.md`
  (advertised via `<link rel="alternate" type="text/markdown">` and
  `markdown_url` in `data/briefbook.json`) — the machine-readable twin
  for AI agents.
- `/entities/<key>/` unified entity pages from the registry + CVE
  universe, led by the facts and by the tasks and guidance of the finding
  that changed last, then every finding as a feed row, with the derived ATT&CK-technique section (collapsed)
  and a per-entity Navigator layer (`attack-layer.json`, and one per
  mapped entry beside its permalink, plus 7-day, 30-day and store-wide
  layers under `/attack/`); `/cves/` and
  `/topics/` type-filtered list views (legacy per-id URLs are
  meta-refresh redirect stubs to the canonical).
- `/attack/` the ATT&CK coverage matrix (pinned release, store-wide heat,
  per-technique definitions + evidence directory, client-side
  multi-entity TTP overlap over `data/attack.json`).
- `/threat-model/` the threat model: the whole organization part, every
  requirement, event and scenario, the ranked landscape with its evidence
  and what the model does not know (`data/threat-model.json` is its JSON twin,
  `/threat-map/` redirects).
- `/sources/` + `/sources/<id>/`, `/tags/<t>/`, `/regions/<r>/`, `/sectors/<s>/`,
  `/trends/` (entries-per-ISO-week cohort dashboard), `/ops/` (run
  telemetry from `runs/**`, measured cost per fire from `retros/**`),
  `/runs/<run-id>/` (per-run detail pages:
  the full telemetry panel + the record's verification & coverage notes,
  linked from the brief's order by run and the ops run log),
  `/feeds/`, `/about/**` (README, docs, prompts rendered as pages).
- RSS feeds: `feed.xml` (one item per day page), `feed-items.xml` (one
  item per entry — `<pubDate>` is the entry's `discovered_at`, true
  discovery latency, not commit time — plus one item per changelog record,
  `guid` `<entry url>#update-<at>`, `<pubDate>` the record's `at`) + the
  sector slices from `config/branding.yaml` `feeds.sector_slices` — the
  config list is the complete set, no in-code default (this deployment:
  `feed-public-sector.xml`), and the act-now slice `feed-signal.xml`
  (critical or high entries and entries with an exploited or KEV-listed CVE,
  with their updates).
- Data islands: `data/briefbook.json` (the full window with each entry's
  `guidance` object, the labelled Exposure, Detection, Triage and Defender
  takeaway lines, and its card HTML — Phase 7 polls it for the run id), `data/timeline.json` (the
  same without the card HTML and the `guidance` lines, plus the key `feed`, the landing page's client payload),
  `data/changes.json` (every visible changelog record of the last 35 days,
  with whether it returned its entry and the change line), `data/alerts.json` (last 7 days by
  activity moment of `critical`/`high` entries with headline, summary,
  `immediate_action`, entities, CVEs, `updated_at` + compact changelog —
  the notification-hook surface, with the last change line as `latest_change`), `data/hunts.json` (the `/hunt/`
  backlog: the Detection and Triage lines of every entry changed in the
  last 30 days, by priority), `data/threat-model.json` (the `/threat-model/`
  payload), `data/search.json`,
  `data/site.json`.
- STIX 2.1 bundle endpoints under `/stix/` (`site/stix_model.py`, a pure
  derived layer compiled on every build): `bundle.json` (full corpus),
  `recent.json` (rolling-window activity, reference-closed — the pull
  target for TIP platforms), `entities.json` (core entity graph),
  `sector-<slug>.json` (same slices as the sector RSS feeds),
  `extension-schema.json`, plus `<entry permalink>stix.json` (one finding,
  reference-closed). Deterministic uuid5 ids over the permanent
  store keys make re-ingestion idempotent; no TAXII server (static
  hosting cannot satisfy the TAXII 2.1 MUSTs) — docs on the rendered
  `/stix/` page and in [`site/README.md`](../site/README.md).
- The MISP feed under `/misp/` (`site/misp_model.py`): `manifest.json`,
  one event per entry under the uuid of its STIX report id, and
  `hashes.csv`, for a MISP instance that adds the URL as a "MISP Feed".
  Knowledge attributes only (CVE, links, guidance text, all `to_ids:
  false`), documented on the rendered `/feeds/` page.

The site is read-only with respect to the rest of the repo: it reads
`entries/`, `entities/`, `runs/`, `state/`, `sources/`, `README.md`,
`docs/*.md`, `prompts/*.md` and `site/taxonomy.yaml`, and writes only
under `site/_site/` (gitignored locally; force-pushed to `gh-pages` by
CI). JavaScript only enhances — with JS disabled every page, including
the landing page's default window, is fully readable. `/llms.txt` gives
AI agents a one-fetch map of the reading surfaces and machine endpoints.
Internals:
[`site/README.md`](../site/README.md).

[`site/taxonomy.yaml`](../site/taxonomy.yaml) is the controlled vocabulary
for every entry-frontmatter value (themes / sectors / regions / nexus /
cve_types / cve_vectors / cve_auth / cve_status). The build and
`check_run.py` refuse any entry using a value not in this file.

## Data flow per intel run

The quality-audit run shares this machinery verbatim (it `Read`s
`cti-run.md` at runtime); its fan-out is retrospective — truth-verification
passes over the window's published entries plus independent gap re-sweeps
(G1–G3) — and its extra outputs are the audit report under `docs/audits/`
and the `correction` / `improvement` records (plus `update` records for
developments) it appends to existing entries.

```
 ┌──────────────┐  Phase 0     ┌───────────────────────────────────────┐
 │  intel run   │─────────────▶│ compute RUN_ID (YYYY-MM-DDTHHMMZ-intel)│
 │  fires       │  preflight   │ build_prior_coverage.py → work/<id>/  │
 │  (N×/day,    │              │   prior_coverage{,_keys}.json          │
 │  operator-   │              │ coverage_lookup.py brief → one line    │
 │  scheduled)  │              │   per entry (14 d incl. today's runs)  │
 │              │              │ plan_sweep.py → slices + feed probe    │
 │              │              │   + revision watch of cited advisories │
 └──────────────┘              │ run_summary.py → state digest +        │
                               │   rolling-24 h budget snapshot         │
                               │ entity names via coverage_lookup entity│
                               │ gap → window_hours (self-healing)      │
                               │ detect intel/<date>/ drops (⇒ S5)      │
                               └──────────┬────────────────────────────┘
                                          │ spawn in parallel (isolated
                                          ▼ contexts; xhigh effort, no time cap)
 ┌────────────────────────────────────────────────────┐
 │ S1 active threats & trending vulns  (+product sweep)│
 │ S2 home region & sector                             │
 │ S3 research & investigative reporting               │
 │ S4 incidents & disclosures        (+supplier sweep) │
 │ S5 closed-source intake             (conditional)   │
 │  each: reads coverage brief + lookups BEFORE        │
 │  fetching; writes work/<id>/findings.<Sn>.yaml +    │
 │  url-liveness.tsv appends + .ended_at checkpoint    │
 └──────────┬─────────────────────────────────────────┘
            ▼ all returned or capped (compose-after-return gate)
 ┌────────────────────────────────────────────────────┐
 │ Phase 2 — verification & triage (main context)      │
 │  URL spot-checks · two-source/carve-outs ·          │
 │  fake-news guard · CVE verify · dedup ⇒ new entry   │
 │  vs update record on the existing entry vs drop ·   │
 │  recency re-check ·                                 │
 │  relevance/actionability gate · rank ⇒ priority     │
 │ Phase 3 — deep-dive selection (reserved for items   │
 │  that earn it; category rotation from prior entries)│
 └──────────┬─────────────────────────────────────────┘
            ▼
 ┌────────────────────────────────────────────────────┐
 │ Phase 4 — compose (strictly from findings files)    │
 │  Write entries/<date>/<slug>.md   (one per NEW      │
 │    finding); Edit an existing entry for a           │
 │    development: append an updates[] record + its    │
 │    `## Update — <at>` section, bump updated_at      │
 │  Write runs/<date>/<run-id>.md    (telemetry front- │
 │    matter + verification-notes body)                │
 └──────────┬─────────────────────────────────────────┘
            ▼
 ┌────────────────────────────────────────────────────┐
 │ Phase 5 — state update                              │
 │  entities/registry.yaml   (new entities + aliases)  │
 │  state/cves_seen.json     (CVE index sync)          │
 │  sources/sources.json     (lifecycle bookkeeping)   │
 │  state/source_health.json (recipe-level probe)      │
 └──────────┬─────────────────────────────────────────┘
            ▼
 ┌────────────────────────────────────────────────────┐
 │ Phase 5.5 — mechanical gate                         │
 │  python3 tools/check_run.py "$RUN_ID"               │
 │  (schema/taxonomy/registry/dedup/budgets/evidence/  │
 │   priority⇔immediate_action/IOC/classification/     │
 │   liveness/run-record completeness + site smoke)    │
 │  exit != 0 → fix and re-run; no verifier, no commit │
 └──────────┬─────────────────────────────────────────┘
            ▼
 ┌────────────────────────────────────────────────────┐
 │ Phase 5.7 — verifier loop (≤8 iterations)           │
 │  every iter: cti-verification (sonnet), fresh;      │
 │    scope = claim_ledger.py file for the role:       │
 │    first/confirmation: every claim;                 │
 │    post-fix: changed claims + earlier defect        │
 │    classes + seeded quarter; all from cached bodies │
 │    (fresh: uncached pages, living pages once/fire)  │
 │    fix-check (rule-5 early exit): changed claims    │
 │    + title/headline/summary, then publish           │
 │  run: this run's new + updated entries + record     │
 │  NEEDS_FIXES → remediate (incl. dropping entries)   │
 │    → re-run check_run.py → fresh re-spawn           │
 │  2× CLEAN → publish · iter 8 NEEDS_FIXES → fail-open,│
 │    residuals recorded in the run record             │
 └──────────┬─────────────────────────────────────────┘
            ▼
 ┌────────────────────────────────────────────────────┐
 │ Phase 6 — commit entries/ runs/ registry state      │
 │  sources work/<run-id>/ (+ .claude/memory/) on the  │
 │  claude/<name> branch · sync origin/main (the shared│
 │  state files merge through merge_state.py) · push   │
 │ Phase 7 — publish verification (2 polls of 9 min):  │
 │  poll run record on origin/main, then                │
 │  <site>/data/briefbook.json for the RUN_ID           │
 └────────────────────────────────────────────────────┘
```

The agent never bypasses any of these phases — Phase 0 is a hard
prerequisite for Phase 1, Phase 5 (state update) for Phase 5.5 (the
mechanical gate), which gates Phase 5.7 (the verifier), which gates
Phase 6 (commit). The run record is written even when everything else
fails — a fire that produced neither entries nor a record is the worst
outcome the prompts are engineered against.

## Adding a new component

A safe pattern for extending the system without affecting the runs:

1. **Site-only feature** (new view, new search facet). Edit `site/`. The
   pipeline's runs are untouched.
2. **New entry-frontmatter field.** Specify it in `docs/pipeline.md`
   first, add it to `site/content_model.py` (parser + validator) and
   `tools/check_run.py`, then teach the prompts' Phase 4 to populate it
   and `site/build.py` to render it. Existing entries stay valid because
   new fields are optional with a documented default — a bulk rewrite of
   the store is never the first choice (the changelog contract requires a
   record per edit; a store-wide migration is an operator-authorized
   one-shot tool, like the v3 to v4 `tools/migrate_updates.py`, removed
   after it ran and kept in git history).
3. **New source category.** Add the records to `sources/sources.json` and
   extend `domain_of()` in `tools/plan_sweep.py` (and the domain table in
   `prompts/cti-run.md` Phase 1) so a slice picks them up: an unknown
   category falls to S3. The site's source catalogue follows on
   the next build automatically.
4. **New routine** (e.g. a monthly horizon scan). Add a prompt under
   `prompts/` (follow the audit's pattern: build on `cti-run.md`, define
   only the divergences), create a routine pointing at it, and extend the
   run-id `kind` vocabulary in `docs/pipeline.md` + `content_model.py`.

Anything more invasive (new content type, new repo layout) — update
`docs/pipeline.md` first (it is normative; code follows it), write down
the reasoning in the commit message, and bump the prompt version with a
CHANGELOG entry explaining the *why*. The prompts and the data-model spec
are the load-bearing parts of the system; small contract changes are easy
to ship by accident and hard to roll back — every published entry is a
living record whose provenance fields (`discovered_at`, `run_id`, id) are
fixed forever, and every change to one is a visible changelog record.
