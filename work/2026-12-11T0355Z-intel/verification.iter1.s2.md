**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-11T05:12:30Z · ended_at=2026-12-11T05:18:32Z · duration_seconds=362

## Verification report: 2026-12-11T0355Z-intel (iter1.s2, role first)

### F3 Citation does not support the claim

#1 · 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw · claim 3682886f9f · "The Canadian Centre for Cyber Security lists the fixed builds: Windows Server 2025 10.0.26100.34034, Windows Server 2022 10.0.20348.6019, Windows 10 1607 at 10.0.14393.9784, 1809 at 10.0.17763.9625, 21H2 at 10.0.19044.7943 and 22H2 at 10.0.19045.7943, Windows 11 24H2 at 10.0.26100.10251 and 25H2 at 10.0.26200.10251"
  The cited Canadian Centre table (AL26-031) also lists Windows 11 version 26H1 (prior to 10.0.28000.3782), Windows 11 26H2 (prior to 10.0.26300.10251), Windows Server 2016 (10.0.14393.9784), Windows Server 2019 (10.0.17763.9625) and a second row each for Windows 11 24H2, 25H2 and 26H2 at 10.0.26100.10187, 10.0.26200.10187 and 10.0.26300.10187. watchTowr and Censys, both cited, also list 26H1 and 26H2 (10.0.28000.3782, 10.0.26300.10251). The sentence presents a subset as the page's list of fixed builds, so a Windows 11 26H1/26H2 owner finds no build. Add 26H1 and 26H2, name Server 2016/2019 beside the 1607/1809 builds, and either carry or explain the 10187 rows.
  class: version

#2 · 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw · claim 1bdb0fb460 · "affected: "Windows 10 versions 1607, 1809, 21H2 and 22H2 and Windows 11 versions 24H2 and 25H2 below the fixed builds; Windows Server 2025 before 10.0.26100.34034 and Windows Server 2022 before 10.0.20348.6019"; fixed: "... Windows 11 24H2 10.0.26100.10251, 25H2 10.0.26200.10251""
  Censys (cited): affected assets are 'Windows 11 24H2, 25H2, 26H1, and 26H2, and Windows Server 2016, 2019, 2022, and 2025'; fixed builds include 10.0.28000.3782 (26H1) and 10.0.26300.10251 (26H2); the Canadian Centre and watchTowr list the same. cves[].affected/fixed drop Windows 11 26H1 and 26H2 and name neither Server 2016 nor 2019 (affected_products does), so the field reads as if those releases are unaffected. Complete affected and fixed from the vendor's list.
  class: version

#9 · 2026-12-11/contracon-ransomware-affiliate-server-holds-fortigate-admin · claim 1f8fe230f5 · "SOCRadar says previously remediated organisations may remain vulnerable because the account is designed to survive password resets and firmware updates"
  (low confidence) SOCRadar's sentence is 'Because the alleged compromised FortiGate backdoor account is designed to survive beyond password resets and firmware updates, previously remediated organizations may remain vulnerable.' The entry drops 'alleged' (the entry's evidence quote keeps it); the clause is attributed to SOCRadar, so the effect is small. Consider 'the account SOCRadar describes'.
  class: modality

### F5 Claims missing inline citation

