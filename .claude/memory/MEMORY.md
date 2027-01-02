# Project memory — ctipilot.ch

Index of `.claude/memory/`. The SessionStart hook (`.claude/hooks/setup-memory.sh`) symlinks Claude Code's auto-memory directory here, so every memory write is version-controlled and shared across sessions (local, cloud routine, worktrees). This index loads into every session; topic files load on demand. An index line is at most 170 characters: when to open the file, never its content.

Conventions: one topic per file, kebab-case filename, YAML front block (`name`, `description`, `type`: user/feedback/project/reference). Dated facts with why-lines; update the index on add/rename/merge/remove. Don't duplicate what CLAUDE.md or docs/pipeline.md already state — record the non-obvious delta. A decision and its reasons go to `docs/adr/`, memory keeps how to apply it. An operator's order goes into a file named `operator-directive*` or `decision-*`: an instance's review of upstream shows every other file.

## Index

Operator directives and decisions:

- [2026-08-28 directives](operator-directives-2026-08-28.md): internal records, only `update` moves `updated_at`, quality over quantity, English quotes, xhigh effort
- [2026-09-29 directives](operator-directives-2026-09-29.md): no time limits, structural bounds, 60-minute inactivity as the only hang rule, numbers are guides
- [2026-10-19 audit budget](operator-directive-2026-10-19-audit-budget.md): one audit at a time, a spawn cap for research and truth passes, which queue is primary work
- [2026-12-03 effort](operator-directive-2026-12-03-effort.md): never lower reasoning effort to save tokens
- [2026-12-04 legacy and watchlist](operator-directive-2026-12-04-legacy-and-watchlist.md): legacy entries stay labelled, watchlist gone, attack surface empty
- [2026-12-07 critical bar](operator-directive-2026-12-07-critical-bar.md): exploited unauthenticated edge flaws are critical unless mitigated by default
- [2026-12-25 threat model, cadence, forks](operator-directive-2026-12-25-threat-model.md): never scan, no cadence assumed, forks get no intel, values stay empty
- [2026-12-25 feed, short entries, vulnerabilities](operator-directive-2026-12-25-feed-and-vulnerabilities.md): change lines, word bounds, OpenCVE, the CVE stream
- [2026-12-26 advisories, CVE history](operator-directive-2026-12-26-cve-history-and-advisories.md): rule-made advisories are composed, a dropped CVE can return, patches
- [2026-12-27 stream, rules, scope, site](operator-directive-2026-12-27-stream-scope-site.md): the orders verbatim, what is built, what is planned, rules only in config
- [2027-01-01 lead rules](operator-directive-2027-01-01-lead-rules.md): before changing a lead rule or the product list: measure by entries, EPSS trap
- [2027-01-02 upstream review](operator-directive-2027-01-02-upstream-review.md): before touching fork_sync, upstream_review or an instance rule: read only, nothing merges
- [Auto-publish routine fixes](auto-publish-routine-fixes.md): commit to deploy end to end without pausing, permissions pre-authorized
- [Constituency incident floor](decision-2026-12-06-constituency-incident-floor.md): home public-sector incidents with no stated behavior ship as routine
- [Sonnet compaction](decision-2026-12-04-sonnet-compaction.md): why the window is set, when to remove it, how to read a session's call table
- [Changelog hygiene](changelog-hygiene.md): version history only in prompts/CHANGELOG.md, no version tags in rules

Pipeline and verification:

- [Entry lifecycle](entry-lifecycle-v4.md): one living entry per finding, records and sections, what stays untouchable
- [Verification lessons](verification-lessons.md): aiming passes, testing findings before applying, recurring defects, YAML traps
- [Composition traps](composition-traps-2026-11-25.md): the word bound before v4.159, re-point citations, separate scratch files
- [CSAF, MSRC and CVE transcription](csaf-msrc-transcription.md): structured fields over prose, base versus temporal CVSS, CNA versus ADP, EPSS
- [KEV additions](kev-additions-read-the-cve-record.md): read the CVE record behind a detail-free KEV row, never cite it
- [Dedup, store-wide CVE index](dedup-store-wide-cve-index.md): the 14-day read is a floor, read the covered entry's body
- [Classification policy](classification-policy.md): one rating per entry, a write-up of one report is not a second source
- [Triage-ready entries](triage-ready-entries.md): migrated tier, vector versus auth semantics, the Detection list and its code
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
- [Build session traps](build-session-traps.md): sandboxed merges of agent files, gates on the merged tree, browser tests, shared scratch, number collisions
- [Customization framework](customization-framework.md): identity lives in branding.yaml and org-profile.yaml only
- [Intel providers](intel-providers-composed-lines.md): before touching a `tools:` line, a rule about providers or a file under `intel/`

Site:

- [Landing page is the live brief](site-landing-live-brief.md): layout and what was removed
- [Analyst surfaces](site-analyst-surfaces-2026-12-06.md): timeline.json, /hunt/, exports, /misp/, /ops/ cost, the removed watch list
- [Design system](design-system.md): before any page or CSS change: components, tokens, rules, what a page may not do
- [UI writing style](ui-writing-style.md): no em dash anywhere a reader sees it
- [STIX export layer](stix-export-layer.md): id stability contract, relation collapse, no TAXII by decision
