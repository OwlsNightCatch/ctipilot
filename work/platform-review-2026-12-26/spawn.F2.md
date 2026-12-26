# Fix round 1, site: what the cold review found

Read `work/platform-review-2026-12-26/spawn.common.md` first (rules and output contract). Then `work/platform-review-2026-12-26/cold.md` (finding 4 in full) and `contracts.md` (C1). Your report file is `work/platform-review-2026-12-26/impl/F2.md`.

**Your files:** everything under `site/`. Not yours: `tools/` (another implementer fixes the tool findings now and writes one function there that decides whether a URL is a CVE record page: do not import it, the site has its own small helper, and say in your report where the two must agree), prompts, docs.

## Items

1. **Finding 4 of `cold.md`.** The "Sources" row of an entry page, `source_count` in `briefbook.json` and the verification fallback (`site/build.py` near `:3344` and `:3372`) count the CVE record page as a source. C1 says it never counts. Find every place on the site that counts or ranks sources (pages, data files, STIX and MISP exports, feeds) and leave the CVE record page out of the count, while the link itself stays visible in the list of references, marked for what it is ("CVE record, fix data"). Decide on the unquoted, lower-cased host and path, so that a spelling variant is treated the same. No entry in the store cites such a page yet, so test with a fixture and confirm that today's build output is unchanged (diff the data files of a build before and after your change).
2. **A stale comment:** the CSP comment near `site/build.py:8340` still describes the script host as allowed (`impl/X.md`, last list). Correct it to what the code does.

Run `python3 site/test_build.py`, `python3 site/test_cve_pages.py`, `python3 site/test_exports_guidance.py` and one full `python3 site/build.py` (report warnings and the size line).
