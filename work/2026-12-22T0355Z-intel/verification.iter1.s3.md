**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-22T04:36:52Z · ended_at=2026-12-22T04:41:06Z · duration_seconds=254

## Verification report: 2026-12-22T0355Z-intel (iter1.s3, role first)

### F3 Citation does not support the claim

#1 · 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline · claim dde2838c74 · "Click, formerly ClickDimensions, a marketing-automation add-on for Microsoft Dynamics 365, took its platform offline on 2026-12-21 while its teams "investigate and assess unusual activity" and advised customers to delete their client secrets ([ClickDimensions status page, 2026-12-21](https://status.clickdimensions.com/))"
  The status page (cached body and a fresh WebFetch) carries the offline notice, the quoted words and the advice, but not 'formerly ClickDimensions' nor Dynamics 365 or marketing automation: the only Microsoft product it names is Entra ID. The identity clause rests on The Hacker News ('Marketing automation platform Click (formerly ClickDimensions)') and eSentire ('a marketing automation platform that integrates with Microsoft Dynamics 365'). Cite one of them for the identity clause, or end the status-page citation after the offline sentence.

#2 · 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline · claim 4926dda1af · "so anyone with a valid copy of the secret signs in as that application with extensive access to Dynamics 365 data"
  eSentire hedges: 'Anyone who holds a valid copy of the secret could therefore sign in as that application with extensive access to Dynamics 365 data.' The entry drops 'could' and states it as what happens. Write 'could sign in'.
  class: modality

#3 · 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse · claim cd1f934977 · "the report is a first version ([CERT-FR, 2026-12-21](https://www.cert.cyber.gouv.fr/uploads/CERTFR-2026-CTI-011.pdf))"
  The cited PDF is two pages and states no version: pdftotext of the fresh download has no 'version' or 'initiale' (it says only 'Le 21/12/2026'). The 'first version' statement is on CERT-FR's report page https://www.cert.cyber.gouv.fr/cti/CERTFR-2026-CTI-011/ ('21 décembre 2026 | Version initiale', read in this iteration). Cite that page for the clause or drop it, since it changes nothing a reader does.
  class: revision

#4 · 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline · claim 42eadc7c58 · "Huntress and eSentire see customer Entra ID application secrets abused since 2026-12-18"
  (low confidence) The 2026-12-18 start is eSentire's: 'According to public reporting, a threat actor has been abusing ClickDimensions customer application secrets across multiple organizations since December 18th. eSentire has observed matching activity ... over the same period.' The Hacker News, the only cited page relaying Huntress, gives no start date, and eSentire does not name Huntress as the public reporting (its reference [2] is a Huntress X post, which was not readable). The body attributes the date to eSentire alone; the title should too, or cite a page that dates Huntress's observation.
  class: date

#5 · 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline · claim dbfef19eec · "Huntress and eSentire report abuse of customer application secrets since 2026-12-18"
  (low confidence) Same clause as the title: only eSentire's page carries 'since December 18th', and it attributes that to unnamed 'public reporting'; The Hacker News's Huntress account has no date. Attribute the date to eSentire in the summary.
  class: date

#6 · 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline · claim bb4c7160fa · "seen by Huntress and eSentire since 2026-12-18"
  (low confidence) The registry summary repeats the title's clause; the 2026-12-18 date is eSentire's, and The Hacker News's Huntress account carries none. Align it with whatever the title and summary are changed to.
  class: date

### F8 Needs more research

#7 · 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline · "(body omits) eSentire: 'The threat actor obtained tokens for Microsoft cloud services and, in some environments, downloaded files from Dynamics 365'"
  The cited eSentire advisory reports data being downloaded from Dynamics 365 in some environments, the impact a Tier 2 responder needs to decide whether to scope a data-access review. The body and Detection line state only token use and secret additions. Add the clause with its eSentire citation, and a Dynamics 365 data-access review to the Detection line if the page supports one.

### Verdict

NEEDS_FIXES (truth: 3, editorial: 1, advisory: 3)

