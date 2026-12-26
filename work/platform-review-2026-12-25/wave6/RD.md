# Lane RD: documentation

Status: complete. Read-only. Counts: **8 major, 21 minor, 9 checks passed.** Lines are those of the tree on 2026-12-26, v4.160.

"Proof" says how the truth was checked. Only code, prompts, state files and the site already built were used as proof, never another document.

## Checks that passed

1. `python3 tools/adr.py check`: 48 records, 0 problems.
2. Relative links and anchors of all tracked Markdown and YAML outside `entries/`, `runs/`, `retros/` and `work/`: no dead one by a plain slug check. The one exception is M1, which kills anchors on GitHub only.
3. Every flag and subcommand quoted as `tools/X.py ...` in README, `CLAUDE.md`, `docs/`, the folder READMEs, config comments and rules exists. (`tools/test_prompt_commands.py` covers only `docs/operating.md` of these.)
4. Every file path named in the docs exists, apart from paths that are explained as removed, or as created later or in an instance.
5. Vulnerability layer: 24 products with 10 untested, six CVEs under `more_than_update`, `corrected` for vCenter only, 15 leads, limits of 240, 90 and 60 seconds, and the reason names match `config/product-names.yaml` and `tools/vuln_stream.py`.
6. Landing page windows, feed caps (14 and 50), audit phase and item numbers, `cti-run.md` step numbers, sub-agent tool lists, effort and the deny list in `.claude/settings.json` match.
7. The `Stale only` filter on `/sources/` exists as `operating.md` says.
8. Both operator patches pass `git apply --check` on the current tree. The `sed` command of the review report and the `awk` command of the patch files extract the same diff.
9. `vulnerability-layer.md`, `private-deployment.md`, `goals.md` and `threat-model/README.md` are plain and current.

## Major

### M1. `docs/pipeline.md:1157-1315`: a broken code fence hides the last third of the normative data model

- **Proof.** The block opened with "```yaml" at 1157 ends its content at 1257 (`---`) and is never closed. The next fences are 1277 (opens), 1288 (closes) and 1315 (meant to close, but opens a new block that runs to the end of the file, because no fence follows). `## Run retrospectives` (1259) sits inside the block. The built page `/about/docs/pipeline/` has no heading for "Run retrospectives" or "Verification & coverage notes". On GitHub the text after 1315 (dedup, rendering, the gate) shows as code, so `pipeline.md#the-mechanical-gate--toolscheck_runpy` is dead there.
- **Fix.** Move lines 1259 to 1306 (the whole retrospectives section) below the run record section, that is directly before `## Dedup across runs` (1343). Then the body skeleton (1308 to 1314) follows the `---` of 1257 and the fence at 1315 closes the block of 1157.
- **Test.** Add a check that every Markdown file under `docs/`, `prompts/` and the READMEs has closed fences and no fence with a language name inside an open block.

### M2. No document tells the operator which patches wait and what to do

- **Proof.** `git grep "operator-.*patch"` over README and `docs/` finds only `docs/audits/2026-12-25-platform-review.md`, in two places (lines 322 and 444), the second replacing the first. `operator-claude-md.proposal.md` is still listed there as a decision, but it is overtaken: `CLAUDE.md` is 29,110 characters (the proposal starts at 44,906), it names no hedge list, `threat_map.py` no longer exists, and `"autoCompactWindow": 400000` stands in `.claude/settings.json:33`.
- **Conflict to solve in the text.** `operating.md:33` says a direct push to `main` is forbidden by the `main-protect` ruleset. The patches say "from a fresh `main`" and "push" and do not say how. A `claude/**` branch is not the way either: the merge workflow pushes with `GITHUB_TOKEN`, and GitHub refuses workflow file changes from that token (known GitHub behaviour, not tried here).
- **Fix.** New section in `docs/operating.md`, after "Set up the routines", linked from README § Operating and from `docs/architecture.md` § `.github/workflows/`:

```markdown
## Waiting for you: workflow patches

No agent can change files under `.github/workflows/`, because the routine token may not push them. A change to a workflow therefore waits here as a patch until you apply it. This table is the only list.

| Patch | What it changes | How to see that it is applied |
|---|---|---|
| `work/platform-review-2026-12-25/operator-workflow.patch.md` | A merge run ends green when its commit is already on `main`. A branch is deleted only if nobody pushed to it in between. The site also deploys on changes under `config/`, `attack/`, `tools/` and `threat-model/` | `grep -n "config/" .github/workflows/deploy-site.yml` finds a line |
| `work/platform-review-2026-12-25/operator-fire-watch.patch.md` | A new workflow turns red when no intel run landed for 36 hours | `.github/workflows/fire-watch.yml` exists |

They are independent. For each one:

1. Start a branch from a fresh `main`, with a name that does not begin with `claude/`: `git fetch origin && git switch -c operator/workflows origin/main`
2. Apply the patch: `awk '/^```diff$/{f=1;next} /^```$/{f=0} f' <patch file> | git apply`
3. Look at it with `git diff`, commit with your own account, push the branch, open a pull request and merge it on GitHub.
4. For the fire watch: **Actions**, **fire-watch**, **Run workflow** with `max_age_hours` 1. It must turn red and send you a mail. Run it again with the default. It must be green. The repository variable `FIRE_MAX_AGE_HOURS` changes the 36 hours.
5. Delete the row here, or tell the next session that it is done.
```

