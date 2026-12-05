**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-05T05:18:54Z · ended_at=2026-12-05T05:25:46Z · duration_seconds=412

## Verification report: 2026-12-05T0355Z-intel (iter2.s1, role post-fix)

### Deltas

- 1. F14 Zimbra title count: confirmed fixed. 44 index rows end "No confirmed fix" (counted on the cached README raw body, 60 index rows in all); 5 of the nine plus 21 of the 23 further = 26 of 32, so the title is scoped correctly.
- 2. F14 Zimbra headline count: confirmed fixed, same count.
- 3. F3 Zimbra summary BSI/CERT-FR: confirmed fixed. Summary names NCSC-NL and the CNA record only; NCSC-NL per-CVE text for CVE-2026-137834 to 137857 reads "10.1.0 to 10.1.21" (parsed from the CSAF) and EUVD-2026-143284 reads "10.1.0 through 10.1.21".
- 4. F3 Zimbra sourcing_note: confirmed fixed (NCSC-NL and the CNA record).
- 5. F3 Zimbra record summary: confirmed fixed; it states what the section states (23 further findings, 21 unfixed, 26 of 32, NCSC-NL/CNA scope, 44 total, 137848 prerequisites and check).
- 6. F13 Zimbra CERT-FR clause: confirmed fixed. The page lists "Zimbra Collaboration versions antérieures à 10.1.22" under the 02 December vendor bulletin and references 11 CVE ids, none CVE-2026-1378xx.
- 7. F3 Zimbra README date label (declined, low confidence): accepted. The tracker CHANGELOG.md (fetched fresh) has a "2026-12-03" entry (CVE-2026-93630 and CVE-2026-137855 aligned at 4.3), so the 2026-12-03 label is consistent with the page state and the sourcing_note discloses the basis.
- 8. F8 Zimbra exposure/detection for CVE-2026-137848: confirmed fixed. Section clause matches the per-CVE page ("delegated-administrator account with archive-management authority over one source account or calendar resource, and direct HTTPS/7071 access to admin SOAP"; "Compare newly created global administrators with approved accounts and preceding archive operations").
- 9. F10 Zimbra further rows (partial): acceptable. Title, headline, summary and section state the 44 unfixed index rows against the 26 covered; one new low-confidence F14 on the "Four of the unfixed flaws are rated 9.3" sentence.
- 10. F4 run record "and modules": confirmed fixed. The gaps line now says three more sources returned a login wall, an empty body or a navigation shell; fetch_failures lists exactly those three plus bfv. Ledger closure 56/56 for S1 is 55 attempted plus revision-watch (S1.progress), consistent.
- 18. F11 Confluence sourcing_note names Confluence and N-central: confirmed fixed, but the rewritten note now carries a false universal negative ("no source reports it against Confluence"), see the new F4 findings.

### F4 Unsupported / hallucinated facts

#1 · 2026-11-11/confluence-dc-cve-2026-90436-apache-axis-remote-api-rce · claim b8bd0d5b14 · "summary: "no source reports exploitation of Confluence, but the same flaw is exploited against N-able N-central servers that embed Axis" (the body repeats it: "no source reports exploitation of Confluence")"
  Rapid7 ETR post https://www.rapid7.com/blog/post/etr-rapid7-detected-exploitation-of-cve-2026-90436-against-atlassian-confluence-data-center-n-able-n-central-also-exploited/ says "CVE-2026-90436 is now being actively exploited in the wild against both known affected products. On November 13, 2026, Rapid7 MDR detected exploitation of CVE-2026-90436 against Atlassian Confluence Data Center in a customer environment." (Rapid7 ETR post, JSON-LD datePublished 2026-11-16, dateModified 2026-11-19). It also says the Metasploit module was released 2026-11-17 and that CISA listed the CVE on 2026-11-18 on "evidence of active exploitation". BSI WID-SEC-2026-4427 (cited in the entry) lists this same URL under summary "Exploit" at revision 2 ("Exploit aufgenommen"), so the cited BSI bulletin points to it. The universal negative is false. Fix: add the Rapid7 ETR post as a corroborating source, state Rapid7 MDR's observed Confluence exploitation (2026-11-13, in the body, summary and the update section), and drop "no source reports exploitation of Confluence" everywhere it appears (summary, body paragraph, sourcing_note). The headline "exploited in N-central, now a Metasploit module" also then understates: name Confluence exploitation.
  class: exploitation

