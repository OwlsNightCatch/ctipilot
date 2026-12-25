from pathlib import Path
R = Path("/home/user/ctipilot")
E = {
"prompts/cti-run.md": [
 ("the status on its own line since v4.87)", "the status on its own line)"),
 ("`check_run.py` FAILs a v3.18+ entry with neither rating.", "`check_run.py` FAILs an entry with neither rating."),
 (", so a research post of the gap reaches this fire (the duty v3.21 gave S3 after a 62 h outage missed two research-blog posts is the planner's now).", ", so a research post of the gap reaches this fire."),
 (" (the `claimtable/` file v4.26 asked for was never written by any fire and nothing read it)", ""),
 ("under the v4.79 exception:", "at the incident floor:"),
],
"prompts/quality-audit.md": [
 (", first-class in `RUN_KINDS` since v3.24, precedent `runs/2026-07-11/2026-07-11T1435Z-audit.md`)", ")"),
 ("so v4.122's spawn budget saved nothing and only made shards larger: its cap of one spawn for a post-fix pass put 207 claims", "so a cap on spawns saves nothing and only makes shards larger: one spawn for a post-fix pass put 207 claims"),
 ("From v4.60 a fire whose rule-5 fixes", "A fire whose rule-5 fixes"),
 ("is never sufficient (the v3.21 provenance rule, applied retroactively)", "is never sufficient (Phase 2 item 4 of the intel run, applied retroactively)"),
 ("compare the busy fires since v4.73 with those of 2026-12-02 to 12-05", "compare the window's busy fires with those of 2026-12-02 to 12-05"),
 ("per prior ok readings, as v4.134 did for the post-fix sample: then name", "per prior ok readings: then name"),
 ("any v3.14+ record with missing/stale", "any record with missing/stale"),
 ("against the v3.19 do-now bar", "against the do-now bar"),
 ("duplicates the v4.0 migration could not see", "duplicates the entry migration could not see"),
 ("and from v4.68 the incident entries' own victim pages", "and the incident entries' own victim pages"),
 ("listed apart from the unreadable ones from v4.89)", "listed apart from the unreadable ones)"),
 (" (most of v4.87 to v4.154)", ""),
 ("two unrelated `references[]` links, fixed in v4.154)", "two unrelated `references[]` links, since fixed)"),
 ("Since v4.95 the `critical` bar names", "The `critical` bar names"),
 (" (the report since v4.87)", ""),
 ("From v4.22 both queues, and every other", "Both queues, and every other"),
 ("on disjoint lanes from v4.23 and merged", "on disjoint lanes and merged"),
],
"prompts/check-run-fixes.md": [
 ("Retired in v4.0 — never", "Retired — never"),
 ("REQUIRED on v4.0+ records, `[]` when none", "REQUIRED, `[]` when none"),
 ("A v3.18+ entry ships", "An entry ships"),
 ("but a v3.18+ triage-kind entry", "but a triage-kind entry"),
 ("A v3.18+ `threat`", "A `threat`"),
],
".claude/agents/cti-research.md": [
 ("are one call. v4.56: case-insensitive already,", "are one call. Case-insensitive already,"),
 (", v4.54. `--json`", ". `--json`"), (", v4.102. The", ". The"), (", v4.103. Red", ". Red"), (", v4.131. `ico", ". `ico"),
],
}
for f, L in E.items():
    p = R/f; t = p.read_text()
    for a, b in L:
        n = t.count(a)
        if n != 1: print("COUNT", n, f, a[:70]); continue
        t = t.replace(a, b)
    p.write_text(t)
