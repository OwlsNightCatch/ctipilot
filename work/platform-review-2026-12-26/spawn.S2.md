# Fix set S2: site exports (STIX and MISP)

Read `work/platform-review-2026-12-26/spawn.common.md` first. It holds the rules and the output contract. Your report file is `work/platform-review-2026-12-26/impl/S2.md`.

**Your files:** `site/stix_model.py`, `site/misp_model.py`, and a new test file `site/test_exports_guidance.py`. Not yours: `site/build.py`, `site/test_build.py`, `site/content_model.py` (set S1 edits them now). If you need a change there, report it under "Needed elsewhere".

## Items

1. **F12: guidance and tasks reach a STIX consumer.** Evidence: `work/architecture-challenge-2026-12-26/lanes/G.md` finding 2 and P3, and the cold review `lanes/cold.md` R18. The four guidance lines (Exposure, Detection, Triage, Defender takeaway) sit only in the platform's own STIX extension, which `pycti` does not read and the `misp-stix` converter loses. `actions[]` is in neither the STIX export nor the MISP feed (the MISP feed keeps the guidance, `site/misp_model.py:175`). Build: add the guidance text and the tasks to the report `description` in the STIX export, in a fixed readable form. Add the tasks to the MISP feed as a text attribute. **Keep the extension keys** (removing them breaks the published `stix/extension-schema.json`).
2. **Decide how `modified` moves.** The description of old reports changes with item 1. The project's own note says "any change bumps modified" (`.claude/memory/stix-export-layer.md`, read it). Find out how `modified` is computed today, choose the rule that keeps a STIX consumer correct (a consumer that sees unchanged `modified` will not re-read the object), and say in your report what you chose, why, and what a consumer sees on the first build after the change.
3. **The fix per entry.** Set S1 changes the CVE page so that a CVE in several entries lists Fix and Affected per entry instead of "newest entry wins". If the STIX or MISP export takes a vulnerability's fix or affected text from the newest entry, apply the same rule there (per entry, or per report object). If the rule lives outside your files, report it.
4. **Validate.** The OASIS `stix2-validator` may be installed only in a virtual environment under `/tmp/pr-S2/venv`, never in the system or the repo. Validate the built bundle before and after. Two known errors come from two rows of `state/cves_seen.json` that hold an entry id as a URL (set T3 fixes those rows now, so they may or may not be gone when you build). Your change must add no error. If PyMISP is available in the same scratch environment, load the newest MISP event before and after.

Not in your set: the TLP and distribution label (waits for a first instance), a TAXII server, new object types.

To build the exports, find how `site/build.py` calls your modules and call them the same way into `/tmp/pr-S2/out`. Do not let a build write into the repo tree. If it must, check `git status --short` and restore only files your build regenerated.
