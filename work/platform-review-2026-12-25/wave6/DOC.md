# Lane DOC: documentation

Status: round one done. Round two (text for what the other owners build) is open.

## Files changed

| File | What | Findings |
|---|---|---|
| `docs/operator-patches.md` (new) | The one list of what only the operator can do: two waiting patches, a marked place for the third, the reader key, the closed `CLAUDE.md` proposal | M2 |
| `docs/architecture.md` | Rewritten, 81 KB to 32 KB. Every directory, state file, hook, rule file, workflow and all 48 non-test tools once, with caller | M4, M6, M8, m1, m8 to m12, m17, m21 |
| `docs/operating.md` | Entry table, set-up order (environment first), section on the CVE stream, cadence, signals and limits shortened, two writers of `main`, four new troubleshooting rows | M2, M3, M6, m17, m18 |
| `docs/pipeline.md` | Broken code fence, table of record types and the bullet on run records back in place, run notes, "migration tools" | M1, m12 to m14 |
| `README.md` | Pages, endpoints, repository table, reading table, gate and verifier steps, audit, source counts, changelog rules, writers of `main` | M6, m1, m2, m4 to m7, "Said twice" |
| `docs/routines.md`, `docs/customization.md` | Model names in two lines, composed block, config table with `product-names.yaml` | M4, m21 |
| `entries/README.md`, `runs/README.md`, `entities/README.md`, `attack/README.md` | Internal records and `updated_at`, day pages, name lookup, FAIL and WARN on technique ids | m7, m8, m12, m16 |
| `docs/audits/2026-12-25-platform-review.md` | Appended: one current list of open decisions, first fire on v4.160 | m19 |
| `config/fork-manifest.yaml` | `entries/README.md` and `runs/README.md` go to an instance | M7 |
| `config/org-profile.yaml` | Comments only | M4, M5 |

## Where I disagree with RD.md

- **m3:** GovCERT.at has a source record (`govcert-at`, active, standard). The name left the README only because the list of publishers became shorter.
- **m20:** not swept. New text has no em dash or semicolon as punctuation. Lines that were only moved or partly corrected keep theirs (22 added lines hold one).

## Tested

- Both patches applied one after the other in a scratch repository holding today's workflow files, with the awk command of the guide. All five workflow files then parse, and patch 1 also reverses. Not tested: the pull request and any run on GitHub.
- Links: 125 documents, 530 relative links with anchors. No dead one except six links in old entries of `prompts/CHANGELOG.md` and two placeholders in `prompts/entry-template.md`. Code fences are balanced in all of them.
- `adr.py check` 48 records, 0 problems. `fork_sync.py check` ok. `compose_prompts.py --check` in sync. `test_prompt_commands.py` 7/7, `test_filled_profile.py` 46/46, `test_fork_sync.py` 28/28.
- Not run, by order: site build, `check_run.py --all`.

## For other owners

- **Site:** `site/README.md` m15 (subnav, module tree) and m17 (line 372, deploy paths).
- **Tools:** `tools/test_fork_sync.py:533` asserts the two README classes on a made-up manifest only. Assert them on the real one too.
- **Memory, after patch 1 is on `main`:** `.claude/memory/scheduler-and-workflow-races.md` and `auto-publish-routine-fixes.md` line 18 describe the old workflow.

## Round two, known already

- `tools/source_candidates.py` may be removed (RT.md 11): drop it from `README.md` if named, `docs/architecture.md` and `docs/operating.md` § Source candidates.
- The cleanup program may be retired (RP.md, decision 11 of the audit list): `docs/routines.md`, `docs/architecture.md`, `docs/pipeline.md`, `docs/cleanup/STATUS.md`.
- Patch 3: fill section 3 of `docs/operator-patches.md`.
- New or removed tools: the table in `docs/architecture.md`.

# Round two, part one (2026-12-26)

Status: done as far as the tools allow. Part two waits for V7, the site owners and the reviews.

## Files changed

| File | What |
|---|---|
| `docs/vulnerability-layer.md` | Entry table, the history of a CVE and how a dropped one returns, a run between fires, from a rule to an entry, vendor lists with terms and measures, standard names and `vex_status`, new reasons, "Not built" brought up to date |
| `docs/pipeline.md` | New sections CVE history and Rule advisory, fields of `state/cve_stream.json`, `rule_advisory` in the entry skeleton, cleanup sentences gone |
| `docs/operating.md` | The operator's view of leads, history, rules and the watch. § Source candidates removed, merge list, time limits of the publish path, row for a broken tool |
| `docs/architecture.md` | New state file, prompt, agents S6 and S7, `vuln_history.py`, `vuln_vendor.py`, `site/cve_history.py`, `source_candidates.py` and the cleanup program gone. Every non-test tool stands once, by script |
| `docs/operator-patches.md` | Rewritten to stand alone: table with dependency and risk, then steps, check, undo and "when not" for each of three patches, the reader key and two old branches |
| `docs/routines.md`, `docs/customization.md`, `docs/private-deployment.md`, `README.md`, `config/org-profile.yaml` (comments) | Sentences on the same topics |
| `docs/audits/2026-12-25-platform-review.md` | Decision list without what this wave settled, note on 16 inactive technique ids for the next audit |
| `docs/cleanup/STATUS.md` deleted, its line in `config/fork-manifest.yaml` removed | Ruling 8 |

