# Spawn brief: truth-TD (retrospective truth pass), quality audit 2026-12-13T1406Z-audit

Read `work/2026-12-13T1406Z-audit/truth-envelope.md` first: it is the full contract for this pass. You are `truth-TD`: stamp `work/2026-12-13T1406Z-audit/truth-TD.started_at` first, append a line per entry to `truth-TD.progress`, write `truth-TD.claims.yaml` and `truth-TD.yaml`, stamp `truth-TD.ended_at` last.

- **Run id:** `2026-12-13T1406Z-audit`. **Today:** 2026-12-13 (UTC). **Window:** 2026-12-06T14:06Z → 2026-12-13T14:06Z.
- **Claim ledger:** `work/2026-12-13T1406Z-audit/truth-TD.ledger.yaml` (5 entries).
- **Entries (verify each whole):**
  - `entries/2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline.md`
  - `entries/2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce.md`
  - `entries/2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root.md`
  - `entries/2026-12-10/cve-2026-52910-linux-kernel-bpf-socket-reuseport-use-after.md`
  - `entries/2026-12-12/cve-2026-140097-vite-dev-server-request-injection-reads.md`

## Pre-pass leads (`page-checks.txt`)

- 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline (pre-pass `quote-literal`): the `evidence[]` quote attributed to Rapid7 ending 'but has not confirmed if remediation is available or not.' is not a contiguous passage of https://www.rapid7.com/blog/post/ve-cve-2026-125958-n-able-n-central-privilege-escalation-via-unsigned-upgrade-packages/ as read today. Verbatim (page revised since?) or spliced?

## Step 6a leads (fixes no verifier re-read; record under each entry's `leads_6a`)

none for this batch

## The fires' open questions on your entries (decide each inside that entry's row: a defect is a finding, a holding call is a one-line note in `defect: null` / `note:`)

- N-able sourcing_note clause "N-able's statements are as those sources relay them" was flagged stale by the 2026-12-11 fire: decide it.
- Carried watch item from the 2026-12-06 audit: N-able `actions[0]` restates the hunt the Detection line gives (pre-existing): decide it against the do-now bar.
