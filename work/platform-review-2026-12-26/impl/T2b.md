# T2b: the fetch tool reads the CVE record page

Files changed: `tools/fetch_source.py`, `tools/test_fetch_source_extract.py`, `tools/lookup.py`, `tools/test_lookup.py`, `.claude/memory/site-landing-live-brief.md`. Nothing else.

## 1. `extract` reads the CVE record page: shipped

- **Change.** `structured_page` (`tools/fetch_source.py:2872`) reads `https://www.cve.org/CVERecord?id=CVE-…` through the API that `cve-record` uses. `has_structured_read` (`:3145`) says so, which is what sends the gate's page checks to `extract` for this host. The body is cached under the cited URL, so `cached` and `--grep` work.
- **Where I left the integrator's patch.** The patch cached the lookup view. That view cuts the description at 600 characters, a fix text at 1,500, the products at 8, the versions at 6 and the references at 8, and its first line is the tool's own advice. A quote from a cut part would have read as absent. `cve_record_text` (`:3928`) prints the same lines uncut, without the advice, and adds the `affected` rows of the ADP containers.
- **Also: `cve-record` with `--run` caches the page text** under the same URL (`:8179`), as `enisa-euvd advisory` and `ncsc-csh post` do. A fire that read the record that way needs no second read.
- **Not read:** other pages of cve.org, `cve.mitre.org`, NVD and the API address. They behave as before.
- **Tests.** `test_a_cve_record_page_reads_whole_through_its_api_record` and `test_a_cve_record_page_is_cached_under_the_url_an_entry_cites`. Both failed before the change. Fixtures only, no network.
- **Live read.** One record, CVE-2026-146670 (Evidian), in a scratch copy. `extract` returned 2,163 characters with all five builds and the workaround, behind the two header marks. `cached` found the file and `--grep` found the last build. The gate's own reader (`_page_skeletons`, cache only) got one body of 1,678 letters and digits, above its floor of 600. It found a build line and a workaround sentence in it, and did not find an invented version.

## 2. The tool's own words: shipped

One constant, `CVE_CITE_RULE` (`:3836`): "cite the advisory it references. The record's page (…) may be cited beside it for a fixed version or a workaround only, never as the source of a finding, and never this API or NVD". It stands in the head line of `cve-record` and on stderr of each `extract` of such a page. The `cve-record` help says the same in short. Test: `test_cve_record_lines_put_the_vendor_advisory_and_cisa_adp_first`, which failed before.

## 3. `lookup.py` prints the CVSS version: shipped

`record` (`:213`) carries `cvss_version` through `content_model.cvss_version`, and `_cve_lines` (`:242`) prints `CVE-… (CVSS 4.0: 9.3)`, the wording of the site. A row without a version prints as before, and a version without a score prints nothing. Test: `test_a_score_names_its_cvss_version_when_the_row_has_one`, failed before. No entry in the store has the field yet, so no lookup of today changes in text. `--json` gains the key.

## 4. Memory line: shipped

`.claude/memory/site-landing-live-brief.md:41`: no notification hook exists, `publish_run.py live` builds the text, consumers poll.

## Checks

`test_fetch_source_*`: extract 80, marks 9, msrc 6, news 16, oracle 3, pdf 14. `test_lookup` 13. Neighbours: `test_revision_watch` 37, `test_claim_ledger` 61, `test_prompt_commands` 7, `test_plan_sweep` 64, `test_findings_close` 11, `test_vuln` 127. All passed. `check_run.py --all` not run, as briefed. Scratch deleted.

## Limits

- The Evidian record holds a typed `\n` (backslash and letter) in its workaround text. The tool prints the record's text as it stands. A quote that runs across such a mark will not match, a quote inside one paragraph does.
- A very short record may stay under the gate's floor of 600 letters and digits. The gate then counts the page as unread, as it does for any short page.

## Needed elsewhere

1. **`tools/check_run.py`, `check_kev_tags` (near `:5942`).** Now that the body is cached, a cited CVE record can satisfy the check that a `cisa-kev` tag rests on a cited page: CISA's part of the record prints "KEV: added …". I confirmed it with a fixture record (`_cached_page_names_kev` returned True). C1 allows the record for fix data only. Change `for u in urls if u.startswith("https://")` to `for u in urls if u.startswith("https://") and not _is_cve_record(u)`, with a test.
2. **`prompts/cti-run.md:516`.** "The page is a script shell, so `cve-record` is how it is read." becomes "`extract` on that URL reads the record behind the page, uncut (quote the URL in the shell). `cve-record` with `--run` caches the same text under it."
3. **`.claude/agents/cti-verification.md:102`.** "a script shell, so read it with that command" becomes "`extract` and `cached` read the record behind it".
4. **`docs/adr/0055`, Consequences.** "A fire has to read the record with `fetch_source.py cve-record`, which prints the solution and workaround texts since v4.163." becomes "A fire reads the record with `fetch_source.py cve-record` or `extract` on the page's URL. Both cache its text under the URL an entry cites, so the gate's quote check and the verifier read it."
5. **`prompts/CHANGELOG.md`, v4.163.** "`extract` reads a CVE record page (`cve.org/CVERecord?id=…`) through the CVE Services API, and `cve-record` with `--run` caches the same text under that URL. `lookup.py` prints the CVSS version of a score."
6. No new command, option, entry field or config key.
