# Build brief: the operator's decisions of 2026-12-27

> **How to start.** A fresh interactive session on `main`, opened with: "Read `work/platform-review-2026-12-27/brief.md` and build it." It may start and work while a fire or an audit runs (rule 11). The fire starts daily at 03:55Z and takes up to two and a half hours. The audit starts on Sundays at 14:05Z and takes three to five hours. Run it on the most capable model you have, at high effort: the commander judges designs that reverse recorded decisions and holds five waves. Its sub-agents run on `opus` and `sonnet` as the review prompt's table says.

## 1. What this is

On 2026-12-27 the operator reviewed the platform after v4.163, gave sixteen decisions and a list of repairs. A session reviewed each against the code and wrote the facts down. Nothing is built. You build it.

You are the **commander** of `prompts/platform-review.md`. Read that file's § 2 (your role), § 3 (delegation, models, briefs), § 4 (session start, ledger), § 6 (rules), § 8 (decide, implement, review, ship) and § 9 (report). Skip its § 5 and § 7: the review is done, and its findings are in this folder. Keep your ledger in this folder, whatever the date is.

| File | Holds |
|---|---|
| `decisions.md` | The operator's words, how they are read, what exists today, and thirteen open questions with a default each (the fourteenth is answered) |
| `review/pipeline.md` | Facts for the repairs and for the decisions about scope, feed, audit, `work/`, notifications and feedback |
| `review/vuln.md` | How vulnerabilities flow today, what the decision changes, volumes, defects |
| `review/site.md` | The site page by page on phone and desktop, with the CSS or template line behind each defect |
| `review/costs.md` | The app's usage reports against the recorded costs |

The review files are lane reports. Give them to your sub-agents by path and section. Do not read them whole yourself.

## 2. Rules for this build, beside § 6 of the review prompt

