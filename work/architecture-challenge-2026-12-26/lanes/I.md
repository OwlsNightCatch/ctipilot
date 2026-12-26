# Lane I: operations and the shape of the system (2026-12-26)

**Verdict: holds with changes.** Git, a static site and one container per fire fit one fire a day and one operator. Two things do not hold: nothing outside the agent checks what reaches `main`, and the site outgrows its host in about a year.

"Measured" gives the number and method. "Judged" is my reading of it.

## Standard measured against

- OpenSSF Scorecard checks, read at <https://raw.githubusercontent.com/ossf/scorecard/main/docs/checks.md>: Branch-Protection, Token-Permissions, Pinned-Dependencies, Dangerous-Workflow, Code-Review, CI-Tests.
- SLSA build levels v1.0, read at <https://slsa.dev/spec/v1.0/levels>.
- GitHub Pages limits, read at <https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits>: "Published GitHub Pages sites may be no larger than 1 GB", deployments time out after 10 minutes.
- GitHub repository limits, read at <https://docs.github.com/en/repositories/creating-and-managing-repositories/repository-limits>: 10 GB on disk, 3,000 entries in one directory (both recommended maxima).

| Check | State here | Evidence (measured unless marked) |
|---|---|---|
| Branch-Protection | Tier 1 only: no force push, no deletion | GitHub API `rules/branches/main` returns two rules, `deletion` and `non_fast_forward`. No pull request rule, no status check |
| CI-Tests before merge | None | `grep check_run .github/workflows/*.yml` prints nothing |
| Code-Review | None, by design (one operator) | ADR 0003 |
| Token-Permissions | `contents: write` at the top level of all four workflows | `.github/workflows/*.yml` |
| Pinned-Dependencies | No third-party action is used, so none needs a pin. One unpinned install | `.github/workflows/source-health.yml:67` |
| Dangerous-Workflow | Branch names are read through variables and an allowlist. Good | `auto-merge-claude.yml`, step "Determine source branch" |
| SLSA | No provenance for the site, so below Build L1 (judged) | `deploy-site.yml` force-pushes one orphan commit |

## Question 1: what the shape makes easy, what it rules out, the first wall

**Easy (judged, with evidence).**
- A full history of every change, and merges that rarely need a person: 252 of 253 merge runs from 12-06 to 12-26 succeeded (Actions API, 600 newest runs).
- State conflicts resolve by record. Four commit subjects since 09-30 name a structural merge. I found none in December after 12-02.
- No server to run. A reader between fires still sees the last brief.

**Ruled out (judged).** Anything per reader (accounts, saved state on a server, access rights inside one site), a query over the whole store without downloading a file, and publication within minutes. A push reaches the live site after a merge (median 17 s) and a deploy (median 100 s, maximum 136 s).

**Growth.** Measured in scratch clones. The slope of the site comes from a second build without the 264 entries of November and December (306 MiB against 382 MiB). That build kept today's registry, so 41 MiB a month is a floor. With new entity pages I estimate up to 56.

| What | Today | Rate a month | In 12 months | In 36 months | Limit | Reached |
|---|---|---|---|---|---|---|
| Published site | 382 MiB, 20,143 files | 41 to 56 MiB | 0.87 to 1.05 GiB | 1.8 to 2.4 GiB | 1 GB (Pages) | **in 11 to 16 months** |
| Site build, this container | 91 s | about 17 s | about 300 s | about 720 s | 420 s (`tools/publish_run.py:451`) | in about 19 months |
| Checkout | 708 MB, 30,274 files | about 185 MB | 2.9 GB | 7.4 GB | none stated | slow clones first |
| Git history of `main` | 154 MB | 27 to 54 MB | 0.5 to 0.8 GB | 1.1 to 2.1 GB | 10 GB | not in sight |
| Entity folders in one directory | 4,450 | not measured | | | 3,000 recommended | **already over** |
| Coverage index of a fire | 250 KB (brief 52 KB) | flat, 14-day window | same | same | | no |
| `state/cves_seen.json` | 688 KB | about 73 KB | 1.6 MB | 3.3 MB | | no |

