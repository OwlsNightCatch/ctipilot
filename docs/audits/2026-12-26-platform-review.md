# Platform review: 2026-12-26 (the architecture challenge built)

**Base:** `05f261fc` (v4.162) · **Shipped:** v4.163, the commit that adds this file · **Input:** `docs/audits/2026-12-26-architecture-challenge.md` · **Evidence:** `work/platform-review-2026-12-26/` (`ledger.md`, `contracts.md`, `impl/`, `cold.md`)

You ordered "Implement everything". The surviving findings are built. A few items are yours, deferred or not shipped (§ 2, § 4, § 5).

## 1. What shipped

1. A CVE that stands in several entries now shows the fix of each finding, on its page and in the CVE data files and STIX.
2. A correction that moves a task or the priority of a critical or high entry of the last 30 days returns to the brief, marked as a correction.
3. A fire checks its drop reasons before it writes entries, and "no known use here" no longer decides the drop of an exploited flaw.
4. A fire now records every notification it owes as `owed`, then as `sent`, `withheld` or `failed`.
5. An entry may cite the CVE record page beside a primary source, for fixed versions and workarounds only.
6. STIX and MISP carry tasks and guidance in core fields, and per-entry feeds carry the priority as their first category.
7. On a phone the tasks stand above the facts, and the site serves the analytics script itself with an integrity hash.

## 2. Findings and stop list

| Item | Decision | Where | Measured effect |
|---|---|---|---|
| F1 fixed version | shipped | `site/build.py`, `tools/fetch_source.py`, `tools/vuln_*.py`, records 0055, 0056, 0062 | 22 of the 28 CVEs in several entries list each finding (`impl/S1.md`) |
| F2 estate guess | shipped | `tools/check_run.py`, `cti-run.md` PD-11 and Phase 2, record 0054 | 6 of 382 December drop lines questioned, 3 of the 6 published later (record 0054) |
| F3 silent missed day | operator action | `docs/operator-patches.md` item 2 | 0 change until you apply it (72 h without a fire, 12-07 to 12-10) |
| F4 notification record | shipped | `tools/publish_run.py`, record 0057 | 38 texts in 25 of 150 past runs would now have a row (`impl/T5.md`) |
| F4 feed priority | shipped | `site/build.py` | 50 of 50 signal feed items carry it, 0 before (`impl/S1.md`) |
| F4 correction line | shipped | `tools/entry_record.py`, record 0060 | 9 of 80 candidate corrections since 10-01 return (`impl/T4c.md`) |
| F5 documents about `main` | shipped | `docs/`, record 0059 | the live ruleset stops 2 things, deletion and force push (`impl/D.md`) |
| F5 page header marks | shipped | `tools/fetch_source.py`, record 0063 | 1 AI-wording hit on 187 pages read, 0 false alarms (`impl/T2.md`) |
| F5 `main` rule | operator action, optional | `docs/operator-patches.md` item 7 | not tested on GitHub |
| F5 hold tool changes for review | unchanged | record 0038 | fires still merge tool changes unattended (11 of 83 runs at the challenge) |
| F6 latency and error count | shipped | `tools/fire_review.py`, `tools/run_summary.py`, record 0058 | 12.8 h median over 26 entries (old figure 28.8 h over 44), 33 of 435 audited entries with a factual error (`impl/T5.md`) |
| F7 labelled lines | deferred | `prompts/quality-audit.md` item 16 | not measured again (37% unclear at the challenge) |
| F8 rating labels | shipped | `tools/check_run.py` (`source-label`), `docs/pipeline.md` | 36 WARNs on 121 December entries as they stand (`impl/T4.md`) |
| F9 STIX URLs | shipped | `tools/state_edit.py`, `state/cves_seen.json` | validator errors 2 to 0 on `bundle.json` and `recent.json` (`impl/T3.md`) |
| F9 computed layer | shipped | `tools/vuln_engine.py` | 41 BIG-IP rows from "affected" to "cannot tell" (`impl/T1.md`) |
| F9 threat model "asked" | shipped | `tools/threat_model.py` | same output before and after on the real store, no live case (`impl/T3.md`) |
| F9 regions, home tag, sharing label | deferred | first instance | none |
| F10 analytics script | shipped | `site/assets/vendor/umami.js`, record 0061 | scripts allowed from the site only (`impl/S1b.md`) |
| F10 unpinned install | operator action | `docs/operator-patches.md` item 6 | none until applied |
| F11 site size | shipped | `site/build.py` | prints 392.5 MiB, warns above 700 (`impl/S1b.md`) |
| F12 guidance in exports | shipped | `site/stix_model.py`, `site/misp_model.py`, record 0062 | Detection text in report descriptions, 0 to 532 in `bundle.json`, which grew 20% (`impl/S2.md`) |
| F12 CVSS version, EPSS | shipped | `cves[].cvss_version`, `cvss-version` | 63 WARNs for 203 December rows if the key stays unfilled (`impl/T4.md`) |
| F12 phone order | shipped | `site/assets/css/styles.css` | BeyondTrust tasks start 0.73 screens down, 1.03 before (`impl/S1.md`) |
| F12 second news engine | rejected after trial | record 0064 | 0 of 49 article dates agreed (`impl/T2.md`) |
| F12 audit item 7, expiry | shipped | `prompts/quality-audit.md` | no effect measured yet |
| Stop 1 latency from bare dates | shipped, partly | `tools/fire_review.py` | the old figure still prints beside the new one, marked "day precision" |
| Stop 2 false statements | shipped | `docs/`, `cti-run.md`, `tools/vuln_rules.py` | 389 stored rows of the trial estate now carry the record's solution text, 0 before (`impl/T1.md`) |
| Stop 3 newest entry wins | shipped | see F1 | see F1 |
| Stop 4 estate guess | shipped | see F2 | see F2 |
| Stop 5 weekly source check | operator action | `docs/operator-patches.md` item 6 | 2 of 12 checks in the health file came from the workflow (`impl/D.md`) |
| Stop 6 EPSS in entries | shipped | template, PD-4 | 0 values in December entries |
| Stop 7 `multi-source` on one observer | shipped as WARN | PD-5, `source-label` | see F8, it catches only the credibility 2 pair |
| Stop 8 unanswered recommendation | shipped | `prompts/quality-audit.md` | expires after three reports |
| Stop 9 reopen condition first | shipped | `prompts/platform-review.md`, `architecture-challenge.md` | 3 checks before a proposal |
| Stop 10 numbers without a decision | handed to the audit | `prompts/quality-audit.md` item 16 | 10 of 24 numbers open |