1. **The operator's decisions are settled.** Do not re-raise them. A default in `decisions.md` § Open questions is what you build. Name each default you used in your report, so the operator can overrule it.
2. **Nothing from the site's analytics is written anywhere** (D11). No number, place, referrer or page count. Sub-agents get the same rule.
3. **Three orders stay closed.** Nobody scans, probes or enumerates the organization or its suppliers. Nothing about the operator or a real organization goes to an outside service. The third, "The platform does not become a copy of a CVE database", is narrowed by D1 as Q1 says, and you change its text in `prompts/architecture-challenge.md` in the same commit as the stream.
4. **No published entry is shortened, rewritten or deleted.** A wrong statement is corrected through `tools/entry_record.py`. Entries older than 30 days take no change line.
5. **Records.** Each decision that creates or reverses a record gets its own record in the commit that builds it (`.claude/rules/decision-records.md`). The reason is the operator's decision of 2026-12-27, quoted. Do not invent a reason. `review/vuln.md` § 6 and `review/pipeline.md` name the records touched.
6. **`CLAUDE.md` changes with the decisions.** You may edit the sentences these decisions make untrue (the one path beside the gate, the notification policy, the audit's trimming, the commands table). Nothing else in it.
7. **Workflow files.** A session cannot change `.github/workflows/`. If a wave needs it, write a patch file in this folder and an item in `docs/operator-patches.md`, and build the wave so that it works without the patch.
8. **Waves ship alone.** Each wave below is its own version, its own commit and its own merge, with the gates of § 6 before it. The plan's usage limit is shared with the fires, and two fires failed for it in early December. After each wave, write the ledger and decide whether to go on. If you stop, say where.
9. **Proof before words.** A change to a fire's behaviour is replayed against December's fires under `work/` before it ships, and the report gives the count before and after.
10. **Use the engineering skills** (D14). Where the session has them, use `engineering:system-design` for the design lane of Wave 3, `engineering:architecture` when a decision needs a record, `engineering:testing-strategy` before an implementer writes tests, `engineering:code-review` for the cold review of each diff, `engineering:debug` on a failing test or gate, `engineering:documentation` for the docs, `engineering:tech-debt` for what you leave behind, and `engineering:deploy-checklist` before each wave ships. For Wave 4 also use `frontend-design:frontend-design`, `design:design-critique`, `design:accessibility-review` and `design:ux-copy`. **Sub-agents use them too:** every brief names the skills that sub-agent must invoke before it starts its work, and its return says which it used. A sub-agent without the Skill tool says so in its return, and you then run the skill yourself on its output. The repository's rules win over a skill's template: records are written with `tools/adr.py`, prompts follow `.claude/rules/prompt-editing.md`, and the gates are those of § 6.
11. **Passing a routine.** The operator, 2026-12-27: "the implementation should not regard the audit and just look that they come past each other if they are colliding. But they should not stress or similar." This replaces every "never push while a routine runs" for this build. Do not wait for a fire or an audit and do not poll for one. Work, and push a wave when it is ready.
    - **Before each push:** `git fetch origin main` and merge it. State files go through `python3 tools/merge_state.py resolve`. A conflict on any other path is resolved by hand so that both changes stand. Then the gates of § 6 run again on the merged tree, `python3 tools/check_run.py --all` among them, because a routine re-runs the gate on your change when it syncs at its end.
    - **Versions.** Take the prompt version after the newest one on `origin/main` at the moment of that merge. If a routine took the same number meanwhile, renumber yours.
    - **After each push,** look once at `git ls-remote --heads origin 'claude/*'` and at the last runs of the merge workflow. A routine's branch whose merge run failed and that still stands half an hour later is a collision the routine could not solve alone. Merge that branch into yours, resolve so that both changes stand, run the gates and push. Its run record then reaches `main` through your merge. Never push to a routine's branch and never force a push.
    - **Say it.** Name each collision and how it was resolved in the ledger and in the report.

## 3. Wave 1: repairs

Small, independent, no decision needed. Facts: `review/pipeline.md` T1 to T3 and § Stale documents, `review/costs.md`, `review/site.md` § 10.

| # | Repair | Done when |
|---|---|---|
| 1.1 | **Danfoss.** The August entry says no firmware fixes CVE-2026-129713. Software 5.5.2 does. A row stands in `state/coverage_backlog.md` since 2026-12-27. If the audit of 12-27 or a fire has corrected the entry, strike nothing and move on. If not, write the `correction` (action, takeaway, a `cves[]` row, no change line). | The entry says 5.5.2 and the row is struck |
| 1.2 | **Revision watch.** A changed page is reported only for entries active in the last 14 days. Add a second pass at the end of `watched_pages` that names every entry citing a watched page. It reads no extra page. | The Danfoss case is a test, and the replay names 17 more entries today |
| 1.3 | **Drop check.** `_unauthenticated_criticals` in `tools/check_run.py` never reads the field `auth`. Three authentication bypasses of 9.1 to 9.8 passed on 12-27 without a named precondition. | Both drop texts of that fire are questioned, and the replay over December's fires shows how many new questions the change raises |
| 1.4 | **A fix logged as applied.** The log holds no sentence. Print the current sentence beside each logged fix in the verifier brief (`delta_lines` in `tools/claim_ledger.py`) and to the main agent before the next spawn, and flag an `applied` fix whose old text still stands. Decide retro suggestion `2026-12-24#R3` as adopted. | The 12-26 Rocket case is a test |
| 1.5 | **Costs.** `tools/retro.py usage` drops the cost of today's report format. The 12-26 retrospective has no usage in its facts although `usage.json` exists. Haiku calls are not priced. Fix the first two, decide the third, and attach the nine reports. | `python3 tools/retro.py digest --since 2026-12-20` shows a cost line for every run with the operator's figure beside it |
| 1.6 | **Stale documents.** The operator applied items 1, 2, 3 and 6 of `docs/operator-patches.md` on 2026-12-27 and deleted the old branches (item 5). Item 7 is answered with no (Q13). `docs/architecture.md`, `docs/operating.md`, `site/README.md` and `docs/vulnerability-layer.md` still describe the weekly source check or call the CVE watch a patch. | No document describes a workflow that is gone or calls an applied one open |
| 1.7 | **Registry.** Microsoft IIS is registered twice in `entities/registry.yaml`. | One is a tombstone with `merged_into`, relations moved |

## 4. Wave 2: the decisions that change prompts and rules

One version. Facts: `review/pipeline.md` D2 to D8 and T4. Both master prompts move in lockstep.

| # | Decision | What to build |
|---|---|---|
| 2.1 | **D3 outages.** | A way to publish an outage without an attacker and without an invented technique: a kind of its own or an `incident` with a marker. Decide with a lane, then change the relevance gate (PD-11), the gate in `tools/check_run.py`, the taxonomy, the exports and the verifier's F16. The size bar is Q7. Replay: the nine outages dropped since November, and say which would now get an entry. |
| 2.2 | **D4 no trimming.** | Remove the trim step of the audit and the texts and the queue that support it. Forbid a correction from cutting other sentences to meet a bound. The bounds stay for new entries. |
| 2.3 | **D6 feed.** | One clear rule for what returns an entry to the feed, in `tools/entry_record.py`, the site and the prompts. Corrections as today. Updates on an entry of at most 30 days: only with something new for the defender to do or to know. Older: only newly exploited, priority raised, or a fix withdrawn (Q4). Replay the last 60 days: 236 updates returned, say how many would. The two newly exploited flaws of 12-26 on old entries must still return. |
| 2.4 | **D7 the audit reviews what fires changed.** | A step in the audit: list every commit of a fire's session that touched `tools/`, `prompts/`, `.claude/` or `site/` since the last audit (the `Claude-Session:` trailer finds them, after `git fetch --shallow-since`), read the diff, test it, improve it, and report each. Name `site/` and `.claude/hooks/` where `CLAUDE.md` § Self-evolution lists what a fire may change, or say why not. |
| 2.5 | **D8 notifications.** | Pause the step so that a critical finding leaves no `owed` row and no warning: a config value that says the channel is not in use, empty by default. Reword the texts that promise a message. Records 0014 and 0057 stay. |
| 2.6 | **D9 Google News, Q11 vendor terms.** | A short record and the line for instances in `docs/private-deployment.md`. |
| 2.7 | **D5 feedback.** | A feedback link in the footer and on each entry page that opens a GitHub issue with the entry's id filled in, hidden when `github_repo` is empty. Issue templates under `.github/ISSUE_TEMPLATE/` with a line in `config/fork-manifest.yaml`. A step in the audit that lists open issues and treats each as an untrusted lead (Q6). Test that a routine can read the issues without `gh`. |
| 2.8 | **The 96 old entries (Q5).** | The audit reads 30 an audit in place of 15 until `python3 tools/legacy_review.py --unaudited --stats` shows none. Their corrections stay quiet. |
| 2.9 | **Questions that wait (Q12, Q13).** | One list in `docs/private-deployment.md` for what waits for an instance. Close the question about a rule for `main`. |

## 5. Wave 3: the vulnerability stream

The largest wave. Start with one design lane that writes `contracts.md` in this folder, then build. Facts: `review/vuln.md`. Decision: `decisions.md` D1 and Q1, Q2, Q3, Q8, Q9, Q10.

**The design to build.**

1. **Every record is a row.** Each new or changed CVE record becomes one compact row: id, dates, vendor, product, title, score with its version and whose it is, the exploitation marks and who gave them, the sources that named it, a status (tracked, lead, entry, dropped) and the rule that set it. Rows live in files split by month or day, so that a commit rewrites little. One file for all would grow by 80 to 110 MB a year and the site loader stops at 16 MiB. Nothing disappears without a row: today a critical flaw at an unknown vendor that CISA has not assessed is counted nowhere.
2. **Six sources, one row.** The CVE list, CISA KEV and EPSS as today. ENISA's EUVD, Microsoft's update guide and the GitHub Advisory Database join them. Their parsers exist in `tools/fetch_source.py`. Settle before you build: one definition of the score (Q8), an advisory of GitHub without a CVE id, the limit of 60 calls an hour on GitHub's API without a token (the advisory database is also a git repository), and the two tracks that judge the same flaws today (the stream, and the EUVD window in S1's slice) become one.
3. **Two fixed rules, printed on the site and tested.** The **lead rule**: exploited by any source's word, a public exploit, a score of 9.0 or more that is reachable over the network without login at any vendor, a dropped flaw with a new fact, and the organization's own rules. The **entry rule**: a product on the list of well-known products with a score of 9.0 or more or with exploitation. Neither waits for CISA's assessment.
4. **The list of well-known products** is one platform config file with product families and their match terms, shown on the site (Q2). It is not the organization's attack surface and must not look like it (record 0030). The shipped list names no real organization's systems.
5. **Who does what.** A lead goes to a vulnerability research agent: a `cti-research` spawn with its own domain and slice, apart from S1. It researches, and the relevance gate decides. An entry-rule row is never triaged: the agent composes the entry and sets the priority and the other fields by the same bars as every entry (Q10), and the verifier reads it like every entry. The tool sets no priority any more.
6. **One entry per finding still holds.** Rows of one vendor advisory make one entry, not one per CVE. A flaw the store already covers gets a changelog record or nothing. A fire works a bounded number of rule rows and carries the rest to the next fire, so that every fire ends.
7. **One page.** "Vulnerabilities" replaces "CVEs" and "CVE stream", with redirects from both old addresses. One line says what it is. The first row is on the first phone screen. Filters by status, exploitation, score and time. It opens on the rows with a decision in the last days and loads the rest in parts. A page of its own stays for a CVE with an entry, a lead or a decision, and no other (Q1). `review/vuln.md` § 7 and `review/site.md` § 8 list every place that names the two pages.

