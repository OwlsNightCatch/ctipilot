**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-20T16:40:09Z · ended_at=2026-12-20T16:47:37Z · duration_seconds=448

## Verification report: 2026-12-20T1406Z-audit (iter1.s6, role first)

### F3 Citation does not support the claim

#1 · 2026-08-12/lazarus-operation-dream-job-cve-2026-68820-afd-fudmodule · claim 7fab8e77a7 · "it gives it no 'v3.1' label, so the label is removed (Correction 2026-12-20T15:17:46Z, citing https://research.checkpoint.com/2026/shattering-the-dream-when-a-job-offer-becomes-a-zero-day-attack/)"
  Check Point does use the label: the page has an h2 section heading 'FudModule v3.1' (raw HTML and a fresh fetch both carry it), directly above 'Except for a novel, completely different exploit chain, this FudModule's post-exploitation behavior is quite similar to FudModule v3'. The extract dropped the heading, which is how the correction missed it. The 'new version of FudModule' and 'quite similar to FudModule v3' parts hold; drop the 'no v3.1 label' clause, or say Check Point heads the section 'FudModule v3.1'.
  class: version

### F4 Unsupported / hallucinated facts

#2 · 2026-08-12/lazarus-operation-dream-job-cve-2026-68820-afd-fudmodule · claim b858af25f3 · "Check Point calls the rootkit a new FudModule version, not v3.1"
  The updates[] record summary repeats the false 'not v3.1' statement: the cited Check Point post titles its FudModule section 'FudModule v3.1' (h2 in the raw page). Rewrite the summary to match the corrected section.
  class: version

### F9 Surface contradiction