**One count moved during the build.** The estate rule questioned 5 December drop lines when built (`impl/T4.md`, `impl/T4b.md`). The fix round added two wordings, so it now questions 6 (`impl/F3.md`, record 0054, the CHANGELOG table). Since 11-01 it went from 14 to 17 of 783 lines (`impl/F1.md`).

## 3. Your five answers

| Question | Your answer | What it changed |
|---|---|---|
| May the CVE record be cited? | Yes, fix data only | The gate allows one exact page as a corroborating source. It never counts as a second source. Only entries first published from v4.163 may cite it (record 0055). |
| Does an estate guess ever decide the drop of an exploited flaw? | No, confirmed | PD-11 says so and `drop-reasons` asks about such a drop. A configured scope rule still decides (record 0054). |
| Does a correction of a task or priority return? | Yes, critical and high only | The change line is required under that condition and refused outside it (record 0060). |
| The analytics script | Self-host with a hash | New key `analytics.umami.script_file`. To opt out, a reader now blocks `gateway.umami.is`. |
| Age limit for returned corrections | Last 30 days | Older entries are corrected as before, without a line. |

The first correction question carried a wrong start date. The 22 of 73 corrections count from 2026-10-26, not 10-01.

**About the 30 days:** since 2026-10-26 the limit returns 2 of the 17 corrections the first question named. 60 days would return 6. It is one constant, `CORRECTION_RETURN_DAYS` in `tools/entry_record.py`. Without any limit 80 entries since 10-01 would have returned, 59 of them on two review days.

## 4. Tried and not shipped

- **Second news engine.** Bing's feed dates matched 0 of 49 article pages, and its terms allow private use only. GDELT answered 429 three times and timed out once, so it is untested.
- **Version comparison from the CVE record's text** (`impl/T1.md`). A text names several branches and conditions, so it is quoted and never compared.
- **A stored reason for CVEs without a row** (`impl/T1.md`). It would take a row for each CVE and product.
- **A text for a broken pipeline** (`impl/T5.md`). A tool cannot tell a slow merge from a dead chain, so the agent decides that message.
- **A guard in the export against a non-URL source** (`impl/S2.md`). The cause is closed in `state_edit.py` instead.
- **Unchanged defaults** for the challenge's open questions: no webhook for instances, no new sharing label, the rating stays on the first line, no decision on who owns `prompts/research-missions.md`, and no rule for a batch of old KEV additions.

## 5. What you must do

