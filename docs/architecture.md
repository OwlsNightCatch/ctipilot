# Architecture

The map of the repository: what exists, who reads it and who writes it. It
describes today's state. How it got there stands in
[`prompts/CHANGELOG.md`](../prompts/CHANGELOG.md), and why in the
[decision records](adr/README.md).

| You want | Read |
|---|---|
| What the platform is for | [goals.md](goals.md) |
| Every field, rule and gate check | [pipeline.md](pipeline.md), the normative data model |
| To set it up or fix it | [operating.md](operating.md) |
| To run your own copy | [private-deployment.md](private-deployment.md) |
| How the vulnerability stream and the computed layer work | [vulnerability-layer.md](vulnerability-layer.md) |
| Who can publish, what text from outside can reach, and which risks are open | [security.md](security.md) |

If this file and `pipeline.md` disagree on a field or a rule, `pipeline.md` wins.

## One picture

```
  Claude Code routines (cloud)            operator (branch, web editor)
   intel run:     prompts/cti-run.md       config/  threat-model/  intel/
   quality audit: prompts/quality-audit.md
        │ clone main, work, push a claude/** branch        │
        ▼                                                  ▼
  ┌─────────────────────────── repository ───────────────────────────┐
  │ content   entries/  entities/  runs/  retros/  threat-model/     │
  │ state     state/  sources/  attack/  work/<run-id>/              │
  │ machinery prompts/  .claude/  tools/  config/  site/  docs/      │
  └──────────────────────────────────────────────────────────────────┘
        │ push of claude/**
        ▼
  auto-merge-claude.yml ──▶ main ──▶ deploy-site.yml
   merges, resolves shared            runs site/build.py,
   state files record by record       pushes site/_site/ to gh-pages
                                          │
                                          ▼
                              https://ctipilot.ch/
                              static pages, feeds, JSON, STIX, MISP
```

Two routines write content. Everything else reads it. The site is a consumer
and never writes back.

## Every directory

