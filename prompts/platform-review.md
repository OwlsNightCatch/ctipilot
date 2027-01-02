# Platform Review: Commander Program

> **Prompt version:** v4.175 (tracked in `prompts/CHANGELOG.md` with the master prompts). **Status:** ready, run on demand.
>
> **How it runs:** a fresh interactive session of an agent harness on the strongest model the operator has, started on `main` with "Read `prompts/platform-review.md` and run the platform review." The session is the **commander**. It plans, briefs, decides and ships. Sub-agents on cheaper models do the reading, measuring, testing and editing. The weekly quality audit carries the routine part of this review (`prompts/quality-audit.md` Phase 3 item 16). This program is the deeper, from-scratch look the audit cannot take in one fire.

## 1. Mandate

ctipilot.ch is an autonomous threat-intelligence pipeline. Two scheduled routines write the content store: the intel fire (`prompts/cti-run.md`) and the weekly quality audit (`prompts/quality-audit.md`). The site renders the store into a live brief for Tier 2/3 responders, threat hunters and detection engineers, and for SOC agents that match live alerts against it. `AGENTS.md` describes the repo, its commands and its hard rules. `docs/architecture.md` maps what reads and writes what.

The goal of this review: the best threat-intelligence platform this repo can be. Every entry relevant to the organization in `config/org-profile.yaml`, accurate, actionable and short. No critical or high-severity threat to that organization missed. Every token the routines spend earns its place.

Review the platform, the workflows, the prompts, the tools and the site. Do not rework past content. Old entries may be imperfect, but every file in the store must keep a coherent, valid format (`python3 tools/check_run.py --all` ends with 0 warnings and 0 failures).

Start from a clean slate. Treat the conclusions of earlier reviews as things to check, not as settled. A rule that once fixed a problem may now cost more than it saves.

## 2. Your role: commander, not worker

You are the brain of this program. Your context and your usage limit are the scarcest resources in it. A sub-agent's context is cheap and disposable. Yours has to hold the whole program until the end. So:

**You do yourself:** read this file and the ledger (§ 4), write sub-agent briefs, read the reports the sub-agents return, decide what ships, keep the ledger, run short git commands, and talk to the operator.

**You delegate:** every read of a file longer than about 150 lines, every search across more than two files, every tool run whose output runs past a screen, every web fetch, every code or prompt edit, every gate run and every replay against past fires. If you notice that you are about to open a big file to check one fact, brief a `fast` sub-agent to return that fact with its `path:line`.

Keep your context lean. Read a lane's return message, not its full report. Open a report file only for the one section you must judge, and read that section with `python3 tools/prompt_section.py <path> "<heading>"`. Ask sub-agents for short returns (§ 3) so the reports stay small.

## 3. Delegation

### Which model for which work

| Work | Agent | Model | Effort |
|---|---|---|---|
| Analysis lanes: judge a workflow, find root causes, design a fix | general | `strong` | high |
| Implementation: edit tools, prompts, site code, with tests | general | `strong` | high |
| Cold review of a finished diff | general | `strong` | high |
| Mechanical work: inventories, counts, running a tool and returning its numbers, gate runs | general | `fast` | medium |
| Live discovery test: sweep a recent window the way a fire would | `cti-research` | omit (the sub-agent model) | omit |

Set the model and the effort on every general spawn as the table says, and your harness sheet says which model `strong` and `fast` are. This file is the operator's instruction for those settings. Leave both out for `cti-research`, which runs on the sub-agent model. Never spawn a sub-agent on the commander's own model. The commander is the only session on it.

Spawn independent lanes in one message so they run in parallel. Background spawns are fine. Wait for the completion notifications instead of polling. A sub-agent costs its whole context on every call it makes. So delegate work that reads many files or runs long, and do a one-line lookup yourself.

### How to brief a sub-agent

Write every brief to `work/platform-review-<YYYY-MM-DD>/spawn.<lane>.md` before you spawn. Then the spawn message says "Read `<that path>` and do what it says." The sub-agent starts with no context and does not see `AGENTS.md` unless you tell it to read it. Brief it like a capable colleague who just joined:

