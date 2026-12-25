from pathlib import Path
import re
R = Path("/home/user/ctipilot")
def rep(f, a, b):
    p = R/f; t = p.read_text(); assert t.count(a) == 1, (f, t.count(a), a[:70]); p.write_text(t.replace(a, b))
rep(".claude/agents/cti-research.md", "attribution, fix availability, scope words), and where the page has them, the four facts a\n    # responder acts on: `detection`", "attribution, fix availability, scope words), and where the page has them, four further kinds\n    # a responder acts on: `kind: detection`")
rep("prompts/entry-template.md", """CISA added CVE-YYYY-NNNNN to the Known Exploited Vulnerabilities catalog on 2026-07-04
([CISA, 2026-07-04](https://…)). {Lab} observed exploitation against internet-exposed
{Product} instances beginning 2026-07-02, with {the observable behaviour the source
describes, telemetry class first} ([{Lab}, 2026-07-04](https://…)). The delta only:
no recap of the original analysis.
""", """CISA added CVE-YYYY-NNNNN to the Known Exploited Vulnerabilities catalog on 2026-07-04
([CISA, 2026-07-04](https://…)), and {Lab} reports exploitation of internet-exposed {Product}
instances since 2026-07-02 ([{Lab}, 2026-07-04](https://…)). {The observable behaviour the
source describes, telemetry class first, cited.} The delta only: no recap of the original
analysis.
""")
rep("docs/routines.md", "The sourcing checklist and the `verification`", "The sourcing rules and the `verification`")

# --- memory ---
M = ".claude/memory/"
p = R/M/"verification-lessons.md"; t = p.read_text()
i = t.index("## Keep the cumulative class sweep (2026-12-04)"); t = t[:i].rstrip() + "\n"
a = t.index("## `check_run.py`'s IOC scanner only catches hashes/IPv4"); b = t.index("## A quote that no longer matches its page is usually news")
t = t[:a] + """## Attacker domains need a judgment the IOC scan cannot make

The gate flags hashes, routable IPv4 and defanged strings (`[.]`, `(.)`, `[dot]`, `hxxp`). A plainly written attacker domain passes it, so judge every domain in an entry yourself: legitimate infrastructure the malware calls (a public relay directory, an impersonated real service) may be named, attacker-registered C2 and staging domains may not.

""" + t[b:]
p.write_text(t)

(R/M/"decision-2026-12-04-unexploited-bundles.md").unlink()

rep(M+"routine-model-assignment.md", """name: Routine model assignment (Series 5.5)
description: Intel fires Sonnet 5.5, audit Opus 5.5 (switched 2026-09-29), sub-agents pin generic `sonnet` at xhigh effort, single verifier with same-definition double-CLEAN; the 5.5 prompting deltas; plus the model self-identification protocol""",
"""name: Routine model assignment
description: Intel fires on the Sonnet family, audit on the Opus family, sub-agents pin generic `sonnet` at xhigh effort, single verifier with same-definition double-CLEAN; prompting deltas; plus the model self-identification protocol""")
rep(M+"routine-model-assignment.md", "# Routine model assignment (Series 5.5) + self-identification", "# Routine model assignment + self-identification")
rep(M+"routine-model-assignment.md", "- **Intel fires run on Claude Sonnet 5.5 (`claude-sonnet-5-5`); the quality audit on Claude Opus 5.5 (`claude-opus-5-5`)**, routine configuration outside the repo, switched by the operator on 2026-09-29 (first 5.5 intel fire 2026-09-30T04:03Z, first 5.5 audit 2026-10-04).",
 "- **Intel fires run on the Sonnet family, the quality audit on the Opus family.** The exact generation is routine configuration outside the repo, and it moves without a commit here (2026-09-29 to 5.5, run records from 2026-12-23 show a newer Sonnet): read `model_id` on the newest run record, never this note.")
rep(M+"routine-model-assignment.md", "Records before 2026-09-30 show \"Sonnet 5\"; from then on \"Sonnet 5.5\". ", "")