#2 · 2026-11-11/confluence-dc-cve-2026-90436-apache-axis-remote-api-rce · claim 14bd1d34df · "sourcing_note: "no source reports it against Confluence, and CISA's KEV listing of 2026-11-18 names neither Confluence nor N-central and no actor""
  Same defect as the summary: https://www.rapid7.com/blog/post/etr-rapid7-detected-exploitation-of-cve-2026-90436-against-atlassian-confluence-data-center-n-able-n-central-also-exploited/ reports Rapid7 MDR detecting exploitation against Atlassian Confluence Data Center on 2026-11-13 (customer environment, POSTs to /plugins/servlet/soap-axis1/confluenceservice-v2 answered HTTP 500 followed by Bash and curl launched by the Confluence Java process). The KEV half is true (the KEV row reads "Apache Axis Unsafe Reflection Vulnerability"), the Confluence half is not. Rewrite the sourcing_note to say Rapid7 MDR is the source for the Confluence exploitation and that Atlassian's advisory itself says nothing about exploitation.
  class: exploitation

### F8 Needs more research

#3 · 2026-11-11/confluence-dc-cve-2026-90436-apache-axis-remote-api-rce · "**Detection:** "... this is an inference from the attack mechanics, not a source statement.""
  The disclaimer is now wrong and the entry misses the primary exploitation report: https://www.rapid7.com/blog/post/etr-rapid7-detected-exploitation-of-cve-2026-90436-against-atlassian-confluence-data-center-n-able-n-central-also-exploited/ gives observed Confluence telemetry (unauthenticated POSTs to /plugins/servlet/soap-axis1/confluenceservice-v2 each returning HTTP 500; Confluence's Java process launching Bash and curl as the confluence service account; hex-encoded shell commands fetched from tunnel domains; then database reads with Confluence's own credentials, Crowd API queries, an AS-REP roasting attempt against a domain controller, and a Microsoft 365 sign-in with legacy authentication roughly twelve hours in) and says to investigate exposed systems for compromise. Replace the inference with the source-stated telemetry (behaviour only, no IOCs), add the post-exploitation checks (credentials stored in Confluence, database and Crowd access, service-account sign-ins) to Detection and the Defender takeaway, and drop the "another product's embedded Axis" rationale ("because the flaw is already exploited against another product's embedded Axis").
  class: exploitation

### F9 Surface contradiction

#5 · 2026-11-11/confluence-dc-cve-2026-90436-apache-axis-remote-api-rce · claim 0e0d3cb26a · ""Rapid7's Metasploit wrap-up of 2026-12-04 adds a public exploit module for CVE-2026-90436" (record summary, section, summary, headline "now a Metasploit module")"
  (low confidence) The wrap-up lists pull request #22153 as a new module, while Rapid7's ETR post (https://www.rapid7.com/blog/post/etr-rapid7-detected-exploitation-of-cve-2026-90436-against-atlassian-confluence-data-center-n-able-n-central-also-exploited/) says "On November 17, 2026, a Metasploit exploit module was released" and, in its updates list, "November 19, 2026: ... linked the Metasploit module" with the same pull request. The two Rapid7 pages date the module differently and the section reports only the 2026-12-04 wrap-up. If the wrap-up is the merge into the framework release, say so and give the 2026-11-17 availability; if the module was public since 2026-11-17, the 2026-12-04 "adds" framing overstates what is new.
  class: date

### F11 Editorial / less-is-more flags

#7 · 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws · "title/headline "26 of 32 Rapid7-tracked flaws covered here"; section "more than the 26 covered here, and the 21 further unfixed findings are not closed by the upgrade the main analysis advises""
  "covered here" and "the main analysis" describe the entry's own composition (the check 18 pattern "tracked here", "this entry"). State the scope in the reader's terms instead, for example "26 of the 32 Rapid7-tracked Zimbra flaws named in this brief" is still self-referential, so prefer "26 of 32 Rapid7-tracked Zimbra flaws have no confirmed fix in ZCS 10.1.22" in the title and "the upgrade advised above" in the section.

### F14 Quantifier without source

#6 · 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws · claim 7e450f1b7b · ""Four of the unfixed flaws are rated 9.3: stored XSS from a resource attendee ... (CVE-2026-137834), ... (CVE-2026-137835), and two XML sanitization bypasses ... (CVE-2026-137836, CVE-2026-137837)""
  (low confidence) Read against the entry's own 26 unfixed flaws, the cited README index (https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md) also lists CVE-2026-93648 as "9.3 Critical ... No confirmed fix" (the entry's main analysis says it "has no public fix listed"), so five unfixed flaws are rated 9.3, not four. The sentence is true only of the 21 further unfixed findings; scope it ("Four of the 21 further unfixed flaws") or say five.
  class: count

### F16 Org-triage or priority miscalibration

