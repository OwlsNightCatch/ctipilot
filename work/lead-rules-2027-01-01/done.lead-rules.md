# Done: tests, naming table, docs and decision record for the lead rules of 2027-01-01

Nothing is committed. `config/vulnerability-rules.yaml`, its copy under `tools/fixtures/` and the product lines of
`config/well-known-products.yaml` are as I found them. No pipeline state was written.

## Read this first: four things about the rules that the brief did not know

1. **`most-severe-and-likely-exploited` starts far less often in a fire than in the replay.** `vuln_rows.starts` asks the
   row before and the row after with the same EPSS values, and a rule is asked only when a fact of the flaw changes. So the
   rule starts only when the value is at 0.05 or more at the read that first sees the score. A value that comes a day later
   raises nothing, also when the record changes again. A new CVE mostly has no value on its first day. The replay uses
   today's values for every day, so its 18 leads (and 19 in the month before) overstate the count, not only the precision.
   In effect a product that is not on the list gets a lead when its flaw is exploited, and almost never by this rule. Only
   a lead that waits is asked again at each read. Pinned as designed behavior (the guide already said "use `epss` to narrow
   a rule, not as an alarm"): `test_vuln.py::test_a_score_alone_raises_nothing_for_a_product_that_is_not_on_the_list` and
   `test_vuln_rows.py::test_a_rule_fires_when_it_starts_and_never_because_it_still_holds`. The record and the docs say it.
   If the operator wants the rule to work as the replay shows, the stream has to ask a rule with an `epss` word again when
   the value crosses its bar. That is a change of `tools/vuln_stream.py`, not of the config.
2. **A fire that cannot read EPSS ends every waiting lead of that rule.** Tried in scratch: five leads carried under
   `most-severe-and-likely-exploited`, then `net.epss` fails. The fire's status stays `ok`, the five end with
   `rule-no-longer-met` ("does not hold any more: epss >= 0.05"), and they come back only on exploitation. In
   `tools/vuln_stream.py` the line `lost = sorted(...) if catalogue else []` guards a KEV outage only. I did not change the
   tool and did not pin this in a test, because it is a defect and not a decision. The record says only that the rule
   holds for nothing while EPSS is unread.
3. **A GitHub advisory without a CVE id can no longer become a lead by its score.** The list never matches a `GHSA-` row
   and EPSS has no value for it. Two tests needed such a lead and now run with rules "as an operator would loosen them"
   (`ANYWHERE` in `tools/test_vuln_rows.py`).
4. **The waiting leads are 52 with 72 CVEs, not about 150.** `state/cve_stream.json` after the read of
   2027-01-01T14:36Z: `carried_over.count` 52, 72 ids, all raised by the removed rule (35 rows) or the one before it (37
   rows). Judged with the new rules and the new list, without EPSS values, none meets a rule: none is in a listed product
   and none is exploited. The record gives these numbers. 162 is the number of all leads in the state file, decided ones
   included.

## What changed, per file

- `tools/test_vuln_known.py`: see the tests below. `SEEN` gains Alinto (CVE-2026-160954), Evidian (CVE-2026-146670),
  Pexip (CVE-2026-138599), goauthentik (CVE-2026-160086), "EasyVista-OTRS GmbH (former OTRS AG)" (CVE-2026-93584) and
  "OTRS AG" (CVE-2024-43444). The first five stand in rows of `state/cves/`. No row here names "OTRS AG", so I read three
  public CVE records from the CVE list on GitHub (CVE-2024-43444, CVE-2024-23792, CVE-2023-38060): all three write the
  vendor "OTRS AG". `NO_RULE` gains `("cve_stream.py", "'Infinity' in text")`, the test's own allowance, as for `esx`.
- `tools/test_vuln.py`: helper `likely(net, *cves, value=0.42)`. `stream_world` gives every flaw of the world an EPSS
  value (CVE-2099-10001 to 10011), so the score and the way still decide there. Tests below.
- `tools/test_vuln_rows.py`: constants `LIKELY`, `BY_SCORE` (the removed name) and `ANYWHERE`. Tests below.
- `docs/adr/0089-a-score-alone-makes-a-lead-only-for-a-product-on-the-list.md`: new, status accepted, supersedes 0082.
  `docs/adr/0082-…`: status line only. `docs/adr/README.md`: by `adr.py index`.
- `docs/vulnerability-layer.md`: the table of shipped rules, a paragraph on what a product off the list gets, the note
  under the five example leads, the list section, "How much it raises" with new numbers, "What the stream misses", the
  table of own rules and one sentence above the `ignore` rule.
- `docs/vulnerability-rules.md`: the bullet on when a rule is asked, the product groups, the examples (new 3 and 4, the
  old 4 to 8 are now 5 to 9, all numbers on the window to 2027-01-01), the replay sample, the notes on reading it.
- `docs/operating.md`: the one sentence with the numbers and the rule name.
- `docs/private-deployment.md`: one sentence ("other severe or exploited flaws are leads" was no longer true). Not named
  in the brief.
- `config/well-known-products.yaml`: the header comment only. "A product that is missing here is judged by an agent" was
  no longer true. The header of the rules file holds no false sentence and is untouched.

## Tests rewritten, old statement and new statement

`tools/test_vuln_known.py`

- `test_a_score_alone_is_a_lead_in_every_product` is now
  `test_a_score_alone_is_a_lead_in_a_listed_product_and_in_no_other`. Old: each of eight listed products gets a lead at 9.8
  on the machine, nothing at 8.9 over the network, an entry when exploited. New: each gets a lead from 9.0 on however the
  attack comes in (also without a vector), a lead from 7.0 on over the network (also with a login and a click), nothing at
  6.9, nothing at 8.9 on the machine, from the next network or without a vector, and an entry when exploited. A product
  off the list gets nothing at 7.0 to 10.0, without an EPSS value and with 0.049. No rule of the copy asks for a score
  without the list, exploitation or EPSS.
- `test_the_other_leads`. Old: 9.3, 9.8 and 10.0 over the network without a login or a click are a lead in a product off
  the list. New: the same only with an EPSS value of 0.05, under `most-severe-and-likely-exploited`, and nothing without
  the value or at 0.049. The four misses (9.2, a click, a login, no vector) are asked with the value present, so each
  fails on its own word. A listed product is named by its own rule first.
- `test_what_nobody_can_patch_never_gets_an_entry`: three more rows at 8.0 over the network, for the new rule's two
  exceptions. Nothing removed.
- `test_the_shipped_list`, `test_no_rule_threshold_or_product_stands_in_a_script`: unchanged, they pass by the data above.
- New: `test_the_products_that_record_0089_added_match_as_their_records_write_them` (the eight products, both spellings of
  Oracle and of OTRS, and seven names that must not match).

`tools/test_vuln.py`

- `test_the_shipped_rules_about_own_products_and_the_operators_example`. Old: exposed at 8.9 nothing, 9.8 not exposed
  nothing, a public exploit not exposed nothing. New: exposed from 7.0 a lead and 6.9 nothing, 9.0 anywhere a lead and 8.9
  nothing, any public exploit a lead, automatable with full control only when exposed, nothing for a fixed or unaffected
  version, and the `ignore` rule still beats all of these leads.
- `test_the_stream_rules_on_real_records`. Old: the real records of products off the list are leads by their score. New:
  they are with an EPSS value, and the same rows without one meet no rule (D-Link with a public exploit included).
  Exploited is a lead at 6.9. A FortiOS flaw is a lead at 9.8 and at 7.0 over the network with a login and a click.
- `test_what_brings_a_dropped_cve_back`. Old: a higher score is news from 9.3 on. New: the same with an EPSS value. No
  score is news off the list without one. For a listed product over the network the bar is 7.0, so 9.8 after 8.9 is no
  news, and on the machine it is 9.0.
- `test_the_stream_from_records_to_dispositions`: the rule names. Chrome is now named by
  `severe-in-a-well-known-product` alone (the old assertion allowed two names). The second day keeps EPSS values for the
  lead that waits and the new flaw.
- `test_an_exploited_flaw_and_fresh_ones_are_two_leads`: the rule name.
- `test_a_carried_flaw_comes_again_until_somebody_decides`, `test_a_read_without_the_catalogue_is_read_again`,
  `test_a_watch_hands_its_lead_to_the_next_fire_once`, `test_records_without_a_name_stay_apart`,
  `test_the_cap_carries_the_rest_to_the_next_fire`, `test_the_state_file_says_what_was_read_and_each_number_once`: the
  flaws they add get an EPSS value through `likely`. Every assertion is as it was.
- `test_a_dead_source_never_stops_a_fire`. Old: without EPSS the fire has leads, "no rule needs EPSS". New: the fire goes
  on with exactly the leads of `exploited-anywhere` and `severe-in-a-well-known-product`, and a hole names
  `most-severe-and-likely-exploited` as the rule that held for nothing.
- New: `test_a_score_alone_raises_nothing_for_a_product_that_is_not_on_the_list` (seven flaws through the stream, each with
  its row, a value that comes later, then exploitation).

`tools/test_vuln_rows.py`

- `test_the_product_that_decides_names_the_row_and_no_action_stays`. Old: a listed flaw with Microsoft's `no_action` is
  still a lead. New: no rule about the list takes it, the same row without the mark is raised, and with an EPSS value of
  0.05 it is a lead like in any product.
- `test_a_withdrawn_flaw_keeps_its_row_and_an_advisory_without_a_cve_has_its_own`. Old: the GHSA row is a lead by its
  score. New: the shipped rules raise it only when somebody exploits it, and loosened rules raise it by its score.
- `test_a_rule_fires_when_it_starts_and_never_because_it_still_holds`. Old: a row off the list starts a lead. New: it does
  with an EPSS value, it does not without one, and a value that came after the row starts nothing.
- `test_a_score_that_did_not_change_brings_no_drop_back`: EPSS values for its two flaws.
- `test_an_advisory_that_gets_a_cve_later_is_the_same_flaw`: runs with `ANYWHERE`, and a second new flaw proves that the
  rules would have raised the CVE if it were not the same flaw.
- `test_a_finding_that_ends_goes_on_as_a_lead_when_the_lead_rule_holds`: the flaw that leaves the list gets an EPSS value
  and goes on under `most-severe-and-likely-exploited`.
- `test_status_check_and_the_watched_paths_from_the_command_line`: "15 in config/vulnerability-rules.yaml, 3 with entry, 1
  with ignore, 11 with lead".
- `test_the_replay_counts_with_the_functions_of_the_stream_and_writes_no_store`: added that the replay prints its note
  about EPSS, and that without values the three leads of the EPSS rule are gone.
- `test_a_finding_that_waits_past_the_age_bound_ends_and_goes_on_as_a_lead`: the message says "in a product of the list".
- New, for item 5: `test_a_lead_that_waits_under_a_rule_that_left_the_file_ends_or_goes_on_under_the_rule_that_holds_now`.
  Three leads wait under the removed rule. The one off the list ends with `rule-no-longer-met` and the note "the rule …
  does not stand in config/vulnerability-rules.yaml any more" (the note the 65 drops of 2026-12-31 carry), the one with
  an EPSS value goes on under `most-severe-and-likely-exploited`, the listed one under `severe-in-a-well-known-product`,
  and the ended one returns when it is exploited.

## What I could not keep

- "An advisory without a CVE is a lead by its score" under the shipped rules (point 3 above).
- "A flaw that Microsoft marks `no_action` is still a lead by its score". It is one only with an EPSS value now.
- The record does not take the brief's "about 150 leads" (point 4), and it corrects "both runs lack about 2 leads": my
  run read the GitHub feed and gave the same 302 leads, so only the run with the rules before lacks them.

## Numbers I measured myself

`python3 tools/vuln.py replay --days 30` read the public sources (reads only, its cache under `.cache/vuln/` is
ignored by git). The shipped rules reproduce the brief exactly: 40 CVEs in 26 findings, 10.1 leads a day (148, 93, 34,
18, 9), at most 14 wait, 0 at the end. For the docs: the 30 days before (`--end 2026-12-02`) 15 findings, 10.3 leads a
day, at most 17 wait. The removed rule added back: 561 more leads, 28.8 a day, at most 93 wait, 30 at the end. The bar of
8.0 without a login: 65 leads of that rule, 7.4 a day. `ignore` for self-updating products: 8.8 a day. Age 30 and 365:
25 and 28 findings. The Fortinet and the network edge examples: two more findings each, as before. The history
(`state/cve_history.jsonl`) confirms 111 drops at the gate, 65 `rule-no-longer-met`, 4 duplicates and 1 admitted. All
eight new products have a flaw of 9.3 or more without a login that a high entry names (checked in the rows and entries).

## Left for you to decide

- `CLAUDE.md` line 66 still says "A score alone makes a lead." I did not edit it.
- 0072 keeps the status "accepted, amended by 0082". 0089 changes what 0072 ships as well, and `adr.py new` takes only
  one of `--supersedes` and `--amends`.
- The list matches "Evidian Web Access Manager (SaaS)" (CVE-2026-146670 names it beside the product) and "Pexip Infinity
  Connect" as listed products. If the first is a service that only the vendor runs, it belongs under `vendor-run`.
- No memory file holds the operator's order of 2027-01-01 yet.

## The last line of each command

```
python3 tools/test_vuln.py            137/137 passed
python3 tools/test_vuln_known.py      33/33 passed
python3 tools/test_vuln_rows.py       77/77 passed
python3 tools/test_vuln_feeds.py      36/36 passed
python3 tools/test_filled_profile.py  57/57 passed in 47 s
python3 tools/test_fork_sync.py       30/30 passed
python3 site/test_cve_pages.py        288 of 288 checks passed
python3 tools/test_prompt_commands.py 8/8 passed
python3 tools/vuln.py check           The list of well-known products: 13 groups, 327 product names of 118 vendors, 23 names of services that are vendor run   (exit 0)
python3 tools/vuln.py rules           lead    The next fire's research agent looks at it, and the relevance gate decides whether it becomes an entry
python3 tools/adr.py check            89 records, 0 problems
python3 tools/test_adr.py             13 of 13 passed
python3 tools/check_run.py --all      exit 1: one failure and the one warning of main
git status --short -- state entries runs retros entities      (prints nothing)
```

**`check_run.py --all` does not exit 0 in this checkout, and not because of this change.** Its one failure is
`tool-tests: test_harness_files.py: FAIL test_claude_code_reads_none_of_it: nothing of the layer under .claude/`. The
test globs `.claude/**/*opencode*` and finds files in the worktrees of other sessions under `.claude/worktrees/`
(ignored by git), for example `.claude/worktrees/local-runner-host-neutral/.opencode`. I left them alone. Every other
tool test passes inside the gate, and the one warning is the audit run 2026-12-27T1406Z.
