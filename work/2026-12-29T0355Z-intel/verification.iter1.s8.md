**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-29T05:09:05Z · ended_at=2026-12-29T05:14:05Z · duration_seconds=300

## Verification report: 2026-12-29T0355Z-intel (iter1.s8, role first)

### F3 Citation does not support the claim

#1 · 2026-12-29/claude-desktop-shipped-a-server-unlocked-device-check-module · claim 12263f1da4 · "[LiteLoaderCC, 2026-12-28](https://github.com/LiteLoaderCC/claude-risk-control-report/blob/main/README.en.md)"
  The report was published on 26 December, not 28: the GitHub commit history of README.en.md shows its first commit 2026-12-26T13:27:20Z ('docs: add three-platform Claude risk-control reporting disclosure', evidence publication 13:42Z); 2026-12-28 is the 'Update (2026-12-28)' that added the 20.3155.2 removal note. Fix: sources[] date and the body citation label become 2026-12-26, and the sentence about 20.3155.2 can name the 28 December update.
  class: date

#2 · 2026-12-29/claude-desktop-shipped-a-server-unlocked-device-check-module · claim e3cd3d6508 · "and no reading of conversations was found"
  IT-Connect's sentence carries a limit the entry drops: 'Il n'a trouvé aucune trace de leur lecture, même si certaines requêtes du module n'ont pas pu être déchiffrées' (no trace found, although some of the module's requests could not be decrypted). Fix: '..., and no reading of conversations was found, although some of the module's requests could not be decrypted'.
  class: modality

#3 · 2026-12-29/cve-2026-160819-and-cve-2026-160938-xwiki-guest-code · claim c1ca80962a · "Unauthenticated visitors can run code on XWiki through WikiManager.CreateWiki"
  The summary drops the condition: the advisory says 'View right on that page is enough, which unauthenticated users have by default'; an instance that denies guests view right is not open to unauthenticated visitors. The body keeps 'by default'. Fix: 'By default, unauthenticated visitors can run code on XWiki through WikiManager.CreateWiki, ...'.
  class: scope

### F5 Claims missing inline citation

#6 · 2026-12-29/ew-berikon-attack-on-an-external-service-provider-exposed · claim 3f7a4290ea · "A targeted attack on an external service provider of the Berikon electricity utility took e-mail directories with subject lines, user accounts with contact details, and invoice data including amounts, due dates and payment status."
  This first paragraph has no citation; the only one sits at the end of the next paragraph, after a blank line. The commune's update (https://www.berikon.ch/_rte/information/3100099) carries the whole list. Fix: join the two paragraphs or add [Gemeinde Berikon, 2026-12-27] to the sentence.
  class: uncited

### F7 Drop

#7 · 2026-12-29/ew-berikon-attack-on-an-external-service-provider-exposed · "body: two paragraphs of three sentences plus a Defender takeaway"
  Shorten, do not drop: a routine incident with no access vector, no actor and no behavior beyond the data theft is at most two sentences plus its relevance ground; this body runs four sentences. Fix: fold 'what was taken / not taken / power supply' and the do-not-pay advice into two sentences and remove the Defender takeaway, whose second half ('ask your billing or IT provider which of your data it holds') is generic.

### F8 Needs more research

#4 · 2026-12-29/cve-2026-160819-and-cve-2026-160938-xwiki-guest-code · "**Defender takeaway:** aim above the minimum. A hosting provider reports that current XWiki releases list further security fixes still under embargo"
  The entry's own cited WZ-IT page changes the upgrade decision and the entry omits it: 16.10.17 was the last officially supported 16.10 release and CVE-2026-144296, -147171, -147545 and -152807 have no 16.10 fix; three other guest code-execution flaws of 15-17 December (CVE-2026-154961, -152762, -152679, all CVSS 9.3) need at least 17.10.11, 18.4.3 or 18.10.0, and 18.4.0 (which the action's '18.4.0-rc-1' minimum sits below) lacks the CVE-2026-152762 fix ('Anyone running 18.4.0 does not have this fix'). Replace the takeaway sentence with, for example: 'Move off 16.10 (out of support, flaws unfixed) and aim for at least 17.10.11, 18.4.3 or 18.10.0: three more guest code-execution flaws were published on 15-17 December (WZ-IT, 2026-12-18)'. Its 'current XWiki releases' also needs 'as of 18 December'.
  class: version

### F18 Action-item discipline

#5 · 2026-12-29/cve-2026-160819-and-cve-2026-160938-xwiki-guest-code · claim 3617029d2c · "then review administrator sign-ins since it was deployed."
  No cited page reports exploitation, so the sign-in review is not the bounded compromise check an exploited flaw may carry: it is open-ended ('since it was deployed') and repeats the Detection line ('administrator sign-ins that no identity-provider log explains'). Fix: end the action after 'there is no workaround)'.
  class: actions

### Verdict

NEEDS_FIXES (truth: 3, editorial: 4, advisory: 0)

