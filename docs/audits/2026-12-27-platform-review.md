# Platform review: 2026-12-27 (the operator's decisions built)

**Base:** `290aef22d` (v4.163) · **Shipped:** v4.164 to v4.169, the site redesign and the documents, each as its own commit on `main` · **Input:** the operator's decisions of 2026-12-27 (D1 to D31) · **Evidence:** this report states its numbers itself. The working files lie under `work/platform-review-2026-12-27/` and leave the tree after 14 days (record 0077).

You gave 31 decisions in one day. All of them are built or carry a reason below. Three things wait for you (§ 6): one pull request, a few settings on GitHub, and the search engine setup.

## 1. What shipped

| Wave | Version | Commit on `main` | What it is |
|---|---|---|---|
| 1 Repairs | v4.164 | `cce7d452a` | Six repairs to tools and documents |
| 2 Decisions | v4.165 | `2fa6ea328` | Outages, no trimming, the feed rule for old entries, fire changes reviewed, reader issues |
| 3 Vulnerability stream | v4.166 | `34380693a` | A row for every new and changed CVE, rules in a config file, the attack surface replaces the watchlist |
| Tracker gate | none | `f8afd58c6` | The page view waits for a person, seven reader events (record 0076) |
| Row titles | none | `be58bb107` | 6,528 stored titles of CVE rows remade |
| 5 `work/` keeps 14 days | v4.167 | `e179db0c8` | The prune tool, the state saves, the audit's step (record 0077) |
| Security review, parts 1 to 3 | v4.168 | `ccefbb9fa` | Who can publish, untrusted text, the GitHub setup |
| Legacy cleanup | v4.169 | `b755c541e` | Old forms out of tools, prompts and documents (record 0078) |
| 4 Site | none | `80e9e8892` | The redesign, its security review, no redirect (records 0079 to 0081) |
| 7 README and documents | none | `1e59bc6e6` | Two layers: a short README, an index, the deep dives |

`git merge-base --is-ancestor <commit> origin/main` was true for each after its push. No wave was pushed to `main` directly, and no push was forced.

### Wave 1: repairs (v4.164)

| Item | Measured effect |
|---|---|
| Revision watch, second pass | 17 more entries named on the store of that day, 0 extra pages read |
| The drop check reads `auth` | December replay: 23 questioned drop lines before, 26 after, over 35 work folders |
| A fix logged as applied is checked | 74 of 1,994 applied fixes of December flagged, 3 of 4 known unmade fixes caught |
| Costs | The cost line stands on 9 of 9 runs since 12-20 (8 before). The estimate lies 2 to 5 percent under your own figure |
| Stale documents | Seven documents no longer describe a workflow that is gone |
| Microsoft IIS twice in the registry | One key is a tombstone, `product:microsoft-iis` is canonical |
| The Danfoss correction | **Deferred**, see § 5 |

### Wave 2: decisions (v4.165)

| Decision | What was built | Measured effect |
|---|---|---|
| D3 outages | `kind: outage`, always without techniques, check `outage-form`, record 0065 | Replay: nine drop lines of the past are five events, three would get an entry |
| D4 no trimming | The trim step and its queue are gone, record 0066 | No internal record shortens a published analysis |
| D6 feed rule | An entry older than 30 days returns only when newly exploited, raised in priority or its fix is withdrawn, record 0067 | Replay over 60 days: 236 returns, 51 of them on entries older than 30 days, 19 under the rule. Forminator and Elementor Pro still return |
| D7 fire changes | `tools/fire_changes.py`, an audit step, record 0068 | 2 commits of fires since 12-20 listed at that time, 47 lines after v4.168 widened the paths |
| D8 notifications paused | With `deployment.notify` empty a fire records nothing | No `owed` row, no warning |
| D5 reader issues | Links on findings and the footer, three issue forms, `tools/reader_issues.py`, an audit step, record 0070 | You confirmed that the form opens with its template |
| D9 Google News and vendor terms | Record 0069 | A line in the deployment guide |
| The 96 old high and critical entries | `legacy_review.py --unaudited --next 30`, as two truth passes of 15 an audit | 96 open at that time |

### Wave 3: the vulnerability stream (v4.166)

`tools/vuln.py` keeps a row for every new and changed CVE from six public sources under `state/cves/`. The rules of `config/vulnerability-rules.yaml` decide what happens with each: an entry without triage, a lead, or nothing (D23, record 0072). Nothing about a product stands in a script. The attack surface of the profile replaces the watchlist (D24, record 0075).

