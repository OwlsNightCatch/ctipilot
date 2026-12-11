**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-11T06:19:56Z · ended_at=2026-12-11T06:28:27Z · duration_seconds=511

## Verification report: 2026-12-11T0355Z-intel (iter6.s1, role post-fix)

### Deltas

- 2 (run record source-health line): confirmed fixed; the paragraph says the sweep checked 369 registered sources, sources.json holds 369 and the 2026-12-11T04:50:55Z sweep totals 363 + 2 + 4 = 369; no probe count remains in that sentence
- 3 (PLUME body 'neither standard firmware upgrades nor standard configuration resets'): confirmed fixed against the GTIG sentence 'neither standard NetScaler firmware upgrades nor standard configuration resets (`clear ns config full`) will remove FLASHHILL'
- 4 (PLUME summary 'survives standard NetScaler firmware upgrades and configuration resets'): confirmed fixed, same GTIG sentence; the SDX factory reset exception is carried in actions[0] and the Defender takeaway
- 5 (Xerox CVE-2026-109618 affected, 122.xxx limited to AltaLink 82xx/81xx and VersaLink, EC81xx on 123.xxx): confirmed fixed against XRX26-022's 16-row table (no EC81xx row); a new defect remains, the closing parenthetical credits XRX26-016 of 2026-11-06 for the 122.xxx boundary (finding on claim 2326abddd4)
- 6 (Xerox CVE-2026-109619 affected, same): same result (finding on claim a98ccd8ffc)
- 7 (Xerox section: only the Worldwide Ticketing Tool attributed to the 2026-11-13 revision): confirmed fixed; v6 diffed against v7: Ticketing Tool Affected to Remediated, review completed, WorkCentre and AltaLink C80xx/B80xx Affected to Mitigated, Fiery dates kept; Supplies Tracker no longer attributed
- 8 (Xerox record summary, same): confirmed fixed; one residual low-confidence point, 'Revision 7' is a label the PDF does not print (finding on claim e3e973ec38)

### F3 Citation does not support the claim

#1 · 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november · claim 2326abddd4 · "cves[CVE-2026-109618].affected: "... on 122.xxx builds up to 122.xxx.036.21800 ... Fiery Digital Front End (bulletin XRX26-016 of 2026-11-06)""
  The affected string ends '(bulletin XRX26-016 of 2026-11-06)', so the closing parenthetical attributes the whole list, including the clause added this fire 'AltaLink 82xx and 81xx on 122.xxx builds up to 122.xxx.036.21800' and the VersaLink 122.xxx clause, to the 2026-11-06 bulletin. Neither XRX26-016 v6 (2026-11-06) nor v7 (2026-11-13) contains the string '122.' (grep over both cached PDFs finds no match); the boundary comes from XRX26-022 (2026-12-10), whose table lists e.g. 'AltaLink C8170 122.011.036.21800 and previous'. Fix: name XRX26-022 of 2026-12-10 beside the 122.xxx clauses (or split the closing parenthetical) so the 122.xxx boundary is not credited to XRX26-016.
  class: version

#2 · 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november · claim a98ccd8ffc · "cves[CVE-2026-109619].affected: "... on 122.xxx builds up to 122.xxx.036.21800 ... Fiery Digital Front End (bulletin XRX26-016 of 2026-11-06)""
  Same defect as the CVE-2026-109618 record: The affected string ends '(bulletin XRX26-016 of 2026-11-06)', so the closing parenthetical attributes the whole list, including the clause added this fire 'AltaLink 82xx and 81xx on 122.xxx builds up to 122.xxx.036.21800' and the VersaLink 122.xxx clause, to the 2026-11-06 bulletin. Neither XRX26-016 v6 (2026-11-06) nor v7 (2026-11-13) contains the string '122.' (grep over both cached PDFs finds no match); the boundary comes from XRX26-022 (2026-12-10), whose table lists e.g. 'AltaLink C8170 122.011.036.21800 and previous'. Fix: name XRX26-022 of 2026-12-10 beside the 122.xxx clauses (or split the closing parenthetical) so the 122.xxx boundary is not credited to XRX26-016.
  class: version

