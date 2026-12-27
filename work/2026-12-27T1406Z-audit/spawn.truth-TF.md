# Truth pass truth-TF

Run id: 2026-12-27T1406Z-audit. Today is 2026-12-27 (UTC). Audit window: 2026-12-20T14:06Z to 2026-12-27T14:06Z.
Ledger: `work/2026-12-27T1406Z-audit/truth-TF.ledger.yaml`. Settled claims left out: `work/2026-12-27T1406Z-audit/truth-TF.settled.yaml`.

## Entries

- entries/2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack.md
- entries/2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce.md
- entries/2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws.md
- entries/2026-11-20/php-8-5-13-release-fpm-request-smuggling-session-flaws.md
- entries/2026-11-26/1password-employee-github-account-backend-compromise.md
- entries/2026-12-15/operation-dystopia-akira-takedown-arrest-in-romania.md
- entries/2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure.md
- entries/2026-12-18/cve-2026-86934-claris-filemaker-server-web-publishing-engine.md
- entries/2026-12-22/cve-2026-149358-carel-boss-hvac-r-supervisors-predictable.md
- entries/2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated.md
- entries/2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw.md
- entries/2026-12-24/cve-2026-125351-ibm-verify-identity-access-unauthenticated.md
- entries/2026-12-24/cve-2026-159194-forgejo-actions-pull-request-target-runs.md
- entries/2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing.md
- entries/2026-12-25/seppmail-gina-self-registration-flaw-exploited-disable-gina.md
- entries/2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication.md

## Your contract

You are a retrospective truth pass, tag `truth-TF`. Assume nothing, fetch ground truth. You have no scope file: your scope is every claim in `work/2026-12-27T1406Z-audit/truth-TF.ledger.yaml`, grouped under a `# entry:` line per entry.

- **Stamps.** `truth-TF.started_at` first and `truth-TF.ended_at` last (`date -u +"%Y-%m-%dT%H:%M:%SZ" | tee …`) in place of the `verify.<tag>.*` stamps, progress in `truth-TF.progress`.
- **Reading.** Walk the ledger page by page: its closing `pages:` block names each cited page once, with the claims that rest on it, the cached body and the read mode. One grep call per page answers all its claims. Read a `fetch: fresh` page again with `--fresh`, and a page whole only where the grep leaves a claim open.
- **Checks.** Every claim of the ledger with your checks 1 to 11 and the IOC rule of check 18. A claim an entry carries that the ledger does not list was settled by earlier passes: do not read it. Read the claims marked `why: unread-fix` first and report each as a `leads_6a` row. On its `rating` claim also the priority bar of check 13 and the Admiralty rating against the sourcing present (F17).
- **Output.** `truth-TF.claims.yaml`: one verdict row per ledger claim, in the row shape of your § Return format. `truth-TF.yaml`: a top-level `entries:` list with one row per listed entry, clean ones included, `{entry, verdict: clean|imprecision|factual-error, defect, ground_truth, ground_truth_url, passage}`, where `passage` is the verbatim ground-truth text the main agent re-reads before it acts. An entry with step 6a leads also carries `leads_6a:` rows `{finding, outcome: held|failed|new-defect, passage}`, one per lead.
- **Close.** No `verify_close.py`. Your last call runs `python3 tools/claim_ledger.py 2026-12-27T1406Z-audit --truth-coverage TF` and stamps `ended_at` only once it lists no claim without a row.

## What you check per entry