**The replay on the shipped rules** (14 rules: 3 entry, 1 ignore, 10 lead):

| Window | CVEs that a rule admits | Findings | Without an entry in the store | The rule against the store's first entry | Leads a day |
|---|---|---|---|---|---|
| 11-27 to 12-27 | 36 | 25 | 0 | earlier for 9 (by one day), same day 6, later 10 | 28.7 |
| 10-28 to 11-27 | 21 | 17 | 0 | earlier for 4 (by one day), same day 1, later 12 | 28.9 |

"Later" holds entries that the fires published before exploitation was reported. The replay counts in whole days, and the watch reads three times a day. So the entry rule is the fast path you described (D28): it publishes what stands today, and later fires enrich it.

**How the rule got here.** As first built, a score of 9.0 and up made an entry: 85 findings and 33 new entries in 30 days. You ordered exploitation as the bar (D22): 34 findings and 7 new entries, 0.23 new entries a day against 1.10. A severe flaw that needs no login makes a lead, not an entry. **The option you may want:** a rule that also admits a score of 9.8 without a login at a well-known product. It is one rule in the config file. It was not built, because D22 says exploited.

**The seed.** 23,256 rows in 79 files (7.9 MB) for the 30 days before the build, from all six sources. It admitted nothing (D22: no entries for past vulnerabilities).

### The tracker gate and the reader events (record 0076)

The page view is sent only on the production host, never under automation, and only after a person moves, scrolls or presses a key. Seven events report what a reader does: three copy buttons, downloads, the filter, the time window, and a click on an outside link with the place on the page it stood in. Words a reader types are never sent. Two switches under `analytics` in `config/branding.yaml` turn the events or the wait off. `node site/browser_check.js site/_site --tracker` proves each event once, with every outside request blocked: 48 passed, 0 failed. By your order nothing from the analytics itself stands in this repository.

### Wave 5: `work/` keeps 14 days (v4.167)

`tools/prune_work.py` lists by default and changes nothing. `--save` first keeps in `state/` what later fires and audits need. The dry run on that day: 285 folders with 547.4 MB would leave, 23 stay. **Nothing was pruned by this build.** The first prune is the next audit's step.

### The security review (v4.168, and the site in Wave 4)

You ordered a review of everything (D27) and allowed its findings to be fixed (D29). `docs/security.md` is the result, with `SECURITY.md` for reporters.

Fixed, each with a test that fails on the old code:

- `publish_run.py push` reads the commits that were never pushed, and their messages, for the values of the container's key variables. A key that a later commit took out no longer leaves with the first one.
- A push that a rule of GitHub refuses stops at once with its own exit code and prints the way out that keeps the run record.
- `fire_changes.py` lists `config/`, `.github/` and `CLAUDE.md`, merges with a change of their own, and the committer.
- A CVE record's link takes plain URL characters only, and a record's day must be a real day. Of 12,399 stored links and 70,007 days the new patterns refuse none.
- The prompts and both agent definitions name every outside text as data, order single quotes around an address from outside, and forbid a fire to change `.github/`.
- The site: one page policy that starts from `default-src 'none'`, with no inline style, handler or frame. The build stops on a page that breaks it. Six smaller faults are fixed (an address written unescaped by the graph script, two addresses that broke scripts, control characters that stopped the build or broke four feeds, a run id that could have overwritten the landing page, formula cells in `cves.csv`, search words in a referrer). No text of the store ran as code on a page, before or after.

**Open, and you should know it:**

- **A session's token can change a workflow file.** Two commits in the history did so from cloud sessions. Path rules that would stop it exist only for private repositories. What stands against it: the prompt forbids it, `fire_changes.py` lists `.github/` for the audit, and the settings of § 6 shrink what a workflow's own token may do.
- **Other sites can frame the pages.** GitHub Pages sends no header that forbids it. The pages hold no form and no account, so the harm is small.
- **Prompt injection from a source page** cannot be closed, only bounded. `docs/security.md` § "Untrusted text" says what bounds it: data is never an instruction, the verifier reads cold, a fire cannot notify or publish outside its branch, and the gate and the audit read what a fire changed.

### The legacy cleanup (v4.169)

You ordered that nothing legacy stays (D30, D31). 101 files, about 2,400 lines removed.

