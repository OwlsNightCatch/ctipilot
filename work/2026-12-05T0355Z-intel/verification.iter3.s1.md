**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-05T05:28:49Z · ended_at=2026-12-05T05:35:25Z · duration_seconds=396

## Verification report: 2026-12-05T0355Z-intel (iter3.s1, role post-fix)

### Deltas

- 6 (F14, count, 'Four of the 21 further unfixed flaws are rated 9.3'): confirmed fixed. README index: of the 21 further unfixed ids only CVE-2026-137834, -137835, -137836, -137837 are 9.3 Critical (the rest 8.8 or lower); CVE-2026-93648 (9.3, unfixed) is one of the original nine, outside the 21. No new defect.
- 7 (F11, 'covered here' / 'the main analysis'): confirmed fixed in title, headline and section; title now '26 of 32 flaws in Rapid7's disclosure and CNA records'; '18 of them outside these 32 ids' recomputed from the README (44 unfixed rows - 26 inside the 32 = 18). Residual composition wording remains in updates[0].summary ('the entry's unfixed count', 'The section adds'), filed as advisory F11.

### F3 Citation does not support the claim

#1 · 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws · claim 82e35fe83d · ""CERT-FR's roll-up of the vendor bulletin lists versions before 10.1.22 as affected and references none of these ids (translated from French)""
  (low confidence) The cited page https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1675/ lists under Documentation 'Reference CVE CVE-2026-93641', 'CVE-2026-93642' and 'CVE-2026-93647', which are three of the entry's own 32 ids (they are fixed in 10.1.21 and sit in cves[]). The clause is true only of the 23 further ids CVE-2026-137834 to CVE-2026-137857 (the page carries no CVE-2026-1378xx id), but 'these ids' can be read as the 32, which the entry names as 'these 32 ids' two paragraphs later. Fix: write 'references none of the 23 further ids' or 'none of CVE-2026-137834 to CVE-2026-137857'.
  class: scope

#2 · 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws · "primary source `date: "2026-12-02"` and every '[Rapid7, 2026-12-02]' label, with the sourcing_note this fire rewrote"
  (low confidence) The primary page https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2 carries JSON-LD datePublished 2026-11-30 and dateModified 2026-12-02; its disclosure timeline supports 2026-12-02 as the publication day ('confirmed the December 2, 9 and 16 publication schedule'). The base sourcing_note reconciled this ('Rapid7's page metadata marks 2026-11-30 as the publication date, while the post's own timeline and its feed item date the disclosure to 2026-12-02, which is the date used'); this fire's sourcing_note rewrite dropped that clause, so the two-day gap against the page's own date is now undisclosed. Fix: restore one clause saying the metadata reads 2026-11-30 and 2026-12-02 is the date the post's timeline gives.
  class: date

### F11 Editorial / less-is-more flags

