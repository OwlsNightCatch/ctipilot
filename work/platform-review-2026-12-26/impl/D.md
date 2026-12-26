# D: docs and decision records

Release v4.163. Nothing committed. I read T4b's and S1b's working code, because `impl/T4b.md` and `impl/S1b.md` did not exist when I finished. Both were still editing.

## Decision records (11 new, all `accepted`, `adr.py check`: 64 records, 0 problems)

| No. | Title | Amends |
|---|---|---|
| 0054 | A guess about the estate never decides the drop of an exploited flaw | 0028, rests on 0030 |
| 0055 | The CVE record may be cited for fixed versions and workarounds only | No record held the ban. It stood in the gate since v4.11 |
| 0056 | The computed layer keeps the record's own words on the fix and quotes them | 0045 |
| 0057 | Every notification leaves a record | 0014 |
| 0058 | Latency runs from timestamps, and the audit's error count is a field | None |
| 0059 | The ruleset of main stops deletion and force pushes, the rest is convention | 0003, 0038 |
| 0060 | A correction that moves a task or the priority of a critical or high entry returns to the brief | 0042, one sentence of 0016 |
| 0061 | The site serves the analytics script itself, with a hash | None |
| 0062 | The exports carry tasks and guidance in core fields, and a new form moves their date | None |
| 0063 | Fetched pages carry two marks that are printed and never cached | Adds to 0038 |
| 0064 | Incident press search stays on one news engine | None |

- 0054, 0055, 0060 and 0061 rest on an operator answer. My source for the answers is `contracts.md` and the commander's `ledger.md`.
- **Merged:** the per-entry fix on the CVE page (half of the draft on fix fields) went into 0062, because the exports and the page follow one rule. The other half is 0056, the open question of that draft is 0055.
- **Written although optional:** 0064. The challenge itself proposed the second engine, so it would come back.
- **Not written:** the `source-label` and `cvss-version` warnings, EPSS out of the template, `asked` needs a trace (T3: 0034 stands), the size warning. They are tool rules under standing decisions.
- **Corrected against the drafts:** the "22 of 73 corrections" count starts on 2026-10-26, not on 10-01. I recounted: since 10-26 it is 73, 22 and 17. Since 10-01 it is 266, 117 and 47.

## Docs

| File | What changed |
|---|---|
| `docs/pipeline.md` | Schema: `cvss_version`, EPSS as legacy, `confidence`, `change` on a correction. `sources[]`: C1. § Priority: how the operator is notified, no more hooks (three places). § Entry lifecycle and § The change line: C3, and the activity moment as S1b builds it. Threat model: a question counts when it was searched. Run records: `publish_notifications`, `truth_entries_read`, `truth_entries_factual_error`, the notifications commit. Feeds category, `cves.json` and `cves.csv`, STIX and MISP dates and texts, the label `not-re-verified`. The gate: v4.163 additions and `--drops` |
| `docs/architecture.md` | `run_summary`, `run_record`, `check_run`, `publish_run`, `fire_review` rows. Phases 2 and 7 |
| `docs/operating.md` | `main` is protected by convention, the ruleset stops two things |
| `docs/operator-patches.md` | Reminder on item 2, new items 6 and 7, three wrong sentences about the ruleset (lines 23, 190, 192 of the old file) |
| `docs/analytics.md`, `docs/customization.md` | C4: the script file, its hash, the policy, `script_file`, when a fork leaves it empty |

**`confidence`.** Nothing gives it a meaning. No prompt defines the three values. The gate checks the vocabulary, a missing field reads as `high`, the entry page shows it, and no feed, filter, data file or export reads it. STIX `confidence` comes from the credibility digit. The doc says so and sends consumers to `classification` and `verification`.

## The two operator items

- **Item 6, `source-health.yml`: remove it.** Every fire writes the same file. Of the 12 checks in the file two are the workflow's (12-13 and 12-20). Both weeks the fire had checked that same morning, and the Monday fire then skipped its own check because the workflow's was younger than 20 hours. Lost without it: a check in a week without fires. The alternative (install from `tools/requirements.txt`) stands beside it as one `sed` line. It pins versions and not hashes, because a hash needs one for all 14 packages. Both were run on a clone, and all 14 pins resolve for Python 3.12.
- **Item 7, a rule for `main`: optional.** A second ruleset with "Require a pull request" and an exception for GitHub Actions. It would also break `auto-merge-claude.yml`, so every publication, not only the weekly job. **Not tested:** whether GitHub accepts Actions as an exception. Its guide does not list it. The steps say to stop when it is not offered, and to test with an empty commit. The rule does not stop a fire that was taken over.

I read the live ruleset again: `deletion`, `non_fast_forward`, no exceptions.

## "Needed elsewhere" requests

| Request | Result |
|---|---|
| S1-3, S1-4, S1-5, S2-5, T3-3, T4-5, T4-8, T5 docs, T1-1, T2-5 | Taken |
| T4-5 "null without a score" | Taken, with the display text of S1-3 in the same comment |
| T5 "exactly two same-fire updates" of a run record | Extended by one sentence, not a third kind of update |
| S1 "last column of `cves.csv`" | Taken. The sentence that called `state` and `came_back` the last columns was already wrong and is corrected |
| All others | Not my files |

## Checks

| Command | Result |
|---|---|
| `python3 tools/adr.py index`, `check` | 64 records, 0 problems |
| `python3 tools/test_adr.py` | 12 of 12 |
| `python3 tools/test_prompt_commands.py` | 7/7 |
| `python3 tools/compose_prompts.py --check` | in sync |
| Relative links and anchors of all changed docs | 19 files, 0 bad (own script) |
| `python3 site/build.py` in a copy of the working tree | Built, no warning, 11 new record pages, 392.5 MiB. Made before my last edits to `pipeline.md`, 0060 and 0062 |

`check_run.py --all` was not run, since the gate was being edited.

## Needed elsewhere

1. **`README.md:172`**: "To opt out, block `cloud.umami.is`" becomes "To opt out, block `gateway.umami.is`". With the script served from the site, the old address blocks nothing.
2. **`site/README.md`** (S1b): `docs/analytics.md` says that it holds the steps to refresh the script. The section was not there yet.
3. **After item 6 is applied**: `docs/operating.md:23` and the source check section, `docs/architecture.md` (rows on `source_health.json`, `source_health.py`, the workflow table), the messages at `tools/check_run.py:506` and `tools/source_health.py:6`.
4. **Compare with S1b and T4b when they finish**: `docs/pipeline.md` § The change line and § `/stix/`, 0060, 0061, 0062.