- `JINA_API_KEY` is gone, `JINA_API_KEYS` is the one variable. A container that sets only the old one is told so once.
- The re-verification queue of `tools/legacy_review.py` is gone. The 306 rows stay, because the label "not re-verified" on those entries is read from them.
- The reader of the old `watchlist` section is gone. A profile whose `watchlist` still holds a row is an error that says where the rows belong (record 0078). **An instance moves its rows before it pulls.**
- The weekly routine's notes, the gate rules for run records from before 2026-08-28, and about 800 version tags in the tools are gone.
- Acknowledged old warnings fell from 30 to 16.

**A defect caught before it shipped:** the cleanup told old run records apart by `prompt_version`, a field the fire types itself. A mistyped version on a new record would have switched the gate off for it. The cold review found it. The era now comes from the day in the run id.

### Wave 4: the site

| | Before | After |
|---|---|---|
| Files | 20,267 | 15,078 |
| Size | 402.3 MiB | 283.7 MiB |
| Files that only send a reader on | 5,186 | 0 |
| Stylesheets | 2 | 1 |
| Checks of `site/browser_check.js` on the whole site | 132 | 4,085 |

- Every page is built from one set of components and one stylesheet (record 0079). One scale for type and spacing, one content width. Colour stands only for the priority, exploitation and the state of a fix.
- No redirect (D31, record 0080). An old address answers with the not-found page, which offers the search and the main pages. The build stops if a page tries to send a reader on, and warns about a link to a missing page.
- The reader's own watch list is gone (D25, record 0081). "Since your last visit" is one divider in the list (D13). The GitHub star stays, and the build writes its count, so no reader's browser asks GitHub (D26).
- The first line of the live page says what the site is, for whom, and that it is a demo setup (D20). The text comes from `config/branding.yaml`, and a new instance starts with it empty.
- No page states a schedule. Operations counts research runs and audits.
- Search engines (D21): title, description, canonical address and structured data for each kind of page, thin pages out of the index and the sitemap, and `llms.txt` and `robots.txt` name the repository for bulk access.

**Two sweeps of every kind of page.** The first listed 278 defects from pictures at 390 px and 1,440 px, dark and light: 264 closed, 10 gone with their page, 4 decided to stay (§ 4). After the redesign an agent that had built nothing swept again and found 51 more, 13 of them serious: a filter restored from the address showed as on and filtered nothing, 1,357 CVE pages named the KEV catalogue for a CVE that is not in it, a page of a name could show another finding's task. All 51 are fixed, each with a test.

**Who runs the browser check.** No workflow does: it needs a browser, which the deploy job does not install. Whoever changes a template, the stylesheet or a script runs it on a fresh build before the push. `site/README.md` says so.

### Wave 7: the README and the documents

You asked for two layers (D20): a light overview first, and deep dives for whoever wants to know what runs where.

| File | Lines before | After | What it is now |
|---|---|---|---|
| `README.md` | 199 | 60 | Layer one: what this is, that an AI writes it, seven plain steps, that it is a demo setup anyone can make their own, where to read |
| `docs/README.md` | new | 66 | The index: "Start here" and the deep dives, by what a reader wants to do |
| `docs/architecture.md` | 447 | 651 | Layer two: one run step by step, the files of a run, the audit, the stream, the publish chain, the life of a source, every directory |
| `docs/routines.md` | 128 | 95 | Without what the README and the architecture document now hold |

Corrected as no longer true, in nine more documents: that the README becomes the About page, redirects from `/stream/` and `/cves/`, windows of 6 and 12 hours on the live page, parts of a finding page that are gone, four workflows where there are five, the old Operations dashboard, and theme values that no page reads. 397 relative links and anchors were checked, none is broken. 33 quoted commands parse, and the 9 tools they name answer `--help`.

The site lists the documents on its About page, so `docs/README.md` gets no page of its own, and a link to it leads to that list.

## 2. Defaults used

You answered many questions during the day. Where you did not, the build took a default. Each can be overruled with one sentence.

