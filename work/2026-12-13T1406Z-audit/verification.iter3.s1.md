**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-13T17:28:38Z · ended_at=2026-12-13T17:54:09Z · duration_seconds=1531

## Verification report: 2026-12-13T1406Z-audit (iter3.s1, role post-fix)

### Deltas

- 7 audit report counts (Gambit 1,084/1,100, Zimbra 857 to 547, Publica 550/550, LiteLLM 1,220/1,100, NemesIIS four update records): confirmed fixed; the test counts 25/45/4/16 of the report match the test files
- 9 TYPO3 title: confirmed fixed (title now '(SA-027 Critical)'); the record summary does not name the title change (advisory)
- 10 Ivanti sourcing_note: confirmed fixed (plain provenance)
- 11 selection rule and store-wide count of 19: confirmed, 19 over-length Oct-Dec entries on the gate count, none touched by this fire
- 12 KEV source on entries: fixed on the entries of this shard that cite the feed (Citrix, Rejetto, WebDAV, Adobe, LiteLLM, StyleSmuggler, WordPress, Vates, TYPO3, React2Keys, Zimbra, Xerox, Danfoss, NemesIIS), but Lazarus CVE-2025-49113 and Gunra (s2) still cite no page naming the listing and lack the feed
- 14 Brotli labelled lines: confirmed fixed (SAP Commerce Cloud COM_CLOUD 2211-JDK21 and note 3854530 in Exposure and takeaway; analysis 549/550)
- 15 LiteLLM GHSA date: confirmed fixed (Published 2026-04-21T17:19:18Z, label and source date 2026-04-21)
- 1-3 CODESYS and 8 Bedag: not on shard s1 entries, not read

### F3 Citation does not support the claim

#6 · 2026-07-26/rapid7-exposed-webdav-delivery-lab-cve-2025-33053-clickfix · claim aca57c7713 · "Rapid7 gives no score or fix for CVE-2025-33053"
  (low confidence) Rapid7's post reproduces the operator's README: 'Microsoft patch from June 2025 MUST NOT be installed' and 'If patched, exploit fails', so Rapid7's page does mention the June 2025 patch, through the operator's own notes. It gives no score. Reword to 'Rapid7 gives no score and mentions the June 2025 patch only through the operator's README'.
  class: scope

#7 · 2026-07-26/rapid7-exposed-webdav-delivery-lab-cve-2025-33053-clickfix · claim edf89d73f6 · "Rapid7 gives no score or fix for CVE-2025-33053"
  (low confidence) The internal record summary repeats the sourcing_note clause (see claim aca57c7713); same Rapid7 passage about the June 2025 patch in the operator README. Resolve together.
  class: scope

### F4 Unsupported / hallucinated facts

#13 · docs/audits/2026-12-13-quality-audit.md · "Magnolia release notes: 6.4.12 already carries the 6.4.11-sp1 fix"
  (low confidence) The Magnolia 6.4.12 release notes say 'Magnolia 6.4.11-sp1 introduced this change, and 6.4.12 includes it' about a mail-template change and do not tie it to CVE-2026-141170. The entry's own correction states 'the 6.4.11-sp1 mail-template change'; the report row calls it 'the 6.4.11-sp1 fix', which is the framing the correction removed. Write 'mail-template change'.

### F5 Claims missing inline citation

#1 · 2026-08-12/lazarus-operation-dream-job-cve-2026-68820-afd-fudmodule · claim b4f899e76c · "cves[CVE-2025-49113].status: [exploited, patch-available, cisa-kev]"
  This fire added cisa-kev to CVE-2025-49113 but no cited page names the listing: the Check Point post, the MSRC page and the Rapid7 Patch Tuesday post carry no KEV or Known Exploited text, and the cited CISA alert of 2026-08-11 lists other CVEs only. Same defect as iteration-2 finding 12, missed by its class sweep. Add the CISA KEV JSON feed (https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) as a sources[] record dated 2026-02-20 (dateAdded) with the quote 'RoundCube Webmail Deserialization of Untrusted Data Vulnerability' (fetch_source.py cisa-kev CVE-2025-49113 prints both), or drop the tag.
  class: uncited

#2 · 2026-08-12/lazarus-operation-dream-job-cve-2026-68820-afd-fudmodule · claim 8966a9f308 · "CISA lists CVE-2025-49113 in its Known Exploited Vulnerabilities catalog, which the CVE status now records."
  The record summary states a KEV listing that no cited page of the entry carries (the cited CISA alert of 2026-08-11 does not list CVE-2025-49113). Resolves with the feed citation named in the finding on claim b4f899e76c.
  class: uncited

