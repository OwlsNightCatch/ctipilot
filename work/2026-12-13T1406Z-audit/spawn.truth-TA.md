# Spawn brief: truth-TA (retrospective truth pass), quality audit 2026-12-13T1406Z-audit

Read `work/2026-12-13T1406Z-audit/truth-envelope.md` first: it is the full contract for this pass. You are `truth-TA`: stamp `work/2026-12-13T1406Z-audit/truth-TA.started_at` first, append a line per entry to `truth-TA.progress`, write `truth-TA.claims.yaml` and `truth-TA.yaml`, stamp `truth-TA.ended_at` last.

- **Run id:** `2026-12-13T1406Z-audit`. **Today:** 2026-12-13 (UTC). **Window:** 2026-12-06T14:06Z → 2026-12-13T14:06Z.
- **Claim ledger:** `work/2026-12-13T1406Z-audit/truth-TA.ledger.yaml` (6 entries).
- **Entries (verify each whole):**
  - `entries/2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack.md`
  - `entries/2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november.md`
  - `entries/2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap.md`
  - `entries/2026-12-05/infomaniak-web-hosting-unauthorised-download-of-daily.md`
  - `entries/2026-12-12/bedag-informatik-the-canton-of-bern-s-it-provider-reports.md`
  - `entries/2026-12-13/french-treasury-directorate-breached-through-a-recent.md`

## Pre-pass leads (`page-checks.txt`)

none for this batch

## Step 6a leads (fixes no verifier re-read; record under each entry's `leads_6a`)

none for this batch

## The fires' open questions on your entries (decide each inside that entry's row: a defect is a finding, a holding call is a one-line note in `defect: null` / `note:`)

- Infomaniak kept `routine` though its main analysis is about 210 words before the labelled lines (T1530 mapped, so the incident floor does not bind): is `routine` right, and should it be shorter?
- French Treasury entry: T1190 rests on a communiqué saying only that a critical flaw in a Microsoft application was exploited (internet-facing exposure unstated): is T1190 supported? Its Exposure line is only a limit statement: does it say anything a reader can use?
- The RESE case was added as an update on the Booba entry, whose title is the US MDR gap: is it the same finding (same actor/incident) or a distinct one that needed its own entry? Report your reading; the main agent decides.
