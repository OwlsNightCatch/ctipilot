# Lane w3-rules: the rules stand in the config

Written 2026-12-27. Nothing is committed. Skills used: `engineering:system-design` (the schema, before the code), `engineering:testing-strategy`, `engineering:debug` (failing tests).

## What holds now

`config/vulnerability-rules.yaml` decides which flaw gets an entry, which becomes a lead and which is left alone. No script holds a rule, a threshold, a cap or a product name. `config/well-known-products.yaml` holds named groups and nothing else.

```yaml
schema: 1
limits: {due_per_fire: 8, leads_per_fire: 30, questioned_drop_cvss: 9.0}   # written as a block in the file
rules:
  - name: "exploited-in-a-well-known-product"    # small letters, digits, hyphens. Unique
    when: "known-product + exploited + age <= 90 + not group = vendor-run + not no-action"
    then: "entry"
```

- 14 rules ship. Six about every CVE: 1 `entry`, 5 `lead`. Eight about the products of `attack_surface`: 2 `entry`, 5 `lead`, 1 `ignore`. The eight are the old defaults of the profile.
- One loader: `tools/vuln_rules.py` `load_rules`. It checks groups against the product list, and says everything that is wrong at once, with the line.
- A missing or damaged file has no fallback. The read makes no entry and no lead, the place in the list stays, and what waits keeps waiting. `watch` writes nothing.
- The strongest action wins, then the first rule in the file. The row stores the name of the first rule it met.

### Words

| Asked about | Words |
|---|---|
| Every CVE and every own product | `cvss >= N` (also `>`, `<=`, `<`, and `cvss none`), `epss >= N`, `age <= N`, `exploited-age <= N`, `exploited`, `kev`, `poc`, `network`, `no-privileges`, `no-user`, `automatable`, `total`, `vendor = <slug>`, `product = <slug>` |
| Every CVE only | `known-product`, `group = <key>`, `no-action`, `returned` |
| Products of `attack_surface` only | `surface`, `affected`, `cannot-tell`, `open`, `exposed`, `high-criticality`, `self-updating`, and the answers `fixed-installed`, `not-affected` |

`not ` turns a word round. A word whose value nobody knows does not hold, and neither does `not ` with it. `python3 tools/vuln.py rules` prints this table with the meaning of each word.

### Actions, and how to add one

| Action | What happens |
|---|---|
| `entry` | The next fire publishes an entry without triage: an agent researches and writes it, and it is verified like every entry |
| `ignore` | It becomes no lead, whatever `lead` rule holds as well. It never stops an `entry`, and it never applies to an exploited flaw |
| `lead` | The next fire's research agent looks at it, and the relevance gate decides |

- **A new action:** one row in `ACTIONS` (`tools/vuln_rules.py`) at its place in the order, and one function in `RAISES` (`tools/vuln_stream.py`). For the attack surface also a word in `LAYER_OUTCOMES` (`tools/compose_prompts.py`). Tests compare the tables.
- **A new word:** one row in `WORDS` (`tools/vuln_rules.py`), its spelling in `tools/compose_prompts.py` (`RULE_NUMBERS`, `RULE_CVE_WORDS`, `RULE_SURFACE_WORDS` or `RULE_WORDS`), and one line in the head of the rules file. Tests compare all three.

### Commands

`vuln.py rules`, `vuln.py check` (refuses with the line), `vuln.py replay --days N [--rules <file>] [--list <file>]`. `status <CVE>` and `explain <CVE>` name the rule.

## Where I left the design

