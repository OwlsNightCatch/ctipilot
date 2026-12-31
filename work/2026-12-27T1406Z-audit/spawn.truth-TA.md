# Truth pass truth-TA

Run id: 2026-12-27T1406Z-audit. Today is 2026-12-27 (UTC). Audit window: 2026-12-20T14:06Z to 2026-12-27T14:06Z.
Ledger: `work/2026-12-27T1406Z-audit/truth-TA.ledger.yaml`. Settled claims left out: `work/2026-12-27T1406Z-audit/truth-TA.settled.yaml`.

## Entries

- entries/2026-07-10/citrixbleed-2-dragonforce-iab-kill-chain-stac3725.md
- entries/2026-07-26/rapid7-exposed-webdav-delivery-lab-cve-2025-33053-clickfix.md
- entries/2026-08-12/lazarus-operation-dream-job-cve-2026-68820-afd-fudmodule.md
- entries/2026-10-09/publica-pk-softech-supplier-malware-intrusion-data-outflow.md
- entries/2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce.md
- entries/2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical.md
- entries/2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting.md
- entries/2026-12-17/axpo-switzerland-s-largest-electricity-producer-confirms.md
- entries/2026-12-17/lausanne-public-transport-operator-tl-confirms-a-cyberattack.md
- entries/2026-12-20/abacus-research-ag-erp-supplier-to-swiss-municipalities.md
- entries/2026-12-23/vaudoise-personal-data-taken-through-a-connected-application.md
- entries/2026-12-25/cve-2026-126983-windows-smb-signing-nonce-reuse-with-no.md
- entries/2026-12-25/dbmilch-swiss-milk-database-intrusion-tsm-solutions.md
- entries/2026-12-25/eclipse-temurin-adoptium-build-project-compromise-exposed.md
- entries/2026-12-25/oberentfelden-utility-customer-data-copied-at-software.md
- entries/2026-12-25/railaway-web-shop-data-theft-at-sbb-subsidiary-partner.md
- entries/2026-12-26/cve-2026-108172-docusnap-server-unauthenticated-command.md
- entries/2026-12-26/cve-2026-160086-and-cve-2026-160087-authentik-authentication.md
- entries/2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be.md
- entries/2026-12-27/freshworks-intruder-reached-freshdesk-production-databases.md
- entries/2026-12-27/konfipay-cisbox-payment-platform-intrusion-unauthorised.md

## Your contract

You are a retrospective truth pass, tag `truth-TA`. Assume nothing, fetch ground truth. You have no scope file: your scope is every claim in `work/2026-12-27T1406Z-audit/truth-TA.ledger.yaml`, grouped under a `# entry:` line per entry.

- **Stamps.** `truth-TA.started_at` first and `truth-TA.ended_at` last (`date -u +"%Y-%m-%dT%H:%M:%SZ" | tee …`) in place of the `verify.<tag>.*` stamps, progress in `truth-TA.progress`.
- **Reading.** Walk the ledger page by page: its closing `pages:` block names each cited page once, with the claims that rest on it, the cached body and the read mode. One grep call per page answers all its claims. Read a `fetch: fresh` page again with `--fresh`, and a page whole only where the grep leaves a claim open.
- **Checks.** Every claim of the ledger with your checks 1 to 11 and the IOC rule of check 18. A claim an entry carries that the ledger does not list was settled by earlier passes: do not read it. Read the claims marked `why: unread-fix` first and report each as a `leads_6a` row. On its `rating` claim also the priority bar of check 13 and the Admiralty rating against the sourcing present (F17).
- **Output.** `truth-TA.claims.yaml`: one verdict row per ledger claim, in the row shape of your § Return format. `truth-TA.yaml`: a top-level `entries:` list with one row per listed entry, clean ones included, `{entry, verdict: clean|imprecision|factual-error, defect, ground_truth, ground_truth_url, passage}`, where `passage` is the verbatim ground-truth text the main agent re-reads before it acts. An entry with step 6a leads also carries `leads_6a:` rows `{finding, outcome: held|failed|new-defect, passage}`, one per lead.
- **Close.** No `verify_close.py`. Your last call runs `python3 tools/claim_ledger.py 2026-12-27T1406Z-audit --truth-coverage TA` and stamps `ended_at` only once it lists no claim without a row.

