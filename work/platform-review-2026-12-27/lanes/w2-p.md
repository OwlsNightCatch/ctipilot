# Lane w2-p: prompts, docs, records and version of Wave 2 (v4.165)

Done on 2026-12-27. Nothing is committed. Skills used: `engineering:documentation`, `engineering:architecture`, `design:ux-copy`.

## Files

| Group | Files |
|---|---|
| Prompts | `cti-run.md`, `quality-audit.md`, `computed-advisory.md`, `check-run-fixes.md`, `entry-template.md`, `research-missions.md`, `platform-review.md`, `architecture-challenge.md`, `CHANGELOG.md` |
| Agents | `.claude/agents/cti-research.md`, `.claude/agents/cti-verification.md` |
| Docs | `pipeline.md`, `operating.md`, `private-deployment.md`, `architecture.md`, `customization.md`, `routines.md`, `docs/adr/README.md` (index) |
| New | `.github/ISSUE_TEMPLATE/entry-feedback.yml`, `site-feedback.yml`, `config.yml`, six records |
| Other | `config/fork-manifest.yaml`, `CLAUDE.md`, six files under `.claude/memory/` |

## Records, all accepted

- 0065 An outage without an attacker has a kind of its own
- 0066 No published entry is shortened for its length (amends 0043)
- 0067 An update returns an entry older than 30 days only when it is newly exploited, raised or its fix is withdrawn (amends 0042)
- 0068 Fires may change tools and the audit reviews each change
- 0069 Google News and vendor advisories feed a personal, non-commercial site (extends 0064, which stays in force)
- 0070 Reader feedback arrives as GitHub issues and the audit reads them as untrusted leads

No record for 2.5: 0014 and 0057 are paused by a config value and not reversed. The records say which parts are the build session's defaults (size bar, the three exceptions, vendor terms, who reads the issues).

## Sizes in characters

| File | Before | After |
|---|---|---|
| `prompts/cti-run.md` | 175,431 | 177,017 |
| `prompts/quality-audit.md` | 80,287 | 80,971 |
| `.claude/agents/cti-verification.md` | 61,678 | 62,414 |
| `.claude/agents/cti-research.md` | 70,996 | 71,434 |

## Decisions I took

- The queue of old entries runs as two truth passes of 15, not one of 30. One pass of 30 would hold about 990 claims, against about 600 a pass on 2026-12-20. The cap of 20 spawns stays.
- `git fetch --shallow-since` runs only when `fire_changes.py` exits 3. On a full clone the call can shorten the history.
- An outage needs a Defender takeaway, because the gate FAILs a new entry with neither a takeaway nor an action. Exposure stays "where the sources support it".
- `.claude/hooks/` and `site/` are named in `CLAUDE.md` § Self-evolution. A fire changed a hook on 2026-10-06 (`1ff6162d8`), and `.claude/settings.json` allows the edit.
- Blank issues are switched off, and the forms carry no repository address, so they flow to an instance.

## Does not match, not fixed (code)

1. `tools/check_run.py` `check_word_budget`: a correction that touches the analysis of an entry first published since v4.159 and above 1.25 times its bound WARNs "Cut what changes no decision". That pulls against 0066 and the zero-warning rule. `check-run-fixes.md` now says to cut only what this fire added, but the WARN would remain. Proposal: on an entry of an earlier fire, warn only when the part grew.
2. `tools/word_budget.py:40`: the comment on `TRIM_FACTOR` still says that the audit may shorten an entry.

## Also

- `prompts/verification.md` has no finding codes, so F16 changed only in the verifier definition.
- `docs/architecture.md` still named the weekly source check that the operator removed. Two mentions corrected.
- "Question 4" stands in the challenge's report and not in its prompt. The prompt now says in § 3 that it is settled.

## Fix round after the cold review

- "States" in place of "states or suspects" in `cti-run.md`, the verifier definition, `check-run-fixes.md` and record 0065. While an attack is only suspected, the entry stays an outage and names who suspects it and as of when. Record 0065 also says what happens when the attack is shown later, and why the other two events of the replay got no entry (region, not suspicion).
- `cti-run.md` step 3a: the exception for an advisory of the organization's rule, and a fix reissued under the same number goes into `cves[].fixed`.
- `quality-audit.md` item 20: repeat once, then review what is listed and say so. Record 0068 marks the reading. `site-feedback.yml` no longer names a Security tab.
- CHANGELOG 4.165, `docs/pipeline.md`, `docs/architecture.md`, `site/README.md` and `check-run-fixes.md` follow the late changes to `word-budget`, `changelog-fields`, `window_review.py`, `llms.txt` and `robots.txt`.