#3 · 2026-08-11/gunra-raas-fortios-mfa-backdoor-linux-prng-recoverable · "CISA lists CVE-2024-55591, CVE-2025-24472 in its Known Exploited Vulnerabilities catalog, which the CVE status now records."
  Found by the KEV class sweep on a shard-s2 entry (reported here because the sweep is run-wide; s2 owns the entry). This fire added cisa-kev to both CVEs, but the only CISA page cited (cybersecurity-advisories/aa26-222a) lists the CVEs without naming KEV membership, and sources[] has no catalogue feed. Add the CISA KEV JSON feed as a source with the catalogue titles as evidence quotes (CVE-2024-55591 dateAdded 2025-01-14 and CVE-2025-24472 dateAdded 2025-03-18, vulnerabilityName 'Fortinet FortiOS and FortiProxy Authentication Bypass Vulnerability', source date the later one).
  class: uncited

#4 · 2026-08-16/cve-2026-71362-adobe-commerce-customer-account-takeover · claim b70516362c · "A successful takeover typically leaves no host artefact and looks like an ordinary logged-in customer."
  No cited page says what a takeover leaves or does not leave: the Sansec post, APSB26-92 and the BleepingComputer article carry no text about host artefacts, forensics or how the session looks. The correction replaced a flat claim with a hedged one, but the hedge is still an uncited assertion about attacker traces. Cite it, or state it as the analyst's inference from the session-identity mechanism that Sansec describes, or cut the sentence.
  class: uncited

#5 · 2026-08-16/cve-2026-71362-adobe-commerce-customer-account-takeover · claim b7e5b33fb5 · "A successful takeover typically leaves no host artefact, where the analysis had said flatly that there is no file to find."
  The correction section restates the same uncited claim as the main analysis (see claim b70516362c) as its replacement text; no page cited in the section carries it. Resolve together with the body sentence.
  class: uncited

### F11 Editorial / less-is-more flags

#8 · 2026-07-10/citrixbleed-2-dragonforce-iab-kill-chain-stac3725 · "Four actions that restated the analysis's detection guidance (off-box log forwarding, the gpupdate and AppMgmt sequence, remote-management inventory, the ns.log login-failure hunt) were dropped"
  (low confidence) The internal record names four restated topics, but the body states only the ns.log login-failure hunt and the gpupdate/AppMgmt sequence; it has no off-box log forwarding or remote-management inventory guidance. Name only the topics the body carries, or the record claims a restatement that is not there.

#9 · 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november · "It now also warns that HTTP/HTTPS, once disabled, cannot be re-enabled remotely and should not be disabled on a device that runs an AAA solution or is managed remotely"
  (low confidence) This fire rewrote the 2026-11-05 section to state that same warning (cannot be re-enabled remotely, not for devices that run an AAA solution or are managed remotely), so the 2026-11-08 section's 'now also warns' repeats it as if new. Cut the sentence from the 11-08 section or drop 'now also'.

#10 · 2026-11-18/typo3-core-security-releases-2026-11-17-installer-chain · claim e36c504a22 · "fields: [... title ...]"
  (low confidence) The internal record declares the title field but its summary says nothing of the title change from '(SA-026, SA-027 Critical)' to '(SA-027 Critical)'. State the change in the record summary.

#11 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · claim 94040029f6 · "45 of the 65 bodies cities, counties and towns"
  The record summary has a dropped word ('45 of the 65 bodies are cities, counties and towns'). Infrawatch's table: Cities, counties and towns 45 entities of 65 total, so the figure is right and only the grammar is broken.

#12 · 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack · claim af4312e606 · "compromised in France and Switzerland"
  (low confidence) The title names two countries while the body and summary report compromised devices in further countries (Germany and others, per Cybersecurity Dive and SecurityWeek). Read as a complete list it understates; say 'in France, Switzerland and other countries' or drop the country list.

#14 · docs/audits/2026-12-13-quality-audit.md · "14 of the 20 tagged entries cited no page that names the listing; each now cites CISA's catalogue feed"
  (low confidence) The count does not reconcile with the store: 21 entries carry the tag, 18 entries with no cisa.gov source before this fire gained the feed, and Lazarus and Gunra still cite neither a naming page nor the feed (findings above). After those two are fixed, recount and state the number of entries that now cite the feed. The run record line 'the fourteen tagged entries that cited no page naming the listing gained CISA's catalogue feed' repeats the figure.

#15 · runs/2026-12-13/2026-12-13T1406Z-audit.md · "completed: "2026-12-13T16:17:45Z""
  (low confidence) The frontmatter completed time precedes records this fire still wrote afterwards (the Bedag update record is stamped 2026-12-13T17:23:00Z) and publish_status is pending, so the duration of 7879 s understates the fire. Restamp completed and duration at close.