#3 · 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november · claim e3e973ec38 · "record 2026-12-11T04:47:25Z summary: "Revision 7 of XRX26-016 (2026-11-13) marks the Worldwide Ticketing Tool remediated by Xerox""
  (low confidence) The 2026-11-13 PDF (https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v7.pdf) prints 'Updated: November 13, 2026' and no revision or version number; the '7' is only the file-name slug '-v7' (v6 is '-v6', 'Updated: November 6'). The adjacent numbering makes it probably right, but the page does not show a revision number: say 'Xerox's revision of 2026-11-13' (the wording the section and summary already use).
  class: revision

### F4 Unsupported / hallucinated facts

#5 · runs/2026-12-11/2026-12-11T0355Z-intel · "Published paragraph: "Three internal KEV-tag records (CVE-2026-0342, CVE-2026-136858, CVE-2026-147577)"; KEV window paragraph: "CVE-2026-0342, CVE-2026-136858 and CVE-2026-147577 (COVERED, `kev-tag` records)""
  entries/2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw.md carries this fire's record as `type: correction` with no `internal: true` (it has a reader-facing section on the SSL-decryption condition), so only CVE-2026-136858 and CVE-2026-147577 are internal KEV-tag records, as the generated facts line says ('correction 1, update 12; 2 internal'). The same paragraph's 'Ten update records' lists 10 public updates and never mentions the PAN-OS correction, so 10 + 3 = 13 only by miscounting. Fix: 'Two internal KEV-tag records (CVE-2026-136858, CVE-2026-147577) and one correction on PAN-OS CVE-2026-0342 (SSL decryption condition, KEV listing)', and drop CVE-2026-0342 from the `kev-tag` list in the KEV window paragraph.
  class: count

### F8 Needs more research

#4 · 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november · "Defender takeaway: "install the remediating releases on AltaLink 82xx and 81xx, EC81xx and VersaLink now"; actions[0]: "Install release 123.xxx.006.29800 on every Xerox AltaLink 82xx, 81xx and EC81xx and release 123.xxx.006.30100 on every VersaLink C/B415, C/B625 and C/B620""
  This fire's update is XRX26-022 (2026-12-10), which says 'This SPAR release (122.xxx.056.31800, R26 - 08) is for customers who want to stay on their current 122.xxx.xxx.xxx firmware release and do not wish to upgrade to the New General Release.' The new SPAR path appears in cves[].fixed and the section but neither the Defender takeaway nor actions[0] nor the summary names it, so an operator on 122.xxx firmware is told only to move to the 123.xxx general release. Add one clause naming SPAR 122.xxx.056.31800 (XRX26-022) as the fix for AltaLink and VersaLink devices that stay on 122.xxx.
  class: actions

### Verdict

NEEDS_FIXES (truth: 3, editorial: 1, advisory: 1)

Coverage: no missed angle found (run record read: 4 new entries, 13 updated ids, KEV window, duration 4463 s, 369-source sweep, 177 last_successful_fetch and 18 quiet increments in sources.json, both backlog expiries all match; Citrix CTX697390 is a recorded borderline drop with no exploitation or KEV listing, defensible; one run-record note is stale, see the F4 finding)
Claims: 45 in scope, 45 with a verdict row (F3 3, ok 42)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: version
  entry: 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november
  claim_id: 2326abddd4
  url_or_quote: 'cves[CVE-2026-109618].affected: "... on 122.xxx builds up to 122.xxx.036.21800 ... Fiery Digital Front End (bulletin XRX26-016 of 2026-11-06)"'
  summary: 'The affected string ends ''(bulletin XRX26-016 of 2026-11-06)'', so the closing parenthetical attributes the whole list, including the clause added this fire ''AltaLink 82xx and 81xx on 122.xxx builds up to 122.xxx.036.21800'' and the VersaLink 122.xxx clause, to the 2026-11-06 bulletin. Neither XRX26-016 v6 (2026-11-06) nor v7 (2026-11-13) contains the string ''122.'' (grep over both cached PDFs finds no match); the boundary comes from XRX26-022 (2026-12-10), whose table lists e.g. ''AltaLink C8170 122.011.036.21800 and previous''. Fix: name XRX26-022 of 2026-12-10 beside the 122.xxx clauses (or split the closing parenthetical) so the 122.xxx boundary is not credited to XRX26-016.'
