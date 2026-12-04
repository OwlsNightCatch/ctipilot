**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-04T04:48:40Z · ended_at=2026-12-04T04:56:38Z · duration_seconds=478

## Verification report: 2026-12-04T0355Z-intel (iter2.s1, role post-fix)

### Deltas

- 1 (Zimbra date): confirmed fixed. The 93643 page prints publication_date 2026-09-25 and is dated so; the commits page prints Commits on Dec 2, 2026 with the Publish April and August findings commit and is cited for 2026-12-02.
- 2 (Zimbra only source): confirmed fixed. sourcing_note names the release notes (read, Release Date Sept 24, 2026) and the CVE record. The fix brought a new defect: release notes carry no CVE id (see F13 findings).
- 3 (Zimbra F9 contradiction): fixed in substance, body now sets the CVE-record and release-notes fix against Rapid7's incomplete-fix finding with as-of 2026-12-04; residual F13 on the summary and cves[].fixed wording.
- 4 (Zimbra cvss/CNA split): confirmed fixed, each CVE cited to its own page (cna Rapid7, 9.8 on both).
- 5 (Zimbra both flaws): confirmed fixed, prerequisite clauses cited per CVE.
- 6 (Zimbra version bounds): confirmed fixed, 10.1.16 through 10.1.20 and through 10.1.22 match the pages.
- 7 (Zimbra action): confirmed fixed, docbuilder block removed from actions[0] and kept in the takeaway; the one action is concrete.
- 8 (Zimbra Detection): confirmed fixed, libpthread.so.0 absent in stock, x2t and both request routes are on the cited pages.
- 9 (Zimbra as-of): confirmed fixed, as of 2026-12-04 appears in summary, cves[].fixed and body.
- 10 (TeamCity watchTowr clause): confirmed fixed, JetBrains clause restored, watchTowr clause cited to watchTowr.
- 11 (TeamCity priority): confirmed fixed, priority high with priority in the record fields and the run-record note updated; a defensible calibration (exploitation attempts from a honeypot, default configuration, pre-auth, patch available).
- 12 (TeamCity F14 scope): confirmed fixed, record summary says network reach, a guessed valid agent ID and no account, all on the watchTowr page.
- 13 (TeamCity F11 narration): partly fixed, the narrating sentence was replaced by another metadata sentence on priority and action, F11 advisory raised.
- 14 (Acquia F10, declined): agreed, not re-raised; no Swiss or European customer is evidenced and the borderline-drop line carries a reopen condition.

### F3 Citation does not support the claim

#3 · 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve · claim 1bba906333 · "10.1.21 makes the converter directory non-writable for zimbra, extended permission repair restores write access, and its exploits also succeeded on a vendor-upgraded 10.1.22 installation whose converter directory stayed writable"
  The CVE-2026-93643 page hedges both halves. It says 10.1.21 "normally makes the demonstrated `$ORIGIN` library destination non-writable by `zimbra`" (the tracker row says "10.1.21 normally blocks the loader write"), and the 10.1.22 result is "Both public-document-to-root operators also succeeded on a vendor-upgraded 10.1.22 installation where the converter directory remained writable", which names the root-chain operators, not this flaw's exploits. The entry drops "normally" and turns the operators into "its exploits". Restore "normally" and name Rapid7's two public-document-to-root operators.
  class: modality

#8 · 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve · claim d748ecf79d · "the CVE record names 10.1.21 as fixed, which Rapid7 disputes for CVE-2026-93643"
  (low confidence) The 93643 page says "The published CVE record identifies 10.1.21 as fixed" and concludes "a complete fixed release is not established"; it never says Rapid7 disputes the record, and the page lists Rapid7 as the record's CNA (cna | Rapid7). "Disputes" is the entry's characterisation. "Which Rapid7's tracker does not confirm as complete" would carry the page's words.
  class: modality

### F8 Needs more research

#5 · 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve · "**Exposure:** self-hosted ZCS with Document Editing and the public /zdocument proxy enabled ... Below 10.1.21, where an upgrade must wait, Rapid7 advises blocking /zdocument/<server-id>/docbuilder before the catch-all proxy"
  The cited CVE-2026-93646 page carries two supported specifics that dropped out: "The editor tokens used by both routes have no expiry claim" and, in the same sentence block as the quoted advice, "If Document Editing is disabled, also verify that previously issued editor tokens can no longer reach the document-service handlers." The entry gates Exposure on Document Editing being enabled and quotes only the first half of Rapid7's operator advice, so a defender can read "disable Document Editing" as closing the exposure. Add the token-lifetime point and the verification step to the Defender takeaway (https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93646.md).

### F11 Editorial / less-is-more flags

#6 · 2026-12-02/jetbrains-teamcity-on-premises-cve-2026-136858 · claim 16aefe8b29 · "the attacker needs network reach and a guessed valid agent ID, and no account. The entry moves to high priority with the log check and credential rotation in its action."
  The record summary states two things the 2026-12-04T04:26:50Z section does not: "no account" (the section mentions only the guessed agent ID) and the priority and action change, which narrates the entry's own metadata. The iteration-1 fix swapped one metadata sentence for another. Trim the record summary to the exploitation observation and the JetBrains contrast, or add the account point to the section; leave priority and action edits out.