#4 · 2026-11-11/confluence-dc-cve-2026-90436-apache-axis-remote-api-rce · "priority: notable; immediate_action: null"
  Once the Confluence exploitation in https://www.rapid7.com/blog/post/etr-rapid7-detected-exploitation-of-cve-2026-90436-against-atlassian-confluence-data-center-n-able-n-central-also-exploited/ is recorded, the entry is a pre-authentication RCE on a widely deployed on-premises product with in-the-wild compromise of a Confluence server (Rapid7 MDR, 2026-11-13), CISA KEV listing (2026-11-18, confirmed by tools/fetch_source.py cisa-kev: added 2026-11-18), a public Metasploit module, and a no-restart workaround, with Rapid7 recommending emergency remediation outside normal patching cycles. That clears the high bar (plausible constituency exposure and a decision inside 7 days beyond the regular cycle); notable understates it. The non-default Remote API setting limits exposure but did not prevent an observed compromise. Recalibrate to at least high.
  class: exploitation

### Verdict

NEEDS_FIXES (truth: 2, editorial: 2, advisory: 3)

Coverage: F8/F10: one missed primary source on a touched entry (Rapid7 ETR post on CVE-2026-90436 with MDR-observed Confluence exploitation, reported as F4/F8/F16 on the Confluence entry); no other missed angle found; KEV window dispositions (Ping pair new, Azure APIM covered) hold.
Claims: 37 in scope, 37 with a verdict row (F14 1, F4 2, ok 34)

### Findings summary (machine-readable)

