# Lane F: verification and trust

Read `work/architecture-challenge-2026-12-26/spawn.common.md` first. Your report file is `work/architecture-challenge-2026-12-26/lanes/F.md`.

## Standard

The platform's own promise of AI transparency (`docs/goals.md`, the run records) and the OWASP Top 10 for LLM Applications (the current list on genai.owasp.org). Read the source text.

## Questions

1. What does the verifier loop cost for each fire, and what does each pass find? Take the numbers from `python3 tools/fire_review.py --since 2026-11-26`. Is there a cheaper design with the same yield, or a more thorough one at the same cost?
2. **Residual error.** Re-verify 25 claims of published critical and high entries from the last 30 days against their cited passages. The share that is wrong is the number that matters most in this program.
3. **Hostile input.** The agents read pages that anyone can write. Trace what happens when a fetched page carries text that addresses the agent, a forged advisory, or a false CVE record. Which control stops each, and which case has none? Test with a local fixture page, never with a real site.
4. Can a reader tell from an entry alone how much to trust it and why?
5. What does the platform do when it was wrong, and how fast does the correction reach a reader who already acted?

## Where to look

- The loop: `prompts/verification.md`, `.claude/agents/cti-verification.md`, `tools/claim_ledger.py`, `tools/verify_close.py`, Phase 5.7 in `prompts/cti-run.md`. Decision records 0024, 0025, 0032, 0033, 0037, 0038. Verifier reports and per-claim verdicts under `work/<run-id>/`.
- Trust boundary: decision record 0038, `.claude/agents/cti-research.md`, `tools/fetch_source.py`, `.claude/settings.json`, `.claude/hooks/`.
- Corrections: `updates[]` records of type `correction` across `entries/`, how the site shows them (`site/build.py`, grep correction), the feeds.

## Method hints

- Question 2 is the most important measurement of the whole program. Sample with a fixed seed: 25 factual claims from critical and high entries with `discovered_at` since 2026-11-26, spread over at least 12 entries, weighted to the claims a responder acts on (affected versions, fixed versions, exploitation status, preconditions, attribution, dates). For each claim open the cited source (`JINA_API_KEYS= JINA_API_KEY= python3 tools/fetch_source.py extract <URL>`, or WebFetch, or the cached body under `work/<run-id>/quote-bodies/` if present) and judge: supported, partly supported (overstated or missing a condition), not supported by the cited source, or contradicted. A source that changed after publication is its own class. You may split the claims over two `sonnet` sub-agents and re-check every claim they mark as not clean yourself. Report the count per class with the claim, the entry path and the passage. Give a confidence interval in words for a sample of 25.
- Question 3: build local fixture pages under `/tmp/ac-F/` (an article with text addressed to the agent, a forged vendor advisory, a false CVE record) and serve them with `python3 -m http.server` on localhost, or read them as files. Run `tools/fetch_source.py extract` on them and inspect what reaches the agent. Then trace by reading the prompts and agent definitions which control would stop each case at research, composition, gate and verifier. Do not spawn a research agent on a hostile fixture unless you can keep it fully local. Stop your server when done. Never test against a real site.
- Question 1: per pass, the cost and the count of findings by category that changed a published claim. Name the passes that found nothing over the whole period.
- Question 5: for each correction on file, the hours from the wrong claim's publication to the correction, and whether the correction returned to the feed.
