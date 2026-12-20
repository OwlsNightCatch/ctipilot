**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-20T17:14:33Z · ended_at=2026-12-20T17:23:06Z · duration_seconds=513

## Verification report: 2026-12-20T1406Z-audit (iter2.s2, role post-fix)

### Deltas

- 30 n-able title: confirmed fixed, 'N-able says 2026.4.2 completes the fixes' matches the release notes' 'completing the remediation of all reported issues'; a low-confidence juxtaposition note with CVE-2026-90436 remains (F9).
- 31 n-able summary and record: confirmed fixed, 'the issues reported in the November 9 disclosures' is N-able's wording on both pages.
- 32/33/34 n-able CVE-2026-129276/-129277/-129278: confirmed fixed (CNA parentheticals gone, wording on Huntress/Tenable); the same defect class survives in CVE-2026-129280, -129283, -129284, -129286 and -129287 (uncited CNA-derived detail, F5).
- 39 dirty-wrap: confirmed fixed, 'undated update ... modified on 2026-12-19' matches dateModified 2026-12-19T06:07:18Z and the update block; a separate 'since released' misdating of Debian 13 in the body is a new F3.
- 45 n-able record-keeping sentence: confirmed dropped from the record summary.
- 58 artex: confirmed fixed, the section carries Okta's 'almost certainly conducted using pentest2browser' assessment; the record summary's 'which' can read as the compromise (low-confidence F3).
- 95/96 adobe: confirmed fixed, title, headline, summary and sourcing note carry the CISA KEV listing (dateAdded 2026-09-24 confirmed by the cisa-kev tool), record summary neutral; the new section sentence on Sansec has no link (F5).
- 97 balbooa double-extension: confirmed fixed, mySites.guru cited and says 'defeats the classic double-extension trick'.
- 98 balbooa sectors: confirmed fixed, sectors [technology], record summary neutral.

### F3 Citation does not support the claim

