# Wave 2 common brief

Read `work/platform-review-2026-12-25/common-impl.md` first. Every rule there binds you. Your report goes to `work/platform-review-2026-12-25/wave2/<set>.md` (not `impl/`), your scratch to `scratch/<set>2/`.

The tree is at v4.157 (commit `a0e49dc6`, on main). The review report is `docs/audits/2026-12-25-platform-review.md`. The operator read it and gave new orders. Their substance:

- The intel fires must not depend on the cadence. Daily or several a day are equal. A gap (missed fires) is filled automatically by the next fire.
- A downstream fork for an organization is personalized by profile and settings and keeps up with upstream improvements. Upstream threat intel is never pulled into it. It may use other workflows and another publishing mechanism than GitHub Pages.
- "Threat model" replaces "threat map" as the name. It must be accurate, precise and relevant for the organization, feed the daily fires, take custom threat models, events and actions, take intelligence formats such as requests for information (RFI), be filled by agents when they discover something and by operators by hand, and improve continuously.
- Never scan an organization. Its attack surface comes only from its own configuration. Organization values stay empty in the public example profile.
- Architecture decision records, so future agents know why things were decided and what the goals are.

## Shared files have owners

These files are edited only in phase B by their owners. You do not touch them. You write the exact change you need into a section "Requests" of your report: file, place (heading or function), the text or behaviour, and why.

- Prompts and docs owner (P): `prompts/*.md`, `.claude/agents/*.md`, `.claude/rules/prompt-editing.md`, `docs/pipeline.md`, `docs/architecture.md`, `docs/operating.md`, `docs/routines.md`, `README.md`.
- Core tools owner (K): `tools/check_run.py`, `tools/publish_run.py`, `tools/fire_review.py`, `tools/retro.py`, `tools/findings_close.py`, `tools/entry_record.py`, `tools/claim.py`, `tools/test_prompt_commands.py`, and their tests.
- Site owner (S): everything under `site/` except files your brief gives you.
- Integration: `CLAUDE.md`, `.claude/settings.json`, `prompts/CHANGELOG.md`, the version banners, `.claude/memory/`.

A request for prompt text states the principle in one or two sentences. Tools own the mechanics. Every prompt line is re-read by every fire, so ask for few.

## Report

`wave2/<set>.md`: Design (what you decided and why, alternatives you rejected, in a form a decision record can be cut from), What shipped (files, functions, tests, measured effect), Requests (per owner), Open points (each with your recommendation). Then return at most 25 lines.