- code: F3
  category: claim-not-supported
  class: version
  entry: 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november
  claim_id: a98ccd8ffc
  url_or_quote: 'cves[CVE-2026-109619].affected: "... on 122.xxx builds up to 122.xxx.036.21800 ... Fiery Digital Front End (bulletin XRX26-016 of 2026-11-06)"'
  summary: 'Same defect as the CVE-2026-109618 record: The affected string ends ''(bulletin XRX26-016 of 2026-11-06)'', so the closing parenthetical attributes the whole list, including the clause added this fire ''AltaLink 82xx and 81xx on 122.xxx builds up to 122.xxx.036.21800'' and the VersaLink 122.xxx clause, to the 2026-11-06 bulletin. Neither XRX26-016 v6 (2026-11-06) nor v7 (2026-11-13) contains the string ''122.'' (grep over both cached PDFs finds no match); the boundary comes from XRX26-022 (2026-12-10), whose table lists e.g. ''AltaLink C8170 122.011.036.21800 and previous''. Fix: name XRX26-022 of 2026-12-10 beside the 122.xxx clauses (or split the closing parenthetical) so the 122.xxx boundary is not credited to XRX26-016.'
- code: F3
  category: claim-not-supported
  class: revision
  entry: 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november
  claim_id: e3e973ec38
  url_or_quote: 'record 2026-12-11T04:47:25Z summary: "Revision 7 of XRX26-016 (2026-11-13) marks the Worldwide Ticketing Tool remediated by Xerox"'
  summary: '(low confidence) The 2026-11-13 PDF (https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v7.pdf) prints ''Updated: November 13, 2026'' and no revision or version number; the ''7'' is only the file-name slug ''-v7'' (v6 is ''-v6'', ''Updated: November 6''). The adjacent numbering makes it probably right, but the page does not show a revision number: say ''Xerox''s revision of 2026-11-13'' (the wording the section and summary already use).'
- code: F8
  category: needs-more-research
  class: actions
  entry: 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november
  claim_id: null
  url_or_quote: 'Defender takeaway: "install the remediating releases on AltaLink 82xx and 81xx, EC81xx and VersaLink now"; actions[0]: "Install release 123.xxx.006.29800 on every Xerox AltaLink 82xx, 81xx and EC81xx and release 123.xxx.006.30100 on every VersaLink C/B415, C/B625 and C/B620"'
  summary: This fire's update is XRX26-022 (2026-12-10), which says 'This SPAR release (122.xxx.056.31800, R26 - 08) is for customers who want to stay on their current 122.xxx.xxx.xxx firmware release and do not wish to upgrade to the New General Release.' The new SPAR path appears in cves[].fixed and the section but neither the Defender takeaway nor actions[0] nor the summary names it, so an operator on 122.xxx firmware is told only to move to the 123.xxx general release. Add one clause naming SPAR 122.xxx.056.31800 (XRX26-022) as the fix for AltaLink and VersaLink devices that stay on 122.xxx.
- code: F4
  category: hallucinated-fact
  class: count
  entry: runs/2026-12-11/2026-12-11T0355Z-intel
  claim_id: null
  url_or_quote: 'Published paragraph: "Three internal KEV-tag records (CVE-2026-0342, CVE-2026-136858, CVE-2026-147577)"; KEV window paragraph: "CVE-2026-0342, CVE-2026-136858 and CVE-2026-147577 (COVERED, `kev-tag` records)"'
  summary: 'entries/2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw.md carries this fire''s record as `type: correction` with no `internal: true` (it has a reader-facing section on the SSL-decryption condition), so only CVE-2026-136858 and CVE-2026-147577 are internal KEV-tag records, as the generated facts line says (''correction 1, update 12; 2 internal''). The same paragraph''s ''Ten update records'' lists 10 public updates and never mentions the PAN-OS correction, so 10 + 3 = 13 only by miscounting. Fix: ''Two internal KEV-tag records (CVE-2026-136858, CVE-2026-147577) and one correction on PAN-OS CVE-2026-0342 (SSL decryption condition, KEV listing)'', and drop CVE-2026-0342 from the `kev-tag` list in the KEV window paragraph.'
```

## Retro

The scope header counts the PAN-OS entry's changed record but the run record's prose is not in the ledger, so a stale note like 'Three internal KEV-tag records' is only caught by cross-reading the entries; a ledger row per run-record count sentence would make it a scope claim.
A cached PDF body prints with newlines between tokens; a normalised one-line view in the pages block would save the whitespace re-flow before reading a version table.
none beyond that
