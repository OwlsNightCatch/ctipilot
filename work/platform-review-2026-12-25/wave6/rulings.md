# Wave 6 rulings (binding for every owner)

The design is `wave6/D6.md`. Its sections 1 to 8 are adopted as written, with the rulings below. Where an owner must deviate, it writes the deviation at the top of its report and tells the commander.

## What ships as v4.161

1. **Vendor lists (step three):** Red Hat's OVAL file for RHEL 9, Atlassian's file, Palo Alto Networks' advisories (D6 1.1 to 1.3). Read only when the profile names the product. Not built, with the measured reason in the guide and record 0051: Microsoft's files (no CVE and no exploitation added in 90 days), vendor feeds as an alarm bell (0.3 to 1.6 hours of lead).
2. **A run between fires:** `python3 tools/vuln.py watch` (D6 1.6). The workflow is an operator patch, `work/platform-review-2026-12-25/operator-cve-watch.patch.md`, described in `docs/operator-patches.md`. Nothing in the fires depends on it.
3. **A rule-made advisory is composed, not triaged** (D6 section 2). It becomes a normal entry with the `rule_advisory` block, researched by `cti-research` under the brief of D6 2.6, composed by the main agent, verified like every entry. Nobody decides its relevance, drops it or changes the rule's outcome. The tool sets the priority: `high` when a CVE is exploited or the rule holds `exposed` with a score of 9 or more, else `notable`. No citable page means no entry and `advisory-wait`. Inert on the empty profile. Record 0049 supersedes 0047. Record 0028 stands: a score alone still admits nothing, here the organization's own rule over its own estate admits.
4. **CVEs with a durable triage history** (D6 section 3): `state/cve_history.jsonl`, events `lead`, `dropped`, `returned`, `exploited`, entry events derived. A dropped CVE returns as a lead on exploitation, a public exploit, or when the whole score rule newly holds, at any age. A returned lead is researched and carries its history. `history --backfill` creates the file from the run records once, in this release.
5. **The site** (D6 3.4, 3.5): a page for every CVE with a history, the block "Triage history", one state in words for each CVE on its page and on `/cves/` (Reviewed entry, Open lead, Dropped with the reason, Named in an entry), filter chips for the states, the block "Leads, not reviewed" on the landing page (at most five, else the one line about the last read), the table of days on `/stream/` with the critical flaws at unknown vendors by id, `data/cve-history.json`. No list of all records read.
6. **Standard names** (D6 section 4): `cpe` (2.3 form, never a version) and `purl` on the naming table, `cpe` on vendors, exposed in the data files, on the product page and by `vuln.py name`. `vex_status` in the words of CSAF beside the layer's own answer. Names are for other tools and are never matched.
7. **Reviews:** every finding of `wave6/RP.md` (prompts), `RT.md` (tools), `RD.md` (docs), `RU1.md` to `RU3.md` (site) is fixed or gets one line why not.
8. **The cleanup program's files are retired** (RP-45): `prompts/cleanup-coordinator.md`, `docs/cleanup/STATUS.md`, `work/cleanup/`, the two memory notes of 2026-10-20 and 2026-10-21 with their index lines, and the code and text that point there. Record 0026 stands (legacy entries stay labelled). `tools/legacy_review.py` and `state/legacy_review.json` stay. A new record says so, and that a later program starts from today's tools. Git keeps every file.
9. **Not in this release:** the ATT&CK pin moves only if no technique id the store uses is revoked or deprecated (TF checks). Tracked raw page bodies under `work/` of past runs (about 189 MB) are an operator decision and are named in the audit report, not deleted.

## Owners and files

| Owner | Files |
|---|---|
| DOC | `README.md`, `docs/**` except `docs/adr/`, other README files outside `site/` and `tools/`, comments of `config/org-profile.yaml`, `config/fork-manifest.yaml` |
| TF | `tools/**` except the vulnerability layer, until it reports. Then the shared tools pass to V7 |
| V7 | `tools/vuln*.py`, `tools/test_vuln.py`, `tools/fixtures/vuln/`, `config/product-names.yaml`, the `vulnerability_layer` keys, `site/content_model.py` (the `rule_advisory` field only), `state/cve_history.jsonl`, the operator patch file, records 0049 to 0052 through `tools/adr.py new`. After TF's line "shared files free" in `wave6/TF.md`: `tools/check_run.py`, `run_record.py`, `publish_run.py`, `merge_state.py`, `coverage_lookup.py` with their tests |
| P6 | `prompts/**`, `.claude/agents/**`, `.claude/rules/**`, `.claude/hooks/precompact.sh`, `.claude/memory/**`, `work/cleanup/` (removal), the record for ruling 8 |
| SU | `site/**` except the three files below, visual fixes |
| S6 | `site/cve_history.py` (new), `site/cve_stream.py`, their tests in a new `site/test_cve_pages.py`. The hooks into `site/build.py`, the stylesheet, `site/test_build.py` and `site/data_keys.json` only after SU reports |

Doc text: V7, P6, S6, TF and SU write the sentences their work needs in docs into their reports. DOC applies them in round two. Nobody but the commander edits `CLAUDE.md`: write a proposal into your report.

## Contract

D6 section 8 "The contract" and "Done when", plus:
- V7 writes fixtures on day one, before anything else: `tools/fixtures/vuln/cve_history.jsonl` (with a dropped CVE that returns exploited, a lead, a borderline drop, a backfilled drop without facts) and a `state/cve_stream.json` sample with `reads[]`, the new `unknown_vendors[]` shape, a watch lead and an advisory with an entry. S6 builds against these.
- Every new command quoted in a prompt must parse (`tools/test_prompt_commands.py`). P6 quotes the commands as D6 names them: `advisories <run-id>`, `advisory-wait <run-id> <id> "<what was tried>"`, `history <run-id>`, `history <CVE>`, `watch`. V7 confirms the exact forms at the top of `wave6/V7.md` within 15 minutes.
- The fire path stays fail-soft: no new command stops a fire. A failed `history` call in `push` prints a line and the publish goes on.
- The version is v4.161. Banners, CHANGELOG and the record index are integration's.