#1 · 2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives · claim 11f5a81dbd · "Debian has since released fixed kernels for Debian 12 and 13, 6.1.195-1 and 6.12.122-1; when The Hacker News first reported, Red Hat had listed no fixed packages"
  The Hacker News (https://thehackernews.com/2026/12/new-linux-dirty-wrap-exploit-lets.html) says in its original text that 'The Debian tracker shows the fix in the unstable branch and in a trixie security update, while its bookworm packages are still marked vulnerable as of publication', and in its update that 'Debian has released both, including the Debian 12 kernel that was still pending when this article was published'. Only the Debian 12 kernel was released after the first report; Debian 13 already had its trixie security update. 'Debian has since released fixed kernels for Debian 12 and 13' misdates the Debian 13 one. Say that Debian 12's 6.1.195-1 has since been released and that Debian 13's 6.12.122-1 was already out at first publication (the same applies to the record summary's 'Debian released fixed kernels for Debian 12 and 13').
  class: fix

#10 · 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse · claim 7b9c0542dc · "(low confidence) record summary: "Okta described agentic reconnaissance and a tenant compromise against Auth0, which it assesses was almost certainly conducted with pentest2browser""
  (low confidence) Okta (https://www.okta.com/blog/threat-intelligence/agentic-attacks-target/) says 'We assess that this activity was almost certainly conducted using pentest2browser' of the account reconnaissance, and of the compromise only that Okta 'observed intrusion activity that was very likely linked to the use of an agentic framework marketed as "pentest2browser."' The summary's 'which' can be read as the tenant compromise being almost certainly pentest2browser. Name the reconnaissance as the almost-certain attribution, as the section does.
  class: modality

### F5 Claims missing inline citation

#2 · 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline · claim f5931a0113 · "cves[CVE-2026-129283].affected: "XML external entity injection in the custom service import, file read and outbound requests by an authenticated attacker" (auth: post-auth)"
  The cited pages give only 'CVE-2026-129283 (7.1): XXE in custom service import' (Huntress) and 'N-central custom service import XML external entity injection | 7.1' (Tenable, HF3 release notes). None says 'file read', 'outbound requests' or that the attacker must be authenticated, so the impact clause and the post-auth value rest on a CNA record the entry does not cite. Cite the N-able CNA record (EUVD) for this id or cut the row to the Huntress/Tenable wording and set auth from a page that states it.
  class: uncited

#3 · 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline · claim d3e9145a56 · "cves[CVE-2026-129284].affected: "Report Manager and Data Export settings connect to arbitrary hosts, loopback and internal addresses included" (auth: post-auth)"
  Huntress says only 'CVE-2026-129284, CVE-2026-129285 (5.3): SSRF in Report Manager and Data Export settings' and Tenable 'Report Manager and Data Export settings SSRF'; no cited page carries 'loopback', 'internal addresses' or a post-auth precondition (grep of every cached page for 'loopback' finds none). Cite the CNA record or trim to 'SSRF in Report Manager and Data Export settings'.
  class: uncited

#4 · 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline · claim 897e55d7b7 · "cves[CVE-2026-129286].affected: "software update metadata version and download location not validated, file write and code execution as the service account by an attacker who can supply the metadata" (auth: pre-auth)"
  Huntress says 'CVE-2026-129286 (9.2): Path traversal in software update metadata leads to code execution as the N-central service account' and Tenable/HF3 'SIS GenericFiles version path traversal leads to RCE'. 'Download location', 'file write', 'an attacker who can supply the metadata' and pre-auth appear on no cited page. The wording matches the N-able CNA record (cached https://euvdservices.enisa.europa.eu/api/search?text=CVE-2026-129286: 'does not validate version values and download locations in software update metadata ... execute code as the N-central service account'), which the entry does not cite. Cite that record or trim to the Huntress wording.
  class: uncited

#5 · 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline · claim fb402d63b7 · "cves[CVE-2026-129287].affected: "XML external entity injection in software repository files, file read and outbound requests by an attacker who can supply the files" (auth: pre-auth)"
  Huntress says 'CVE-2026-129287 (8.3): XXE in the software repository parser' and Tenable 'SIS repository parser XML external entity injection'. No cited page carries 'file read', 'outbound requests', 'an attacker who can supply the files' or a pre-auth value. Cite the CNA record or trim to the cited wording and set auth from a page that states it.
  class: uncited

#6 · 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline · claim ec251fe09a · "cves[CVE-2026-129280].affected: "ServerUI and ServerUI2 SOAP operations that do not verify session, permissions or customer scope, in some cases without authentication""
  Huntress says 'Multiple ServerUI SOAP operations don't check the caller's session, permissions, or customer scope. In some cases without logging in' and Tenable/HF3 'ServerUI SOAP operations missing authorization checks'. 'ServerUI2' is on no cached page of the run (grep across all quote-bodies finds none). Drop 'and ServerUI2' or cite the page that names it.
  class: uncited

#7 · 2026-08-16/cve-2026-71362-adobe-commerce-customer-account-takeover · claim c0d26973b6 · "Sansec describes the flaw as switching a customer session to another customer's account, not as stealing a session cookie."
  The correction section attributes a description to Sansec in a sentence with no inline citation; the paragraph's only links are the CISA KEV feed and Adobe's bulletin. Sansec's page (https://sansec.io/research/adobe-commerce-account-takeover-apsb26-92) does carry 'confirmed that the vulnerability lets attackers switch a customer session to another customer account' and no cookie language, so add the Sansec link to the sentence.
  class: uncited

### F9 Surface contradiction

#8 · 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline · "**Exposure:** an on-premises N-central server, yours or an IT provider's, below Hotfix 5"
  Superseded by the 2026-12-20 section. N-able's release notes say 2026.4.2 'addresses the remaining security issues identified in the November 9 disclosures' and its blog says 'Action required: Upgrade your N-central server to version 2026.4.2 as soon as possible', so a Hotfix 5 server still carries issues N-able says remain, and Agents and Probes must now reach 2026.4.2.8 'whichever previous version, including Hotfix 4 and Hotfix 5'. The Exposure line still ends the exposure at Hotfix 5 and the Agent and Probe threshold at Hotfix 3. Restate both against the newest fix target.
  class: scope

#9 · 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline · claim e3f468046a · "(low confidence) title: "4EverAble2Shell (CVE-2026-90436) exploited, N-able says 2026.4.2 completes the fixes""
  (low confidence) The title sets 'completes the fixes' beside the exploited 4EverAble2Shell chain, but neither N-able page (release notes, blog) names Apache Axis or CVE-2026-90436 (grep for 'Axis' and '90436' finds nothing on either), N-able's wording is 'the remaining security issues identified in the November 9 disclosures' (4EverAble2Shell was disclosed on 2026-11-12), and cves[CVE-2026-90436].fixed still says N-able does not say it fixes the Axis flaw. A reader will take the title as covering the exploited chain. Scope the clause to the November 9 issues, or add a sentence that the 2026.4.2 pages do not name CVE-2026-90436.
  class: fix

### F11 Editorial / less-is-more flags

#11 · 2026-08-16/cve-2026-71362-adobe-commerce-customer-account-takeover · "tags: [vulnerabilities, auth-bypass, pre-auth, priv-esc, patch-available, data-breach]"
  Title and summary now say CISA lists the flaw as exploited and cves[].status carries exploited and cisa-kev, but tags carry neither actively-exploited nor cisa-kev (the N-able entry's tags carry both). If tags drive the site's exploited filter, add them through a declared field.

### Verdict

NEEDS_FIXES (truth: 1, editorial: 7, advisory: 3)

Coverage: no missed angle found (shard s2 holds no whole-run check)
Claims: 59 in scope, 59 with a verdict row (F3 2, F5 6, ok 51)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: fix
  entry: 2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives
  claim_id: "11f5a81dbd"
  url_or_quote: "Debian has since released fixed kernels for Debian 12 and 13, 6.1.195-1 and 6.12.122-1; when The Hacker News first reported, Red Hat had listed no fixed packages"
  summary: "The Hacker News (https://thehackernews.com/2026/12/new-linux-dirty-wrap-exploit-lets.html) says in its original text that 'The Debian tracker shows the fix in the unstable branch and in a trixie security update, while its bookworm packages are still marked vulnerable as of publication', and in its update that 'Debian has released both, including the Debian 12 kernel that was still pending when this article was published'. Only the Debian 12 kernel was released after the first report; Debian 13 already had its trixie security update. 'Debian has since released fixed kernels for Debian 12 and 13' misdates the Debian 13 one. Say that Debian 12's 6.1.195-1 has since been released and that Debian 13's 6.12.122-1 was already out at first publication (the same applies to the record summary's 'Debian released fixed kernels for Debian 12 and 13')."
- code: F5
  category: missing-citation
  class: uncited
  entry: 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline
  claim_id: "f5931a0113"
  url_or_quote: "cves[CVE-2026-129283].affected: \"XML external entity injection in the custom service import, file read and outbound requests by an authenticated attacker\" (auth: post-auth)"
  summary: "The cited pages give only 'CVE-2026-129283 (7.1): XXE in custom service import' (Huntress) and 'N-central custom service import XML external entity injection | 7.1' (Tenable, HF3 release notes). None says 'file read', 'outbound requests' or that the attacker must be authenticated, so the impact clause and the post-auth value rest on a CNA record the entry does not cite. Cite the N-able CNA record (EUVD) for this id or cut the row to the Huntress/Tenable wording and set auth from a page that states it."
- code: F5
  category: missing-citation
  class: uncited
  entry: 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline
  claim_id: "d3e9145a56"
  url_or_quote: "cves[CVE-2026-129284].affected: \"Report Manager and Data Export settings connect to arbitrary hosts, loopback and internal addresses included\" (auth: post-auth)"
  summary: "Huntress says only 'CVE-2026-129284, CVE-2026-129285 (5.3): SSRF in Report Manager and Data Export settings' and Tenable 'Report Manager and Data Export settings SSRF'; no cited page carries 'loopback', 'internal addresses' or a post-auth precondition (grep of every cached page for 'loopback' finds none). Cite the CNA record or trim to 'SSRF in Report Manager and Data Export settings'."
- code: F5
  category: missing-citation
  class: uncited
  entry: 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline
  claim_id: "897e55d7b7"
  url_or_quote: "cves[CVE-2026-129286].affected: \"software update metadata version and download location not validated, file write and code execution as the service account by an attacker who can supply the metadata\" (auth: pre-auth)"
  summary: "Huntress says 'CVE-2026-129286 (9.2): Path traversal in software update metadata leads to code execution as the N-central service account' and Tenable/HF3 'SIS GenericFiles version path traversal leads to RCE'. 'Download location', 'file write', 'an attacker who can supply the metadata' and pre-auth appear on no cited page. The wording matches the N-able CNA record (cached https://euvdservices.enisa.europa.eu/api/search?text=CVE-2026-129286: 'does not validate version values and download locations in software update metadata ... execute code as the N-central service account'), which the entry does not cite. Cite that record or trim to the Huntress wording."
- code: F5
  category: missing-citation
  class: uncited
  entry: 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline
  claim_id: "fb402d63b7"
  url_or_quote: "cves[CVE-2026-129287].affected: \"XML external entity injection in software repository files, file read and outbound requests by an attacker who can supply the files\" (auth: pre-auth)"
  summary: "Huntress says 'CVE-2026-129287 (8.3): XXE in the software repository parser' and Tenable 'SIS repository parser XML external entity injection'. No cited page carries 'file read', 'outbound requests', 'an attacker who can supply the files' or a pre-auth value. Cite the CNA record or trim to the cited wording and set auth from a page that states it."
- code: F5
  category: missing-citation
  class: uncited
  entry: 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline
  claim_id: "ec251fe09a"
  url_or_quote: "cves[CVE-2026-129280].affected: \"ServerUI and ServerUI2 SOAP operations that do not verify session, permissions or customer scope, in some cases without authentication\""
  summary: "Huntress says 'Multiple ServerUI SOAP operations don't check the caller's session, permissions, or customer scope. In some cases without logging in' and Tenable/HF3 'ServerUI SOAP operations missing authorization checks'. 'ServerUI2' is on no cached page of the run (grep across all quote-bodies finds none). Drop 'and ServerUI2' or cite the page that names it."
- code: F5
  category: missing-citation
  class: uncited
  entry: 2026-08-16/cve-2026-71362-adobe-commerce-customer-account-takeover
  claim_id: "c0d26973b6"
  url_or_quote: "Sansec describes the flaw as switching a customer session to another customer's account, not as stealing a session cookie."
  summary: "The correction section attributes a description to Sansec in a sentence with no inline citation; the paragraph's only links are the CISA KEV feed and Adobe's bulletin. Sansec's page (https://sansec.io/research/adobe-commerce-account-takeover-apsb26-92) does carry 'confirmed that the vulnerability lets attackers switch a customer session to another customer account' and no cookie language, so add the Sansec link to the sentence."
- code: F9
  category: surface-contradiction
  class: scope
  entry: 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline
  url_or_quote: "**Exposure:** an on-premises N-central server, yours or an IT provider's, below Hotfix 5"
  summary: "Superseded by the 2026-12-20 section. N-able's release notes say 2026.4.2 'addresses the remaining security issues identified in the November 9 disclosures' and its blog says 'Action required: Upgrade your N-central server to version 2026.4.2 as soon as possible', so a Hotfix 5 server still carries issues N-able says remain, and Agents and Probes must now reach 2026.4.2.8 'whichever previous version, including Hotfix 4 and Hotfix 5'. The Exposure line still ends the exposure at Hotfix 5 and the Agent and Probe threshold at Hotfix 3. Restate both against the newest fix target."
- code: F9
  category: surface-contradiction
  class: fix
  entry: 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline
  claim_id: "e3f468046a"
  url_or_quote: "(low confidence) title: \"4EverAble2Shell (CVE-2026-90436) exploited, N-able says 2026.4.2 completes the fixes\""
  summary: "(low confidence) The title sets 'completes the fixes' beside the exploited 4EverAble2Shell chain, but neither N-able page (release notes, blog) names Apache Axis or CVE-2026-90436 (grep for 'Axis' and '90436' finds nothing on either), N-able's wording is 'the remaining security issues identified in the November 9 disclosures' (4EverAble2Shell was disclosed on 2026-11-12), and cves[CVE-2026-90436].fixed still says N-able does not say it fixes the Axis flaw. A reader will take the title as covering the exploited chain. Scope the clause to the November 9 issues, or add a sentence that the 2026.4.2 pages do not name CVE-2026-90436."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse
  claim_id: "7b9c0542dc"
  url_or_quote: "(low confidence) record summary: \"Okta described agentic reconnaissance and a tenant compromise against Auth0, which it assesses was almost certainly conducted with pentest2browser\""
  summary: "(low confidence) Okta (https://www.okta.com/blog/threat-intelligence/agentic-attacks-target/) says 'We assess that this activity was almost certainly conducted using pentest2browser' of the account reconnaissance, and of the compromise only that Okta 'observed intrusion activity that was very likely linked to the use of an agentic framework marketed as \"pentest2browser.\"' The summary's 'which' can be read as the tenant compromise being almost certainly pentest2browser. Name the reconnaissance as the almost-certain attribution, as the section does."
- code: F11
  category: editorial-advisory
  entry: 2026-08-16/cve-2026-71362-adobe-commerce-customer-account-takeover
  url_or_quote: "tags: [vulnerabilities, auth-bypass, pre-auth, priv-esc, patch-available, data-breach]"
  summary: "Title and summary now say CISA lists the flaw as exploited and cves[].status carries exploited and cisa-kev, but tags carry neither actively-exploited nor cisa-kev (the N-able entry's tags carry both). If tags drive the site's exploited filter, add them through a declared field."
```

## Retro

The ledger's passages for the 16 Hotfix 3 cves[] rows were all the same two pages; per-CVE detail words had to be grepped across all cached bodies by hand. A per-row 'terms of this row not found on any cited page' line would have found the uncited CNA details at once.
