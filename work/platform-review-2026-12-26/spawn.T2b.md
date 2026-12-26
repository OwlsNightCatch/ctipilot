# Fix set T2b: the fetch tool reads the CVE record page a citation may now name

Read `work/platform-review-2026-12-26/spawn.common.md` first. It holds the rules and the output contract. Then read `work/platform-review-2026-12-26/contracts.md` (C1), `impl/T2.md` (the first pass on this tool) and `impl/P.md` from "Needed elsewhere" to the end (the patch the prompts integrator tried in a scratch copy). Your report file is `work/platform-review-2026-12-26/impl/T2b.md`.

**Your files:** `tools/fetch_source.py`, `tools/test_fetch_source_*.py`, `tools/lookup.py` and its test, `.claude/memory/site-landing-live-brief.md` (one line). Not yours: everything else. Other implementers are editing `tools/check_run.py`, `site/` and `docs/` right now.

## Items

1. **`extract` reads `https://www.cve.org/CVERecord?id=CVE-…`.** The operator allowed this page as a corroborating citation for fixed versions and workarounds (C1). Today `extract` fails on it on every transport, and `cve-record` prints the record and caches nothing, so the gate's quote check and the verifier's `cached` read find no body for such a citation. Build: `extract` on this URL form reads the public CVE record (the path `cve-record` already uses), writes the text into the run's body cache under the cited URL like any page, and prints it with the normal header. `cached <URL>` and `--grep` then work. Take the integrator's patch as a starting point and judge it yourself. Tests first, with a fixture record and no network. Then one live read of one CVE record to confirm (a public record, no organization value in the request), and say which.
2. **The tool's own words.** Its output and help still say "never cve.org" or the like where they speak of citing. Make them say what C1 says: the CVE record page may be cited as a corroborating source for fixed versions and workarounds, never as the source of a finding. NVD and the API endpoints stay uncitable.
3. **`tools/lookup.py:213`:** print `cvss_version` beside the score when a CVE row has it (`impl/S1.md`, "Needed elsewhere"). Run its test.
4. **`.claude/memory/site-landing-live-brief.md:42`** speaks of "notification hooks" that do not exist. Correct the line: `publish_run.py live` builds the operator's notification text, consumers poll the feeds and data files (`impl/T5.md`).

Run every `tools/test_fetch_source_*.py` and the lookup test.
