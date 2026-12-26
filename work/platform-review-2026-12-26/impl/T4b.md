# T4b: the gate and the entry tool, second pass

Files changed: `tools/check_run.py`, `tools/entry_record.py`, `tools/claim_ledger.py`, their three tests, `tools/threat_records.py` (one docstring).
Tests: `test_check_run.py` 93/93, `test_entry_record.py` 38/38, `test_claim_ledger.py` 61/61, `test_threat_model.py` 44/44, `test_prompt_commands.py` 7/7.
Store: `check_run.py --all --no-link-check`: `37 pass · 0 warn · 0 fail · 30 acknowledged`. No version complaint.

## 1. C1, the CVE record as a citation. Shipped in the gate, one gap in `fetch_source.py`

- `cve_record_defect` (`check_run.py:237`) holds the contract: the exact address, `corroborating`, another source that is primary, the id in `cves[]`. `check_blocked_sources` (`:2178`) applies it to `sources[]` and to body links. A body link passes only when `sources[]` holds the allowed row.
- The version is that of the run that **first published** the entry. An older entry that a new fire updates may not cite the record (contract: "old entries are untouched"). So the Evidian entry of 12-23, where the case comes from, cannot use the exception.
- `counted_sources` (`:231`) leaves the CVE record out of: `multi-source` (new FAIL `single-source-flag` when fewer than two others stand beside it, closed sources still count), the national-CERT hint, `aggregator-only`, and the page a `cisa-kev` status rests on. `source-label` counts no sources, so nothing changed there.
- `www.cve.org` joined `_JS_RENDERED_HOSTS` (`:2801`): the page is a shell of 880 bytes.
- Decision records 0011 and the others do not cover the ban. It stood in the gate and the prompts only. 0055 (new) matches what is built.
- Tests: `test_the_cve_record_page_may_be_cited_for_fix_data_only_in_one_form` (1 allowed, 14 refused cases), `test_the_cve_record_never_counts_as_a_source`, `test_a_kev_status_never_rests_on_the_cve_record`, and the end-to-end test reads the run version.
- Replay: 264 entries since 2026-11-01, 0 blocked and 0 refused labels before and after. No entry of the store cites cve.org.
- **Gap:** no tool reads the page the entry cites. `extract` fails on it after trying the reader service, so the gate and the verifier cannot compare a build with the page. See "Needed elsewhere" 1.

## 2. C2. Shipped

- `QUESTION_ESTATE_GUESS_DROPS = True` (`:7210`).
- Replay over the 31 intel records of December (379 drop lines): 21 questions, 16 as before plus **the same five** of `impl/T4.md`: Movable Type and EDocman (12-02), OpenEMR (12-05), ServiceNow (12-18), Movable Type (12-23).

## 3. C3, the line of a correction. Shipped

- `correction_moves` (`entry_record.py:670`): reader-facing `correction`, critical or high before or after, and `priority`, `actions` or `immediate_action` changed in either direction. The line is then required, and any other correction is refused one. `add`, `amend`, `apply` and the gate share `change_problems` (`:682`).
- **Read from the diff, not from the record's `fields`.** The gate already holds `fields` to the diff (`changelog-fields`). A field named without a change asks for no line, otherwise the tool would demand a line whose kind it then refuses. Once the record is committed there is no diff, and then `fields` decides whether it may carry a line.
- Kinds: `priority` and `action` always fit their case, also for a lowered priority. A kind the diff supports for an update (`fix`, `affected`, `check`) is accepted too.
- `updated_at` does not move. The gate asks from v4.163 on (`check_change_lines`, `:7633`), records of earlier runs keep the old rule.
- Tests: `test_a_correction_of_a_task_or_priority_returns_a_critical_or_high_entry` (8 cases), `test_a_correction_line_stays_off_every_other_record`, `test_apply_takes_the_line_of_a_correction`, `test_the_gate_asks_corrections_for_a_line_from_v4163_on`. `test_diff_names_changed_fields` got a line, because it raises a priority to high.
- Replay on real before and after states from git:

| Reader-facing corrections | Would return |
|---|---|
| since 2026-10-26 (the 73 of the challenge) | **17**, the challenge's number |
| since 2026-10-01 (266) | 80, 59 of them on two days of old-entry review (10-11: 28, 10-21: 31) |