Coverage: no missed angle found (shard s3 scope; the whole-run checks 19 and 20 belong to shard s1)
Claims: 27 in scope, 27 with a verdict row (F3 6, ok 21)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  entry: 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline
  claim_id: "dde2838c74"
  url_or_quote: "Click, formerly ClickDimensions, a marketing-automation add-on for Microsoft Dynamics 365, took its platform offline on 2026-12-21 while its teams \"investigate and assess unusual activity\" and advised customers to delete their client secrets ([ClickDimensions status page, 2026-12-21](https://status.clickdimensions.com/))"
  summary: "The status page (cached body and a fresh WebFetch) carries the offline notice, the quoted words and the advice, but not 'formerly ClickDimensions' nor Dynamics 365 or marketing automation: the only Microsoft product it names is Entra ID. The identity clause rests on The Hacker News ('Marketing automation platform Click (formerly ClickDimensions)') and eSentire ('a marketing automation platform that integrates with Microsoft Dynamics 365'). Cite one of them for the identity clause, or end the status-page citation after the offline sentence."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline
  claim_id: "4926dda1af"
  url_or_quote: "so anyone with a valid copy of the secret signs in as that application with extensive access to Dynamics 365 data"
  summary: "eSentire hedges: 'Anyone who holds a valid copy of the secret could therefore sign in as that application with extensive access to Dynamics 365 data.' The entry drops 'could' and states it as what happens. Write 'could sign in'."
- code: F3
  category: claim-not-supported
  class: revision
  entry: 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse
  claim_id: "cd1f934977"
  url_or_quote: "the report is a first version ([CERT-FR, 2026-12-21](https://www.cert.cyber.gouv.fr/uploads/CERTFR-2026-CTI-011.pdf))"
  summary: "The cited PDF is two pages and states no version: pdftotext of the fresh download has no 'version' or 'initiale' (it says only 'Le 21/12/2026'). The 'first version' statement is on CERT-FR's report page https://www.cert.cyber.gouv.fr/cti/CERTFR-2026-CTI-011/ ('21 décembre 2026 | Version initiale', read in this iteration). Cite that page for the clause or drop it, since it changes nothing a reader does."
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline
  claim_id: "42eadc7c58"
  url_or_quote: "Huntress and eSentire see customer Entra ID application secrets abused since 2026-12-18"
  summary: "(low confidence) The 2026-12-18 start is eSentire's: 'According to public reporting, a threat actor has been abusing ClickDimensions customer application secrets across multiple organizations since December 18th. eSentire has observed matching activity ... over the same period.' The Hacker News, the only cited page relaying Huntress, gives no start date, and eSentire does not name Huntress as the public reporting (its reference [2] is a Huntress X post, which was not readable). The body attributes the date to eSentire alone; the title should too, or cite a page that dates Huntress's observation."
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline
  claim_id: "dbfef19eec"
  url_or_quote: "Huntress and eSentire report abuse of customer application secrets since 2026-12-18"
  summary: "(low confidence) Same clause as the title: only eSentire's page carries 'since December 18th', and it attributes that to unnamed 'public reporting'; The Hacker News's Huntress account has no date. Attribute the date to eSentire in the summary."
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline
  claim_id: "bb4c7160fa"
  url_or_quote: "seen by Huntress and eSentire since 2026-12-18"
  summary: "(low confidence) The registry summary repeats the title's clause; the 2026-12-18 date is eSentire's, and The Hacker News's Huntress account carries none. Align it with whatever the title and summary are changed to."
- code: F8
  category: needs-more-research
  entry: 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline
  url_or_quote: "(body omits) eSentire: 'The threat actor obtained tokens for Microsoft cloud services and, in some environments, downloaded files from Dynamics 365'"
  summary: "The cited eSentire advisory reports data being downloaded from Dynamics 365 in some environments, the impact a Tier 2 responder needs to decide whether to scope a data-access review. The body and Detection line state only token use and secret additions. Add the clause with its eSentire citation, and a Dynamics 365 data-access review to the Detection line if the page supports one."
```

## Retro

The CERT-FR PDF cache decodes 5 of 22 streams; a 'first version' statement lives only on the HTML report page, so I downloaded the PDF and ran pdftotext to settle it. Having the HTML report page of a CERT-FR PDF in the claim pages would save a step.
The ClickDimensions status page is client-rendered, but the cached extract already carried the incident text; a single WebFetch confirmed it.