- Also mark in the audit report (or its successor) that the `CLAUDE.md` proposal is closed. A check that fails while a patch is applied and its row still stands would keep the table honest.

### M3. `docs/operating.md` does not mention the CVE stream or the computed layer

- **Proof.** `grep -i "vuln\|cve stream\|/stream/" docs/operating.md` finds no line about either. Every fire has run `vuln.py stream` since v4.160.
- **Fix.** New section after "Customizing the organization profile":

```markdown
## The CVE stream and the computed layer

Each intel run also reads new and changed public CVE records and picks leads by fixed rules. The agents judge every lead like any other candidate. You do nothing for it. The leads, their outcome and what the stream cannot see stand on [`/stream/`](https://ctipilot.ch/stream/). They are computed and not reviewed.

- `source-unread` in the run record: a public source did not answer. The next run reads from the last good read. Look into it when three runs in a row say so.
- A `stream-leads` warning: a lead has no outcome. The run or the next audit closes it.
- To learn which CVEs concern your products, name them under `attack_surface` in `config/org-profile.yaml`. Then use `python3 tools/vuln.py {update | show | explain <CVE>}`. Without a named product this part stays empty.

How it works and what it cannot tell: [vulnerability-layer.md](vulnerability-layer.md).
```

- Add a row to the table "When something goes wrong": "`/stream/` shows an old date or `source-unread`" | "The public CVE list, KEV or EPSS did not answer. No action for one run. See vulnerability-layer.md."

### M4. Where the profile is composed: "five files", a second verifier, a missing block

- **Proof.** `ORG-PROFILE:BEGIN` occurs in four files: `prompts/cti-run.md`, `prompts/verification.md`, `.claude/agents/cti-research.md`, `.claude/agents/cti-verification.md`. `org-policy-watch` stands in `cti-run.md:367` and in `cti-research.md:242`. `org-certs` stands in `verification.md` and `cti-research.md` only.
- `docs/architecture.md:280`: "inside five files" becomes "inside four files", and the `org-policy-watch` block is named for `cti-run.md` and `cti-research.md`.
- `docs/customization.md:15`: "the `org-policy-watch` block that tasks the S2 worker" becomes "the `org-policy-watch` block, which also stands in the research agent".
- `config/org-profile.yaml:407`: "Rendered into the research agent, both verifier agents, and prompts/verification.md." becomes "Rendered into the research agent and prompts/verification.md."

### M5. `config/org-profile.yaml:43-44` and `248-253` describe an output that no longer exists

- **Proof.** No tool, prompt or site code writes "Org triage" as a line in the text (`grep -rn "Org triage" tools site prompts .claude`). The rating is the frontmatter block `org_triage` with `category` and `rationale`. "Briefs byte-identical to the pre-profile era" means nothing today.
- **Fix, 43-44.** "`name` stands in the mission statements of the prompts. `short_name` is the short form."
- **Fix, 248-253.** "When categories are defined, an entry of a triage kind carries an `org_triage` block (category and rationale) in its frontmatter instead of the Admiralty rating. Leave `categories: []` to use the Admiralty rating everywhere (the default)."

### M6. "Only the auto-merge workflow writes to `main`" is false

- **Proof.** `.github/workflows/source-health.yml:87` runs `git push origin main` every week with the new `state/source_health.json`.
- Places: `README.md:276`, `docs/operating.md:11`, `docs/operating.md:33`, `docs/architecture.md:915`.
- **Fix.** README: "Nothing an agent writes reaches `main` except through the auto-merge workflow." `operating.md:11`: "Agent work reaches `main` only through auto-merge-claude.yml. The weekly source check is the one other writer: it commits `state/source_health.json` directly." Same clause at the other two places. `operating.md:33`: drop "or a CI job".

### M7. A new instance loses the format guides of `entries/` and `runs/`

