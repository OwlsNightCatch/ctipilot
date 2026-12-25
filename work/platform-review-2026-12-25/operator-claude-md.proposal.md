# Operator proposal: shorter CLAUDE.md, one settings line

Apply by hand. Nothing here has been applied. Checked against `CLAUDE.md` at commit d6589159 (prompts v4.156), 2026-12-25.

## What changes and what it saves

- `CLAUDE.md` shrinks from 44,906 to 24,150 characters, about 9,100 tokens. The command table and eleven hard-rule and guardrail bullets get shorter. No rule is meant to change. The compaction figure is corrected.
- Per intel fire (237 main calls) that is about 2.2M fewer cache-read tokens, about $0.22 of an average $43.10. Per audit (1,156 main calls) about 10.6M, about $2.11 of $202.29. This uses L4's prices and assumes the same number of calls. The larger gain is clarity.
- The settings line saves nothing today. It guards against a new model id with no entry. L1: on 12-23 such a fire peaked at 755K and read 96.6M tokens, and the 12-20 audit would have read about $59 more.

## How to apply

Paste the blocks in the order below (bottom of the file first), so the line numbers stay valid. Each block replaces exactly the lines in its heading. Lines 51 to 54 (gate must exit 0, zero-warning discipline), 61, 62, 65, 67, 69 to 71 and 76 to 79 stay as they are.

## Operational guardrails: replace line 125 (verification loop): 1,504 to 671 characters

````markdown
- **The verification loop is non-negotiable but never blocks publish.** At least one iteration, each a fresh `cti-verification` spawn over the scope `tools/claim_ledger.py` writes. A CLEAN publish needs two consecutive CLEAN verdicts from independent cold passes, so an unconfirmed CLEAN publishes only at the cap or with `verification.confirmation_waived` recorded. Cap 8 with fail-open. A pass with an unanswered claim never counts. `(low confidence)` findings are advisory. Re-read the cited passage before you apply a finding that reverses a published claim. `verification_residual_count` is never 0 on a NEEDS_FIXES final pass. Rules: `prompts/cti-run.md` Phase 5.7.
````

## Operational guardrails: replace line 123 (compaction): 809 to 638 characters

````markdown
- **After a compaction, re-read before you act.** When the context restarts from a summary, the prompt text read at the start is gone (this file is re-injected, the prompts are not). Re-read the governing prompt section with `python3 tools/prompt_section.py cti-run "<heading>"` (or `quality-audit`, `--list` names the headings) and the `work/<run-id>/` files the next step depends on, then continue. The fire's state is on disk by design (guard #4). `.claude/hooks/precompact.sh` tells the summary what to keep. A routine otherwise runs to a 1M window, so `.claude/settings.json` sets the window to 400K and compaction engages near 300K.
````

## Hard rules: replace lines 72 to 75 (triage-ready, ATT&CK, fetch ladder): 5,259 to 1,613 characters

````markdown
- **ALWAYS compose entries triage-ready and vendor-agnostic.** Human responders and automated triage agents read the store equally. Attacker activity is written as observable behavior by telemetry class, never rule code, with official product names in `affected_products[]`. An entry closes with the labelled lines its sources support (`**Exposure:**`, `**Detection:**`, `**Triage:**`, `**Defender takeaway:**`). `**Triage:**` needs an honest discriminator, never an invented one. Rules: `prompts/cti-run.md` Phase 4 § The actionability contract.
- **ALWAYS map ATT&CK in `techniques[]`, evidence-bound and complete, with active ids from the pinned dataset, and keep T-ids out of prose unless essential.** The body reads complete without them. Never empty on a `threat`, `incident` or `vulnerability` entry, except a `routine` constituency incident whose sources state no behavior. Never invent a vector. NEVER hand-edit the dataset or hardcode tactic tables: update through `tools/attack_data.py --update`.
- **ALWAYS read pages through the fetch ladder:** feed, `python3 tools/fetch_source.py extract <URL>`, a structured recipe (`cisa-kev`, `cisa csaf`, `ncsc-csh`), `WebFetch` only where the container is walled out (cisa.gov pages without a recipe), `jina` last. NCSC.ch articles on bacs.admin.ch read through `extract`. The reader's credit is metered and a dead pool is normal. On a page read through `WebFetch`, quote only what it returns verbatim and never infer "not affected" from an absence. Keys live only in the environment, never in the repo. Detail: `.claude/agents/cti-research.md` § Fetch ladder.
````