- every `cves[]` id and CVSS against the **per-CVE authority** (vendor PSIRT / per-CVE advisory / discloser's per-vulnerability page). A roundup, even the same publisher's, is never sufficient (Phase 2 item 4 of the intel run, applied retroactively).
- KEV/exploitation claims, version boundaries, affected/patched products, victim statements, attribution claims, and every `evidence[]` quote verbatim against its cited URL;
- every `techniques[]` id **active in the pinned `attack/enterprise-attack.json`**: mechanical ground truth, never memory;
- `classification` consistency with the sourcing actually present, `closed_sources` tracing to a readable drop file, no IOCs, and frontmatter⇔body agreement. On an updated entry this includes the changelog: each `## <Type> — <at>` section's claims against their cited sources, the record's `summary` against its section, and the main analysis against the current frontmatter (an `update` that moved `cves[].status` to exploited while the analysis still says "no exploitation observed" is a self-contradiction, and a `correction` whose fixed statement is still wrong is a factual error).

## Leads

Report each step 6a lead as a `leads_6a` row. Decide each step 5b lead: a real non-verbatim quote or a mis-bound CVE is a defect, a page edited since publication is an imprecision with the page's present wording as `passage`. Answer each open question in the entry's `defect` field, or as a `note` on a clean row.

- `2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack`
  - step 6a, claim no pass has read (2026-12-20T1406Z-audit): section 2026-11-29T14:50:05Z [f808f1cc94]: No Danfoss advisory confirms a firmware that closes the flaws, so taking the management interface off the internet remains the protection.
  - step 5b, page check `citation-cve`: the citation that covers 'ports exploitation in the wild or says whether CVE-2026-129713 is one of the six flaws Midnight Blue reported.' is https://www.bsi.bund.de/SharedDocs/Cybersicherheitswarnungen/DE/2026/2026-306525-1032.pdf?__blob=publicationFile&v=2, which does not mention CVE-2026-129713. Another source does, cite that page: https://www.midnightblue.nl/blog/multiple-rce-danfoss-aksm800a
  - open question: the CCB persistence hedge on the takeaway was declined without a re-check. Check it.
- `2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws`
  - step 6a, fix after the last pass of 2026-12-20T1406Z-audit: F4: No update section of the entry now says the fix is 'still ongoing'. This fire rewrote the 2026-12-13 Update section in place (diff @@ -472 +476): the base text read 'while DSM Enterprise 1.0 is still listed as ongoing (… | applied: nginx: 2026-12-13 section restored to "while DSM Enterprise 1.0 is still listed as ongoing", so the 2026-12-20 correction supersedes a statement the entry carr…
  - step 6a, fix after the last pass of 2026-12-20T1406Z-audit: F4: Record summary of the 2026-12-20 correction repeats the same claim about the 2026-12-13 update. The 2026-12-13 section as it now stands lists DSM Enterprise 1.0 as fixed (Synology SA-26:20 revision 7, 2026-12-11), so th… | applied: nginx: record summary holds once the 2026-12-13 section is restored (same fix as 8)
  - step 6a, claim no pass has read (2026-12-20T1406Z-audit): section 2026-12-20T15:44:06Z [204d398438]: Synology's SA-26:20 has listed DSM Enterprise 1.0 as fixed in 1.0.1-101205-1 or 1.0.1-101795-1 or above since its revision of 2026-12-11, two days before an ea…
- `2026-11-20/php-8-5-13-release-fpm-request-smuggling-session-flaws`
  - step 6a, claim no pass has read (2026-12-20T1406Z-audit): section 2026-12-20T16:02:22Z [8fa73a8a02]: The watchTowr FAQ on CVE-2026-115560, cited for the flaw's October background and for a statement that no exploitation was reported as of 2026-11-20, is no lon…
- `2026-12-15/operation-dystopia-akira-takedown-arrest-in-romania`
  - step 6a, fix after the last pass of 2026-12-20T1406Z-audit: F11: The reader-facing improvement section and record still consist only of a 12-versus-13 participant count (Europol's prose names 12 countries and its Countries list adds Singapore), which changes nothing a defender does (… | applied: Declined: Dystopia: advisory; a published reader-facing record cannot be made internal, the count stands as Europol's own release states it
  - open question: the 12-versus-13 participant count. Settle which count each authority prints.
- `2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure`
  - step 6a, fix after the last pass of 2026-12-20T1406Z-audit: F11: The record summary must state what the section states, no more and no less. The Correction section of 2026-12-20T15:50:14Z only restates SA-2026-035 ("if the form also contains an upload field, an attacker can delete fi… | applied: TYPO3: storage check after updating added to the 2026-12-20 correction section with the SA-2026-035 citation
  - step 6a, claim no pass has read (2026-12-20T1406Z-audit): section 2026-12-20T15:50:14Z [f6aa61d9c2]: Where a form has an upload field, check the file storage against a backup for deleted files and folders after updating (
- `2026-12-18/cve-2026-86934-claris-filemaker-server-web-publishing-engine`
  - step 6a, fix after the last pass of 2026-12-20T1406Z-audit: F11: The record summary names the superseded date 2026-11-23, while the 2026-12-20 section says only that ENISA 'no longer carries its earlier exploited-since date'. Name the superseded date in the section (a past-tense corr… | applied: FileMaker: section names the superseded exploited-since date of 2026-11-23
  - step 6a, fix after the last pass of 2026-12-20T1406Z-audit: F8: (low confidence) ENISA's GHSA alias record for EUVD-2026-85431 lists the CSIRT Italia bulletin BL01/261123 (2026-11-23) among its references; the ACN copy (https://www.acn.gov.it/portale/w/impiego-di-agenti-di-ia-in-cam… | applied: Declined: FileMaker: weak evidence (ACN lists the CVE with exploitation "-"); the no-stable-date conclusion stands
  - step 6a, claim no pass has read (2026-12-20T1406Z-audit): section 2026-12-20T15:50:14Z [16f55695bc]: ENISA's record now marks the flaw exploited since 2026-12-16, the day CISA listed it, and no longer carries its earlier exploited-since date of 2026-11-23, so…
- `2026-12-22/cve-2026-149358-carel-boss-hvac-r-supervisors-predictable`
  - open question: priority: `high` on one national-CERT alert. CVE record and EUVD were unreachable then, read them now.
- `2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated`
  - step 6a, claim no pass has read (2026-12-24T0355Z-intel): body [bea36909f9]: **Detection:** FIDO2 authenticator-registration events in the access manager's logs that no user initiated, especially from outside the addresses that account…
  - open question: the vendor page prints no date, the source is dated with ENISA's record date. Check it.
- `2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw`
  - step 6a, claim no pass has read (2026-12-23T0355Z-intel): body [3cc9475221]: PAM accounts enabled in a product and left passwordless accepted any password, also on Backup Server, Mail Gateway and Datacenter Manager, and on Backup Server…
  - step 6a, claim no pass has read (2026-12-23T0355Z-intel): body [2be5167910]: None of Proxmox's advisories of 21 and 22 December reports exploitation.
  - open question: priority: `high`, nothing exploited, no prerequisite stated for the PAM ticket flaw. Judge it.
- `2026-12-24/cve-2026-125351-ibm-verify-identity-access-unauthenticated`
  - open question: priority raised to `high` on 12-26. Judge it.
- `2026-12-24/cve-2026-159194-forgejo-actions-pull-request-target-runs`
  - step 6a, claim no pass has read (2026-12-24T0355Z-intel): body [d268adfe08]: **Defender takeaway:** upgrade to the fixed release now.
- `2026-12-25/seppmail-gina-self-registration-flaw-exploited-disable-gina`
  - open question: `critical` on the vendor's account alone. Read the vendor page's current release state fresh.
- `2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication`
  - open question: priority: `high`, attempts are honeypot-only. The Previdian page changed today, read it fresh.

## House rules

- Scratch files go only under `work/2026-12-27T1406Z-audit/` with your own tag `truth-TF` in the name.
- Seven other passes and three research agents run beside you. Write only your own files.
- Never edit an entry, state or a run record. You report, the main agent applies.
- `passage` is verbatim page text, so the main agent can find it with a literal search in the cached body.
- Mark a doubtful finding `(low confidence)` in `defect`.