1. **The order is entry, ignore, lead** (the commander's second order, the reading of D23 in `decisions.md`). One effect on the shipped rules: a flaw in a self-updating or hosted product of `attack_surface` that nobody reports as exploited was a lead when it was exposed and severe, exposed with a public exploit, or automatable with full control. `own-self-updating-and-not-exploited` now sets it aside. With an empty `attack_surface` nothing changes, and no rule about every CVE is an `ignore`. An `ignore:` line left in a profile is stronger than before in the same way.
2. A rule joins either words about every CVE or words about the attack surface. A mix is refused with its line, because the two are asked at different places.
3. Rules left in a profile are added to the rules of the file. Before, they replaced the defaults. One warning names the file as the place.
4. `LEAD_TEXT` and `ENTRY_TEXT` are gone. The site was the only user, and it reads the rules themselves.
5. `rule_admission.rule` in an entry may hold any name in the file, **or a name in `state/cve_history.jsonl`**. Without the second, deleting a rule would make every old entry it admitted invalid.
6. `rule_admission.family` may be null, because an entry rule need not ask for a listed product.
7. `not product = <slug>` holds for a named product without an id. Read as "unknown", such a rule would have missed every product that is not in the registry.
8. `vuln.py show` lists a flaw as urgent when a rule makes an entry or a lead of it. That is a little wider than the old `urgent` default.

What to know when using it: a rule is asked when something about a flaw changes, and at each read while it waits. A new EPSS value or another day alone raises nothing. An edit of the file raises nothing old.

## Replays with the shipped rules

| | 11-27 to 12-27 | 10-28 to 11-27 |
|---|---|---|
| Findings (all distinct) | 25, 0.83 a day | 17, 0.57 a day |
| Without an entry today | 0 | 0 |
| Most on one day | 5 (12-16) | 3 (11-10) |
| Leads a day | 28.7 | 28.9 |
| Leads waiting at most, and at the end (30 a fire, one fire a day) | 100, 45 | 61, 25 |
| Distinct findings before this change | 78, 2.60 a day | 73, 2.43 a day |

- **The age bound** takes 9 of 34 findings off the later window, among them all 7 without an entry. It takes 3 of 20 off the earlier one. They become leads.
- **In both windows the entry rule brings nothing that the store does not have.** What it adds is time: the watch can publish that a flaw is due before an agent finds the story, and later fires add the details.
- **Leads are the load.** 807 of 862 in the later window come from `severe-over-the-network-without-a-login`. With one fire a day a queue stays. A second replay after the change of the order gave the same findings and 28.7 leads a day (GitHub had reached its hourly limit, so 2 leads fewer). The numbers leave out flaws that come back and the attack surface.

**Backlog under the shipped rules: 0.** 34 CVEs in the seeded rows meet the entry rule today, and each stands in an entry. 14 more are exploited in a listed product and have no entry. All 14 fail on age alone. `seed-backlog.md` counted 102 under the old marks and is unchanged.

## 2026-12-16

CISA added 22 flaws to KEV that day in one batch. The old ones among them (Zyxel CVE-2022-0342, Apple CVE-2022-32793, Apache CVE-2023-45648 and CVE-2024-38474, Chrome CVE-2024-3157, Grafana CVE-2025-4123 and others) carry the KEV day 2026-12-16. CISA's own assessment in the CVE record went from none to active the same day, and EUVD agrees for most. With `age <= 90` they are leads.

`exploited-age` is sound as "days since a source first said exploited". It is never "since the first attack". Microsoft gives no day, so its day is that of the read. A later edit of a CVE record can move the day back.

## The rows

The format did not change: same columns, same files. A row stores the name of the first rule and its day, never an action or an outcome. Seeded rows hold neither. The seed must run again for two reasons: `known` and the product that names the row now come from the groups, and today's rows lack Microsoft's word (`lanes/w3-fix.md`).

## Other changes

- `tools/merge_state.py` `join_sources` keeps `cursor.unread` of both sides, with a test. A tie of two rules on one day goes to the first name by the alphabet.
- `rule-no-longer-met` stays. The note names the rule and the word that fails, the event carries the rule. Tested with a finding that waits past day 90: it ends and goes on as a lead.
- A waiting finding takes the name of the rule that holds today, when an edit of the file replaced the old one.
- `state/cve_history.jsonl`: an event may have the key `rule`. Old events stay readable, with a test.
- With the CVE list unread and only KEV read, the age is unknown. The flaw is then a lead, and the next good read makes the finding.

## Site: every place changed

No layout or style changed, and nothing was built under `site/_site`.

| Place | Change |
|---|---|
| `site/cve_stream.py:6-9`, `44`, `76` | Comments |
| `site/cve_stream.py:92` | `DROP_WORDS` has `rule-no-longer-met` |
| `site/cve_stream.py:109`, `118` | `NO_RULES` is new. `MARK_WORDS`, `ROW_RULES`, `LEAD_RULES` are gone. `RETURN_WORDS` names no threshold |
| `site/cve_stream.py:334` | `known_products` returns groups, rules and both sentences. A damaged file is announced |
| `site/cve_stream.py:457`, `461` | `rules.list` is new in the index. `words.rule` is an empty object, because `site/assets/js/vulns.js:220` reads it |
| `site/cve_stream.py:469-476` | Field descriptions |
| `site/cve_stream.py:551`, `713`, `724`, `801`, `812` | `rule_words`, both lines on an entry ("Admitted by a rule, not by triage: <name>"), "Chosen by: <name>", the column "Entries due" |
| `site/cve_stream.py:820`, `834`, `908-911` | `_rules_html` is new, `_products_html` shows groups without marks, the block title is "The list of well-known products" |
| `site/cve_history.py:51`, `57`, `78`, `84-85`, `136`, `152`, `235`, `280`, `349`, `482` | Words without a threshold, and an event carries and shows its rule |
| `site/content_model.py:25`, `29`, `841`, `1352`, `1380-1389` | `rule_names`, a rule name from the file or the history, a family that may be null |
| `site/data_keys.json` | `events[]` has `rule`, `families[]` lost `admits`, `rules.list[]` is new |
| `site/test_cve_pages.py`, `site/test_build.py` | Their tests |

**For the site wave:** `site/assets/js/vulns.js:220` can drop `W.rule`, then `words.rule` can go. `site/build.py:6369` (the default lacks `rules`, which is handled) and `site/build.py:14249` (llms.txt says `rules{lead,entry}`, now also `list`).

## The gate (`tools/check_run.py`, done by this lane in the second round)

- `rule-admissions` WARNs when `rule_admission.rule` is not the rule of a finding that the block names. An entry with two findings names the rule of one. A block with an id of an earlier fire is not judged, because that rule is not on file.
- The 9.0 of the question about dropped flaws is `limits.questioned_drop_cvss` in the rules file. Without the key, or with a file that cannot be read, nothing is asked. `vuln.py check` and `vuln.py rules` say so.
- The messages read "names what no rule admitted" and "names what no rule about the attack surface made".
- Still fixed in the script: 7.0 and 9.0 in `_never_scoped_out`. They say that a scope exclusion never covers a critical flaw or an exploited high one. That is a protection and no rule about leads, so a missing key must not switch it off.

## Sentences that are wrong now (text lane)

**`CLAUDE.md`**

| Line | Now |
|---|---|
| 7 | "One rule picks leads ... A second rule picks findings": rules in `config/vulnerability-rules.yaml` do both |
| 34 | The commands lack `rules` |
| 63 | "A flaw of 9.0 and up, or an exploited one ... (a product marked `exploited` there only when it is exploited)": an exploited flaw in a listed product, at most 90 days after publication. A score alone is a lead. No marks exist |

**`docs/vulnerability-layer.md`**

| Line | Now |
|---|---|
| 5, 73, 81 | "Two rules read the rows": the rules of the file |
| 14, 43 | The list gives groups, the rules file says what gets an entry |
| 100 to 113 | The table of lead clauses: the five lead rules by name |
| 127 to 149 | "a severe flaw in such a product cannot be judged away" is wrong. Severe alone is a lead |
| 149 | "A flaw that met the rule by its score and is exploited later is due a second time": with the shipped rules it was a lead and becomes due once |
| 153 to 160 | Twelve groups plus `self-updating` and `vendor-run`. No marks. The sentence on SharePoint Server goes |
| 164 | "another mark": there is none. Add `--rules` to the replay |
| 173 to 184 | The numbers above. `ENTRY_RULE_ON` is gone: change `then` to `lead` |
| 190 | "has no score of 9.0": depends on the rules |
| 236 to 254 | `critical` means that a new score meets a rule. A returned flaw names its rule |
| 271, 281 to 311 | Outcomes are `entry`, `lead`, `ignore` in the file. "Your own `rules` replace the defaults" is wrong: they are added |
| 316 to 322 | The word table: add `exploited-age`, `group`, `known-product`, `no-action`, `returned`, `surface`. The comparison `=` for a number is not read |
| 326 | A profile's `urgent` lines still count |
| 343 | The line on an entry reads "Admitted by a rule for <component>, not by triage" |
| 475 | Depends on the rules |

The chapter also needs: the file, words, actions, how to add an action, examples, and the note that EPSS or age alone raises nothing.

**`docs/pipeline.md`**

| Line | Now |
|---|---|
| 219, 741 to 743, 773 | "the entry rule": a rule with the action `entry` |
| 1192 | "Two fixed rules": the rules of the file |
| 1223 | `known` is a group |
| 1224 | `rule` is the rule's name. No prefix `entry:` or `lead:` |
| 1240 | Add that an edit of the rules raises nothing old |
| 1261 | No marks. Rewrite after the shipped entry rule |
| 1263 | `rule` is a name, `family` can be null |
| 1301 | `leads[].rule` is a name, and `leads[].why` holds the reason |
| 1328, 1329, 1331, 1335 | `why` has `critical`, `score` and `rule` besides the facts. Events may have `rule` |
| 1347 | The rules about own products stand in the file |
| 1278 to 1289, 1294, 1329, 1875, 1960 | Still open from `lanes/w3-fix.md` |

**Other docs:** `docs/architecture.md:104`, `142`, `196`, `399` (two rules, marks, and the new file needs a row). `docs/customization.md:18`, `128` (marks, and a row for the rules file). `docs/operating.md:167`, `189` to `193` (marks, and `--rules`). `docs/private-deployment.md:108` to `112` ("severe or exploited", rules in the profile). `docs/routines.md:95` ("a rule of the profile").

**Records:** 0071 and 0072 are not on `main` yet. 0072 (title, 17 to 30, 59, 63) and 0071 (15, 22) describe the marks and a rule by score. D22 and D23 replace that, so either both are rewritten before they ship or a new record supersedes them. 0072:30 says a score admits a flaw on the list. It does not any more, so 0028 and 0017 hold again without that exception.

**`prompts/`:** `rule-admitted.md:5`, `7` (the rule), `17`, `45`. `cti-run.md:104` ("the platform's rule", "a rule of the profile"), `318` ("two rules"), `324` ("the entry rule over ..."). `quality-audit.md:178` ("another mark", "neither rule", and `--rules` in the replay). `check-run-fixes.md:62` (quotes the old message, now "names what no rule admitted", and needs a line on the WARN about `rule_admission.rule`). `verification.md:26`. `computed-advisory.md:5` ("a rule of the organization's profile"). `architecture-challenge.md:63`, `94` are fine in sense.

**`.claude/agents/cti-research.md:210`, `211`:** "The rule" and "a fixed rule picked": a rule of the config. I made no change there.

**`.claude/memory/operator-directive-2026-12-27-stream-scope-site.md:3`:** "one rule gives leads and one admits entries".

## Checks

Keys blanked, no GitHub token. vuln_known 30/30, vuln 126/126, vuln_rows 53/53, vuln_feeds 30/30, check_run 109/109, merge_state 16/16, findings_close 13/13, run_record 34/34, filled_profile 52/52, fork_sync 29/29, prompt_commands 8/8, `compose_prompts.py --check` in sync, `vuln.py check` clean, test_cve_pages 178/178, test_build all passed. Not run: `site/browser_check.js` and `check_run.py --all`.

## Third round: the cold code review

Each fix has a test. The tests for 1, 2, 3, 5, 6 and for the order of `ignore` failed before the fix. The checks of the warning (4) and of the printed sentence (11) were written together with the text.

| Item | Now | Test |
|---|---|---|
| 1. Damaged rules file or product list | `carried` comes from the state file on the failure path. The leads on own products keep `carried` of `state/vuln/stream.json` whenever they could not be compared | `test_a_fire_without_rules_keeps_every_lead_that_waits`, `test_leads_on_own_products_wait_while_the_products_cannot_be_compared` |
| 2. One flaw due twice after a merge | `merge_state.join_open` joins open findings that share a CVE or the id: the oldest id and first day, the facts of the newest read. The merge uses it, and so does each read, which heals a file merged earlier. What one side settled about a part does not come back. `join` moved from `vuln_rows.py` to `merge_state.py` | `test_after_a_merge_no_flaw_is_due_twice` (other rules, same rules), `test_open_findings_that_share_a_flaw_become_one` |
| 3. Rules that could not be read | The fire's file has `rules_error`. The gate gives one WARN `stream-leads` with the loader's text, also when the file was damaged after the read, and prints no line that says all is settled. The watch prints `RULES NOT READ` with the text, and in a GitHub job a `::warning` line | `test_a_fire_that_could_not_read_the_rules_does_not_look_quiet`, `test_a_watch_without_rules_says_so_and_ends_well` |
| 4. Old profile lines | The warning says: added, no longer replacing, `advisory` is `entry`, `analyse` is `lead`, an `ignore` line beats a lead | selftest of `compose_prompts.py` |
| 5. A waiting lead that a changed rule sets aside | The fire's file lists it under `ended`. The history gets `dropped` with `rule-no-longer-met` and the rule and words that fail, or the `ignore` rule that holds. No open row stays in `leads[]`. A withdrawn record ends as `no-detail`. A flaw whose record could not be read keeps waiting | `test_a_waiting_lead_that_a_changed_rule_sets_aside_gets_its_end` |
| 6. "no longer under a rule" | Never names a flaw that is due | `test_a_flaw_that_is_due_is_never_called_no_longer_under_a_rule` |
| 7. Rules in scripts | The test reads the syntax tree of every `vuln*.py`, `check_run.py`, four more tools and three site modules. It plants eleven kinds of rule in a copy of each and finds them all. Six comparisons that are no rule are named with a reason, and so is `_never_scoped_out`. A bound in a named constant with a whole number still passes | `test_no_rule_threshold_or_product_stands_in_a_script` |
| 8. An instance's own values | `suite_profile.fixed_rules()` points a suite at the copy `tools/fixtures/vulnerability-rules.yaml`. One test reads the real file. Upstream it asks that both files are the same bytes, so a change of the shipped file is copied to the fixture | tried in a copy with `config/instance.yaml`, 5 findings, 12 leads, drop score 7.0 and `age <= 60`: seven suites pass |
| 9. `ignore` and `entry` for own products | Where nobody can tell the version, an `entry` rule makes a lead, and an `ignore` rule stops it only when it takes that case by its own word: `cannot-tell`, `open` or `surface` | `test_the_strongest_outcome_wins_and_ignore_never_hides_an_exploited_flaw` |
| 10. An action without a layer word | The test takes only actions that have one. A new test loads such an action and sees it refused for an own product | `test_an_action_without_a_layer_word_is_refused_for_an_own_product` |
| 11. The head and the replay | The head says what a missing word means and has the exception of item 9. The replay says that an entry counts from its first publication | both files |

**The shipped `ignore` rule changed its query** to `open + self-updating + not exploited`. With the old query, a severe flaw in an exposed product that is hosted or updates itself would now be a lead. With the new one the result for own products is the same as before.

**Exit code of `vuln.py watch`: 0,** as for an unread source. The job runs with `set -e`, so another code would fail it. Nothing is written and the place in each source stays, so the next watch reads the same changes.

**Not done:** a waiting lead on an own product that a changed rule sets aside leaves the queue without an end in the private history. Note 9 of the review (a record without a day of publication) was not in the list.

**An entry by rule is the fast path, not only a safety net.** The watch can publish that a flaw is due before an agent finds the story, and later fires add details.

**Sentences outside these files that need a change**

| Place | Change |
|---|---|
| `docs/vulnerability-rules.md:48`, `:50`, `:106`, `:107` | "never out of an entry" and "or an `entry` rule holds": add the exception of item 9. Line 50 is about the shipped rule, which takes `open` and so stops the lead of an `entry` rule where nobody can tell |
| `docs/vulnerability-rules.md:45` | A lead that already waited ends as `dropped`, not `tracked` |
| `docs/vulnerability-rules.md:224` | Add: the gate warns, and the watch says it |
| `docs/vulnerability-rules.md:240` | The sentence "Also change `tools/test_vuln_known.py` ..." goes |
| `docs/vulnerability-rules.md`, "Try a change" and `:244` | Upstream, a change of the shipped file is copied to `tools/fixtures/vulnerability-rules.yaml` |
| `docs/vulnerability-layer.md:296` | The query is `open + self-updating + not exploited` |
| `docs/vulnerability-layer.md:302` | Add which `ignore` rules stop that lead |
| `docs/vulnerability-layer.md:234` | `rule-no-longer-met` also ends a waiting lead |
| `docs/pipeline.md:1292`, `:1334` | The same. The fire's file has the new keys `ended` and `rules_error` |
| `docs/pipeline.md:1315` | Open findings that share a CVE become one, with the older id |
| `prompts/check-run-fixes.md` | A row for the WARN `stream-leads` "the vulnerability rules could not be read": repair the file, `vuln.py check`, then `vuln.py stream "$RUN_ID" --again` |
| `docs/operating.md:186` | The gate and the watch now say it |

**Checks after this round:** vuln_known 32/32, vuln 127/127, vuln_rows 58/58, vuln_feeds 30/30, check_run 110/110, merge_state 17/17, filled_profile 52/52, fork_sync 29/29, findings_close 13/13, run_record 34/34, scope_rules 12/12, prompt_commands 8/8, test_cve_pages 178/178, compose selftest PASS and `--check` in sync, `vuln.py check` exit 0, test_build all passed. Not run: `site/browser_check.js`, `check_run.py --all`, a replay, a seed.