- The 73 are the corrections since 2026-10-26, not since 2026-10-01 as the set file says.
- **Watch this:** the rule knows no age. A review day that re-rates old entries puts them all into the brief. On 12-20 it would have been 8, some from May to August. The contract has no limit, so I built none.
- Not covered by the contract: 3 `internal` corrections since October changed the priority of a critical or high entry (CertiGhost, Ivanti CVE-2026-104935, Drupal SA-CORE-2026-014). `internal: true` still avoids the line when the priority goes down. See "Needed elsewhere" 4.

## 4. Notification rows. Shipped

- `notification_problems` (`check_run.py:6300`), called in the store loop (`--all`) beside the `publish_status` check: the FAILs and the 24 h WARN as T5 wrote them. A record without the key passes (all 309 today). Run scope does not check the rows.
- Test: `test_notification_rows_are_well_formed_and_do_not_stay_owed`.

## 5. `cvss_version` in the ledger. Shipped, with two changes to the wording of the item

- The claim holds the key only where the row has a value. A null key would give every older row a new claim id, and the audit knows a settled claim by its id.
- `_CVE_KEYS` was not extended: the tokenizer splits the key into `cvss` and `version`, so the entry would never match. The key is cut from the text before the search instead (`claim_ledger.py:1344`).
- Test: `test_a_cves_claim_shows_the_cvss_version_beside_the_score`.

## 6 and 7. Shipped

Docstring of `tasks` (`threat_records.py:724`). `ARCH_REVIEW_FROM` stays `(4, 163)` and is the one constant for C1, C2 and C3.

## Needed elsewhere

The prompts, `check-run-fixes.md`, `docs/pipeline.md`, the verifier definition and records 0054, 0055 and 0060 already carry C1 to C3 in the working tree. I compared the added lines with the code: they agree. What is still missing:

1. **`tools/fetch_source.py` (tried in a scratch copy on CVE-2026-145459, it works).** `extract` reads the cited page through the CVE API, so gate and verifier see the text:
   ```python
   # beside MSRC_PAGE_RE
   CVE_PAGE_RE = re.compile(r"^https://www\.cve\.org/CVERecord\?id=(CVE-\d{4}-\d{4,})$")
   # in structured_page, before the MSRC branch
   m = CVE_PAGE_RE.match(url.strip())
   if m:
       return "\n".join(cve_record_lines(fetch_json(CVE_API + m.group(1)))) + "\n", "cve-api"
   # in has_structured_read: add CVE_PAGE_RE to the tuple
   ```
   Also the comment above `CVE_API` ("never a citation (check_run FAILs it)") and the header line of `cve_record_lines`: "a lookup: cite the advisory it references, never cve.org or this API" becomes "cite the advisory it references. The page https://www.cve.org/CVERecord?id=<CVE> is citable for a fixed version or a workaround only, never this API". `test_fetch_source_extract.py` asserts "never cve.org" twice.
2. **After 1**, where the prompts say the page is a script shell read with `cve-record`, add: "`extract <page>` reads the same record and caches it under the page, which the gate and the verifier compare with".
3. **`prompts/check-run-fixes.md`, `single-source-flag`:** add "FAIL: `multi-source`, but beside a CVE record page fewer than two other sources stand: add a second independent source, or label the entry `single-source`".
4. **`prompts/cti-run.md` step 3a and `prompts/quality-audit.md`:** "A correction that changes a task or the priority of a critical or high entry is never `internal`, unless only the wording of the task changed." If the operator wants the gate to hold this, it is one more line in `change_problems`.
5. **`prompts/quality-audit.md`, monthly calibration and old-entry review:** a re-rating of old critical and high entries now returns each one to the brief. The operator should know this before the next large review day.
6. **`tools/fire_review.py`, `updates()`:** it lists only `type: update`, so the audit does not see returned corrections. Let through a `correction` that has `change`, and print the type.
7. **`site/content_model.py`, comment above `CHANGE_KINDS`:** "An update returns" becomes "An update, or a correction of a task or the priority (docs/adr/0060), returns".
8. Exact wording, in case a text is rewritten. Entry lifecycle: "A `correction` carries a change line in one case, and there it must: it is not `internal`, the entry is critical or high before or after it, and it changes `actions`, `immediate_action` or `priority`. The line says what was wrong and what to do instead. `updated_at` stays." Verifier: "A claim that cites the CVE record for anything but a fixed version or a workaround is a finding."

No new command, config key or top-level path.