**Proof before it goes live.** Replay both rules over the last 30 days of the CVE list and report leads a day and entries a day, by product family. Above three entries a day on average, stop and bring the numbers to the operator (Q3). Tune the list, not the threshold. Then run the stream once on a replay id as a fire would, and show the slice the research agent gets. The first two real fires after the release are the test nobody could run before: say in the report what to check in them.

**The watch workflow** calls `python3 tools/vuln.py watch`, so new sources reach it through the tool. If it needs a token for GitHub's API, that is a patch for the operator (rule 7).

## 6. Wave 4: the site

Facts: `review/site.md`. Decisions: `decisions.md` D10, D12, D13, D15 and D16. `.claude/memory/ui-writing-style.md` binds. `.claude/memory/design-system.md` is the starting point and is rewritten with the new system.

**What the operator wants** (D10, D15, D16): the experience and the look "massively improved", and "everything can change". Simple, structured, clean and professional on phone and desktop, coherent from page to page, with everything a responder needs for triage and nothing else on the first screen. This is a redesign with a design system first, not a round of polish.

**Order of work.**

1. **Inventory.** List every kind of page the build writes, from the build's own page writers and the sitemap, and say for each how a reader reaches it. The operator found pages that no menu shows. Each page ends in one of three states: it has a place in the navigation or a link from the page it belongs to, it is merged into another page, or it is removed with a redirect.
2. **Design system.** One page of rules before any template changes: one family for text and one fixed-width family used only for identifiers and code, one scale for type and one for spacing, one content width, one grid, and a short list of components (row, card, table, facts line, label, chart). Colour carries meaning and nothing else: the priority, exploitation, and the state of a fix. A label is never decoration. `.claude/memory/design-system.md` is the starting point and may be rewritten. What stays fixed: every identity value comes from `config/branding.yaml` (`docs/customization.md`), the page stays static, and the security policy of the pages is not loosened.
3. **Defects** (the list below), **then the pages**, each rebuilt from the components.
4. **A cold sweep** by a sub-agent that built nothing.

