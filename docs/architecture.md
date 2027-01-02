# Architecture

How everything runs together, and for every file who writes it and who reads
it. This page describes today's state. How it got there stands in
[`prompts/CHANGELOG.md`](../prompts/CHANGELOG.md), and why in the
[decision records](adr/README.md). For a short overview read the
[README](../README.md) first.

| You want to know | Section |
|---|---|
| What the parts are | [One picture](#one-picture) |
| What happens from the timer to the published page | [One intel run, step by step](#one-intel-run-step-by-step) |
| What a run leaves on disk, and who uses it | [The files of one run](#the-files-of-one-run) |
| How published work is checked again | [The quality audit](#the-quality-audit) |
| How new CVEs get in | [The vulnerability stream](#the-vulnerability-stream) |
| How a commit becomes a web page | [The publish chain](#the-publish-chain), [The site](#the-site) |
| Who writes and reads a file | [Every directory](#every-directory), [State](#state-one-writer-per-file), [Tools](#tools) |
| What an organization's own copy changes | [An instance](#an-instance) |
| Where to change something | [Adding a component](#adding-a-component) |

Other documents hold the detail: [pipeline.md](pipeline.md) every field, rule
and gate check, [operating.md](operating.md) the setup and the repairs,
[security.md](security.md) who can publish and which risks are open. The whole
list is the [index](README.md). If this page and `pipeline.md` disagree on a
field or a rule, `pipeline.md` wins.

A **fire** is one run of a routine. The **main agent** is the session that the
routine starts. A **sub-agent** is a helper with a context of its own.

## One picture

```
  Claude Code routines (cloud)              the operator (branch, web editor)
   intel run      prompts/cti-run.md         config/  threat-model/  intel/
   quality audit  prompts/quality-audit.md        │
        │ clone main, work, push claude/**        │
        ▼                                         ▼
  ┌──────────────────────────── repository ───────────────────────────┐
  │ content    entries/  entities/  runs/  retros/  threat-model/     │
  │ state      state/  sources/  attack/  work/<run-id>/              │
  │ machinery  prompts/  .claude/  tools/  config/  site/  docs/      │
  └───────────────────────────────────────────────────────────────────┘
        │ push of claude/**                       ▲
        ▼                                         │ rows, leads, due findings
  auto-merge-claude.yml ──▶ main ◀────────── cve-watch.yml (no agent)
   merges, resolves state    │                    │ starts
   files record by record    ▼                    ▼
                        deploy-site.yml: site/build.py ──▶ gh-pages
                                                  │
                                                  ▼
                               the site: pages, feeds, JSON, STIX, MISP
```

Two routines write content. The CVE watch writes computed rows and queues, never
an entry. The site only reads and never writes back. The fire watch, a workflow
of its own, only checks that runs still arrive.

## One intel run, step by step

**What starts it.** A schedule in the routine's settings on claude.ai, outside
this repository. The routine clones the repository into a fresh container and
gives the main agent one line: `Read prompts/cti-run.md and execute it.` Nothing
in the repository stores a cadence. The window of a run comes from the gap since
the last intel run that swept (`tools/cadence.py`): at least 24 hours, else the
gap plus 2 hours.

**Before the first step** the harness loads `AGENTS.md` (Claude Code through the generated `CLAUDE.md`, which imports it) and the memory index `memory/MEMORY.md`, and
runs two hooks: `setup-memory.sh` links Claude Code's memory folder to `memory/`,
`setup-deps.sh` installs the pinned Python packages.

| Phase | What happens | Agents | Main tools | Leaves |
|---|---|---|---|---|
| 0 Preflight | Checks the clock against the network, merges `main`, switches to a `claude/` branch. Then: index of what is covered, state on one page, KEV additions, vulnerability stream (rows, leads, due findings), computed advisories, new documents under `intel/`, sweep plan | Main | `build_prior_coverage`, `coverage_lookup brief`, `run_summary`, `kev_window_diff`, `vuln stream`, `vuln advisories`, `threat_model sweep`, `plan_sweep` | The first files in `work/<run-id>/` |
| 1 Research | The record's skeleton is written first, so that a crash leaves one. Then all research agents read in parallel | S1 to S4, and S5 to S9 when there is work for them | `run_record init`, `claim`, `fetch_source`, `findings_close`, `wait_agents` | `findings.<name>.yaml` for each agent |
| 2 Triage | Checks URLs, sources and CVEs. Decides: new entry, record on an existing entry, or drop with a reason. Sets the priority. Due findings and advisories by a rule are not triaged | Main | `findings_digest`, `coverage_lookup check`, `vuln stream-drop`, `check_run --drops` | `triage.json` |
| 3 Deep dive | Chooses the rare item that earns the long form | Main | | |
| 4 Compose | One file for each new finding, one changelog record for each development, matches with the threat model, notes of the run | Main, with DR agents to read a large set | `entry_record`, `threat_model`, `run_record` | `entries/`, `runs/`, `threat-model/` |
| 5 State | Names, products, CVE index, sources, rows and stream, source health | Main | `sync_products`, `state_edit`, `vuln stream-close`, `source_health` | `entities/`, `state/`, `sources/` |
| 5.5 Gate | Exit 0, or fix and repeat | Main | `check_run` | `gate.log` |
| 5.7 Verify | Cold readers compare each claim in their scope with the cited page. The main agent fixes, the gate runs again, new readers check | `cti-verification`, fresh for each pass | `claim_ledger`, `verify_close`, `run_record verification` | Verifier reports, the fixes |
| 6 Publish | Closes the record, writes the retrospective, runs the gate and builds the site, commits, merges `main`, pushes the branch | Main | `publish_run close` and `push`, `retro` | `retros/`, one commit |
| 7 Confirm | Waits until the record is on `main` and the run is on the site. With a notification channel it also names what the operator must hear | Main | `publish_run live` and `notified` | `publish_status` in the record |

**The research agents.** All are the same definition, `cti-research`, with another
brief:

| Name | Reads | Runs |
|---|---|---|
| S1 | Active threats, CERT and vendor advisories, KEV, and the organization's products | Every run |
| S2 | Home region and sector, regional press, the policy watch | Every run |
| S3 | Research blogs and investigative reports | Every run |
| S4 | Incidents, breach notices, outages, and the organization's suppliers | Every run |
| S5 | Documents under `intel/`, and the intel providers of the profile | When there are new ones, and in every fire while the profile names a provider for `research` |
| S6, S7 | Vendor pages for advisories about the organization's own products, up to five each | When a rule asks for one |
| S8, S9 | Due findings and leads of the vulnerability stream | When there are rows. S9 above 20 |

**The gates between a page on the web and a page on the site**

1. **Research.** `findings_close.py` checks each quote against the cached page.
2. **Triage.** The relevance gate (PD-11 of the prompt), two independent sources
   or one of the two exceptions, no second entry for a covered finding. `check_run.py --drops`
   questions a weak reason for a drop.
3. **The mechanical gate.** `check_run.py` checks form, vocabulary, names,
   duplicates, quotes, links, indicators of compromise, the changelog, the run
   record and every test suite. It must exit 0.
4. **The verifier.** It ends with two clean passes in a row, or with one or two
   small findings that were fixed and read again. After eight passes the run
   publishes, and the record names what is left.
5. **The push.** `publish_run.py push` runs the gate again, builds the whole site
   and compares the commit with the keys in the environment.
6. **The site build** on GitHub stops on invalid content or on active markup in a
   page. The last good site then stays online.

**Every run ends.** The work lists are finite, an agent gets one continuation, the
verifier has a cap of eight, and an agent without a sign of life for 60 minutes is
not waited for. The run record is written even when everything else fails. Terms,
limits and exceptions stand in [`prompts/cti-run.md`](../prompts/cti-run.md).

## The files of one run

Everything stands in `work/<run-id>/` and is committed with the run, except the raw
pages. Later runs and the audit read some of it. A folder leaves after 14 days
([what stays](pipeline.md#what-work-keeps)).

| File | Holds | Written by | Read by |
|---|---|---|---|
| `run_id`, `main.started_at`, `base.sha` | The run's name, clock and starting commit | Main agent, Phase 0 | `run_record.py`, gate, claim ledger |
| `prior_coverage.json`, `prior_coverage_keys.json` | Index of the entries of the last 14 days | `build_prior_coverage.py` | `coverage_lookup.py`, and through it the planner |
| `prior_coverage_brief.md`, `.research.md` | The same, one line an entry | `coverage_lookup.py brief` | Main agent, research agents |
| `state-brief.md`, `state-summary.json` | The state on one page | `run_summary.py` | Main agent |
| `kev-window.txt` | KEV additions and their coverage | `kev_window_diff.py` | Main agent, `vuln.py stream`, run record |
| `cve-stream.json`, `slice.S8.md` | Due findings, leads, state of the six sources | `vuln.py stream` | S8, triage, gate, `vuln.py stream-close` |
| `advisories.json` | Advisories a rule asks for. Only with products in the profile | `vuln.py advisories` | S6, S7, gate |
| `probe.json`, `slice.S1.md` to `slice.S4.md` | What each feed had, and the work list of each domain | `plan_sweep.py` | Research agents, `findings_close.py`, later planners |
| `threat-model.md` | The threat model for this run | `threat_model.py` | Main agent |
| `advisory-watch.json`, `revisions.json` | Snapshots of watched pages, and what changed | `revision_watch.py` | Planner, retrospective, audit |
| `spawn.<name>.md` | The brief of each sub-agent | Main agent, `claim_ledger.py` for verifiers | That sub-agent, audit |
| `claimed.tsv` | Which agent works on which story | `claim.py` | Research agents, `findings_digest.py` |
| `quote-bodies/`, `bodies/` | The pages as read. Not in git | `fetch_source.py --run` | Gate, verifiers |
| `bodies.tsv`, `url-liveness.tsv` | Address, size and hash of each page, and which addresses answered | `publish_run.py close`, research agents | Gate, audit |
| `findings.<name>.yaml` | What an agent found, with quotes and a row for each source | Research agents | `findings_digest.py`, `state_edit.py ledger` |
| `triage.json` | Each decision, each drop with its reason | Main agent | Gate, audit |
| `claims.iter<N>.yaml`, `scope.iter<N>*.yaml` | The claims, and which ones a pass answers | `claim_ledger.py` | Verifiers |
| `verification.iter<N>*` | Verdicts, findings and report of a pass | `cti-verification`, `verify_close.py` | `run_record.py verification`, audit |
| `remediation.iter<N>.txt` | What was done about each finding | Main agent | Next pass, audit |
| `gate.log` | Every full gate before the commit | `check_run.py` | Audit |
| `facts.json`, `usage.json` | Generated counts, measured tokens | `run_record.py`, `session_usage.py` | Run record, retrospective |

## The quality audit

A second routine reads `prompts/quality-audit.md`, usually once a week. It uses the
same tools, gate, verifier and publish chain. What differs:

1. **It claims its place.** A file `audit.claim` on `main` keeps a second audit
   from starting beside it. Two full audits stand at least 72 hours apart.
2. **It reads what was published.** Verifiers answer for each claim of the window's
   entries again (`claim_ledger.py --truth`), except claims that independent
   passes settled on an unchanged page.
3. **It searches the window again.** Three research agents, G1 to G3, work as if for
   the first time. What they find is compared with the store.
4. **It reviews the platform**: cost, sources, warnings, the threat model, scope
   rules, the vulnerability stream, readers' issues, the suggestions of the
   retrospectives, and every change that runs made to tools, prompts and site.
   Tools: [Audit and review](#tools).
5. **It repairs.** Entries through their changelogs, tools and prompts with a
   version bump. What only the operator may decide becomes a recommendation.
6. **It cleans up.** `prune_work.py` removes old folders of `work/`, after it saved
   what later runs need.

It leaves a report under `docs/audits/`, a run record with `kind: audit`, a
retrospective and the decisions under `retros/dispositions/`. Its prompt and
limits: [routines.md](routines.md#1b-quality-audit-you-choose-the-cadence-weekly-is-typical).

## The vulnerability stream

It works beside the research. No agent takes part until a rule asks for one.

1. **Read.** Six public sources: the CVE list, CISA KEV, EPSS, ENISA's EUVD,
   Microsoft's update guide and GitHub's advisories. Each run reads at its start
   (`vuln.py stream`), and `cve-watch.yml` reads three times a day in between
   (`vuln.py watch`). Only the watch reaches GitHub's advisories.
2. **Keep a row** for each new or changed CVE in `state/cves/`, and beside it a line in `state/cve_facts/` with what a matcher needs: every score, the KEV listing, the products with their CPE names and version ranges.
3. **Ask the rules** of `config/vulnerability-rules.yaml`. Each flaw is a **due
   finding** (gets an entry without triage), a **lead** (an agent judges it), or
   a row and nothing more.
4. **The fast path.** A due finding stands on `/vulnerabilities/` from the read
   on that found it. The next run publishes a first entry, and later runs add
   what comes up.
5. **Remember.** `state/cve_history.jsonl` keeps what was decided about a CVE. A
   dropped one comes back as a lead when a new fact arrives.
6. **Your own products.** With products in the profile, the layer also computes
   which CVEs concern the installed versions (`state/vuln/`). Shipped empty.

The rows are computed and not reviewed, and they are marked so. All of it:
[vulnerability-layer.md](vulnerability-layer.md), the rules:
[vulnerability-rules.md](vulnerability-rules.md).

## The publish chain

1. **Branch.** `publish_run.py push` commits the run on its `claude/**` branch,
   merges `origin/main` into it and pushes. No session pushes to `main`.
2. **Merge.** The push starts `auto-merge-claude.yml`. It fast-forwards `main`
   when it can and merges otherwise. Conflicts in the shared state files go to
   `tools/merge_state.py`, which keeps the records of both sides. Any other
   conflict stops the job with an error. Then it deletes the branch.
3. **Deploy.** The end of the merge workflow starts `deploy-site.yml`, because a
   push made with a workflow's token starts no other workflow. It builds the
   current `main` and pushes `site/_site/` to `gh-pages` as a single commit.
4. **Serve.** GitHub Pages shows `gh-pages` under the domain of `CNAME`.
5. **Confirm.** `publish_run.py live` waits for the record on `main`, then for the
   run id in `data/briefbook.json` on the site. It writes `ok`, `main-only` or
   `pending` into the record and pushes that change the same way.

The merge checks nothing. The gate runs in the session, before the push. What that
means for safety: [security.md](security.md#who-can-publish).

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
| `intel/<date>/provider-<id>-<ref>.md` | What an entry cites from the answer of an intel provider (`intel_providers` of the profile, asked over MCP), known by the `run` key of its front matter and not by its name. Absent while the profile names none | The main agent of a fire, from `work/<run-id>/providers/` | Verifier, gate |
| `state/` | Shared state files, see [below](#state-one-writer-per-file) | See below | See below |
| `sources/sources.json` | The source list, about 390 records. Each record is also its reading recipe | `tools/state_edit.py` | Sweep planner, `source_health.py`, `/sources/` |
| `attack/enterprise-attack.json` | The pinned MITRE ATT&CK release | `tools/attack_data.py --update` only | Gate, site, `attack_data.py --lookup` |
| `work/<run-id>/` | Working files of one fire, committed with it: briefs, findings, claim lists, verifier reports, gate log. Raw page bodies stay out of git. The audit removes a folder after 14 days, see [pipeline.md](pipeline.md#what-work-keeps) | The fire, its sub-agents and the tools | Audit, reviews, later fires |
| `work/<name>/` | Working files of reviews and one-time programs. They leave 14 days after their last commit | Interactive sessions | People |
| `config/` | The organization, the branding, product names, the fork manifest, see [below](#config-what-a-deployment-sets) | Operator, platform sessions | Tools, prompts (composed), site |
| `prompts/` | What the routines load, see [below](#prompts-and-agents) | Platform sessions, routines under the versioning rule | Both routines, `/about/` |
| `.claude/` | Agents, hooks, rules, settings, see [below](#claude-code-setup) | Platform sessions | Claude Code |
| `memory/` | What sessions learned and what the operator ordered, one topic per note, for both harnesses. `MEMORY.md` is the generated index every main session loads. `operator/` holds the orders and facts of this deployment. Memory that does not reach `main` is lost ([0091](adr/0091-project-memory-is-one-structured-folder-for-every-harness.md)) | Every session, through `tools/memory.py` | Both harnesses |
| `AGENTS.md` | The rules every main session starts with, under either harness. Sub-agents do not load it. `CLAUDE.md` is generated: it imports this file and adds the Claude Code sheet | Platform sessions | Both harnesses |
| `agents/` | The two sub-agent definitions, written for both harnesses. Each harness reads a generated copy | Platform sessions, `compose_prompts.py` (the ORG-PROFILE blocks) | `tools/harness_files.py` |
| `config/harnesses.yaml` | What differs between the harnesses: the tool behind each capability word, sub-agent frontmatter, model roles, one text per topic, and the names the gate refuses in a prompt | Platform sessions | `tools/harness_files.py` |
| `.opencode/`, `opencode.jsonc` | What OpenCode needs for a fire on the operator's own hardware: the two sub-agent definitions (generated copies), the platform part of its configuration (generated), its harness sheet (generated) and a plugin. Claude Code reads none of it, see [local-runner.md](local-runner.md) | `tools/harness_files.py`, platform sessions | OpenCode, gate (drift check) |
| `tools/` | The command line tools and their tests, see [below](#tools) | Platform sessions | Both routines, workflows, operator |
| `site/` | The static site generator, see [below](#the-site) | Platform sessions | `deploy-site.yml`, gate |
| `docs/` | Documentation ([index](README.md)), decision records, audit reports, measurements | Platform sessions, the audit (`docs/audits/`) | People, `/about/` (without the audit reports). The routines read `pipeline.md`, the audit also earlier reports |
| `.github/workflows/` | Five workflows, see [below](#workflows) | The operator alone | GitHub Actions |
| `.github/ISSUE_TEMPLATE/` | The forms for reader feedback | Platform sessions | GitHub, linked from each finding page and the footer |
| `README.md`, `SECURITY.md`, `LICENSE` | Front page, how to report a security problem, licence | Platform sessions, operator | People on GitHub. `/about/` links the README, it does not show it |
| `CNAME` | The custom domain | Operator | Site build, GitHub Pages |
| `.gitignore` | What never enters git: the built site, raw pages, caches, secrets | Platform sessions | Git |

A new top-level path needs a line in `config/fork-manifest.yaml`, or the gate
fails.

## State: one writer per file

| File | Holds | Written by | Read by |
|---|---|---|---|
| `state/cves_seen.json` | Every CVE id the platform met, with first and last date | `state_edit.py cve` in Phase 5 | `coverage_lookup.py`, gate, search |
| `state/cves/` | One row of public facts for every CVE, in files by day of publication. Computed, not reviewed | `vuln.py stream-close` in Phase 5, `vuln.py watch` | The stream, `vuln.py status`, `/vulnerabilities/` |
| `state/cve_facts/` | One line for each CVE whose row is new since the store began, in files with the names of the row files: every score, the KEV listing, the products with CPE names and version ranges. Computed, not reviewed. A row without a line says nothing | `vuln.py stream-close` in Phase 5, `vuln.py watch` | `vuln.py status`, a project that matches an inventory |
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

### The source list maintains itself

Runs change `sources/sources.json` without a person. Each change stands in the
diff and in `sources_changed[]` of the run record.

- **New.** A strong publisher that an agent meets is added as `candidate`, about
  one a run.
- **Promoted.** A candidate cited by published entries on three different days
  becomes `active` (`publish_run.py close`).
- **Demoted.** Three quiet periods with a failed probe, or five days in a row with
  a 404, lower the reliability by one letter. A source that blocks the reader
  (403, 429, 5xx) is never demoted, it gets another recipe.
- **Never deleted.** A demoted source returns when it is found again and
  contributes to an entry.
- **Tiers.** `essential` sources are read by every run, `standard` ones in rotation.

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

Two sub-agents do the reading, both defined under `agents/`, from which `tools/harness_files.py` writes the copy each harness reads (`.claude/agents/`, `.opencode/agents/`):

| Agent | Job | May write |
|---|---|---|
| [`cti-research`](../agents/cti-research.md) | The four research domains S1 to S4 of an intel run, the closed-source intake S5 when documents were dropped, computed advisories as S6 and S7, the vulnerability stream as S8 and S9, deep reads (DR), and the coverage re-sweeps G1 to G3 of an audit | `work/<run-id>/` only |
| [`cti-verification`](../agents/cti-verification.md) | The cold reader. Compares every claim in its scope with the cited page, and reports. The audit's truth passes use it too | Its own verdict files, through `Bash` and `tools/verify_close.py` |

Neither touches entries, state or git. The main agent makes every edit.

## Claude Code setup

| Path | What it does |
|---|---|
| `.claude/settings.json` | Starts the hooks, turns on repository memory, sets the compaction window and the effort, denies tools the routines never use |
| `.claude/hooks/setup-memory.sh` | At session start: links Claude Code's memory folder to `memory/`, so that what a session learns is committed |
| `.claude/hooks/setup-deps.sh` | At session start: installs the pinned packages of `tools/requirements.txt` (page text extraction, YAML) |
| `.claude/hooks/precompact.sh` | Before a compaction: tells the summary what to keep and that the prompt section must be read again |
| `.claude/rules/prompt-editing.md` | The versioning rule. Loads when a session opens a file under `prompts/` or `agents/`, or `config/harnesses.yaml` |
| `.claude/rules/decision-records.md` | When to read or write a decision record. Loads with `prompts/`, `tools/`, `config/`, `site/` and `docs/` |

An instance puts its own session rules into `.claude/rules/instance-<topic>.md`.

## Config: what a deployment sets

| File | Holds | Reaches |
|---|---|---|
| [`org-profile.yaml`](../config/org-profile.yaml) | Who the platform serves, attack surface, scope exclusions, triage and rating schemes, trusted national CERTs, policy watch, local press, how detection is written, intel providers, settings of the computed layer, publishing | The prompts and agents through `tools/compose_prompts.py` (the blocks, and the `tools:` line of the agent definitions for an intel provider), the tools and the site directly |
| [`branding.yaml`](../config/branding.yaml) | Name, colours, logos, feed slices, trend groups, analytics | The site, through `site/branding_config.py` |
| [`product-names.yaml`](../config/product-names.yaml) | How CVE records spell a product, one id per product and vendor, and which version rules were tested | The computed layer |
| [`well-known-products.yaml`](../config/well-known-products.yaml) | Named groups of products in wide use, for a rule to ask for. Not the attack surface of anyone, and no word on what happens with a flaw | The rules, `/vulnerabilities/` |
| [`vulnerability-rules.yaml`](../config/vulnerability-rules.yaml) | Every rule that makes an entry without triage, a lead or nothing of a flaw, and the bounds of a fire ([guide](vulnerability-rules.md)) | `tools/vuln.py`, the gate, `/vulnerabilities/` |
| [`fork-manifest.yaml`](../config/fork-manifest.yaml) | Which paths belong to the platform and which to an instance | `tools/fork_sync.py`, `tools/upstream_review.py`, gate |

`python3 tools/compose_prompts.py --write` renders the profile into
`ORG-PROFILE` blocks inside four files:

| File | Blocks |
|---|---|
| `prompts/cti-run.md` | Mission and audience, profile and attack surface, `org-policy-watch` |
| `prompts/verification.md` | `org-certs`, the national CERTs trusted as a single source |
| `agents/cti-research.md` | Mission and audience, attack surface, `org-certs`, `org-policy-watch` |
| `agents/cti-verification.md` | Organization context |

The same command then runs `tools/harness_files.py`, which writes what each
harness reads: `CLAUDE.md`, the two definitions under `.claude/agents/` and
`.opencode/agents/` (the same body under each harness's own header), the
OpenCode sheet and `opencode.jsonc`. The gate fails when a copy differs from
its source.

Nobody edits a block or a copy by hand. The rules around the blocks name no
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
| `vuln.py` | The one command: rows, leads and due findings for a fire (`stream`, `due`, `stream-drop`, `stream-close`), the same between fires (`watch`), one CVE (`status`, `history`), the rules and what they would raise (`rules`, `replay`), CVEs that concern the configured products (`update`, `show`, `explain`), advisories to write (`advisories`), ids and standard names (`name`) | Intel, audit, operator, `publish_run.py` | `state/cves/`, `state/cve_facts/`, `state/cve_stream.json`, `state/cve_history.jsonl`, `state/vuln/`, `work/` |
| `vuln_stream.py` | Reads the six sources, asks the rules about each changed row, carries out their actions, and tracks what became of leads and due findings | `vuln.py` | Through `vuln.py` |
| `vuln_rows.py` | The rows: their shape, their files, and the status of a CVE | `vuln.py`, `vuln_stream.py`, the site | `state/cves/` through `vuln.py` |
| `vuln_facts.py` | The facts of a CVE beside its row: the line, its files, what a read owes, the check | `vuln.py`, `vuln_stream.py` | `state/cve_facts/` through `vuln.py` |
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
| `merge_state.py` | Merges the shared state files record by record | `publish_run.py`, `auto-merge-claude.yml` | Conflicted files |
| `session_usage.py` | Measures the tokens and estimated cost of a fire from its transcripts | `publish_run.py` | `work/` |
| `retro.py` | Writes the retrospective's frame, checks it, lists open suggestions, records decisions | Intel, audit, `publish_run.py` | `retros/` |

**Audit and review**

| Tool | What it does | Called by | Writes |
|---|---|---|---|
| `window_review.py` | Facts and lists about the entries of a window: priorities, ratings, techniques | Audit | Nothing, or a file you name |
| `fire_review.py` | What the verifier loops of a window say about the platform, and the hours from a CVE record to its entry, read from the public CVE API | Audit | Nothing, or a file you name |
| `recall_check.py` | Which high-rated advisories of NCSC-NL and CERT-EU the store misses | Audit | Nothing |
| `fire_changes.py` | Which commits of fires touched tools, prompts, `.claude/`, the site, `config/`, workflows, `agents/`, `AGENTS.md` or a harness layer, which merges carry a change of their own, and their diffs. Reads git only | Audit | Nothing |
| `reader_issues.py` | The open GitHub issues of readers, each line marked as untrusted | Audit | Nothing |
| `legacy_review.py` | The audit's queue of high and critical entries no audit read claim by claim | Audit | `state/legacy_review.json` |
| `prune_work.py` | Folders under `work/` older than 14 days: lists them, saves what later fires need of them (`--save`), removes them (`--apply`) | Audit | `work/`, and with `--save` five files under `state/` |
| `work_state.py` | The five files under `state/` that remember more than `work/` keeps: their owners, format and completeness check | `prune_work.py`, their owners, `merge_state.py`, `state_edit.py` | Library |
| `source_health.py` | Reads every source through its own recipe and says whether it still delivers | Intel (Phase 5) | `state/source_health.json` |

**For people and platform sessions**

| Tool | What it does | Called by | Writes |
|---|---|---|---|
| `lookup.py` | One question to the store: CVE, product, actor, technique or words | Analyst, triage agent | Nothing |
| `compose_prompts.py` | Validates the profile and renders it into the prompts | Whoever edits the profile, `compose-profile.yml` | The composed files, and the generated files of each harness through `harness_files.py` |
| `harness_files.py` | Generates what each harness reads (`CLAUDE.md`, `.claude/agents/`, the OpenCode layer) from `config/harnesses.yaml`, `AGENTS.md` and `agents/`, checks it for drift and refuses a harness name in a prompt | `compose_prompts.py`, platform sessions | `.opencode/agents/`, `opencode.jsonc`, one line of `.opencode/plugins/ctipilot.ts` |
| `gitconf.py` | The one place that says which remote, main branch, branch prefix, commit identity and publish mode hold: `deployment` of the profile, the `CTIPILOT_*` variables win | Every tool that runs git | Library |
| `ci.py` | The pipeline steps as commands, the same on every host: `config`, `sync`, `prepare`, `merge`, `cve-watch`, `fire-watch`, `site`, `git` | Intel, audit (Phase 0), the launcher, a pipeline of any host | The main branch (`merge`, `cve-watch`), the site directory (`site`) |
| `fire.sh`, `fire.py` | The launcher of a fire on the operator's own hardware: checks the container, prepares the clone, starts Claude Code or OpenCode without a terminal, watches for a stall, and merges afterwards in publish mode `merge` | A timer or a pipeline job | Nothing itself. The session it starts writes the fire |
| `prompt_section.py` | Prints one section of a prompt, after a compaction | Intel, audit | Nothing |
| `adr.py` | Creates, indexes and checks decision records | Platform session | `docs/adr/` |
| `memory.py` | Writes the frame of a memory note, generates the index and checks the notes | Every session that writes a note, the gate | `memory/` |
| `fork_sync.py` | Makes a copy into an instance (`init`) and checks that every path has its class (`check`) | Operator of an instance, gate | The instance's files |
| `upstream_review.py` | Reads what upstream changed in the platform and keeps what the instance decided about each change. It only reads upstream | The audit of an instance | `state/upstream_review.json`, and a file `take` was asked for |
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
text. The whole ladder: `agents/cti-research.md` § Fetch ladder.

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
| [`auto-merge-claude.yml`](../.github/workflows/auto-merge-claude.yml) | A push to `claude/**`, or by hand with a branch name | Calls `tools/ci.py merge`: merges the branch, resolves state files with `merge_state.py`, deletes the branch, and merges again when another push to `main` won the race. Any other conflict fails the run | Yes, all agent work |
| [`deploy-site.yml`](../.github/workflows/deploy-site.yml) | A finished auto-merge, a direct push to `main` that touches a build input (content, state, sources, docs, prompts, README, `site/`, `config/`, `attack/`, `tools/`, `threat-model/`) or the workflow itself, a CVE watch that committed, or by hand | Builds the site and pushes it to `gh-pages` | No |
| [`fire-watch.yml`](../.github/workflows/fire-watch.yml) | Every six hours, or by hand | Fails when the newest intel fire on `main` is older than the threshold (36 hours), so GitHub mails the operator | No |
| [`cve-watch.yml`](../.github/workflows/cve-watch.yml) | 10:17, 16:17 and 22:17 UTC, or by hand | Calls `tools/ci.py cve-watch` (`tools/vuln.py watch`, commit and push), then starts the deploy when the command says `main_changed=true` | Yes, the files that `tools/vuln.py watch --paths` names |
| [`compose-profile.yml`](../.github/workflows/compose-profile.yml) | A push that touches the profile, `config/instance.yaml` (an instance names its upstream there), `config/harnesses.yaml`, the compose tool, a definition under `agents/`, `AGENTS.md` or a composed file | On an operator's branch it composes and commits, the generated files of both harnesses included. On `main` and `claude/**` it only checks and fails on drift | No |

`deploy-site.yml` follows `auto-merge-claude.yml`, and `cve-watch.yml` starts
it after a commit. The others are independent.

What the first four do is also a command of `tools/ci.py` (`merge`, `site`,
`fire-watch`, `cve-watch`), so the same steps run on another host or from a
timer: [local-runner.md](local-runner.md#another-host-or-ci). Each of the
four workflows clones, hands the command GitHub's values and calls it. The
merge rules exist once, in `tools/ci.py merge`, and `tools/test_ci.py` holds
the bash the workflow carried before and proves the same result.

## The site

`site/build.py` writes one static HTML page per URL into `site/_site/`, which
is not in git. It needs only Python's standard library, and it makes one request,
for the star count of the repository, which it can do without. Every page is
complete without JavaScript. There is one stylesheet, one set of components, one
strict page policy and no redirect ([0079](adr/0079-the-site-is-built-from-one-set-of-components-under-a-strict.md), [0080](adr/0080-an-address-that-left-the-site-answers-not-found-and-no-page.md),
[0081](adr/0081-the-site-keeps-no-list-of-the-reader-s-own-and-the-page-only.md)).

The build runs in this order: check the vendored script against its hash, read
and validate the store (invalid content stops it), join entries, names, CVEs and
sources, write pages and data files, then check itself. A dead link is a warning.
A redirect or active markup in a page is an error. The same input gives the same
bytes.

| File | Part |
|---|---|
| `site/build.py` | All pages, feeds and JSON files |
| `site/components.py` | Every part a page is made of, one function each |
| `site/icons.py` | The icon files |
| `site/content_model.py` | The one parser and validator for entries, registry and run records. The gate and the tools use it too, so writer and reader cannot drift |
| `site/reader_view.py` | Which update returns a finding to the feed, and what an entry page shows first |
| `site/threat_landscape.py` | Ranks the threat landscape from the entries, also for the tools |
| `site/cve_stream.py` | `/vulnerabilities/` and `data/vulns/` |
| `site/cve_history.py` | The status and the triage history of each CVE, `data/cve-history.json`. Reads `state/cve_history.jsonl`, in an instance also `state/vuln/cve_history.jsonl`, and derives what happened to an entry from the entry. Writes nothing back. Without the files the site builds and shows what the entries say |
| `site/stix_model.py`, `site/misp_model.py` | The STIX 2.1 bundles and the MISP feed |
| `site/branding_config.py` | Reads `config/branding.yaml` |
| `site/taxonomy.yaml`, `site/product_classes.yaml` | The allowed values for tags, regions, sectors and CVE fields, and the classes of technology |
| `site/build_stops.py` | What the build's self check looks for in a text: the patterns and one table of the checks, each with its name, whether it stops or warns, and the text it reads. The self check runs each through its row, and the gate reads the same module without the build |
| `site/text_guard.py` | What a load strips from a text and the scan for key-shaped strings. The build and the gate import both from here |
| `site/data_keys.json` | The keys each JSON endpoint promises. A test compares |
| `site/schemas/` | A JSON Schema for each file a tool reads to match an inventory (`data/entries.json`, `data/cves.json`, the index, a row part and a facts part of `data/vulns/`). The build publishes them under `data/schemas/`, and the tests hold every built file against its schema. The contract in words is [matching.md](matching.md) |
| `site/assets/css/site.css` | The one stylesheet |
| `site/assets/js/` | The page scripts: display settings, search, live page, vulnerabilities, matrix, graph, reader events |
| `site/assets/vendor/` | The analytics script with its licence and hash |
| `site/branding/` | An instance's own logos, fonts and CSS |
| `site/test_*.py`, `site/test_track.js` | The tests. `test_build.py` runs the others |
| `site/browser_check.js`, `site/page_audit.js` | Layout, filters and policy of a built site in a real browser. Run by hand before a change of the site ships |

It reads `entries/`, `entities/`, `runs/`, `retros/` (cost), `state/`,
`sources/`, `attack/`, `config/`, `threat-model/`, `docs/`, `prompts/` and
`CNAME`, and it uses a few modules of `tools/`: the threat model's records, the
CVE rows and rules, and the word bounds.

| Page | Shows |
|---|---|
| `/` | The live brief: what is new or changed in the window, by priority, with its tasks on a second tab |
| `/daily/`, `/daily/<date>/` | One settled page per completed UTC day, with a line for each run of that day |
| `/changes/` | Every visible changelog record, newest first |
| `/entries/<date>/<slug>/` | One finding. Its Markdown source is at `index.md` beside it |
| `/entities/`, `/entities/<key>/` | Everything known about one actor, product, CVE and so on. A CVE page shows what was decided, also for a CVE that was only a lead or a drop. A merged name leads to the one that took it in, a name without a finding has its line on `/entities/`, and a CVE that findings only name has its row on `/vulnerabilities/` |
| `/vulnerabilities/` | Every CVE with its status, what was decided in the last days first, the rules and the product groups, and an instance's computed advisories |
| `/threat-model/` | The organization's questions, events, scenarios and the ranked landscape |
| `/hunt/` | Detection and triage lines of the last 30 days |
| `/attack/`, `/graph/` | ATT&CK techniques seen in the last 30 days or in all findings, and the graph of relations |
| `/sources/`, `/sources/<id>/` | The source list, and what each source contributed |
| `/tags/` | Every theme, region and sector on one page. Each has a page of its own under `/tags/<tag>/`, `/regions/<region>/` or `/sectors/<sector>/` |
| `/trends/` | Findings per week and theme |
| `/ops/` | Telemetry, cost and source health |
| `/runs/<run-id>/` | One page per run: what it published, what it left out and why, its numbers and checks |
| `/feeds/`, `/stix/*.json`, `/misp/`, `/data/*.json`, `/llms.txt` | Everything a machine reads. `/feeds/` lists all of it |
| `/about/` | What the site is and how a finding is made, then the documents, the decision records, the measurements and the instructions of the agents, each on a page of its own |
| `/404.html` | The page of an address that is gone. The site has no redirect |

How each surface is derived: [pipeline.md](pipeline.md#rendering-the-brief-is-a-query).
Internals and tests: [`site/README.md`](../site/README.md).

## An instance

An organization's own copy has a `config/instance.yaml`. It differs in these
points:

- **Paths have a class.** `config/fork-manifest.yaml` calls each one `platform`
  (the review of upstream reads it), `instance` (one deployment's own, never
  read) or `shared` (both, and it says which part is the platform's).
- **It is a project of its own.** `tools/fork_sync.py init` empties a copy. After
  that nothing is merged with upstream. The instance's audit reads what upstream
  changed with `tools/upstream_review.py`, judges each change and builds what
  fits, with one record per change in `state/upstream_review.json`. The phase
  stands in the audit prompt only where `config/instance.yaml` names an
  `upstream_url`. Upstream's entries, state and threat model are never read, and
  nothing is sent back.
- **Publishing can differ.** `deployment` in `config/org-profile.yaml` says what a
  run waits for: the site, `main`, or nothing.
- **Own rules, tools, workflows and decisions** go to the places where upstream
  ships nothing.

The guide: [private-deployment.md](private-deployment.md). All options:
[customization.md](customization.md).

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
