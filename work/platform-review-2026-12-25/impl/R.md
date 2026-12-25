# R: cold review of the working tree against d6589159

No blocker. Four major, eight minor. Commands that write, or that need a past fire's id, ran in a scratch copy of the repository (`/tmp/r/repo`, deleted afterwards).

## Major

### M1. The drop rule widens the relevance gate and contradicts PD-11 (b) and the verifier
- **Where:** `prompts/cti-run.md:412` against `prompts/cti-run.md:89` and `.claude/agents/cti-verification.md:170`.
- **Wrong:** item 8 ends "Where you can name none, the item passes under PD-11 (b)". It sets no floor on impact, so an unauthenticated denial of service, information leak or reflected XSS on a management product passes. It rules out "internal product" as a reason, while (b) asks for internet-facing infrastructure or the identity core. PD-11 (b) still puts a CVE without exploitation or exposure-driven urgency out of scope "even at high CVSS". Verifier check 12 calls "High CVSS alone" F7. A fire that follows item 8 can publish an entry its own verifier must reject.
- **Confirmed:** by reading the three lines, and with a loose scan of 31 December intel work folders: 60 unauthenticated network rows in the findings' `cve_table` were never published (30 at 9.0 or more, 10 at 7.0 to 8.9, 20 without a score). The scan does not test product class or other preconditions, so 60 is an upper bound on the extra volume, not a forecast. The lane's own proposal (`lanes/L5.md` § 2.1) has no automatic pass.
- **Fix:** limit the rule to flaws that give control (code execution, administrator access, authentication bypass, credential or key disclosure). Replace the last sentence with: "Where you can name none, judge it against the own-mechanics test of PD-11 (b) and name the part that fails." If the automatic pass is wanted, the same sentence must stand in (b) and in check 12.

### M2. The threat map paragraph admits nearly every doubtful vulnerability
- **Where:** `prompts/cti-run.md:103`.
- **Wrong:** "where you doubt whether an item is relevant and it matches a row, include it". The rows are too broad to settle a doubt. The Calibration paragraph just above (`prompts/cti-run.md:99`) says "Only for awareness: drop". `.claude/agents/cti-research.md` resolves doubt toward drop.
- **Confirmed:** `threat_map.py digest` prints "Exploit Public-Facing Application", "Network edge", "Web and application servers" and "Client systems and browsers" as rows. 111 of 126 vulnerability entries of November and December contain T1190, the first row.
- **Fix:** "A match is an argument for relevance, named in the include reason. The item still has to clear (a) to (d) and the borderline test."

### M3. A site build failure stops the run record from being committed, with no way past it
- **Where:** `tools/publish_run.py`, `cmd_push` (the `rc_build != 0` branch), and `prompts/cti-run.md:781`.
- **Wrong:** any non-zero exit of `site/build.py` returns 1 before staging. `--accept-warnings` does not cover it. The manual path in the prompt applies to "a traceback, not a gate FAIL" of the tool itself, so it does not clearly cover this. A site defect that has nothing to do with the fire can cost its run record, the worst outcome by CLAUDE.md. Before this change `publish_run.py` did not build the site.
- **Confirmed:** `cmd_push(..., accept_warnings=True)` with a build stub that raises `KeyError('unrelated page')`: "push: python3 site/build.py exit 1, nothing committed: the site would stop updating", rc 1, staging not reached.
- **Fix:** keep the stop as the default and add a flag (for example `--accept-build-failure`) that commits and requires a note, plus one sentence at line 781: "If the site build fails and you cannot fix it, push with the flag and say so in the notes."

### M4. A hung build outlives the call that waits for it
- **Where:** `tools/publish_run.py:312` (`BUILD_MAX = 600`) and `prompts/cti-run.md:777` (`timeout: 600000`).
- **Wrong:** both limits are 600 s, and the retro check and the interpreter start come out of the same call. The Bash call ends first, so the fire never sees the build's exit 124 message, and commits nothing.
- **Confirmed:** by reading, no hung build was run.
- **Fix:** `BUILD_MAX = 420`. A normal build takes about 105 s.

## Minor

### m1. "out of scope: no ..." reads as a scope rule
- **Where:** `tools/check_run.py:6475` (`_SCOPE_REASON_RE`).
- **Confirmed:** the line "Foo portal (dash) out of scope: no Swiss nexus" gives "WARN drop-reasons: 'Foo portal' is dropped under scope:no, which is no active rule". A WARN stops `push` with exit 4. None of 758 past drop lines contains the form, so it is rare.
- **Fix:** remove `\s?` from the pattern, so only `scope:<rule-id>` without a space matches.

