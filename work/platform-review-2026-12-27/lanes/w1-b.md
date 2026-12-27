# Lane w1-b: the drop check reads the field `auth` (item 1.3)

**Result.** Both Apinizer drop texts of the fire 2026-12-27T0355Z are now questioned. Over December the check asks 26 questions, before it asked 23. No earlier question is lost.

## What changed

`tools/check_run.py`

- `_unauthenticated_criticals` counts a row as reachable without a login when its `auth` field says so: `none`, `no`, `no login`, `not required`, `anonymous`, with or without a qualifier. "none stated" and "none known" say nothing and do not count.
- It also counts an authentication bypass whose `auth` field is empty, "none stated", "not stated", "unknown" or "n/a". A bypass whose field names a login ("low", "valid brokered account", "Backup Viewer") does not count. An authorization bypass alone does not count, because that attacker may hold an account.
- The other conditions stand: score of 9.0 or more, network path, no `PR:L` or `PR:H`, a flaw class that gives control.
- `_CONTROL_RE` knows the short form "auth bypass", which findings files use often.
- `_PRECONDITION_RE` knows "default admin password". The change first raised a false question on Mirth Connect CVE-2026-128050 (2026-12-02T0355Z, triage text), whose drop line named that precondition.

`tools/test_check_run.py`: new test `test_the_drop_check_reads_the_auth_field_and_an_authentication_bypass`. It failed before the change. It holds both Apinizer texts in full and the `auth` wordings found in December's findings files.

## Replay over December

All 35 folders `work/2026-12-*` (32 fires, 3 audits), the committed code against the changed code, read only, in memory. `git status --short work/ runs/` shows no past fire touched.

| Reading | Drops | Questions before | Questions after |
|---|---|---|---|
| `--drops` as it runs today (triage file and run record) | 568 | 23 | 26 |
| Triage file alone, as in Phase 2 of a fire | 197 | 5 | 6 |
| Logged lines of the run record alone, as in the final gate | 394 | 22 | 25 |

These counts apply today's check to every fire, also to those before v4.157, when the check did not exist. 3 of 35 fires get a new question, one each. The final gate itself applies the check from v4.157 on, so of the three only 12-27 would warn there.

| Fire (prompt version) | New question | Verdict |
|---|---|---|
| 2026-12-27T0355Z (v4.163) | Apinizer, three bypasses, 9.8. Asked on the triage text and on the logged line | Wanted |
| 2026-12-17T0355Z (v4.144) | Batch of old KEV rows. Names Zyxel CVE-2022-0342, 9.8, an exploited authentication bypass of a firewall | Right by the rule |
| 2026-12-02T1823Z (v4.44) | WatchGuard Endpoint Security, 9.5, kernel driver parser | Arguable. An endpoint agent is not in the product classes of record 0028, and the check does not read the class |

Rows that count as critical and open without a login rise from 180 to 215. The `auth` field brings all three new questions. The bypass rule and the short form "auth bypass" bring none in December. They cover a row whose `auth` field is silent.

Per fire: triage drops, logged drops, drops read by `--drops`, then questions before and after for `--drops`, for triage alone and for logged lines alone.