#7 · 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve · "techniques: [T1190]"
  (low confidence) The CVE-2026-93646 page describes planting "a previously absent `libpthread.so.0` beside OnlyOffice's `x2t` converter" that is loaded through the converter's library search path, a clearly described loader-hijack behaviour with no id. T1574.006 (Dynamic Linker Hijacking, resolved with attack_data.py) may fit; the mapping of an $ORIGIN search-path plant to it is arguable.

### F13 Analytical link as fact

#1 · 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve · claim 78c26a1c60 · "although the CVE record and Zimbra's release notes name 10.1.21 as the fix (summary); cited https://wiki.zimbra.com/wiki/Zimbra_Releases/10.1.21"
  Zimbra's 10.1.21 release notes carry no CVE id: they say "Fixed a security issue in the OnlyOffice document editing integration that could allow unauthorized file writes and remote code execution under specific conditions" and a separate "server-side JavaScript injection" line, and the entry's own sourcing_note says they "list OnlyOffice fixes without CVE ids". No cited page ties either line to CVE-2026-93643 (the 93643 page cites only "The published CVE record identifies 10.1.21 as fixed"). The summary therefore states a Zimbra naming of 10.1.21 as the fix for CVE-2026-93643 that no page makes. Say "the CVE record names 10.1.21 as the fix and Zimbra's 10.1.21 release notes list an unnumbered OnlyOffice file-write and RCE fix".
  class: fix

#2 · 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve · claim 582e7c6513 · "cves[CVE-2026-93643].fixed: No complete confirmed fix as of 2026-12-04 (Rapid7 tracker); the CVE record and Zimbra's release notes name 10.1.21"
  Same link as the summary: Zimbra's release notes (https://wiki.zimbra.com/wiki/Zimbra_Releases/10.1.21) name no CVE id, so they do not "name 10.1.21" as the fix for CVE-2026-93643; only the CVE record does, as relayed by the Rapid7 page. Reword to the CVE record alone, or to "Zimbra's release notes list an unnumbered OnlyOffice fix".
  class: fix

### F14 Quantifier without source

#4 · 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve · claim 6a8a9a6156 · "Two flaws sit in the OnlyOffice document service that Zimbra exposes through its public /zdocument proxy"
  The tracker lists a third flaw in the same service. https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93644.md (CVSS 5.3, "fixed_versions | No public fix", ZCS 10.1.16 through 10.1.22) says "Zimbra exposes OnlyOffice's `/downloadas` conversion handler through public HTTPS" and "OnlyOffice/Document Editing and the public `/zdocument` proxy must be enabled", using the same editor-token routes. Neither cited page says only two flaws sit there. Say "Two critical flaws" (or "the two 9.8-rated flaws") and either mention CVE-2026-93644 as an unfixed sibling or leave the count out; the summary's "lists two OnlyOffice document-service flaws" needs the same bound.
  class: count

### Verdict

NEEDS_FIXES (truth: 4, editorial: 1, advisory: 3)

Coverage: no missed angle found (Acquia and Django4Shell CVE-2026-124827 were considered: neither clears the bar without exploitation or a Swiss link; Rapid7 part 3 of the Zimbra series is previewed on part 1 but no link or post is live)
Claims: 37 in scope, 37 with a verdict row (F13 2, F14 1, F3 2, ok 32)

### Findings summary (machine-readable)

