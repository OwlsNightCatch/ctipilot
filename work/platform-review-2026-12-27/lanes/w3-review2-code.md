# Lane w3-review2-code: second cold review of the Wave 3 code

Written 2026-12-27. Nothing in the repository was changed except this file. Skill used: `engineering:code-review`. Every defect marked "reproduced" was shown in the test world of `tools/test_vuln.py` in a scratch copy.

## Fix before ship

### 1. A damaged rules file loses every lead that waits beyond the cap (reproduced)

`tools/vuln_stream.py:841`. The path for "The stream could not be computed" sets `"carried": {}`. `stream-close` then writes an empty `carried_over` into `state/cve_stream.json`.

- Shown with `leads_per_fire: 2`: six CVEs waited, one of them in KEV. One fire ran with a damaged file and closed. `carried_over` was empty afterwards, and the next fire with a good file did not bring them back.
- The queue is real: the lane's own replay has up to 100 leads waiting.
- It contradicts the promise that what waits keeps waiting. A damaged list of products takes the same path. The line is older than this wave, but an operator who edits rules can reach it now.
- `test_vuln_rows.py:711` ("nothing is lost") looks at due findings only.

Fix: fill `carried` from `state["carried_over"]` (`ids` with `since`), as `read` does. Tried in the copy: all six came back, `test_vuln`, `test_vuln_rows` and `test_vuln_known` stay green. Add carried leads to the test.

By reading, not reproduced: leads on the organization's own products have the same hole. `:906` gives an empty `carried_estate` when the rules cannot be read, and `:1157` writes it. It matters only for a lead older than 14 days.

### 2. After a merge one flaw can be due twice (reproduced)

`tools/vuln_stream.py:684` with `tools/merge_state.py:830` (`join_due`). The id of a finding comes from its first CVE. Two branches that group a flaw differently keep both findings.

- With different rules files on the two sides: `due-95dbae81` {50002} and `due-fddd6e38` {50001, 50002}, both open in the next fire.
- With the same rules as well: one side read before a second flaw of the release was public, the other after.
- An entry that names one id leaves the other open, `stream-close` ends with 1. Two agents get the same flaw.

Fix: `findings` joins open findings of the state file that share a CVE (`vw.join`) before it starts. Tried in the copy: one finding, close ends with 0, the three test files stay green. Nothing was lost in any merge I tried (entry against lead, both directions).

### 3. The gate says ok when the rules could not be read (reproduced)

`check_stream_leads` and `check_rule_admissions` in `tools/check_run.py`. For a fire with a damaged rules file they print "0 leads, each with a disposition" and "0 due, each with an entry of this fire or a recorded reason", while a finding waits. `vuln.py watch` prints one line and exits 0 (`tools/vuln.py:1269`), so its workflow stays green. Only the fire's own stream output says it. An instance with a typing error can run without the fast path for days.

Fix: a WARN in `check_stream_leads` when the rules file or the list cannot be loaded, with the text of the ValueError.

### 4. The warning about rules in an old profile does not say what changes (reproduced)

`tools/compose_prompts.py:723`. Such rules replaced the defaults before and are added now. A profile with only `analyse: open + exploited` gave a lead for an affected, exploited product. It gives an entry without triage now, by `own-affected-and-exploited`. An `ignore:` line was the weakest outcome and now beats every lead rule.

Fix: add to the warning: "The shipped rules about your products count as well now, and an `ignore` line is stronger than a lead rule."

## Notes

