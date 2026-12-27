# Ledger: build of the operator's decisions of 2026-12-27

Commander session on the operator's machine, started 2026-12-27T09:50Z. Base: `origin/main` at `290aef22d` (prompt v4.163). Branch per wave from `origin/main`, name `claude/steady-heron-<id>`.

## Environment found at start

- Git over SSH works only through the operator's Terminal panel, not in the sandboxed shell. Fetch and push run there.
- `gh`: the keyring token is invalid. Needs `gh auth refresh -h github.com` from the operator. Blocks: a workflow pull request, reading merge workflow runs, the issue-read test of 2.7 through `gh`.
- Playwright is not installed (no module, no browsers). Blocks the browser checks of Wave 4. Reported to the operator before Wave 4.
- The sandbox refuses to bind a local port. `site/browser_check.js` cannot serve in the sandboxed shell.
- Skills of rule 10: all twelve are installed.
- Clock: 2026-12-27 is a Sunday. The audit starts 14:05Z. Rule 11 applies: do not wait, merge `main` before each push.

## Waves

| Wave | Version | Status | Commit | On main |
|---|---|---|---|---|
| 1 repairs | v4.164 | committed, pushing | (next line of notes) | |
| 2 prompts and rules | | pending | | |
| 3 vulnerability stream | | pending | | |
| 4 site | | pending | | |
| 5 work/ keeps 14 days | | pending | | |

## Items

| # | Item | Lane | Status | Evidence |
|---|---|---|---|---|
| 1.1 | Danfoss correction | w1-e | deferred | Not written by this session: a record needs a run id that resolves to a run record, and this session has none. An unresolved id WARNs in the store gate and FAILs the next fire that touches the entry (`tools/check_run.py` `check_entry_updates`). The vendor page could also not be re-read from this machine. Condition: the backlog row of 2026-12-27 stays open, and the next fire or audit writes the record with a verifier pass. Checked again at the end of the build. |
| 1.2 | Revision watch second pass | w1-a | shipped v4.164 | 17 more entries named on today's store, 0 extra pages, Danfoss is a test, 41/41. |
| 1.3 | Drop check reads `auth` | w1-b | shipped v4.164 | Apinizer drops questioned. December replay: 23 questions before, 26 after over 35 folders. 98/98. |
| 1.4 | Fix logged as applied | w1-c | shipped v4.164 | Rocket case is a test. December: 74 of 1,994 applied fixes flagged, 3 of 4 known unmade fixes caught. R3 adopted. 69/69. |
| 1.5 | Costs | w1-d | shipped v4.164 | Cost line 8 of 9 to 9 of 9 runs since 12-20, operator's figure beside each 0 to 9. Estimate 2 to 5 % under the operator's report. Haiku not priced: its calls are not in the transcripts. New drift WARN in `retro.py check`. |
| 1.6 | Stale documents | w1-f | shipped v4.164 | Seven documents. Grep proof in `lanes/w1-f.md`. |
| 1.7 | Registry: Microsoft IIS twice | w1-e | shipped v4.164 | `product:microsoft-internet-information-services` is a tombstone, `product:microsoft-iis` canonical. |
| 2.1 | D3 outages | | open | |
| 2.2 | D4 no trimming | | open | |
| 2.3 | D6 feed rule | | open | |
| 2.4 | D7 audit reviews fire changes | | open | |
| 2.5 | D8 notifications paused | | open | |
| 2.6 | D9 Google News, Q11 vendor terms | | open | |
| 2.7 | D5 feedback through issues | | open | |
| 2.8 | The 96 old entries, 30 an audit | | open | |
| 2.9 | Questions that wait | | open | |
| 3 | Vulnerability stream (design items 1 to 7, proof, watch) | | open | |
| 4 | Site redesign (inventory, system, defects, pages, events, last visit, cold sweep) | | open | |
| 5 | `work/` keeps 14 days (items 1 to 5) | | open | |
| R | Report `docs/audits/2026-12-27-platform-review.md` | | open | |

## Defaults used

(filled per wave)

## Collisions with routines

(none yet)

## Decisions and notes

