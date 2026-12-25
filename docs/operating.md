# Operating

Operator's reference for the autonomous CTI pipeline: one-time setup, the publishing chain, the operations dashboard, the sub-agent capability ceiling, and what to do when something goes wrong.

The full run narrative lives in the prompts themselves — [`prompts/cti-run.md`](../prompts/cti-run.md) (the intel run, fired on the operator's cadence) and [`prompts/quality-audit.md`](../prompts/quality-audit.md) (the quality-audit run). These are the pipeline's two routines; the weekly strategic run was retired on 2026-08-27. The data model (entries, entity registry, run records) is [`docs/pipeline.md`](pipeline.md). This file is the operator-facing wrapper around them.

---

## Publishing chain — feature branch only

`main` is protected: only [`.github/workflows/auto-merge-claude.yml`](../.github/workflows/auto-merge-claude.yml) promotes commits onto it. Every Claude Code session in this repo (interactive or routine) operates on a `claude/<adjective>-<name>-<id>` feature branch.

```
routine fires (cloud, scheduled — intel run + quality audit, each on the operator's cadence)
   │
   ▼
feature branch  ─── git push ───▶  auto-merge-claude.yml
   (claude/<…>)                      │
                                     ▼ ff-merge to main (or a regular merge whose conflicts on
                                     │  the shared state files tools/merge_state.py resolves
                                     │  record by record; entry + run-record files are
                                     ▼  per-run unique paths and cannot conflict)
                                   main  ─── workflow_run ───▶  deploy-site.yml
                                                                   │
                                                                   ▼ runs site/build.py,
                                                                     force-pushes to gh-pages
                                                                   ▼
                                                                 https://ctipilot.ch/
```

The redundancy: the routine's local clone may be staleness-biased (network proxy mirrors github.com on a schedule, not per-pull), so the auto-merge workflow runs the same merge logic against the live `main` tip on a github-hosted runner. Two passes catch races the local routine missed.

**Direct push to `main` is forbidden** by the `main-protect` ruleset. Don't try it from a routine, a worktree, or a CI job.

---

## One-time setup

### 1. Install the Claude GitHub App

The routine container pushes through an internal git proxy that uses a scoped GitHub credential. The most reliable credential source is the **Claude GitHub App**.

1. Go to <https://github.com/apps/claude>.
2. **Configure** (or **Install** if it's not yet on your account).
3. Under **Repository access**, either:
   - **All repositories**, or
   - **Only select repositories** → add this repo.
4. Save.

If you'd rather use `gh`-token sync, the alternative is:

```sh
gh auth refresh -h github.com -s repo
# then in a Claude Code CLI session:
/web-setup
```

This widens your `gh` token to include `repo` write scope and syncs it to your claude.ai account. The Claude GitHub App route is more durable.

Either way, the credential the routine uses must have write access to this repo, otherwise the push step fails with HTTP 403 *(Permission to … denied)*.

### 2. Workflow permissions for `auto-merge-claude.yml`

[`auto-merge-claude.yml`](../.github/workflows/auto-merge-claude.yml) runs against pushes to `claude/**` branches. It needs `contents: write` on the default `GITHUB_TOKEN` so it can fast-forward `main`.

- The workflow declares this in its `permissions:` block, so for most repos it works without further configuration.
- If your repo or organization has set the default `GITHUB_TOKEN` permissions to **read-only**, the workflow's `git push origin main` is rejected and the run's output stays on the feature branch (the run's Phase 7 then reports `publish: pending`).
- To check / fix: GitHub repo → **Settings** → **Actions** → **General** → under **Workflow permissions**, choose **Read and write permissions**, save.

The workflow also exposes a manual `workflow_dispatch` trigger with a `branch` input, so you can merge a `claude/...` branch that was pushed before the workflow existed (or re-run after fixing an issue). GitHub repo → **Actions** → **Auto-merge claude/\* branches to main** → **Run workflow** → enter the branch name.

### 3. Enable GitHub Pages

The site at <https://ctipilot.ch/> is the published reader. Enable Pages once:

1. GitHub repo → **Settings** → **Pages**.
2. Under **Build and deployment**, set **Source** to **Deploy from a branch**, **Branch** to **`gh-pages`**, **Folder** to **`/` (root)**.
3. Save.

The first push to `main` that touches the content store (`entries/`, `runs/`, `entities/`, `state/`, `sources/`, `docs/`, `prompts/`, `README.md`, `site/`, or the workflow itself) triggers [`.github/workflows/deploy-site.yml`](../.github/workflows/deploy-site.yml), which runs `site/build.py` and force-pushes the rendered site to `gh-pages`. The custom domain comes from the `CNAME` file at the repo root (`ctipilot.ch`).

### 4. Set up the routines

In <https://claude.ai/code/routines>, create these routines against this repository. The full, version-controlled text of every routine invocation prompt — plus a catalog of the in-repo prompts they load — lives in [`docs/routines.md`](routines.md); keep the live routine config in sync with it.

1. **Intel run** — any cadence you like: several fires per working day (e.g. every 4–6 h) or a single daily fire are equally first-class. The prompt is cadence-agnostic and self-healing: each fire derives its window from the gap since the previous intel fire that swept (an audit record or a stood-down fire never anchors it, `window_hours = max(24, gap + 2)`, printed by the state digest), so missed fires are caught up automatically and the operator can change the cron freely without touching the prompt. More fires mean lower latency, never more content — dedup ensures a re-scan republishes only the new delta (a covered finding receives a changelog record on its existing entry, never a second entry), and entry volume follows a strict relevance/actionability gate, not a count. Prompt, exactly one line: `Read prompts/cti-run.md and execute it.`
2. **Quality audit** — operator-chosen cadence (weekly is typical; the prompt is cadence-agnostic and audits the window since the previous full audit, the last one that ran coverage re-sweeps, at most the trailing seven days). Prompt, exactly one line: `Read prompts/quality-audit.md and execute it.` It audits that window (truth re-verification of published entries against primaries, independent coverage re-sweeps, systemic drift review, watch-item and fix-effectiveness follow-through, the ATT&CK-pin freshness check), appends `correction` / `improvement` changelog records to the published entries it finds wrong or thin (and an `update` record for a development it finds on a covered story), and folds in the monthly priority-calibration review on the first fire of each calendar month. Self-healing across missed fires; a 72-h `duplicate-audit` guard makes double fires safe. Full rationale and catalog entry: [`docs/routines.md` § 1b](routines.md#1b-quality-audit--operator-chosen-cadence-weekly-is-typical).
3. **Platform review (on demand, v4.156).** The daily platform-review session that read each fire after it published (2026-12-07 to 2026-12-25) is retired. The weekly audit carries its checks (Phase 3 item 16, `python3 tools/fire_review.py --since YYYY-MM-DD`). For a deeper from-scratch review, start a fresh interactive session on the Fable model with "Read `prompts/platform-review.md` and run the platform review." It runs as a commander that delegates the reading and editing to sub-agents. Start it outside a routine's window, because every session shares one usage limit.
   `fire_review.py` also prints what the later verifier passes found, by the reason a claim was in their scope, and names the fires it left out for lack of a remediation file.
3a. **Retired routines** — the weekly strategic run and its backup (`Read prompts/weekly-summary.md …`) were removed on 2026-08-27; the prompt file no longer exists, and the entries they wrote were deleted on 2026-08-29. If your routine config still lists either, **delete them** — a fire against a missing prompt cannot do anything useful.
4. **Permissions** — leave **Allow unrestricted branch pushes** *off*. The routines push to `claude/**` only; the auto-merge workflow promotes.
5. **Sub-agent capability ceiling** — see § [Sub-agent capability ceiling](#sub-agent-capability-ceiling) below.
6. **Environment variables for self-identification (fallback layer)** — every agent's primary identity source is the model line the harness injects into its own system prompt (`You are powered by the model named … The exact model ID is …`), which is generated per-agent at spawn time and reflects a sub-agent definition's `model:` pin (verified empirically 2026-07-09: pinned sub-agents reported Sonnet from their prompt line while the container env said Opus). Additionally set both env vars in the routine container as the fallback for any agent whose context lacks that line:
   - `CLAUDE_FRIENDLY_NAME` — the human-facing name (e.g. `Claude Sonnet 5.5`). Should match the friendly name a release blog post would use.
   - `CLAUDE_MODEL_ID` — the canonical model id the harness identifies the agent by (e.g. `claude-sonnet-5-5`).
   The env vars are **container-scoped** — they describe the main-agent default and cannot see a sub-agent's `model:` pin, which is why they are the fallback, not the primary: an env-fallback `**Model:**` line carries the marker `— container default, env fallback` so the run record preserves the provenance. Keep them matched to the routine's configured main-agent model.
7. **`JINA_API_KEYS` / `JINA_API_KEY` — reader-proxy API key pool (required to keep the last-resort rung alive).** The fetch bridge's jina reader transport (`tools/fetch_source.py jina <URL>` and the `url` auto-fallback — the LAST rung of the fetch ladder, used only when every direct transport fails or a source record pins `fetch_method: jina`) authenticates every `r.jina.ai` request with `Authorization: Bearer <key>` when at least one key is configured in the routine container. With a key the connector gets a dedicated rate limit and the `X-Engine: browser` rendering tier, which recovers article bodies the default engine cannot (e.g. heise.de per-article pages behind the TollBit gate — recovered 2026-07-12). Without any live key the connector still *tries* the anonymous free tier, but that rung is best-effort only — it was observed answering HTTP 401 on 2026-07-18 — so an empty pool means the reader-dependent hosts (JS-only SPAs no other rung reads; no record pins the reader today) can go dark. heise bodies read with `extract` since 2026-09-29, and cisa.gov pages without a structured recipe read with `WebFetch` since v4.18.
   - **Multiple keys, automatic rotation:** `JINA_API_KEYS` takes one or more keys separated by commas / semicolons / whitespace (listed order = spend order); the original single-key `JINA_API_KEY` still works and is appended after the list (it may itself carry a separated list). A key answering HTTP 402 (balance exhausted) or 401 (invalid/revoked) is skipped for the rest of the process and the next key takes over; when **no** live key remains the connector tries the anonymous free tier as a best-effort backstop — treat an exhausted pool as a reader outage, not a fidelity downgrade.
   - **Get a key:** <https://jina.ai/api-dashboard/> (a fresh key carries a finite token balance; a browser-engine page fetch costs roughly 5–20 k tokens).
   - **Set keys ONLY as container environment variables.** Keys are read exclusively from the environment — never commit one to any file in this repo, and never paste one into a prompt or config.
   - **Monitor the pool:** `python3 tools/fetch_source.py jina-usage` prints every configured key's remaining balance plus the pool total, and warns on stderr when the combined balance drops below 1 M tokens or every key is dead. When the pool runs low, generate a new key and add it to `JINA_API_KEYS`; no repo change is needed.
   - **Token/request savers (on by default):** the connector answers repeat fetches of the same URL from a **local disk cache** (`JINA_CACHE_DIR`, default `/tmp/ctipilot-jina-cache`; `JINA_CACHE_TTL`, default 3600 s, `0` disables) — zero API requests, zero token spend for the second and later reads within the hour, which covers the verifier re-reading every entry source the research agents already fetched. Live requests also send `X-Cache-Tolerance: 3600`, letting the reader serve its own recent snapshot instead of re-crawling. Both horizons are well inside the multi-hour window each intel run processes. The planner's feed probe passes `--no-jina` for every `fetch_method: webfetch` record (2026-12-07), so a walled host the agents read with `WebFetch` never spends reader credit on every fire's probe.
8. **Allow the `cti-verification` and `cti-research` sub-agent types** — since v4.1 a single verifier definition (`cti-verification`, pinned to the generic `sonnet` alias) is spawned on every Phase 5.7 iteration; the former `cti-verification-alt` rotation variant is retired. Both definitions live under `.claude/agents/`; if the routine needs an explicit allow-list, include both names.

---

## Customizing the organization profile

Everything organization-specific is parameterized in [`config/org-profile.yaml`](../config/org-profile.yaml): who the entries are for (name, sector, region, description, audience), the **product watchlist** (estate technologies swept for advisories / exploitation every run — e.g. Windows Server, Windows clients, a firewall line), the **supplier watchlist** (companies swept for breach / incident / compromise reporting), standing free-text interests, and the **vulnerability-triage scheme** (your own categories with criteria + response targets; when configured, every vulnerability entry carries a structured `org_triage: {category, rationale}` frontmatter block derived from the entry's cited facts).

To change it:

1. Edit `config/org-profile.yaml` (the file documents its own strict-YAML syntax; sectors/regions must be `site/taxonomy.yaml` values).
2. Run `python3 tools/compose_prompts.py --check` to validate, then `--write` to render the values into the `ORG-PROFILE` managed blocks inside `prompts/cti-run.md`, `prompts/verification.md`, and both agent definitions (`cti-research`, `cti-verification`). **Never edit those blocks by hand.**
3. Commit the config **and** the composed files together, on a feature branch as usual.

If you edit the config on an operator branch (e.g. via the GitHub web UI) and forget step 2, the [`compose-profile`](../.github/workflows/compose-profile.yml) workflow composes and commits for you; on `claude/**` branches and `main` it is check-only and fails loud instead (auto-committing there would race the auto-merge workflow). `tools/check_run.py` FAILs (`org-profile`) when the config exists but does not load.

Guardrails you get for free: watchlist matches only *lower the relevance bar* (they never bypass recency / verification / sourcing gates); watchlist-driven entries carry `watchlist_hit: true` + the `watchlist` tag and are capped by the ≤ ⅓ anti-overshoot guideline so general threat-landscape coverage always stays primary; a zero-hit sweep is reported as one `Watchlist:` line in the run record, never padded entries. Empty watchlists + no triage scheme (the shipped default) make every profile-driven behaviour a no-op.

**Scope exclusions and attack surface.** `scope_exclusions` names technology the organization does not run, `attack_surface` what it does run. Both ship empty. A scope rule marks an item for the agent, it never drops one by itself, and it never covers a critical item or a high one that is exploited. After an edit, compose as above and test the rules:

- `python3 tools/scope_rules.py check` validates both blocks and lists every rule, expired ones included.
- `python3 tools/scope_rules.py match "<product>"` says which rule covers a product.
- `python3 tools/scope_rules.py replay --since 2026-12-01` shows what the rules would have marked in past fires.

The weekly audit samples the drops made under a rule and recommends a review when one is due.

**Closed-source feeds:** point your provider-export / ISAC-download script at the `intel/<YYYY-MM-DD>/` drop-folder contract ([`intel/README.md`](../intel/README.md)) — the next fire ingests the documents via a dedicated intake sub-agent and cites them via `closed_sources` frontmatter records (referenced, never linked). There is no TLP gate: everything you drop is fair game to process, so the control is what you place in the repo. **Private hosting:** to run the whole stack org-internally (private repo, internal web server on a scheduled pull → build → serve loop) so nothing is world-readable, follow [`docs/private-deployment.md`](private-deployment.md).

## The threat map

The map ranks the actors, techniques, access vectors and product classes that the entry store says press on this organization. Agents use it to raise attention, never to drop an item. Each fire's `plan_sweep.py` writes the digest to `work/<run-id>/threat-map.md`. The weekly audit reviews it, pins expected threats and freezes a snapshot in `state/threat_map.json`.

- `python3 tools/threat_map.py digest` prints what a fire reads.
- `python3 tools/threat_map.py names` prints the names the headline watch searches, each with its reason.
- `python3 tools/threat_map.py review --since YYYY-MM-DD` compares the map with what then hit.

Leave `snapshot`, `pin` and `unpin` to the audit: they change its baseline.

---

## Updating the MITRE ATT&CK pin

Every ATT&CK-facing feature — entry `techniques[]` validation, the entity
and CVE TTP sections, the [`/attack/`](https://ctipilot.ch/attack/)
coverage matrix and its Navigator-layer exports — renders against one
pinned release committed at
[`attack/enterprise-attack.json`](../attack/enterprise-attack.json)
(contract: [`attack/README.md`](../attack/README.md)). The quality-audit
routine runs `python3 tools/attack_data.py --check` on every fire and records
the result in its run record, so a stale pin surfaces on its own; any session
(routine or operator) may perform the update:

```sh
python3 tools/attack_data.py --check      # exit 1 = newer upstream release exists
python3 tools/attack_data.py --update     # fetch latest, rewrite the dataset, print the delta
python3 tools/attack_data.py --selftest   # offline invariants on the committed file
python3 site/build.py && python3 site/test_build.py
```

Commit the regenerated JSON on a feature branch with the printed change
summary (new / renamed / newly-revoked techniques, tactic changes) in the
commit body. Never hand-edit the dataset and never hardcode tactic or
technique tables anywhere — releases genuinely drift (v19 replaced Defense
Evasion with Stealth + Defense Impairment). Revoked ids keep resolving
via `revoked_by` forwarding, so updating the pin never breaks entries that
cite an older release's ids; after an update, `tools/check_run.py` FAILs (`attack-mapping`) a
revoked/deprecated id on the run's own new and updated entries and WARNs
on it store-wide (`--all`).

## Source-health snapshot

[`tools/source_health.py`](../tools/source_health.py) is an independent health-check of every source, probed via its *actual recipe* (feed discovery for RSS sources, the documented `tools/fetch_source.py` subcommand for bridge/API sources, browser-UA HEAD→GET for the rest). Records per-source status into `state/source_health.json` (bounded history, 12 runs). Runs as the [`source-health`](../.github/workflows/source-health.yml) GitHub Action on Sundays at 04:30 UTC, on manual `workflow_dispatch`, and in each intel fire's Phase 5 with `--if-older-than 20` (at most one full sweep per 20 h, otherwise it prints the UNSOLVED list only).

The Ops dashboard surfaces this once `state/source_health.json` exists. The signal you're looking for is the **stable** failing pattern (a source that's been unreachable for the last 3+ snapshots) versus one-fire luck (a one-off 503 on the day a run happened to probe). Use it to decide which sources to demote in `sources/sources.json` versus which to leave alone because they recovered.

To run manually: `python3 tools/source_health.py --dry-run --timeout 12`.

## Source candidates

[`tools/source_candidates.py`](../tools/source_candidates.py) walks the last 30 days of entries, counts every outbound link host, subtracts hosts already in `sources/sources.json` and the news-aggregator allowlist, and outputs the top-N missing-but-cited domains. Operator runs manually (or as a periodic cron) to spot publishers worth promoting to `status: candidate`. Pure post-hoc analytics; no runtime cost on the pipeline.

```sh
python3 tools/source_candidates.py                # last 30 days, top 20
python3 tools/source_candidates.py --window-days 14 --top 30
python3 tools/source_candidates.py --json         # machine-readable
```

## Operations dashboard

Live at [`/ops/`](https://ctipilot.ch/ops/). Built entirely from the frontmatter of the run records under `runs/**`, rendered server-side at build time. Surfaces:

- **Recent runs** — one row per fire: kind (intel/audit), main model, prompt version, duration, `entries_published` (new entries) / `entries_updated` (existing entries the fire appended a changelog record to, listed in `updated_entry_ids`), sub-agent allocation per S1–S4 (audit passes on audit fires), fetch failures, `sources.json` edits, publish status and the verification verdict. The latest-run panel adds the entries dropped by verification and each iteration's findings.
- **Stale sources** live on [`/sources/`](https://ctipilot.ch/sources/) (the "Stale only" filter), not on the Ops dashboard: active sources whose `last_successful_fetch` is more than 7 days old, beside each source's reliability, status and lifecycle counters.
- **Source health** — the recipe-level probe snapshot from `state/source_health.json`, floating only the unsolved problems (`needs-bridge` / `needs-demote` / `needs-content-fix` / `stale-content`).
- **Cost**: one row per fire with measured usage (the retrospective's `facts.usage`, from `tools/session_usage.py`): estimated USD, calls, cache reads, output and thinking, the main agent's peak context, the costliest sub-agent, and the verifier's passes after its first pass's truth and editorial findings, with the median of the last seven intel fires. A busy fire costs about three times a quiet one, and the difference follows the verifier passes (`docs/measurements/2026-12-06-cost-review.md`).

Operator-side signals to watch:

| Signal | What it usually means |
|---|---|
| A scheduled fire with no run record | The container died before the Phase 6 push — the one outcome the prompts are engineered against. Check the routine's run log in claude.ai; the next fire self-heals the coverage window, but investigate anything recurring. |
| `entries_published` at zero across many consecutive intel runs | Legitimate on quiet intraday windows; suspicious over multiple days. Read the run-record bodies (verification notes) — they must say *why* windows were quiet (out-of-window drops, dedup, borderline drops). |
| `verification_residual_count` non-zero on consecutive runs | Verifier is finding the same residual issue repeatedly. Check the run records' verification notes; if a check needs adjusting, edit the agent definition (`.claude/agents/cti-verification.md`) and bump the prompt version. |
| `verification-confirmation` FAIL/WARN on `tools/check_run.py` | A v3.23+ run record's final verdict is CLEAN but the previous iteration was not also CLEAN (double-CLEAN gate). FAIL pre-commit when there was room to confirm; WARN when the record explains it (`verification.confirmation_waived`, a first CLEAN landing exactly at the iteration cap, or an audit's `verification.budget_cut`). A CLEAN `fix-check` pass after a NEEDS_FIXES (decision rule 5) passes. On v3.23–v4.0 records a same-model confirming pair also WARNs (the retired rotation era); from v4.1 the single `sonnet`-pinned definition runs every iteration and that shape is normal. Repeated waivers mean the loop is being short-circuited — investigate the run notes. |
| `residuals` or `cap-breach` pill on the Ops dashboard | The verifier's final iteration returned `NEEDS_FIXES`. `residuals` (below the cap) is normal: decision rule 5 publishes a low-residual loop after one fix-check with the residuals logged. `cap-breach` means the loop reached the 8-iteration cap and published fail-open. Any `cap-breach`, or the same residual class on several consecutive fires, is the signal to investigate: the verifier is either finding real defects (research or composition regression) or chasing fabricated ones (verifier prompt regression). |
| Any WARN surviving past an audit | The zero-warning discipline (v3.28) holds `check_run.py --all` at **0 warn · 0 fail** after every audit: runs fix their own fixable warnings pre-commit; the audit fixes the rest at root cause or — settled history on run records only, which stay immutable — acknowledges them with a reason in `state/warning_acknowledgments.json` (reported separately as `N acknowledged`, counted as zero). A WARN that outlives an audit means the sweep was skipped; a growing ledger means history is being acknowledged instead of causes being fixed — review the ledger diff in the audit commits. |
| Same source under the `/sources/` "Stale only" filter for >14 days | The source is dead, blocked, or its canonical URL changed. Open it manually; if the publisher restructured, update `url` in `sources/sources.json` and let the agent recover; if the publisher is gone, demote it. |
| `fetch_failures` spike on one sub-agent | Either a publisher block (frequent on CISA / NCSC.ch — KEV, CSAF and the NCSC.ch hub are routed via [`tools/fetch_source.py`](../tools/fetch_source.py), and other cisa.gov pages via `WebFetch` since v4.18) or a transient network event. If it persists across runs for the same host, add the host to the bridge fetcher. |
| Prompt version not bumped after a prompt edit | `tools/check_run.py` cross-checks the run record's `prompt_version` against `prompts/CHANGELOG.md`; this should never happen in production. If it does, the prompt-versioning rule (CLAUDE.md) was skipped — restore the bump. |

---

## Sub-agent capability ceiling

The research sub-agents the runs spawn (S1–S4 + conditional S5 on intel runs, G1–G3 on audit fires) and the cold-reader verifiers are the single most dangerous configuration surface: a sub-agent that follows an injection-laced page could perform writes the parent never intended. The agent definitions in [`.claude/agents/`](../.claude/agents/) pin each role's ceiling — keep the live routine config matched to them:

| Role | Toolset |
|---|---|
| `cti-verification` | `Read`, `Grep`, `Glob`, `WebFetch`, `WebSearch` and `Bash`, no `Write`/`Edit`. `Bash` runs the `tools/fetch_source.py` bridge, writes the pass's own verdict files under `work/<run-id>/` (claims, findings, notes, a progress line) and runs `tools/verify_close.py`, which renders the report. Never entries, state or git: the verifier reports, the main agent owns all edits. |
| `cti-research` | Read-only **plus** `Write`/`Edit`/`Bash` scoped by contract to `work/<run-id>/` artefacts (findings YAMLs, url-liveness ledger appends, timestamp checkpoints). Never entries, state, or git. |

The main agent retains the full toolset (it has to write the entries and the run record and push the commit). Sub-agents never compose published content and never touch git directly.

Verify the live routine config matches the definitions as a periodic operator-checklist task — the YAML frontmatter names the allowed tools, but the runtime is what enforces them.

---

## Rotation cadence (credentials)

The routine credential (Claude GitHub App installation token, or the synced `gh` token) inherits its lifetime from the underlying credential. Rotate at least every 90 days, or whenever a routine operator leaves:

- **Claude GitHub App** — re-install the App on the repo to roll the installation token. No prompt or routine change needed.
- **`gh`-token sync** — re-run `gh auth refresh -h github.com -s repo` and `/web-setup` from a Claude Code CLI session.

A leaked credential lets the holder push commits as the routine. Because every routine commit appears in the git diff and every prompt edit triggers the in-prompt CHANGELOG-bump rule, a maliciously crafted run is detectable but not preventable in real time. The defensive frame is "detect and correct".

- **`JINA_API_KEYS` / `JINA_API_KEY` (reader proxy)** — rotate on *consumption*, not a calendar: each key carries a finite token balance, and `python3 tools/fetch_source.py jina-usage` reports what remains per key and for the pool (stderr warning below 1 M tokens combined, or when every key is dead). Generate a replacement at <https://jina.ai/api-dashboard/> and add it to the routine container's `JINA_API_KEYS` — nothing in the repo changes; the connector spends keys in listed order, skips exhausted/invalid ones automatically, and tries the anonymous free tier when the whole pool is dead — a best-effort backstop only (observed answering HTTP 401 on 2026-07-18), so treat a dead pool as an outage of the ladder's last-resort rung and replace the key promptly (the quality audit checks the pool on every fire as of v3.25). Also rotate immediately if a key is ever exposed (pasted into a chat, a log, or a commit): the blast radius of a leak is only spend-down of the token balance and requests attributed to your account. Env-var setup: § [Set up the routines](#4-set-up-the-routines), item 7.

---

## Limits to be aware of

- **No wall-clock budget; reasoning effort per role.** Since prompt v4.14 (operator directive 2026-09-29) a run and its sub-agents take as long as the work needs. Termination is structural (finite slices, one continuation per research domain, the 8-iteration verifier cap, bounded retries), and the only timing rule is hang detection on inactivity: a sub-agent that writes nothing under `work/<run-id>/` for 60 minutes and sends no completion notification is treated as stalled and not waited on. Reasoning effort is pinned in each definition's frontmatter, `xhigh` for both research and the verifier. Failing to write the run record is the worst outcome. `check_run.py` WARNs only on a run longer than 24 h, the stall class. A sustained slowdown on a national-CERT host shows up as `fetch_failures` for that source on the Ops dashboard, not as a missed run.
- **Main-session effort is operator-controlled.** The sub-agent effort levels above are fixed in the repo (their frontmatter), but the **main routine session's** effort is set by the routine/container configuration, not by anything in the repo. `xhigh` is the configured session effort (operator directive 2026-08-28; `.claude/settings.json` `effortLevel`) — the main agent's triage, dedup, composition, and verifier-loop orchestration are all reasoning-heavy — and it takes effect regardless of the sub-agents' own pinned effort. The operator kept every role's effort on 2026-12-03 (`.claude/memory/operator-directive-2026-12-03-effort.md`): the audit's model-generation baseline (quality-audit Phase 3 item 9) recommends `keep` unless a new model generation loses quality at the current level, and never a lower level to save tokens.
- **Unused tools are denied in `.claude/settings.json` (2026-12-02).** Every tool the harness offers rides in each main-agent call's prompt, and the fires and the audit never use `Artifact` (whose description alone is several thousand tokens), `NotebookEdit` or the connector search tools, so a bare-name `permissions.deny` removes them from every session in this repository (the main agent's first-call prefix was 81,458 tokens on the 2026-12-02 16:11Z fire, the baseline to compare against). `Skill`, `ToolSearch` (which keeps deferred tools such as `PushNotification` reachable) and the routine-management tools stay. An interactive session that wants one of the denied tools back removes its line.
- **Compaction (2026-12-02).** A routine runs to a 1M auto-compact window by default, and every call re-reads the whole context: the 2026-11-29 audit's Opus main agent averaged 419K tokens a call over 422 calls and compacted once, at 784K, after which the same verifier-loop work cost 6 to 12 times less. `.claude/settings.json` therefore sets `modelSettings.claude-opus-5-5.autoCompactWindow: 400000` (the window Anthropic tunes for 1M models: every compacted agent of the 2026-12-05 fire and the 2026-12-06 audit peaked between 297K and 304K, so compaction engages near 300K), which applies to the audit's main agent and to interactive Opus sessions. v4.66 extends the same window to `claude-sonnet-5-5`, the intel fires' main agent and both sub-agent definitions: the 2026-12-04 03:55Z fire's main agent made 75 of its 174 calls at 400 K to 568 K tokens (the whole verifier loop), 36M of its 62M cache reads. Replayed with a compaction at 367 K (call 88) and a 90 K restart, the same calls read 24M fewer tokens, about 2.40 USD before the summary and the re-reads (roughly 0.50 USD). A small fire never compacts (the 2026-12-03 fire peaked at 315 K, the research agents at 340 K and the verifiers at 190 K). The `PreCompact` hook (`.claude/hooks/precompact.sh`) tells the summary what to keep (run id, phase and next step, touched entries, verifier-loop state, undecided fixes), and CLAUDE.md, which is re-injected after a compaction, tells the agent to re-read the governing prompt section before acting. Both sub-agent definitions carry their own re-read rule because they start without CLAUDE.md. Watch a compacted fire's retro and verifier iterations: a fire that loses a decision after a compaction shows it as a repeated finding or a re-applied declined fix, and the gate still catches a skipped confirmation pass. Remove the Sonnet key if that happens. **The keys are exact model ids, so a routine model change needs its own key (v4.152).** The 2026-12-23 fire ran on `claude-sonnet-5-6`, which no key named: its main agent ran to 755 K tokens uncompacted (218 calls, 96.6M cache reads, $15.04, about twice its 12-22 cost) and two research agents passed 400 K. `claude-sonnet-5-6` now has the same 400 K window, and `claude-opus-5-6` has it since v4.155, before the first audit on that model. The cost lines of `python3 tools/retro.py digest` flag any agent that passed 450 K without a compaction and ask whether `modelSettings` names the fire's model, so the next model change shows in the first review after it. The 2026-12-06 audit compacted 22 times (main agent four, every sub-agent but its fix-check once or twice) and lost no decision: no finding repeated across its five verifier iterations, every truth pass answered its whole scope, and the re-sweeps resumed from their progress files.
- **What a fire checks before it publishes.** `publish_run.py push` builds the site beside the gate (about two minutes). A failing build or a build warning stops the push with exit 4 and nothing committed. When the cause lies outside the fire's own files, the fire notes it and re-runs with `--accept-warnings`, so its run record still lands. Before the first verifier pass the fire reads `python3 tools/claim_ledger.py <run-id> --sheet`, which prints every title, headline, summary, action and labelled line over the source words closest to it. The sheet (`work/<run-id>/sheet.md`) is on trial for at least five fires, and the audit judges it. `entry_record.py add`, `apply` and `amend` take a reader-facing record's summary from its section's first sentence, so only an internal record needs one.
- **Measured cost per fire (v4.45).** `publish_run.py close` runs `tools/session_usage.py`, which reads the session transcripts Claude Code keeps in the container (`~/.claude/projects/<cwd>/<session-id>.jsonl` and `<session-id>/subagents/`) and writes `work/<run-id>/usage.json`: per agent the API calls, single-tool share, first-call prefix, peak context, cache reads and writes, output and an estimated cost. The retrospective carries it as `facts.usage`, and `python3 tools/retro.py digest --since <date>` prints one cost line per fire, so the weekly audit reads the trend without an operator report. The cost is an estimate from a price table fitted on 2026-12-02 (`PRICES` in the tool, cache reads are what the bill follows). Attach the account's real report with `retro.py usage <run-id> --file <report>` where the numbers matter, and update `PRICES` when the account's prices change. To measure an interactive session or a fire after the fact, run `python3 tools/session_usage.py <run-id> --since <ISO time>` in that container.
- **Stream timeout.** Entry files are small — one `Write` per entry is safe. Long files (a run record with many findings) use the skeleton-then-`Edit` pattern, and the prompts cap file writes per assistant turn, to dodge stream-idle timeouts.
- **Network proxy staleness.** The routine container's git proxy mirrors github.com on a schedule, not per-pull, so the routine's local view of `origin/main` may be a few minutes stale. The auto-merge workflow runs the same merge logic against the live tip; this is the safety net.

---

## When something goes wrong

| Symptom | First thing to check |
|---|---|
| Routine fired but no commit on the feature branch | Routine container died mid-run. Check the routine's run log in claude.ai. The next fire self-heals: its gap-derived window covers everything the dead run missed. |
| A fire happened but there is no run record under `runs/` | The worst outcome — the prompts write the run record even on zero-entry runs and sub-agent failures. Check the claude.ai run log for a crash before the Phase 6 push; if the branch pushed partially, the auto-merge may still have landed entries without a record — `python3 tools/check_run.py <run-id>` FAILs `run-record` (missing) for that run id (`--all` checks only changelog records' run ids, not an entry's own). |
| `tools/check_run.py` FAILs blocking a commit | See [`prompts/check-run-fixes.md`](../prompts/check-run-fixes.md) — every common FAIL has a fix recipe keyed to the checker's output labels. |
| `dedup` FAIL — a new entry shares CVE ids with an existing entry | The run tried to publish a repeat as a fresh entry. Correct outcome: delete the new file and append the delta to the existing entry as an `updates[]` changelog record with its `## Update — <at>` section (frontmatter brought to the current state), or drop it; a genuinely distinct finding that builds on the older one declares it in `references[]`. `python3 tools/coverage_lookup.py check <run-id> <CVE…>` prints the conflicting entry's full record (the in-window index and the store-wide CVE index). |
| `silent-edit` FAIL — an entry file changed without a changelog record | A published entry was edited (or deleted) by this run without an `updates[]` record carrying this run's id. Every change to a published entry ships as a dated `update` / `correction` / `improvement` record plus its body section, or `internal: true` without one for a metadata-only fix (`docs/pipeline.md` § Entry lifecycle). The only sanctioned deletion is a duplicate folded with `tools/fold_entries.py`. |
| Push succeeded but auto-merge workflow didn't run | GitHub Actions outage or `workflow_run` concurrency conflict. Check **Actions** → **Auto-merge claude/\* branches to main**; manually trigger via `workflow_dispatch` with the branch name. |
| Auto-merge ran but failed loud (`::error::`) | A merge conflict outside the auto-resolved paths (`tools/merge_state.py` `KNOWN_PATHS`: `state/cves_seen.json`, `state/source_health.json`, `state/coverage_backlog.md`, `state/legacy_review.json`, `entities/registry.yaml`, `sources/sources.json`, `work/cleanup/plan.json`, `docs/cleanup/STATUS.md`). Workflow logs name the conflicting file; resolve manually and re-trigger. Entry/run-record paths are per-run unique and never conflict. |
| Auto-merge succeeded but `https://ctipilot.ch/` is stale | `deploy-site.yml` failure. Check **Actions** → **Deploy GitHub Pages site**. Common causes: vendored-library SHA mismatch, taxonomy validation failure, smoke-test failure. The run's Phase 7 reports this as `publish: main-only`. |
| Custom domain stops resolving (`ctipilot.ch` fails) | The `CNAME` file at the repo root may have been removed. Restore it (single line: `ctipilot.ch`) and re-deploy. GitHub Pages → repo Settings → Pages should show the custom domain populated. |
