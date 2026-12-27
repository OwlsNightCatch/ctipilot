# Second cold review of the texts of Wave 3 (v4.166)

Read-only. Nothing in the tree was changed except this report. Skill used: `engineering:code-review`. Scratch copies are deleted. No replay, no seed and no full gate was run here.

**Verdict: ship after fixes. Nothing blocks the wave.**

## Fix before ship

1. **`docs/adr/0072-rules-in-a-config-file-decide-what-becomes-an-entry-and-what.md:59` and `prompts/CHANGELOG.md:87`: "Later means that the store had an entry before anybody reported exploitation."** False as stated. The replay compares the day of the store's entry with the day one of the six sources marked the flaw. Counter-example: CVE-2026-138442 (ServiceNow, a listed product). `entries/2026-12-20/servicenow-ai-platform-cve-2026-138442-unauthenticated.md` said on the day it was committed that ServiceNow had seen limited exploitation. KEV lists the flaw since 2026-12-22. Fix: "Later means that the store had an entry before one of the six sources marked the flaw as exploited. Some of these entries already reported exploitation." The tool's own line (`tools/vuln_stream.py`, around 1451, "older than the first report of exploitation") needs the same word.
2. **`docs/vulnerability-rules.md:234-236` (Adding an action) does not match the code.** Step 3 says that an action may leave out its word in `LAYER_OUTCOMES`. Tried in a copy, with a new action, its function, its `RAISES` line, a line in the rules file's head and no layer word: `check` accepts a rule with it and refuses it for a product of `attack_surface`, as the text says, but `tools/test_vuln_known.py` fails in `test_the_spelling_and_the_meaning_of_the_words_do_not_drift` (29 of 30). By reading, the cause is line 122, which compares the layer word of every action, the empty one included, with `LAYER_OUTCOMES`. Fix the test (skip actions without a layer word) or the step. Two gaps in the same steps: the row in `ACTIONS` has three fields (the sentence, the function's name, the layer word), and a new layer word also needs a branch in `decide()`, which treats every word but `ignore` and `advisory` like `analyse` (read, not run).
3. **`README.md:125`** (Phase 0): "let fixed rules pick leads" and "the advisories that a rule of the profile asks for". Older design, and no word on due findings. Fix: "ask the rules of `config/vulnerability-rules.yaml` about each new or changed CVE (due findings and leads)" and "the advisories that a rule made about the organization's own products". `README.md:126` names S1 to S5 only: add S6 to S9.
4. **`docs/architecture.md:397`**: "when a rule of the profile asks for advisories". The rules left the profile. Fix: "when a rule made an advisory about the organization's own products".
5. **`docs/operating.md:11`**: "change which products always get an entry". The product list decides nothing now. Fix: "change what gets an entry and what becomes a lead".
6. **`docs/operating.md:312` and `docs/routines.md:113`** list the research agents without S8 and S9. Line 312 is the security paragraph on the agents, so the list has to be complete.
7. **`site/README.md:221`**: "Both rules and the product list". There are 14 rules in the file. Fix: "The rules and the product groups".
8. **`.claude/memory/site-analyst-surfaces-2026-12-06.md:9`**: still says that `config/org-profile.yaml` has watchlists and "never remove the browser feature". D24 removed the first, D25 plans the removal of the second. A session of the site wave that opens this file is told the opposite of its order. Fix: name D25 and drop both sentences.

## Notes