5. **A waiting lead that a changed file sets aside never ends** (`vuln_stream.py:393`). It leaves `carried_over`, but its history ends with `lead` and its row in `leads[]` stays open. `vuln_rows.status` says `lead` from then on (reproduced), so the page shows a lead that no fire gets. A due finding has `rule-no-longer-met` for this. A lead needs the same event.
6. **The note "no longer under a rule" can be false** (`:399`). It names a carried lead that became a due finding on the other branch. Leave out what is in `waits`.
7. **The test against rules in scripts notices little** (`test_vuln_known.py:276`). It looks for the text `9.0`, SharePoint and the shipped rule names in six files. I added `>= 9`, `age <= 90` and `vendor == "Fortinet"`: it passed each time. `vuln_engine.py`, `check_run.py` and `site/` are not read at all.
8. **An instance that edits the file breaks platform tests.** With `due_per_fire: 5` and `age <= 60`, 3 tests of `test_vuln_known.py` and 2 of `test_vuln_rows.py` fail. They test the shipped values. Say so in `docs/vulnerability-rules.md`, or give those tests a fixture.
9. **A record without a day of publication** gets the day of its last change, else today (`vuln_rows.py:112`), so `age <= 90` holds. The file says an unknown value does not hold. Reproduced with a made-up record of 2019, which became due. None of 235,695 published record states in the replay cache lacks the day, so this is theory today.
10. **`ignore` can stop an entry rule about an own product** when nobody can tell the version and nobody reports exploitation (`vuln_rules.py`, `decide`). Such a rule makes a lead there, and `ignore` beats a lead. The head of the rules file says "It never stops an `entry`".
11. **The new replay line** (`vuln_stream.py:1451`) uses the day the entry was first published. When the CVE joined the entry in a later update, the rule looks later than it was. For an even count the middle is the higher of the two.

## The eight questions

1. **Rules in scripts.** No score, age, cap or product name decides entry, lead or ignore for a CVE. What still decides something:

| Place | What | Decides the outcome |
|---|---|---|
| `vuln_stream.py:541` with `KEEP_DAYS = 14` | an own-product flaw known for longer makes no lead | yes, documented in `vulnerability-layer.md:300` |
| `vuln.py:85`, `OLD_QUESTION = 365` | an open question older than a year makes no lead | yes, documented |
| `vuln_known.py`, `VENDOR_RUN` | the group `vendor-run` makes `known-product` false | yes, by a group name, documented in the word list |
| `vuln_engine.py:82`, `:707` | a flaw that Red Hat rates low keeps some words unknown | yes, for own products |
| `check_run.py:7395` | 7.0 and 9.0, what a scope exclusion may never cover | no, a protection, documented |
| `check_run.py:4347` | 10 computed advisories a fire | no, what the gate asks about |

2. **Damaged file.** Missing, empty, cut off, conflict markers, tabs, duplicate keys, unknown word, group, action or key: all refused, no entry raised, no fallback. An unknown word, group or action comes with its line. See defects 1 and 3 for what is lost and not said. A misspelled vendor or product id is found by `vuln.py check` and `replay` only. In a fire such a rule holds for nothing.
3. **Order.** For a CVE, `ignore` hid no exploited flaw and stopped no entry. A late mark from KEV, EUVD, Microsoft or CISA raised an ignored flaw each time. For own products see note 10.
4. **Age.** It counts from the CVE's publication day (UTC). A finding of day 90 is due. On day 91 it ends with `rule-no-longer-met` and goes on as a lead, also after `wait`. Without a day: note 9.
5. **Old profile.** A `watchlist` that is filled, empty, null or a text loads without an error and gives one plain warning. For `rules` see defect 4.
6. **Rows.** They store the name and day of the first rule, no outcome. Today's file is asked at each read. Old history events load and are written back byte for byte.
7. **Merge.** Defect 2. Nothing was lost.
8. **Tests.** Notes 7 and 8, and the gap in defect 1. `test_vuln_rows.py` runs most tests on changed rules and says so. The shipped file has tests of its own.

## Checks

Keys blanked. In the copy: vuln 126/126, vuln_known 30/30, vuln_rows 53/53, vuln_feeds 30/30, merge_state 16/16, findings_close 13/13, check_run 109/109, plan_sweep 64/64, test_cve_pages 178/178. In the repository: filled_profile 52/52, fork_sync 29/29, scope_rules 12/12, coverage_lookup 26/26, run_record 34/34, prompt_commands 8/8, `vuln.py check` exit 0, `compose_prompts.py --check` in sync for all four files.

One command was refused by the permission check: it would have deleted and emptied the rules file in the scratch copy. I pointed the loader at separate sample files instead. Not run: `check_run.py --all`, `replay`, `seed`, `site/test_build.py`, the site build. `site/cve_history.py` and `site/cve_stream.py` were read in part, for rules and rule names, not for layout.

**Clean, no finding:** `config/vulnerability-rules.yaml` (but for the sentence in note 10), `config/well-known-products.yaml` (by its loader and tests), `config/org-profile.yaml`, `config/fork-manifest.yaml`, `vuln_history.py`, `plan_sweep.py`, `findings_close.py`, `findings_digest.py`, `site/content_model.py`.

Ship after fixes (1 to 4).