## What you check per entry

- every `cves[]` id and CVSS against the **per-CVE authority** (vendor PSIRT / per-CVE advisory / discloser's per-vulnerability page). A roundup, even the same publisher's, is never sufficient (Phase 2 item 4 of the intel run, applied retroactively).
- KEV/exploitation claims, version boundaries, affected/patched products, victim statements, attribution claims, and every `evidence[]` quote verbatim against its cited URL;
- every `techniques[]` id **active in the pinned `attack/enterprise-attack.json`**: mechanical ground truth, never memory;
- `classification` consistency with the sourcing actually present, `closed_sources` tracing to a readable drop file, no IOCs, and frontmatter⇔body agreement. On an updated entry this includes the changelog: each `## <Type> — <at>` section's claims against their cited sources, the record's `summary` against its section, and the main analysis against the current frontmatter (an `update` that moved `cves[].status` to exploited while the analysis still says "no exploitation observed" is a self-contradiction, and a `correction` whose fixed statement is still wrong is a factual error).

## Leads

Report each step 6a lead as a `leads_6a` row. Decide each step 5b lead: a real non-verbatim quote or a mis-bound CVE is a defect, a page edited since publication is an imprecision with the page's present wording as `passage`. Answer each open question in the entry's `defect` field, or as a `note` on a clean row.

- `2026-07-26/rapid7-exposed-webdav-delivery-lab-cve-2025-33053-clickfix`
  - step 6a, fix after the last pass of 2026-12-20T1406Z-audit: F11: Rapid7's own ATT&CK table lists T1036.002 and T1036.007 (right-to-left override and double-extension masquerading), which the body describes as the 236 filename-spoofing tests; the list omits them. Advisory only. | applied: Declined: Rapid7 techniques: advisory; T1036.002/.007 carried to the next truth pass
  - open question: techniques[]: Rapid7's table lists T1036.002 and T1036.007, which the entry omits. Settle it.
- `2026-08-12/lazarus-operation-dream-job-cve-2026-68820-afd-fudmodule`
  - step 6a, fix after the last pass of 2026-12-20T1406Z-audit: F3: (low confidence) (pre-existing) The headline says 'confirmed compromises in France and Germany'. Check Point's words are 'successful targeting observed in Western Europe, including France and Germany' (https://research.… | applied: Declined: Lazarus headline: pre-existing and low confidence; carried to the next truth pass in the report
  - open question: headline: 'confirmed compromises in France and Germany' against Check Point's 'successful targeting observed'. Settle it.
- `2026-10-09/publica-pk-softech-supplier-malware-intrusion-data-outflow`
  - step 6a, claim no pass has read (2026-12-20T1406Z-audit): body [cdb25636c2]: no source names an access vector.
  - step 6a, claim no pass has read (2026-12-20T1406Z-audit): section 2026-10-10T03:48:33Z [1a479ef3c9]: The supplier's customer base is now partly public and includes cantonal-level institutions.
  - step 6a, claim no pass has read (2026-12-20T1406Z-audit): section 2026-12-13T15:12:36Z [143c684dcf]: The Bernische Pensionskasse wrote on 2026-12-10 that it continues to assume its insured persons' data is not affected but cannot exclude it while the federal i…
- `2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce`
  - step 6a, fix after the last pass of 2026-12-20T1406Z-audit: F3: (low confidence) After naming VMSA-2026-0012, 'the advisory's' reads as VMSA-2026-0012, but CVE-2026-123910 and CVE-2026-123911 belong to VMSA-2026-0011 (Broadcom 39626: 'A malicious actor with network access to ESX may… | applied: VMSA: "VMSA-2026-0011's ESX I/O filter flaws"
  - step 6a, fix after the last pass of 2026-12-20T1406Z-audit: F11: 'now' carries no date; the README prints 'VMSA-2026-0012 was released on December 17, 2026, with updates for vCenter' and the changelog update of 2026-12-17. Name 2026-12-17 in place of 'now'. | applied: VMSA: README "since 2026-12-17 points vCenter customers to VMSA-2026-0012"
  - step 6a, claim no pass has read (2026-12-20T1406Z-audit): summary [74a4e33706]: CISA added vCenter CVE-2026-123903, the second Directory Service authentication bypass after CVE-2026-123890 (CVSS 3.1 9.8), to its KEV catalogue on 2026-12-15…
  - step 6a, claim no pass has read (2026-12-20T1406Z-audit): body [a787cdf4ca]: Broadcom's README for this advisory since 2026-12-17 points vCenter customers to VMSA-2026-0012, whose fixed vCenter versions also contain these fixes (
  - step 6a, claim no pass has read (2026-12-20T1406Z-audit): body [94892f71c8]: **Defender takeaway:** treat it as an emergency: move ESX to the builds above and vCenter to VMSA-2026-0012's 9.1.2.0100, 9.0.2.0400 or 8.0 U3n, and keep manag…
- `2026-12-20/abacus-research-ag-erp-supplier-to-swiss-municipalities`
  - step 6a, claim no pass has read (2026-12-20T1406Z-audit): body [9795a53d99]: The notices name no access vector and no actor.
  - step 5b, page check `quote-literal`: evidence quote attributed to Abacus Research AG (incident notices of 2026-12-09 to 2026-12-14) is not a contiguous passage of https://www.abacus.ch/cyberangriff (the page(s) it binds to): 'Der Angriff war begleitet von einem Ransomware-Angriff.'… Shorten it to the fragment the page carries, split it into two records, or drop the quotation. Saved bodies: work/2026-12-27T1406Z-audit/quote-bodies/
  - step 5b, page check `quote-literal`: evidence quote attributed to Abacus Research AG (incident notices of 2026-12-09 to 2026-12-14) is not a contiguous passage of https://www.abacus.ch/cyberangriff (the page(s) it binds to): 'Es sind jedoch Kontaktinformationen von Mitarbeitenden der Abacus und ihrer Vertriebspartn'… Shorten it to the fragment the page carries, split it into two records, or drop the quotation. Saved bodies: work/2026-12-27T1406Z-audit/quote-bodies/
- `2026-12-25/cve-2026-126983-windows-smb-signing-nonce-reuse-with-no`
  - open question: priority: `high`, not critical: one CERT reports exploitation, Microsoft marks it not exploited. Read both fresh.
- `2026-12-25/eclipse-temurin-adoptium-build-project-compromise-exposed`
  - open question: priority: `high` is a judgement call. Judge it.
- `2026-12-26/cve-2026-108172-docusnap-server-unauthenticated-command`
  - open question: priority: kept `notable` despite unauthenticated code execution and a public proof of concept. Judge it.
- `2026-12-26/cve-2026-160086-and-cve-2026-160087-authentik-authentication`
  - open question: priority: kept `notable` although the takeover affects every deployment. Judge it.
- `2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be`
  - open question: 'two days after' rests on epoch timestamps of the status API (https://status.zerotier.com/api/posts/PEAUZTB). Decode and check.

## House rules

- Scratch files go only under `work/2026-12-27T1406Z-audit/` with your own tag `truth-TA` in the name.
- Seven other passes and three research agents run beside you. Write only your own files.
- Never edit an entry, state or a run record. You report, the main agent applies.
- `passage` is verbatim page text, so the main agent can find it with a literal search in the cached body.
- Mark a doubtful finding `(low confidence)` in `defect`.