- **Proof.** `config/fork-manifest.yaml` gives `entities/README.md`, `intel/README.md` and `threat-model/README.md` the class `platform`, but not `entries/README.md` and `runs/README.md`. `load_manifest(...).cls()` returns `instance` for both, so `fork_sync.py init` deletes them and `pull` never brings them. `docs/architecture.md:183` and `:243` and `docs/pipeline.md:55` and `:61` then point to nothing. `tools/fork_sync.py:76` allows a folder README to flow and says why. `docs/architecture.md:183` calls the file the contract.
- **Fix.** Two more manifest lines beside line 67: `entries/README.md` and `runs/README.md`, class `platform`. Assert both against the real manifest in the test. (`tools/test_fork_sync.py:533` asserts it on a made-up manifest only.)

### M8. `docs/architecture.md` cannot answer "what exists"

A new agent reads `goals.md`, the ADR index and this file. The first two do their job (what for, and why). This one has gaps:

- **Missing components.** No entry for: `retros/`, `work/`, `.claude/hooks/`, `.claude/memory/`, `.claude/rules/`, `CLAUDE.md`. No line for `tools/word_budget.py`, `tools/suite_profile.py`, `vuln_engine.py`, `vuln_names.py`, `vuln_readback.py`, `vuln_rules.py`, `vuln_sources.py`, `vuln_stream.py` (proof: a grep of each file name). `state/threat_model.json` and `state/vuln/` are missing in the state section (398).
- **History instead of behaviour.** Lines 516 to 610 (`plan_sweep.py`) and 624 to 718 tell what each version added ("Since v4.31 ... since v4.40 ..."). A reader must add up twenty changes to know what the tool does today.
- **Fix.** One table "tools at a glance" (tool, who calls it, what it reads, what it writes), one line each, generated or checked against `ls tools/*.py` by a test. Rewrite the two history passages as "what it does today" in at most ten bullets each. The history stays in `prompts/CHANGELOG.md`.
- **Text for the six modules.** "`tools/vuln.py` with `vuln_stream.py` (leads), `vuln_engine.py` (comparison), `vuln_rules.py` (rules per product), `vuln_names.py` (one id per product and vendor), `vuln_sources.py` (reading public records) and `vuln_readback.py` (second reading of the same records). Guide: vulnerability-layer.md."

## Minor

