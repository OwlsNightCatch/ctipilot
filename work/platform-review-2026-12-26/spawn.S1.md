# Fix set S1: site pages

Read `work/platform-review-2026-12-26/spawn.common.md` first. It holds the rules and the output contract. Your report file is `work/platform-review-2026-12-26/impl/S1.md`.

**Your files:** `site/build.py`, `site/content_model.py`, `site/reader_view.py`, `site/cve_stream.py`, `site/cve_history.py`, `site/test_build.py`, `site/test_cve_pages.py`, `site/README.md`, `site/assets/`. Not yours: `site/stix_model.py`, `site/misp_model.py` (set S2 edits them now).

## Items

1. **F1: the CVE page and the CVE data list Fix and Affected per entry.** Today the newest entry wins (`site/build.py:6026`), so 6 CVEs show another product's fix (CVE-2026-109618 has 12 entries and shows a printer vendor's fix). Evidence: `work/architecture-challenge-2026-12-26/lanes/E.md` finding 1. Build: for a CVE that stands in more than one entry, show each entry's product, Fix and Affected with a link to the entry. A CVE with one entry looks as before. Apply the same rule wherever a data file takes fix or affected from the newest entry (`data/cves.json` and others, find them). If `site/stix_model.py` or `site/misp_model.py` hold the same rule, report it under "Needed elsewhere" for set S2. Replay: list the 28 multi-entry CVEs before and after, show CVE-2026-109618.
2. **F4: feed items carry the priority.** `site/build.py:10722` and `:10782`: items in the feeds carry no priority. Add the priority as a feed category (and keep the title form unless a priority prefix is clearly better for a feed reader, say which you chose and why). Evidence: `lanes/G.md` finding 1, P2.
3. **F11: the build prints the site size and warns at 700 MiB.** The host's limit is 1 GB. Print the output size in MiB and the file count at the end of `site/build.py`. Above 700 MiB it is a build warning in the existing self-check form. Today it is about 382 MiB, so no warning fires. The threshold is a named constant with the reason in a comment.
4. **F12: on a phone the task block stands above the fact grid** on a finding page ("Do now" starts about one screen down today, `lanes/G.md` finding 6). CSS order only if possible. Check with a phone screenshot before and after (Chromium and Playwright are installed, `require('playwright')` works, do not install anything. Emulate a current iPhone. Keep screenshots under `/tmp/pr-S1/`).
5. **F12: the CVSS version.** Set T4 adds an optional frontmatter key `cvss_version` beside the score on a CVE row (the score field stays a bare number, because `content_model.cvss_score` and every data file read it as a number). Where the site shows a CVSS score and the row has `cvss_version`, show the version with it (for example "CVSS 4.0: 9.3"). Carry the key into the data files that hold the score. Old rows without the key look as before.
6. **Site documentation.** Update `site/README.md` for what you changed.

Not in your set, do not build: time groups for tasks (cut by the cold review), an issue link per entry, outcome tiles, removing entity pages. The analytics script waits for the operator's answer, leave it.

Run `python3 site/test_build.py` and `python3 site/test_cve_pages.py`. Build into a scratch output if the script allows it. If the build writes into the repo, check `git status --short` and report which tracked files a build changes.