- 2026-12-27T09:55Z: Wave 1 split into six lanes with disjoint files: a revision watch, b drop check, c applied fix, d costs, e Danfoss and registry, f documents.
- 2026-12-27T10:20Z: 1.1 deferred, reason in the item row. The lane's entry edit and backlog edit were restored with `git checkout`.
- Follow-ups for the Wave 1 fix round: `tools/check_run.py:561` names the weekly source-health action (gone). `tools/test_prompt_commands.py:210` fails on Python 3.13 (argparse prints choices without quotes). `.claude/memory/operator-directive-2026-12-26-cve-history-and-advisories.md:28` calls the CVE watch a patch. `.github/workflows/cve-watch.yml:11` comment names `source-health.yml` (operator's file, cosmetic, left).
- `gh` works again since the operator's refresh (10:15Z), through the Terminal panel only.
- 2026-12-27T10:35Z: 1.2 built (17 more entries named today, 0 extra pages, 41/41 tests). 1.4 built (75 of 1,994 applied fixes flagged over December, 3 of 4 known unmade fixes caught, 66/66 tests, R3 adopted). Deviation accepted in 1.4: the flag is "claim unchanged" or "logged date in no sentence", because the literal "old text still stands" hits 204 of 1,994.
- 2026-12-27T10:40Z: Wave 2 design decided from `lanes/w2-design.md`:
  - 2.1: a kind of its own, `kind: outage`, always `techniques: []`. Rejected: `incident` with a marker (about ten places read `incident` as an attack). Replay: nine drop lines are five events, three would get an entry (Microsoft 365, Schaffhausen emergency numbers, HUG), two not (Erding, Blackboard: security incidents).
  - Q7 reading: "critical service" is one in the home region. "Reached the public" is use lost or an official warning, not press coverage.
  - 2.3: up to 30 days as today. Older: only `exploited`, `priority` raised, or a new change kind `withdrawn`. Replay 60 days: 236 returned, 51 on entries older than 30 days, 19 after the rule. Forminator and Elementor Pro still return.
  - Q4 reading: "withdrawn" includes a fix reissued under the same number (the Cisco case of 2026-11-04).
  - The rule applies to records from its prompt version on. The site does not re-judge older records.
  - A record that adds a `rule_advisory` id may carry its line on an old entry (hiding an organization's own advisory is the worse error). Named in the report as a choice the operator may overrule.
  - `CLAUDE.md` gets the one clause in the changelog rule (brief rule 6).
- 2026-12-27T10:13Z: timestamps above this line were estimates and run about 25 minutes fast. From here they come from the clock.
- Wave 1 gates on the working tree: `check_run.py --all` 37 pass, 0 warn, 0 fail, 30 acknowledged. Compose, state and record checks clean. Site build 393.2 MiB, no warning. `site/test_build.py` passes, with the browser check run in the operator's Terminal panel (no browser starts inside the sandbox).
- Wave 1 cold review (`lanes/w1-review.md`): ship after fixes. Four fixes in `tools/claim_ledger.py` sent back to w1-c, one in `tools/check_run.py` to w1-b.
- For the report: the single-run gate of `2026-12-27T0355Z-intel` now WARNs `drop-reasons` (Apinizer). `--all` does not run that check. An audit that gates that run alone meets it and acknowledges it.
- Wave 3 design is in `contracts.md`. Decided from its § 12:
  - Replay (Q3): the entry rule gives 2.90 and 3.00 findings a day over two windows of 30 days, 1.43 and 1.50 of them new entries. Not above three, so the rule is built switched on. Final word after `vuln.py replay` on the built code: above 3.0 the rule ships off (`ENTRY_RULE_ON = False`) and the numbers go to the operator. Numbers and the browser lever told to the operator at once.
  - Deviation from the brief's wording: "a public exploit" makes a lead only at a well-known product. As worded it gives 71 and 66 leads a day against a bound of 30 a fire, so the queue would never empty. With the limit: 22.4 and 21.5 leads a day.
  - Accepted: the `mismatch` disposition, twelve families with "management", the names left out of the list (Linux kernel, RHEL, OpenShift, Xen, Android, SpamAssassin, Teams: with them 3.53 and 3.33 a day), bounds of 8 due findings and 30 leads a fire as guides, a seed of 30 days (about 7 MB), GitHub without a token.
