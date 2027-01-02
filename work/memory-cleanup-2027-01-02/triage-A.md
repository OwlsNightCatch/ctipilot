# Memory cleanup 2027-01-02: group A

Line numbers are those of the working tree on 2027-01-02. `AGENTS.md`, `prompts/cti-run.md` and `config/harnesses.yaml` were being edited while this was written, so a line may have moved by a few.

Old paths are under `.claude/memory/`.

## operator-directives-2026-08-28.md

| Statement (short) | Verdict | Evidence | New place |
|---|---|---|---|
| A metadata-only fix is an internal record: no section, never rendered | elsewhere | `AGENTS.md:64` "A metadata-only fix is `internal: true` with no section"; `docs/pipeline.md:545-551` | none |
| No pipeline internals or composition rationale in entry text, the fix is deletion | elsewhere | `prompts/cti-run.md:687` "never about the pipeline ... no composition rationale"; `docs/pipeline.md:562`; `tools/check_run.py:6553` `reader-text-internals` | none |
| The Sonnet fire of 2026-08-28 04:09Z showed the defect in most of 36 entries | legacy | one-off event, the rules above answer it | none |
| Only `type: update` moves `updated_at`, a correction never re-floats | elsewhere | `AGENTS.md:64` "Only a non-internal `update` moves `updated_at`"; `docs/pipeline.md:569`. The `/live/` page it names is gone (the landing page is the brief) | none |
| Reader-facing corrections keep their sections, shown on the entry and day page | elsewhere | `docs/pipeline.md:537`, `:572` "page's § Updates" | none |
| Quality over quantity, completeness hard only for critical and high | elsewhere | `AGENTS.md:67`; `prompts/cti-run.md:90` "better dropped or held to two sentences" | none |
| English always, quotes translated and marked, original in `evidence[].original` | elsewhere | `prompts/cti-run.md:684`; `docs/pipeline.md:205-206`; `agents/cti-verification.md:126` | none |
| Model pins are the generic `sonnet` alias | elsewhere | `AGENTS.md:97` "never pin a dated model id"; `docs/adr/0018:13` | none |
| Concise output style, repo-wide | elsewhere | `.claude/settings.json:31` `"outputStyle": "Concise"` | none |
| heise-sec and inside-it-ch are operator-named, tier `essential` | elsewhere | `sources/sources.json:1521`, `:1760` (`tier: essential`, the directive in each record's notes); `tools/plan_sweep.py:1312` puts every essential source in each slice; `docs/architecture.md:292` | none |
| heise bodies: reader until September, `extract` since 2026-09-29 | elsewhere | notes of the `heise-sec` record in `sources/sources.json`, "2026-09-29: RECIPE" | none |
| Entry content may change when the changelog records it | elsewhere | `AGENTS.md:64` "Everything else may, when the record declares it in `fields`" | none |
| `xhigh` effort for the main agent and both sub-agents | elsewhere | `docs/operating.md:362`; `config/harnesses.yaml:98`; `docs/adr/0018:13` | none |
| The five official plugins are disabled in `.claude/settings.json` | legacy | no `enabledPlugins` key today, removed in commit `589cec6d9` (2026-08-29) | none |
| Workflows disabled, unused bundled skills off or user-only | elsewhere | `.claude/settings.json:42-56`, the setting itself | none |
| Re-enable a plugin only when a task needs it | legacy | the plugin list is gone; for tools `docs/operating.md:363` says how | none |
| Memory condensed from 28 files to 18 on 2026-08-28 | legacy | one-off event, the count has changed | none |
| Why: brief must be relevant to technical IR teams with no re-triage | elsewhere | `docs/goals.md:21`; `prompts/cti-run.md:90` "a briefing the reader works, not re-triages" | none |
| Fix these defect classes in published entries with internal records | elsewhere | `docs/pipeline.md:565` "a change with nothing to tell the reader is an internal record" | none |

## operator-directives-2026-09-29.md

| Statement (short) | Verdict | Evidence | New place |
|---|---|---|---|
| Operator's words: remove time limits, ensure every run ends | elsewhere | `docs/adr/0019:9` quotes them | none |
| 45-minute, 30-minute, 3-hour watchdog and time estimates are gone | legacy | finished transition | none |
| Termination by structure (finite lists, caps, bounded retries) | elsewhere | `prompts/cti-run.md:35`; `docs/adr/0019:13` | none |
| Only timing rule: 60 minutes of inactivity | elsewhere | `AGENTS.md:83`; `prompts/cti-run.md:35` | none |
| Sub-agents append progress lines | elsewhere | `agents/cti-research.md:41`; `agents/cti-verification.md` "Progress rides on your reads" | none |
| The Phase 7 poll keeps a 10-minute bound | legacy | now 9 minutes per blocking call, `prompts/cti-run.md:934` | none |
| Do not force a number of entries or rotation, the agent judges | elsewhere | `AGENTS.md:67`; `prompts/cti-run.md:102` | none |
| Zero entries healthy, several criticals or deep dives are correct | elsewhere | `AGENTS.md:65`; `prompts/cti-run.md:633` "Several in a day or none for a week"; `:482` | none |
| Deep-dive category rotation is a tie-breaker | elsewhere | `prompts/cti-run.md:489` "Never pass over the most deserving item for variety" | none |
| Slice size, campaign cadence, candidate sources are guides | elsewhere | `AGENTS.md:67` "A number in a prompt that is not a termination bound is a guide"; `AGENTS.md:129`; `tools/plan_sweep.py:2365` "(a guide)" | none |
| Audit batches of about 20 and audit window of about 21 days are guides | legacy | batches are 15 per pass (`prompts/quality-audit.md:102`), the window runs from the last full audit (`:83`) | none |
| Gate's runaway threshold moved to 24 hours | elsewhere | `tools/check_run.py:5243` `RUNAWAY_RUN_SECONDS = 24 * 3600`; `docs/operating.md:361` | none |
| 14 acknowledgment rows pruned | legacy | one-off event | none |
| Why: depth never traded for a clock | elsewhere | `docs/adr/0019:17` "Depth is never traded for minutes" | none |
| Never cut or sample work because of elapsed time | elsewhere | `prompts/cti-run.md:35` "Nothing is cut because a clock ran" | none |
| Never add a count-based rule | legacy | reversed in part by later decisions: word bounds (`docs/adr/0043`) and the audit's spawn cap (`docs/adr/0037`). For entry counts `AGENTS.md:67` holds | none |

## operator-directive-2026-10-19-audit-budget.md

| Statement (short) | Verdict | Evidence | New place |
|---|---|---|---|
| The operator's words of 2026-10-19 | keep | only summarised in `docs/adr/0021:9`, the last order in them stands nowhere | `memory/operator/operator-directive-2026-10-19-audit-budget.md` |
| Why: three audits at once, 55 spawns, eight days paused, 1,900 claims | elsewhere | `docs/adr/0021:9` | none |
| Breakdown: 17 spawns for passes, 38 verifier slices of 0.6M tokens | legacy | detail of a one-off event | none |
| Claim on `main` before the first spawn, 48-hour stand-down, superseded | elsewhere | `prompts/quality-audit.md:38`, `:84-95` | none |
| At most 20 spawns, logged in `budget.tsv` | elsewhere | `prompts/quality-audit.md:39` | none |
| `base.sha` limits the verifier to this fire's claims | elsewhere | `prompts/quality-audit.md:40` | none |
| Findings on unchanged text are `(pre-existing)` advisories, except F4 | elsewhere | `prompts/quality-audit.md:237`; `agents/cti-verification.md:244` | none |
| Legacy batches and the duplicate scan are secondary work | elsewhere | `prompts/quality-audit.md:243-247` | none |
| In an interactive session, finish the audit and confirm it is live first | keep | no prompt or record says it (grep `interactive` in `prompts/quality-audit.md` finds only the duplicate guard) | same note |
| 2026-12-25: skip settled claims, an extra pass over unread entries | elsewhere | `docs/adr/0037:13`; `prompts/quality-audit.md:102` | none |
| The 20 excludes verifier passes, the review session's reading | elsewhere | `docs/adr/0037:17` "did not answer that part"; `prompts/quality-audit.md:39` | none |
| Measured: skip saves 4 USD, a batch costs 7 | elsewhere | `docs/adr/0037:17` | none |
| Two extra passes take 30 entries until the queue is empty | elsewhere | `prompts/quality-audit.md:102` | none |

## operator-directive-2026-12-03-effort.md

| Statement (short) | Verdict | Evidence | New place |
|---|---|---|---|
| Keep the current reasoning effort, do not lower it | elsewhere | `docs/adr/0018:13` "never lowered to save tokens"; `docs/operating.md:362` | none |
| Add no effort key or argument to cut cost, do not re-propose | elsewhere | `docs/adr/0018:13` "no audit or retro proposes it again" | none |
| Thinking 16% of an 11.78 USD bill, 191K of 380K tokens | elsewhere | `docs/measurements/2026-12-03-fire-cost-trend.md:25`, `:36`, `:51` | none |
| Pointer to that measurement | elsewhere | the file stands under `docs/` | none |
| Validate v4.62 to v4.64 on the 2026-12-04 fire | legacy | done, one-off | none |

## operator-directive-2026-12-04-legacy-and-watchlist.md

| Statement (short) | Verdict | Evidence | New place |
|---|---|---|---|
| The 306 pending legacy entries keep their label only | elsewhere | `docs/adr/0026:13`; `state/legacy_review.json` holds 306 `pending` today | restated as context in `memory/operator/legacy-and-attack-surface.md` |
| "Not re-verified" label and `legacy_unverified` in exports | elsewhere | `docs/adr/0026:13` | none |
| No repair wave, the cleanup program is retired | elsewhere | `docs/adr/0053:13` | none |
| The scheduled audit takes no legacy batch | elsewhere | `prompts/quality-audit.md:245` "re-verify none on your own" | none |
| The operator was first told a wrong premise, then confirmed | legacy | one-off event | none |
| The July to September queue is not covered by the order | elsewhere | `prompts/quality-audit.md:102`; `docs/adr/0037:13` | pointer in the note |
| The watchlist is removed, the attack surface does its work | elsewhere | `docs/adr/0075:13` quotes the operator | none |
| The attack surface stays empty in the shipped profile | elsewhere | `docs/adr/0030:26`; `prompts/platform-review.md:94` | restated as context in the note |
| No sweep checks named products here, coverage unchanged | elsewhere | `config/org-profile.yaml:183-187`, empty lists | none |
| Why: no extra tokens, a public profile names no real systems | elsewhere | `docs/adr/0026:17`; `docs/adr/0030:17` "A real estate belongs in a private fork" | one line in the note |
| Propose no repair waves in an audit or review | elsewhere | `docs/adr/0026:13` "no audit or review proposes one" | restated in the note |
| Propose no fill of the attack surface in audit, retro or review; neither is a finding | keep | `prompts/platform-review.md:94` covers reviews only, nothing covers audit reports or retros | `memory/operator/legacy-and-attack-surface.md` |
| Do not re-propose generic standing interests | legacy | the `interests` key left with the watchlist (`docs/adr/0075:19`), and `prompts/cti-run.md:670` now asks for a requirement to be proposed in the retrospective | none |
| Reopen only when the operator raises it | elsewhere | `docs/adr/0026:27` | restated in the note |

## operator-directive-2026-12-07-critical-bar.md

| Statement (short) | Verdict | Evidence | New place |
|---|---|---|---|
| Exploited, unauthenticated edge flaws are `critical` | elsewhere | `prompts/cti-run.md:635`; `agents/cti-verification.md:159`; `docs/adr/0027:13` | none |
| Exception: mitigation in place by default is `high`, with its action | elsewhere | `prompts/cti-run.md:635` | none |
| Shipped in v4.95 | legacy | history | none |
| Background: vCenter, Barracuda and Exchange cases | elsewhere | `docs/adr/0027:9` | none |
| Why: only `critical` notifies | elsewhere | `docs/adr/0027:9` | none |
| The 2026-12-07 Exchange entry stays `high` | elsewhere | the exception at `prompts/cti-run.md:635` yields it; `prompts/quality-audit.md:194` re-grades only a current action | none |
| Weeks-old, fully actioned `high` entries stay as filed | elsewhere | `prompts/quality-audit.md:194` "a weeks-old, fully actioned entry stays as filed" | none |
| Do not re-raise; reopen on operator word or channel flooding | elsewhere | `docs/adr/0027:26`; `prompts/platform-review.md:94` | none |

## auto-publish-routine-fixes.md

| Statement (short) | Verdict | Evidence | New place |
|---|---|---|---|
| Routine fixes go end to end, never stop to ask | keep | nowhere else | `memory/operator/auto-publish-routine-fixes.md` |
| Why: auto mode, the full chain is the finish line | keep | nowhere else | same |
| Stage memory whenever it was touched | elsewhere | `AGENTS.md:115` "Always include `memory/` when memory was touched" | none |
| Still pause for destructive, infrastructure and editorial changes | keep | nowhere else | same |
| `permissions.defaultMode: "bypassPermissions"`, do not remove | keep | `.claude/settings.json:58`; no doc states it | same |
| Allow rules for memory paths: keep, widen on a prompt, use write and edit tools | legacy | the notes leave `.claude/` for `memory/`, the globs name `.claude/memory` (see "unsure") | none |
| The container dies, uncommitted memory did not happen | elsewhere | `AGENTS.md:62` | none |
| No auto-merge run: poll first, then dispatch by REST | keep | `.github/workflows/auto-merge-claude.yml:64-69` still takes `branch` | same note |
| "couldn't find remote ref" after an earlier merge is a harmless race | keep (narrowed) | the push-triggered job now passes `--sha` and ends cleanly (`tools/ci.py:383-386`). A dispatch has no `--sha` and still fails | same note, for the dispatch only |
| v4.46 and v4.47 merged on their own push | legacy | one-off evidence | none |

## changelog-hygiene.md

| Statement (short) | Verdict | Evidence | New place |
|---|---|---|---|
| Behaviour history only in `prompts/CHANGELOG.md`, no version annotations elsewhere | keep | `prompts/cti-run.md:210` and `docs/adr/README.md:5` say where history lives, neither bans annotations | `memory/changelog-hygiene.md` |
| The two prompt banners are the only other version markers | keep | nowhere else | same |
| Why: noise, staleness, duplication | keep | nowhere else | same |
| Keep dated operational reasons inline | keep | nowhere else | same |
| `prompt-version` gate check | elsewhere | `tools/check_run.py` `prompt-version` enforces it. The old detail is outdated: an uncommitted record of a run that edited no prompt now WARNs | pointer in the note |

## decision-2026-12-06-constituency-incident-floor.md

| Statement (short) | Verdict | Evidence | New place |
|---|---|---|---|
| Open this when editing the gate or the floor | keep | becomes the description | `memory/constituency-incident-floor.md` |
| Why: the FAIL on an empty mapping turned "routine" into "dropped" | elsewhere | `docs/adr/0009:23`; `prompts/cti-run.md:641` | none |
| The wastewater plant dropped on 2026-12-03 | elsewhere | `docs/adr/0009:23` | none |
| The ARA Lyss-Limpachtal case shipped | legacy | one-off comparison | none |
| A schema rule must not decide a constituency signal | elsewhere | `prompts/cti-run.md:641` "kept at this floor, not dropped" | none |
| Bounds: routine incident, home region and sector, strict without profile | elsewhere | `tools/check_run.py:5294-5306`; `docs/pipeline.md:355-361` | none |
| Over 120 words WARNs | elsewhere | `tools/check_run.py:5280`; `docs/pipeline.md:2229` | none |
| Measured: floor entries 84 to 101 words, too long at 129 | keep | nowhere else | `memory/constituency-incident-floor.md` |
| Verifier files F11 for an unmapped stated behaviour | elsewhere | `agents/cti-verification.md:124` "a clearly described behavior with no id is F11" | none |
| An outage is not a floor incident | elsewhere | `docs/adr/0065:13`; `prompts/cti-run.md:643` | none |
| Other kinds and higher priorities still FAIL | elsewhere | `docs/pipeline.md:355-361` | none |
| Not done: no new frontmatter flag | keep | no record holds it | `memory/constituency-incident-floor.md` |
| Not done: no carve-out for private Swiss companies | keep | no record holds it | same |
| Not done: no version gate | legacy | transition note | none |

## decision-2026-12-04-sonnet-compaction.md

| Statement (short) | Verdict | Evidence | New place |
|---|---|---|---|
| A 400000 window per Sonnet and Opus generation | elsewhere | `.claude/settings.json:33-40` | none |
| A new generation needs its own key, check `model_id` | legacy | the top-level `autoCompactWindow: 400000` (`.claude/settings.json:33`, commit `fe1231d30`, 2026-12-25) covers a model without a key | none |
| Evidence of 2026-12-04: calls, tokens, replay | legacy | one-off analysis; the reason stands at `docs/operating.md:364` | none |
| Smaller fires never reach the threshold | legacy | figures of single fires | none |
| The settings schema defines the per-model key, which replaces the top level | keep | nowhere else | `memory/compaction-window.md` |
| A routine's first fire proves that it engages | legacy | done on 2026-12-05 | none |
| Safety net: hook, re-read rules, gate | elsewhere | `AGENTS.md:128`; `.claude/hooks/precompact.sh`; `agents/cti-research.md:45`; `agents/cti-verification.md:102`; `tools/check_run.py:1314` `run-clock`, `:1351` `verification-confirmation` | pointer in the note |
| Revisit on a lost decision, and note why | keep | nowhere else | `memory/compaction-window.md` |
| "Remove the Sonnet key" as the way back | legacy | removing it now falls back to the same 400000 at the top level | none |
| How to measure a fire's call sequence without its container | keep | `docs/measurements/2026-12-02-context-anatomy.md` has the method only in part | `memory/compaction-window.md` |
| First compacted fire: 21% cheaper per call, no decision lost | keep | no record holds it | same |
| S1 billed more for 195 calls | legacy | one fire | none |
| Research agents got a progress file | elsewhere | `agents/cti-research.md:41` | none |
| Second check: trigger sits near 300K | elsewhere | `AGENTS.md:128` "compaction engages near 300K" | none |
| Second check: no lost decision, re-reads, 112.13 against 175.13 USD | keep | nowhere else | `memory/compaction-window.md` |

## Old file to new file

| Old file | New file |
|---|---|
| `operator-directives-2026-08-28.md` | dropped |
| `operator-directives-2026-09-29.md` | dropped |
| `operator-directive-2026-10-19-audit-budget.md` | `memory/operator/operator-directive-2026-10-19-audit-budget.md` |
| `operator-directive-2026-12-03-effort.md` | dropped |
| `operator-directive-2026-12-04-legacy-and-watchlist.md` | `memory/operator/legacy-and-attack-surface.md` |
| `operator-directive-2026-12-07-critical-bar.md` | dropped |
| `auto-publish-routine-fixes.md` | `memory/operator/auto-publish-routine-fixes.md` |
| `changelog-hygiene.md` | `memory/changelog-hygiene.md` |
| `decision-2026-12-06-constituency-incident-floor.md` | `memory/constituency-incident-floor.md` |
| `decision-2026-12-04-sonnet-compaction.md` | `memory/compaction-window.md` |

The six new notes pass the per-note checks of `tools/memory.py`. The index was not written.

## For the session

1. **Memory allow rules in `.claude/settings.json`** match nothing after the move. `docs/adr/0091` already says they are the operator's to remove. I did not carry "widen the glob if a write prompts" into a note: it tells an agent to loosen its own permissions.
2. **A link to an old path** needs a new target: `prompts/platform-review.md:94` still points to `.claude/memory/operator-directive-2026-12-04-legacy-and-watchlist.md` (new: `memory/operator/legacy-and-attack-surface.md`). The Links lines of records 0009, 0018, 0019, 0021, 0026 and 0027 name old files that are dropped or renamed; an accepted record is not rewritten.

## Unsure

- `get_trigger` (in `memory/compaction-window.md`) is a tool of the cloud routine setup that I could not check from here. `list_events` exists.
- Changelog hygiene: `docs/pipeline.md` says "from v4.171 on" in several places as a boundary of the data model. The old rule does not mention that case, so the note bans annotations without an exception.
- Changelog hygiene was set by the operator. I placed it under `memory/` because it is a convention of the platform and the old manifest let the file flow to forks. The incident floor and compaction notes moved from `decision-*` (did not flow) to `memory/` (flows) because they hold lessons about the gate and the harness. The compaction figures are this deployment's; move that note to `memory/operator/` if they should not travel.
- The generic-standing-interests verdict (legacy) rests on reading "interests" as the removed watch list key.