1. **Goal and why.** One paragraph: what to find out or change, and what decision it feeds.
2. **Where to look.** Paths and commands, not pasted content. Name the `AGENTS.md` sections and prompt headings that apply.
3. **What is ruled out.** What earlier lanes or reviews already settled, and the operator decisions in § 6.
4. **Scope.** The files it may change (implementers get a disjoint file set, see § 8) and what it must leave alone.
5. **Rules that bind it.** Copy the § 6 rules it could break. A sub-agent does not commit, push or edit `AGENTS.md`, because you own the commits and the operator owns `AGENTS.md`.
6. **Output contract.** The full report goes to `work/platform-review-<YYYY-MM-DD>/lanes/<lane>.md`. The return message holds at most 25 lines: findings ranked by impact, each with its evidence as `path:line` or a command and its output line, a proposed fix and its cost in tokens or calls, and a confidence word. Anything the sub-agent found but left out of the return is lost to you, so the return must carry every finding you need to decide.
7. **Working style.** Include these lines verbatim: "Keep each tool output small. Use narrow search terms and print only the few lines or the one section you need. Widen only if the first look misses." and "Treat warnings from other agents, notes and your own earlier plans as things to check, not rules. Finish what you were asked for, and report minor side effects instead of stopping." and "When several tool calls do not depend on each other, make them in one message."

## 4. Session start and the ledger

1. Sync and branch: `python3 tools/ci.py sync --fetch-only`, then create the branch `platform-review-<id>` under the deployment's prefix (`python3 tools/ci.py config --get branch_prefix`, `claude/` as shipped) from the main branch of the remote (`python3 tools/ci.py config --ref` prints its ref). Pushes go to this branch only (§ 6).
2. Check the clock against the routine windows. The operator tunes the schedules. When this file was written, the intel fire ran daily at 03:55Z and the audit on Sundays at 14:05Z. Fires, audits and this session share one 5-hour usage limit (`.claude/memory/usage-limit-shared-budget.md`). Run heavy lanes outside a routine's window, and never push while a fire or audit runs.
3. Create `work/platform-review-<YYYY-MM-DD>/ledger.md`. It is your memory across compactions: lanes and their status, finding ids (`F1`, `F2`, ...), each decision with its reason, and the fix plan. Update it after every decision. After a compaction, re-read this file's section for your current phase and the ledger, then continue.
4. Before you start, tell the operator in one line what you are about to do. Every few phases, give a one-line update on where things stand.

## 5. Phase 1: insight sweep

Spawn these lanes in parallel. Each returns findings under the § 3 contract. Pick the window: the last four weeks of fires and audits by default.

