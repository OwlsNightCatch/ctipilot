# Spawn brief: truth-TB (retrospective truth pass), quality audit 2026-12-13T1406Z-audit

Read `work/2026-12-13T1406Z-audit/truth-envelope.md` first: it is the full contract for this pass. You are `truth-TB`: stamp `work/2026-12-13T1406Z-audit/truth-TB.started_at` first, append a line per entry to `truth-TB.progress`, write `truth-TB.claims.yaml` and `truth-TB.yaml`, stamp `truth-TB.ended_at` last.

- **Run id:** `2026-12-13T1406Z-audit`. **Today:** 2026-12-13 (UTC). **Window:** 2026-12-06T14:06Z → 2026-12-13T14:06Z.
- **Claim ledger:** `work/2026-12-13T1406Z-audit/truth-TB.ledger.yaml` (4 entries).
- **Entries (verify each whole):**
  - `entries/2026-10-09/publica-pk-softech-supplier-malware-intrusion-data-outflow.md`
  - `entries/2026-08-15/france-dgfip-tax-authority-credential-intrusion.md`
  - `entries/2026-12-12/czech-interior-ministry-shuts-down-its-network-after.md`
  - `entries/2026-12-10/nestle-investigates-an-incident-claimed-by-emperador.md`

## Pre-pass leads (`page-checks.txt`)

none for this batch

## Step 6a leads (fixes no verifier re-read; record under each entry's `leads_6a`)

none for this batch

## The fires' open questions on your entries (decide each inside that entry's row: a defect is a finding, a holding call is a one-line note in `defect: null` / `note:`)

- DGFiP was lowered from `high` to `notable` on 2026-12-11 (single-victim event older than 30 days): re-judge.
- Nestle: T1657 (Financial Theft) maps only the extortion demand: supported?
- Czech Interior Ministry: the primary is now a trade-press relay (Lupa.cz) of the ministry's press conference because the DIA notice is a 404: is there a first-party ministry or DIA page now (one search), and does every claim hold on the cited relay?