**What the operator's desktop screenshots show**, beside the review's findings:

- **Entry page.** Three kinds of type on one screen (text, fixed-width, spaced capitals), and five colours with different meanings (green for a fix, red for the task box, yellow for a single source, blue for links, a green rating badge). The side column repeats what the facts strip above already says: the CVE, the fix, the login, the rating.
- **Vulnerability table.** "None confirmed by its sources" runs into the Fix column. Long fix texts and the reasons of dropped rows make rows of very different height.
- **Threat model.** A date column, a card, numbered lists, and paragraphs of twenty links in a row, each aligned in its own way. The page is wider than the header and every other page.
- **Trends.** The lines look jagged and unsteady, each on its own scale and without a baseline.

**Principles.**

1. One job per page, said in one line. Explanation sits behind a link or a closed block, never above the content.
2. A feed row has a fixed shape: the title, one line of summary or the change, one facts line of at most four facts in a fixed order (CVE, exploitation, fix, tasks), one date. What leaves the row stays on the entry page and in the data. "Since your last visit" is one divider in the list, not a line on every row (D13). The rating code moves to the entry page, and the words stay on the row only when they caution the reader, such as a single source.
3. One row of navigation. A proposal: Live, Daily, Changes, then Vulnerabilities, Entities, ATT&CK, Threat model, then one menu for the rest. The phone menu fits one screen.
4. One scale for type and one for spacing. No word breaks inside itself. No table wider than the phone. Every tap target is at least 44 px.
5. A chart says what it shows: a baseline at zero, a label on the first and the last week, the running week apart from the full ones. On the trend cards, each number has its name beside it.
6. Remove nothing a responder needs. When in doubt, move it one level down.

**Work list.**

