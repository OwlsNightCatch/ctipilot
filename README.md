# ctipilot.ch — Continuous CTI Intelligence Pipeline

> **AI-generated content notice.** Every intelligence entry in this repository is produced autonomously by an LLM running as a [Claude Code routine](https://docs.claude.com/en/docs/claude-code/routines) on Anthropic-managed cloud infrastructure. The exact models vary based on the routine's runtime configuration; every producing run identifies its main-agent, research and verifier models in its run record under `runs/`. The agent fetches public sources, applies the verification rules in [`prompts/verification.md`](prompts/verification.md), and writes the entry files you see in `entries/`. Every claim in an entry is linked inline to its source. No human reviews entries before publication. Verify any operationally critical claim against the linked primary source before acting on it. The entries are not professional advice and may contain errors.

A **continuous Cyber Threat Intelligence pipeline** — a generic, fully organization-parameterizable tool. *What* it covers (constituency, sectors, region, watchlists, policy watch) and *how* the site is branded live entirely in [`config/org-profile.yaml`](config/org-profile.yaml) and [`config/branding.yaml`](config/branding.yaml); the code and prompts carry no organization-specific values. Audience: Tier 2/3 incident responders, threat hunters, detection engineers. Output is **always in English**.

> **Example configuration / POC demo.** The configuration shipped in this repository — the **"Swiss Government Entities"** profile (a broad example lens over Swiss government organizations at the national, cantonal and communal level: administrations, emergency services, police, armed forces) and the ctipilot.ch site it renders — is a demonstration setup. It discloses no information about any real organization: the product/supplier watchlists are intentionally empty, no triage scheme is configured, and the profile does not represent any specific organization's estate, structure, or priorities.

The intel run fires **on whatever cadence the operator sets** (several times a day or once a day are equally first-class); each fire publishes only the *new* verified signal since the previous fire, as individual entry files under `entries/YYYY-MM-DD/`, and appends dated updates or corrections to the entries it already published — **one living entry per finding**, with a changelog. A quality-audit routine re-verifies and improves the store. **There is no brief file — the brief is a query, and the landing page is the brief**: [ctipilot.ch](https://ctipilot.ch/) renders the entry store over a reader-chosen time window (default: the last 24 hours), and the rolling 24 h reads as one coherent brief regardless of how many runs produced it — every entry held to a constant, strict relevance bar. Its volume follows the window's genuine signal (no fixed count); more runs mean lower latency, never more content.

The repository is the single source of truth for the workflow: prompts, source list, the entry store, the entity registry, per-run records, and every policy document are version-controlled. The normative data model is [`docs/pipeline.md`](docs/pipeline.md).

## Where to read

- **The brief:** [https://ctipilot.ch/](https://ctipilot.ch/) — the landing page is the current intelligence window, assembled from the per-finding entries. Pick another window (6 / 12 / 24 / 48 / 72 h or 7 days) or load one more day; the default 24 h window is server-rendered and fully readable without JavaScript. The feed is grouped by **priority**, and the do-now tasks stand on their own tab. An earlier finding returns only when an update changes what a team does, and its row leads with that change. Smaller updates wait in a closed list under the feed. Day pages use the classic brief structure: TL;DR (+ Immediate-Action callout when one exists) → Active Threats → Trending Vulnerabilities → Research, Reports & Policy → Updates to Prior Coverage → Deep Dive → Action Items → Verification Notes.
- **Day archives:** `https://ctipilot.ch/daily/YYYY-MM-DD/` — one static page per completed UTC day, the browsable historical record.
- **Everything else:** per-entry permalinks (`/entries/<date>/<slug>/`), entity pages (`/entities/<key>/` — actors, campaigns, malware, tools, incidents, reports, plus every CVE), source catalogue (`/sources/`), tag/region indexes, the `/trends/` dashboard and the `/ops/` run-telemetry dashboard.
- **GitHub:** the entries are Markdown files under [`entries/`](entries/) — frontmatter metadata + analysis body, each readable natively on GitHub. Run records live under [`runs/`](runs/).

The site deploys automatically on every push to `main` that touches the content store. See [`site/README.md`](site/README.md) for internals and [`docs/operating.md`](docs/operating.md#3-enable-github-pages) for one-time enablement.

## RSS feeds

[`/feeds/`](https://ctipilot.ch/feeds/) is the single discovery page for the RSS feeds and every machine-readable endpoint a SOC integrates (`data/alerts.json`, `data/actions.json`, `data/hunts.json`, `data/cves.csv`, the STIX 2.1 bundle, the MISP feed under `/misp/`, `llms.txt`). Every page advertises the two main feeds via `<link rel="alternate" type="application/rss+xml">` autodiscovery.

| URL | Contents | Truncation |
|-----|----------|------------|
| [`/feed.xml`](https://ctipilot.ch/feed.xml) | One item per completed day page | last 14 |
| [`/feed-items.xml`](https://ctipilot.ch/feed-items.xml) | One item per published entry **plus one item per update / correction** | last 50 |
| [`/feed-public-sector.xml`](https://ctipilot.ch/feed-public-sector.xml) | Per-entry slice — sector: public-sector | last 50 |
| [`/feed-signal.xml`](https://ctipilot.ch/feed-signal.xml) | Act-now slice: critical or high entries and entries with an exploited or KEV-listed CVE, with their updates | last 50 |

`<pubDate>` derives from each entry's `discovered_at` — the moment the pipeline first verified the finding, not a publish schedule or commit time — and, for the per-update items (`guid` = `<entry url>#update-<at>`), from the changelog record's own timestamp. Subscribing to `feed-items.xml` therefore delivers findings *and their later developments* at true discovery latency. `<content:encoded>` carries full HTML. No UTM parameters, no per-source variants — every link is plain canonical.

## Reader features

- **The dynamic brief.** The landing page (`/`) is a rendering over the entry store: default last-24 h window server-rendered (view source and you can read it), client-side re-windowing from `data/timeline.json` (`briefbook.json` without the card HTML, the last ~35 days of entries) when you pick a different window or load one more day.
- **Per-entry permalinks.** Every finding is a first-class page at `/entries/<date>/<slug>/`: the last change, the facts and what to do first, then the analysis, its history, its sources, and a link to the run record that produced it.
- **Notification surface.** `data/alerts.json` carries the last 7 days (by activity moment) of `critical`/`high` entries with headline, summary, immediate-action block, entities, CVEs, `updated_at` and a compact changelog — machine-readable input for paging hooks and chat integrations, including on an update to an already-alerted entry. A `priority: critical` entry always carries a structured `immediate_action` block; the bar for `critical` is deliberately extreme — reserved for genuine stop-and-act items, so criticals stay rare by construction, not by a count cap.
- **Entity registry pages.** Every actor, campaign, malware family, tool, incident and report the pipeline tracks is canonical in [`entities/registry.yaml`](entities/registry.yaml) and rendered at `/entities/<key>/` with its facts, the tasks and guidance of the finding that changed last, every finding about it and co-occurrence links; aliases resolve to one page ("UNC6240" and "ShinyHunters" are the same entity, mechanically).
- **One living entry per finding, with a changelog.** Developments, corrections and improvements are appended to the finding's own entry as timestamped `updates[]` records with matching `## Update / Correction / Improvement — <timestamp>` sections; the frontmatter always reflects the current state, the changelog shows how it got there, and `discovered_at` / `updated_at` carry first publication and the latest material development (only an update with a change line returns the entry to the brief). The permalink of the original *is* the story's whole evolution.
- **Static HTML.** Every page contains its full content on first paint. JavaScript only enhances: window re-rendering on the landing page, search autocomplete, filter chips, theme cycle, copy-link.
- **Topbar search** across day pages, entries, entities (every type) and sources — press `/` anywhere. CVE ids match as a single token.
- **Verification badges.** Single-source entries carry their `verification` value (`single-source`, `single-source-national-cert`, `single-source-victim`, `contradicted`) as reader-visible badges, auditable across the site.
- **Operations dashboard** at `/ops/` — recent runs from `runs/**` frontmatter: per-run gap/window, entries published, sub-agent allocation, fetch failures, verification iterations + residuals, prompt version.
- **Trends dashboard** at [`/trends/`](https://ctipilot.ch/trends/) — weekly-bucketed cohort sparklines (ransomware, actively-exploited vulnerabilities, public-sector, supply-chain, AI-abuse, Switzerland+Europe, nation-state) computed from entry metadata, each cohort linking to its tag, region or sector listing (`/tags/<t>/`, `/regions/<r>/`, `/sectors/<s>/`).
- **Print stylesheet** — `Cmd/Ctrl+P` produces a clean, link-annotated PDF for handover.
- **Light / dark / system theme toggle**, persisted per device.
- **Privacy-by-design analytics** — Umami Cloud (no cookies, no fingerprinting), aggregate counts only; `analytics.provider: "none"` in `config/branding.yaml` turns it off entirely. See [`docs/analytics.md`](docs/analytics.md).
- **SEO / machine-readability** — per-page `<title>` / meta description / canonical URL, per-page-type OpenGraph + Twitter cards (`og:type` `article` on entries and day briefs, `website` elsewhere; `article:published_time` from `discovered_at`, `article:modified_time` from `updated_at`), and schema.org **JSON-LD** on every page: `Article`/`TechArticle` per entry (dates, `keywords`, `about` → CVEs/entities), `WebSite` + `Organization` on the home page, `CollectionPage` + `ItemList` on brief and index pages, and a `BreadcrumbList` site-wide. Plus `sitemap.xml` (canonical indexable URLs only — the legacy `noindex` redirect stubs are excluded), a fully permissive `robots.txt` welcoming every crawler and AI agent, and `.well-known/security.txt`. The structured data helps both search engines surface rich results and AI answer engines ground responses in source-linked content.

## What this repo contains

```
.
├── entries/                   # THE content store — one file per verified finding
│   ├── README.md              # Contract pointer (docs/pipeline.md is normative)
│   └── YYYY-MM-DD/<slug>.md   # Frontmatter = full metadata (current state); body = analysis + dated update sections
├── entities/
│   ├── README.md              # Registry contract pointer
│   └── registry.yaml          # Global entity registry (actors, campaigns, malware, …)
├── runs/
│   ├── README.md              # Run-record contract pointer
│   └── YYYY-MM-DD/<run-id>.md # One per fire: telemetry frontmatter + verification notes
├── prompts/                   # Everything the routines load at runtime
│   ├── cti-run.md             # The intel-run master prompt (fired on the operator's cadence)
│   ├── quality-audit.md       # The quality-audit run (builds on cti-run.md)
│   ├── research-missions.md   # The four research domains' missions
│   ├── cleanup-coordinator.md # Store cleanup program, on hold (tracker: docs/cleanup/STATUS.md)
│   ├── platform-review.md     # On-demand from-scratch platform review, run by a commander session
│   ├── CHANGELOG.md           # Editorial-policy audit trail
│   ├── verification.md        # Fake-news / two-source verification policy
│   ├── entry-template.md      # Canonical entry + run-record skeletons
│   └── check-run-fixes.md     # How to fix common check_run.py FAILs
├── config/
│   ├── org-profile.yaml       # Organization profile: org/sector/region, watchlists, triage scheme, deployment
│   ├── branding.yaml          # Site branding: identity, theme, logos, feeds, analytics
│   ├── product-names.yaml     # How CVE records name a product, and which version rules are tested
│   └── fork-manifest.yaml     # Which paths are platform and which belong to an instance
├── threat-model/              # What the organization wants to know and expects: requirements, events, scenarios
├── intel/
│   └── README.md              # Closed-source drop folder (intel/<date>/, no TLP gate, cited by reference)
├── sources/
│   └── sources.json           # Curated, dynamic CTI source list (about 365 records, tiered)
├── state/
│   ├── cves_seen.json         # Flat fast-lookup CVE index (dedup)
│   ├── cve_stream.json        # Leads of the CVE stream, 14 days, computed and not reviewed (written by the first fire that reads it)
│   ├── source_health.json     # Bounded source-accessibility history
│   ├── coverage_backlog.md    # Verified-but-unpublished items every fire re-gates
│   ├── legacy_review.json     # Re-verification queues of older entries
│   ├── threat_model.json      # The audits' threat model snapshots and pins (written by the first audit that takes one)
│   └── warning_acknowledgments.json # Audit-reviewed ledger of settled-history gate warnings
├── tools/
│   ├── check_run.py           # Phase 5.5 mechanical gate (must exit 0 before commit)
│   ├── build_prior_coverage.py# Per-run dedup index from the entry store
│   ├── run_summary.py         # Compact state digest + source rotation ranking
│   ├── coverage_lookup.py     # Dedup lookups over the per-run coverage index
│   ├── cadence.py             # The one clock: what is due after which gap
│   ├── plan_sweep.py          # S1-S4 source slices plus the mechanical feed probe
│   ├── threat_model.py        # The threat model's command line
│   ├── threat_records.py      # Reads and writes the records under threat-model/
│   ├── scope_rules.py         # Scope exclusions of the organization profile
│   ├── vuln.py                # The computed vulnerability layer: CVE leads for each fire, public CVEs against the configured products, not reviewed
│   ├── word_budget.py         # The word bounds of an entry and the one counting function
│   ├── lookup.py              # Ask the entry store one question from a shell
│   ├── revision_watch.py      # Changed advisories and victim pages behind recent entries
│   ├── claim.py               # Research agents claim a story before drilling it
│   ├── wait_agents.py         # Blocking wait for sub-agents inside one tool call
│   ├── findings_close.py      # Closes a research agent's sweep against the cached bodies
│   ├── findings_digest.py     # Phase 2 triage view of the research findings
│   ├── verify_close.py        # Closes a verifier pass and renders its report
│   ├── claim_ledger.py        # The claim ledger each verifier pass walks
│   ├── kev_window_diff.py     # Every KEV addition in the window and its coverage state
│   ├── entry_record.py        # Appends / amends one fire's changelog record on an entry
│   ├── fold_entries.py        # Folds duplicate entries of one finding into the survivor
│   ├── run_record.py          # Run-record plumbing: facts, clocks, verification block
│   ├── publish_run.py         # Phases 6 and 7: close, commit, push, publish check
│   ├── retro.py               # Run retrospectives: template, check, digest, dispose
│   ├── session_usage.py       # Per-agent token use measured from the fire's transcripts
│   ├── fire_review.py         # What the week's verifier loops say about the platform
│   ├── recall_check.py        # The audit's outside yardstick for misses
│   ├── window_review.py       # The audit's window review: facts and lists per entry
│   ├── state_edit.py          # The one writer of cves_seen.json and sources.json
│   ├── sync_products.py       # affected_products[] to product entities in the registry
│   ├── legacy_review.py       # Re-verification queues of older entries
│   ├── merge_state.py         # Structural three-way merge of the shared state files
│   ├── attack_data.py         # ATT&CK pin: freshness check, update, invariants
│   ├── adr.py                 # Creates, indexes and checks decision records
│   ├── fork_sync.py           # Sets up an instance and pulls the platform's changes into it
│   ├── prompt_section.py      # Prints one section of a prompt by its heading
│   ├── compose_prompts.py     # Renders org-profile.yaml into the ORG-PROFILE managed blocks
│   ├── fetch_source.py        # Bridge fetcher: extract, structured recipes, PDF text, reader
│   ├── source_candidates.py   # Cited-but-untracked publisher surfacing
│   ├── source_health.py       # Recipe-level source accessibility and content probe
│   └── test_*.py              # Offline suites, run by the gate on every fire (test_merge_state.py runs the merge_state and compose_prompts self-tests)
├── site/                      # GitHub Pages reader (static-site generator, stdlib-only)
│   ├── build.py               # SSG entrypoint: the live brief at /, day pages, entry pages, feeds, ops
│   ├── content_model.py       # THE shared parser/validator for entries, registry, runs
│   ├── reader_view.py         # What a reader sees first, and which update returns a finding
│   ├── threat_landscape.py    # Ranks the threat model's landscape from the entries
│   ├── stix_model.py          # STIX 2.1 export of the whole store (/stix/)
│   ├── branding_config.py     # Loader for config/branding.yaml (site identity)
│   ├── taxonomy.yaml          # Controlled vocabulary for entry frontmatter
│   ├── test_build.py          # Stdlib-only smoke tests
│   └── assets/                # CSS, JS (brief.js window renderer), vendored libs
├── docs/
│   ├── goals.md               # What ctipilot is for, for whom, and what it will not do
│   ├── adr/                   # Architecture decision records
│   ├── pipeline.md            # NORMATIVE data model (entries + changelog, registry, runs)
│   ├── architecture.md        # End-to-end map: what reads/writes what
│   ├── operating.md           # Operator runbook: setup, ops dashboard, troubleshooting
│   ├── routines.md            # Catalog of every routine + in-repo prompt
│   ├── audits/                # Quality-audit reports (one per audit fire)
│   ├── cleanup/               # Store cleanup program tracker (STATUS.md)
│   ├── customization.md       # Downstream fork / rebrand guide
│   ├── vulnerability-layer.md # Guide to the computed vulnerability layer
│   ├── private-deployment.md  # Run your own instance and keep taking upstream's improvements
│   ├── deploy-examples/       # Deploy files for hosts other than GitHub Pages
│   ├── measurements/          # Dated cost and quality measurements
│   └── analytics.md           # What we measure, what we don't
├── .github/workflows/
│   ├── auto-merge-claude.yml  # Promotes pushes to claude/** branches onto main
│   ├── deploy-site.yml        # Build + deploy site/ to GitHub Pages
│   ├── source-health.yml      # Weekly-cron GitHub Action firing tools/source_health.py
│   └── compose-profile.yml    # Composes config/org-profile.yaml into the prompts on push
├── .claude/agents/
│   ├── cti-research.md        # Parallel research worker (S1–S4 + conditional S5)
│   └── cti-verification.md    # Cold-reader verifier (generic `sonnet` pin; F1–F18)
├── work/<run-id>/             # Per-run forensic artefacts, committed with each run
└── CNAME                      # Custom-domain marker for GitHub Pages → ctipilot.ch
```

What ctipilot is for: [`docs/goals.md`](docs/goals.md). Why it is built this way: [`docs/adr/README.md`](docs/adr/README.md). For an end-to-end map of how every piece reads and writes data, see [`docs/architecture.md`](docs/architecture.md). For operator setup and the runbook, see [`docs/operating.md`](docs/operating.md).

## Customizing for your organization

The deployment is organization-parameterizable via [`config/org-profile.yaml`](config/org-profile.yaml): describe your organisation / sector / region (the shipped profile is the "Swiss Government Entities" example / POC demo), list **products** and **suppliers** the research agents specifically sweep every run, define your own **vulnerability-triage categories** (every CVE-carrying entry then carries a structured `org_triage` rating in your scheme), set the **national-CERT single-source carve-out list** your deployment trusts, and the **policy/regulatory watch** the intel run's S2 (home region & sector) worker sweeps. `python3 tools/compose_prompts.py --write` renders the profile into the prompts and agent definitions (the `compose-profile` workflow does it on push). Watchlist matches only *sharpen* relevance — general threat-landscape coverage always stays primary (hard anti-overshoot rules; watchlist-driven entries carry `watchlist_hit: true` and the ≤ ⅓ guideline applies). See [`docs/operating.md`](docs/operating.md#customizing-the-organization-profile).

The **published site is equally parameterizable** via [`config/branding.yaml`](config/branding.yaml) + [`site/branding/`](site/branding/README.md): site name and wordmark, taglines, theme colors and fonts, logos and favicon, chart palettes, sector RSS slices, trend cohorts, and analytics (`analytics.provider: "none"` is a one-line tracking off switch that also strips the third-party origins from the CSP). The shipped config *is* the ctipilot.ch default and builds a byte-identical site. **Another organization runs its own instance:** it customizes only configuration, branding and its threat model, takes the platform's improvements with `tools/fork_sync.py` and never receives upstream's intelligence. The guide is [`docs/private-deployment.md`](docs/private-deployment.md), the options are in [`docs/customization.md`](docs/customization.md).

The **threat model** ([`threat-model/README.md`](threat-model/README.md)) holds what the organization wants to know (requirements and requests for information), upcoming events and attack scenarios. Operators and agents fill it, and every run collects against it and against the attack surface you configure (products, vendors, suppliers, services). The site shows all of it: the public example is safe because it ships empty, and a fork hosts its site where only its readers may see it.

## Operating principles (non-negotiable)

These principles are encoded in the prompts and enforced by quality gates on each run.

1. **Zero LLM knowledge.** Every fact in any entry comes from a source fetched in that run. Nothing from training data.
2. **Inline source links at the point of claim.** No bibliography. The reader can click through from the exact sentence; the frontmatter `sources[]` list and the body's inline links must agree.
3. **No IOCs.** No hashes, IP addresses, attacker-controlled domains/URLs, or rule code. Entries cover *knowledge* — TTPs, campaigns, actors, vulnerabilities, targeting, sectors, detection concepts. IOC distribution belongs elsewhere (e.g., MISP).
4. **No vanity metrics.** Skip "median dwell time", "X% YoY", and similar vendor-marketing numbers. Operational scoring (CVSS, EPSS, KEV status) is fine.
5. **Always English** (output). Sources may be in German / French / Italian / Polish; entries translate findings and cite originals by their native title with a brief English gloss.
6. **Two-source verification by default**, with carve-outs for a national CERT / government authority disclosing for its own jurisdiction and a victim's own filing about its own incident. Single-source entries carry a structured `verification` value (`single-source`, `single-source-national-cert`, `single-source-victim`) rendered as a reader-visible badge; contradictions are flagged, never silently resolved.
7. **No repetition across runs — one entry per finding.** Every run builds a prior-coverage index over the last 14 days of entries — **including entries earlier runs published the same day** — which the main agent reads as a compact one-line-per-entry brief and queries per candidate with `tools/coverage_lookup.py` (full matching records, never the whole index). Coverage older than 14 days is caught by the store-wide CVE index. A covered story never becomes a second entry: a material development is appended to the existing entry as a timestamped `updates[]` record (with its own body section), and the mechanical gate FAILs a new entry whose CVEs any existing entry already carries unless it declares that entry in `references[]`.
8. **Relevance discipline (no hardcoded volume) — sound *and* complete.** Entry volume follows a strict relevance/actionability gate, not a count — there is no per-run, per-day, or rolling-24 h target or ceiling. The brief is held to two properties whose weight differs by severity: **sound** throughout (only relevant, accurate, actionable content; very low false positives; no marginal items), and **complete** on the critical and high-severity signal (every exploited exposure, active campaign or confirmed incident touching the constituency is published), so a reader relying on ctipilot.ch alone has no blind spot on anything that matters to their job. Below that bar, quality wins over completeness: a marginal item is dropped or held to two sentences. The window carries exactly the entries that clear the gate, however few or many; more runs mean lower latency, never more content (dedup guarantees it). A run that finds nothing publishes only its run record — a healthy outcome.
9. **Priority is the alert-fatigue control surface.** `critical` ⇔ a structured `immediate_action` block (mechanically enforced) and means "stop reading and act now"; `high` leads the window's TL;DR; `notable` is the standard item; `routine` is kept-for-awareness. A false `critical` trains readers to ignore the channel.
10. **One entity namespace.** Every named actor / campaign / malware / tool / incident / report resolves to a key in `entities/registry.yaml`; aliases are checked before anything new is registered; keys are permanent.
11. **Yearly / periodic threat reports get one dedicated entry**, then are never re-summarised — later coverage references the report's registry entity.
12. **Historical-context rule.** Deep-dive entries on topics with prior public reporting older than ~6 months open with a 3–5-sentence Background paragraph citing 2–3 prior reports.
13. **Recency is gap-derived and self-healing, with a 24 h floor.** Each run's window is computed from the previous intel fire that swept (`window_hours = max(24, gap_hours + 2)`, an audit record never anchors it) — never narrower than a full day even when several fires land inside 24 h; a missed fire simply widens the next window. The underlying event's date is recorded as `event_date` so freshness is never misrepresented.
14. **About one new candidate source per run (a guide).** More when several genuinely strong publishers surface, each with its reason recorded.

## The intel run

A scheduled Claude Code routine fires on whatever cadence the operator configured. The routine is given exactly one instruction: `Read prompts/cti-run.md and execute it.`

The recency window is **derived from the previous intel fire, not from a hardcoded schedule**: every fire computes `gap_hours` since the `started` of the last intel record that swept (the state digest prints it) and covers at least a full day — the gap plus a 2-hour safety overlap, floored at 24 h (`window_hours = max(24, gap_hours + 2)`). This makes the system **self-healing** for missed fires — the next window simply widens — and **cadence-agnostic** — the operator can change the schedule at any time without touching the prompt, and a pause is caught up by the next fire. Entry-level dedup (the 14-day prior-coverage brief and lookups plus the store-wide CVE index) makes the wide, overlapping window harmless: a sub-daily fire re-scans the same 24 h and republishes only the genuinely new delta.

> **One-time setup** required for the routine to publish back to this repo: install the Claude GitHub App on the repo, leave **Allow unrestricted branch pushes** *off* (the routine pushes to `claude/**` only — the auto-merge workflow promotes), and enable Pages. Full instructions: [`docs/operating.md`](docs/operating.md).

Each fire walks through:

1. **Phase 0 — Preflight.** Compute the run id (`YYYY-MM-DDTHHMMZ-intel` — minute-precision, so multiple runs per day are first-class and a same-minute retry is idempotent). Build the prior-coverage index over the last 14 days of entries *including earlier runs today* (`tools/build_prior_coverage.py`) and read its compact coverage brief, one line per entry (`tools/coverage_lookup.py brief`), never the index or the entity registry whole: candidates and names are checked through `coverage_lookup.py check` and `entity`. Plan the sweep (`tools/plan_sweep.py`: S1 to S4 source slices plus a mechanical feed probe that skips quiet feeds), read the one-page state digest (`tools/run_summary.py --brief`), let fixed rules pick leads from the public CVE records (`tools/vuln.py stream`) and detect closed-source drops under `intel/`.
2. **Phase 1 — Parallel research.** Spawn four `cti-research` sub-agents with tiered source slices — (S1) Active Threats & Trending Vulnerabilities, (S2) Home Region & Sector, (S3) Research & Investigative Reporting, (S4) Incidents & Disclosures — plus a conditional S5 intake when intel drops exist. Every worker reads the coverage brief *before* fetching and checks each candidate with `coverage_lookup.py`. Essential-tier sources (national CERTs, CISA, ENISA, …) are attempted every run; standard-tier sources rotate by staleness.
3. **Phase 2 — Verification & triage.** URL spot-checks, two-source / carve-out rule, fake-news guard, CVE verification on NVD/MITRE, the dedup decision (new entry vs update record on the existing entry vs drop), recency re-check, the relevance/actionability gate (drop anything that doesn't clear it, no matter the count), priority assignment.
4. **Phase 3 — Deep-dive selection.** Deep-dive treatment is reserved for an item that earns the long form (rare by construction, not by quota), with category rotation derived from the last 30 days of `deep_dive: true` entries.
5. **Phase 4 — Compose.** One `Write` per new finding — `entries/YYYY-MM-DD/<slug>.md`, strictly from the sub-agents' findings files (anti-embellishment rules; no enrichment from memory) — one appended changelog record + `## Update — <at>` section per existing entry with a material development, plus the run record `runs/YYYY-MM-DD/<run-id>.md`: telemetry frontmatter + verification & coverage notes body.
6. **Phase 5 — State update.** Register new entities (same commit as the entries that need them), sync `state/cves_seen.json`, run the source lifecycle on `sources/sources.json`, refresh `state/source_health.json`.
7. **Phase 5.5 — Mechanical gate.** `python3 tools/check_run.py <run-id>` must exit 0: schema/taxonomy/registry validation, the entry-lifecycle contract (changelog records ⇔ body sections, no silent edits), store-wide CVE dedup, rolling-24 h composition report (informational — no count is gated), `priority` ⇔ `immediate_action`, evidence binding, URL block-list + liveness, IOC scan, run-record completeness, site smoke tests. Fix recipes: [`prompts/check-run-fixes.md`](prompts/check-run-fixes.md).
8. **Phase 5.7 — Verifier loop (gatekeeper).** [`cti-verification`](.claude/agents/cti-verification.md) reads the run's new entries, every entry it updated, and the record cold; a **confirmed CLEAN — two consecutive CLEAN verdicts from independent cold passes — gates publish** (a first CLEAN triggers a confirmation pass). NEEDS_FIXES → remediate, re-run the gate, re-spawn fresh. Every pass walks a claim ledger (`tools/claim_ledger.py`) and answers for every claim in its scope, so a CLEAN means every claim was checked, not a sample. First and confirmation passes cover every claim, post-fix passes the changed claims, the remediated surfaces, every defect class the previous pass found and a seeded quarter. Every pass reads the fire's shared body cache (the text the composer read) and fetches fresh only for uncached pages and a living advisory no earlier pass of the fire re-read (v4.85). A NEEDS_FIXES with one or two findings is fixed and published after a small `fix-check` pass re-reads just the changed claims. **8-iteration cap** (every iteration a fresh spawn of the single `sonnet`-pinned definition) and a documented fail-open at the cap. Verification can drop entries; it never blocks the run record.
9. **Phase 6 — Commit & push the feature branch**; `auto-merge-claude.yml` promotes to `main` (a conflict on the shared state files is merged record by record by `tools/merge_state.py resolve`), then `deploy-site.yml` rebuilds the site. **Phase 7** polls the run record on `origin/main` and then `data/briefbook.json` for the run id — a pushed feature branch is not a published run.

Full walkthrough lives in the prompt itself ([`prompts/cti-run.md`](prompts/cti-run.md)). Architecture map: [`docs/architecture.md`](docs/architecture.md). Operator runbook: [`docs/operating.md`](docs/operating.md).

## The quality audit

A second routine fires on an operator-chosen cadence (weekly is typical; the prompt is cadence-agnostic and audits the window since its previous record): `Read prompts/quality-audit.md and execute it.` Where the intel run produces intelligence, the audit run audits *it* — institutionalized continuous improvement, modeled on the operator-directed full-store audit of 2026-07-11 ([`docs/audits/2026-07-11-intelligence-quality-audit.md`](docs/audits/2026-07-11-intelligence-quality-audit.md)). The audit prompt **builds on the intel-run prompt** — it `Read`s `cti-run.md` at runtime and defines only the divergent lens, so shared machinery can never copy-drift.

> Until 2026-08-27 a third, weekly strategic routine (`prompts/weekly-summary.md`) produced synthesis entries rendered at `/weekly/`. It was retired by operator decision, and on 2026-08-29 its 393 entries were deleted along with the schema that carried them (the `horizon` axis, the `weekly_section` field and the `synthesis`/`outlook` kinds). The ATT&CK-pin freshness duty it carried moved to the audit.

Each fire covers the window since the previous full audit, the last one that ran coverage re-sweeps (default 7 days, self-healing, and beyond about eight days the last seven are audited and the rest reported as an unaudited span) and asks the two questions of the sound-AND-complete doctrine (soundness throughout, completeness with full force on critical/high signal): **soundness** — retrospective cold-reader truth passes re-fetch the primary sources behind every published entry and re-check every CVE id/CVSS (against the per-CVE authority), exploitation/KEV claim, version boundary, victim statement, attribution, evidence quote, ATT&CK id (against the pinned dataset) and classification; and **completeness** — independent research sub-agents re-research the window as if for the first time (including per-publisher research-blog listing sweeps, the discovery path CVE/KEV channels miss) and the returns are diffed against the store. On top of both: a systemic review (runaway runs, publish follow-through, reachable-but-unreadable sources, `actions[]`/priority/classification drift), re-checks of the previous audit's watch items, and effectiveness checks on its shipped fixes. The **first fire of each calendar month** also runs the priority-calibration review — the store's priority distribution against the verifier loop's F16 (priority-calibration) findings — to keep the notification channel honest.

Every confirmed defect is root-caused to a specific mechanism and the fix ships in the same run (prompts, tools, sources, agent definitions — under the versioning rule) or becomes a numbered operator recommendation. Output per fire: an audit report `docs/audits/<date>-quality-audit.md`, one run record (`-audit` run-id suffix), audit-recovered entries where a missed item still clears the inclusion gate, corrections and improvements (and updates for developments it finds) appended to existing entries, and the fixes themselves. A clean audit is a healthy outcome and is reported as such — findings are never manufactured. A wrong published statement is fixed **in the entry that made it** — the erroneous text is corrected where it stands and a timestamped `correction` record explains what was wrong, what is right and the ground-truth source; added precision or sourcing ships as an `improvement` record. There is no separate exception ledger: the entry's own changelog is the audit trail.

## Source list and CVE index — autonomous

The repository is the agent's working memory. Both `sources/sources.json` and `state/cves_seen.json` are maintained by the runs with **no human review gate**. Every change appears in the run's git diff, the commit message, and the run record's `sources_changed[]` telemetry; that's the audit trail.

### Source lifecycle (all transitions autonomous)

- **Discovery → candidate.** When a sub-agent encounters a new high-quality publisher (primary source, editorial track record, in-scope) during research, it's added to `sources.json` with `status: "candidate"`. **Usually one new candidate per run** (a guide), more when several strong publishers surface, each with its reason.
- **Candidate → active.** A candidate is auto-promoted to `active` after **3 distinct runs** in which the source was successfully fetched *and* contributed content to a published entry.
- **Active → demoted (content axis only).** Demotion fires only on the **content axis**, never on the transport axis. After 3 consecutive `consecutive_quiet_periods` increments accompanied by a failed canonical-URL probe, OR after 5 consecutive `consecutive_fetch_failures` of code 404 (sustained 4xx-not-403/429), the source's `reliability` drops one tier and `status` becomes `demoted`. Sustained 403 / 429 / 503 / 5xx **never** demotes — that pattern means the publisher is blocking the agent's request shape, not that the source is dead. For those, the agent records an alternate-URL strategy in `notes` and keeps the source in rotation.
- **Demoted → active (recovery).** A demoted source returns to `active` only when the agent finds a working canonical URL during research and the recovered URL contributes content to an entry.
- **URL updates in place.** Any time a better canonical URL is found for an active source (publisher CMS migration, restructured advisories index), update `url` and append a dated note. The source `id` stays stable so historical references remain valid.

**No source deletion.** Demoted and tier-downgraded sources stay in the file as historical record.

On top of the lifecycle, every source carries a `tier`: the 21 `essential` records (national CERTs, NCSC-CH, CERT-EU, ENISA, BSI, ANSSI, NCSC-UK, NCSC-NL, CERT-PL, CERT-AT, CISA) are attempted on **every** intel run — a miss is disclosed in the run record — while `standard` records rotate on a staleness ranking so nothing silently starves and nothing floods.

### CVE index — autonomous

The agent appends new CVE IDs, bumps `last_seen` on subsequent appearances, updates `title` or `primary_source_url` when better information emerges, and **removes** entries that turn out to be invalid (e.g., a CVE ID that does not resolve on NVD/MITRE). Removals are documented in the run's commit body.

The current list (about 365 records) covers: Swiss/EU national CERTs (NCSC-CH, GovCERT.ch, CERT-EU, ENISA, BSI, ANSSI, NCSC-UK, NCSC-NL, CERT.at, GovCERT.at, CERT-PL, AGID, CCN-CERT); Swiss security firms (Compass Security, scip AG, OneConsult, InfoGuard, Kudelski Security, PRODAFT); top-tier vendor TI (Mandiant/GTIG, Microsoft, CrowdStrike, Unit 42, Cisco Talos, Volexity, ESET, Kaspersky Securelist, Trend Micro, Check Point, Sophos X-Ops, Secureworks, Recorded Future Insikt, Sekoia, Group-IB, Elastic Security Labs, Huntress, Red Canary, The DFIR Report, Sygnia, Truesec, NCC Group, WithSecure Labs, IBM X-Force, Akamai, Cloudflare Cloudforce One, Trustwave SpiderLabs, Tenable, Rapid7); vulnerability research (CISA KEV, watchTowr Labs, Project Zero, ZDI, VulnCheck, GreyNoise, Shadowserver); journalism (Krebs, Schneier, Inside IT, Le Monde Informatique, Malwarebytes, The Record, CyberScoop, BleepingComputer, SecurityWeek, Security Affairs, Help Net Security, SANS ISC, Dark Reading); breach trackers (SEC EDGAR 8-K, UK ICO, CNIL FR, EDPB); civil-society research (Citizen Lab); discovery (r/netsec).

## Reader engagement (privacy-by-design)

The site uses **Umami Cloud** for aggregate visitor counts so the operator can see whether the pipeline's output is being read. Umami is a privacy-by-design alternative to mainstream analytics:

- No cookies. No fingerprinting. No personal data persisted.
- Aggregates only: page URL, referrer host, country (IP discarded after lookup), and a daily-rotated hash for unique-visitor counting.
- Search-string parameters are excluded from collection.
- Block at the network layer if you don't want to be counted: `cloud.umami.is` in your browser, ad-blocker, or DNS resolver. The site keeps working without it.

The site's strict CSP allows only `'self'`, `https://cloud.umami.is` (the script), and `https://gateway.umami.is` (the beacon endpoint) for `script-src` / `connect-src` — no other third-party origin can run code or receive data from this page. Full disclosure at [`/about/docs/analytics/`](https://ctipilot.ch/about/docs/analytics/).

The pipeline's Phase 0 does **not** consume any engagement signal. Editorial weighting is purely verification + home-region/coverage-focus nexus + novelty per [`prompts/verification.md`](prompts/verification.md); what is read is not reflected in what is written.

## Security posture

This is a fully autonomous, self-evolving system: the agent edits its own prompts, mutates its own state, and publishes via the feature-branch + auto-merge chain. The defensive frame is "detect and correct", not "prevent at all costs". Highlights:

- **Phase 5.5 mechanical gate.** Before the verifier and before every commit, `tools/check_run.py` must exit 0: every entry's frontmatter parses and is schema- and taxonomy-valid, entity keys resolve in the registry, every changelog record pairs with its body section and `updated_at` mirrors the last one, no entry was edited without a record for the editing run, no store-wide CVE duplicates (unless declared in `references[]`), `priority` ⇔ `immediate_action` holds, evidence quotes are bound, no blocked/dead source URLs, no IOCs, the run record is complete, and the site smoke tests pass.
- **Adversarial verification loop.** An independent cold-reader sub-agent (the current Claude Sonnet, fresh spawn per iteration) traces every claim to its cited source before publish (from the fire's cached bodies, fresh reads only for uncached pages and a living advisory no earlier pass of the fire re-read). The commit is gated on two consecutive CLEAN verdicts, or on one or two fixed findings whose fixes a small `fix-check` pass re-read.
- **No silent edits.** A published entry changes only through a dated, attributed `updates[]` changelog record with a matching body section — `discovered_at`, `run_id` and the entry id never change, and the gate FAILs any edit without a record for the editing run, so the published record cannot be silently rewritten. Git carries the exact diff of every correction.
- **Feature-branch-only publishing.** Nothing writes to `main` except the auto-merge workflow; every routine commit is a reviewable diff.
- **Vendored library integrity.** `site/build.py` aborts on SHA-256 mismatch against [`site/assets/vendor/HASHES`](site/assets/vendor/HASHES).
- **Strict CSP** delivered via meta tag — no inline scripts; `script-src` / `connect-src` restricted to `'self'` plus the two Umami origins; no inline frames or forms.
- **Build-side Markdown sanitisation** with a pinned tag/URI-scheme allowlist. The build refuses any rendered output that would carry an event handler, a `javascript:` / `data:` URI, or a forbidden tag.
- **Site privacy guarantees:** no cookies, no fingerprinting, no third-party scripts other than Umami's privacy-by-design tracker.

## Verification policy

Entries explicitly defend against fake-news patterns common in CTI feeds: ransomware leak-site theatrics, hallucinated CVE numbers, AI-generated security blogspam, vendor PR dressed as research, re-runs of months-old news (the `event_date` field pins the real timeline), sweeping unbacked attribution, and Telegram/X-only sourcing.

See [`prompts/verification.md`](prompts/verification.md) for the sourcing rules and the `verification` frontmatter enum that surfaces the sourcing status of every entry.

## License / classification

The repository contains no IOCs and no operationally sensitive material — only public-source synthesis with links. **The pipeline applies no TLP or public/private filter**: everything the agents can read (including anything under [`intel/`](intel/README.md)) is fair game to process, so on the public deployment the control is simply what is committed to the repo. Each entry instead carries an explicit, configurable **classification** — the NATO Admiralty code (a source-reliability letter A–F plus an information-credibility number 1–6) for intelligence items, and, only when the org profile configures a patch-triage scheme, the org's rating (`org_triage`) for vulnerabilities (with none configured, as shipped, vulnerabilities carry the Admiralty code too). Source reliability in [`sources/sources.json`](sources/sources.json) uses the same Admiralty A–F scale. To keep material non-public, run the stack privately (private repo + internal hosting): see [`docs/private-deployment.md`](docs/private-deployment.md).