| Topic | Default taken |
|---|---|
| "Withdrawn" fix (D6) | Includes a fix reissued under the same number |
| "Critical service" for an outage (D3) | One in the home region. "Reached the public" means use lost or an official warning, not press coverage |
| An outage of priority critical | No gate rule against it and no extra word bound |
| An old entry and an organization's own advisory | A record that adds a `rule_advisory` id may return an entry older than 30 days to the feed |
| Order of rule actions | `entry`, then `ignore`, then `lead` |
| The product list | The audit corrects only a spelling after a replay. A new product, a removed one or another mark stays with you |
| GitHub advisories in a fire | The cloud container cannot reach that API. A fire reports it without an alarm, and the watch on GitHub's runners reads it |
| Legacy, question 1 | The old `watchlist` reader, the `deployment.visibility` error and `history --backfill` go |
| Legacy, question 3 | Run records from before 2026-08-28 are checked for structure only |
| Legacy, question 5 | `data/cve-stream.json` goes |
| Old `/brief/`, `/briefs/`, `/weekly/` addresses | No page for them. They answered not found before the build too |
| Site: links | Text colour with an underline |
| Site: navigation | Hunt in the main row, the filter of the live page closed until a reader opens it |
| Site: tasks | Before the facts on the desktop too |
| Site: the AI notice | Cannot be closed |
| Site: what was removed from pages | The side column of a finding, the heat map, ring and pager on Operations, registry notes on pages of names, fetch notes on source pages. The second sweep judged each as rightly gone. It asked for three things back, and they are back: findings of a name in order of news, an actor's other names, findings 3 to 5 of a threat model row |
| The site wave's version | None, because it changes no prompt |

## 3. What the first fires and the next audit should be checked for

No fire and no audit has run on the tree as it stands now. These are the places where the build could only simulate.

1. **The stream in a real fire.** `vuln.py stream` in the cloud container, the due findings and the leads, and that S8 and S9 return. A trial in a scratch copy passed. The container's reach to `api.github.com` is not proven.
2. **The first prune** at the next audit: `prune_work.py --save`, then `--apply`. Check that `--unconfirmed-since` still names the older fires afterwards.
3. **State files in a real race.** `tools/merge_state.py` merged a branch from before the cleanup with one after it in a test. A fire and an audit pushing in the same minute have not met the new files.
4. **The push refusal** of v4.168 was simulated only.
5. **The single-run gate of `2026-12-27T0355Z-intel`** now WARNs `drop-reasons` on three Apinizer CVEs (9.8, no login, dropped on a generic phrase). That is the intended catch of Wave 1. The audit that gates that run decides the drop again.
6. **`python3 tools/vuln.py titles`** once more, if a fire wrote rows with the old code between the merges. 30 rows had cut titles at the last count.
7. **The retired entry keys.** A new entry with `horizon` or `weekly_section` FAILs. No general check for unknown keys exists.
8. **Two open notes of the stream's code review:** a waiting lead about an own product that a changed rule sets aside gets no end in the private history, and a record without a publication day counts as new (none of 235,695 cached states lacked one).
9. **The site after its first deploy:** the not-found page for an old address, the sitemap in the search console, and the browser check after the next change of a template.
10. **Old forms that stored state still has** and that the cleanup kept on purpose: 195 of 396 watched pages with an older snapshot form, 3,061 stored readings, `RATING_ENFORCED_FROM` for 265 entries, the ignored `publish` key of threat model records in four tool files. Each can go when its data has turned over.

## 4. Decided to stay

Four rows of the first defect list are not defects in the build's judgement. Say so if you see it otherwise.

| Row | What stays | Why |
|---|---|---|
| D-051 | Trends shows seven themes in two columns, so the seventh stands alone | A third column breaks the measure, and the order carries no meaning |
| D-073 | Titles of findings are longer than 60 characters | A headline says what happened. The site name is left out behind it |
| D-109 | A finding marks no item of the menu | It belongs to none, and it links its brief above the title |
| D-253 | A kind of technology on the threat model is plain text | It has no page of its own. Its findings are links |

Also for your word: the browser still remembers which tasks a reader ticked off (record 0081). By the reasoning of D25 that could go too. It was not removed, because you named only the watch list.

## 5. Not built, and why

| Item | Why | Condition |
|---|---|---|
| The Danfoss correction (item 1.1) | A changelog record needs the id of a run record, and a build session has none. The vendor page could not be re-read from this machine | The backlog row of 2026-12-27 stays open. The next fire or audit writes the record with a verifier pass |
| The browser check in a workflow | It needs a browser in the deploy job and several minutes for each deploy | You ask for it. It would be a new workflow file in a pull request |
| A rule for a score of 9.8 without a login | D22 says exploited | One rule in `config/vulnerability-rules.yaml` |
| Config keys without an effect | `charts:`, `logo.footer_mark`, `logo.footer_mark_text`, `site.footer_lede` and ten theme names in `config/branding.yaml` are read by no page since the redesign. The documentation lane found it at the end. Removing a key changes what an instance may hold in its file. `docs/customization.md` now names the keys that work | The next cleanup, with a clear error for an instance that still sets one |
| A `description` for each rule | All 14 rules hold `name`, `when` and `then` only. The page builds its words from `when` | You want other words on the page |
| Accounts or a list of the reader's own | D25 | The platform gets a server side for another reason |
| Tests on a real phone, with a screen reader, in Firefox and in Safari | Not possible from this machine. WebKit pictures were taken and looked at | Somebody looks |
| A header against framing | The host cannot send one | Another host |

