**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-04T04:36:01Z · ended_at=2026-12-04T04:44:34Z · duration_seconds=513

## Verification report: 2026-12-04T0355Z-intel (iter1.s1, role first)

### F3 Citation does not support the claim

#1 · 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve · claim 88aa34cc7c · "Rapid7's Zimbra tracker, with write-ups and proofs of concept published on 2026-12-02 (summary); sources[] date "2026-12-02" and every "[Rapid7 tracker, 2026-12-02]" label"
  No cited page prints 2026-12-02. The primary page (vulnerabilities/CVE-2026-93643.md) prints "publication_date | 2026-09-25 | cna | Rapid7", the 93646 page and the tracker root print no date, and Zimbra's ZCS 10.1.21 release notes (fix shipped) read "Release Date: Sept 24, 2026". The 2026-12-02 date is true for the tracker's publication commit (https://github.com/jburgess-r7/zimbra-vulnerability-tracker/commits/main, read this iteration: "Commits on Dec 2, 2026 > Publish April and August Zimbra findings, PoCs, attack chains, and detection tools"), but that page is not cited. Cite the commits page for the 2026-12-02 claim, and say in one clause that the CVE records (2026-09-25) and the 10.1.21 fix (2026-09-24) predate the write-ups, so the 93643 page's own date does not silently contradict the label and event_date.
  class: date

#4 · 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve · claim 6b3c2d26e6 · "It lists two flaws in the OnlyOffice document service that Zimbra exposes through its public /zdocument proxy, both scored CVSS 3.1 9.8 with Rapid7 as CNA ([Rapid7 tracker, 2026-12-02](.../vulnerabilities/CVE-2026-93643.md))"
  The cited page is the CVE-2026-93643 record only (cna Rapid7, cna_cvss_v3_1 9.8). The second flaw's score and CNA are on vulnerabilities/CVE-2026-93646.md ("cna | Rapid7", "cvss_v3_1 | 9.8"), and "It lists two flaws" is the tracker root. Cite the 93646 page (and the root) for the second half of the clause.
  class: count

#5 · 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve · claim 9321cbb1cd · "Both flaws need OnlyOffice Document Editing and the public /zdocument proxy enabled, and the demonstrated loader path uses the stock OnlyOffice 7.2.1 x86-64 converter layout ([Rapid7 tracker, 2026-12-02](.../CVE-2026-93643.md))"
  The cited 93643 page states the prerequisite for CVE-2026-93643 only ("OnlyOffice/Document Editing and the public /zdocument proxy must be enabled"). "Both flaws" needs the 93646 page, which states it for its own flaw and describes "the bundled ZCS 10.1.20 x86-64 converter layout", not "OnlyOffice 7.2.1". Cite the 93646 page for CVE-2026-93646 or limit the clause to the first flaw.
  class: scope

#6 · 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve · claim cb1a7cb8bf · "**Exposure:** self-hosted ZCS 10.1.16 and later with OnlyOffice Document Editing and the public /zdocument proxy enabled ... ([Rapid7 tracker, 2026-12-02](.../CVE-2026-93646.md))"
  The cited 93646 page gives "ZCS 10.1.16 through 10.1.20" and a fix in 10.1.21; the 93643 page gives "ZCS 10.1.16 through 10.1.22". Neither carries an open-ended "and later". State the bounds as the pages give them (10.1.16 through 10.1.20 for CVE-2026-93646, 10.1.16 through 10.1.22 for CVE-2026-93643 as Rapid7 lists them) and cite the 93643 page for the second range.
  class: version

#10 · 2026-12-02/jetbrains-teamcity-on-premises-cve-2026-136858 · claim 09d34b9152 · "**Defender takeaway:** update now to 2026.1.7, 2026.2.3 or 2026.3, or install the security patch plugin, since watchTowr reports exploitation attempts, which TeamCity 2026.2.2 and later can install automatically when automatic security patch installation is enabled ([JetBrains, 2026-12-02](https://blog.jetbrains.com/teamcity/2026/12/cve-2026-136858/))"
  The clause terminating in the JetBrains citation carries watchTowr's exploitation report, which the JetBrains page does not state (it says "At the time of publishing this advisory, we are not aware of any active exploitation of this vulnerability."). The relative clause "which ... can install automatically" also attaches to "exploitation attempts" instead of the plugin. Move the watchTowr clause into its own sentence cited to the watchTowr page and restore the JetBrains clause so "which" refers to the security patch.
  class: exploitation

### F4 Unsupported / hallucinated facts

#2 · 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve · claim e52d27e9df · "Rapid7 ... is the only source for the flaws, the affected ranges and the fix status"
  Zimbra's own ZCS 10.1.21 release notes (https://wiki.zimbra.com/wiki/Zimbra_Releases/10.1.21, "Release Date: Sept 24, 2026") state fixes for both flaws by description: "Fixed a security issue in the OnlyOffice document editing integration that could allow unauthorized file writes and remote code execution under specific conditions." and "Fixed a server-side JavaScript injection vulnerability in the OnlyOffice integration that could allow an authenticated user to execute commands on the server under specific conditions." The vendor is therefore a second source on fix status (no CVE ids printed), and Rapid7's 93643 page itself says "The published CVE record identifies 10.1.21 as fixed." Replace "only source" with an accurate provenance sentence and cite the release notes.
  class: fix

### F8 Needs more research

#8 · 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve · "**Detection:** ... The classes follow from the mechanism: web access logs for requests to the document-service docbuilder and downloadas routes, new library files in the converter directory, and processes started by the converter."
  The cited pages support sharper hunt specifics that dropped out: the planted file is a previously absent libpthread.so.0 beside x2t in /opt/zimbra/onlyoffice/documentserver/server/FileConverter/bin ("origin libpthread.so.0: absent" in stock), the write request is POST /zdocument/<server-id>/downloadas/...?cmd=<JSON> with savetype 3 and path traversal in the format field, and the docbuilder call is POST /zdocument/<server-id>/docbuilder?token=. Add the stock-absent library check and the request-shape discriminators (legitimate system library name and standard paths, so behaviour not IOCs).

### F9 Surface contradiction

#3 · 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve · "headline "Rapid7 lists no complete fix for CVE-2026-93643 in ZCS 10.1.22"; cves[CVE-2026-93643].status no-patch, fixed "No complete confirmed fix (Rapid7 tracker)""
  Vendor and discoverer disagree and the entry resolves it silently. Zimbra's 10.1.21 release notes list an OnlyOffice "unauthorized file writes and remote code execution" fix, and Rapid7's own page records "The published CVE record identifies 10.1.21 as fixed" before concluding "The ownership change is therefore an incomplete mitigation; a complete fixed release is not established." A reader who checks cve.org or the vendor notes sees "fixed in 10.1.21". Add one sentence naming the vendor and CVE-record fixed claim and Rapid7's counter-evidence (10.1.22 install with a writable converter directory, zmfixperms -e restoring write access), so the no-patch status is shown as Rapid7's finding against the vendor's statement.

### F10 Missed angles

#14 · run-record · "borderline-drop: ... Acquia Cloud Platform incident ... (S3, S4) — single-vendor samples, no exploitation, ... or no Swiss, European public-sector or customer link established."
  (low confidence) The Acquia Cloud Platform incident (status page https://status.acquia.com/incidents/8kf9kzhr6p21, customer-actions page revised 2026-12-03, Risky Bulletin pickup 2026-12-04) has the vendor telling every Drupal customer to treat environment-stored credentials as at risk and rotate them, which is a supplier-compromise decision for any Swiss administration running Drupal on Acquia; the drop rests on no evidenced customer link rather than on a plausibility test. Reconsider as an entry; suggested query: "Acquia Cloud Platform security incident customer actions rotate credentials Drupal Switzerland".

### F11 Editorial / less-is-more flags

#9 · 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve · "summary and body: "Rapid7 states no complete confirmed fix in 10.1.22" / "Rapid7 lists ZCS 10.1.16 through 10.1.22 as affected and states no complete confirmed fix""
  The fix status is read from a living page (the commits page shows edits on 2026-12-02 and 2026-12-03 and the main page says "Entries are updated as CVE assignments, affected-version information and fixes become available"). A status that can change reads "as of <date>"; add "as of 2026-12-04" to the summary and the body clause.

#13 · 2026-12-02/jetbrains-teamcity-on-premises-cve-2026-136858 · claim d47fec62ff · "The entry now carries exploitation status, a compromise check after patching and the updated action."
  Second sentence of the reader-facing record summary narrates the entry's own metadata ("The entry now carries ...") instead of stating a finding; the Detection line with the log check was already in the entry before this update. Drop the sentence or replace it with the action change (the log search and credential rotation now sit in the action).

### F14 Quantifier without source

#12 · 2026-12-02/jetbrains-teamcity-on-premises-cve-2026-136858 · claim d47fec62ff · "updates[] record summary: "...observed by its honeypot network on 2026-12-03 and requiring only that the attacker guess a valid agent ID""
  (low confidence) watchTowr's page lists several preconditions ("must be reachable by the attacker over HTTP(S)", "needs no TeamCity user account", "needs to successfully guess a valid agent ID, such as 1") and uses "only" for network access ("needs only network access to the server over HTTP(S) and no user account"). "requiring only that the attacker guess a valid agent ID" is not the page's wording; say "needs network reach and a guessed valid agent ID, no account".
  class: scope

### F16 Org-triage or priority miscalibration

#11 · 2026-12-02/jetbrains-teamcity-on-premises-cve-2026-136858 · "priority: notable (unchanged by this update); run record: "TeamCity stays notable: watchTowr's observation is of attempts and no Swiss deployment is evidenced.""
  After this update the entry is a default-configuration, unauthenticated takeover of build agents on a widely deployed CI/CD server, all versions affected, with a fix and plugin available, and watchTowr's page labels it "Exploited in the wild: Yes" with "December 3, 2026: watchTowr observed exploitation attempts via Attacker Eye". The high bar asks for plausible exposure and a decision within 7 days beyond the regular cycle, not evidenced Swiss deployment; an exploited pre-auth flaw on a widely deployed supply-chain tool clears it. Raise to high (or justify notable against the bar, since the exploitation signal is a single vendor's honeypot).

### F18 Action-item discipline

#7 · 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve · claim fb204f0ffc · "install ZCS 10.1.21 or later, block /zdocument/<server-id>/docbuilder before the catch-all proxy and make the OnlyOffice program tree non-writable by the zimbra user"
  Rapid7 gives the docbuilder block as the alternative "Where that is not immediately possible" to installing 10.1.21, and its page says "ZCS 10.1.21 adds an explicit case-insensitive proxy block before the catch-all OnlyOffice route. ZCS 10.1.22 retains the same proxy configuration." After the install the block already exists, and it covers the docbuilder route of the fixed CVE-2026-93646, not the downloadas route of the open CVE-2026-93643. Keep the install plus the non-writable-tree check after zmfixperms -e (the control that matters for the open flaw) and drop the redundant docbuilder block, or make it conditional on pre-10.1.21 servers.

### Verdict

NEEDS_FIXES (truth: 6, editorial: 4, advisory: 4)

Coverage: 1 low-confidence F10 (Acquia Cloud Platform incident dropped as borderline); no other missed angle found. Run-record counts, KEV disposition, probe counts, drop rationales spot-checked (Veeam KB4948 CVE-2026-108144 needs pending Enterprise Manager registration; Red Hat CVE-2026-139281 Critical IPv6 conntrack) and hold.
Claims: 33 in scope, 33 with a verdict row (F14 1, F3 5, F4 1, ok 26)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve
  claim_id: 88aa34cc7c
  url_or_quote: >-
    Rapid7's Zimbra tracker, with write-ups and proofs of concept published on 2026-12-02 (summary); sources[] date "2026-12-02" and every "[Rapid7 tracker, 2026-12-02]" label
  summary: >-
    No cited page prints 2026-12-02. The primary page (vulnerabilities/CVE-2026-93643.md) prints "publication_date | 2026-09-25 | cna | Rapid7", the 93646 page and the tracker root print no date, and Zimbra's ZCS 10.1.21 release notes (fix shipped) read "Release Date: Sept 24, 2026". The 2026-12-02 date is true for the tracker's publication commit (https://github.com/jburgess-r7/zimbra-vulnerability-tracker/commits/main, read this iteration: "Commits on Dec 2, 2026 > Publish April and August Zimbra findings, PoCs, attack chains, and detection tools"), but that page is not cited. Cite the commits page for the 2026-12-02 claim, and say in one clause that the CVE records (2026-09-25) and the 10.1.21 fix (2026-09-24) predate the write-ups, so the 93643 page's own date does not silently contradict the label and event_date.
- code: F4
  category: hallucinated-fact
  class: fix
  entry: 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve
  claim_id: e52d27e9df
  url_or_quote: >-
    Rapid7 ... is the only source for the flaws, the affected ranges and the fix status
  summary: >-
    Zimbra's own ZCS 10.1.21 release notes (https://wiki.zimbra.com/wiki/Zimbra_Releases/10.1.21, "Release Date: Sept 24, 2026") state fixes for both flaws by description: "Fixed a security issue in the OnlyOffice document editing integration that could allow unauthorized file writes and remote code execution under specific conditions." and "Fixed a server-side JavaScript injection vulnerability in the OnlyOffice integration that could allow an authenticated user to execute commands on the server under specific conditions." The vendor is therefore a second source on fix status (no CVE ids printed), and Rapid7's 93643 page itself says "The published CVE record identifies 10.1.21 as fixed." Replace "only source" with an accurate provenance sentence and cite the release notes.
- code: F9
  category: surface-contradiction
  entry: 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve
  url_or_quote: >-
    headline "Rapid7 lists no complete fix for CVE-2026-93643 in ZCS 10.1.22"; cves[CVE-2026-93643].status no-patch, fixed "No complete confirmed fix (Rapid7 tracker)"
  summary: >-
    Vendor and discoverer disagree and the entry resolves it silently. Zimbra's 10.1.21 release notes list an OnlyOffice "unauthorized file writes and remote code execution" fix, and Rapid7's own page records "The published CVE record identifies 10.1.21 as fixed" before concluding "The ownership change is therefore an incomplete mitigation; a complete fixed release is not established." A reader who checks cve.org or the vendor notes sees "fixed in 10.1.21". Add one sentence naming the vendor and CVE-record fixed claim and Rapid7's counter-evidence (10.1.22 install with a writable converter directory, zmfixperms -e restoring write access), so the no-patch status is shown as Rapid7's finding against the vendor's statement.
- code: F3
  category: claim-not-supported
  class: count
  entry: 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve
  claim_id: 6b3c2d26e6
  url_or_quote: >-
    It lists two flaws in the OnlyOffice document service that Zimbra exposes through its public /zdocument proxy, both scored CVSS 3.1 9.8 with Rapid7 as CNA ([Rapid7 tracker, 2026-12-02](.../vulnerabilities/CVE-2026-93643.md))
  summary: >-
    The cited page is the CVE-2026-93643 record only (cna Rapid7, cna_cvss_v3_1 9.8). The second flaw's score and CNA are on vulnerabilities/CVE-2026-93646.md ("cna | Rapid7", "cvss_v3_1 | 9.8"), and "It lists two flaws" is the tracker root. Cite the 93646 page (and the root) for the second half of the clause.
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve
  claim_id: 9321cbb1cd
  url_or_quote: >-
    Both flaws need OnlyOffice Document Editing and the public /zdocument proxy enabled, and the demonstrated loader path uses the stock OnlyOffice 7.2.1 x86-64 converter layout ([Rapid7 tracker, 2026-12-02](.../CVE-2026-93643.md))
  summary: >-
    The cited 93643 page states the prerequisite for CVE-2026-93643 only ("OnlyOffice/Document Editing and the public /zdocument proxy must be enabled"). "Both flaws" needs the 93646 page, which states it for its own flaw and describes "the bundled ZCS 10.1.20 x86-64 converter layout", not "OnlyOffice 7.2.1". Cite the 93646 page for CVE-2026-93646 or limit the clause to the first flaw.
- code: F3
  category: claim-not-supported
  class: version
  entry: 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve
  claim_id: cb1a7cb8bf
  url_or_quote: >-
    **Exposure:** self-hosted ZCS 10.1.16 and later with OnlyOffice Document Editing and the public /zdocument proxy enabled ... ([Rapid7 tracker, 2026-12-02](.../CVE-2026-93646.md))
  summary: >-
    The cited 93646 page gives "ZCS 10.1.16 through 10.1.20" and a fix in 10.1.21; the 93643 page gives "ZCS 10.1.16 through 10.1.22". Neither carries an open-ended "and later". State the bounds as the pages give them (10.1.16 through 10.1.20 for CVE-2026-93646, 10.1.16 through 10.1.22 for CVE-2026-93643 as Rapid7 lists them) and cite the 93643 page for the second range.
- code: F18
  category: action-item-discipline
  entry: 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve
  claim_id: fb204f0ffc
  url_or_quote: >-
    install ZCS 10.1.21 or later, block /zdocument/<server-id>/docbuilder before the catch-all proxy and make the OnlyOffice program tree non-writable by the zimbra user
  summary: >-
    Rapid7 gives the docbuilder block as the alternative "Where that is not immediately possible" to installing 10.1.21, and its page says "ZCS 10.1.21 adds an explicit case-insensitive proxy block before the catch-all OnlyOffice route. ZCS 10.1.22 retains the same proxy configuration." After the install the block already exists, and it covers the docbuilder route of the fixed CVE-2026-93646, not the downloadas route of the open CVE-2026-93643. Keep the install plus the non-writable-tree check after zmfixperms -e (the control that matters for the open flaw) and drop the redundant docbuilder block, or make it conditional on pre-10.1.21 servers.
- code: F8
  category: needs-more-research
  entry: 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve
  url_or_quote: >-
    **Detection:** ... The classes follow from the mechanism: web access logs for requests to the document-service docbuilder and downloadas routes, new library files in the converter directory, and processes started by the converter.
  summary: >-
    The cited pages support sharper hunt specifics that dropped out: the planted file is a previously absent libpthread.so.0 beside x2t in /opt/zimbra/onlyoffice/documentserver/server/FileConverter/bin ("origin libpthread.so.0: absent" in stock), the write request is POST /zdocument/<server-id>/downloadas/...?cmd=<JSON> with savetype 3 and path traversal in the format field, and the docbuilder call is POST /zdocument/<server-id>/docbuilder?token=. Add the stock-absent library check and the request-shape discriminators (legitimate system library name and standard paths, so behaviour not IOCs).
- code: F11
  category: editorial-advisory
  entry: 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve
  url_or_quote: >-
    summary and body: "Rapid7 states no complete confirmed fix in 10.1.22" / "Rapid7 lists ZCS 10.1.16 through 10.1.22 as affected and states no complete confirmed fix"
  summary: >-
    The fix status is read from a living page (the commits page shows edits on 2026-12-02 and 2026-12-03 and the main page says "Entries are updated as CVE assignments, affected-version information and fixes become available"). A status that can change reads "as of <date>"; add "as of 2026-12-04" to the summary and the body clause.
- code: F3
  category: claim-not-supported
  class: exploitation
  entry: 2026-12-02/jetbrains-teamcity-on-premises-cve-2026-136858
  claim_id: 09d34b9152
  url_or_quote: >-
    **Defender takeaway:** update now to 2026.1.7, 2026.2.3 or 2026.3, or install the security patch plugin, since watchTowr reports exploitation attempts, which TeamCity 2026.2.2 and later can install automatically when automatic security patch installation is enabled ([JetBrains, 2026-12-02](https://blog.jetbrains.com/teamcity/2026/12/cve-2026-136858/))
  summary: >-
    The clause terminating in the JetBrains citation carries watchTowr's exploitation report, which the JetBrains page does not state (it says "At the time of publishing this advisory, we are not aware of any active exploitation of this vulnerability."). The relative clause "which ... can install automatically" also attaches to "exploitation attempts" instead of the plugin. Move the watchTowr clause into its own sentence cited to the watchTowr page and restore the JetBrains clause so "which" refers to the security patch.
- code: F16
  category: org-triage
  entry: 2026-12-02/jetbrains-teamcity-on-premises-cve-2026-136858
  url_or_quote: >-
    priority: notable (unchanged by this update); run record: "TeamCity stays notable: watchTowr's observation is of attempts and no Swiss deployment is evidenced."
  summary: >-
    After this update the entry is a default-configuration, unauthenticated takeover of build agents on a widely deployed CI/CD server, all versions affected, with a fix and plugin available, and watchTowr's page labels it "Exploited in the wild: Yes" with "December 3, 2026: watchTowr observed exploitation attempts via Attacker Eye". The high bar asks for plausible exposure and a decision within 7 days beyond the regular cycle, not evidenced Swiss deployment; an exploited pre-auth flaw on a widely deployed supply-chain tool clears it. Raise to high (or justify notable against the bar, since the exploitation signal is a single vendor's honeypot).
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-12-02/jetbrains-teamcity-on-premises-cve-2026-136858
  claim_id: d47fec62ff
  url_or_quote: >-
    updates[] record summary: "...observed by its honeypot network on 2026-12-03 and requiring only that the attacker guess a valid agent ID"
  summary: >-
    (low confidence) watchTowr's page lists several preconditions ("must be reachable by the attacker over HTTP(S)", "needs no TeamCity user account", "needs to successfully guess a valid agent ID, such as 1") and uses "only" for network access ("needs only network access to the server over HTTP(S) and no user account"). "requiring only that the attacker guess a valid agent ID" is not the page's wording; say "needs network reach and a guessed valid agent ID, no account".
- code: F11
  category: editorial-advisory
  entry: 2026-12-02/jetbrains-teamcity-on-premises-cve-2026-136858
  claim_id: d47fec62ff
  url_or_quote: >-
    The entry now carries exploitation status, a compromise check after patching and the updated action.
  summary: >-
    Second sentence of the reader-facing record summary narrates the entry's own metadata ("The entry now carries ...") instead of stating a finding; the Detection line with the log check was already in the entry before this update. Drop the sentence or replace it with the action change (the log search and credential rotation now sit in the action).
- code: F10
  category: missed-angle
  entry: run-record
  url_or_quote: >-
    borderline-drop: ... Acquia Cloud Platform incident ... (S3, S4) — single-vendor samples, no exploitation, ... or no Swiss, European public-sector or customer link established.
  summary: >-
    (low confidence) The Acquia Cloud Platform incident (status page https://status.acquia.com/incidents/8kf9kzhr6p21, customer-actions page revised 2026-12-03, Risky Bulletin pickup 2026-12-04) has the vendor telling every Drupal customer to treat environment-stored credentials as at risk and rotate them, which is a supplier-compromise decision for any Swiss administration running Drupal on Acquia; the drop rests on no evidenced customer link rather than on a plausibility test. Reconsider as an entry; suggested query: "Acquia Cloud Platform security incident customer actions rotate credentials Drupal Switzerland".
```

## Retro

The tracker pages carry no publication date and the date basis (commits page) was not in the pages block, so the date check needed an extra fetch; listing the commits page as a source or in the pages block would save it.
The vendor release notes for the fix release (wiki.zimbra.com 10.1.21) were not on any cited list, so a vendor-versus-researcher contradiction only surfaced by checking the vendor page; the claim ledger could list the vendor's own page for fix-status claims.
none further