### m2. The generic-reason warning mixes two CVEs
- **Where:** `tools/check_run.py:6565` (`ids & scored and ids & unauth`).
- **Wrong:** the two tests may be met by different CVEs, and the message then names the wrong one.
- **Confirmed:** the real 12-24 MongoDB line warns, as the CHANGELOG says, but as "CVE-2026-159120 ... reachable over the network without a login". In the fire's files 159120 is only scored and 155101 is the unauthenticated one. With 155101 alone on the line the check passes.
- **Fix:** name both ids and say "together": "the fire's files score X at 9.0 or more and describe Y as reachable without a login". An intersection per CVE would lose the MongoDB hit.

### m3. A half-failed headline watch counts every name as searched
- **Where:** `tools/plan_sweep.py:1346` (what `probe.json` stores) and `tools/threat_map.py:139`.
- **Confirmed:** with a stub that fails only the second query, `threat_watch` returns `names: ['Qilin', 'Akira']`, `errors: {'search on 1 name(s)': ...}` and no `error`. `probe.json` stores the names without the errors, and `searched_names` skips only a watch with `error`. The failed name loses its lookback in the next fire.
- **Fix:** leave the names of a failed group out of the `names` stored in `probe.json`.

### m4. A failed revision watch is silent in slice.S1.md
- **Where:** `tools/plan_sweep.py:1302`.
- **Wrong:** `if d == "S1" and not watch` misses `watch = {"error": ...}`. The comment there says the absence is stated. By reading.
- **Fix:** `if d == "S1" and (not watch or watch.get("error"))`.

### m5. The sheet's best fires do not count in its trial
- **Where:** `tools/fire_review.py:53` (`fires`) and `:165` (`review`).
- **Wrong:** both need `remediation.iter1.txt`. A first pass without findings leaves nothing to record there, so that fire is listed as left out. The trial then measures only fires with defects and is biased against the sheet. By reading.
- **Fix:** accept a fire with a completed first pass and treat a missing remediation file as empty.

### m6. The staging list in the prompt lacks state/threat_map.json
- **Where:** `prompts/cti-run.md:777`, which is also "the `git add` list above" of line 781.
- **Wrong:** `FIXED_PATHS` in `tools/publish_run.py:53` has the file. An audit that stages by hand loses its snapshot.
- **Fix:** add the path to the list.

### m7. The sheet leaves out registry summaries
- **Where:** `tools/claim_ledger.py:1071` (`_sheet_fields`).
- **Wrong:** `registry_claims` puts them in the verifier's scope, and the removed hedge list covered them. By reading.
- **Fix:** add them to the sheet, or say in the prompt that they are not on it.

### m8. New operator text with em dashes
- **Where:** `docs/customization.md:122` (new bullet). `docs/architecture.md:965` is an older line that was rewrapped.
- **Fix:** use a colon. The CHANGELOG body has no em dash and no semicolon, nor do the other changed docs.

## The two points to judge

1. **Drop reasons:** not consistent with PD-11 (b) as written, see M1. Naming the precondition sharpens the gate. The automatic pass and the missing impact floor widen it. The research side is consistent: it returns the item and leaves the decision to the main agent.
2. **Restating sheet:** a fire that follows Phase 5.7 literally writes and reads it at the right moment: gate, sheet, one fix round, full gate, then the first ledger (`prompts/cti-run.md:692`). In the scratch copy `--sheet` on `2026-12-25T0355Z-intel` gave rc 0 and 37 KB. An unknown run gives the header only and rc 0. `fire_review.py` finds trial fires: with a `sheet.md` placed in that folder it printed "Sheet trial: 1 fire(s) ... 4 more fire(s) before the exit rule applies". Exception: m5.

## Checked and found sound

- `compose_prompts.py --check` in sync, `scope_rules.py check` 0 active and 0 expired.
- Every `tools/test_*.py` suite exits 0.
- `plan_sweep.py 2026-12-25T1400Z-replay --window-hours 24` ran whole in 2 min 30 s. The map works without `state/threat_map.json`, and `snapshot` refuses an intel run id.
- With a filled test profile: an expired rule is inactive, a critical item is never covered, and restoring the empty profile gave no diff.
- `check_run.py 2026-12-25T0355Z-intel --fast`: 0 fail, 4 warnings, none from a new check.
- `entry_record.py apply` and `amend` take the summary from the section.
- No change under `entries/` or `runs/`. `retros/` has one new disposition file with 20 decisions (8 adopted, 11 rejected, 1 deferred), which match the CHANGELOG. The CHANGELOG's byte table matches the files.

## Not checked

