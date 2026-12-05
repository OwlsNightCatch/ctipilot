**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-05T05:06:58Z · ended_at=2026-12-05T05:14:38Z · duration_seconds=460

## Verification report: 2026-12-05T0355Z-intel (iter1.s1, role first)

### F3 Citation does not support the claim

#3 · 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws · claim d12978867c · "summary: "while BSI, NCSC-NL and CERT-FR scope the further ids differently""
  BSI WID-SEC-2026-4985 gives every further id product_status last_affected T064491 = "Synacor Zimbra <=10.1.22", the same reach as Rapid7's tracker, so BSI does not differ; CERT-FR CERTFR-2026-AVI-1675 references CVE-2026-113425, 118899, 123007, 123633, 66911, 66912, 93641, 93642, 93643, 93647, 97629 and none of CVE-2026-137834 to 137857. Only the CNA record (EUVD, through 10.1.21) and NCSC-NL ("10.1.0 tot en met 10.1.21") scope the further ids differently. Name NCSC-NL and the CNA record only.
  class: scope

#4 · 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws · claim 61b3ca6e4a · "sourcing_note: "BSI, NCSC-NL and CERT-FR restate the further ids with version scopes that differ from Rapid7's reading of ZCS 10.1.22.""
  BSI lists "<=10.1.22" as last affected (agrees with Rapid7) and CERT-FR lists none of the further ids (its CVE references are 113425, 118899, 123007, 123633, 66911, 66912, 93641, 93642, 93643, 93647, 97629). Only NCSC-NL restates them with a differing scope (through 10.1.21). Narrow the sentence to NCSC-NL and the CNA record.
  class: scope

#5 · 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws · claim 5f4721494f · "updates[0].summary: "BSI, NCSC-NL and CERT-FR roll the further ids up with version scopes that differ from Rapid7's.""
  Same defect in the changelog record: BSI's last_affected is "<=10.1.22" (no difference) and CERT-FR does not list the further ids. The section itself states BSI only as aggregate severity "kritisch", so the record summary also says more than the section (check 10d). Rewrite to name NCSC-NL and the CNA record.
  class: scope

#7 · 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws · claim 6f3d52f13c · "(low confidence) "([Rapid7 tracker, 2026-12-03](https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md))"; sources[] date "2026-12-03""
  (low confidence) The README prints no date (the sourcing_note admits it) and 2026-12-03 is borrowed from the EUVD record. The tracker's own CHANGELOG.md (https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/CHANGELOG.md) says under 2026-12-02 "Published the remaining April and August vulnerability analyses, PoCs and attack chains" and under 2026-12-03 only "Aligned CVE-2026-93630 and CVE-2026-137855 at CVSS 4.3". For a living undated page the clause could name the read date ("as read 2026-12-05") instead of a publication date the page does not carry. Advisory.
  class: date

### F4 Unsupported / hallucinated facts

#10 · runs/2026-12-05/2026-12-05T0355Z-intel · "Fire summary: "four changelog records (Zimbra batch of Rapid7 CNA records and modules, ..."; Coverage gaps: "four sources returned navigation shells or login walls (listed in the fetch failures)""
  The Zimbra record (fields title, headline, summary, techniques, cves, sources, sourcing_note, body) and its section mention no Metasploit module, so "and modules" does not describe it (the module wrap-up was read but not recorded). The fetch_failures list holds bfv (transport reset) plus three others: one login wall (Ping), one empty body (maerkibaumann.ch) and one navigation shell (tio.ch), so "four sources returned navigation shells or login walls" overcounts and mislabels. Correct both notes.

### F8 Needs more research

#8 · 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws · "Exposure: "self-hosted ZCS 10.1.x with the Classic or Modern client."; Detection: calendar fields, loginAs ACEs and Sieve rules; Defender takeaway: "upgrade to the latest supported release as Rapid7 advises""
  The update adds 21 unfixed flaws (a chosen-password global administrator via CVE-2026-137848, app-password minting via CVE-2026-137844, pre-auth DoS in GraphQL and AutoDiscover, Standard HTML client XSS, Ubuntu root escalations) but Exposure, Detection and the takeaway still describe only the original nine, so Exposure is now too narrow and the takeaway implies upgrading is sufficient. The tracker's per-CVE pages carry the missing material, e.g. vulnerabilities/CVE-2026-137848.md: "The attacker needs a delegated-administrator account with archive-management authority ... and direct HTTPS/7071 access to admin SOAP" and "Compare newly created global administrators with approved accounts and preceding archive operations" (hunt in detections/administration.md). Add an exposure discriminator and the per-CVE detection to the update section.