```
2026-12-01T0356Z-intel 28 3 29 0 0 0 0 0 0
2026-12-02T0355Z-intel 22 3 21 0 0 0 0 0 0
2026-12-02T1135Z-intel 0 5 5 2 2 0 0 2 2
2026-12-02T1325Z-intel 0 7 7 0 0 0 0 0 0
2026-12-02T1507Z-intel 0 7 7 0 0 0 0 0 0
2026-12-02T1611Z-intel 5 7 12 0 0 0 0 0 0
2026-12-02T1823Z-intel 0 12 12 0 1 0 0 0 1
2026-12-02T2049Z-intel 0 8 8 0 0 0 0 0 0
2026-12-02T2329Z-intel 0 5 5 1 1 0 0 1 1
2026-12-03T0356Z-intel 0 6 6 1 1 0 0 1 1
2026-12-04T0355Z-intel 0 15 15 0 0 0 0 0 0
2026-12-05T0355Z-intel 15 12 25 3 3 2 2 2 2
2026-12-06T0355Z-intel 0 9 9 0 0 0 0 0 0
2026-12-06T1406Z-audit 0 0 0 0 0 0 0 0 0
2026-12-07T0356Z-intel 0 6 6 0 0 0 0 0 0
2026-12-10T0355Z-intel 0 31 31 5 5 0 0 5 5
2026-12-11T0355Z-intel 0 17 17 2 2 0 0 2 2
2026-12-12T0356Z-intel 17 17 32 1 1 0 0 1 1
2026-12-13T0356Z-intel 9 9 18 0 0 0 0 0 0
2026-12-13T1406Z-audit 0 2 2 0 0 0 0 0 0
2026-12-14T0355Z-intel 11 13 23 0 0 0 0 0 0
2026-12-15T0355Z-intel 0 24 24 0 0 0 0 0 0
2026-12-16T0355Z-intel 0 13 13 0 0 0 0 0 0
2026-12-17T0355Z-intel 0 17 17 0 1 0 0 0 1
2026-12-18T0355Z-intel 25 24 45 2 2 2 2 2 2
2026-12-19T0355Z-intel 0 20 20 2 2 0 0 2 2
2026-12-20T0355Z-intel 13 12 24 0 0 0 0 0 0
2026-12-20T1406Z-audit 0 1 1 0 0 0 0 0 0
2026-12-21T0355Z-intel 6 6 12 0 0 0 0 0 0
2026-12-22T0355Z-intel 0 18 18 2 2 0 0 2 2
2026-12-23T0355Z-intel 0 21 21 1 1 0 0 1 1
2026-12-24T0355Z-intel 17 15 30 1 1 1 1 1 1
2026-12-25T0355Z-intel 9 8 16 0 0 0 0 0 0
2026-12-26T0355Z-intel 10 11 20 0 0 0 0 0 0
2026-12-27T0355Z-intel 10 10 17 0 1 0 1 0 1
total 197 394 568 23 26 5 6 22 25
```

On 12-27 the command prints the question once, on the logged line, because a logged line replaces the triage text of the same CVE. The triage text is questioned when no record exists yet, as in Phase 2. The new test covers both.

## Limits

- **A drop is still questioned only when its reason holds a generic phrase** ("no exploitation", "patch cycle", "not in KEV"). That is the rule of record 0028. A drop that names neither a generic phrase nor a precondition passes. Asking there too would add 9 questions over December. I did not build it, because it goes beyond the field `auth`.
- The patterns know wordings and no meanings.

## Side effects

- `python3 tools/check_run.py 2026-12-27T0355Z-intel` now warns once (`drop-reasons`), because that record is of v4.163. The record is immutable. `--all` does not run this check (`check_drop_reasons` is called for a single run only), so its result does not move.

## For other files

- No prompt sentence has to change. Phase 2 item 8 already asks for the precondition.
- `prompts/CHANGELOG.md`, for the integration step: "The drop check reads the field `auth` of a findings row and knows an authentication bypass. Replay over December: 23 questions before, 26 after."
- `docs/adr/0028-a-drop-names-its-precondition.md`, § Consequences, optional: "Since 2026-12-27 the check also reads the `auth` field, after three bypasses scored 9.1 to 9.8 passed it."

## Checks

- `python3 tools/test_check_run.py`: 98/98 passed.
- Skills: `engineering:testing-strategy` before the test. `engineering:debug` was not used, the one failing case after the change was a wrong fixture in the new test.
- Record 0028 § Reopen when: "The audit's item 16 still finds critical or high items that were dropped first, or finds the warning wrong on new fires." The decision stays as it is, this repairs its check.
- `python3 tools/test_prompt_commands.py`: 6/7 passed. It fails on `run_record.py verification ingest ... --role`. This lane touched neither file. An unchanged copy of HEAD also gives 6/7.

## Fix round after the cold review of Wave 1

An `auth` value "none specified", "none disclosed", "not specified", "not disclosed", "unspecified" or "undisclosed" now says nothing, like "none stated". The same goes for "none described" and "not described". Such a row counts only when it is an authentication bypass. The new test holds a line for the first five. `python3 tools/test_check_run.py`: 98/98 passed. The replay is the same per fire: 23 questions before, 26 after.