```yaml
- code: F13
  category: analytical-link-as-fact
  class: fix
  entry: 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve
  claim_id: 78c26a1c60
  url_or_quote: "although the CVE record and Zimbra's release notes name 10.1.21 as the fix (summary); cited https://wiki.zimbra.com/wiki/Zimbra_Releases/10.1.21"
  summary: >-
    Zimbra's 10.1.21 release notes carry no CVE id: they say "Fixed a security issue in the OnlyOffice document editing integration that could allow unauthorized file writes and remote code execution under specific conditions" and a separate "server-side JavaScript injection" line, and the entry's own sourcing_note says they "list OnlyOffice fixes without CVE ids". No cited page ties either line to CVE-2026-93643 (the 93643 page cites only "The published CVE record identifies 10.1.21 as fixed"). The summary therefore states a Zimbra naming of 10.1.21 as the fix for CVE-2026-93643 that no page makes. Say "the CVE record names 10.1.21 as the fix and Zimbra's 10.1.21 release notes list an unnumbered OnlyOffice file-write and RCE fix".
- code: F13
  category: analytical-link-as-fact
  class: fix
  entry: 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve
  claim_id: 582e7c6513
  url_or_quote: "cves[CVE-2026-93643].fixed: No complete confirmed fix as of 2026-12-04 (Rapid7 tracker); the CVE record and Zimbra's release notes name 10.1.21"
  summary: >-
    Same link as the summary: Zimbra's release notes (https://wiki.zimbra.com/wiki/Zimbra_Releases/10.1.21) name no CVE id, so they do not "name 10.1.21" as the fix for CVE-2026-93643; only the CVE record does, as relayed by the Rapid7 page. Reword to the CVE record alone, or to "Zimbra's release notes list an unnumbered OnlyOffice fix".
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve
  claim_id: 1bba906333
  url_or_quote: "10.1.21 makes the converter directory non-writable for zimbra, extended permission repair restores write access, and its exploits also succeeded on a vendor-upgraded 10.1.22 installation whose converter directory stayed writable"
  summary: >-
    The CVE-2026-93643 page hedges both halves. It says 10.1.21 "normally makes the demonstrated `$ORIGIN` library destination non-writable by `zimbra`" (the tracker row says "10.1.21 normally blocks the loader write"), and the 10.1.22 result is "Both public-document-to-root operators also succeeded on a vendor-upgraded 10.1.22 installation where the converter directory remained writable", which names the root-chain operators, not this flaw's exploits. The entry drops "normally" and turns the operators into "its exploits". Restore "normally" and name Rapid7's two public-document-to-root operators.
- code: F14
  category: quantifier-without-source
  class: count
  entry: 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve
  claim_id: 6a8a9a6156
  url_or_quote: "Two flaws sit in the OnlyOffice document service that Zimbra exposes through its public /zdocument proxy"
  summary: >-
    The tracker lists a third flaw in the same service. https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93644.md (CVSS 5.3, "fixed_versions | No public fix", ZCS 10.1.16 through 10.1.22) says "Zimbra exposes OnlyOffice's `/downloadas` conversion handler through public HTTPS" and "OnlyOffice/Document Editing and the public `/zdocument` proxy must be enabled", using the same editor-token routes. Neither cited page says only two flaws sit there. Say "Two critical flaws" (or "the two 9.8-rated flaws") and either mention CVE-2026-93644 as an unfixed sibling or leave the count out; the summary's "lists two OnlyOffice document-service flaws" needs the same bound.
- code: F8
  category: needs-more-research
  entry: 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve
  url_or_quote: "**Exposure:** self-hosted ZCS with Document Editing and the public /zdocument proxy enabled ... Below 10.1.21, where an upgrade must wait, Rapid7 advises blocking /zdocument/<server-id>/docbuilder before the catch-all proxy"
  summary: >-
    The cited CVE-2026-93646 page carries two supported specifics that dropped out: "The editor tokens used by both routes have no expiry claim" and, in the same sentence block as the quoted advice, "If Document Editing is disabled, also verify that previously issued editor tokens can no longer reach the document-service handlers." The entry gates Exposure on Document Editing being enabled and quotes only the first half of Rapid7's operator advice, so a defender can read "disable Document Editing" as closing the exposure. Add the token-lifetime point and the verification step to the Defender takeaway (https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93646.md).
- code: F11
  category: editorial-advisory
  entry: 2026-12-02/jetbrains-teamcity-on-premises-cve-2026-136858
  claim_id: 16aefe8b29
  url_or_quote: "the attacker needs network reach and a guessed valid agent ID, and no account. The entry moves to high priority with the log check and credential rotation in its action."
  summary: >-
    The record summary states two things the 2026-12-04T04:26:50Z section does not: "no account" (the section mentions only the guessed agent ID) and the priority and action change, which narrates the entry's own metadata. The iteration-1 fix swapped one metadata sentence for another. Trim the record summary to the exploitation observation and the JetBrains contrast, or add the account point to the section; leave priority and action edits out.
- code: F11
  category: editorial-advisory
  entry: 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve
  url_or_quote: "techniques: [T1190]"
  summary: >-
    (low confidence) The CVE-2026-93646 page describes planting "a previously absent `libpthread.so.0` beside OnlyOffice's `x2t` converter" that is loaded through the converter's library search path, a clearly described loader-hijack behaviour with no id. T1574.006 (Dynamic Linker Hijacking, resolved with attack_data.py) may fit; the mapping of an $ORIGIN search-path plant to it is arguable.
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve
  claim_id: d748ecf79d
  url_or_quote: "the CVE record names 10.1.21 as fixed, which Rapid7 disputes for CVE-2026-93643"
  summary: >-
    (low confidence) The 93643 page says "The published CVE record identifies 10.1.21 as fixed" and concludes "a complete fixed release is not established"; it never says Rapid7 disputes the record, and the page lists Rapid7 as the record's CNA (cna | Rapid7). "Disputes" is the entry's characterisation. "Which Rapid7's tracker does not confirm as complete" would carry the page's words.
```

## Retro

The scope walk was cheap: pages grouped by file and the cached bodies carried every passage; the one extra read cost was CVE-2026-93644, found only because the tracker root lists a third OnlyOffice-service flaw.
Claim passages for the Zimbra CVE pages often start mid-table; a scope row that also prints the page's affected_versions and fixed_versions lines would save a grep.
none