- `work/` is 669 MB of the 708 MB checkout, 94% (`git ls-files work`).
- `check_run.py --all` takes 121 s here. The gate for one run takes 84 s without the link check (`docs/operating.md:308` says about 40).
- **What fills the site:** entity pages 172 MiB. 3,235 of 4,450 link exactly one entry and take 118 MB. The markup before `<main>` is about 14 KB on each of 6,868 pages, 98 MB in total.

**The nearest wall is not size but the account's usage limit.** It has been hit once: the 12-13 audit stopped on the 5-hour limit after its push (`.claude/memory/usage-limit-shared-budget.md`). That note calls an audit well above 100 USD a risk. The last three cost 107, 153 and 202 USD (`usage.json`).

Run time is no wall today: the 17 fires since 12-10 took 41 to 181 minutes.

## Question 2: single points of failure

| Point | How it is noticed | What a reader sees | Last time, and recovery |
|---|---|---|---|
| Routine scheduler | Nobody is told. A fire watch waits as an operator patch | After 36 h the badge says "No new run for N h" (`site/assets/js/brief.js:64`). Feeds and data files say nothing | 12-07 to 12-10, 72 h, cause not on record. Seven gaps above 33 h since July, the longest 91 h (some may be planned) |
| Usage limit | The session ends with an error | Nothing if it hits after the push. Before the push: no run, as above | 12-13. Only the publish status was lost |
| Auto-merge workflow | Red run, mail from GitHub, `publish:` in the record | The old brief, called live for up to 36 h | 12-25 05:14Z: a merge run failed and a deploy was skipped. A deploy followed the next push at 05:32Z |
| GitHub Pages | The fire's poll of the live site | Site and feeds unreachable or old | 3 of 34 December records say `main-only`, none `pending` |
| Site build | Stops the push before the commit | The old brief. One broken registry relation stops the whole build (measured, exit 3) | No failed deploy in the 600 newest workflow runs |
| Search engine | Failed queries are owed to the next fire (ADR 0035) | Possible misses, not marked | Not measured |
| Paid reader pool | `jina-usage` | Nothing | Empty since 12-24. Fires of 12-25 and 12-26 published |
| Model alias | The audit compares generations | Nothing | 12-23: a new id had no compaction window, the main agent ran to 755K tokens (ADR 0018) |
| The one operator | Nothing | Nothing | Three workflow patches wait in `docs/operator-patches.md`, two of them for items in this table |

**Judged.** The landing page is honest about a stall. A machine reader is not told: `generated_at` in the data files equals the end of the last run, which is usable, but `llms.txt` has no line that says so (grep for "stale", "last run", "freshness": no hit).

## Question 3: a private instance with a full profile

Measured in scratch roots with the filled fixture, extended by made-up estates of 8 and 23 public products, example versions, a 90-day look back and the default rules. PAN-OS was left out because of its vendor's terms.

| | Empty profile | 8 products | 23 products |
|---|---|---|---|
| First update | none | 50 s, 2,537 rows | 112 s, 12,245 rows |
| Stored under `state/vuln/` | 0 | 2.5 MB | 14 MB |
| Leads shown, window of 4 days | 25, 15 to work on | 25, 15 to work on | 25, 15 to work on |
| Leads shown that name an own product | 0 | 3 | 7 |
| Leads carried to the next fire | 4 | 7 | 10 |
| Advisories due in the first fire | 0 | 2 | 10 |
| `prompts/cti-run.md` | 171,654 bytes | not measured | 173,331 bytes |
| Threat model digest | 1,475 bytes | not measured | 3,353 bytes |
| Slices without feed reads | 61,939 bytes | not measured | 61,939 bytes |