### F10 Missed angles

#9 · 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws · "Tracker README index rows with "No confirmed fix" absent from the store: CVE-2026-93630 to CVE-2026-93640 (eleven ids), CVE-2026-50056, CVE-2026-50057, CVE-2026-93644, CVE-2026-93645, CVE-2026-115785, CVE-2026-115786 and "Shared-file owner XSS" (18 rows)"
  coverage_lookup shows NO MATCH for CVE-2026-93639 (8.7 delegated-admin bypass serving attacker HTML on the Zimbra origin), CVE-2026-93631 (7.1 OAuth account-linking CSRF), CVE-2026-50056, CVE-2026-50057, CVE-2026-93640, CVE-2026-93645 (7.8 local root), CVE-2026-93638, CVE-2026-115785. These 18 unfixed rows sit in the same index, BSI WID-SEC-2026-4985 and NCSC-NL NCSC-2026-0531 roll them up, and the entry fixes its scope at CVE-2026-137834 to 137857. Suggested search: Rapid7 Zimbra vulnerability tracker CVE-2026-93639 CVE-2026-50056 no confirmed fix ZCS 10.1.22. Either cover them or word the title and headline so they do not read as the whole set.

### F13 Analytical link as fact

#6 · 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws · claim cbda515c0d · "body update section: "The sources differ on scope. ... CERT-FR lists versions before 10.1.22 as affected (translated from French) (...), while Rapid7's tracker lists 10.1.22 as affected and unfixed""
  CERT-FR's "Zimbra Collaboration versions antérieures à 10.1.22" is the affected-systems line of its roll-up of the vendor bulletin of 02 December; the page references no CVE-2026-1378xx id (only 113425, 118899, 123007, 123633, 66911, 66912, 93641, 93642, 93643, 93647, 97629), so it is not a statement about the 21 further unfixed flaws and the juxtaposition asserts a conflict no page states. Drop the CERT-FR clause from the scope disagreement or say it concerns the vendor bulletin, not these ids. The CERT-FR fact itself (claim 3d67f33e25) is accurate.
  class: scope

### F14 Quantifier without source

#1 · 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws · claim ec15834bd1 · "title: "Zimbra Collaboration Suite: 32 Rapid7-documented flaws in calendar handling, web-client XSS, delegation and admin roles, 26 with no confirmed fix in ZCS 10.1.22""
  No cited page states 32 or 26. The cited tracker README (https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md) index table lists 60 rows, 44 of them "No confirmed fix" (besides CVE-2026-93643 conditional); it ends "Fixed findings are ordered by patch release, followed by findings without a complete confirmed fix". 32 is only the entry's own 9 + 23 ids. Title reads as a Rapid7 total; scope it ("32 of the tracker's findings covered here") or restate from the index.
  class: count

#2 · 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws · claim b8f42fae44 · "headline: "Zimbra: 26 of 32 Rapid7 flaws unfixed in ZCS 10.1.22; hunt loginAs grants after upgrading""
  Same count problem as the title: the tracker index (https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md) lists 44 findings with "No confirmed fix" out of 60 rows (e.g. CVE-2026-93639 8.7, CVE-2026-50056/50057/93640/93645 7.8 root escalations, CVE-2026-93631 7.1), so "26 of 32 Rapid7 flaws unfixed" understates what the cited page says. Scope the numerator and denominator to the flaws this entry covers or use the index totals.
  class: count

### Verdict

NEEDS_FIXES (truth: 7, editorial: 2, advisory: 1)

Coverage: F10 count 1 (18 unfixed Rapid7 tracker rows outside the entry and the store); no other missed angle found; two web searches for in-window KEV and Swiss public-sector incidents returned nothing newer than the run covered
Claims: 42 in scope, 42 with a verdict row (F13 1, F14 2, F3 4, ok 35)

### Findings summary (machine-readable)