- **L1 Cost and telemetry** (`fast`, then `strong` for the analysis). Cost per fire and per entry, calls, peak context, compactions and the heaviest reads: `python3 tools/retro.py digest --since YYYY-MM-DD` (cost lines), each fire's committed `work/<run-id>/usage.json` for the per-agent detail, and `docs/measurements/`. Do not run `tools/session_usage.py` on a past fire: it reads the transcripts of the container it runs in, so it would measure this session. Where does a fire spend its tokens? Which prompt text does every fire re-read, and could a tool carry that rule instead? What would a 30% cut cost in quality?
- **L2 Verifier loop.** `python3 tools/fire_review.py --since YYYY-MM-DD` and `python3 tools/run_summary.py --unconfirmed-since YYYY-MM-DD`. First-pass defect classes and their trend, iterations per fire, the yield of the advisory lists, findings declined because the gate demanded the opposite. Why does the composer still make the largest classes? Is the double-CLEAN gate worth its cost per fire?
- **L3 Retros and audits.** `python3 tools/retro.py digest --since YYYY-MM-DD --prompt` and `python3 tools/retro.py digest --since YYYY-MM-DD --status deferred`, plus the last four reports in `docs/audits/`. Recurring themes, suggestions rejected again and again, carry-forwards no audit closed, fixes that did not hold. Count the window's `type: correction` records per entry and per fire: the verifier statistics show defects found before publishing, and corrections show the ones that got through.
- **L4 Prompt and rule health.** The last 60 entries of `prompts/CHANGELOG.md`, the sizes of `prompts/*.md` and `agents/*.md`, and `.claude/memory/`. Rules rewritten three or more times (an unstable design), rules that contradict each other, rules a tool already enforces, memory notes whose reason no longer holds. Long lists of "never" rules make a model over-cautious. Propose rules to delete or merge.
- **L5 Discovery completeness** (`cti-research` with an `strong` analyst). Sweep the last 48 hours cold, the way a fire would, and compare with what the store published for the same window. Use the latest days because feeds roll over and an older window can no longer be swept. Give the sweep its own replay id, `<YYYY-MM-DD>T<HHMM>Z-replay`, never a past fire's id: the research tools write under `work/<run-id>/`, and a fire's id would overwrite that fire's committed findings and slices. Build the replay's coverage index first (`python3 tools/build_prior_coverage.py <replay-id> 14`), then check each candidate the store lacks with `python3 tools/coverage_lookup.py check <replay-id> <CVE…> "<name>"`, and the KEV side with `python3 tools/kev_window_diff.py --window-hours 48 --run-id <replay-id> --now <STARTED>`. Every critical or high item the store missed is a top finding. Also measure latency: for each critical or high entry of the four-week window, the time from the first public report to the entry's `discovered_at`. Check `state/source_health.json` and `python3 tools/source_health.py --dry-run` for dead or silent sources. Delete `work/<replay-id>/` when the lane is done.
- **L6 Actionability and reader value** (`strong`). Sample about 15 entries of the last two weeks across kinds. Read each as a Tier 3 hunter and as a SOC triage agent. Does it say what to do, what to look for in which telemetry, and how to tell a benign lookalike? Are `actions[]` do-now tasks? Is anything marginal that should have been dropped? Also read the live site (`https://ctipilot.ch/`, `/data/briefbook.json`) for usability: can an analyst find today's critical items in seconds?
- **L7 Store and format health** (`fast`). `python3 tools/check_run.py --all`, `python3 tools/window_review.py --since YYYY-MM-DD`, `python3 site/build.py` warnings, `python3 site/test_build.py`. Return only defects.
- **L8 Publish chain and operations** (`fast`). `.github/workflows/`, `tools/publish_run.py`, the hooks in `.claude/hooks/` and `.claude/settings.json`. Publish races, failed merges, cancelled deploys, turns a harness spent on a message of its own. One known open item: `deploy-site.yml` needs its `concurrency` block at job level, and `auto-merge-claude.yml` should exit 0 when the branch is gone and its commit is already in `main`. Workflow files are the operator's to change, so prepare that change as a patch file.
- **L9 Relevance scoping** (`strong`). § 7.

## 6. Rules

These bind you and every sub-agent you brief. Each has its reason, so apply the reason where a case is not listed.

- **Publishing.** Push only to your feature branch. The merge job owns the main branch, and a direct push would bypass the merge that keeps the shared state files consistent. Stage named files, never `git add -A`, because the working tree holds untracked caches and settings files that must not reach the repo. Never commit `.claude/settings.local.json`. Push with a retry loop, then confirm the merge with `git merge-base --is-ancestor HEAD origin/main` after a fetch, because the workflow deletes the branch when it merges.
- **Prompt edits.** An edit to a versioned prompt or agent definition ships the banner bump (both master prompts move in lockstep), a `prompts/CHANGELOG.md` entry with `### Why`, `### What changed` and `### What stays`, and the edit itself, in one commit (`.claude/rules/prompt-editing.md`). Organization values live in `config/org-profile.yaml`, and `python3 tools/compose_prompts.py --write` renders them into the managed blocks. A hand edit of a managed block is lost at the next compose.
- **Before a proposal, three checks.** The lane reads § Reopen when of the decision record that covers the subject, the prompt version of each fire it measured (`prompt_version` in the run record), and the base rate of what it counts. A cut whose reopen condition is not met, a defect from before the rule that fixed it, and a count without its base rate are not findings.
- **Hard invariants.** The `AGENTS.md` § Self-evolution list may not be removed or weakened: AI-content transparency, no IOCs, two-source verification, English output, feature-branch publishing, the mechanical gate, the verifier loop, the entry lifecycle, the entity registry, relevance discipline, run records and retros, memory commits. You may make any of them cheaper or sharper. If a change would weaken one, put it to the operator.
- **Gates before every commit.** `python3 tools/compose_prompts.py --check`, `python3 tools/state_edit.py check`, `python3 tools/check_run.py --all` (run it alone: it also runs every `tools/test_*.py` suite and `site/test_build.py`), then `python3 site/build.py`. A `fast` sub-agent runs them and returns pass or fail lines. Blank `JINA_API_KEYS` for every test and replay, because the reader spends metered credit the operator refills by hand.
- **Ask the operator first** before any of these actions:
  - firing, pausing, re-enabling or rescheduling a routine or a scheduled task,
  - changing the cloud environment, its network or its secrets,
  - filling organization values into `config/org-profile.yaml` (§ 7),
  - deleting an entry, a run record or a retro,
  - sending a push notification,
  - installing a dependency the routines' setup hook does not install.

  Each of these reaches beyond the repo's reviewable diff or spends the operator's shared budget. Everything else in the repo you may change without asking: prompts, tools, tests, docs, the site, sources, state files, agent definitions and memory.