| Path | What it holds | Written by | Read by |
|---|---|---|---|
| `entries/<date>/<slug>.md` | One finding per file, for its whole life | Both routines, through `tools/entry_record.py` after publication | Site, tools, agents by lookup |
| `entities/registry.yaml` | One record per actor, campaign, malware, tool, incident, report, trend, policy and product | Both routines in Phase 5, `tools/sync_products.py` for products | Site, gate, `coverage_lookup.py entity` |
| `runs/<date>/<run-id>.md` | One record per fire: telemetry and notes | The fire itself, through `tools/run_record.py` | Next fire, gate, audit, `/ops/`, `/runs/` |
| `retros/<date>/<run-id>.md` | One retrospective per fire: the agent's own account and suggestions | The fire, through `tools/retro.py` | Audit, `/ops/` (cost) |
| `retros/dispositions/<by>.yaml` | The decision on each suggestion | Audit or an operator session, `retro.py dispose` | `retro.py digest`, gate |
| `threat-model/{requirements,events,scenarios}/` | What the organization asks and expects, one file each | Operator (all three), agents (events and scenarios) through `tools/threat_model.py` | Sweep planner, both routines, `/threat-model/` |
| `intel/<date>/` | Closed-source documents, dropped by the operator. Usually empty | The operator's script | Intake agent S5, verifier, gate |
| `state/` | Shared state files, see [below](#state-one-writer-per-file) | See below | See below |
| `sources/sources.json` | The source list, about 390 records. Each record is also its reading recipe | `tools/state_edit.py` | Sweep planner, `source_health.py`, `/sources/` |
| `attack/enterprise-attack.json` | The pinned MITRE ATT&CK release | `tools/attack_data.py --update` only | Gate, site, `attack_data.py --lookup` |
| `work/<run-id>/` | Working files of one fire, committed with it: briefs, findings, claim lists, verifier reports, gate log. Raw page bodies stay out of git. The audit removes a folder after 14 days, see [pipeline.md](pipeline.md#what-work-keeps) | The fire, its sub-agents and the tools | Audit, reviews, later fires |
| `work/<name>/` | Working files of reviews and one-time programs. They leave 14 days after their last commit | Interactive sessions | People |
| `config/` | The organization, the branding, product names, the fork manifest, see [below](#config-what-a-deployment-sets) | Operator, platform sessions | Tools, prompts (composed), site |
| `prompts/` | What the routines load, see [below](#prompts-and-agents) | Platform sessions, routines under the versioning rule | Both routines, `/about/` |
| `.claude/` | Agents, hooks, rules, memory, settings, see [below](#claude-code-setup) | Platform sessions, memory by every session | Claude Code |
| `CLAUDE.md` | The rules every main session starts with. Sub-agents do not load it | Platform sessions | Claude Code |
| `tools/` | The command line tools and their tests, see [below](#tools) | Platform sessions | Both routines, workflows, operator |
| `site/` | The static site generator, see [below](#the-site) | Platform sessions | `deploy-site.yml`, gate |
| `docs/` | Documentation, decision records, audit reports, measurements | Platform sessions, the audit (`docs/audits/`) | People, `/about/`. The routines read `pipeline.md`, the audit also earlier reports |
| `.github/workflows/` | Four workflows, see [below](#workflows) | The operator alone | GitHub Actions |
| `README.md`, `LICENSE`, `CNAME` | Front page, licence, custom domain of GitHub Pages | Platform sessions, operator | `/about/`, GitHub |

A new top-level path needs a line in `config/fork-manifest.yaml`, or the gate
fails.

## State: one writer per file

| File | Holds | Written by | Read by |
|---|---|---|---|
| `state/cves_seen.json` | Every CVE id the platform met, with first and last date | `state_edit.py cve` in Phase 5 | `coverage_lookup.py`, gate, search |
| `state/cves/` | One row of public facts for every CVE, in files by day of publication. Computed, not reviewed | `vuln.py stream-close` in Phase 5, `vuln.py watch` | The stream, `vuln.py status`, `/vulnerabilities/` |
| `state/cve_stream.json` | Leads and due findings of the last 14 days, their outcome, each read of 90 days, how far each source was read, the KEV date of every CVE on file | `vuln.py stream-close` in Phase 5, `vuln.py watch` | Next fire, audit, `/vulnerabilities/`, landing page |
| `state/cve_history.jsonl` | What was decided about each CVE that a rule raised or a fire dropped, and what brought it back. Nothing is ever removed | `vuln.py stream-close` and `watch`, `vuln.py history` in `publish_run.py push` | The stream, `coverage_lookup.py`, `/vulnerabilities/`, CVE pages |
| `state/source_health.json` | The last 12 probes of every source | `tools/source_health.py`, by a fire when the last sweep is 20 hours old | `/ops/`, source lifecycle |
| `state/coverage_backlog.md` | Verified items that could not be published yet | Any fire, by hand | Phase 0 of every fire |
| `state/legacy_review.json` | The audit's queue `unaudited` (high and critical entries no audit read claim by claim) and the list `pending`, which gives an entry made from an old daily brief its label. Also which audit answered an entry, and its verdict | `tools/legacy_review.py`, `tools/fold_entries.py` | Audit, site (label "not re-verified") |
| `state/warning_acknowledgments.json` | Gate warnings on finished run records that an audit accepted, each with its reason | The audit, by hand | Gate |
| `state/threat_model.json` | Snapshots of the threat landscape and pins with an end date | `threat_model.py snapshot`, `pin`, `unpin`, by the audit only. The first audit that takes a snapshot creates it | Threat model tools, `/threat-model/` |
| `state/watch_snapshots.json` | The newest snapshot of each watched page, as hashes | `revision_watch.py check` in every fire | Revision watch |
| `state/claim_readings.json` | Which run read a claim as correct, against which text of its page | `claim_ledger.py --truth`, by the audit | Claim ledger: a truth pass skips a settled claim |
| `state/threat_memory.json` | When a fire last searched a name or asked a question of the threat model | `threat_model.py`, called by the planner of every fire | Planner, threat model tools |
| `state/audit_results.json` | Verdicts of audits whose record has no count, the settled claims each audit sampled, and the claims a fire changed that no pass has read since | `run_summary.py`, called by `claim_ledger.py --truth` and `prune_work.py --save` | `run_summary.py --error-rate-since` and `--unconfirmed-since`, `claim_ledger.py --settled-rate` |
| `state/vuln/` | What the computed layer found for the products of an instance, and its advisories. Exists only where the profile names a product | `vuln.py update` | `vuln.py show`, `explain` and `advisories`, `/vulnerabilities/` |

Two branches may change the same state file. `tools/merge_state.py` merges
these files record by record, so neither side loses work. Entry, run and
retrospective files have paths of their own and cannot conflict.

## Prompts and agents

| File | What it is | Loaded by |
|---|---|---|
| [`cti-run.md`](../prompts/cti-run.md) | The intel run, Phases 0 to 7. Works with any cadence, because the window comes from the gap since the last fire that swept | Intel routine. The audit reads it too |
| [`quality-audit.md`](../prompts/quality-audit.md) | The audit: only what differs from the intel run, so shared rules stand once | Audit routine |
| [`verification.md`](../prompts/verification.md) | Sourcing and fake-news rules, the two-source rule and its exceptions | Both routines |
| [`entry-template.md`](../prompts/entry-template.md) | Skeletons for entries and run records | Phase 4 |
| [`research-missions.md`](../prompts/research-missions.md) | The mission of each research domain | `plan_sweep.py`, which puts it at the top of the slice |
| [`check-run-fixes.md`](../prompts/check-run-fixes.md) | How to fix each gate failure, and what to do by hand when a tool breaks | Phase 5.5, and when a tool breaks |
| [`computed-advisory.md`](../prompts/computed-advisory.md) | How to compose an advisory that a rule about the organization's own products asks for | Phase 4, only when there is one |
| [`rule-admitted.md`](../prompts/rule-admitted.md) | How to compose a due finding: a flaw that a rule with the action `entry` admitted | Phase 4, only when there is one |
| [`platform-review.md`](../prompts/platform-review.md) | A review of the whole platform, for an interactive session | Operator, by hand |
| [`architecture-challenge.md`](../prompts/architecture-challenge.md) | A challenge of the architecture and of every information step against the common standards. It judges and proposes, and changes nothing | Operator, by hand |
| [`CHANGELOG.md`](../prompts/CHANGELOG.md) | The version history of prompts and platform | Gate (version check), people |

The routine text and the catalogue of prompts stand in
[routines.md](routines.md).

Two sub-agents do the reading, both defined under `.claude/agents/`:

| Agent | Job | May write |
|---|---|---|
| [`cti-research`](../.claude/agents/cti-research.md) | The four research domains S1 to S4 of an intel run, the closed-source intake S5 when documents were dropped, computed advisories as S6 and S7 (up to five each, researched and never judged), the vulnerability stream as S8 (S9 with more than 20 rows), deep reads, and the coverage re-sweeps G1 to G3 of an audit | `work/<run-id>/` only |
| [`cti-verification`](../.claude/agents/cti-verification.md) | The cold reader. Compares every claim in its scope with the cited page, and reports. The audit's truth passes use it too | Its own verdict files, through `Bash` and `tools/verify_close.py` |

Neither touches entries, state or git. The main agent makes every edit.

## Claude Code setup

| Path | What it does |
|---|---|
| `.claude/settings.json` | Starts the hooks, turns on repository memory, sets the compaction window and the effort, denies tools the routines never use |
| `.claude/hooks/setup-memory.sh` | At session start: links Claude Code's memory folder to `.claude/memory/`, so that what a session learns is committed |
| `.claude/hooks/setup-deps.sh` | At session start: installs the pinned packages of `tools/requirements.txt` (page text extraction, YAML) |
| `.claude/hooks/precompact.sh` | Before a compaction: tells the summary what to keep and that the prompt section must be read again |
| `.claude/rules/prompt-editing.md` | The versioning rule. Loads when a session opens a file under `prompts/` or `.claude/agents/` |
| `.claude/rules/decision-records.md` | When to read or write a decision record. Loads with `prompts/`, `tools/`, `config/`, `site/` and `docs/` |
| `.claude/memory/` | Lessons and operator orders, one topic per file. `MEMORY.md` is the index every main session loads. Memory that does not reach `main` is lost |

An instance puts its own session rules into `.claude/rules/instance-<topic>.md`.

## Config: what a deployment sets

| File | Holds | Reaches |
|---|---|---|
| [`org-profile.yaml`](../config/org-profile.yaml) | Who the platform serves, attack surface, scope exclusions, triage and rating schemes, trusted national CERTs, policy watch, local press, settings of the computed layer, publishing | The prompts and agents through `tools/compose_prompts.py`, the tools and the site directly |
| [`branding.yaml`](../config/branding.yaml) | Name, colours, logos, feed slices, trend groups, analytics | The site, through `site/branding_config.py` |
| [`product-names.yaml`](../config/product-names.yaml) | How CVE records spell a product, one id per product and vendor, and which version rules were tested | The computed layer |
| [`well-known-products.yaml`](../config/well-known-products.yaml) | Named groups of products in wide use, for a rule to ask for. Not the attack surface of anyone, and no word on what happens with a flaw | The rules, `/vulnerabilities/` |
| [`vulnerability-rules.yaml`](../config/vulnerability-rules.yaml) | Every rule that makes an entry without triage, a lead or nothing of a flaw, and the bounds of a fire ([guide](vulnerability-rules.md)) | `tools/vuln.py`, the gate, `/vulnerabilities/` |
| [`fork-manifest.yaml`](../config/fork-manifest.yaml) | Which paths belong to the platform and which to an instance | `tools/fork_sync.py`, gate |

`python3 tools/compose_prompts.py --write` renders the profile into
`ORG-PROFILE` blocks inside four files:

| File | Blocks |
|---|---|
| `prompts/cti-run.md` | Mission and audience, profile and attack surface, `org-policy-watch` |
| `prompts/verification.md` | `org-certs`, the national CERTs trusted as a single source |
| `.claude/agents/cti-research.md` | Mission and audience, attack surface, `org-certs`, `org-policy-watch` |
| `.claude/agents/cti-verification.md` | Organization context |

Nobody edits a block by hand. The rules around the blocks name no
organization. The shipped values are the example profile "Swiss Government
Entities". Attack surface, scope exclusions, triage scheme and
layer settings ship empty, and empty means the default. All options:
[customization.md](customization.md).

## Tools

Every tool prints its options with `--help`, and its docstring says how it
works. Most have a suite `tools/test_<name>.py`. The gate runs all suites and
`site/test_build.py` on every fire.

"Intel" and "audit" mean the main agent of that routine calls the tool.

**Plan and research**

| Tool | What it does | Called by | Writes |
|---|---|---|---|
| `cadence.py` | The one clock: which window the next fire takes, and what is due after which gap | Most tools, operator | Nothing |
| `build_prior_coverage.py` | Indexes the entries of the last 14 days, longer after a pause | Intel, audit (Phase 0) | `work/` |
| `coverage_lookup.py` | Says whether a candidate, a name or a URL is covered, and prints the matching entry | Intel, audit, both agents | `work/` (coverage brief) |
| `run_summary.py` | One page of state for Phase 0. For the audit also: fires without a confirmed CLEAN, stretches nobody swept, entries over their word bound, the rate of factual errors per audit | Intel, audit | `work/`, `state/audit_results.json` |
| `kev_window_diff.py` | Every addition to CISA KEV in the window, with its coverage | Intel, audit | `work/` |
| `plan_sweep.py` | Gives each source to one research domain, reads every feed once and writes the four slices, see [below](#what-the-sweep-planner-does) | Intel, audit | `work/` |
| `revision_watch.py` | Finds cited advisories and victim pages that changed, see [below](#what-the-revision-watch-does) | `plan_sweep.py`, `publish_run.py`, audit | `work/`, `state/watch_snapshots.json` |
| `scope_rules.py` | Checks the scope exclusions, tests them on products and past fires | Planner, lookup, threat model, audit, operator | Nothing |
| `threat_model.py` | The command line of the threat model: questions for a fire, matches, answers, review | Intel, audit, planner, operator | `threat-model/`, `state/threat_model.json`, `state/threat_memory.json`, `work/` |
| `threat_records.py` | Reads and writes the records under `threat-model/` | `threat_model.py`, gate, site | Library |
| `fetch_source.py` | Reads the web, see [below](#how-pages-are-read) | Intel, audit, both agents, most tools that read | `work/` (page cache, not in git) |
| `claim.py` | A research agent claims a story, so that no two agents research the same one | `cti-research` | `work/` |
| `findings_close.py` | Closes a research agent's sweep: checks quotes against the cached pages | `cti-research` | `work/` |
| `findings_digest.py` | Shows the findings of all agents in short form for triage | Intel (Phase 2) | `work/` |
| `wait_agents.py` | Waits inside one call until sub-agents return or stall | Intel, audit | Nothing |

**Vulnerability layer** (computed, not reviewed, guide: [vulnerability-layer.md](vulnerability-layer.md))

| Tool | What it does | Called by | Writes |
|---|---|---|---|
| `vuln.py` | The one command: rows, leads and due findings for a fire (`stream`, `due`, `stream-drop`, `stream-close`), the same between fires (`watch`), one CVE (`status`, `history`), the rules and what they would raise (`rules`, `replay`), CVEs that concern the configured products (`update`, `show`, `explain`), advisories to write (`advisories`), ids and standard names (`name`) | Intel, audit, operator, `publish_run.py` | `state/cves/`, `state/cve_stream.json`, `state/cve_history.jsonl`, `state/vuln/`, `work/` |
| `vuln_stream.py` | Reads the six sources, asks the rules about each changed row, carries out their actions, and tracks what became of leads and due findings | `vuln.py` | Through `vuln.py` |
| `vuln_rows.py` | The rows: their shape, their files, and the status of a CVE | `vuln.py`, `vuln_stream.py`, the site | `state/cves/` through `vuln.py` |
| `vuln_known.py` | The list of well-known products: which groups a product is in | `vuln_stream.py`, the site | Library |
| `vuln_feeds.py` | Reads ENISA EUVD, Microsoft's update guide and the GitHub Advisory Database | `vuln_stream.py` | Library |
| `vuln_history.py` | Remembers what was decided about each CVE and says when a dropped one returns | `vuln.py`, `vuln_stream.py` | `state/cve_history.jsonl` through `vuln.py` |
| `vuln_engine.py` | Compares a record with an installed version | `vuln.py` | Library |
| `vuln_rules.py` | Reads the rules file, holds the words of a query and the actions, and asks the rules about a flaw | `vuln.py`, `vuln_stream.py`, the gate, the site | Library |
| `vuln_names.py` | One id per product and vendor, from any spelling | `vuln.py`, `vuln_stream.py` | Library |
| `vuln_sources.py` | Reads the public CVE list, CISA KEV, EPSS and Red Hat, and cleans text from records | `vuln.py`, `vuln_stream.py` | Local cache |
| `vuln_vendor.py` | Reads the lists of Red Hat, Atlassian and Palo Alto Networks, each only when the profile names its product | `vuln.py` | Local cache |
| `vuln_readback.py` | A second, separate reading of the same records that can veto a "fixed" | `vuln_engine.py`, `vuln.py readback` | Library |

**Write and register**

| Tool | What it does | Called by | Writes |
|---|---|---|---|
| `entry_record.py` | The only way to change a published entry: adds the changelog record and its section, shows the difference for the verifier | Intel, audit, `cti-verification` (reads) | `entries/` |
| `fold_entries.py` | Folds a duplicate entry into the surviving one, the only way an entry file goes away | Audit | `entries/`, registry, `state/legacy_review.json` |
| `word_budget.py` | The word bounds of an entry and the one counting function | Gate, `entry_record.py`, audit tools | Library |
| `state_edit.py` | The only writer of the CVE index and the source list | Intel, audit, `publish_run.py` | `state/cves_seen.json`, `sources/sources.json` |
| `sync_products.py` | Gives every product named in an entry one record in the registry | Intel (Phase 5) | `entities/registry.yaml` |
| `attack_data.py` | Checks, updates and looks up the ATT&CK pin | Intel (lookup), audit (check, update) | `attack/enterprise-attack.json` |
| `run_record.py` | Creates the run record and fills counts, clocks, the verification block, the notifications and an audit's error count | Intel, audit, `publish_run.py` | `runs/`, `work/` |

**Check and publish**

| Tool | What it does | Called by | Writes |
|---|---|---|---|
| `check_run.py` | The gate. Reads only. Exit 0 is required before every commit with entries or a run record. With `--drops` it checks the reasons of a fire's drops alone, in Phase 2. Its checks: [pipeline.md](pipeline.md#the-mechanical-gate) | Intel, audit, `publish_run.py` | `work/` (gate log) |
| `claim_ledger.py` | Lists every claim a verifier pass must answer, see [below](#how-verification-is-scoped) | Intel, audit | `work/`, `state/claim_readings.json` |
| `verify_close.py` | Closes a verifier pass: every claim needs a verdict, every failure a finding | `cti-verification` | `work/` |
| `publish_run.py` | Closes, commits, pushes and confirms a fire in three calls: `close`, `push`, `live`. While `deployment.notify` names a channel (it is empty today), `live` also prints the operator's notifications, and a fourth call, `notified`, records what became of them | Intel, audit | `runs/`, `work/`, git |
| `merge_state.py` | Merges the shared state files record by record | `publish_run.py`, `auto-merge-claude.yml`, `fork_sync.py` | Conflicted files |
| `session_usage.py` | Measures the tokens and estimated cost of a fire from its transcripts | `publish_run.py` | `work/` |
| `retro.py` | Writes the retrospective's frame, checks it, lists open suggestions, records decisions | Intel, audit, `publish_run.py` | `retros/` |

**Audit and review**

| Tool | What it does | Called by | Writes |
|---|---|---|---|
| `window_review.py` | Facts and lists about the entries of a window: priorities, ratings, techniques | Audit | Nothing, or a file you name |
| `fire_review.py` | What the verifier loops of a window say about the platform, and the hours from a CVE record to its entry, read from the public CVE API | Audit | Nothing, or a file you name |
| `recall_check.py` | Which high-rated advisories of NCSC-NL and CERT-EU the store misses | Audit | Nothing |
| `fire_changes.py` | Which commits of fires touched tools, prompts, `.claude/`, the site, `config/`, workflows or `CLAUDE.md`, which merges carry a change of their own, and their diffs. Reads git only | Audit | Nothing |
| `reader_issues.py` | The open GitHub issues of readers, each line marked as untrusted | Audit | Nothing |
| `legacy_review.py` | The audit's queue of high and critical entries no audit read claim by claim | Audit | `state/legacy_review.json` |
| `prune_work.py` | Folders under `work/` older than 14 days: lists them, saves what later fires need of them (`--save`), removes them (`--apply`) | Audit | `work/`, and with `--save` five files under `state/` |
| `work_state.py` | The five files under `state/` that remember more than `work/` keeps: their owners, format and completeness check | `prune_work.py`, their owners, `merge_state.py`, `state_edit.py` | Library |
| `source_health.py` | Reads every source through its own recipe and says whether it still delivers | Intel (Phase 5) | `state/source_health.json` |

**For people and platform sessions**

| Tool | What it does | Called by | Writes |
|---|---|---|---|
| `lookup.py` | One question to the store: CVE, product, actor, technique or words | Analyst, triage agent | Nothing |
| `compose_prompts.py` | Validates the profile and renders it into the prompts | Whoever edits the profile, `compose-profile.yml` | The four composed files |
| `prompt_section.py` | Prints one section of a prompt, after a compaction | Intel, audit | Nothing |
| `adr.py` | Creates, indexes and checks decision records | Platform session | `docs/adr/` |
| `fork_sync.py` | Makes a copy into an instance and later brings the platform's changes | Operator of an instance | The instance's files |
| `suite_profile.py` | Helper for suites: tests must not depend on the values an organization fills in | Test suites | Library |

`tools/fixtures/` holds test data: a filled profile, which
`tools/test_filled_profile.py` runs the suites on, and real CVE records with
their expected answers. `tools/requirements.txt` pins the packages.

### What the sweep planner does

`plan_sweep.py` runs once in Phase 0. It decides what the research agents
read, so that they spend their calls on sources that moved.

- **One domain per source.** Essential sources are in their slice every fire.
  Standard sources rotate, the one not read for longest first.
- **Every feed is read once.** A feed without anything new in the window is
  `quiet`: that read is the sweep, and no agent gets it. A failed or outdated
  feed is handed to an agent.
- **Sources without a feed** are read through the recipe in their record: a
  sitemap, the vendor's records in the EU Vulnerability Database, Microsoft's
  and Oracle's advisory lists, SEC filings, leak-site claims for the home
  country.
- **It remembers.** A title an agent saw in the last 48 hours and nobody cited
  is only counted. Sitemap pages an earlier fire read do not come back when a
  publisher saves its whole site again.
- **It marks.** An item that names a covered story shows the entry. An item
  under a scope exclusion shows the rule. A mark never hides a line.
- **It searches the press.** One query per home language for incidents, one
  for the names that lead the window's entries and the threat model, one for
  the configured suppliers. Google News answers.
- **It puts questions on top.** Due requirements, events and the
  organization's own products and suppliers open the slice they belong to.
- **It runs the revision watch** and adds the changed pages.
- **A short feed is named.** When a feed does not reach back to the last read,
  the slice says so.

### What the revision watch does

- It re-reads the advisories that entries active in the last 14 days cite, the
  vendor pages of active critical and high entries, the victim's own pages of
  incident entries, and the advisory of every CVE still marked without a
  patch, whatever its age.
- A changed page names every entry that cites it, whatever the entry's age.
  Older entries add no page to the reading.
- It compares each page with the last snapshot, line by line, and reports only
  added lines. A new layout is a new baseline, not a change.
- It names pages that are gone, and pages whose own date is newer than the
  entry's last record.
- Snapshots hold hashes, never text. A fire's own stand in
  `work/<run-id>/advisory-watch.json`, the newest of each page in
  `state/watch_snapshots.json`.

### How pages are read

`fetch_source.py` is a reader with a browser's request shape, because several
publishers refuse the default one. The order of attempts is fixed: feed,
`extract` (the article text), a recipe for the publisher (`cisa-kev`,
`ncsc-csh`, `msrc`, `enisa-euvd` and others), `WebFetch` for sites the
container cannot reach, and `jina`, a paid reader, last. `pdf` takes the text
out of a PDF and says so when there is none. It accepts https only, refuses
private addresses, checks redirects and caps the size. With `--run` a page is
kept in the fire's cache, so that composer, gate and verifier read the same
text. The whole ladder: `.claude/agents/cti-research.md` § Fetch ladder.

### How verification is scoped

`claim_ledger.py` turns the fire's text into numbered claims. A pass counts
only when every claim in its scope has a verdict.

| Role | Scope |
|---|---|
| `first`, `confirmation` | Every claim |
| `post-fix` | Changed claims, what the fixes touched, the defect classes of the last pass, and a sample of a quarter of the rest |
| `fix-check` | The changed claims and the fields that repeat them, after a pass with one or two findings |

Large scopes are split over parallel verifiers. A pass reads the cached page
and fetches again only what is not cached, or an advisory that publishers
revise in place and that no pass of this fire has read again. For the audit
the tool writes the same list over whole entries, without the claims that
independent passes already settled on an unchanged page. Loop, cap and
publish rule: `prompts/cti-run.md` Phase 5.7.

## Workflows

No agent changes these files. That is a rule, and it is not proved that GitHub
would refuse it ([security.md](security.md#can-a-run-change-a-workflow)). A
change waits as a patch in [operator-patches.md](operator-patches.md) until the
operator applies it.

| Workflow | Starts on | Does | Writes to `main` |
|---|---|---|---|
| [`auto-merge-claude.yml`](../.github/workflows/auto-merge-claude.yml) | A push to `claude/**`, or by hand with a branch name | Merges the branch, resolves state files with `merge_state.py`, deletes the branch. Any other conflict fails loudly | Yes, all agent work |
| [`deploy-site.yml`](../.github/workflows/deploy-site.yml) | A finished auto-merge, a direct push to `main` that touches a build input (content, state, sources, docs, prompts, README, `site/`, `config/`, `attack/`, `tools/`, `threat-model/`) or the workflow itself, a CVE watch that committed, or by hand | Builds the site and pushes it to `gh-pages` | No |
| [`fire-watch.yml`](../.github/workflows/fire-watch.yml) | Every six hours, or by hand | Fails when the newest intel fire on `main` is older than the threshold (36 hours), so GitHub mails the operator | No |
| [`cve-watch.yml`](../.github/workflows/cve-watch.yml) | 10:17, 16:17 and 22:17 UTC, or by hand | Runs `tools/vuln.py watch`, then starts the deploy when it committed | Yes, the files that `tools/vuln.py watch --paths` names |
| [`compose-profile.yml`](../.github/workflows/compose-profile.yml) | A push that touches the profile, the compose tool or a composed file | On an operator's branch it composes and commits. On `main` and `claude/**` it only checks and fails on drift | No |

`deploy-site.yml` follows `auto-merge-claude.yml`, and `cve-watch.yml` starts
it after a commit. The others are independent.

## The site

`site/build.py` writes one static HTML page per URL into `site/_site/`, which
is not in git. It needs only Python's standard library. Every page is complete
without JavaScript.

| File | Part |
|---|---|
| `site/build.py` | All pages, feeds and JSON files |
| `site/content_model.py` | The one parser and validator for entries, registry and run records. The gate and the tools use it too, so writer and reader cannot drift |
| `site/reader_view.py` | Which update returns a finding to the feed, and what an entry page shows first |
| `site/threat_landscape.py` | Ranks the threat landscape from the entries, also for the tools |
| `site/cve_stream.py` | `/vulnerabilities/` and `data/vulns/` |
| `site/cve_history.py` | The status and the triage history of each CVE, `data/cve-history.json`. Reads `state/cve_history.jsonl`, in an instance also `state/vuln/cve_history.jsonl`, and derives what happened to an entry from the entry. Writes nothing back. Without the files the site builds and shows what the entries say |
| `site/stix_model.py`, `site/misp_model.py` | The STIX 2.1 bundles and the MISP feed |
| `site/branding_config.py` | Reads `config/branding.yaml` |
| `site/taxonomy.yaml`, `site/product_classes.yaml` | The allowed values for tags, regions, sectors and CVE fields, and the classes of technology |
| `site/data_keys.json` | The keys each JSON endpoint promises. A test compares |
| `site/assets/`, `site/branding/` | CSS, JavaScript, vendored libraries with checksums, an instance's own logos |

It reads `entries/`, `entities/`, `runs/`, `retros/` (cost), `state/`,
`sources/`, `attack/`, `config/`, `threat-model/`, `docs/`, `prompts/`,
`README.md` and `CNAME`.

| Page | Shows |
|---|---|
| `/` | The live brief: what is new or changed in the window, by priority. |
| `/daily/`, `/daily/<date>/` | One settled page per completed UTC day, with the notes of that day's runs |
| `/changes/` | Every visible changelog record, newest first |
| `/entries/<date>/<slug>/` | One finding. Its Markdown source is at `index.md` beside it |
| `/entities/`, `/entities/<key>/` | Everything known about one actor, product, CVE and so on. A CVE page shows what was decided, also for a CVE that was only a lead or a drop. A merged name leads to the one that took it in, a name without a finding has its line on `/entities/`, and a CVE that findings only name has its row on `/vulnerabilities/` |
| `/vulnerabilities/` | Every CVE with its status, what was decided in the last days first, the rules and the product groups, and an instance's computed advisories. |
| `/threat-model/` | The organization's questions, events, scenarios and the ranked landscape |
| `/hunt/` | Detection and triage lines of the last 30 days |
| `/attack/`, `/graph/` | ATT&CK techniques seen in the last 30 days or in all findings, and the graph of relations |
| `/sources/`, `/tags/`, `/regions/`, `/sectors/`, `/trends/` | Catalogue and indexes |
| `/ops/` | Telemetry, cost and source health |
| `/runs/<run-id>/` | One page per run: what it published, what it left out and why, its numbers and checks |
| `/feeds/`, `/stix/*.json`, `/misp/`, `/data/*.json`, `/llms.txt` | Everything a machine reads. `/feeds/` lists all of it |
| `/about/` | README, documentation and prompts |
| `/404.html` | The page of an address that is gone. The site has no redirect |

How each surface is derived: [pipeline.md](pipeline.md#rendering-the-brief-is-a-query).
Internals and tests: [`site/README.md`](../site/README.md).

## One intel run, step by step

| Phase | What happens | Main tools | Leaves |
|---|---|---|---|
| 0 Preflight | Run id and window, coverage index, state on one page, KEV additions, vulnerability stream (rows, leads, due findings), computed advisories, sweep plan | `build_prior_coverage`, `coverage_lookup`, `run_summary`, `kev_window_diff`, `vuln stream`, `vuln advisories`, `threat_model sweep`, `plan_sweep` | `work/<run-id>/`, the record's skeleton |
| 1 Research | Four agents read in parallel, a fifth when documents were dropped, a sixth and seventh when a rule made an advisory about the organization's own products, an eighth for the rows of the vulnerability stream (a ninth when there are many) | `claim`, `fetch_source`, `findings_close`, `wait_agents` | `findings.S1.yaml` to `findings.S4.yaml` |
| 2 Triage | Check URLs, sources and CVEs. New entry, update or drop. Relevance and priority. Due findings and advisories of a rule are not triaged | `findings_digest`, `coverage_lookup`, `vuln stream-drop`, `check_run --drops` | `triage.json`, each drop with its reason |
| 3 Deep dive | Choose the rare item that earns the long form | | |
| 4 Compose | One file per new finding, one changelog record per development, matches with the threat model. Due findings, which a rule admitted, are composed here, and the agent sets their priority | `entry_record`, `threat_model`, `run_record` | `entries/`, `runs/`, `threat-model/` |
| 5 State | Entities, products, CVE index, sources, rows and stream, source health | `sync_products`, `state_edit`, `vuln stream-close`, `source_health` | `entities/`, `state/`, `sources/` |
| 5.5 Gate | Exit 0 or fix | `check_run` | `gate.log` |
| 5.7 Verify | Cold readers answer for every claim until two passes in a row are clean, at most eight | `claim_ledger`, `verify_close`, `run_record verification` | Verifier reports, fixes |
| 6 Publish | Retrospective, gate and site build again, commit, merge `main`, push the branch | `publish_run close` and `push`, `retro` | `retros/`, one commit |
| 7 Confirm | Wait until the record is on `main` and the run is on the site. Notify the operator of a new critical finding, once a channel is in use | `publish_run live` and `notified` | `publish_status` in the record, with a channel also `publish_notifications` |

No phase is skipped. The run record is written even when everything else
fails. Terms, limits and exceptions stand in `prompts/cti-run.md`.

The **quality audit** uses the same machinery backwards: it re-verifies the
entries of its window against their sources, searches the window again as if
for the first time, reviews the platform and the retrospectives, repairs
entries through their changelogs, and writes a report under `docs/audits/`.
What it covers: [routines.md](routines.md).

## Adding a component

1. **Site only.** Edit `site/`. The runs are not touched.
2. **A new entry field.** `docs/pipeline.md` first, then
   `site/content_model.py` and `tools/check_run.py`, then Phase 4 of the
   prompt, then the site. A new field is optional with a default, so that old
   entries stay valid.
3. **A new source category.** The records in `sources/sources.json`,
   `domain_of()` in `tools/plan_sweep.py` and the domain table in Phase 1.
   An unknown category falls to S3.
4. **A new tool.** A docstring that says what it reads and writes, a suite
   `tools/test_<name>.py`, and one row in [Tools](#tools).
5. **A new routine.** A prompt that builds on `cti-run.md` and holds only the
   differences, a new `kind` in `docs/pipeline.md` and
   `site/content_model.py`, an entry in `docs/routines.md`.
6. **A new top-level path.** One line in `config/fork-manifest.yaml` and one
   row in [Every directory](#every-directory).

A change that creates or reverses a decision writes a record
(`python3 tools/adr.py new "<title>"`). An edit of a prompt or an agent
definition raises the version and gets a CHANGELOG entry in the same commit
(`.claude/rules/prompt-editing.md`).