#7 · 2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw · claim dd9bc0e292 · "status: [exploited, patch-available, mitigation-only, cisa-kev]"
  The update adds cisa-kev to cves[CVE-2026-0342].status, but sources[] holds only the PSIRT page, which says 'exploit attempts on unpatched PAN-OS devices' and nothing on KEV. The fact is true (cisa-kev recipe: CVE-2026-0342 added 2026-12-10; the CISA alert https://www.cisa.gov/news-events/alerts/2026/12/10/cisa-adds-four-known-exploited-vulnerabilities-catalog lists it), but no page the entry cites carries it. Cite the CISA alert in sources[] (declaring it in the record's fields) or drop the status.
  class: exploitation

### F8 Needs more research

#6 · 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw · "**Detection:** web access logs on the IIS server: successful responses on protected paths from sessions that never authenticated, the mechanism being a path-equivalence bypass of access rules ([Microsoft MSRC, 2026-12-10](...))"
  The hunt is the composer's inference (MSRC carries no log guidance), while two cited pages give source-stated pointers the line drops: the Canadian Centre says to 'Monitor IIS and security logs for suspicious activity, including unusual encoded characters in URL paths', and Censys suggests reviewing IIS and application logs from before the update for requests to protected endpoints. Add the encoded-path-character indicator and the pre-patch retro-hunt, cited to those pages.

### F9 Surface contradiction

#8 · 2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw · "sourcing_note: "CISA's catalogue did not list the flaw at the time of the check, and no national CERT relayed it yet." (cves status now: cisa-kev; tags: [vulnerabilities, pre-auth, actively-exploited, patch-available])"
  CISA added CVE-2026-0342 to KEV on 2026-12-10 (CISA alert; cisa-kev recipe), and this fire's update records it in cves[].status, so the reader-facing sourcing_note now contradicts the entry's own status badge and reads as stale. The NemesIIS and IIS entries carry the cisa-kev tag; this one does not. Update the sourcing_note to state the KEV listing (PSIRT remains the only source for the exploit-attempt detail) and add the cisa-kev tag.

### F12 Single-source item without its flag

#4 · 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw · claim 58990ebc36 · "verification: multi-source vs sourcing_note: "... restate Microsoft's account, so the assessor is one.""
  The entry's own sourcing_note says one assessor, yet verification is multi-source. Verification counts who looked, not who republished; the store's vendor-advisory entries with restating CERTs carry single-source. Set verification to single-source (or, if CISA's listing is treated as its own determination, rewrite the note so the two agree).

### F13 Analytical link as fact

#3 · 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw · claim 579eba8208 · "CISA's catalogue listing, the Canadian Centre for Cyber Security and Tenable restate Microsoft's account, so the assessor is one."
  The Canadian Centre ('Microsoft indicates that CVE-2026-105519 is exploited in the wild') and Tenable ('Microsoft lists it as exploited') do restate Microsoft. The CISA alert says only 'based on evidence of active exploitation' and names no source of that evidence; no cited page says CISA's listing derives from Microsoft's account. Reword: CISA lists it in its catalogue without naming its evidence, so no cited page shows a second assessor.
  class: attribution

### F16 Org-triage or priority miscalibration

#5 · 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw · claim 58990ebc36 · "priority: high"
  Microsoft's record and blog: exploited in the wild ('we are aware of active exploitation'), first reported 2026-12-10, unauthenticated network attacker (AV:N/PR:N/UI:N), Critical severity, in CISA KEV the same day, and Microsoft says to patch 'starting with Internet-facing IIS servers'. No vendor mitigation is in place by default (the Azure Front Door WAF rule needs the defender's hand). That is the critical pattern for exploited, unauthenticated, network-reachable widely deployed web infrastructure; the sibling NemesIIS entry is critical. The only argument for high, the Forms-authentication prerequisite (AC:H), is not offered as the rationale. Raise to critical or state why not.

### Verdict

NEEDS_FIXES (truth: 3, editorial: 5, advisory: 1)

Coverage: no missed angle found in shard s2 (whole-run checks 19 and 20 belong to s1)
Claims: 51 in scope, 51 with a verdict row (F13 1, F16 1, F3 3, F5 1, ok 45)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: version
  entry: 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw
  claim_id: 3682886f9f
  url_or_quote: "The Canadian Centre for Cyber Security lists the fixed builds: Windows Server 2025 10.0.26100.34034, Windows Server 2022 10.0.20348.6019, Windows 10 1607 at 10.0.14393.9784, 1809 at 10.0.17763.9625, 21H2 at 10.0.19044.7943 and 22H2 at 10.0.19045.7943, Windows 11 24H2 at 10.0.26100.10251 and 25H2 at 10.0.26200.10251"
  summary: "The cited Canadian Centre table (AL26-031) also lists Windows 11 version 26H1 (prior to 10.0.28000.3782), Windows 11 26H2 (prior to 10.0.26300.10251), Windows Server 2016 (10.0.14393.9784), Windows Server 2019 (10.0.17763.9625) and a second row each for Windows 11 24H2, 25H2 and 26H2 at 10.0.26100.10187, 10.0.26200.10187 and 10.0.26300.10187. watchTowr and Censys, both cited, also list 26H1 and 26H2 (10.0.28000.3782, 10.0.26300.10251). The sentence presents a subset as the page's list of fixed builds, so a Windows 11 26H1/26H2 owner finds no build. Add 26H1 and 26H2, name Server 2016/2019 beside the 1607/1809 builds, and either carry or explain the 10187 rows."
- code: F3
  category: claim-not-supported
  class: version
  entry: 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw
  claim_id: 1bdb0fb460
  url_or_quote: "affected: \"Windows 10 versions 1607, 1809, 21H2 and 22H2 and Windows 11 versions 24H2 and 25H2 below the fixed builds; Windows Server 2025 before 10.0.26100.34034 and Windows Server 2022 before 10.0.20348.6019\"; fixed: \"... Windows 11 24H2 10.0.26100.10251, 25H2 10.0.26200.10251\""
  summary: "Censys (cited): affected assets are 'Windows 11 24H2, 25H2, 26H1, and 26H2, and Windows Server 2016, 2019, 2022, and 2025'; fixed builds include 10.0.28000.3782 (26H1) and 10.0.26300.10251 (26H2); the Canadian Centre and watchTowr list the same. cves[].affected/fixed drop Windows 11 26H1 and 26H2 and name neither Server 2016 nor 2019 (affected_products does), so the field reads as if those releases are unaffected. Complete affected and fixed from the vendor's list."
- code: F13
  category: analytical-link-as-fact
  class: attribution
  entry: 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw
  claim_id: 579eba8208
  url_or_quote: "CISA's catalogue listing, the Canadian Centre for Cyber Security and Tenable restate Microsoft's account, so the assessor is one."
  summary: "The Canadian Centre ('Microsoft indicates that CVE-2026-105519 is exploited in the wild') and Tenable ('Microsoft lists it as exploited') do restate Microsoft. The CISA alert says only 'based on evidence of active exploitation' and names no source of that evidence; no cited page says CISA's listing derives from Microsoft's account. Reword: CISA lists it in its catalogue without naming its evidence, so no cited page shows a second assessor."
- code: F12
  category: single-source-flag-missing
  entry: 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw
  claim_id: 58990ebc36
  url_or_quote: "verification: multi-source  vs  sourcing_note: \"... restate Microsoft's account, so the assessor is one.\""
  summary: "The entry's own sourcing_note says one assessor, yet verification is multi-source. Verification counts who looked, not who republished; the store's vendor-advisory entries with restating CERTs carry single-source. Set verification to single-source (or, if CISA's listing is treated as its own determination, rewrite the note so the two agree)."
- code: F16
  category: org-triage
  entry: 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw
  claim_id: 58990ebc36
  url_or_quote: "priority: high"
  summary: "Microsoft's record and blog: exploited in the wild ('we are aware of active exploitation'), first reported 2026-12-10, unauthenticated network attacker (AV:N/PR:N/UI:N), Critical severity, in CISA KEV the same day, and Microsoft says to patch 'starting with Internet-facing IIS servers'. No vendor mitigation is in place by default (the Azure Front Door WAF rule needs the defender's hand). That is the critical pattern for exploited, unauthenticated, network-reachable widely deployed web infrastructure; the sibling NemesIIS entry is critical. The only argument for high, the Forms-authentication prerequisite (AC:H), is not offered as the rationale. Raise to critical or state why not."
- code: F8
  category: needs-more-research
  entry: 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw
  url_or_quote: "**Detection:** web access logs on the IIS server: successful responses on protected paths from sessions that never authenticated, the mechanism being a path-equivalence bypass of access rules ([Microsoft MSRC, 2026-12-10](...))"
  summary: "The hunt is the composer's inference (MSRC carries no log guidance), while two cited pages give source-stated pointers the line drops: the Canadian Centre says to 'Monitor IIS and security logs for suspicious activity, including unusual encoded characters in URL paths', and Censys suggests reviewing IIS and application logs from before the update for requests to protected endpoints. Add the encoded-path-character indicator and the pre-patch retro-hunt, cited to those pages."
- code: F5
  category: missing-citation
  class: exploitation
  entry: 2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw
  claim_id: dd9bc0e292
  url_or_quote: "status: [exploited, patch-available, mitigation-only, cisa-kev]"
  summary: "The update adds cisa-kev to cves[CVE-2026-0342].status, but sources[] holds only the PSIRT page, which says 'exploit attempts on unpatched PAN-OS devices' and nothing on KEV. The fact is true (cisa-kev recipe: CVE-2026-0342 added 2026-12-10; the CISA alert https://www.cisa.gov/news-events/alerts/2026/12/10/cisa-adds-four-known-exploited-vulnerabilities-catalog lists it), but no page the entry cites carries it. Cite the CISA alert in sources[] (declaring it in the record's fields) or drop the status."
- code: F9
  category: surface-contradiction
  entry: 2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw
  url_or_quote: "sourcing_note: \"CISA's catalogue did not list the flaw at the time of the check, and no national CERT relayed it yet.\"  (cves status now: cisa-kev; tags: [vulnerabilities, pre-auth, actively-exploited, patch-available])"
  summary: "CISA added CVE-2026-0342 to KEV on 2026-12-10 (CISA alert; cisa-kev recipe), and this fire's update records it in cves[].status, so the reader-facing sourcing_note now contradicts the entry's own status badge and reads as stale. The NemesIIS and IIS entries carry the cisa-kev tag; this one does not. Update the sourcing_note to state the KEV listing (PSIRT remains the only source for the exploit-attempt detail) and add the cisa-kev tag."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-11/contracon-ransomware-affiliate-server-holds-fortigate-admin
  claim_id: 1f8fe230f5
  url_or_quote: "SOCRadar says previously remediated organisations may remain vulnerable because the account is designed to survive password resets and firmware updates"
  summary: "(low confidence) SOCRadar's sentence is 'Because the alleged compromised FortiGate backdoor account is designed to survive beyond password resets and firmware updates, previously remediated organizations may remain vulnerable.' The entry drops 'alleged' (the entry's evidence quote keeps it); the clause is attributed to SOCRadar, so the effect is small. Consider 'the account SOCRadar describes'."
```

## Retro

The MSRC extract endpoint answered HTTP 429 on a fresh read; the msrc cve recipe worked and should be the first rung for MSRC rows marked fetch: fresh.
Nestle's own statement page (nestle.com) returns 403 on every transport, so the update's delta can only be checked through the two press reports.
A scope row that names the cves[] fixed/affected list with the page's full version table in passages would save one read per CVE entry.