## 6. What you have to do

1. **Merge pull request 13** (`workflow/time-limits-token-off-disk`). It holds three workflow changes: time limits for the merge, deploy and profile jobs, no token on disk during the site build, and no whole-file fallback in the merge workflow. It has not run on GitHub. Everything on `main` works before the merge.
2. **Check your credentials:** a second factor on the account, no old personal tokens, "Allow unrestricted branch pushes" off for the routine, and the Claude GitHub App limited to this repository. Look whether it has write access to workflows.
3. **Set the workflow token's default to read:**
   `gh api -X PUT repos/OwlsNightCatch/ctipilot/actions/permissions/workflow -f default_workflow_permissions=read -F can_approve_pull_request_reviews=false`
4. **Switch on secret scanning with push protection:**
   `gh api -X PATCH repos/OwlsNightCatch/ctipilot -f 'security_and_analysis[secret_scanning][status]=enabled' -f 'security_and_analysis[secret_scanning_push_protection][status]=enabled'`
5. **Ask for approval of every outside contributor's fork pull request:**
   `gh api -X PUT repos/OwlsNightCatch/ctipilot/actions/permissions/fork-pr-contributor-approval -f approval_policy=all_external_contributors`
6. **A ruleset on `gh-pages`** with "Restrict deletions" only.
7. **Try code scanning** on the repository. It is free for a public one.
8. **Search engines (D21):** add `ctipilot.ch` as a property in the Google Search Console and submit `https://ctipilot.ch/sitemap.xml`. For `www.ctipilot.ch` add a CNAME record to `owlsnightcatch.github.io` at your registrar.
9. **If an instance of yours still has a `watchlist` section** with rows, move them to `attack_surface` before it pulls v4.169.

## 7. How it was built and checked

A commander session split each wave into lanes for sub-agents, each with a written brief and disjoint files. Every wave was read by a fresh agent that had built nothing before it shipped. Those cold reviews found, among others: the gate switch by a mistyped version (cleanup), a false statement about GitHub in the security document, four defects in the stream's state handling, and the 51 site defects. All were fixed before the push of their wave.

The merged tree of the site wave showed three faults that neither side had alone, each fixed with a test before the push: two old changelog records name a field that left the schema, and two tests timed out on a machine with a browser, because the site's test now drives one.

Final gates on the tree of this report: see the commit message of this file, which quotes the output.

One incident: a sub-agent's cleanup deleted the shared scratch folder of all sessions on this machine. Nothing in the repository was touched. The briefs now order one scratch folder of the agent's own and no delete outside it.

## 8. Message to the operator

Everything you decided on 2026-12-27 is on `main`, in ten commits before this report and six prompt versions (v4.164 to v4.169).

**What changed for a reader.** The site is rebuilt from one set of components. It is a third smaller, has no redirect and no legacy page, says on its first line what it is and that it is a demo setup, and passes 4,085 browser checks from 320 px to 1,440 px. Two full sweeps found 329 defects in all. Every one is closed, except four that the build judged to be right as they are (§ 4).

**What changed for the pipeline.** Every new and changed CVE from six sources has a row. Rules in one config file decide what becomes an entry, a lead or nothing, and an exploited flaw in a well-known product is published without waiting for triage. Outages are a kind of their own. Old entries return to the feed only for a strong reason. Work folders leave after 14 days. The legacy of the weekly routine, the watchlist and the old key is gone.

**What changed for security.** One document says who can publish, where outside text goes and what is open. A key can no longer leave in an earlier commit, the gate cannot be switched off by a typing slip, and every page runs under one strict policy.

**What waits for you.** Merge pull request 13. Run the three `gh api` lines and the settings of § 6. Add the site to the Search Console. That is about fifteen minutes.

**What to watch.** No fire has run on this tree yet. The first fire shows whether the stream works in the cloud container, and the next audit makes the first prune (§ 3). The Danfoss correction is still owed by a fire or an audit.

**What I would decide next, in your place:** whether a score of 9.8 without a login should make an entry at a well-known product, and whether the browser check should run in a workflow.
