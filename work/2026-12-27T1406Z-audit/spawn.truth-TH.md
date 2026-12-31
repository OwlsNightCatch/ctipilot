# Truth pass truth-TH

Run id: 2026-12-27T1406Z-audit. Today is 2026-12-27 (UTC). Audit window: 2026-12-20T14:06Z to 2026-12-27T14:06Z.
Ledger: `work/2026-12-27T1406Z-audit/truth-TH.ledger.yaml`. Settled claims left out: `work/2026-12-27T1406Z-audit/truth-TH.settled.yaml`.

These entries are older than the window: no audit has read them claim by claim. Few cited pages are cached yet, so read each with `fetch_source.py --run` once and answer all its claims from the cached body. A statement that was true when written and that a later dated section supersedes is a defect only where the title, summary, main analysis or actions still assert it today.

## Entries

- entries/2026-09-23/cve-2026-94127-f5-big-ip-apm-oauth-heap-overflow-rce.md
- entries/2026-07-10/cve-2026-48939-icagenda-joomla-unauth-file-upload-rce-kev.md
- entries/2026-08-24/bacs-halbjahresbericht-2026-1-poland-sabotage-dream-job.md
- entries/2026-07-10/m365-conditional-access-gaps-railway-lshiy-campaigns.md
- entries/2026-07-03/cve-2026-57517-control-web-panel-pre-auth-sqli-to-rce.md
- entries/2026-07-09/cve-2026-53359-januscape-kvm-x86-guest-to-host-vm-escape.md
- entries/2026-08-22/cve-2026-19586-tp-link-omada-openvpn-preauth-injection.md
- entries/2026-08-28/johnson-controls-ccure9000-victor-unauth-rce.md
- entries/2026-08-28/ubiquiti-unifi-bulletin-067-22-cves-three-cvss10.md
- entries/2026-08-10/retelit-qilin-italian-telco-cloud-operator-public-sector.md
- entries/2026-08-01/captivecrunch-storm-2945-hospitality-captive-portal-rat.md
- entries/2026-08-08/dprk-contagious-interview-blast-radius-flemish-government.md
- entries/2026-09-10/cve-2025-25249-fortinet-fortios-capwap-pivotc2-rat.md
- entries/2026-09-13/gtg-20006-anthropic-russia-ai-orchestrated-espionage.md

## Your contract

You are a retrospective truth pass, tag `truth-TH`. Assume nothing, fetch ground truth. You have no scope file: your scope is every claim in `work/2026-12-27T1406Z-audit/truth-TH.ledger.yaml`, grouped under a `# entry:` line per entry.

- **Stamps.** `truth-TH.started_at` first and `truth-TH.ended_at` last (`date -u +"%Y-%m-%dT%H:%M:%SZ" | tee …`) in place of the `verify.<tag>.*` stamps, progress in `truth-TH.progress`.
- **Reading.** Walk the ledger page by page: its closing `pages:` block names each cited page once, with the claims that rest on it, the cached body and the read mode. One grep call per page answers all its claims. Read a `fetch: fresh` page again with `--fresh`, and a page whole only where the grep leaves a claim open.
- **Checks.** Every claim of the ledger with your checks 1 to 11 and the IOC rule of check 18. A claim an entry carries that the ledger does not list was settled by earlier passes: do not read it. Read the claims marked `why: unread-fix` first and report each as a `leads_6a` row. On its `rating` claim also the priority bar of check 13 and the Admiralty rating against the sourcing present (F17).
- **Output.** `truth-TH.claims.yaml`: one verdict row per ledger claim, in the row shape of your § Return format. `truth-TH.yaml`: a top-level `entries:` list with one row per listed entry, clean ones included, `{entry, verdict: clean|imprecision|factual-error, defect, ground_truth, ground_truth_url, passage}`, where `passage` is the verbatim ground-truth text the main agent re-reads before it acts. An entry with step 6a leads also carries `leads_6a:` rows `{finding, outcome: held|failed|new-defect, passage}`, one per lead.
- **Close.** No `verify_close.py`. Your last call runs `python3 tools/claim_ledger.py 2026-12-27T1406Z-audit --truth-coverage TH` and stamps `ended_at` only once it lists no claim without a row.

## What you check per entry

- every `cves[]` id and CVSS against the **per-CVE authority** (vendor PSIRT / per-CVE advisory / discloser's per-vulnerability page). A roundup, even the same publisher's, is never sufficient (Phase 2 item 4 of the intel run, applied retroactively).
- KEV/exploitation claims, version boundaries, affected/patched products, victim statements, attribution claims, and every `evidence[]` quote verbatim against its cited URL;
- every `techniques[]` id **active in the pinned `attack/enterprise-attack.json`**: mechanical ground truth, never memory;
- `classification` consistency with the sourcing actually present, `closed_sources` tracing to a readable drop file, no IOCs, and frontmatter⇔body agreement. On an updated entry this includes the changelog: each `## <Type> — <at>` section's claims against their cited sources, the record's `summary` against its section, and the main analysis against the current frontmatter (an `update` that moved `cves[].status` to exploited while the analysis still says "no exploitation observed" is a self-contradiction, and a `correction` whose fixed statement is still wrong is a factual error).

## Leads

None.

## House rules

- Scratch files go only under `work/2026-12-27T1406Z-audit/` with your own tag `truth-TH` in the name.
- Seven other passes and three research agents run beside you. Write only your own files.
- Never edit an entry, state or a run record. You report, the main agent applies.
- `passage` is verbatim page text, so the main agent can find it with a literal search in the cached body.
- Mark a doubtful finding `(low confidence)` in `defect`.
