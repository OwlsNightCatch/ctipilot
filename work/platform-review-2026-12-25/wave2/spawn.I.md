# Lane I: what else, and the agent setup's hygiene

Read-only. Read `work/platform-review-2026-12-25/common.md` (the analysis brief of the review), then `docs/audits/2026-12-25-platform-review.md` whole, and `work/platform-review-2026-12-25/ledger.md` from "# Wave 2" to the end. Write `work/platform-review-2026-12-25/wave2/I.md`. Edit nothing else.

The operator asked: "Review if there is anything else to improve or if you have any other idea." Wave 2 already covers: cadence independence and gap fill, the downstream fork model, the threat model with requirements, events and scenarios, decision records, the audit scope, the `CLAUDE.md` trim. Do not repeat those.

## Part 1: ideas (at most 12, ranked)

Think as an experienced CTI lead and as a platform engineer. Look for what a Tier 2/3 team or an automated triage agent would miss most, and what would make the platform cheaper, more correct or easier to run. Check each idea against the repository before you list it (a grep or a file read: it may exist). Candidates to test, not to assume: a machine interface for triage agents (a query tool or MCP server over the store), feedback from readers into relevance (which entries were useful), detection coverage mapping against the pinned ATT&CK data, entry ageing and retirement, a per-organization relevance score shown on each entry, measuring outcomes (latency to first public report as a tracked metric per fire), a dry-run or shadow mode for prompt changes (replay a past fire against a new prompt before it ships), cost guards per fire, alerting when a fire did not run (the 12-08 gap had no alarm), the STIX export, tests for the prompts themselves.

Per idea: what, the evidence it is needed (a number or a file), the smallest version, cost to build, risk, and one of `ship now` (a small, safe change one implementer can make today in named files), `next review`, or `operator decision`.

## Part 2: agent setup hygiene

Review the setup as a future agent meets it: `CLAUDE.md`, `.claude/agents/`, `.claude/rules/`, `.claude/hooks/`, `.claude/settings.json` (read only, the values of secrets never quoted), `.claude/memory/` (the index and five files), `prompts/` layout, `docs/` layout, `tools/` naming. Answer: can a fresh agent find the goal, the rules, the reason for a rule and the next step in a few minutes. Where does it meet contradictions, stale statements, duplicated rules, files with no owner, tools without a test, docs that describe retired things. List at most 15 findings, each with path and line and the smallest fix, and mark the ones safe to fix today.

Return at most 25 lines: the ranked ideas with their class, and the hygiene findings safe to fix today.