9. `prompts/CHANGELOG.md:11`: "six decisions" leaves out D28, which this version builds ("What the entry rule is for: speed"). Record 0072 quotes D28 at line 16 and names it neither under Deciders (line 5) nor in Links.
10. CHANGELOG 4.166, table of replaced texts: `prompts/platform-review.md` changed (watchlist to attack surface) and is not named.
11. Record 0072 § Alternatives: "2.83 and 2.47 findings a day". The CHANGELOG gives 78 and 73 distinct findings for the same design, which is 2.60 and 2.43 a day. Say that 0072 counts second findings too.
12. `docs/vulnerability-rules.md:56`: "This is the list of `vuln.py rules`". `cvss none` (line 63) works and is not printed by that command.
13. `docs/vulnerability-rules.md:30`: a mark that no source gives counts as "no", not as unknown, for `exploited`, `poc`, `kev` and `no-action`. So `not poc` holds for a flaw nobody has written about. One sentence helps a rule author.
14. Head of `config/vulnerability-rules.yaml`, words about own products: "Without one of these words a rule means `affected`". Two exceptions stand only in the guide (line 104): `surface` means `open`, and an `ignore` rule without an answer takes every answer. The shipped `own-self-updating-and-not-exploited` rests on the second.
15. `docs/goals.md:19` (outside the list): "Fixed rules over the public CVE records". The operator can change them now.
16. `.claude/memory/operator-directive-2026-12-25-feed-and-vulnerabilities.md:33`: describes v4.160 correctly, without a pointer to 0072. A half sentence is enough.

## The eight questions

1. **Older design:** items 3, 4, 5, 7, 8, 15. No text states 9.0 as an entry, marks, SharePoint apart, `ENTRY_RULE_ON`, an hourly watch or the old numbers as present facts. "Safety net" about the rule stands only in the operator's quote, its copy in memory and the order never to say it.
2. **Contradictions:** items 1, 2, 6. The gate messages in `prompts/check-run-fixes.md` for `rule-admissions` match `tools/check_run.py`. The conditions of `due … covered` in `rule-admitted.md:45` match `settle()`. `transport: probe` for S8's two sources is what `findings_close.py` accepts.
3. **Enough to act on:** yes for a due finding (`cti-run.md` Phase 0 step 8, the pointer at line 573, `rule-admitted.md`). For a lead, Phase 0 says research, never a finding, and the judging stands in Phase 2, which a fire reads anyway. The research agent can work from its definition alone (`cti-research.md:208-213`).
4. **The guide:** all example rules load in a copy of the rules file. The first block is the shipped rule itself, refused as a duplicate name when added, which is right. The refusals the guide lists were tried and hold: unknown action, unknown group, vendor and product, mixed words, an answer alone, `entry` for `cannot-tell` and `fixed-installed`. An operator can write a rule from it. "Adding an action": item 2.
5. **Records:** `python3 tools/adr.py check`: 75 records, 0 problems. Quotes match `decisions.md`. 0072 names the three designs that were built and replaced the same day. Items 1, 9, 11.
6. **CHANGELOG 4.166:** has Why, What changed, Measured, Not proven yet, What stays. Items 1, 9, 10. File sizes match.
7. **Size:** `cti-run.md` +2,294 bytes, `quality-audit.md` +1,836. Two candidates, neither urgent. `quality-audit.md:178` (item 19) is one paragraph of 2,966 characters: split it, and move the part on instances behind "when the profile names a product". `cti-run.md` Phase 5, `stream-close`: "**A lead with several CVEs**" explains a mark the tool sets. "The entry names every CVE it covers" is all a fire needs.
8. **Style:** the new files have no em dash and no semicolon in prose. Changed lines in `README.md`, `CLAUDE.md`, `cti-run.md` and memory keep older ones. The wave's own heading in the CHANGELOG has the usual dash. No sentence reads machine-written.

## Checks run, keys blanked

`test_vuln_known.py` 30/30, `test_prompt_commands.py` 8/8, `compose_prompts.py --check` in sync, `vuln.py check` and `vuln.py rules` pass, `adr.py check` passes. In the scratch copy with the extra action: `test_vuln_known.py` 29/30. The replay numbers were compared with the lane reports, not measured again.

## Clean

`prompts/rule-admitted.md`, `computed-advisory.md`, `research-missions.md`, `check-run-fixes.md`, `verification.md`, `entry-template.md`, `platform-review.md`, `architecture-challenge.md`, both agent definitions, `CLAUDE.md`, `docs/vulnerability-layer.md`, `docs/pipeline.md`, `docs/customization.md`, `docs/private-deployment.md`, `docs/operator-patches.md`, records 0071, 0073, 0074, 0075 and the index, the heads of `config/well-known-products.yaml` and `config/org-profile.yaml`.