## Hard rules: replace line 68 (rating): 796 to 275 characters

````markdown
- **ALWAYS classify every entry: exactly one rating, never zero.** The Admiralty `classification` block (reliability A to F, credibility 1 to 6), or `org_triage` instead on triage kinds while the profile configures a scheme (none here). Vocabulary: `config/org-profile.yaml`.
````

## Hard rules: replace line 66 (relationships): 859 to 444 characters

````markdown
- **ALWAYS type and source entity relationships.** A connection is a `relations[]` edge `{to, type, source, note}`, `source` being the entry id whose cited reporting states it. Relate only what a source states. An overlap is `overlaps-with`, never attribution. A suspected same entity is an alias or a tombstone, not a relation. Co-occurrence is never stored. The untyped `related` list is retired. Vocabulary: docs/pipeline.md § Relationships.
````

## Hard rules: replace lines 63 and 64 (volume, actions): 2,092 to 872 characters

````markdown
- **NEVER inflate volume, NEVER hardcode an entry count: quality over quantity.** Volume follows the relevance gate (PD-11), with no target or ceiling. Every entry is relevant, accurate, actionable and short. Coverage is complete on the critical and high signal, where a miss is negligence. Below that bar a marginal item is dropped or held to two sentences. `priority: critical` and deep dives stay rare because their bars are high, not because a number caps them. More runs never mean more content. A number in a prompt that is not a termination bound is a guide.
- **ALWAYS hold `actions[]` to the do-now bar.** Empty is the normal case. An action is a concrete, self-contained task the team starts now, from this finding's own mechanics. Generic advice never appears, and body guidance is never restated as an action. Rules: `prompts/cti-run.md` Phase 4 § `actions[]`.
````

## Hard rules: replace line 60 (changelog): 2,307 to 884 characters

````markdown
- **ALWAYS change a published entry through its changelog: one entry per finding, never a second one, never a silent edit.** One `updates[]` record per fire (`update` | `correction` | `improvement`) through `tools/entry_record.py`. When a reader has something to learn, it gets a matching dated `## <Type>` section with the inline-cited delta and never pipeline internals. A metadata-only fix is `internal: true` with no section. Only a non-internal `update` moves `updated_at`. The id, path, `discovered_at`, `run_id` and earlier records never change. Everything else may, when the record declares it in `fields`. A duplicate entry is folded into the survivor with `tools/fold_entries.py`, the only way an entry file is ever removed. A run record stays immutable after its fire (same-minute retry and the Phase 7 publish keys excepted). Normative: docs/pipeline.md § Entry lifecycle.
````

## Key commands: replace lines 13 to 50 (heading, intro and table): 14,711 to 2,184 characters

````markdown
## Key commands (verify before claiming a task is done)

Every tool prints its options with `--help`, and most have a test file `tools/test_<name>.py`. The routines' prompts give each command where the fire needs it. This table is the short list for an interactive session.

| Goal | Command |
|---|---|
| Gate on one run / the whole store | `python3 tools/check_run.py <run-id>` (`--fast` inside fix loops) / `python3 tools/check_run.py --all` |
| Commands quoted in the prompts still parse | `python3 tools/test_prompt_commands.py [-v]` |
| Build the site / its tests | `python3 site/build.py` / `python3 site/test_build.py` |
| Is a CVE, name or URL covered | `python3 tools/coverage_lookup.py check <run-id> <CVE…> "<name>" <url>` · `entity "<name>"` (needs `python3 tools/build_prior_coverage.py <run-id> 14` first) |
| Read a page | `python3 tools/fetch_source.py --run <run-id> [--grep '<regex>'] extract <URL>` · `pdf <URL>` (no text means not extractable, not empty) · `cached <URL>` · `news-search "<query>"` |
| Change a published entry | `python3 tools/entry_record.py {outline \| add \| amend \| diff \| apply \| review \| kev-tag \| path} …` · `python3 tools/fold_entries.py --run <run-id> --into <survivor> <dup-id>…` |
| Edit CVE and source state | `python3 tools/state_edit.py {cve \| source \| source-add \| ledger \| promote \| check} …` |
| Resolve a state-file merge conflict | `python3 tools/merge_state.py resolve` |
| KEV additions against coverage | `python3 tools/kev_window_diff.py --window-hours N` |
| Source health | `python3 tools/source_health.py [--if-older-than 20] [--only ID,…]` |
| Org profile into the prompts | `python3 tools/compose_prompts.py --check` / `--write` |
| ATT&CK pin | `python3 tools/attack_data.py {--check \| --update \| --lookup T…}` |
| What fires cost and what they suggest | `python3 tools/retro.py digest --since YYYY-MM-DD --prompt` · `python3 tools/fire_review.py --since YYYY-MM-DD` · `python3 tools/window_review.py --since YYYY-MM-DD` |
| Publish a fire | `python3 tools/publish_run.py <run-id> {close \| push \| live}` |
| One prompt section | `python3 tools/prompt_section.py {cti-run \| quality-audit} "<heading>"` |
````