# --- index ---
p = R/M/"MEMORY.md"; t = p.read_text(); head = t[:t.index("## Index")]
head = head.replace("Keep index lines short — detail belongs in the topic file.", "An index line is at most 170 characters: when to open the file, never its content.")
idx = """## Index

Operator directives and decisions:

- [2026-08-28 directives](operator-directives-2026-08-28.md): internal records, only `update` floats, quality over quantity, English quotes, xhigh effort
- [2026-09-29 directives](operator-directives-2026-09-29.md): no time limits, structural bounds, 60-minute inactivity as the only hang rule, numbers are guides
- [2026-10-19 audit budget](operator-directive-2026-10-19-audit-budget.md): one audit at a time, trailing week only, a spawn cap, secondary work apart
- [Cleanup program, on hold](operator-directive-2026-10-20-cleanup-program.md) and its [parallel waves](operator-directive-2026-10-21-parallel-waves.md): open if waves resume
- [2026-12-03 effort](operator-directive-2026-12-03-effort.md): never lower reasoning effort to save tokens
- [2026-12-04 legacy and watchlist](operator-directive-2026-12-04-legacy-and-watchlist.md): legacy entries stay labelled only, the watchlist stays empty
- [2026-12-07 critical bar](operator-directive-2026-12-07-critical-bar.md): exploited unauthenticated edge flaws are critical unless mitigated by default
- [Auto-publish routine fixes](auto-publish-routine-fixes.md): commit to deploy end to end without pausing, permissions pre-authorized
- [Constituency incident floor](decision-2026-12-06-constituency-incident-floor.md): home public-sector incidents with no stated behavior ship as routine
- [Sonnet compaction](decision-2026-12-04-sonnet-compaction.md): why the window is set, when to remove it, how to read a session's call table
- [Changelog hygiene](changelog-hygiene.md): version history only in prompts/CHANGELOG.md, no version tags in rules

Pipeline and verification:

- [Entry lifecycle](entry-lifecycle-v4.md): one living entry per finding, records and sections, what stays untouchable
- [Verification lessons](verification-lessons.md): aiming passes, testing findings before applying, recurring defect classes, record and YAML traps
- [Composition traps](composition-traps-2026-11-25.md): the word bound counts link text, re-point citations, separate scratch files
- [CSAF, MSRC and CVE transcription](csaf-msrc-transcription.md): structured fields over prose, base versus temporal CVSS, CNA versus ADP, EPSS
- [KEV additions](kev-additions-read-the-cve-record.md): read the CVE record behind a detail-free KEV row, never cite it
- [Dedup, store-wide CVE index](dedup-store-wide-cve-index.md): the 14-day read is a floor, read the covered entry's body
- [Classification policy](classification-policy.md): one rating per entry, a write-up of one report is not a second source
- [Triage-ready entries](triage-ready-entries.md): migrated tier, vector versus auth semantics
- [ATT&CK layer](attack-layer.md): pinned dataset, revoked ids, evidence floor
- [Entity registry graph](entity-registry-graph.md): typed relations, tombstones, alias discipline
- [Product entities](product-entities.md): affected products resolve to `product:` keys at render, alias merges
- [Legacy corpus](legacy-corpus.md): 478 migrated entries were never verified, how repairs and folds went
- [Whole-setup review 2026-09-29](setup-review-2026-09-29.md): why the claim ledger, the `high` bar and the state merges exist

Sources and research:

- [Source fetch blocks and recipes](source-fetch-blocks.md): the ladder, blocked-host recipes, reader pool, PDF limits, probe traps
- [Source attribution and health flags](decision-2026-12-06-source-attribution-and-health.md): shared hosts, titles-only feeds, read timeouts
- [Revision watch scope](decision-2026-12-06-revision-watch-scope.md): why the watched patterns differ from the living-page patterns
- [Pointers that save research calls](decision-2026-12-06-v469-v470-pointers.md): covered-story marks, re-dated news flag, six-call lead bound

Operations:

- [Routine model assignment](routine-model-assignment.md): model families, `sonnet` pins, self-identification protocol
- [Scheduler and workflow races](scheduler-and-workflow-races.md): operator-owned cadence, overtaken runs, two sessions in one worktree
- [Shared usage limit](usage-limit-shared-budget.md): fires, audits and interactive sessions draw on one budget
- [Classifier trips on spawns](classifier-trips-on-spawns.md): framing, checkpointing, quiet output is not a dead spawn
- [State-file serialization](state-file-serialization.md): derive the JSON format from the live file, check the diff
- [Permission rules](permission-rules-edit-covers-write.md): only Edit(path) matches file tools
- [Customization framework](customization-framework.md): identity lives in branding.yaml and org-profile.yaml only

Site:

- [Landing page is the live brief](site-landing-live-brief.md): layout and what was removed
- [Analyst surfaces](site-analyst-surfaces-2026-12-06.md): watch list, timeline.json, /hunt/, exports, /misp/, /ops/ cost
- [Design system](design-system.md): component contract, CSS invariants, document contract
- [UI writing style](ui-writing-style.md): no em dash anywhere a reader sees it
- [STIX export layer](stix-export-layer.md): id stability contract, relation collapse, no TAXII by decision
"""
p.write_text(head + idx)
files = {f.name for f in (R/M).glob("*.md")} - {"MEMORY.md"}
linked = set(re.findall(r"\]\(([\w.-]+\.md)\)", idx))
print("missing", files - linked, "dead", linked - files, "long", [len(l) for l in idx.splitlines() if len(l) > 170])