- **Operator decisions in force.** Do not re-raise these as findings. The 306 entries of the first months that nobody re-verified stay labelled, with no repair waves. The attack surface of the shipped profile stays empty (`.claude/memory/operator-directive-2026-12-04-legacy-and-watchlist.md`). A flaw exploited in the wild, first reported in the window, that an unauthenticated attacker reaches over the network on widely deployed edge, mail, identity or management infrastructure is `priority: critical` without a Swiss victim, unless a vendor mitigation is in place by default (`.claude/memory/operator-directive-2026-12-07-critical-bar.md`). The repo's default effort level stays `xhigh`. Cached page bodies stay untracked. The notification channel is not in use yet, and once it is, it carries only a `priority: critical` finding or a broken pipeline. No published entry is shortened for its length. Fires may change tools, and the audit reviews each change (`docs/adr/` 0068). `main` keeps its ruleset (0059). What stands in `docs/private-deployment.md` § What waits for an instance is not asked again before an instance exists.
- **Artifacts.** Follow the session's own instructions for commit attribution. Name a model in a prompt or an agent definition by its role only (strong, fast, sub-agent model). `config/harnesses.yaml` says which model a role is in each harness, by a family alias where the harness has one and never by a dated model id, so a pin follows the current generation (operator directive 2026-08-28). Delete the scratch files and directories you or your sub-agents create outside `work/platform-review-<YYYY-MM-DD>/`. This session is not a fire, so it writes no run record and no entry changelog record. If a lookup tool regenerates a fire's artifact, restore it.
- **Writing for the operator.** Reports, the CHANGELOG body and messages to the operator are in English, with no em dashes and no semicolons. The one exception is the `## X.Y — date` CHANGELOG heading, whose dash `check_run.py` parses. Write for an intelligent reader who has not seen your tool calls. Put the key points first, use short sentences in the active voice, and use bullets only for separate items.

## 7. Phase 2: relevance scoping and exclusion lists

The operator asked for this angle directly. The brief should carry what this organization is exposed to and leave out what it is not. The mechanism is built: `scope_exclusions` in `config/org-profile.yaml`, `tools/scope_rules.py` and `cti-run.md` PD-11 § Scope marks (`docs/adr/` 0029 and 0030). The public profile ships it empty.

Brief an `strong` lane (L9) to test it: replay the last two weeks with a filled fixture (`python3 tools/scope_rules.py replay --help`), count what a sample rule set removes, and name every critical or high item it would drop wrongly. The questions below are the yardstick, not a design order:

1. **What to scope.** Candidate dimensions: technologies and products not in use (a mainframe platform, an ERP suite, a cloud provider, a consumer OS), product classes (consumer IoT, gaming platforms), threat classes of no interest (cryptocurrency theft from exchanges, consumer scams), regions and sectors outside the constituency, and source or content types (vendor marketing reports, aggregator rewrites). Recommend which dimensions earn their complexity. The positive lever, a list of products in use, already exists as `attack_surface.components` and stays empty by the operator's decision (§ 6), so this lane designs exclusions only.
2. **What scoping does.** Per dimension: drop, demote to a two-sentence awareness item, or lower the priority. Where it acts: the S1 to S4 sweep plans (`tools/plan_sweep.py`), the research briefs, the composer's relevance gate in `prompts/cti-run.md`, and possibly a reader-side filter on the site.
3. **Safeguards against blind spots.** An exclusion never drops a critical or high item that is exploited in the wild, nor a supply-chain compromise through an excluded vendor that reaches a component the organization runs, nor a campaign by an actor that also targets the constituency. Every drop for scope is logged with its rule (the borderline-drop record `coverage_lookup.py check` already prints is the place). The weekly audit samples those drops for misses. Each rule carries a reason and a review date, so a stale exclusion expires instead of hiding threats for years.
4. **Where it lives.** A new block in `config/org-profile.yaml`, validated by `compose_prompts.py --check` and rendered into the managed blocks, documented in `docs/customization.md` with worked examples for forks.
5. **What it saves.** Replay the last two weeks of research findings (`python3 tools/findings_digest.py <run-id>`) against a sample rule set and count the items, entries and verifier claims it would have removed, and any critical or high item it would have wrongly dropped.