- **Volume and cost.** The prompts barely grow (1%). The cap of 15 leads holds, so own products push general leads into later fires. The extra cost is advisories. At the measured 3.70 USD for each new or updated entry, ten cost about 37 USD once (estimate). No fire has written one yet.
- **Run time.** One to two minutes for the first update. The time to write advisories is not measured.
- **Sensitivity.** The repository then holds products, versions and open flaws together, which is a target list. `docs/private-deployment.md` says so, and says that a Pages site can be public while its repository is private. I found no mechanical check: a grep for a visibility test in `check_run.py`, `build.py`, `fork_sync.py` and `publish_run.py` finds none.
- **What leaves the instance.** Supplier names go to Google News in every fire, and product names can go into agent searches (`docs/private-deployment.md`, step 3).

## Question 4: security of the pipeline

**A compromised source.** Page to agent (`bypassPermissions`, shell), to branch, to `main`, to site.
- Markup from a page is harmless. I put a script tag, an image with `onerror` and a `javascript:` link into a scratch entry: the build escaped the tags and replaced the link with `#` (measured).
- False content meets the gate and the verifier. Both run in the container of the agent that read the page. The merge workflow runs neither (measured, grep above).
- A page that takes over the main agent could change `site/`, `tools/` or `prompts/`. `publish_run.py` prints those files and does not stop (`tools/publish_run.py:312`). Fires do change them: 11 of 83 intel runs since 10-01 committed a tool or hook change. No injection is on record (ADR 0038).

**A compromised dependency.**
- `source-health.yml:67` installs `trafilatura` without a version every Sunday. The job's token may write to the repository and stands in the clone's remote address, so code in that package could push to `main`. ADR 0039 pinned the container hook and missed this line.
- Every page loads `https://cloud.umami.is/script.js` without an integrity hash (live page, measured). Whoever controls that file runs code on every page. All other scripts are vendored and hash-checked (`site/build.py:492`).
- No GitHub Action is used from outside, which removes that risk.

**A leaked token.**
- **The documents are wrong about `main`.** `docs/operating.md:45` and `docs/operator-patches.md:23` say that the ruleset refuses a direct push. It holds two rules, neither of which does. The weekly job proves it: it pushes to `main` directly (commit `ccc202ad`, 12-20). Any token with content write can publish.
- What limits a fire is the routine setting "Allow unrestricted branch pushes: off", outside the repository. I did not test it.
- `docs/operator-patches.md` says that a session's token cannot change a workflow. Two commits on 09-30 did reach `main` with workflow changes, one named as an audit run (`e89055f2c`). Who pushed them is not visible.
- The staged-diff check stops exact values of 16 or more characters from key variables. It does not see an encoded key, a hand-made commit or a network call (ADR 0038 says so).

## Question 5: cost of a fire and an audit by phase

Minutes: checkpoints of 17 intel fires since 12-10, median. Cost: `usage.json` of 13 fires since 12-14, 577 USD, 44 USD a fire. All USD are the tool's estimates.

| Phase of a fire | Minutes | Share of cost | USD a fire | Truth defects tied to a claim | USD for each |
|---|---|---|---|---|---|
| Plan | 2 | in main agent | | | |
| Research (4 agents) | 22 | 28% | 12.5 | | |
| Triage, writing, first gate | 28 | in main agent | | | |
| Verifier, first pass | 46 for all passes | 13% | 5.6 | 233 | 0.31 |
| Verifier, post-fix passes | see above | **28%** | **12.3** | 87 | 1.84 |
| Verifier, confirmation | see above | 5% | 2.1 | 6 | 4.47 |
| Verifier, fix-check | see above | 2% | 0.7 | 0 | none found |
| Close and publish | 5 | in main agent | | | |
| Main agent, all steps | whole fire | 25% | 11.3 | | |

- One new or updated entry costs 3.70 USD (17 fires, 94 new, 124 updated).
- **Audit of 12-20:** 247 minutes to completion, 202 USD. Main agent 81.4, verifier loop 51.1, truth passes 55.4, re-sweeps 14.4. Output: 2 new and 48 updated entries. The main agent made 1,156 calls, 98% of them with a single tool.

