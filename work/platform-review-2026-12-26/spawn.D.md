# Set D: docs and decision records (integration)

Read `work/platform-review-2026-12-26/spawn.PD.common.md` first. Your report file is `work/platform-review-2026-12-26/impl/D.md`.

**Your files:** everything under `docs/` except `docs/vulnerability-layer.md` (already written by set T1) and `docs/audits/` (the commander's). Not yours: `prompts/`, `.claude/`, `CLAUDE.md`, `tools/`, `site/` (set P writes prompts and `CLAUDE.md` in parallel).

## What to write

1. **Every docs request** in the "Needed elsewhere" parts of `impl/S1.md`, `S2.md`, `T1.md` to `T5.md`: `docs/pipeline.md` (entry schema: `cvss_version`, EPSS as legacy, the run-record keys `publish_notifications`, `truth_entries_read`, `truth_entries_factual_error`, the STIX and MISP paragraphs, the threat model line near 1058, the hook sentences at about `:35`, `:385`, `:1513`), `docs/architecture.md` (the three lines `T5.md` names, and any tool whose inputs or outputs changed), and the rest.
2. **The four operator answers** from `contracts.md` in `docs/pipeline.md` (§ Entry lifecycle for C3, the source rules for C1) and where `docs/operating.md` or `docs/customization.md` describe analytics (C4).
3. **Define `confidence`** at `docs/pipeline.md:214` (finding F8, `work/architecture-challenge-2026-12-26/lanes/D.md`): say what the field means and how it differs from the Admiralty credibility, from the code and the prompts as they stand. If the code gives it no meaning of its own, say that plainly and name what reads it.
4. **`main` protection stated truthfully** (finding F5). `docs/operating.md:45` and `docs/operator-patches.md:23` say a ruleset refuses direct pushes to `main`. The live ruleset holds only `deletion` and `non_fast_forward` (checked by the commander on 2026-12-26 with `gh api repos/owlsnightcatch/ctipilot/rules/branches/main`). Write what is true: the rule against direct pushes is a convention that sessions follow, the ruleset stops deletion and force pushes. Add the operator's steps to make it a rule, if they want it, as a new item in `docs/operator-patches.md`, with what it would break (the weekly `source-health.yml` pushes to `main` at its line 87).
5. **New items in `docs/operator-patches.md`** (a Claude session cannot change `.github/workflows/`):
   - `.github/workflows/source-health.yml:67` installs `trafilatura` unpinned in a job that can write to `main` (finding F10). Give the exact patch: pin the version with a hash, or remove the workflow. First check whether anything still reads what the workflow writes (the fires run `tools/source_health.py` themselves, see `prompts/cti-run.md`): say what you found and recommend one.
   - Remind that item 2 (the fire-watch patch, finding F3: a missed day stays silent) is still open, with one sentence on why it matters. Do not rewrite the item.
6. **Decision records** under `docs/adr/`, each made with `python3 tools/adr.py new "<title>"`, then `python3 tools/adr.py index` and `python3 tools/adr.py check`. Read `docs/adr/README.md` and `docs/adr/0000-template.md` first. Five drafts are in `work/architecture-challenge-2026-12-26/records/`, and `impl/T1.md` and `impl/T5.md` give text and corrections for theirs. One record per decision, short, with the alternatives rejected and a reopen condition. Do not rewrite an accepted record: the new record says which it amends. Records that rest on an operator answer of 2026-12-26 are `accepted` and say so in their context ("the operator confirmed it on 2026-12-26"). Expected records:
   - A guess about the estate never decides the drop of an exploited flaw, and the drop check also runs in Phase 2 (amends 0028, links 0030, C2).
   - The CVE record may be cited for fix data only (C1, amends the record that holds the ban).
   - The computed layer keeps the record's own words on the fix and quotes them (`impl/T1.md`, amends 0045).
   - Every notification leaves a record (amends 0014, with `owed`).
   - Latency is measured from timestamps and the audit's error count is a field (`impl/T5.md`).
   - `main` protection: what the ruleset does and what is convention (amends 0003 and 0038).
   - A correction that moves a task or the priority of a critical or high entry returns to the brief (C3, amends 0042).
   - The analytics script is served by the site with a hash (C4).
   - The exports carry tasks and guidance in core fields, and a change of the exported form moves `modified` (`impl/S2.md`).
   - Fetched pages carry two marks that are printed and never cached (`impl/T2.md`, item 5).
   - A second news engine was tried and not taken (`impl/T2.md`), if you judge that the trial settles a decision somebody would otherwise reopen.
   Add or merge where the content says so, and say why in your report. Give the commander the final numbers and titles.
7. `python3 tools/adr.py check` passes. Links you write between docs resolve.
