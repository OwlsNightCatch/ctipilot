**Verdict: ship after fixes.** Nothing found breaks a fire. Findings 1 and 2 are small and should go in before the push. The rest can follow.

# Findings

## 1. Wrong output: a spelling variant of the CVE record page passes every C1 condition and counts as a source
- `tools/check_run.py:196` (blocked pattern `^/CVERecord`) and `_is_cve_record` (226-229). Both compare the path case-sensitively and undecoded.
- An entry (v4.163, `multi-source`) with one vendor advisory plus the page. `counted_sources` returns:
  - `https://www.cve.org/CVERecord?id=…`: 1 (right)
  - `https://www.cve.org/cverecord?id=…`: 2
  - `https://www.cve.org/%43VERecord?id=…`: 2
- With the lower-case path the gate gives no FAIL, in `sources[]` or inline. So role, CVE id, version and the two-source rule are all skipped. `extract` reads the lower-case form, because `CVE_PAGE_RE` in `tools/fetch_source.py:3835` has `re.I`, so the body is cached and looks normal to a verifier.
- The gap in the blocked pattern is older than this release. New is that C1 rests on it.
- Smallest fix: `unquote(path).lower()` in `_is_cve_record`, and that function (or the same normalised path) for the cve.org pattern at line 196. Exactly one spelling stays allowed by `CVE_RECORD_PAGE_RE`. Add both variants to the C1 test.

## 2. Drift: no test holds the operator's C2 decision
- `tools/check_run.py:7210`, `tools/test_check_run.py:2219-2246`.
- I set `QUESTION_ESTATE_GUESS_DROPS = False` in a clone: `test_check_run.py` still passes 94/94. The tests pass `estate_guess=` or set the switch themselves, so none reads the shipped value.
- Smallest fix: `assert cr.QUESTION_ESTATE_GUESS_DROPS is True` in `test_the_estate_rule_waits_for_its_switch_and_its_version`, before it sets the switch.

## 3. Drift: the C2 check misses the wording "no constituency nexus"
- `tools/check_run.py` `_USE` (7212) and `_ESTATE_GUESS_RE` (7214).
- Replay of all borderline drops since 2026-10-01: 18 questioned. Missed, although the drop is a plain estate guess on an exploited flaw: 2026-11-14 UnrealIRCd CVE-2026-114713 ("KEV 2026-11-13, vendor says exploited — no constituency nexus … doubt about relevance resolves to drop") and 2026-12-10 WhatsApp CVE-2026-23871 ("KEV … no actor, no constituency path").
- Constructed lines "rarely deployed in Switzerland" and "little footprint in Swiss administrations" are missed too.
- The prompt rule (`cti-run.md:94`) still binds. Only the reminder is absent, and it is a WARN.
- Smallest fix: add `nexus|path|relevance` to `_USE`, then replay. ADR 0054 should say that the check knows wordings, not meanings.

## 4. Drift: the site counts the CVE record as a source
- `site/build.py:3372` `_source_count` (the "Sources" row of the entry page and `source_count` in `briefbook.json`), and the fallback in `_verif_meta` (3344, a count of 2 reads "multi-source").
- C1 says that the page never counts. An entry with one advisory and the record page would show two sources. The fallback matters only for an entry without a `verification` value, which the gate does not let through for new ones.
- Smallest fix: skip that page in both counts.

## 5. Nit: the tag `[new]` or `[raised]` goes to the phone
- `tools/publish_run.py:738` prints `  [new] CRITICAL: …`. Line 736 and `prompts/cti-run.md:926` say to send each line "as it stands".
- Smallest fix: print the tag on the line above, or after the text in the command block.

## 6. Nit: the retry of `live` with an open `owed` row has no test
- `tools/publish_run.py:727-728`. The code is right. With the condition `outcome != "owed"` removed, `test_publish_run.py` still passes 33/33. A second `live` would then say "nothing left to notify" for a text that was never sent.
- Smallest fix: one assertion that `announce` prints the text again while the row is `owed`.

## 7. Nit: a second `pipeline` message in one run replaces the first
- `tools/run_record.py:1439-1444`: rows are keyed by `about`. "Every notification leaves a record" (ADR 0057) does not hold for two pipeline messages.
- Smallest fix: append for `pipeline`, or state the limit in 0057.

