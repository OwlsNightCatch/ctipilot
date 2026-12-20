# Spawn brief: truth-TB (retrospective truth pass), quality audit 2026-12-20T1406Z-audit

Read `work/2026-12-20T1406Z-audit/truth-envelope.md` first: it is the full contract for this pass. You are `truth-TB`: stamp `work/2026-12-20T1406Z-audit/truth-TB.started_at` first, append a line per entry to `truth-TB.progress`, write `truth-TB.claims.yaml` and `truth-TB.yaml`, stamp `truth-TB.ended_at` last.

- **Run id:** `2026-12-20T1406Z-audit`. **Today:** 2026-12-20 (UTC). **Window:** 2026-12-13T14:06Z → 2026-12-20T14:06Z.
- **Claim ledger:** `work/2026-12-20T1406Z-audit/truth-TB.ledger.yaml` (16 entries).
- **Entries (verify each whole):**
  - `entries/2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse.md`
  - `entries/2026-09-23/gambit-ai-agent-retail-skimmer-campaign-strix-cairn-hermes.md`
  - `entries/2026-08-31/ai-infrastructure-litellm-ragflow-kestra-intrusions.md`
  - `entries/2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed.md`
  - `entries/2026-12-17/redis-development-systems-compromised-secret-dumping-github.md`
  - `entries/2026-11-26/1password-employee-github-account-backend-compromise.md`
  - `entries/2026-12-07/extendthemes-plugin-vendor-feeds-poisoned-kubio-and-seven.md`
  - `entries/2026-12-15/popup-maker-core-1-17-1-to-1-24-0-notification-feed-served.md`
  - `entries/2026-12-15/ai-hulud-plants-ai-coding-agent-hook-files-in-repositories.md`
  - `entries/2026-12-15/deutz-serdia-updater-supply-chain-delivered-credential.md`
  - `entries/2026-12-15/hostile-harbor-aitm-kit-enrols-own-authenticator-after-sign.md`
  - `entries/2026-12-01/react2keys-react2shell-credential-harvest-cloudsek.md`
  - `entries/2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart.md`
  - `entries/2026-08-12/lazarus-operation-dream-job-cve-2026-68820-afd-fudmodule.md`
  - `entries/2026-07-26/rapid7-exposed-webdav-delivery-lab-cve-2025-33053-clickfix.md`
  - `entries/2026-07-09/unk-masstraction-roundcube-edge-exploitation.md`

## Pre-pass leads (`page-checks.txt`)

none for this batch

## Step 6a leads (fixes no verifier re-read; record under each entry's `leads_6a`)

none for this batch

## The fires' open questions on your entries (decide each inside that entry's row: a defect is a finding, a holding call is a one-line `note:`)

- 1Password (2026-11-26): `event_date` is 2026-11-25 (disclosure) though the technical analysis dates first use of the token 2026-11-17. Which event does the entry date, and does the field follow the canonical rule (the real date of the event the entry is about)?
- Popup Maker (2026-12-15) filed `high`: check against the `high` bar.
- Over their bound at the 12-13 audit: Lazarus 1,220/1,100 and LiteLLM 1,220/1,100 (note only).