```yaml
- code: F14
  category: quantifier-without-source
  class: count
  entry: 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws
  claim_id: ec15834bd1
  url_or_quote: 'title: "Zimbra Collaboration Suite: 32 Rapid7-documented flaws in calendar handling, web-client XSS, delegation and admin roles, 26 with no confirmed fix in ZCS 10.1.22"'
  summary: No cited page states 32 or 26. The cited tracker README (https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md) index table lists 60 rows, 44 of them "No confirmed fix" (besides CVE-2026-93643 conditional); it ends "Fixed findings are ordered by patch release, followed by findings without a complete confirmed fix". 32 is only the entry's own 9 + 23 ids. Title reads as a Rapid7 total; scope it ("32 of the tracker's findings covered here") or restate from the index.
- code: F14
  category: quantifier-without-source
  class: count
  entry: 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws
  claim_id: b8f42fae44
  url_or_quote: 'headline: "Zimbra: 26 of 32 Rapid7 flaws unfixed in ZCS 10.1.22; hunt loginAs grants after upgrading"'
  summary: 'Same count problem as the title: the tracker index (https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md) lists 44 findings with "No confirmed fix" out of 60 rows (e.g. CVE-2026-93639 8.7, CVE-2026-50056/50057/93640/93645 7.8 root escalations, CVE-2026-93631 7.1), so "26 of 32 Rapid7 flaws unfixed" understates what the cited page says. Scope the numerator and denominator to the flaws this entry covers or use the index totals.'
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws
  claim_id: d12978867c
  url_or_quote: 'summary: "while BSI, NCSC-NL and CERT-FR scope the further ids differently"'
  summary: BSI WID-SEC-2026-4985 gives every further id product_status last_affected T064491 = "Synacor Zimbra <=10.1.22", the same reach as Rapid7's tracker, so BSI does not differ; CERT-FR CERTFR-2026-AVI-1675 references CVE-2026-113425, 118899, 123007, 123633, 66911, 66912, 93641, 93642, 93643, 93647, 97629 and none of CVE-2026-137834 to 137857. Only the CNA record (EUVD, through 10.1.21) and NCSC-NL ("10.1.0 tot en met 10.1.21") scope the further ids differently. Name NCSC-NL and the CNA record only.
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws
  claim_id: 61b3ca6e4a
  url_or_quote: 'sourcing_note: "BSI, NCSC-NL and CERT-FR restate the further ids with version scopes that differ from Rapid7''s reading of ZCS 10.1.22."'
  summary: BSI lists "<=10.1.22" as last affected (agrees with Rapid7) and CERT-FR lists none of the further ids (its CVE references are 113425, 118899, 123007, 123633, 66911, 66912, 93641, 93642, 93643, 93647, 97629). Only NCSC-NL restates them with a differing scope (through 10.1.21). Narrow the sentence to NCSC-NL and the CNA record.
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws
  claim_id: 5f4721494f
  url_or_quote: 'updates[0].summary: "BSI, NCSC-NL and CERT-FR roll the further ids up with version scopes that differ from Rapid7''s."'
  summary: 'Same defect in the changelog record: BSI''s last_affected is "<=10.1.22" (no difference) and CERT-FR does not list the further ids. The section itself states BSI only as aggregate severity "kritisch", so the record summary also says more than the section (check 10d). Rewrite to name NCSC-NL and the CNA record.'
- code: F13
  category: analytical-link-as-fact
  class: scope
  entry: 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws
  claim_id: cbda515c0d
  url_or_quote: 'body update section: "The sources differ on scope. ... CERT-FR lists versions before 10.1.22 as affected (translated from French) (...), while Rapid7''s tracker lists 10.1.22 as affected and unfixed"'
  summary: CERT-FR's "Zimbra Collaboration versions antérieures à 10.1.22" is the affected-systems line of its roll-up of the vendor bulletin of 02 December; the page references no CVE-2026-1378xx id (only 113425, 118899, 123007, 123633, 66911, 66912, 93641, 93642, 93643, 93647, 97629), so it is not a statement about the 21 further unfixed flaws and the juxtaposition asserts a conflict no page states. Drop the CERT-FR clause from the scope disagreement or say it concerns the vendor bulletin, not these ids. The CERT-FR fact itself (claim 3d67f33e25) is accurate.
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws
  claim_id: 6f3d52f13c
  url_or_quote: (low confidence) "([Rapid7 tracker, 2026-12-03](https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md))"; sources[] date "2026-12-03"
  summary: (low confidence) The README prints no date (the sourcing_note admits it) and 2026-12-03 is borrowed from the EUVD record. The tracker's own CHANGELOG.md (https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/CHANGELOG.md) says under 2026-12-02 "Published the remaining April and August vulnerability analyses, PoCs and attack chains" and under 2026-12-03 only "Aligned CVE-2026-93630 and CVE-2026-137855 at CVSS 4.3". For a living undated page the clause could name the read date ("as read 2026-12-05") instead of a publication date the page does not carry. Advisory.
- code: F8
  category: needs-more-research
  entry: 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws
  url_or_quote: 'Exposure: "self-hosted ZCS 10.1.x with the Classic or Modern client."; Detection: calendar fields, loginAs ACEs and Sieve rules; Defender takeaway: "upgrade to the latest supported release as Rapid7 advises"'
  summary: 'The update adds 21 unfixed flaws (a chosen-password global administrator via CVE-2026-137848, app-password minting via CVE-2026-137844, pre-auth DoS in GraphQL and AutoDiscover, Standard HTML client XSS, Ubuntu root escalations) but Exposure, Detection and the takeaway still describe only the original nine, so Exposure is now too narrow and the takeaway implies upgrading is sufficient. The tracker''s per-CVE pages carry the missing material, e.g. vulnerabilities/CVE-2026-137848.md: "The attacker needs a delegated-administrator account with archive-management authority ... and direct HTTPS/7071 access to admin SOAP" and "Compare newly created global administrators with approved accounts and preceding archive operations" (hunt in detections/administration.md). Add an exposure discriminator and the per-CVE detection to the update section.'
- code: F10
  category: missed-angle
  entry: 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws
  url_or_quote: 'Tracker README index rows with "No confirmed fix" absent from the store: CVE-2026-93630 to CVE-2026-93640 (eleven ids), CVE-2026-50056, CVE-2026-50057, CVE-2026-93644, CVE-2026-93645, CVE-2026-115785, CVE-2026-115786 and "Shared-file owner XSS" (18 rows)'
  summary: 'coverage_lookup shows NO MATCH for CVE-2026-93639 (8.7 delegated-admin bypass serving attacker HTML on the Zimbra origin), CVE-2026-93631 (7.1 OAuth account-linking CSRF), CVE-2026-50056, CVE-2026-50057, CVE-2026-93640, CVE-2026-93645 (7.8 local root), CVE-2026-93638, CVE-2026-115785. These 18 unfixed rows sit in the same index, BSI WID-SEC-2026-4985 and NCSC-NL NCSC-2026-0531 roll them up, and the entry fixes its scope at CVE-2026-137834 to 137857. Suggested search: Rapid7 Zimbra vulnerability tracker CVE-2026-93639 CVE-2026-50056 no confirmed fix ZCS 10.1.22. Either cover them or word the title and headline so they do not read as the whole set.'
- code: F4
  category: hallucinated-fact
  entry: runs/2026-12-05/2026-12-05T0355Z-intel
  url_or_quote: 'Fire summary: "four changelog records (Zimbra batch of Rapid7 CNA records and modules, ..."; Coverage gaps: "four sources returned navigation shells or login walls (listed in the fetch failures)"'
  summary: 'The Zimbra record (fields title, headline, summary, techniques, cves, sources, sourcing_note, body) and its section mention no Metasploit module, so "and modules" does not describe it (the module wrap-up was read but not recorded). The fetch_failures list holds bfv (transport reset) plus three others: one login wall (Ping), one empty body (maerkibaumann.ch) and one navigation shell (tio.ch), so "four sources returned navigation shells or login walls" overcounts and mislabels. Correct both notes.'
```

## Retro

The scope listed every cves[] row with a README passage but the tracker index is one table: parsing it once with a script answered 25 claims and exposed the 60-row total that no passage showed.
The cached README extract drops the intro and the first table rows; the raw html.txt body was needed for the full index and the Metasploit list.
Change: have the ledger add a per-page row count for index pages so a count claim in a title can be checked against the page total.