## What the shorter text no longer says, and where it stays

Command table. Every dropped tool exits 0 on `--help`. All are also named in `docs/architecture.md`.

- Fire-only tools, given by the prompts where needed: `plan_sweep.py`, `revision_watch.py`, `claim.py`, `findings_digest.py`, `findings_close.py`, `wait_agents.py`, `claim_ledger.py`, `verify_close.py`, `run_record.py`, `session_usage.py`.
- Audit tools: `run_summary.py` (`--rotation`, `--unconfirmed-since`, the digest), `legacy_review.py`, `check_run.py --page-checks-since`.
- `docs/operating.md` also covers `verify_close.py`, `session_usage.py`, `retro.py` and `legacy_review.py`.
- Flags such as `jina-usage`, `news-resolve`, `coverage_lookup.py brief` and `unkeyed`: the tool's `--help`.

Hard rules.

- Gate check names (`silent-edit`, `update_of`), `merged_from` and the redirect: `docs/pipeline.md`.
- Which gate WARN or verifier class enforces the action and empty-mapping rules: `docs/pipeline.md` and `prompts/cti-run.md`.
- The `WebFetch` listing request (every item's title, date, href): `.claude/agents/cti-research.md`. The separate `WebFetch` template rule (line 76) stays.
- Verifier pass roles, cached-page rule and `fix-check`: `prompts/cti-run.md` Phase 5.7 and the verifier definition.

L4's first drafts also dropped these. I put them back, and they should stay: lines 52 and 54, the `fold_entries.py` rule (the only way an entry file is removed), "never pipeline internals", "generic advice never appears", "a suspected same entity is not a relation", "never infer not affected from an absence", `confirmation_waived`, the residual-count rule and the advisory status of `(low confidence)` findings. The draft also said every tool has a test file. Some do not.

## Settings: one line in `.claude/settings.json`

Add it beside the per-model keys, just above `"modelSettings"`:

```json
  "autoCompactWindow": 400000,
```

L1 (`lanes/L1.md` section 2): "add top-level `"autoCompactWindow": 400000` beside the per-model keys. One line, no token cost. Confidence high on the documented behaviour, not tested in a routine."

Reason: the file names exact model ids only, so a new id falls back to no setting. The settings reference, read 2026-12-25, confirms the top-level key and says a `modelSettings` entry takes precedence for its model. **Untested in a routine.** After the next model change, check the main agent's peak context in `usage.json`.

## Addendum from the review's own changes (v4.157)

These lines of `CLAUDE.md` describe behaviour that v4.157 changed. They are not part of the trim above and apply whether or not you take it.

- **Line 27, the `fire_review.py` row.** It still names the hedge list. The tools no longer print it. The row should name the restating sheet's trial line and the yield by scope reason instead.
- **Key commands table, new rows.** `python3 tools/threat_map.py {build | digest | names | review | snapshot | pin | unpin}` (the organization threat map, derived from the store, read by each fire as a digest and reviewed by the weekly audit). `python3 tools/scope_rules.py {check | match | replay}` (the `scope_exclusions` and `attack_surface` blocks of the organization profile). `python3 tools/claim_ledger.py <run-id> --sheet` (the restating sheet a fire reads before the first verifier spawn).
- **Changed rows.** `entry_record.py add`: the summary file is optional, and the record summary is the section's first sentence. `publish_run.py push`: runs a full site build before the commit, so the call needs `timeout: 600000`. `plan_sweep.py`: the headline watch takes its names from the threat map, and the slices mark items an active scope rule matches. `revision_watch.py`: also watches vendor pages cited by active critical and high entries.
- **Line 123.** Compaction is measured near 303K, not 400K (lane L4 finding 10).
