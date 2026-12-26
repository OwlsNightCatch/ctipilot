# P: prompts, agent definitions, session rules

Release v4.163. Nothing committed. Net lines: `prompts/cti-run.md` **+17** (967 to 984), `prompts/quality-audit.md` **0** (283, nine lines rewritten, some longer).
`impl/T4b.md` and `impl/S1b.md` did not exist when I finished. I read T4b's working code (`entry_record.py`, `check_run.py`) and the texts match it. The site side of C3 and C4 I took from `contracts.md`.

## Files changed

| File | What changed |
|---|---|
| `prompts/cti-run.md` | Banner. Guard 12 (`addresses_ai`). PD-2 and PD-12 (CVE record exception). PD-4 (EPSS out). PD-5 (`multi-source` with credibility 2). PD-11 (C2). Phase 2 (`triage.json` with reasons, `--drops`). Phase 4: the CVE record rule, `cvss_version`, corrections in step 3a (C3), no more "notification hooks". Phase 6 `state_edit` comment. Phase 7 "Notify". Invariant 19 names the notification rows |
| `prompts/quality-audit.md` | Banner. `final_verdict` and `--error-rate-since`. Items 7 and 16. Recommendations expire after three reports. Change line on corrections (C3). Notifications in the publish step. Two one-time tasks |
| `prompts/CHANGELOG.md` | Entry 4.163, 79 lines |
| `prompts/entry-template.md` | `cvss_version` in, `epss` out, the example correction carries a change line |
| `prompts/check-run-fixes.md` | Rows changed: `blocked-source`, `cve-epss`, `cvss-format`, `change-line`, `drop-reasons`. New: `cvss-version`, `source-label`, `drop-reasons` (estate guess), `run-record` (notifications) |
| `prompts/computed-advisory.md` | Step 4 (the record's own words), step 7 (a CVE record page alone is no citable page) |
| `prompts/verification.md` | One paragraph on the CVE record |
| `prompts/platform-review.md`, `architecture-challenge.md` | Header. Three checks before a proposal, stated once in the first and pointed to in the second |
| `.claude/agents/cti-research.md` | C1, C2, the two marks, `cve-record` output, `cve_table` keys, trace of a threat model question |
| `.claude/agents/cti-verification.md` | C1 (other use is a finding), C2 (the guess is no ground for irrelevance), C3, the two marks |
| `CLAUDE.md` | Key commands (`--drops`, `notify`, `notified`, `--error-rate-since`). Changelog rule (C3). Citation rule (C1). Notification policy: each one is recorded |
| `threat-model/README.md`, `config/product-names.yaml` | One sentence, one comment |

## "Needed elsewhere" requests

| Request | Result |
|---|---|
| T1-2 `computed-advisory.md` step 4 | Changed. T1 wrote "if only the record states it, leave it out". The operator's fourth answer allows the citation, so the record is cited for that fact |
| T1-3 comment in `product-names.yaml`, T1-5 CHANGELOG | Taken |
| T2-1 `cve-record` item, T2-3 marks, T2-4 guard 12 | Taken |
| T2-2 "not public" needs a look at the record | Changed. Its second half ("the record is still not a source") is replaced by C1 |
| T3-2 threat model README, T3-4 research definition, T3-5 comment, T3-6 CHANGELOG | Taken |
| T4-1 Phase 2, T4-2 estate rule, T4-3 `cvss_version` and PD-5, T4-4 template, T4-6 `cve_table`, T4-7 fix rows, T4-10 CLAUDE.md | Taken |
| T5 Phase 7, publish step of the audit, `cti-run.md:607`, `final_verdict`, CLAUDE.md | Taken |
| T5 item 16 "supports no cadence proposal" | Changed to "supports no conclusion", because the cadence is the operator's |
| S1, S2 | They ask for nothing in my files |
| T1-1, T1-4, T2-5, T3-1, T3-3, T4-5, T4-8, T4-9, T5 `docs/` and `check_run.py`, S1 1 to 8, S2 | Left, not my files. See below for those no set seems to own |

## Operator answers

- **C1** stands in `cti-run.md` Phase 4 § Canonical phrasing, and the other places point there or repeat the one sentence an agent needs.
- **C2** stands in PD-11. I added it to the research definition and to verifier check 12 as well, because those agents do not read PD-11. That is one step more than the contract asks.
- **C3** stands in Phase 4 step 3a.
- **C4** needs no prompt text. The CHANGELOG names it.

## Checks

| Command | Result |
|---|---|
| `python3 tools/compose_prompts.py --check` | all four files `in-sync` |
| `python3 tools/test_prompt_commands.py -v` | `7/7 passed`. It failed once on a version number in `quality-audit.md` item 16. The task now names a date |
| `python3 tools/prompt_section.py cti-run --list`, `quality-audit --list` | 54 and 15 lines. Phase 7 read back by heading |
| Added lines searched for em dashes and semicolons | Only in lines that had them before, and the CHANGELOG heading |
| `check_run.py --all`, `test_check_run.py` | Not run. T4b was editing the gate |

## Needed elsewhere

1. **`tools/fetch_source.py`, in no set.** The page the operator now allows cannot be read by `extract`: on `CVERecord?id=CVE-2026-146670` it failed on every transport. `cve-record` prints the text and caches nothing. So the quote and citation checks and the verifier's `cached` read find no body for such a citation, and the gate counts those clauses as "not machine-checkable". Its output also still says "never cve.org". I tried this in a scratch copy, and `extract` and `cached --grep` then returned all five Evidian builds. In the function that ends with the `REDHAT_CVE_RE` branch, before its `return None` (near `:2872`):
   ```python
    m = re.match(r"https://www\.cve\.org/CVERecord\?id=(CVE-\d{4}-\d{4,})$", url.strip(), re.I)
    if m:
        return "\n".join(cve_record_lines(fetch_json(CVE_API + m.group(1).upper()))) + "\n", "cve-api"
   ```
   At `:3874` replace "a lookup: cite the advisory it references, never cve.org or this API" with "a lookup: cite the advisory it references. The record's page may be cited for a fixed version or a workaround only, never this API". The comment at `:3823` says the same old rule. It needs a test. When it ships, "The page is a script shell, so `cve-record` is how it is read" (`cti-run.md` § Canonical phrasing, and the same words in `cti-verification.md` § Reading pages) becomes "`extract` reads the record behind the page".
2. **`.claude/memory/stix-export-layer.md`**: S2 asks for a note on `TEXT_FORMAT_AT`. `.claude/memory/site-landing-live-brief.md:42` still speaks of "notification hooks". No set owns the memory.
3. **`tools/lookup.py:213`** (`cvss_version`, S1-6) and **`site/browser_check.js`** (S1-1), if no set took them.
4. **`site/stix_model.py` `TEXT_FORMAT_AT`** has to be not earlier than the last entry change before the deploy (S2). Check it at commit.
5. The CHANGELOG names records 0054 to 0064 by the files set D wrote. Correct the numbers if they move. It states the C3 mark on the site and C4 as shipped, so check both against `impl/S1b.md`.

## For the commander to decide

- Patch 1 above: ship it in v4.163 or later. I recommend now, because C1 is weak without it.
- An `internal: true` correction may still lower the priority of a high entry without a line (quality-audit item 12). C3 excludes internal records, so I left it. The reader does not learn of such a change.
- Google's news feed, which `news-search` uses today, allows personal, non-commercial use only (T2). Nobody changed that. It is a question for the operator.