Coverage: no missed angle found (shard 8 of 8: whole-run checks belong to s1)
Claims: 42 in scope, 42 with a verdict row (F18 1, F3 3, F5 1, ok 37)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-12-29/claude-desktop-shipped-a-server-unlocked-device-check-module
  claim_id: 12263f1da4
  url_or_quote: '[LiteLoaderCC, 2026-12-28](https://github.com/LiteLoaderCC/claude-risk-control-report/blob/main/README.en.md)'
  summary: 'The report was published on 26 December, not 28: the GitHub commit history of README.en.md shows its first commit 2026-12-26T13:27:20Z (''docs: add three-platform Claude risk-control reporting disclosure'', evidence publication 13:42Z); 2026-12-28 is the ''Update (2026-12-28)'' that added the 20.3155.2 removal note. Fix: sources[] date and the body citation label become 2026-12-26, and the sentence about 20.3155.2 can name the 28 December update.'
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-29/claude-desktop-shipped-a-server-unlocked-device-check-module
  claim_id: e3cd3d6508
  url_or_quote: and no reading of conversations was found
  summary: 'IT-Connect''s sentence carries a limit the entry drops: ''Il n''a trouvé aucune trace de leur lecture, même si certaines requêtes du module n''ont pas pu être déchiffrées'' (no trace found, although some of the module''s requests could not be decrypted). Fix: ''..., and no reading of conversations was found, although some of the module''s requests could not be decrypted''.'
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-29/cve-2026-160819-and-cve-2026-160938-xwiki-guest-code
  claim_id: c1ca80962a
  url_or_quote: Unauthenticated visitors can run code on XWiki through WikiManager.CreateWiki
  summary: 'The summary drops the condition: the advisory says ''View right on that page is enough, which unauthenticated users have by default''; an instance that denies guests view right is not open to unauthenticated visitors. The body keeps ''by default''. Fix: ''By default, unauthenticated visitors can run code on XWiki through WikiManager.CreateWiki, ...''.'
- code: F8
  category: needs-more-research
  class: version
  entry: 2026-12-29/cve-2026-160819-and-cve-2026-160938-xwiki-guest-code
  url_or_quote: '**Defender takeaway:** aim above the minimum. A hosting provider reports that current XWiki releases list further security fixes still under embargo'
  summary: 'The entry''s own cited WZ-IT page changes the upgrade decision and the entry omits it: 16.10.17 was the last officially supported 16.10 release and CVE-2026-144296, -147171, -147545 and -152807 have no 16.10 fix; three other guest code-execution flaws of 15-17 December (CVE-2026-154961, -152762, -152679, all CVSS 9.3) need at least 17.10.11, 18.4.3 or 18.10.0, and 18.4.0 (which the action''s ''18.4.0-rc-1'' minimum sits below) lacks the CVE-2026-152762 fix (''Anyone running 18.4.0 does not have this fix''). Replace the takeaway sentence with, for example: ''Move off 16.10 (out of support, flaws unfixed) and aim for at least 17.10.11, 18.4.3 or 18.10.0: three more guest code-execution flaws were published on 15-17 December (WZ-IT, 2026-12-18)''. Its ''current XWiki releases'' also needs ''as of 18 December''.'
- code: F18
  category: action-item-discipline
  class: actions
  entry: 2026-12-29/cve-2026-160819-and-cve-2026-160938-xwiki-guest-code
  claim_id: 3617029d2c
  url_or_quote: then review administrator sign-ins since it was deployed.
  summary: 'No cited page reports exploitation, so the sign-in review is not the bounded compromise check an exploited flaw may carry: it is open-ended (''since it was deployed'') and repeats the Detection line (''administrator sign-ins that no identity-provider log explains''). Fix: end the action after ''there is no workaround)''.'
- code: F5
  category: missing-citation
  class: uncited
  entry: 2026-12-29/ew-berikon-attack-on-an-external-service-provider-exposed
  claim_id: 3f7a4290ea
  url_or_quote: A targeted attack on an external service provider of the Berikon electricity utility took e-mail directories with subject lines, user accounts with contact details, and invoice data including amounts, due dates and payment status.
  summary: 'This first paragraph has no citation; the only one sits at the end of the next paragraph, after a blank line. The commune''s update (https://www.berikon.ch/_rte/information/3100099) carries the whole list. Fix: join the two paragraphs or add [Gemeinde Berikon, 2026-12-27] to the sentence.'
- code: F7
  category: drop
  entry: 2026-12-29/ew-berikon-attack-on-an-external-service-provider-exposed
  url_or_quote: 'body: two paragraphs of three sentences plus a Defender takeaway'
  summary: 'Shorten, do not drop: a routine incident with no access vector, no actor and no behavior beyond the data theft is at most two sentences plus its relevance ground; this body runs four sentences. Fix: fold ''what was taken / not taken / power supply'' and the do-not-pay advice into two sentences and remove the Defender takeaway, whose second half (''ask your billing or IT provider which of your data it holds'') is generic.'
```

## Retro

The LiteLoaderCC GitHub file page prints no publication date, so dating it took three calls to the commits API.
A single grep over that 320-line report overflowed the console and had to be re-read from the saved file.
For GitHub file citations, having the claim ledger list the first-commit date in the pages block would remove that lookup.
