# Spawn brief: truth-TC (retrospective truth pass), quality audit 2026-12-20T1406Z-audit

Read `work/2026-12-20T1406Z-audit/truth-envelope.md` first: it is the full contract for this pass. You are `truth-TC`: stamp `work/2026-12-20T1406Z-audit/truth-TC.started_at` first, append a line per entry to `truth-TC.progress`, write `truth-TC.claims.yaml` and `truth-TC.yaml`, stamp `truth-TC.ended_at` last.

- **Run id:** `2026-12-20T1406Z-audit`. **Today:** 2026-12-20 (UTC). **Window:** 2026-12-13T14:06Z → 2026-12-20T14:06Z.
- **Claim ledger:** `work/2026-12-20T1406Z-audit/truth-TC.ledger.yaml` (8 entries).
- **Entries (verify each whole):**
  - `entries/2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack.md`
  - `entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md`
  - `entries/2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol.md`
  - `entries/2026-08-11/gunra-raas-fortios-mfa-backdoor-linux-prng-recoverable.md`
  - `entries/2026-07-10/citrixbleed-2-dragonforce-iab-kill-chain-stac3725.md`
  - `entries/2026-12-10/cve-2026-145717-f5-big-ip-apm-unauthenticated-code-execution.md`
  - `entries/2026-12-10/cve-2026-52910-linux-kernel-bpf-socket-reuseport-use-after.md`
  - `entries/2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives.md`

## Pre-pass leads (`page-checks.txt`)

- NemesIIS: `quote-literal` on the Unit 42 evidence quote 'We observed CVE-2026-142748 exploited by an attacker to deploy ransomware to a vulnerable …' against https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/

## Step 6a leads (fixes no verifier re-read; record under each entry's `leads_6a`)

none for this batch

## The fires' open questions on your entries (decide each inside that entry's row: a defect is a finding, a holding call is a one-line `note:`)

- NemesIIS carries seven `update` records in the window (12-13 to 12-19): check each record is a material new development (not a re-read), that the main analysis reads as today's truth with no accreted duplicate statements, and that `actions[]` was replaced, not accumulated.
- Gunra 1,254/1,100 over its bound at the 12-13 audit (note only).