### Verdict

NEEDS_FIXES (truth: 0, editorial: 5, advisory: 10)

Coverage: no missed angle found
Claims: 128 in scope, 128 with a verdict row (F3 2, F5 4, ok 121, unreadable 1)

### Findings summary (machine-readable)

```yaml
- code: F5
  category: missing-citation
  class: uncited
  entry: 2026-08-12/lazarus-operation-dream-job-cve-2026-68820-afd-fudmodule
  claim_id: b4f899e76c
  url_or_quote: "cves[CVE-2025-49113].status: [exploited, patch-available, cisa-kev]"
  summary: "This fire added cisa-kev to CVE-2025-49113 but no cited page names the listing: the Check Point post, the MSRC page and the Rapid7 Patch Tuesday post carry no KEV or Known Exploited text, and the cited CISA alert of 2026-08-11 lists other CVEs only. Same defect as iteration-2 finding 12, missed by its class sweep. Add the CISA KEV JSON feed (https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) as a sources[] record dated 2026-02-20 (dateAdded) with the quote 'RoundCube Webmail Deserialization of Untrusted Data Vulnerability' (fetch_source.py cisa-kev CVE-2025-49113 prints both), or drop the tag."
- code: F5
  category: missing-citation
  class: uncited
  entry: 2026-08-12/lazarus-operation-dream-job-cve-2026-68820-afd-fudmodule
  claim_id: 8966a9f308
  url_or_quote: "CISA lists CVE-2025-49113 in its Known Exploited Vulnerabilities catalog, which the CVE status now records."
  summary: "The record summary states a KEV listing that no cited page of the entry carries (the cited CISA alert of 2026-08-11 does not list CVE-2025-49113). Resolves with the feed citation named in the finding on claim b4f899e76c."
- code: F5
  category: missing-citation
  class: uncited
  entry: 2026-08-11/gunra-raas-fortios-mfa-backdoor-linux-prng-recoverable
  url_or_quote: "CISA lists CVE-2024-55591, CVE-2025-24472 in its Known Exploited Vulnerabilities catalog, which the CVE status now records."
  summary: "Found by the KEV class sweep on a shard-s2 entry (reported here because the sweep is run-wide; s2 owns the entry). This fire added cisa-kev to both CVEs, but the only CISA page cited (cybersecurity-advisories/aa26-222a) lists the CVEs without naming KEV membership, and sources[] has no catalogue feed. Add the CISA KEV JSON feed as a source with the catalogue titles as evidence quotes (CVE-2024-55591 dateAdded 2025-01-14 and CVE-2025-24472 dateAdded 2025-03-18, vulnerabilityName 'Fortinet FortiOS and FortiProxy Authentication Bypass Vulnerability', source date the later one)."
- code: F5
  category: missing-citation
  class: uncited
  entry: 2026-08-16/cve-2026-71362-adobe-commerce-customer-account-takeover
  claim_id: b70516362c
  url_or_quote: "A successful takeover typically leaves no host artefact and looks like an ordinary logged-in customer."
  summary: "No cited page says what a takeover leaves or does not leave: the Sansec post, APSB26-92 and the BleepingComputer article carry no text about host artefacts, forensics or how the session looks. The correction replaced a flat claim with a hedged one, but the hedge is still an uncited assertion about attacker traces. Cite it, or state it as the analyst's inference from the session-identity mechanism that Sansec describes, or cut the sentence."
- code: F5
  category: missing-citation
  class: uncited
  entry: 2026-08-16/cve-2026-71362-adobe-commerce-customer-account-takeover
  claim_id: b7e5b33fb5
  url_or_quote: "A successful takeover typically leaves no host artefact, where the analysis had said flatly that there is no file to find."
  summary: "The correction section restates the same uncited claim as the main analysis (see claim b70516362c) as its replacement text; no page cited in the section carries it. Resolve together with the body sentence."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-07-26/rapid7-exposed-webdav-delivery-lab-cve-2025-33053-clickfix
  claim_id: aca57c7713
  url_or_quote: "Rapid7 gives no score or fix for CVE-2025-33053"
  summary: "(low confidence) Rapid7's post reproduces the operator's README: 'Microsoft patch from June 2025 MUST NOT be installed' and 'If patched, exploit fails', so Rapid7's page does mention the June 2025 patch, through the operator's own notes. It gives no score. Reword to 'Rapid7 gives no score and mentions the June 2025 patch only through the operator's README'."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-07-26/rapid7-exposed-webdav-delivery-lab-cve-2025-33053-clickfix
  claim_id: edf89d73f6
  url_or_quote: "Rapid7 gives no score or fix for CVE-2025-33053"
  summary: "(low confidence) The internal record summary repeats the sourcing_note clause (see claim aca57c7713); same Rapid7 passage about the June 2025 patch in the operator README. Resolve together."
- code: F11
  category: editorial-advisory
  entry: 2026-07-10/citrixbleed-2-dragonforce-iab-kill-chain-stac3725
  url_or_quote: "Four actions that restated the analysis's detection guidance (off-box log forwarding, the gpupdate and AppMgmt sequence, remote-management inventory, the ns.log login-failure hunt) were dropped"
  summary: "(low confidence) The internal record names four restated topics, but the body states only the ns.log login-failure hunt and the gpupdate/AppMgmt sequence; it has no off-box log forwarding or remote-management inventory guidance. Name only the topics the body carries, or the record claims a restatement that is not there."
- code: F11
  category: editorial-advisory
  entry: 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november
  url_or_quote: "It now also warns that HTTP/HTTPS, once disabled, cannot be re-enabled remotely and should not be disabled on a device that runs an AAA solution or is managed remotely"
  summary: "(low confidence) This fire rewrote the 2026-11-05 section to state that same warning (cannot be re-enabled remotely, not for devices that run an AAA solution or are managed remotely), so the 2026-11-08 section's 'now also warns' repeats it as if new. Cut the sentence from the 11-08 section or drop 'now also'."
- code: F11
  category: editorial-advisory
  entry: 2026-11-18/typo3-core-security-releases-2026-11-17-installer-chain
  claim_id: e36c504a22
  url_or_quote: "fields: [... title ...]"
  summary: "(low confidence) The internal record declares the title field but its summary says nothing of the title change from '(SA-026, SA-027 Critical)' to '(SA-027 Critical)'. State the change in the record summary."
- code: F11
  category: editorial-advisory
  entry: 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
  claim_id: 94040029f6
  url_or_quote: "45 of the 65 bodies cities, counties and towns"
  summary: "The record summary has a dropped word ('45 of the 65 bodies are cities, counties and towns'). Infrawatch's table: Cities, counties and towns 45 entities of 65 total, so the figure is right and only the grammar is broken."
- code: F11
  category: editorial-advisory
  entry: 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack
  claim_id: af4312e606
  url_or_quote: "compromised in France and Switzerland"
  summary: "(low confidence) The title names two countries while the body and summary report compromised devices in further countries (Germany and others, per Cybersecurity Dive and SecurityWeek). Read as a complete list it understates; say 'in France, Switzerland and other countries' or drop the country list."
- code: F4
  category: hallucinated-fact
  entry: docs/audits/2026-12-13-quality-audit.md
  url_or_quote: "Magnolia release notes: 6.4.12 already carries the 6.4.11-sp1 fix"
  summary: "(low confidence) The Magnolia 6.4.12 release notes say 'Magnolia 6.4.11-sp1 introduced this change, and 6.4.12 includes it' about a mail-template change and do not tie it to CVE-2026-141170. The entry's own correction states 'the 6.4.11-sp1 mail-template change'; the report row calls it 'the 6.4.11-sp1 fix', which is the framing the correction removed. Write 'mail-template change'."
- code: F11
  category: editorial-advisory
  entry: docs/audits/2026-12-13-quality-audit.md
  url_or_quote: "14 of the 20 tagged entries cited no page that names the listing; each now cites CISA's catalogue feed"
  summary: "(low confidence) The count does not reconcile with the store: 21 entries carry the tag, 18 entries with no cisa.gov source before this fire gained the feed, and Lazarus and Gunra still cite neither a naming page nor the feed (findings above). After those two are fixed, recount and state the number of entries that now cite the feed. The run record line 'the fourteen tagged entries that cited no page naming the listing gained CISA's catalogue feed' repeats the figure."
- code: F11
  category: editorial-advisory
  entry: runs/2026-12-13/2026-12-13T1406Z-audit.md
  url_or_quote: "completed: \"2026-12-13T16:17:45Z\""
  summary: "(low confidence) The frontmatter completed time precedes records this fire still wrote afterwards (the Bedag update record is stamped 2026-12-13T17:23:00Z) and publish_status is pending, so the duration of 7879 s understates the fire. Restamp completed and duration at close."
```

## Retro

NCSC-CH security-hub SPA is unreadable through extract; 'fetch_source.py ncsc-csh post <id>' returned the advisory, so the scope's pages block could name that recipe for security-hub.ncsc.admin.ch URLs.
The PKZH page (pkzh.ch cyberangriff-softech) was unreachable on every transport, so one Publica claim is unreadable; claim ids that are all digits parse as integers in YAML and break a naive id comparison.
A sourcing_note's staleness is easy to misjudge against the main analysis alone: the changelog sections carry the history it describes, so check sections before calling it stale.