## Checks

- `test_prompt_commands.py` 7/7, `test_fork_sync.py` 29/29, `adr.py check`, `fork_sync.py check`, `compose_prompts.py --check` pass.
- 124 documents, 561 links: 16 dead. 8 stand in the four reports `docs/audits/2026-10-2*-cleanup-wave-0*.md` (line 3 of each, to the retired files). I may not edit past reports. 8 are the old ones in `prompts/`.
- Patches 1 and 2 applied with the commands of the page, alone and together. For patch 3 no file exists yet: the test used the text of D6 section 6.

## Defects seen in other lanes' work

1. **V7:** `config/product-names.yaml:1023` is no valid YAML (`\&` in double quotes). `yaml.safe_load` fails, and S6 reads the file that way. Use single quotes.
2. **V7:** `python3 tools/vuln.py history CVE-2026-106931` ends in a traceback (`vuln_history.py` line 296): it treats `cves` of `state/cves_seen.json` as a mapping, it is a list.

## To check again against the finished tools and site

| Doc text | Check |
|---|---|
| vulnerability-layer.md, "A run between two fires" | A source fails: nothing written, exit 0. No cursor: nothing done. Merge of a parallel fire |
| Same, "How a dropped CVE comes back" | The three `why` values, the order of leads, a backfilled drop returns only when exploited |
| Same, "What is stored" | "From before 2026-12-26 was built once": the backfill has run, its counts |
| Same, "From a rule to an entry" | Priority rule, ten a fire, wording of the site line |
| Same, "Vendor lists" | RHEL 8 is readable by the naming table, age and size limits, time of a read, "Red Hat deferred" count in `show` |
| Same, "Names" | `name` prints `cpe` and `purl` (seen for Tomcat), "Also known as" on the product page, `vex_status` in the output |
| Same, "What it does not see" | "Today 10 of 24" products without a tested rule, if the lists change that |
| pipeline.md, CVE history and Rule advisory | Keys of `facts`, check name `rule-advisories`, merge rules, `reads[]` for 90 days |
| operating.md | Filter by state on `/cves/`, `publish_run.py` limits 570 and 585 seconds |
| operator-patches.md, patch 3 | The real file: commands, cron hours, log texts. Step 1 needs `state/cve_history.jsonl` in the release |
| Records 0049 to 0052 | Replace the link to the index by links to the records |

# Round two, part two (2026-12-26)

Status: done, except what waits for S6's step 2. This part replaces "To check again" and "Defects seen" above.

## Changed

- **V7's 12 statements:** all corrected after a look at the tool (`docs/vulnerability-layer.md`, `docs/pipeline.md`, `docs/operator-patches.md`). Added: `not-in-entry`, the key `name`, the checks `rule-advisories` and `backlog-ids`, the history before the gate in `push`, the stream's part of the facts line.
- **Records:** links to 0049 to 0052 in the guide, 0049 and 0050 in the data model.
- **Patch 3:** the page describes the real file. It says that each run which could read is a commit and a site build, what "Nothing new" means, and that the run, its push through the ruleset and the deploy call were never tried on GitHub.
- **SU's sentences:** page table in `docs/architecture.md`, day page and graph in `docs/pipeline.md`, run page in `docs/operating.md`, comments in `config/branding.yaml`.
- **Dead fragments on the site:** GitHub keeps two hyphens where a heading has a dash, the site keeps one. Four headings lost the dash or the code word, so a link works in both: `docs/routines.md` 1b, `docs/pipeline.md` "The mechanical gate" and "Rendering: the brief is a query", `docs/operating.md` "Publishing chain: feature branch only".
- **First fire of a filled profile:** `docs/private-deployment.md`, the guide and `docs/operating.md`.

## Checks

- The three patches with the commands of the page: alone, in order and in reverse order. All six workflow files parse. The check `ready` of step 1 works with `state/cve_history.jsonl`.
- 129 documents, 589 links, each fragment tested against GitHub's and the site's way to name a heading. 16 dead, the same as in part one: 8 in four past audit reports, 8 in `prompts/`. Fences balanced.
- `test_prompt_commands.py` 7/7, `adr.py check` 53 records and 0 problems, `fork_sync.py check` ok, `compose_prompts.py --check` in sync, `test_fork_sync.py` 29/29.
- V7's two defects from part one are gone: the YAML parses, `history CVE-2026-106931` prints its timeline.

## Still to compare with S6's finished pages

State column and filter on `/cves/`, the block "Triage history", the leads on the landing page, "Also known as" on a product page, the line on an entry admitted by a rule, `data/cve-history.json`. The docs describe them from the design.