## 8. Nit: an internal correction that changes a task gets no message
- An `internal: true` correction that changes `actions` of a high entry of the last 30 days passes the entry tool without a word (fixture run). The prompt (step 3a) and ADR 0060 forbid it "unless only the wording changed", and leave the judgement to the composer.
- Smallest fix: a note from `entry_record.py add`, as it prints for a quiet update.

## 9. Nit: `TEXT_FORMAT_AT` is right only if the release lands before the next fire
- `site/stix_model.py:254`, value `2026-12-26T16:30:00Z`.
- An entry that a v4.162 fire publishes or changes after that moment gets new export text while its `modified` stays. No such entry exists now (0 silent changes against `origin/main`).
- Smallest fix: if the merge comes after the 2026-12-27 03:55 fire, set the constant to the merge time.

## 10. Unconfirmed
- `tools/revision_watch.py`: a cited CVE record page holds the record's `updated` date, so a change of metadata alone may be reported as a changed advisory.
- `cves.json` / `cves.csv`: `affected` and `fixed` join the texts of several entries with a headline as the label where no product is named (CVE-2025-41450). A headline can hold ": ", so a consumer cannot split the text safely. `by_entry` is the safe field.

# Checked and found sound

- **Gate:** `check_run.py --all --no-link-check`: 37 pass, 0 warn, 0 fail, 30 acknowledged. Per run: 12-23, 12-24 and 12-26 exit 0. 12-25 exits 1 on `labelled-lines` (SEPPmail, no Defender takeaway). `origin/main` gives the same FAIL, so it is old.
- **A v4.163 fire (the last four, relabelled in a clone):** new WARNs are `cvss-version` and `source-label`, as intended. A `run-counters` FAIL on 12-23 to 12-25 comes from the relabelling (later runs' entities), that check is unchanged.
- **Tests:** 44 test files under `tools/` pass, `site/test_build.py`, `test_cve_pages.py` 120/120, `test_exports_guidance.py` 39/39. `test_prompt_commands.py` 7/7, `compose_prompts.py --check` in sync, `adr.py check` 64 records and 0 problems, `fork_sync.py check` ok.
- **C1, exact spelling:** refused with one other source, as primary, for a foreign CVE id, on an entry before v4.163, as http, without www, with a fragment, as API address, inline only. `extract` and `cve-record` read it through one fixed host and cache it under the page address.
- **C2:** `--drops` works without network and before a run record exists. The ServiceNow, Movable Type and OpenEMR drops are questioned.
- **C3, C3a:** required, refused and accepted as decided, `updated_at` stays. A returned correction shows on the landing page as "Tasks corrected", in `alerts.json` and in the signal feed (built with a fixture).
- **C4:** hash matches `HASHES`, the CSP no longer lists the script host, the pages carry `integrity` and `crossorigin`, an empty `script_file` keeps the old way.
- **Notifications:** 16 texts since November replayed, 255 to 361 characters. Only critical findings, new or newly raised. Nothing new is sent.
- **Old data:** both sites built. No page removed, all entry `.md` files identical, feeds equal but for `<category>` and one description, `actions.json` and `alerts.json` differ only by the key `cvss_version`. STIX 5,284 objects with the same ids: no `modified` goes backwards, none lies in the future, none changed silently. MISP 1,315 events: no timestamp goes backwards.
- **Mutations that the tests do catch:** `counted_sources`, the foreign CVE id, the version gates of C1 and C3, `CORRECTION_RETURN_DAYS`, the age test, an `owed` row over an outcome, `TEXT_FORMAT_AT`.

# Not checked

- `publish_run.py push`, `live` and `notified` against a real remote (not allowed), and how much of a line the phone shows.
- The pages in a browser. `site/browser_check.js` was only parsed.
- The vulnerability layer with a filled profile, beyond its own tests. `docs/architecture.md`, `docs/operator-patches.md` and `docs/customization.md` in full.
- The replay numbers in ADRs 0056, 0058, 0059, 0063 and 0064. Whether `umami.js` equals the file at the upstream host today.