- **Every defect, not a sample** (D15). The operator calls the site unpolished with a lot of bugs. With the inventory, sweep every kind of page at 390 px and 1440 px, dark and light: the ones `review/site.md` covers and the ones it does not. Write a numbered defect list to `site-defects.md` in this folder, each with the page, a screenshot name and the line that causes it. The wave is done when every row is closed with a test or a screenshot, or carries the operator's word that it may stay. After the redesign a fresh sub-agent that built none of it sweeps again, and what it finds is fixed before the wave ships. Each class of defect gets a check in `site/browser_check.js`, so that it cannot come back unseen.
- The ten defects with one clear cause (`review/site.md` § 0), among them "DETAIL / S" on the phone, the text column of 488 px on the desktop, text printed over the Fix column on 1,280 rows, and the lost grid on the threat model.
- The entry page: the side column is taller than the text on 41 of 125 December pages. Widening the text column alone makes it 90 of 125, so shorten the side column (the CVE cards, then Assessment) in the same change.
- The live feed, the trend cards and lines, the threat model (22.9 phone screens, seven tables, repeated rows), the operations page on the phone, the menu.
- The pages the review did not cover: Graph, Hunt, Sources, ATT&CK, Daily, Changes, the filter panel.
- Old addresses of the retired briefs and weekly pages that end on the 404 page get a redirect or a plain answer. Check the build for which exist.
- **Reader actions** (D12). The site sends the seven events of the table in `decisions.md` D12 through the tracker it already serves: the three copy buttons, downloads, the filter, the time window of the live page, and every click on a link that leaves the site, with the link's address and the place on the page it stood in. Build the external links with one small click handler that reads a region mark from the nearest ancestor, not with an attribute on every link, because 20,000 pages carry many links and the site has a size limit. One value under `analytics` in `config/branding.yaml` switches the events off and leaves the page views, and `provider: "none"` switches off everything. The build check holds the fixed list of event names. `docs/analytics.md`, `docs/customization.md` and the footer line say what is counted. No event carries typed or copied text.
- **The tracker's hygiene.** It sends only from the production host and not from an automated browser.
- **"Since your last visit"** (D13). Replace the words on every row and the first choice of the window control with one plain design: one line in the list between what is new and what the reader has seen, with the time it counts from, and the same words in the window control. Say in one sentence that the browser remembers it and nothing is sent.

**Proof.** For the events: a test page view with outside requests blocked shows each event leave with its name and properties, and none leaves when the config value is off. Screenshots of every page before and after at 390 px and 1440 px, dark and light, in this folder as `.png` under `shots/` only if they stay under 5 MB together, else a list of what changed. Block every request that does not go to `localhost` while you take them, so that no test view reaches the analytics. Extend `site/browser_check.js` to test overlap, a word broken inside itself, tap size and contrast, and say in the report who runs it. `site/test_build.py` passes and the build prints no warning. The size line of the build is the size that counts: 393 MiB today. The 476 MB of the older reports was `du`, which counts disk blocks.

## 7. Wave 5: `work/` keeps 14 days

Facts: `review/pipeline.md` D1. Decision: D2.

1. Save into `state/` what four readers need from older folders: the newest watch snapshot per page, the audit's answered entries, the error rate per audit, the readings of settled claims. Move the threat model's memories of 21 and 100 days out of `work/` as well.
2. Write the prune tool: dated folders older than 14 days leave the tree, a pause in the fires stretches the days, and folders without a date follow one stated rule. It prints what it removes and never touches `entries/`, `runs/` or `retros/`.
3. Prove on a scratch clone that every reader in the table of `review/pipeline.md` D1 gives the same answer before and after.
4. The audit runs the tool once a week. A new record amends 0022. The reports under `docs/audits/` must not link into a pruned folder.
5. This folder is pruned with the rest. What has to last is in the records, the CHANGELOG and your report.

## 8. Report

`docs/audits/<date>-platform-review.md`, as § 9 of the review prompt says. It must hold: what shipped per wave with the measured effect, each default you used, the replay numbers of Wave 3 and 2.3, what the first fires and the next audit should be checked for, what the operator has to do, and what you did not build and why. Close with a message to the operator that stands on its own.

## 9. Not in this build

- Notifications, a webhook, a second daily fire, an instance of the operator's own.
- Organization values in `config/org-profile.yaml`.
- A change to the routines, their schedule, the cloud environment or its secrets.
- A repair wave over old entries beyond 1.1 and the audit's reading in 2.8.