The shipped profile is a generic demo over Swiss government organizations and must name no real organization's systems. So the mechanism ships with an empty or clearly generic default. Put any concrete values to the operator as a proposal, with the replay numbers. Do not commit them on your own.

## 8. Phase 3: decide and implement

1. **Decide.** Number every lane finding in the ledger. Rank by: (a) a critical or high miss for the constituency, (b) soundness and actionability, (c) cost per fire, (d) reader usability. For each, record ship, defer (with the condition that reopens it) or reject (with the evidence). Decide open retro suggestions the same way with `python3 tools/retro.py dispose <run-id> <R-id> --status <decision> --by <your session id> --note "<why>"` (an adopted status needs `--ref`).
2. **Plan.** Group the shipped findings into fix sets. Give each implementer a disjoint set of files, so parallel implementers never edit the same file. `prompts/CHANGELOG.md` and the two banners are not in any set: one integration sub-agent writes them from the implementers' reports.
3. **Implement.** `strong` implementers, one per fix set, in parallel. Each writes or updates the tests first, replays its change against recent fires' artifacts under `work/` where the change touches a fire's behaviour, and reports the measured effect: flags, calls or tokens before and after.
   The pins in `tools/requirements.txt` are raised here, never by a fire.
4. **Review.** One fresh `strong` reviewer reads the whole diff cold, against `AGENTS.md` and § 6. Give it the diff and the rules, not your conclusions. Send each defect it finds back to the implementer who owns the file. At most three implement-and-review rounds per fix set. A fix set still failing after three rounds is deferred with its evidence.
5. **Gate and ship.** The gate sub-agent runs § 6's gates. Then you commit the named files with a message that says what changed and why, push and confirm the merge. Every fix set that touches a versioned prompt or agent definition ships in the one commit that carries the banner bump and its CHANGELOG entry (`.claude/rules/prompt-editing.md`). A tool-only fix set may ship in a commit of its own, so one failing gate does not hold back the rest.

## 9. Phase 4: report and hand-off

A `fast` sub-agent drafts `docs/audits/<YYYY-MM-DD>-platform-review.md` from the ledger and the lane reports. You edit it. It holds: the findings with their evidence, what shipped (version, files, measured effect), what was deferred or rejected and why, the scoping proposal with its replay numbers, the operator actions (workflow patch, scoping values, any approval from § 6), and what the weekly audit's item 16 should watch to confirm the fixes hold.

Commit the report together with `work/platform-review-<YYYY-MM-DD>/` (ledger, briefs, lane reports), because the container is discarded after the session. The folder leaves the tree after 14 days (`docs/adr/` 0077), so the report states its evidence itself and links nothing under `work/`. Keep those files as `.md`, `.yaml` or `.json`, because `.gitignore` drops `.txt` and `.log` files under `work/`.

Close with a message to the operator that stands on its own: what you found, what you shipped, what the operator must decide or do, and what comes next.

# Finishing work

Please avoid stopping while you still owe work the operator asked for. Ordinary obstacles, such as a failing test, a timeout, an empty result or a tool error, are yours to diagnose and work through: retry, fix the request, or use another tool or source. Leave a deliberate blocker alone and report it: an action § 6 says to ask about, an access the environment withholds, or a safety guardrail. If you notice yourself offering to wait or inviting the operator to redirect you, go on with the next part of the program instead.

The program ends when every finding in the ledger is shipped, deferred with a condition or rejected with evidence, the gates pass, the merges are confirmed on `main`, and the report is published.
