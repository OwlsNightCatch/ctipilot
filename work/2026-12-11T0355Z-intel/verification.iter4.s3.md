**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-11T05:59:43Z · ended_at=2026-12-11T06:07:02Z · duration_seconds=439

## Verification report: 2026-12-11T0355Z-intel (iter4.s3, role post-fix)

### Deltas

- 1 (Xerox summary, XRX26-016 'affected' label): fix confirmed. Summary now says the WorkCentre and AltaLink C80xx/B80xx rows are 'mitigated, not fixed' and v7 labels them Mitigated; section and record summary name the relabel. Residual: the section clause cites only v7 for 'from Affected' (new F3 on 648ec54da1).
- 7 (DGFiP priority): declined as recorded; priority still high, restated as a low-confidence F16.
- 9 (Vapor Panda record summary): confirmed fixed, the telecommunications provider and the North America government entity are now separate clauses and match the 2026-12-10 post.
- 10 (Vapor Panda 'no deployment directly observed'): confirmed fixed, matches 'no deployment was directly observed' in the Cobalt Strike row.
- 15 (Vapor Panda sourcing_note): confirmed fixed, 'Two reports from a single vendor' and the record's fields list now includes sourcing_note.

### F3 Citation does not support the claim

#1 · 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november · claim ec9a36df3b · "cves[CVE-2026-109618].affected: 'Xerox AltaLink 82xx and 81xx and EC81xx before release 123.xxx.006.29800; VersaLink C/B415, C/B625 and C/B620 before release 123.xxx.006.30100; ...'"
  XRX26-022 (https://security.business.xerox.com/wp-content/uploads/2026/12/Xerox-Security-Bulletin-XRX26-022-SPAR-Release-122.xxx_.056.31800-R26-08-Fixes-PHP2Shell-.pdf) lists per model 'AltaLink C8270 | 122.040.036.21800 and previous | 122.040.056.31800 (R26-08 SPAR) and later' and 'VersaLink B625 | 122.025.036.21800 and previous | 122.025.056.31800 (R26-08 SPAR) and later'. A device on SPAR 122.xxx.056.31800 is fixed yet sits 'before release 123.xxx.006.29800', so the unbranched boundary marks patched 122 builds as affected. The `fixed` field gained the SPAR branch in this fire, `affected` was not brought into line. State the boundary per branch (122.xxx builds up to 122.xxx.036.21800, 123.xxx builds before 123.xxx.006.29800 or 30100).
  class: version

#2 · 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november · claim 2a02d54514 · "cves[CVE-2026-109619].affected: 'Xerox AltaLink 82xx and 81xx and EC81xx before release 123.xxx.006.29800; VersaLink C/B415, C/B625 and C/B620 before release 123.xxx.006.30100; ...'"
  Same defect as the CVE-2026-109618 record: XRX26-022 gives '122.040.036.21800 and previous' as affected and '122.040.056.31800 (R26-08 SPAR) and later' as fixed, so 'before release 123.xxx.006.29800' over-reaches onto fixed 122.xxx SPAR builds. Apply the same per-branch boundary to both cves[] records.
  class: version

#3 · 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november · claim 648ec54da1 · "relabelled the WorkCentre 3655, EC7836, EC7856 and AltaLink C80xx and B80xx rows from Affected to Mitigated, and kept the Fiery target dates of 2026-11-09 to 2026-11-23 ([Xerox, 2026-11-13](...-v7.pdf))"
  The cited v7 PDF shows these rows as 'Mitigated' ('A System Software Patch to Reduce Exposure to PHP2Shell Vulnerabilities is available for these products') and prints Fiery's 'November 9-23, 2026' dates, but carries no 'Affected' status for them (its only 'Affected' row is the Fiery DFE). The earlier 'Affected' label (and the unchanged Fiery dates 'kept') are on the v6 PDF, which this clause does not cite. A comparison clause needs both revisions: add the v6 URL (https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf, rows 'Xerox EC8036, EC8056 Affected' and 'WorkCentre 3655, EC7836, EC7856 Affected', which I read) to the clause.
  class: revision

#5 · 2026-12-10/nestle-investigates-an-incident-claimed-by-emperador · claim e3617ce5df · "summary: 'Nestlé's statement of 2026-12-10 confirms that unauthorised third parties accessed certain company data, including information on employees and certain consumer and business-partner data'"
  (low confidence) Inside IT (https://www.inside-it.ch/nestle-bestaetigt-unbefugten-zugriff-auf-geschaeftsdaten-20261210) gives the data classes as a preliminary result: 'Vorläufigen Untersuchungsergebnissen zufolge handelt es sich dabei unter anderem um Informationen über Mitarbeitende sowie bestimmte Daten von Konsumentinnen und Konsumenten und Geschäftspartnern'. The update section keeps 'preliminary findings point, among other things'; the frontmatter summary drops the hedge. BleepingComputer states the classes without a hedge, which is why this is low confidence. Fix: 'says preliminary findings point, among other things, to ...'.
  class: modality

#6 · 2026-12-10/nestle-investigates-an-incident-claimed-by-emperador · claim de7636755b · "record summary: 'Nestlé's statement of 2026-12-10 confirms unauthorised access to certain company data, including employee, consumer and business-partner information.'"
  (low confidence) Same dropped hedge as the summary: Inside IT reports the data classes as 'Vorläufigen Untersuchungsergebnissen zufolge ... unter anderem', and the section says 'preliminary findings point, among other things'. The record summary should say what the section says.
  class: modality

### F11 Editorial / less-is-more flags

#7 · 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november · "record 2026-12-11T04:47:25Z summary: '...states the flaws are exploitable by an unauthenticated remote attacker and reports no exploitation detected on Xerox devices.'"
  The XRX26-022 statement that the flaws are exploitable by an unauthenticated remote attacker is true (the bulletin says 'Both vulnerabilities can be exploited by an unauthenticated remote attacker'), but the 2026-12-11 section never states it (it covers scope, SPAR, CVSS 9.2, exploitation status and the 2026-11-13 revision). A record summary states what its section states: add the clause to the section or drop it from the record.

#8 · 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november · "summary: 'Fiery patches are due between 2026-11-09 and 2026-11-23 and its revision of 2026-11-13 marks the Worldwide Ticketing Tool remediated'; Defender takeaway: 'until the Fiery patches land between 2026-11-09 and 2026-11-23'"
  The entry is updated on 2026-12-11, 18 days after the last Fiery target date, and the newest Xerox revision read (v7, 2026-11-13; the bulletins index lists no later revision) still says 'Fiery patches are scheduled for release November 9-23, 2026'. A status that can change reads 'as of <date>': anchor the schedule to Xerox's 2026-11-13 revision and say whether any source states the patches shipped. 'its revision' also has Fiery as its nearest antecedent, name XRX26-016.

### F14 Quantifier without source

#4 · 2026-08-15/france-dgfip-tax-authority-credential-intrusion · claim 4294470502 · "title: 'CNIL formal notice counts more than one million people'"
  The CNIL (https://www.cnil.fr/fr/mise-en-demeure-dgfip) counts 'plus d'un million de particuliers et professionnels'; Silicon.fr splits the e-contacts figure into '352 926 particuliers et 251 143 professionnels' with SIREN numbers, i.e. businesses, and the ministry's 678,000 is 'particuliers et professionnels' too. 'People' is not the source's population. Write 'more than one million individuals and professionals', as the summary and section already do.
  class: count

### F16 Org-triage or priority miscalibration

#9 · 2026-08-15/france-dgfip-tax-authority-credential-intrusion · "priority: high (event_date 2026-08-14)"
  (low confidence) Read cold on 2026-12-11 the entry is 119 days old and its delta is a French regulator's formal notice listing control failures: no Swiss nexus, no exploited flaw, no decision within 7 days beyond the regular cycle, which the rubric puts at notable for an aged event. Low confidence because the priority was set at first publication and the entry now tracks a multi-incident thread, not a single victim; already raised and declined in iteration 3, restated for the record only.

### Verdict

NEEDS_FIXES (truth: 4, editorial: 0, advisory: 5)

Coverage: no missed angle found (whole-run checks 19 and 20 belong to shard s1)
Claims: 48 in scope, 48 with a verdict row (F14 1, F3 5, ok 42)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: version
  entry: 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november
  claim_id: ec9a36df3b
  url_or_quote: "cves[CVE-2026-109618].affected: 'Xerox AltaLink 82xx and 81xx and EC81xx before release 123.xxx.006.29800; VersaLink C/B415, C/B625 and C/B620 before release 123.xxx.006.30100; ...'"
  summary: "XRX26-022 (https://security.business.xerox.com/wp-content/uploads/2026/12/Xerox-Security-Bulletin-XRX26-022-SPAR-Release-122.xxx_.056.31800-R26-08-Fixes-PHP2Shell-.pdf) lists per model 'AltaLink C8270 | 122.040.036.21800 and previous | 122.040.056.31800 (R26-08 SPAR) and later' and 'VersaLink B625 | 122.025.036.21800 and previous | 122.025.056.31800 (R26-08 SPAR) and later'. A device on SPAR 122.xxx.056.31800 is fixed yet sits 'before release 123.xxx.006.29800', so the unbranched boundary marks patched 122 builds as affected. The `fixed` field gained the SPAR branch in this fire, `affected` was not brought into line. State the boundary per branch (122.xxx builds up to 122.xxx.036.21800, 123.xxx builds before 123.xxx.006.29800 or 30100)."
- code: F3
  category: claim-not-supported
  class: version
  entry: 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november
  claim_id: 2a02d54514
  url_or_quote: "cves[CVE-2026-109619].affected: 'Xerox AltaLink 82xx and 81xx and EC81xx before release 123.xxx.006.29800; VersaLink C/B415, C/B625 and C/B620 before release 123.xxx.006.30100; ...'"
  summary: "Same defect as the CVE-2026-109618 record: XRX26-022 gives '122.040.036.21800 and previous' as affected and '122.040.056.31800 (R26-08 SPAR) and later' as fixed, so 'before release 123.xxx.006.29800' over-reaches onto fixed 122.xxx SPAR builds. Apply the same per-branch boundary to both cves[] records."
- code: F3
  category: claim-not-supported
  class: revision
  entry: 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november
  claim_id: 648ec54da1
  url_or_quote: "relabelled the WorkCentre 3655, EC7836, EC7856 and AltaLink C80xx and B80xx rows from Affected to Mitigated, and kept the Fiery target dates of 2026-11-09 to 2026-11-23 ([Xerox, 2026-11-13](...-v7.pdf))"
  summary: "The cited v7 PDF shows these rows as 'Mitigated' ('A System Software Patch to Reduce Exposure to PHP2Shell Vulnerabilities is available for these products') and prints Fiery's 'November 9-23, 2026' dates, but carries no 'Affected' status for them (its only 'Affected' row is the Fiery DFE). The earlier 'Affected' label (and the unchanged Fiery dates 'kept') are on the v6 PDF, which this clause does not cite. A comparison clause needs both revisions: add the v6 URL (https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf, rows 'Xerox EC8036, EC8056 Affected' and 'WorkCentre 3655, EC7836, EC7856 Affected', which I read) to the clause."
- code: F14
  category: quantifier-without-source
  class: count
  entry: 2026-08-15/france-dgfip-tax-authority-credential-intrusion
  claim_id: 4294470502
  url_or_quote: "title: 'CNIL formal notice counts more than one million people'"
  summary: "The CNIL (https://www.cnil.fr/fr/mise-en-demeure-dgfip) counts 'plus d'un million de particuliers et professionnels'; Silicon.fr splits the e-contacts figure into '352 926 particuliers et 251 143 professionnels' with SIREN numbers, i.e. businesses, and the ministry's 678,000 is 'particuliers et professionnels' too. 'People' is not the source's population. Write 'more than one million individuals and professionals', as the summary and section already do."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-10/nestle-investigates-an-incident-claimed-by-emperador
  claim_id: e3617ce5df
  url_or_quote: "summary: 'Nestlé's statement of 2026-12-10 confirms that unauthorised third parties accessed certain company data, including information on employees and certain consumer and business-partner data'"
  summary: "(low confidence) Inside IT (https://www.inside-it.ch/nestle-bestaetigt-unbefugten-zugriff-auf-geschaeftsdaten-20261210) gives the data classes as a preliminary result: 'Vorläufigen Untersuchungsergebnissen zufolge handelt es sich dabei unter anderem um Informationen über Mitarbeitende sowie bestimmte Daten von Konsumentinnen und Konsumenten und Geschäftspartnern'. The update section keeps 'preliminary findings point, among other things'; the frontmatter summary drops the hedge. BleepingComputer states the classes without a hedge, which is why this is low confidence. Fix: 'says preliminary findings point, among other things, to ...'."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-10/nestle-investigates-an-incident-claimed-by-emperador
  claim_id: de7636755b
  url_or_quote: "record summary: 'Nestlé's statement of 2026-12-10 confirms unauthorised access to certain company data, including employee, consumer and business-partner information.'"
  summary: "(low confidence) Same dropped hedge as the summary: Inside IT reports the data classes as 'Vorläufigen Untersuchungsergebnissen zufolge ... unter anderem', and the section says 'preliminary findings point, among other things'. The record summary should say what the section says."
- code: F11
  category: editorial-advisory
  entry: 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november
  url_or_quote: "record 2026-12-11T04:47:25Z summary: '...states the flaws are exploitable by an unauthenticated remote attacker and reports no exploitation detected on Xerox devices.'"
  summary: "The XRX26-022 statement that the flaws are exploitable by an unauthenticated remote attacker is true (the bulletin says 'Both vulnerabilities can be exploited by an unauthenticated remote attacker'), but the 2026-12-11 section never states it (it covers scope, SPAR, CVSS 9.2, exploitation status and the 2026-11-13 revision). A record summary states what its section states: add the clause to the section or drop it from the record."
- code: F11
  category: editorial-advisory
  entry: 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november
  url_or_quote: "summary: 'Fiery patches are due between 2026-11-09 and 2026-11-23 and its revision of 2026-11-13 marks the Worldwide Ticketing Tool remediated'; Defender takeaway: 'until the Fiery patches land between 2026-11-09 and 2026-11-23'"
  summary: "The entry is updated on 2026-12-11, 18 days after the last Fiery target date, and the newest Xerox revision read (v7, 2026-11-13; the bulletins index lists no later revision) still says 'Fiery patches are scheduled for release November 9-23, 2026'. A status that can change reads 'as of <date>': anchor the schedule to Xerox's 2026-11-13 revision and say whether any source states the patches shipped. 'its revision' also has Fiery as its nearest antecedent, name XRX26-016."
- code: F16
  category: org-triage
  entry: 2026-08-15/france-dgfip-tax-authority-credential-intrusion
  url_or_quote: "priority: high (event_date 2026-08-14)"
  summary: "(low confidence) Read cold on 2026-12-11 the entry is 119 days old and its delta is a French regulator's formal notice listing control failures: no Swiss nexus, no exploited flaw, no decision within 7 days beyond the regular cycle, which the rubric puts at notable for an aged event. Low confidence because the priority was set at first publication and the entry now tracks a multi-incident thread, not a single victim; already raised and declined in iteration 3, restated for the record only."
```

## Retro

The scope's passage pointers for DGFiP/Xerox frontmatter rows were mostly mismatched (Register passage for a CNIL claim), reading the four small cached bodies whole was cheaper than per-claim greps.
A cves[] row's passage should be the per-model table of the newest bulletin (here XRX26-022) so branch boundaries in affected/fixed surface without a manual read.
