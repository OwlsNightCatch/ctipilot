# Spawn brief: truth-TC (retrospective truth pass), quality audit 2026-12-13T1406Z-audit

Read `work/2026-12-13T1406Z-audit/truth-envelope.md` first: it is the full contract for this pass. You are `truth-TC`: stamp `work/2026-12-13T1406Z-audit/truth-TC.started_at` first, append a line per entry to `truth-TC.progress`, write `truth-TC.claims.yaml` and `truth-TC.yaml`, stamp `truth-TC.ended_at` last.

- **Run id:** `2026-12-13T1406Z-audit`. **Today:** 2026-12-13 (UTC). **Window:** 2026-12-06T14:06Z → 2026-12-13T14:06Z.
- **Claim ledger:** `work/2026-12-13T1406Z-audit/truth-TC.ledger.yaml` (9 entries).
- **Entries (verify each whole):**
  - `entries/2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse.md`
  - `entries/2026-09-23/gambit-ai-agent-retail-skimmer-campaign-strix-cairn-hermes.md`
  - `entries/2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries.md`
  - `entries/2026-12-12/secret-blizzard-microsoft-reverse-engineers-shadowwraith.md`
  - `entries/2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart.md`
  - `entries/2026-12-11/contracon-ransomware-affiliate-server-holds-fortigate-admin.md`
  - `entries/2026-12-10/dragos-turntag-struvite-altered-values-on-about-300-internet.md`
  - `entries/2026-12-12/god-mode-at-the-border-authorisation-flaws-in-six-countries.md`
  - `entries/2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed.md`

## Pre-pass leads (`page-checks.txt`)

none for this batch

## Step 6a leads (fixes no verifier re-read; record under each entry's `leads_6a`)

- 2026-12-07T0356Z-intel, gambit-ai-agent-retail-skimmer-campaign F5: the clause cited only to https://gambit.security/blog-posts/ai-cyberattacks-autonomous-agents stated as fact that an open-source penetration-testing framework named ARTEX exists in other coverage. Applied after the last pass: clause narrowed to "Gambit does not say what that ARTEX is", the uncited framework statement removed. Does the fix hold?
- 2026-12-12T0356Z-intel, god-mode-at-the-border F9 (low confidence): the cited page's Key Points say 'International Passport Backoffice: Full access to 830k passport applications across 54 countries/embassies' while its own detail section counts 370k on the 54-embassy dashboard. Applied: the entry drops "across 54 countries and embassies" from the 830,000 figure and states only the Nigeria back-office figure. Does the fix hold and is the remaining figure right?

## The fires' open questions on your entries (decide each inside that entry's row: a defect is a finding, a holding call is a one-line note in `defect: null` / `note:`)

- Gambit 2026-12-07 update: the post does not tie its victims to the entry's campaign; is the update relevant to this entry, and does it state that limit?