```yaml
- code: F4
  category: hallucinated-fact
  entry: 2026-11-11/confluence-dc-cve-2026-90436-apache-axis-remote-api-rce
  claim_id: b8bd0d5b14
  url_or_quote: 'summary: "no source reports exploitation of Confluence, but the same flaw is exploited against N-able N-central servers that embed Axis" (the body repeats it: "no source reports exploitation of Confluence")'
  summary: 'Rapid7 ETR post https://www.rapid7.com/blog/post/etr-rapid7-detected-exploitation-of-cve-2026-90436-against-atlassian-confluence-data-center-n-able-n-central-also-exploited/ says "CVE-2026-90436 is now being actively exploited in the wild against both known affected products. On November 13, 2026, Rapid7 MDR detected exploitation of CVE-2026-90436 against Atlassian Confluence Data Center in a customer environment." (Rapid7 ETR post, JSON-LD datePublished 2026-11-16, dateModified 2026-11-19). It also says the Metasploit module was released 2026-11-17 and that CISA listed the CVE on 2026-11-18 on "evidence of active exploitation". BSI WID-SEC-2026-4427 (cited in the entry) lists this same URL under summary "Exploit" at revision 2 ("Exploit aufgenommen"), so the cited BSI bulletin points to it. The universal negative is false. Fix: add the Rapid7 ETR post as a corroborating source, state Rapid7 MDR''s observed Confluence exploitation (2026-11-13, in the body, summary and the update
    section), and drop "no source reports exploitation of Confluence" everywhere it appears (summary, body paragraph, sourcing_note). The headline "exploited in N-central, now a Metasploit module" also then understates: name Confluence exploitation.'
  class: exploitation
- code: F4
  category: hallucinated-fact
  entry: 2026-11-11/confluence-dc-cve-2026-90436-apache-axis-remote-api-rce
  claim_id: 14bd1d34df
  url_or_quote: 'sourcing_note: "no source reports it against Confluence, and CISA''s KEV listing of 2026-11-18 names neither Confluence nor N-central and no actor"'
  summary: 'Same defect as the summary: https://www.rapid7.com/blog/post/etr-rapid7-detected-exploitation-of-cve-2026-90436-against-atlassian-confluence-data-center-n-able-n-central-also-exploited/ reports Rapid7 MDR detecting exploitation against Atlassian Confluence Data Center on 2026-11-13 (customer environment, POSTs to /plugins/servlet/soap-axis1/confluenceservice-v2 answered HTTP 500 followed by Bash and curl launched by the Confluence Java process). The KEV half is true (the KEV row reads "Apache Axis Unsafe Reflection Vulnerability"), the Confluence half is not. Rewrite the sourcing_note to say Rapid7 MDR is the source for the Confluence exploitation and that Atlassian''s advisory itself says nothing about exploitation.'
  class: exploitation
- code: F8
  category: needs-more-research
  entry: 2026-11-11/confluence-dc-cve-2026-90436-apache-axis-remote-api-rce
  url_or_quote: '**Detection:** "... this is an inference from the attack mechanics, not a source statement."'
  summary: 'The disclaimer is now wrong and the entry misses the primary exploitation report: https://www.rapid7.com/blog/post/etr-rapid7-detected-exploitation-of-cve-2026-90436-against-atlassian-confluence-data-center-n-able-n-central-also-exploited/ gives observed Confluence telemetry (unauthenticated POSTs to /plugins/servlet/soap-axis1/confluenceservice-v2 each returning HTTP 500; Confluence''s Java process launching Bash and curl as the confluence service account; hex-encoded shell commands fetched from tunnel domains; then database reads with Confluence''s own credentials, Crowd API queries, an AS-REP roasting attempt against a domain controller, and a Microsoft 365 sign-in with legacy authentication roughly twelve hours in) and says to investigate exposed systems for compromise. Replace the inference with the source-stated telemetry (behaviour only, no IOCs), add the post-exploitation checks (credentials stored in Confluence, database and Crowd access, service-account sign-ins) to
    Detection and the Defender takeaway, and drop the "another product''s embedded Axis" rationale ("because the flaw is already exploited against another product''s embedded Axis").'
  class: exploitation
- code: F16
  category: org-triage
  entry: 2026-11-11/confluence-dc-cve-2026-90436-apache-axis-remote-api-rce
  url_or_quote: 'priority: notable; immediate_action: null'
  summary: 'Once the Confluence exploitation in https://www.rapid7.com/blog/post/etr-rapid7-detected-exploitation-of-cve-2026-90436-against-atlassian-confluence-data-center-n-able-n-central-also-exploited/ is recorded, the entry is a pre-authentication RCE on a widely deployed on-premises product with in-the-wild compromise of a Confluence server (Rapid7 MDR, 2026-11-13), CISA KEV listing (2026-11-18, confirmed by tools/fetch_source.py cisa-kev: added 2026-11-18), a public Metasploit module, and a no-restart workaround, with Rapid7 recommending emergency remediation outside normal patching cycles. That clears the high bar (plausible constituency exposure and a decision inside 7 days beyond the regular cycle); notable understates it. The non-default Remote API setting limits exposure but did not prevent an observed compromise. Recalibrate to at least high.'
  class: exploitation
- code: F9
  category: surface-contradiction
  entry: 2026-11-11/confluence-dc-cve-2026-90436-apache-axis-remote-api-rce
  claim_id: 0e0d3cb26a
  url_or_quote: '"Rapid7''s Metasploit wrap-up of 2026-12-04 adds a public exploit module for CVE-2026-90436" (record summary, section, summary, headline "now a Metasploit module")'
  summary: '(low confidence) The wrap-up lists pull request #22153 as a new module, while Rapid7''s ETR post (https://www.rapid7.com/blog/post/etr-rapid7-detected-exploitation-of-cve-2026-90436-against-atlassian-confluence-data-center-n-able-n-central-also-exploited/) says "On November 17, 2026, a Metasploit exploit module was released" and, in its updates list, "November 19, 2026: ... linked the Metasploit module" with the same pull request. The two Rapid7 pages date the module differently and the section reports only the 2026-12-04 wrap-up. If the wrap-up is the merge into the framework release, say so and give the 2026-11-17 availability; if the module was public since 2026-11-17, the 2026-12-04 "adds" framing overstates what is new.'
  class: date
- code: F14
  category: quantifier-without-source
  entry: 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws
  claim_id: 7e450f1b7b
  url_or_quote: '"Four of the unfixed flaws are rated 9.3: stored XSS from a resource attendee ... (CVE-2026-137834), ... (CVE-2026-137835), and two XML sanitization bypasses ... (CVE-2026-137836, CVE-2026-137837)"'
  summary: (low confidence) Read against the entry's own 26 unfixed flaws, the cited README index (https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md) also lists CVE-2026-93648 as "9.3 Critical ... No confirmed fix" (the entry's main analysis says it "has no public fix listed"), so five unfixed flaws are rated 9.3, not four. The sentence is true only of the 21 further unfixed findings; scope it ("Four of the 21 further unfixed flaws") or say five.
  class: count
- code: F11
  category: editorial-advisory
  entry: 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws
  url_or_quote: title/headline "26 of 32 Rapid7-tracked flaws covered here"; section "more than the 26 covered here, and the 21 further unfixed findings are not closed by the upgrade the main analysis advises"
  summary: '"covered here" and "the main analysis" describe the entry''s own composition (the check 18 pattern "tracked here", "this entry"). State the scope in the reader''s terms instead, for example "26 of the 32 Rapid7-tracked Zimbra flaws named in this brief" is still self-referential, so prefer "26 of 32 Rapid7-tracked Zimbra flaws have no confirmed fix in ZCS 10.1.22" in the title and "the upgrade advised above" in the section.'
```

## Retro

The scope passages for Confluence claims pointed only at Atlassian and the Rapid7 wrap-up; the contradicting source was found only because the BSI CSAF (a cited source) was read whole and its references listed.
The raw html.txt body of the tracker README was needed to count index rows; a ledger-supplied per-page row count would make count claims one call.
Change: for exploitation-status claims, have the ledger list the outbound reference URLs of cited CERT/CSAF pages so a vendor post the CERT links is checked.
