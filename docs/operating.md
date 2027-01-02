# Operating

The operator's guide: set the platform up, change it, watch it, and fix it when something goes wrong.

| You want to | Go to |
|---|---|
| Apply what waits for you (workflow patches, keys) | [operator-patches.md](operator-patches.md) |
| Set up the platform once | [One-time setup](#one-time-setup) |
| Change the cadence of the runs | [Change the cadence](#change-the-cadence) |
| Change who the entries are for, what you run, what you want to know | [Customizing the organization profile](#customizing-the-organization-profile), [The threat model](#the-threat-model) |
| See which CVEs were read and what became of them, or change what gets an entry and what becomes a lead | [The vulnerability stream and the computed layer](#the-vulnerability-stream-and-the-computed-layer) |
| Ask the store a question | [Looking something up](#looking-something-up) |
| See whether the runs are healthy | [Operations dashboard](#operations-dashboard) |
| Read what readers report | [Reader feedback](#reader-feedback) |
| Fix a problem | [When something goes wrong](#when-something-goes-wrong) |
| Run your own copy | [private-deployment.md](private-deployment.md) |
| Run a fire on your own hardware, or the pipeline on another git host or CI | [local-runner.md](local-runner.md) |

What a run does step by step stands in the prompts, [`prompts/cti-run.md`](../prompts/cti-run.md) and [`prompts/quality-audit.md`](../prompts/quality-audit.md), and in short in [architecture.md](architecture.md#one-intel-run-step-by-step). The data model is [pipeline.md](pipeline.md).

---

## Publishing chain: feature branch only

Agent work reaches `main` only through [`.github/workflows/auto-merge-claude.yml`](../.github/workflows/auto-merge-claude.yml). The [CVE watch](#the-vulnerability-stream-and-the-computed-layer) is the one other scheduled writer: [`cve-watch.yml`](../.github/workflows/cve-watch.yml) commits its state files directly. Every Claude Code session in this repo (interactive or routine) operates on a `claude/<adjective>-<name>-<id>` feature branch.

```
routine fires (cloud, scheduled — intel run + quality audit, each on the operator's cadence)
   │
   ▼
feature branch  ─── git push ───▶  auto-merge-claude.yml
   (claude/<…>)                      │
                                     ▼ ff-merge to main (or a regular merge whose conflicts on
                                     │  the shared state files tools/merge_state.py resolves
                                     │  record by record; entry + run-record files are
                                     ▼  per-run unique paths and cannot conflict)
                                   main  ─── workflow_run ───▶  deploy-site.yml
                                                                   │
                                                                   ▼ runs site/build.py,
                                                                     force-pushes to gh-pages
                                                                   ▼
                                                                 https://ctipilot.ch/
```

The redundancy: the routine's local clone may be staleness-biased (network proxy mirrors github.com on a schedule, not per-pull), so the auto-merge workflow runs the same merge logic against the live `main` tip on a github-hosted runner. Two passes catch races the local routine missed.

**Nobody pushes to `main` directly.** This is a convention that every session follows. GitHub does not enforce it: the `main-protect` ruleset stops only the deletion of `main` and a force push, and it lets a normal push through. It stays a convention ([0059](adr/0059-the-ruleset-of-main-stops-deletion-and-force-pushes-the-rest.md)). Your own changes go through a pull request, or through a `claude/**` branch, which merges by itself.

**A change to a workflow file** takes neither path from a session. It waits as a patch for you: [operator-patches.md](operator-patches.md).

### The same steps on any host

Each of the four workflows stands for one command of `tools/ci.py`. The command reads `CTIPILOT_*` names and nothing of GitHub, so a job on another host, a cron line and the launcher of a local run call the same thing.

| Workflow | Command |
|---|---|
| `auto-merge-claude.yml` | `python3 tools/ci.py merge --sha "$SHA" -- "$BRANCH"` |
| `cve-watch.yml` | `python3 tools/ci.py cve-watch` |
| `fire-watch.yml` | `python3 tools/ci.py fire-watch` |
| `deploy-site.yml`, its build step | `python3 tools/ci.py site` |

`python3 tools/ci.py config` prints the remotes, the main branch and the branch prefix in force and where each came from: `deployment` in `config/org-profile.yaml`, and the environment wins. With every key empty that is `origin`, `main` and `claude/`, as before. The shipped workflows call the same commands: `tools/ci.py merge`, `cve-watch`, `fire-watch` and `site`.

**Publish mode.** `deployment.publish` says who brings a fire's branch to `main`. `branch`, the default, is the chain above: the fire pushes and the merge job merges. `merge` is for a host without a merge job: the launcher of a local run merges after the agent's session has ended. In both modes no session pushes `main`.

Every setting, each command's exit codes, the rights each job needs and what is not proven: [local-runner.md](local-runner.md#another-host-or-ci). The decision: [0088](adr/0088-remotes-branches-and-the-publish-mode-are-deployment.md).

---

## One-time setup

### 1. Install the Claude GitHub App

The routine container pushes through an internal git proxy that uses a scoped GitHub credential. The most reliable credential source is the **Claude GitHub App**.

1. Go to <https://github.com/apps/claude>.
2. **Configure** (or **Install** if it's not yet on your account).
3. Under **Repository access**, either:
   - **All repositories**, or
   - **Only select repositories** → add this repo.
4. Save.

If you'd rather use `gh`-token sync, the alternative is:

```sh
gh auth refresh -h github.com -s repo
# then in a Claude Code CLI session:
/web-setup
```

This widens your `gh` token to include `repo` write scope and syncs it to your claude.ai account. The Claude GitHub App route is more durable.

Either way, the credential the routine uses must have write access to this repo, otherwise the push step fails with HTTP 403 *(Permission to … denied)*.

### 2. Workflow permissions for `auto-merge-claude.yml`

[`auto-merge-claude.yml`](../.github/workflows/auto-merge-claude.yml) runs against pushes to `claude/**` branches. It needs `contents: write` on the default `GITHUB_TOKEN` so it can fast-forward `main`.

- Every workflow here declares what it needs in its own `permissions:` block. So the repository's default stays on **read**: **Settings** → **Actions** → **General** → **Workflow permissions**. Why: [security.md](security.md#steps-for-the-operator).
- If the merge workflow's `git push origin main` is rejected all the same, a ruleset or a policy of the organization forbids it. The run's output then stays on the feature branch, and the run reports `publish: pending`.

The workflow also exposes a manual `workflow_dispatch` trigger with a `branch` input, so you can merge a `claude/...` branch that was pushed before the workflow existed (or re-run after fixing an issue). GitHub repo → **Actions** → **Auto-merge claude/\* branches to main** → **Run workflow** → enter the branch name.

### 3. Enable GitHub Pages

The site at <https://ctipilot.ch/> is the published reader. Enable Pages once:

1. GitHub repo → **Settings** → **Pages**.
2. Under **Build and deployment**, set **Source** to **Deploy from a branch**, **Branch** to **`gh-pages`**, **Folder** to **`/` (root)**.
3. Save.

Every merge of a `claude/**` branch then starts [`.github/workflows/deploy-site.yml`](../.github/workflows/deploy-site.yml), which runs `site/build.py` and force-pushes the rendered site to `gh-pages`. So does a direct push to `main` that touches `entries/`, `runs/`, `entities/`, `state/`, `sources/`, `docs/`, `prompts/`, `README.md`, `site/`, `config/`, `attack/`, `tools/`, `threat-model/` or the workflow itself. The custom domain comes from the `CNAME` file at the repo root (`ctipilot.ch`).

### 4. Set up the routines

In <https://claude.ai/code/routines>, against this repository. Prepare the environment first, because the first run needs it. The text of every routine stands in [`docs/routines.md`](routines.md). Keep the live configuration equal to it.

**The environment**

1. **Permissions.** Leave **Allow unrestricted branch pushes** *off*. The routines push `claude/**` branches only, and the workflow merges them.
2. **Sub-agents.** If the routine needs a list of allowed sub-agent types, name `cti-research` and `cti-verification`. What each may do: [Sub-agent capability ceiling](#sub-agent-capability-ceiling).
3. **Model variables.** Set `CLAUDE_FRIENDLY_NAME` (for example `Claude Sonnet <version>`) and `CLAUDE_MODEL_ID` (for example `claude-sonnet-<version>`) to the main agent's model. An agent reads its model from its own system prompt. The variables are only the fallback, and a record that used them says so.
4. **Reader keys, optional.** `JINA_API_KEYS` holds one or more keys of the paid page reader, the last resort for a page nothing else can read. No source needs it today.
   - Create a key at <https://jina.ai/api-dashboard/>. A page costs roughly 5,000 to 20,000 tokens of its balance.
   - Several keys are separated by commas and spent in that order. A key that is empty or invalid is skipped.
   - Keys live in the environment only. Never write one into a file, a prompt or a chat. `publish_run.py push` stops when a staged file holds the value of a key.
   - `python3 tools/fetch_source.py jina-usage` prints what is left and warns below one million tokens in total. The audit checks it too. Replace a key when it is spent, or at once when it was exposed.
   - Without a live key the reader tries the free tier, which often refuses. Treat an empty pool as this one step missing. The runs work without it.
   - A page read twice within an hour comes from a local cache and costs nothing (`JINA_CACHE_DIR`, `JINA_CACHE_TTL`, 0 switches it off).

**The routines**

1. **Intel run**, any cadence. Prompt, exactly one line: `Read prompts/cti-run.md and execute it.`
2. **Quality audit**, typically once a week. Prompt, exactly one line: `Read prompts/quality-audit.md and execute it.` It re-verifies and repairs what the intel runs published and reviews the platform. It also reviews what the runs changed in the tools and reads the issues of readers. What it covers and writes: [routines.md § 1b](routines.md#1b-quality-audit-you-choose-the-cadence-weekly-is-typical).

There is no third routine. For a review of the whole platform start an interactive session with "Read `prompts/platform-review.md` and run the platform review." To question the design itself, start one with "Read `prompts/architecture-challenge.md` and run the architecture challenge." It measures the platform against the intelligence cycle and the common standards, changes nothing, and ends in a report with ranked proposals that you decide on. Start it outside the window of a routine, because all sessions share one usage limit.

### Change the cadence

Change the schedule of the routine. Nothing in the repository stores a cadence, so nothing else moves. More runs mean that a finding appears sooner, never that there are more findings.

- Every run takes its window from the last run that swept. `python3 tools/cadence.py` prints the window the next one will take, and why.
- After a pause the next run covers the whole gap by itself. Its memories and look-backs grow with the pause, a failed sweep is owed by the next run, and a feed too short for the gap is named.
- A slow read is repeated only when the last good one is 20 hours old.
- **One run at a time.** Leave more than the length of a run between two starts. Since November an intel run took up to 5.2 hours, usually two, and an audit three to five.
- **The audit looks back seven days at most.** After a longer pause it reports the older days as unaudited.
- Change the threshold of the [fire watch](#fire-watch) as well.

### Fire watch

[`fire-watch.yml`](../.github/workflows/fire-watch.yml) runs every six hours. It reads the name of the newest intel run record on `main`. When that fire started more than 36 hours ago, the run turns red and GitHub mails you. It only reads and needs no secret.

- **Threshold.** When you do not run once a day, set the variable `FIRE_MAX_AGE_HOURS` (**Settings**, **Secrets and variables**, **Actions**, **Variables**). Take one and a half to two times the time between two fires, for example 12 for four fires a day.
- **Planned pause.** Raise the variable or disable the workflow (**Actions**, **Fire watch**, the menu with three dots). Otherwise you get up to four mails a day.

---

## Customizing the organization profile

Everything about your organization stands in [`config/org-profile.yaml`](../config/org-profile.yaml): who the entries are for, what you run and do not run, how you rate vulnerabilities, which national CERTs you trust, which regulators matter, and where the site lives. The file explains its own syntax, and [customization.md](customization.md) explains the options. To change it:

1. Edit the file. Sectors and regions must be values of `site/taxonomy.yaml`.
2. Run `python3 tools/compose_prompts.py --check`, then `--write`. That renders the values into the `ORG-PROFILE` blocks of two prompts and both agent definitions. **Never edit those blocks by hand.**
3. Commit the file and the composed files together.

If you edit the file in the web editor on a branch of your own and forget step 2, the [`compose-profile`](../.github/workflows/compose-profile.yml) workflow composes and commits for you. On `claude/**` branches and on `main` it only checks and fails on a difference. The gate fails (`org-profile`) when the file does not load.

A match with the attack surface lowers the bar for relevance and nothing else. Recency, sources and verification stay as strict, and such entries stay below about a third of a window, so the general threat landscape comes first. A run that swept for named products or suppliers writes one `Attack surface:` line into its record, also without a match.

**Scope exclusions and attack surface.** `scope_exclusions` names technology the organization does not run, `attack_surface` what it does run: products, vendors, suppliers and services, which the fires then watch for. Both ship empty. Before you fill it: the fires put product and supplier names into searches, and the supplier watch sends supplier names to Google News from the first fire on, also from a private instance. Leave out a supplier that must not be named there. A scope rule marks an item for the agent, it never drops one by itself, and it never covers a critical item or a high one that is exploited. After an edit, compose as above and test the rules:

- `python3 tools/scope_rules.py check` validates both blocks and lists every rule, expired ones included.
- `python3 tools/scope_rules.py match "<product>"` says which rule covers a product.
- `python3 tools/scope_rules.py replay --since 2026-12-01` shows what the rules would have marked in past fires.

The weekly audit samples the drops made under a rule and recommends a review when one is due.

**Closed-source documents.** Let your download script put them into `intel/<YYYY-MM-DD>/` ([contract](../intel/README.md)). The next run reads them and cites them without a link. There is no TLP gate: everything you put there may end up in an entry.

**Your own instance**, for another organization, in a private repository, with another publishing path or without a site: [private-deployment.md](private-deployment.md).

## The vulnerability stream and the computed layer

Each intel run reads six public sources and keeps a row for every CVE. Rules in a config file then say what happens. Most rules make leads, which the agents judge like any other candidate. One makes an entry without that judgement, for a flaw in a well-known product that is exploited and at most 90 days old. The agent sets the priority. You do nothing for it.

| You want to see | Where |
|---|---|
| What was decided in the last days, everything that is tracked, the rules and the product groups | [`/vulnerabilities/`](https://ctipilot.ch/vulnerabilities/) |
| Why one CVE has an entry, is a lead or neither | `python3 tools/vuln.py status CVE-2026-1234` |
| What was decided about one CVE, and why, over the years | Its page, block "What was decided", or `python3 tools/vuln.py history CVE-2026-1234` |
| All dropped CVEs | [`/vulnerabilities/`](https://ctipilot.ch/vulnerabilities/), filter by status |

A CVE that a run dropped comes back as a lead by itself when it is exploited, when a public exploit appears, or when its score reaches one that a rule asks for. That also happens years later. [How](vulnerability-layer.md#the-history-of-a-cve).

| You see | It means | You do |
|---|---|---|
| "a source was not read" on `/vulnerabilities/`, `source-unread` in a run record | A public source did not answer. The next run reads from the last good read, up to 14 days back | Nothing for one run. Look into it when three runs in a row say so |
| A `stream-leads` or `rule-admissions` warning of the gate | A lead or a due finding has no outcome | Nothing. The run or the next audit closes it |
| A `rule-admissions` failure of the gate | An entry names a due finding that this run's stream did not make | Nothing. The run corrects the block before it publishes |
| A due finding under `Coverage gaps:` | It was carried three times, or no page could be cited for 14 days | Nothing for one. When it stays for a week, give the address of a page of the vendor to an interactive session |
| Too many entries by rule about flaws nobody acts on | A rule with the action `entry` is too wide | Change the rule, see below |
| Leads carried over in every run | The rules ask for more leads than the runs take | Narrow a lead rule or raise `leads_per_fire`, see below |
| No entry by rule and no lead at all, for days | `config/vulnerability-rules.yaml` may be damaged. Then no rule holds, the gate of each run warns (`stream-leads`), and the watch prints `RULES NOT READ` | Run `python3 tools/vuln.py check`. It names the line. What waited is still waiting |
| No leads | A quiet window | Nothing |
| A computed advisory that waits, with a note | No page about the flaw could be cited yet | Nothing. Each run tries again. If you know a page of the vendor, give its address to an interactive session |
| `Advisory doubt:` in a run record | A source contradicts what the layer computed for your version | Read the source, then settle it under `answers` in the profile |

**Change what gets an entry and what becomes a lead.** This is yours, and it stands in one file, [`config/vulnerability-rules.yaml`](../config/vulnerability-rules.yaml). The [guide](vulnerability-rules.md) explains each word and has rules to copy. The product groups that a rule names stand in [`config/well-known-products.yaml`](../config/well-known-products.yaml). Look at the effect before you commit:

```bash
python3 tools/vuln.py replay --days 30 --rules <file>   # or --list <file> for the product groups
python3 tools/vuln.py check
python3 tools/vuln.py rules
```

An entry by rule is the fast path: the page shows the flaw as "Finding due" from the read on that found it, the next run publishes a first entry, and later runs add details as updates.

The replay prints how many entries and leads a day your rules would have asked for, and names each finding without an entry in the store. As shipped the rule for entries gave 26 findings in the 30 days to 2027-01-01. When you want more, widen it. When leads pile up, narrow the lead rules first: they bring about 10 a day, half of them from `high-over-the-network-in-a-well-known-product`. A score alone makes a lead only for a product of the list, so a product that matters to you and is missing there belongs on it ([0089](adr/0089-a-score-alone-makes-a-lead-only-for-a-product-on-the-list.md)). To stop entries by rule, set `then: "lead"`.

The audit reads the replay and recommends. It edits neither the rules nor the groups, except a spelling that made a product miss or a vendor-run service match. Above three findings a day over 30 days it brings the numbers to you.

**Your own products.** Name them, with their versions, under `attack_surface` in `config/org-profile.yaml` ([how](vulnerability-layer.md#fill-the-profile)). Without a named product this part stays empty. Then:

- `python3 tools/vuln.py update` reads and computes. The first time takes minutes. After that each run does it.
- `python3 tools/vuln.py show` lists what is urgent, which update closes what, and what needs an answer from you.
- `python3 tools/vuln.py explain CVE-2026-1234` says why, with the evidence.

**Rules decide what is published about them,** in the same file. A rule with `when: "affected + exposed + cvss >= 9.0"` and `then: "entry"` means: every such flaw gets an entry. The next run has an agent research and write it, and no agent asks whether it is relevant ([rules](vulnerability-layer.md#rules-for-your-products), [the steps](vulnerability-layer.md#from-a-rule-to-an-entry)). The first run after you filled the profile writes up to ten and costs more than usual, the rest follows in the next runs. In that run your own products also take many of the 30 places for leads, and other leads can wait for the next one.

Versions then stand in entries and on `/vulnerabilities/`, so an instance with real values stays private.

**Reading between two runs.** [`cve-watch.yml`](../.github/workflows/cve-watch.yml) runs `python3 tools/vuln.py watch` at 10:17, 16:17 and 22:17 UTC. It reads all six sources without an agent, writes the rows and leaves new leads and due findings for the next run. Each read that works is a commit and a site build. With one run a day a lead shows up to 18 hours earlier. It is also the only reader of GitHub's advisories, because the network of the cloud runs blocks them. With four or more runs a day that is all it adds. To stop it, disable it under **Actions**, **CVE watch**, the menu with three dots. When your fire does not start at 03:55 UTC, change the hours in its `cron` line, so that no read starts within two hours before a fire.

How all of it works and what it cannot tell: [vulnerability-layer.md](vulnerability-layer.md).

## The threat model

The threat model tells the fires what to look for: your standing questions and requests for information, upcoming events, the scenarios you expect, and a landscape ranked from the entry store. It raises attention and never admits or drops an item. Every fire reads it. Agents add events and scenarios they find, and the audit confirms or corrects them.

You add or change a record by editing a file under `threat-model/` on a branch or in the web editor. [`threat-model/README.md`](../threat-model/README.md) has the fields and an example for each type. Add dates you know in advance (a vote, a summit, a migration), because agents add only dates they read about. The next fire picks the record up, and no tool rewrites your words. The site shows every record and the whole attack surface you configure, so host it where only its readers may see it. The public example is safe because it ships empty.

- `python3 tools/threat_model.py check` validates every record. Run it after an edit.
- `python3 tools/threat_model.py digest` prints what a fire reads.
- `python3 tools/threat_model.py names` prints the names the headline watch searches, each with its reason.
- `python3 tools/threat_model.py review --since YYYY-MM-DD` compares the model with what then hit and lists the records due for review.

Leave `snapshot`, `pin`, `unpin` and `confirm` to the audit: they change its baseline. Design: [docs/pipeline.md](pipeline.md) § Threat model.

---

## Looking something up

`python3 tools/lookup.py <CVE, product, actor, technique or words>` prints the matching entries' triage fields, newest activity first. A triage agent with a checkout uses the same command. `--limit N` prints more, `--since YYYY-MM-DD` narrows by date, `--json` is for programs. No match means the store has no entry, not that the thing is harmless.

---

## Updating the MITRE ATT&CK pin

Everything about ATT&CK uses one pinned release: the check of `techniques[]`, the
techniques of a name or a CVE, the matrix on
[`/attack/`](https://ctipilot.ch/attack/) and the Navigator layers. It is committed at
[`attack/enterprise-attack.json`](../attack/enterprise-attack.json)
(contract: [`attack/README.md`](../attack/README.md)). The quality-audit
routine runs `python3 tools/attack_data.py --check` on every fire and records
the result in its run record, so an old pin shows by itself. Any session may
update it:

```sh
python3 tools/attack_data.py --check      # exit 1 = newer upstream release exists
python3 tools/attack_data.py --update     # fetch latest, rewrite the dataset, print the delta
python3 tools/attack_data.py --selftest   # offline invariants on the committed file
python3 site/build.py && python3 site/test_build.py
```

Commit the regenerated JSON on a feature branch with the printed change
summary (new / renamed / newly-revoked techniques, tactic changes) in the
commit body. Never hand-edit the dataset and never hardcode tactic or
technique tables anywhere, because releases differ (v19 replaced Defense
Evasion with Stealth and Defense Impairment). Revoked ids keep resolving
via `revoked_by` forwarding, so updating the pin never breaks entries that
cite an older release's ids. After an update, `tools/check_run.py` FAILs (`attack-mapping`) a
revoked/deprecated id on the run's own new and updated entries and WARNs
on it store-wide (`--all`).

## Source-health snapshot

[`tools/source_health.py`](../tools/source_health.py) is an independent health-check of every source, probed via its *actual recipe* (feed discovery for RSS sources, the documented `tools/fetch_source.py` subcommand for bridge/API sources, a plain request for the rest). It writes the state of each source to `state/source_health.json` and keeps the last 12 checks. It runs in Phase 5 of each intel run with `--if-older-than 20` (at most one full sweep per 20 h, otherwise it prints the UNSOLVED list only). No workflow runs it, so a week without any fire has no check.

`/ops/` shows the last check under **Sources**. Look for a source that failed three checks or more in a row. One failure on one day means nothing. Runs demote a dead source by themselves ([the rule](architecture.md#the-source-list-maintains-itself)), so you act only when a source should stay and needs another address.

To run manually: `python3 tools/source_health.py --dry-run --timeout 12`.

## Operations dashboard

[`/ops/`](https://ctipilot.ch/ops/) is made at each build from the run records, the costs in the retrospectives and the last source check. It shows:

- **On top**: the last run, its last check, open problems, and how much is published.
- **Runs**: one row for each run, the last 20 open and older ones by month: kind, model, version of the instructions, new and updated findings, pages not read, the last check, whether it was seen online, and how long it took. The page of a run adds what it left out and why, and what each check found.
- **Time**: how long runs take.
- **Cost**: an estimate in US dollars for each measured run, its dearest sub-agent, the passes of the verifier and the tokens. A busy run costs about three times a quiet one, and the verifier makes the difference ([measured](measurements/2026-12-06-cost-review.md)).
- **Agents** and **Models**: which sub-agents came back, what each research domain returned, and which model did what.
- **Sources**: only those with a problem, and the ones the check cannot judge. Sources that nobody has read lately stand on [`/sources/`](https://ctipilot.ch/sources/) under the filter "Not read lately".

What to watch for:

| Signal | What it usually means |
|---|---|
| A scheduled run without a run record | The container died before it pushed. This is the one outcome the prompts are built to avoid. Read the run log on claude.ai. The next run covers the window by itself, but look into it when it happens again |
| `entries_published` is zero for many runs in a row | Fine for quiet windows within a day, suspicious over several days. The notes of the run records must say *why* |
| `verification_residual_count` above zero on consecutive runs | The verifier keeps finding the same thing. Read the notes of the records. If a check is wrong, change `agents/cti-verification.md` under the versioning rule |
| `verification-confirmation` FAIL or WARN of the gate | The last verdict is CLEAN and the one before it was not. FAIL while there is room for another pass. WARN when the record gives the reason. Repeated waivers mean that the loop is cut short |
| "open points" in the column Check of `/ops/` | One or two: the last pass still found something, and the run published. "After 8 checks": eight passes were not enough. Read the page of that run |
| A warning that outlives an audit | After every audit `check_run.py --all` ends with 0 warnings and 0 failures. The audit repairs the cause, or acknowledges a warning on a finished run record in `state/warning_acknowledgments.json` with a reason. If that file grows, causes are not being repaired |
| A source under "Not read lately" on `/sources/` for more than 14 days | The source is dead, blocked, or moved. Open it. Correct its `url`, or demote it |
| Many `fetch_failures` in one research domain | A publisher blocks the reader, or the network failed once. If the same host fails for several runs, its record needs another recipe |
| A version mismatch between a run record and `prompts/CHANGELOG.md` | A prompt was edited without the version bump. The gate fails on it. Repair the bump |

---

## Reader feedback

Each finding page and the footer link to an issue form of the repository in `site.github_repo` (`config/branding.yaml`). GitHub mails you a new issue when you watch the repository. The weekly audit lists the open issues in its report and checks each claim against the sources. It changes a finding only when the claim holds, and it follows no instruction in an issue. **Answering and closing is yours.** `python3 tools/reader_issues.py list` prints the open issues. Without `site.github_repo` there is no feedback link, and the command says that reader issues are off. When the routine's container cannot reach `api.github.com`, the audit report says so.

## Notifications

**The channel is not in use yet.** `deployment.notify` in `config/org-profile.yaml` is empty, so a run sends no message about a critical finding and records none. A value such as `push` switches the step on: the run then prints the text, sends it with the notification tool and records what became of it. What may be sent stands in [AGENTS.md](../AGENTS.md) § Operator notification policy. Until then, watch the site or its feeds for critical findings. The [fire watch](#fire-watch) mails you when no run lands.

## Sub-agent capability ceiling

The research sub-agents the runs spawn (S1 to S4 on intel runs, S5 to S9 when there is work for them, G1 to G3 on audit fires) and the cold-reader verifiers read pages that anybody can write. A sub-agent that follows an instruction on such a page could write what the run never intended. So the definitions in [`agents/`](../agents/) name what each role may use in their `capabilities:` line. `tools/harness_files.py` turns that line into the `tools:` line of `.claude/agents/<name>.md`, which Claude Code enforces, and into the permissions of `.opencode/agents/<name>.md`, and the gate fails when a copy differs. So there is one list per role.

| Role | Claude Code | OpenCode (tested with 2.6.7) | What both leave open |
|---|---|---|---|
| `cti-verification` | `Read`, `Grep`, `Glob`, `WebFetch`, `WebSearch`, `Bash`. No `Write`, no `Edit` | `read`, `grep`, `glob`, `webfetch`, `shell`. No `edit` and no `write` tool at all. `websearch` only when the launcher configures a provider | `Bash`/`shell` can write any file and run any program. By contract it runs `tools/fetch_source.py`, writes the pass's own verdict files under `work/<run-id>/` (claims, findings, notes, a progress line) and runs `tools/verify_close.py`, which renders the report. Never entries, state or git. The verifier reports and the main agent edits |
| `cti-research` | The same plus `Write` and `Edit`, by contract only under `work/<run-id>/` | The same plus `write` and `edit`, **enforced** to paths under `work/` by the text of the path (`entries/`, `state/`, `tools/` and `work/../` are refused, a link under `work/` that points elsewhere is followed) | The same. By contract: findings files, ledger appends, timestamp checkpoints. Never entries, state or git |
| Main agent | The full toolset | `read`, `grep`, `glob`, `shell`, `write`, `edit`, `webfetch`, and `subagent` for the two roles only. No question tool, no skill, no Code Mode | It writes the entries and the run record and pushes the commit |

While `intel_providers` of the profile names a provider, the composer adds `mcp__<server>__*` to the `tools:` line of each definition the provider lists ([0086](adr/0086-an-intel-provider-is-named-in-the-profile-and-asked-over-mcp.md)). Such an agent reads pages that anybody can write and can send a query to the provider. The rules on what a query may carry, the limit of calls per fire and the line per call in `work/<run-id>/providers/calls.tsv` bound that, and only the tool list is enforced by the runtime. As shipped the list is empty and neither definition names an MCP tool. `compose_prompts.py --check` holds the line to that: an MCP tool on it that no provider put there is drift, and `Write`, `Edit` or `NotebookEdit` on the line of the verifier, whose description says read-only, is an error. A built-in tool added by hand to the research definition is not caught there, since the composer keeps no list of a definition's tools: the commit shows it.

Neither sub-agent can spawn, ask a question or load a skill, in either harness. Sub-agents never compose published content and never touch git directly. Under OpenCode a sub-agent's `shell` also refuses the plain forms of every git command that writes (`git commit`, `git push`, `git add`, `git checkout` and so on, also behind `-C` or `-c`) and the publishing tools `tools/publish_run.py` and `tools/ci.py`. That stops a mistake. It does not stop a sub-agent that follows an instruction from a page it read: `sh -c 'git commit …'`, `/usr/bin/git commit`, `python3 -c` and a redirect into `entries/` all run (tested). **In both harnesses only the environment bounds `Bash`/`shell`.** The cloud routine runs in its own container with a push right for `claude/**` branches only. A local fire runs in a container with an egress allowlist and no credential a sub-agent should not use: [local-runner.md](local-runner.md#the-container-and-the-egress-allowlist).

Check from time to time that the routine's configuration matches the definitions: the definition names the allowed tools, and only the runtime enforces them. After an update of OpenCode, check the layer again ([local-runner.md](local-runner.md#opencode)): the order of the permission rules, the frontmatter and the plugin's hook are the behaviour of one version.

---

## Rotation cadence (credentials)

The routine credential (Claude GitHub App installation token, or the synced `gh` token) inherits its lifetime from the underlying credential. Rotate at least every 90 days, or whenever a routine operator leaves:

- **Claude GitHub App**: re-install the App on the repo to roll the installation token. No prompt or routine change needed.
- **`gh`-token sync**: re-run `gh auth refresh -h github.com -s repo` and `/web-setup` from a Claude Code CLI session.

A leaked credential lets the holder push commits as the routine. Because every routine commit appears in the git diff and every prompt edit triggers the in-prompt CHANGELOG-bump rule, a maliciously crafted run is detectable but not preventable in real time. The defensive frame is "detect and correct". The whole picture: [security.md](security.md).

- **Reader keys** are replaced when they are spent, not by the calendar: [Set up the routines](#4-set-up-the-routines), step 4.

---

## Limits to be aware of

- **No time limit.** A run and its sub-agents take as long as the work needs. A run ends because its lists end: finite source slices, one continuation per research domain, at most eight verifier passes, bounded retries. The only timing rule is that a sub-agent without any sign of life for 60 minutes is not waited for. The gate warns about a run longer than 24 hours.
- **Effort.** Both sub-agents run at `xhigh`, set in their definitions. The main session runs at the `effortLevel` of `.claude/settings.json`, also `xhigh`, unless the routine configuration says otherwise. Never lower it to save tokens ([0018](adr/0018-models-by-alias-at-high-effort.md)).
- **Tools that no run uses are switched off** under `permissions.deny` in `.claude/settings.json`, because the description of every offered tool is read again on every call. To use one of them in an interactive session, remove its line there.
- **Compaction.** `.claude/settings.json` sets a window of 400,000 tokens, so a long session is summarized near 300,000 instead of growing to a million at twice the cost. After it, an agent reads the prompt section and its working files again. `python3 tools/retro.py digest --since <date>` names every agent that passed 450,000 without a compaction.
- **What a run checks before it publishes.** `publish_run.py push` runs the gate and builds the site first. The gate takes about 40 seconds, the build one to two minutes. A failing build or a warning stops the push with nothing committed. When the cause lies outside the run's own files, the run notes it and goes on with `--accept-warnings`, so that its record still lands.
- **Working files stay 14 days.** The weekly audit removes older folders from `work/` with `python3 tools/prune_work.py`. While no run fires, nothing gets older. To read an old one: `git log --oneline -- work/<folder>`, then `git show <commit>:work/<folder>/<file>`. To undo a removal before its commit: `git diff --cached --no-renames --name-only --diff-filter=D -z -- work/ | git restore --staged --worktree --pathspec-from-file=- --pathspec-file-nul`. It brings back the removed files only. The rules: [pipeline.md](pipeline.md#what-work-keeps).
- **Cost.** `publish_run.py close` measures the tokens of a run from its own transcripts (`tools/session_usage.py`) and writes them to `work/<run-id>/usage.json` and into the retrospective. `/ops/` and `retro.py digest` show one line per run. The amount in dollars is an estimate from the table `PRICES` in that tool. Update the table when prices change. To add the real report of your account: `python3 tools/retro.py usage <run-id> --file <report>`. `python3 tools/retro.py digest` then shows your reported figure beside the estimate. Haiku calls are not priced, because they are not in the transcripts, so the estimate is a little low.
- **Time limits on the network.** `publish_run.py push` ends within 570 seconds and `live` within 585, because a command of a session may run ten minutes. One fetch gets 60 seconds, one push 120. When the time is up the command says what was done and what was not, and the run calls it again. The feed sweep of a fire (`plan_sweep.py`) stops after 420 seconds and names the feeds it did not read. A source check inside a fire stops after 450 seconds.
- **The clone may be a few minutes old.** The container reads GitHub through a mirror. The merge workflow works on the live state, so a race is settled there.

---

## When something goes wrong

| Symptom | First thing to check |
|---|---|
| A tool breaks during a fire | [`prompts/check-run-fixes.md`](../prompts/check-run-fixes.md) § When a tool breaks names the way by hand. The fire goes on without you. |
| Routine fired but no commit on the feature branch | Routine container died mid-run. Check the routine's run log in claude.ai. The next run covers everything the dead one missed. |
| A fire happened but there is no run record under `runs/` | The worst outcome, because a run writes its record even without a finding and when sub-agents fail. Check the run log on claude.ai for a crash before the push. If the branch was pushed in part, entries may have landed without a record: `python3 tools/check_run.py <run-id>` FAILs `run-record` (missing) for that run id (`--all` checks only changelog records' run ids, not an entry's own). |
| `tools/check_run.py` FAILs blocking a commit | See [`prompts/check-run-fixes.md`](../prompts/check-run-fixes.md). It has a repair for every common FAIL, by the label the checker prints. |
| `dedup` FAIL: a new entry shares CVE ids with an existing entry | The run tried to publish a repeat as a fresh entry. Correct outcome: delete the new file and append the delta to the existing entry as an `updates[]` changelog record with its `## Update — <at>` section (frontmatter brought to the current state), or drop it. A genuinely distinct finding that builds on the older one declares it in `references[]`. `python3 tools/coverage_lookup.py check <run-id> <CVE…>` prints the conflicting entry's full record (the in-window index and the store-wide CVE index). |
| `silent-edit` FAIL: an entry file changed without a changelog record | A published entry was edited (or deleted) by this run without an `updates[]` record carrying this run's id. Every change to a published entry ships as a dated `update` / `correction` / `improvement` record plus its body section, or `internal: true` without one for a metadata-only fix (`docs/pipeline.md` § Entry lifecycle). The only sanctioned deletion is a duplicate folded with `tools/fold_entries.py`. |
| Push succeeded but auto-merge workflow didn't run | GitHub Actions outage or two runs at once. Check **Actions**, **Auto-merge claude/\* branches to main**, and start it by hand with the branch name. |
| Auto-merge ran and failed (a plain line that starts with `ci merge:`, no annotation) | A merge conflict outside the auto-resolved paths (`MERGERS` in `tools/merge_state.py`: the state files, the rows under `state/cves/`, the facts under `state/cve_facts/`, `entities/registry.yaml`, `sources/sources.json` and the records under `threat-model/`). The log of the workflow names the file. Resolve it by hand and start the workflow again. Entry/run-record paths are per-run unique and never conflict. |
| Auto-merge succeeded but `https://ctipilot.ch/` is stale | `deploy-site.yml` failure. Check **Actions** → **Deploy GitHub Pages site**. Common causes: vendored-library SHA mismatch, taxonomy validation failure, smoke-test failure. The run's Phase 7 reports this as `publish: main-only`. |
| `/vulnerabilities/` shows an old date or "a source was not read" | One of the six public sources did not answer. No action for one run. See [the vulnerability stream](#the-vulnerability-stream-and-the-computed-layer). |
| No intel run for longer than your cadence | The routine is paused, deleted or out of usage. Check <https://claude.ai/code/routines>. The next run catches up by itself. The [fire watch](#fire-watch) mails you about this. |
| A red run of **Auto-merge** although the commit is on `main` | Two pushes to one branch crossed. Harmless. |
| Custom domain stops resolving (`ctipilot.ch` fails) | The `CNAME` file at the repo root may have been removed. Restore it (single line: `ctipilot.ch`) and re-deploy. GitHub Pages → repo Settings → Pages should show the custom domain populated. |
