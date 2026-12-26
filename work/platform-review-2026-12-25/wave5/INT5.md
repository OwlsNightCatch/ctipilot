# INT5: integration of v4.160

## Open, for the commander

1. **`claude-md.patch` is not applied.** `git apply --check` accepts it. `CLAUDE.md` goes from 28,971 to 29,055 bytes.
2. **`Review:` in the audit report** (section "Wave 5") waits for you.
3. **The findings in `R7.md` are not fixed here.** I read them only to avoid a conflict. When a fix changes the rules or the grouping, the replay numbers (9.6 leads a day, 22 carried) in the CHANGELOG, record 0046, the guide and the audit report need a new measurement or a sentence.
4. `check_run.py --all` and a full site build of the real repository were not run (gate agent). The full build below was a copy of the working tree with a trial state file.

## Blocker found and fixed

The first full build with real leads ended with exit 4: a vendor name of a CVE record held an em dash, and the site's self-check refuses one. `publish_run.py push` builds before it pushes, so a fire could not have published. `site/cve_stream.py` `_e()` now rewrites an em dash, control bytes and the shape `CODE<digit>` on the page. The data file keeps the record's characters. The fixture of `site/test_build.py` holds such a name, in the unit part and in the whole build.

## End-to-end run (`VULN_ROOT` in `/tmp`, live sources, run id `2026-12-26T0355Z-intel`)

| Step | Result |
|---|---|
| First read, real window | ok, 4.8 s, 13 MB cache, 0 leads, 6 critical flaws at 6 unknown vendors |
| Read from a cursor of 2026-12-19 | ok, 9.8 s, 28 MB cache, 25 leads: 15 open, 10 covered at once, 19 more carried over |
| `stream-drop` | four of the five reasons tried, not `scope`. Unknown lead and unknown reason give 2 |
| `stream-close` | 1 with 12 open leads, then 0. Second `stream` read nothing again. `--review` works |
| Full site build with that state file | first exit 4, after the fix exit 0 without a warning in 49 s. `/stream/` shows 25 leads, 10 with an entry, no dead link |

## The owners' items

- V6: review output is now `stream-review.md` (`.txt` is ignored by git). The CHANGELOG names 0046 to 0048 and `stream-leads`. No workflow patch is needed.
- P4: the merge rule exists (V6), `docs/pipeline.md` links 0046, the `CLAUDE.md` changes stand in the patch. The timeout of 600000 stays, because the hard limits add up to 7 to 10 minutes.
- S4: its three sentences stand in the guide, `architecture.md` and `private-deployment.md`.
- One sentence in the guide was false since the page exists ("Versions reach no page"). Fixed.
- Manifest: no new line. `state/` is class `instance` and `tools/`, `site/`, `docs/` are `platform`.

## Files changed

`prompts/cti-run.md`, `prompts/quality-audit.md` (banners, item 19), `prompts/CHANGELOG.md`, `docs/pipeline.md`, `docs/vulnerability-layer.md`, `docs/architecture.md`, `docs/private-deployment.md`, `docs/operating.md`, `README.md`, `docs/audits/2026-12-25-platform-review.md`, `.claude/memory/MEMORY.md`, `.claude/memory/operator-directive-2026-12-25-feed-and-vulnerabilities.md`, `site/cve_stream.py`, `site/test_build.py`, `wave5/claude-md.patch`, `wave5/INT5.md`.

## Checks, after the last code change

- tools/compose_prompts.py --check | rc=0 | 0s | in-sync: .claude/agents/cti-verification.md
- tools/state_edit.py check | rc=0 | 0s | sources/sources.json: canonical
- tools/adr.py check | rc=0 | 0s | 48 records, 0 problems
- tools/fork_sync.py check | rc=0 | 0s | check: ok (upstream, 29692 paths classified)
- tools/test_prompt_commands.py | rc=0 | 1s | 7/7 passed
- tools/test_filled_profile.py | rc=0 | 13s | 46/46 passed in 13 s
- tools/test_vuln.py | rc=0 | 8s | 67/67 passed
- tools/test_check_run.py | rc=0 | 3s | 74/74 passed
- site/test_build.py | rc=0 | 6s | All tests passed.