#3 · 2026-08-08/cve-2026-65400-macos-screen-sharing-auth-state-bypass · claim 551ed1fe17 · "the second severe defect in the daemon in two releases"
  Calif says 'it was only the second. screensharingd actually had two critical flaws, not one' (fG!'s bug fixed in 26.6 plus CVE-2026-65400), but Huntress says 'The PoC, tracked as CVE-2026-65400' is fG!'s proof of concept, i.e. one defect. The entry's own Contradiction paragraph and summary attribute the two-flaw count to Calif, while the title states it unattributed and so settles the dispute silently. Attribute it in the title ('which Calif counts as the second ...') or drop the count.
  class: count

### F11 Editorial / less-is-more flags

#4 · 2026-08-12/lazarus-operation-dream-job-cve-2026-68820-afd-fudmodule · claim a6c3144d1d · "the earlier detection advice on repeated small POSTs to static-asset paths had no source and is removed"
  The reader-facing Correction section and its record summary narrate the edit ('had no source and is removed', 'the label is removed', 'were cut to bring the analysis within its bound') instead of stating the current fact. 'within its bound' is pipeline vocabulary. State only what Check Point says now; an editorial trim belongs in fields, not in the record summary.

#5 · 2026-08-15/france-dgfip-tax-authority-credential-intrusion · claim 55339cbd36 · "The prosecutor's victim list as ZATAZ reports it does not name Zéro Logement Vacant, so that clause is removed"
  The section narrates the removal ('so that clause is removed'). Also, after this fire's body edit the entry no longer discusses Zéro Logement Vacant anywhere except this correction, yet frontmatter entities still lists 'incident:zero-logement-vacant-breach-2026-08' (the registry entity the standalone 2026-08-31 entry covers). Drop the key from this entry's entities, or keep the clause only if a cited page ties ZeroBytes to it.

#6 · 2026-05-17/cve-2026-41225-f5-big-ip-big-iq-icontrol-rest-manager-role-a · claim 9a4ec49362 · "review the control-plane audit log from 2026-11-23 onward, the exploitation start ENISA's EUVD gave before it revised the date to 2026-12-16"
  The action now anchors its window on a date no current source gives and explains it by narrating ENISA's revision history. A SOC task should state the window plainly: ENISA's record now says 'Exploited since Dec 16, 2026' and CISA listed the flaw on 2026-12-16, so say 'from 2026-12-16, earlier where retention allows' without the revision narrative.

#7 · 2026-08-08/cve-2026-65400-macos-screen-sharing-auth-state-bypass · claim 1061ee895b · "exploited to root, fixed in 26.6.1"
  26.6.1 is the Tahoe build only; Apple's Sequoia and Sonoma fixes are 15.7.9 and 14.8.9 (EUVD: 'macOS Sequoia 15.7.9, macOS Sonoma 14.8.9, macOS Tahoe 26.6.1'). The headline, rewritten this fire, names one build without the platform, so a Sequoia or Sonoma admin reads a version that does not apply to them.

#8 · 2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure · claim 62fcc6b8f6 · "if the form also contains an upload field, unauthenticated attackers can delete files and folders in the file storage up to the storage root"
  With the corrected body, SA-2026-035 itself carries an unauthenticated deletion path (upload field present), but the headline, summary, cves[] type (info-disclosure), the Exposure line and the Defender takeaway still speak only of disclosure and never state the upload-field condition or a check for deleted files. Optional: carry the condition into the Exposure line.

### Verdict

NEEDS_FIXES (truth: 2, editorial: 1, advisory: 5)

Coverage: no missed angle found (whole-run checks 19 and 20 belong to shard s1)
Claims: 55 in scope, 55 with a verdict row (F3 1, F4 1, ok 53)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: version
  entry: 2026-08-12/lazarus-operation-dream-job-cve-2026-68820-afd-fudmodule
  claim_id: "7fab8e77a7"
  url_or_quote: "it gives it no 'v3.1' label, so the label is removed (Correction 2026-12-20T15:17:46Z, citing https://research.checkpoint.com/2026/shattering-the-dream-when-a-job-offer-becomes-a-zero-day-attack/)"
  summary: "Check Point does use the label: the page has an h2 section heading 'FudModule v3.1' (raw HTML and a fresh fetch both carry it), directly above 'Except for a novel, completely different exploit chain, this FudModule's post-exploitation behavior is quite similar to FudModule v3'. The extract dropped the heading, which is how the correction missed it. The 'new version of FudModule' and 'quite similar to FudModule v3' parts hold; drop the 'no v3.1 label' clause, or say Check Point heads the section 'FudModule v3.1'."
- code: F4
  category: hallucinated-fact
  class: version
  entry: 2026-08-12/lazarus-operation-dream-job-cve-2026-68820-afd-fudmodule
  claim_id: "b858af25f3"
  url_or_quote: "Check Point calls the rootkit a new FudModule version, not v3.1"
  summary: "The updates[] record summary repeats the false 'not v3.1' statement: the cited Check Point post titles its FudModule section 'FudModule v3.1' (h2 in the raw page). Rewrite the summary to match the corrected section."
- code: F9
  category: surface-contradiction
  class: count
  entry: 2026-08-08/cve-2026-65400-macos-screen-sharing-auth-state-bypass
  claim_id: "551ed1fe17"
  url_or_quote: "the second severe defect in the daemon in two releases"
  summary: "Calif says 'it was only the second. screensharingd actually had two critical flaws, not one' (fG!'s bug fixed in 26.6 plus CVE-2026-65400), but Huntress says 'The PoC, tracked as CVE-2026-65400' is fG!'s proof of concept, i.e. one defect. The entry's own Contradiction paragraph and summary attribute the two-flaw count to Calif, while the title states it unattributed and so settles the dispute silently. Attribute it in the title ('which Calif counts as the second ...') or drop the count."
- code: F11
  category: editorial-advisory
  entry: 2026-08-12/lazarus-operation-dream-job-cve-2026-68820-afd-fudmodule
  claim_id: "a6c3144d1d"
  url_or_quote: "the earlier detection advice on repeated small POSTs to static-asset paths had no source and is removed"
  summary: "The reader-facing Correction section and its record summary narrate the edit ('had no source and is removed', 'the label is removed', 'were cut to bring the analysis within its bound') instead of stating the current fact. 'within its bound' is pipeline vocabulary. State only what Check Point says now; an editorial trim belongs in fields, not in the record summary."
- code: F11
  category: editorial-advisory
  entry: 2026-08-15/france-dgfip-tax-authority-credential-intrusion
  claim_id: "55339cbd36"
  url_or_quote: "The prosecutor's victim list as ZATAZ reports it does not name Zéro Logement Vacant, so that clause is removed"
  summary: "The section narrates the removal ('so that clause is removed'). Also, after this fire's body edit the entry no longer discusses Zéro Logement Vacant anywhere except this correction, yet frontmatter entities still lists 'incident:zero-logement-vacant-breach-2026-08' (the registry entity the standalone 2026-08-31 entry covers). Drop the key from this entry's entities, or keep the clause only if a cited page ties ZeroBytes to it."
- code: F11
  category: editorial-advisory
  entry: 2026-05-17/cve-2026-41225-f5-big-ip-big-iq-icontrol-rest-manager-role-a
  claim_id: "9a4ec49362"
  url_or_quote: "review the control-plane audit log from 2026-11-23 onward, the exploitation start ENISA's EUVD gave before it revised the date to 2026-12-16"
  summary: "The action now anchors its window on a date no current source gives and explains it by narrating ENISA's revision history. A SOC task should state the window plainly: ENISA's record now says 'Exploited since Dec 16, 2026' and CISA listed the flaw on 2026-12-16, so say 'from 2026-12-16, earlier where retention allows' without the revision narrative."
- code: F11
  category: editorial-advisory
  entry: 2026-08-08/cve-2026-65400-macos-screen-sharing-auth-state-bypass
  claim_id: "1061ee895b"
  url_or_quote: "exploited to root, fixed in 26.6.1"
  summary: "26.6.1 is the Tahoe build only; Apple's Sequoia and Sonoma fixes are 15.7.9 and 14.8.9 (EUVD: 'macOS Sequoia 15.7.9, macOS Sonoma 14.8.9, macOS Tahoe 26.6.1'). The headline, rewritten this fire, names one build without the platform, so a Sequoia or Sonoma admin reads a version that does not apply to them."
- code: F11
  category: editorial-advisory
  entry: 2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure
  claim_id: "62fcc6b8f6"
  url_or_quote: "if the form also contains an upload field, unauthenticated attackers can delete files and folders in the file storage up to the storage root"
  summary: "With the corrected body, SA-2026-035 itself carries an unauthenticated deletion path (upload field present), but the headline, summary, cves[] type (info-disclosure), the Exposure line and the Defender takeaway still speak only of disclosure and never state the upload-field condition or a check for deleted files. Optional: carry the condition into the Exposure line."
```

## Retro

The extract of the Check Point post dropped the 'FudModule v3.1' h2 heading, so a claim that the page has no 'v3.1' label could only be settled from the raw html.txt body; an absence claim on a named label should list its raw-page hits as the mentions block does for terms.
Scope rows for repointed-URL corrections (PK Softech) carried only the page's first lines as passages; a per-notice date index of the BPK page would have saved a full read.
none beyond that: the page-by-page grep walk worked well at 55 claims.