#3 · 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws · "updates[0].summary: "which brings the entry's unfixed count to 26 of 32 ... The section adds the delegated-admin flaw's prerequisites and the check for new global administrators.""
  Reader-facing changelog summary uses composition language ('the entry's unfixed count', 'The section adds'), the check 18 pattern iteration 2 flagged for the title and headline and fixed there but not here. Restate in the reader's terms, for example 'which brings the unfixed count among the 32 Rapid7-disclosed flaws to 26' and drop the last sentence or say what the check is.

#4 · 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws · "summary: "its tracker now lists 23 further findings ... The tracker lists 26 of the 32 with no confirmed fix in ZCS 10.1.22"; sourcing_note "Rapid7 reads 10.1.22""
  The unfixed counts are a status of a living page (the tracker README prints no date and 'No confirmed fix' rows change as Rapid7 updates them). Canonical phrasing wants 'as of <date>' on a status that can change; 'now lists' and the bare present tense in the summary carry none. Add 'as of 2026-12-05' (the read date in the cache) to the summary sentence.

#5 · 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws · "techniques: [T1190, T1059.007, T1098.002, T1114.003, T1068, T1499.004]; body: "a delegated-admin bypass that creates a chosen-password global administrator""
  (low confidence) The tracker row for CVE-2026-137848 (https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md: 'Create a chosen-password global administrator') describes account creation, which has no technique id on the entry. T1136.001 (Create Account: Local Account, resolves in attack_data) would cover it. Advisory only.

### Verdict

CLEAN

Coverage: no missed angle found (one KEV/news search turned up nothing dated in the window beyond the three KEV rows the run record already dispositions; Rapid7 Zimbra parts 3 and 4 are scheduled 2026-12-09 and 2026-12-16 by the post's own timeline, so out of window)
Claims: 30 in scope, 30 with a verdict row (F3 1, ok 29)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws
  claim_id: 82e35fe83d
  url_or_quote: '"CERT-FR''s roll-up of the vendor bulletin lists versions before 10.1.22 as affected and references none of these ids (translated from French)"'
  summary: '(low confidence) The cited page https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1675/ lists under Documentation ''Reference CVE CVE-2026-93641'', ''CVE-2026-93642'' and ''CVE-2026-93647'', which are three of the entry''s own 32 ids (they are fixed in 10.1.21 and sit in cves[]). The clause is true only of the 23 further ids CVE-2026-137834 to CVE-2026-137857 (the page carries no CVE-2026-1378xx id), but ''these ids'' can be read as the 32, which the entry names as ''these 32 ids'' two paragraphs later. Fix: write ''references none of the 23 further ids'' or ''none of CVE-2026-137834 to CVE-2026-137857''.'
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws
  url_or_quote: 'primary source `date: "2026-12-02"` and every ''[Rapid7, 2026-12-02]'' label, with the sourcing_note this fire rewrote'
  summary: '(low confidence) The primary page https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2 carries JSON-LD datePublished 2026-11-30 and dateModified 2026-12-02; its disclosure timeline supports 2026-12-02 as the publication day (''confirmed the December 2, 9 and 16 publication schedule''). The base sourcing_note reconciled this (''Rapid7''s page metadata marks 2026-11-30 as the publication date, while the post''s own timeline and its feed item date the disclosure to 2026-12-02, which is the date used''); this fire''s sourcing_note rewrite dropped that clause, so the two-day gap against the page''s own date is now undisclosed. Fix: restore one clause saying the metadata reads 2026-11-30 and 2026-12-02 is the date the post''s timeline gives.'
- code: F11
  category: editorial-advisory
  entry: 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws
  url_or_quote: 'updates[0].summary: "which brings the entry''s unfixed count to 26 of 32 ... The section adds the delegated-admin flaw''s prerequisites and the check for new global administrators."'
  summary: Reader-facing changelog summary uses composition language ('the entry's unfixed count', 'The section adds'), the check 18 pattern iteration 2 flagged for the title and headline and fixed there but not here. Restate in the reader's terms, for example 'which brings the unfixed count among the 32 Rapid7-disclosed flaws to 26' and drop the last sentence or say what the check is.
- code: F11
  category: editorial-advisory
  entry: 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws
  url_or_quote: 'summary: "its tracker now lists 23 further findings ... The tracker lists 26 of the 32 with no confirmed fix in ZCS 10.1.22"; sourcing_note "Rapid7 reads 10.1.22"'
  summary: The unfixed counts are a status of a living page (the tracker README prints no date and 'No confirmed fix' rows change as Rapid7 updates them). Canonical phrasing wants 'as of <date>' on a status that can change; 'now lists' and the bare present tense in the summary carry none. Add 'as of 2026-12-05' (the read date in the cache) to the summary sentence.
- code: F11
  category: editorial-advisory
  entry: 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws
  url_or_quote: 'techniques: [T1190, T1059.007, T1098.002, T1114.003, T1068, T1499.004]; body: "a delegated-admin bypass that creates a chosen-password global administrator"'
  summary: '(low confidence) The tracker row for CVE-2026-137848 (https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md: ''Create a chosen-password global administrator'') describes account creation, which has no technique id on the entry. T1136.001 (Create Account: Local Account, resolves in attack_data) would cover it. Advisory only.'
```

## Retro

The README the entry rests on is cached twice (extract with tables run together on one line, html.txt with one row per line); counting 44/26/18 and the per-row cvss/affected/fixed cross-check took one script on the html.txt copy, so pointing scope 'pages:' at the html.txt copy first for table sources would save a read.
A CSAF page marked fetch: fresh came back truncated at 20000 characters through the url recipe, so json parsing failed; grep on the cached copy was enough but a note in the scope that csaf pages have a structured recipe would help.
none beyond that