- `check_run.py --all`, `site/test_build.py` and the full site build (a gate agent runs them), and the rendered `/threat-map/` page.
- A live fire: whether agents follow the new rules, and what M1 and M2 add in volume.
- The long table rows of the source and backlog diffs were read only in part.

# Round 2: the owners' fixes, checked against the tree

All four majors are fixed. Three small new defects, none blocks a commit. Scenario runs used a scratch copy (`/tmp/r2`, deleted afterwards).

| Round 1 | State | Check |
|---|---|---|
| M1 drop rule | Fixed | `prompts/cti-run.md:412`, `.claude/agents/cti-research.md:67`, the S1 mission and check 12 (`.claude/agents/cti-verification.md:170`) agree with PD-11 (b). The impact floor is there and nothing passes automatically |
| M2 threat map | Fixed | `prompts/cti-run.md:103`: a match is an argument, (a) to (d) still decide |
| M3 failed build | Fixed | Exit 4, `--accept-warnings` commits and prints the note. By reading, `test_publish_run.py` 14/14 |
| M4 hung build | Fixed | 420 s. One hung build fits the call: 420 s plus a post-sync gate measured at 39 s |
| m1 scope prose | Fixed | "out of scope: no" and "out of scope:no" pass, `scope:nope` warns |
| m2 two CVEs | Fixed | The MongoDB line now reads "score CVE-2026-159120 at 9.2 (EUVD window) and call CVE-2026-155101 reachable without a login" |
| m3 headline watch | Fixed | A failed query's names land in `unsearched` and `searched_names` does not count them. `news_search` raises when its only language fails, so the real failure takes this path |
| m4 revision watch | My finding was wrong | `failed_sweeps` existed at the base commit and writes "## Revision watch: not read" with the error. The new test runs `build` with a broken watch and reads it in `slice.S1.md` |
| m5 clean first pass | Fixed, see N1 | |
| m6 staging list | Fixed | `prompts/cti-run.md:777` |
| m7 registry on the sheet | Fixed | `--sheet` on 2026-12-25T0355Z-intel prints summaries and relation notes, 208 lines, 39 KB |
| m8 em dash | Fixed | `docs/customization.md:122` |

## New defects

### N1 (minor). An unfinished first pass counts as a clean one
- **Where:** `tools/fire_review.py:53` (`fires`).
- **Wrong:** any `verification.iter1*` file is enough. A pass that stalled after its `claims.yaml` counts as a fire without defects, in favour of the sheet.
- **Confirmed:** a folder with one shard's claims file, the scope files and `sheet.md` gave "Sheet trial: 1 fire(s), restating fields 0 of 84 claims (0.0%) ... 4 more fire(s)".
- **Fix:** require the closed report of every shard in the scope (`verification.iter1.md` or `verification.iter1.sK.md`), otherwise list the fire as left out.

### N2 (minor). The precondition list silences lines that name none
- **Where:** `tools/check_run.py`, `_PRECONDITION_RE`.
- **Confirmed:** "requires no authentication, patch cycle", "needs no login but patch cycle", "pre-authenticated takeover, patch cycle" and "the advisory covers three flaws, no exploitation" all pass on the MongoDB line. A Samba AD DC 9.8 dropped as "not internet-facing, no exploitation" passes too, although PD-11 (b) says that reason never clears the identity core, and the 12-19 miss was this case.
- **Fix:** `(?:needs?|requires?)\b(?! no\b)`, `(?<!pre-)authenticated`, "covered" only with "entry" or "already" near it, and no credit for "internal" or "not internet-facing" when the subject or item title names a domain controller, KDC or directory service. Then replay again.

### N3 (trivial). Docstring typo
- **Where:** `tools/check_run.py:6561`, "of an critical".

## The limit the owner names (hung build plus a stuck earlier merge)
Acceptable. It needs two faults at once, the run is committed locally by then, and a first push has no earlier branch to wait for. The weak point is a loop: each re-run spends 420 s on the build again and never reaches the 420 s bound after which `push` goes ahead. Smallest fix, one clause at `prompts/cti-run.md:781`: "If the tool itself breaks (a traceback or a call that times out twice, not a gate FAIL)".

## CHANGELOG 4.157
No em dash or semicolon in the body. The byte table matches the files. The drop-rule, threat map, `drop-reasons`, headline watch, sheet, build and `fire_review.py` claims match the tree. I replayed "9 of 232 drop lines" and got 9 of 232 with the same five known wrong drops. Not re-derived: the lane counts under Why.

Suites run again: check_run 59, plan_sweep 53, claim_ledger 45, threat_map 20, publish_run 14, prompt_commands 6, fire_review 5, all pass. `compose_prompts.py --check` in sync.