**What I would cut first: in post-fix passes, claims that two passes already read as correct.**
- Since 12-14 these are 2,093 of 5,788 post-fix claims (36%) and gave 11 of 87 truth defects (0.53%).
- The measurement of 12-17 rejected this cut at a yield of 1.2% (`docs/measurements/2026-12-17-verifier-scope-yield.md`). The yield has more than halved since.
- Saving: at most 4.40 USD a fire, about 10%, if cost follows the claim count (judged).
- Loss: up to 0.85 truth defects a fire. The confirmation pass still reads every claim when it runs.

**Worst ratio:** the confirmation pass costs most for each defect, but it is cheap in total and ADR 0033 keeps it whole. I agree. The post-fix passes are where the money is.

## Findings, ranked by effect on a reader

1. **Nothing outside the agent checks what reaches `main`,** and two documents claim a protection that does not exist. Confidence: high.
2. **A third-party script without a hash runs on every page.** High.
3. **The site reaches the 1 GB limit of its host in 11 to 16 months.** Medium: one slope from two builds.
4. **The audit nears the usage limit that already stopped one.** Medium: three audits.
5. **An unpinned package runs beside a write token every week.** High on the fact, low on the likelihood.
6. **A dead scheduler tells nobody.** Known since yesterday, patch waiting. The 72 h gap is the evidence to apply it.
7. **Twice-read claims cost up to 10% of a fire for few defects.** Medium.

## Proposals

| # | Change | Replaces or removes | Cost | What it could break | The one test |
|---|---|---|---|---|---|
| P1 | The merge workflow runs the gate of `main` (not of the branch) over the branch, and merges only on exit 0 | The unconditional merge, and the second gate run after a sync (`publish_run.py:619`) | About 1.5 minutes a merge (2 for a branch without a run id, `--all`), no tokens. An operator patch, and an option in the gate to read another tree | A slow or wrong gate holds back a publication. A change to the gate itself is judged by the old gate | Replay the last 30 merged branches: all must pass |
| P2 | Correct `operating.md:45` and `operator-patches.md:23`. The operator decides whether `main` accepts updates only from Actions | Two false statements | Minutes. The rule needs a bypass for the Actions token | `source-health.yml` and the CVE watch push directly | Read the rules again through the API, then start `source-health` by hand |
| P3 | Serve the analytics script from the site with a hash, or switch analytics off (`provider: "none"`) | The outside script host in the page policy | An hour, no tokens | Page counts stop if the vendor changes its endpoint | Build, open a page, see one counted view |
| P4 | `source-health.yml` installs from `tools/requirements.txt` | The unpinned line 67 | One line in the workflow patch that waits anyway | Nothing known | One manual run ends green |
| P5 | Entities with one entry get a row in the index that links to the entry, not a page | 3,235 pages, 118 MB, 31% of the site | About a day. Old addresses need a redirect or stay as small stubs | Links from outside, the STIX and search links to those pages | Scratch build: size, and every internal link resolves |
| P6 | Post-fix passes skip claims with two correct readings and unchanged text | The `2+` rows of the class sweep and of remediated entries | Less: up to 4.40 USD a fire | Up to 0.85 defects a fire stay for the confirmation | Five fires, then count what the confirmation and the audit find in skipped claims |

P1 does not stop an agent that was taken over from writing plausible false text. It stops a broken or skipped gate, and it makes the gate's result independent of the agent.

**Question to the operator.** Should a fire still merge changes to `tools/`, `site/`, `prompts/` or `.claude/` unattended? Today it may (11 of 83 runs did). Holding such changes for a look closes the widest path from a hostile page to the site. The price is that a tool repair waits for you. This touches the standing order on routine fixes, so I only ask.

## What I could not test

- The branch limits of the routine's token, and GitHub's reaction above 1 GB.
- Who pushed the workflow changes of 09-30.
- An advisory written by a real fire, and so its true cost.
- The quality of the defects lost by P6. I counted them and did not read them.
- P1 as a replay. I only measured the gate's run time.
- USD figures against a bill.
- Costs of post-fix passes by claim class: the split by claim count is an assumption.
- The reduced site build skipped one registry check in the scratch copy, because relations pointed at removed entries.