1. **Apply the fire-watch patch.** `docs/operator-patches.md` item 2. Until then a day without a fire stays silent.
2. **Remove the weekly source check.** Item 6, `.github/workflows/source-health.yml`. Every fire already runs the check.
3. **Decide on the rule for `main`.** Item 7, optional, item 6 first. A wrong exception stops every publication.
4. **Open the analytics dashboard after the deploy** and see that views still arrive. No test reaches the real collector.
5. **In an instance, run `python3 tools/vuln.py update` once after the pull,** outside a fire. It reads about 370 MB and takes 6 to 9 minutes.
6. **Decide on the news feed's terms.** `news-search` uses Google's feed, which says "for personal, non-commercial use" (`impl/T2.md`, "For the operator"). This is not new and nothing was changed.
7. **If an OpenCTI or MISP consumer polls only `recent.json`,** import `bundle.json` once. `recent.json` carries only its window.

Items 1 and 3 to 5 of `docs/operator-patches.md` are older and also still open.

## 6. What the next audits should watch

For item 16 of `prompts/quality-audit.md`.

**New WARNs and how often the replay says they fire:**

| Check | Replay | Note |
|---|---|---|
| `source-label` | 36 in 34 December runs. Last five fires: 3, 3, 4, 0, 2 | New entries only |
| `cvss-version` | 63 in December, 1 to 6 in each of the last ten runs | Should fall to near 0 once fires fill the key |
| `drop-reasons`, estate guess | 6 of 382 December drop lines | Knows wordings, not meanings |
| `run-record`, notification rows | no replay, past records have no rows | An `owed` row older than 24 h warns, only in `check_run.py --all` |

**First fires on v4.163:**

- Does Phase 2 write every drop with its reason into `triage.json`? Only 13 of 31 December intel fires kept such a file with drops.
- Does `check_run.py <run-id> --drops` run before anything is written?
- Does a critical finding leave a notification row that reads `sent`?
- Do returned corrections change something for a team that had already worked the entry (reopens record 0060)?

**Deferred measurement (F7):** after five fires, two readers mark the labelled lines of 20 entries. Above 10% unclear, one fire tries a marker for inference.

**Numbers without a decision:** the audit names a decision for each of the ten, or removes it (`work/architecture-challenge-2026-12-26/lanes/H.md`).

## 7. Known limits

- **Not checked by the cold review:** `publish_run.py push`, `live` and `notified` against a real remote, how much of a line the phone shows, the pages in a browser, the computed layer with a filled profile beyond its tests, three documents in full, the replay numbers in records 0056, 0058, 0059, 0063 and 0064, and whether `umami.js` equals the upstream file today.
- **Date in the prompt:** `cti-run.md` says entries first published before 2026-12-27 may not cite the CVE record. That holds only if v4.163 is on `main` before the 03:55Z fire of 12-27. The export date `TEXT_FORMAT_AT` assumes the same.
- **Internal corrections:** the prompts forbid an `internal` correction that lowers a high entry's priority. No tool stops it, so a reader could miss the change.
- **CVE record pages:** the revision watch never reads a cited one, so a later change of its fix data reaches no fire that way.
- **Small gaps left:** `revision_watch.py` still reads the old activity time for unfollowed incidents. The gate misses a body link with an upper-case scheme and a percent-encoded NVD path (none in the store).
- **A page inside another address:** a link on another host that carries the CVE record page as a parameter counts as an ordinary source. The verifier reads the page behind it like any other.
- **Notifications:** `sent` means the agent called the tool, not that you read it. A slow merge can delay the text by up to about 18 minutes.
- **Exports:** no live OpenCTI import was made.
- **Page marks:** the wording pattern is easy to evade, and a redirect to another host is not seen.

## 8. Review

`Review:` built in parallel sets on separate files (S1, S2, T1 to T5, then T4b, S1b, P, D, then T2b, T4c, X). A cold review of the whole diff said "ship after fixes" with 10 findings and nothing that breaks a fire (`cold.md`). One fix round followed (F1 to F3). Finding 8 (no tool note on an internal task change) was left open, and finding 9 depends on the merge time. A second reviewer then tried to break the fixes and said "ship" (`fixcheck.md`): findings 1 to 7 are fixed, and the gate and the site judged 86,016 spellings of the CVE record page alike. It found five small things, which a second fix round closed (F4). Nobody reviewed that last round beyond its own tests and the gates.

**Gates:** run by a separate agent on the final tree, each alone, reader keys blanked, all exit 0. `compose_prompts.py --check`: all four files in sync. `state_edit.py check`: canonical. `check_run.py --all`: `37 pass · 0 warn · 0 fail · 30 acknowledged`. `test_prompt_commands.py`: 7/7. `adr.py check`: 64 records, 0 problems. `site/build.py`: no warning, `site size: 392.5 MiB in 20156 files`. `site/test_build.py`: all tests passed.