| # | Where | What is wrong, with proof | Replacement |
|---|---|---|---|
| m1 | `README.md:84`, `:254`, `docs/architecture.md:440` | "about 365 records". `sources/sources.json` has 391 | "about 390 records", or no number |
| m2 | `README.md:248` | "the 21 `essential` records (... CERT-PL ...)". There are 20, without CERT-PL | "the 20 `essential` records (national CERTs and authorities, CISA KEV, three vendor PSIRTs, two news desks and watchTowr)" |
| m3 | `README.md:254` | Names GovCERT.at, which has no source record | Drop the name, CERT.at stands beside it already |
| m4 | `README.md` repository tree | Missing: `attack/`, `retros/`, `CLAUDE.md`, `.claude/hooks`, `memory` and `rules`, `tools/vuln_*.py`, `tools/suite_profile.py`, `tools/fixtures/`, `site/cve_stream.py`, `site/misp_model.py` | One line per folder, no file list. The full list belongs to architecture.md (M8) |
| m5 | `README.md:17` | The list of site pages omits `/changes/`, `/threat-model/`, `/stream/`, `/hunt/`, `/graph/`, `/attack/` | Add them |
| m6 | `README.md:24` | The endpoint list omits `data/changes.json`, `data/threat-model.json`, `data/cve-stream.json` | "Every machine-readable endpoint is listed on `/feeds/`" and drop the list |
| m7 | `README.md:273`, `:41`, `:192`, `entries/README.md:21-24` | "`updated_at` mirrors the last record" and "each record has a section". Only a non-internal `update` moves `updated_at`, and an `internal: true` record has no section (`tools/entry_record.py`) | "`updated_at` is the time of the last `update` a reader sees. A record marked `internal: true` has no section" |
| m8 | `docs/architecture.md:96`, `:189-191`, `entities/README.md:8-9` | Agents "read the registry". `prompts/cti-run.md` Phase 0 step 1 and 4 forbid it | "Agents look names up with `coverage_lookup.py entity`" |
| m9 | `docs/architecture.md:271-274` | "The defaults reproduce the historical Swiss-federal-SOC deployment" | "The shipped values are the example profile Swiss Government Entities. `vulnerability_layer` holds the settings of the computed layer" |
| m10 | `docs/architecture.md:951` | "The four workflows are independent". `deploy-site.yml:39` starts after auto-merge through `workflow_run` | "deploy-site starts after a successful auto-merge. The others are independent" |
| m11 | `docs/architecture.md:1055-1057` | Site inputs omit `attack/`, `config/`, `threat-model/`, `retros/`, `state/vuln/` | Add them |
| m12 | `docs/pipeline.md:1339`, `docs/architecture.md:240`, `runs/README.md:31` | "The rendered window brief concatenates the run notes", and `/live/`. The built landing page holds no run notes. The day pages do (`site/build.py:4087`), and `/live/` is a redirect | "Each day page ends with the notes of that day's runs. The landing page has none" |
| m13 | `docs/pipeline.md:547-551`, `:649-651` | The table of record types stands under "The word budget", and a bullet "Run records" follows the paragraph on folding duplicates without its list | Move the table to "The changelog record", the bullet to "Run records" |
| m14 | `docs/pipeline.md:5-8` | Names "migration tools" as a producer. They are gone (`tools/migrate_*.py` absent) | Delete the words |
| m15 | `site/README.md:43-46`, `:78-119`, `:183`, `:197`, `:371-374` | Subnav omits Graph, Threat model and Hunt. The tree omits `cve_stream.py`, `stix_model.py`, `misp_model.py`, `threat_landscape.py`, `product_classes.yaml` and `graph.js`. "feed-<sector>.xml ×8": one is built. `attack.json` missing in the data list. The trigger list omits `workflow_run` | Correct each. For the slices: "one per slice in `config/branding.yaml` (`feeds.sector_slices`), today one" |
| m16 | `attack/README.md:33-34`, `:50-53` | "WARNs on revoked ids". The gate FAILs for entries of the run itself and warns for older ones (`check_run.py:4583`) | "FAILs on the run's own entries, WARNs on older ones" |
| m17 | `docs/operating.md:80`, `site/README.md:372`, `docs/architecture.md:931` | True today, wrong once `operator-workflow.patch.md` is applied. Until then a push that changes only `config/`, `attack/`, `tools/` or `threat-model/` does not deploy, and no page says so | Add that sentence now. Update when the patch is in (put it in the table of M2) |
| m18 | `docs/operating.md` § 4, steps 1 to 8 | The two routines come first and the permissions, sub-agent types and keys last, although the first fire needs them. "3a. Retired routines" is history in a set-up list | Order: permissions, sub-agent types, environment variables, then the routines. Move 3a to the troubleshooting table |
| m19 | `docs/audits/2026-12-25-platform-review.md` | "No fire has run on v4.159" and the same for v4.160: the fire 2026-12-26T0355Z ran on v4.160 (8 entries, 8 updates, stream read, 0 leads). Decisions stand in several lists, one per wave | The wave 6 section should hold the one current list of open decisions and say that it replaces all earlier ones |
| m20 | Newer text in `operating.md`, `architecture.md`, `pipeline.md`, `customization.md`, `private-deployment.md`, `routines.md`, READMEs | About 30 lines added or changed since 2026-12-22 hold an em dash or a semicolon. Most are old lines with a small change, `docs/operating.md:89-94` among them. Section titles such as "## Update" followed by a dash are the format and stay | Fix while the line is open for another reason. No separate pass |
| m21 | `docs/customization.md:15`, README, `docs/architecture.md` | `vulnerability_layer` is explained in customization and vulnerability-layer.md only, `organization.press` nowhere in architecture | Covered by m9 |

## Said twice: keep one, point from the other

| Topic | Stands in | Keep |
|---|---|---|
| Reader keys (JINA) | `operating.md:99-104` and `:250`, both long | The first. The second becomes "rotate when `jina-usage` warns, see step 7" |
| How an agent names its model | `operating.md:95-98`, `routines.md:114-124`, `architecture.md:358-362`, `CLAUDE.md` | `CLAUDE.md` (agents need it) and one line in operating.md on the two variables |
| What the audit does | `README.md:224-232`, `architecture.md:101-125`, `routines.md:33-59`, `operating.md:89` | `routines.md`. One sentence elsewhere |
| STIX and MISP mapping | `pipeline.md:1480-1508`, `site/README.md:247-294`, `architecture.md:1039-1053` | `pipeline.md` |
| Entry lifecycle | README, architecture, `entries/README.md` | `pipeline.md`, as each already says |
| Analytics | `README.md:256-265`, `analytics.md` | `analytics.md` |

## Can an operator run it from the docs alone

- **This deployment:** yes for the routines, no for the waiting patches (M2) and the new layer (M3). The order of steps is awkward (m18).
- **An own instance:** `private-deployment.md` is complete and in order on paper, except that `init` removes two guides (M7). Not tried in a real copy.

## Not checked

- GitHub settings (ruleset, Pages, Actions permissions), because they cannot be read from the tree.
- The claim in M2 on `GITHUB_TOKEN` and workflow files was not tried.
- Entries of audits and ADRs beyond `adr.py check` and the newest report, by the brief.
