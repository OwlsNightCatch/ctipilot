**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-28T05:07:35Z · ended_at=2026-12-28T05:13:10Z · duration_seconds=335

## Verification report: 2026-12-28T0355Z-intel (iter1.s4, role first)

### F3 Citation does not support the claim

#1 · 2026-12-28/basware-intruders-took-historical-supplier-and-invoice · claim c821c52dd2 · "customers' supplier and invoice data was taken (Islington Council and Equans Belux, 2026-12-24)"
  Registry summary of incident:basware-data-breach-2026-12 cites Equans Belux for data taken. https://www.equans.be/en/basware-security-incident says only "This may have exposed certain supplier and customer information" and "we cannot confirm which information, if any, was accessed in relation to individual organisations"; only Islington says taken. Fix: attribute the taking to Islington alone and say Equans reports possible exposure.
  class: modality

#2 · 2026-12-28/cve-2026-110355-imperia-cms-unauthenticated-server-side · claim 9958876f5d · "The vendor confirms that server-side code execution was possible under those conditions"
  "Those conditions" has no antecedent: the sentence before it is about Previdian's attempts, and the only condition stated earlier in the body is "when a PHP binary is available", which the vendor page never mentions. The vendor's conditions are "Betroffen sind ausschließlich Installationen, die imperia CMS über CGI betreiben und das Skript cgi-bin/site_active.pl aktiviert haben." Fix: "...was possible on CGI installations with cgi-bin/site_active.pl enabled".
  class: scope

#3 · 2026-12-28/cve-2026-110355-imperia-cms-unauthenticated-server-side · claim 6003e4829e · "German content management system of pirobase imperia (RCE Security, 2026-10-20)."
  Registry summary of product:imperia-cms: the RCE Security page cited says nothing of Germany; it has "Product: Imperia CMS", the vendor URL on pirobase-imperia.com and "Enterprise Web Content Management". No cited imperia page states "German" (the vendor page is in German, footer "pirobase imperia GmbH"). Fix: drop "German".

### F5 Claims missing inline citation

#4 · 2026-12-28/basware-intruders-took-historical-supplier-and-invoice · claim 936868ec22 · "Metsähallitus, a Finnish state enterprise,"
  "Finnish state enterprise" is on no cited page: the Metsähallitus notice (body and raw page searched for liikelaitos/valtion/state) does not say it. Fix: drop the apposition, or cite a page that states it.

### F8 Needs more research

#5 · 2026-12-28/basware-intruders-took-historical-supplier-and-invoice · claim 4a6ef38dfe, f05d35a0d7 · "**Exposure:** organisations that use or used Basware for purchase invoices, and suppliers whose data passed through it."
  The exposed population is narrowed to purchase invoices and suppliers. Equans calls Basware a provider "used to process incoming and outgoing invoices" that "may have exposed certain supplier and customer information"; ENGIE (cited) uses it for "l'envoi des factures électroniques via Peppol" and is still checking whether customer data is concerned. A team using Basware only to send invoices reads itself out. Fix: "organisations that use or used Basware for incoming or outgoing invoices, and suppliers and customers whose data passed through it", and the same scope in the action (drop "purchase").
  class: scope

#6 · 2026-12-28/basware-intruders-took-historical-supplier-and-invoice · claim f05d35a0d7 · "ask Basware which records were taken and have accounts payable verify every bank-detail change"
  Two cited facts that change what a team does are absent. Yle (cited), relaying Ramirent, says the data not yet confirmed "voivat sisältää laskutus- ja käyttäjätilitietoja" (may include billing and user-account data), so Basware user accounts need a credential and phishing check. Equans says it "disconnected its systems from Basware as a precaution" (ENGIE suspended sending, then restored the connection), so teams with an integration have a containment decision. Fix: state both, with the hedge; the Metsähallitus or RhB sentences can give way.
  class: scope

#7 · 2026-12-28/cve-2026-110355-imperia-cms-unauthenticated-server-side · claim 9958876f5d · "its 11.8.0 release notes list two security fixes, one of them this CGI flaw"
  The other fix is not named. The vendor page says (ICMS-4873) editors could execute server-side code through unescaped input fields under certain conditions, and "Wir empfehlen allen Kunden ein Update auf imperia 11.8.0." The entry says only CGI installations are affected, so a non-CGI site would not update. Fix: "the other lets editors run server-side code under certain conditions, and the vendor advises all customers to update", replacing the CGI-compatibility sentence.
  class: scope

#8 · 2026-12-28/cve-2026-110355-imperia-cms-unauthenticated-server-side · claim 123f168cfd, bcae50f56a · "where site_active.pl was reachable since 29 November"
  The compromise check starts at Previdian's first sensor hit, but the cited RCE Security advisory published a working proof of concept on 20 October 2026 (the page is dated "Oct 20, 2026"). Intrusions between 20 October and 28 November are outside the action, and a host taken offline before 29 November is skipped. Fix: "since at least 20 October, when the proof of concept became public", in the action and the Detection line.
  class: date

#9 · 2026-12-28/cve-2026-110355-imperia-cms-unauthenticated-server-side · claim bcae50f56a · "requests to `cgi-bin/site_active.pl`, above all with a `TEMPLATE` parameter"
  TEMPLATE is the endpoint's normal parameter for naming a view template, so its presence does not separate an attack from use. The cited PoC shows the sign: TEMPLATE opens with {SITE_ACTIVE} and carries PHP tags and a postconvert PHPExec directive (URL-encoded in logs). Fix: replace "above all with a TEMPLATE parameter" with that sign in words.

### F9 Surface contradiction

#10 · 2026-12-28/cve-2026-110355-imperia-cms-unauthenticated-server-side · claim 488d1eb427, 6a9d039520 · "(CVSS 9.2)"
  The primary source scores it differently and the entry never says so. https://www.rcesecurity.com/advisories/cve-2026-110355/ states "CVSSv4 Score: 10.0 (CVSS:4.0/AV:N/AC:L/AT:N/...)"; Previdian (and the CNA record) give 9.2 with AT:P. Fix: keep 9.2 if preferred and add one clause, e.g. "RCE Security scores it 10.0, the CVE record 9.2", cited to RCE Security and Previdian.
  class: cvss

### F11 Editorial / less-is-more flags

#13 · 2026-12-28/basware-intruders-took-historical-supplier-and-invoice · claim 57e22e3724 · "**Defender takeaway:** expect payment or account-change requests quoting genuine invoice details, and verify them through your usual trusted contact"
  The takeaway repeats the action's verification step. Cut it and put "quoting genuine invoice details" into the action.

#14 · 2026-12-28/basware-intruders-took-historical-supplier-and-invoice · claim 614ee47648 · "Its own customer case study presents Rhätische Bahn as a user of its invoice automation"
  The case study is undated but reports a 2019 rollout with figures to September 2020 ("From full implementation in 2019 to September 2020"), and it is the only Swiss link. Add "(describing a 2019 rollout)" so a reader does not take RhB for a confirmed current customer.
  class: date

### F16 Org-triage or priority miscalibration

#11 · 2026-12-28/basware-intruders-took-historical-supplier-and-invoice · claim 1d6571170e · "priority: notable"
  No access vector, actor or behaviour beyond the data theft is stated (the body itself says "no attacker or entry point is named"; T1213 is the theft). By the incident bar that is routine, at most two sentences plus the relevance ground. Fix: set routine and compress (the facts the F8 findings ask for belong in the summary and action), or show a cited behaviour that lifts it.

### F17 Classification missing or inconsistent

#12 · 2026-12-28/basware-intruders-took-historical-supplier-and-invoice · claim 1d6571170e · "verification: multi-source; credibility: 1"
  Every account of the intrusion traces to one origin, Basware's notice to customers: "Basware has confirmed" (Islington), "According to Basware" (Equans), "Basware ... on ilmoittanut" (Metsähallitus); Yle reports what customers say, and the sourcing_note says the same. Restatements are not independent confirmation. Fix: verification single-source-victim (or single-source) and credibility 2.

### Verdict

NEEDS_FIXES (truth: 3, editorial: 9, advisory: 2)

Coverage: no missed angle found (whole-run checks 19 and 20 belong to shard s1); no public Basware statement found in two searches
Claims: 32 in scope, 32 with a verdict row (F17 1, F3 3, F5 1, ok 27)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-28/basware-intruders-took-historical-supplier-and-invoice
  claim_id: "c821c52dd2"
  url_or_quote: "customers' supplier and invoice data was taken (Islington Council and Equans Belux, 2026-12-24)"
  summary: >-
    Registry summary of incident:basware-data-breach-2026-12 cites Equans Belux for data taken. https://www.equans.be/en/basware-security-incident says only "This may have exposed certain supplier and customer information" and "we cannot confirm which information, if any, was accessed in relation to individual organisations"; only Islington says taken. Fix: attribute the taking to Islington alone and say Equans reports possible exposure.
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-28/cve-2026-110355-imperia-cms-unauthenticated-server-side
  claim_id: "9958876f5d"
  url_or_quote: "The vendor confirms that server-side code execution was possible under those conditions"
  summary: >-
    "Those conditions" has no antecedent: the sentence before it is about Previdian's attempts, and the only condition stated earlier in the body is "when a PHP binary is available", which the vendor page never mentions. The vendor's conditions are "Betroffen sind ausschließlich Installationen, die imperia CMS über CGI betreiben und das Skript cgi-bin/site_active.pl aktiviert haben." Fix: "...was possible on CGI installations with cgi-bin/site_active.pl enabled".
- code: F3
  category: claim-not-supported
  entry: 2026-12-28/cve-2026-110355-imperia-cms-unauthenticated-server-side
  claim_id: "6003e4829e"
  url_or_quote: "German content management system of pirobase imperia (RCE Security, 2026-10-20)."
  summary: >-
    Registry summary of product:imperia-cms: the RCE Security page cited says nothing of Germany; it has "Product: Imperia CMS", the vendor URL on pirobase-imperia.com and "Enterprise Web Content Management". No cited imperia page states "German" (the vendor page is in German, footer "pirobase imperia GmbH"). Fix: drop "German".
- code: F5
  category: missing-citation
  entry: 2026-12-28/basware-intruders-took-historical-supplier-and-invoice
  claim_id: "936868ec22"
  url_or_quote: "Metsähallitus, a Finnish state enterprise,"
  summary: >-
    "Finnish state enterprise" is on no cited page: the Metsähallitus notice (body and raw page searched for liikelaitos/valtion/state) does not say it. Fix: drop the apposition, or cite a page that states it.
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-12-28/basware-intruders-took-historical-supplier-and-invoice
  claim_id: "4a6ef38dfe, f05d35a0d7"
  url_or_quote: "**Exposure:** organisations that use or used Basware for purchase invoices, and suppliers whose data passed through it."
  summary: >-
    The exposed population is narrowed to purchase invoices and suppliers. Equans calls Basware a provider "used to process incoming and outgoing invoices" that "may have exposed certain supplier and customer information"; ENGIE (cited) uses it for "l'envoi des factures électroniques via Peppol" and is still checking whether customer data is concerned. A team using Basware only to send invoices reads itself out. Fix: "organisations that use or used Basware for incoming or outgoing invoices, and suppliers and customers whose data passed through it", and the same scope in the action (drop "purchase").
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-12-28/basware-intruders-took-historical-supplier-and-invoice
  claim_id: "f05d35a0d7"
  url_or_quote: "ask Basware which records were taken and have accounts payable verify every bank-detail change"
  summary: >-
    Two cited facts that change what a team does are absent. Yle (cited), relaying Ramirent, says the data not yet confirmed "voivat sisältää laskutus- ja käyttäjätilitietoja" (may include billing and user-account data), so Basware user accounts need a credential and phishing check. Equans says it "disconnected its systems from Basware as a precaution" (ENGIE suspended sending, then restored the connection), so teams with an integration have a containment decision. Fix: state both, with the hedge; the Metsähallitus or RhB sentences can give way.
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-12-28/cve-2026-110355-imperia-cms-unauthenticated-server-side
  claim_id: "9958876f5d"
  url_or_quote: "its 11.8.0 release notes list two security fixes, one of them this CGI flaw"
  summary: >-
    The other fix is not named. The vendor page says (ICMS-4873) editors could execute server-side code through unescaped input fields under certain conditions, and "Wir empfehlen allen Kunden ein Update auf imperia 11.8.0." The entry says only CGI installations are affected, so a non-CGI site would not update. Fix: "the other lets editors run server-side code under certain conditions, and the vendor advises all customers to update", replacing the CGI-compatibility sentence.
- code: F8
  category: needs-more-research
  class: date
  entry: 2026-12-28/cve-2026-110355-imperia-cms-unauthenticated-server-side
  claim_id: "123f168cfd, bcae50f56a"
  url_or_quote: "where site_active.pl was reachable since 29 November"
  summary: >-
    The compromise check starts at Previdian's first sensor hit, but the cited RCE Security advisory published a working proof of concept on 20 October 2026 (the page is dated "Oct 20, 2026"). Intrusions between 20 October and 28 November are outside the action, and a host taken offline before 29 November is skipped. Fix: "since at least 20 October, when the proof of concept became public", in the action and the Detection line.
- code: F8
  category: needs-more-research
  entry: 2026-12-28/cve-2026-110355-imperia-cms-unauthenticated-server-side
  claim_id: "bcae50f56a"
  url_or_quote: "requests to `cgi-bin/site_active.pl`, above all with a `TEMPLATE` parameter"
  summary: >-
    TEMPLATE is the endpoint's normal parameter for naming a view template, so its presence does not separate an attack from use. The cited PoC shows the sign: TEMPLATE opens with {SITE_ACTIVE} and carries PHP tags and a postconvert PHPExec directive (URL-encoded in logs). Fix: replace "above all with a TEMPLATE parameter" with that sign in words.
- code: F9
  category: surface-contradiction
  class: cvss
  entry: 2026-12-28/cve-2026-110355-imperia-cms-unauthenticated-server-side
  claim_id: "488d1eb427, 6a9d039520"
  url_or_quote: "(CVSS 9.2)"
  summary: >-
    The primary source scores it differently and the entry never says so. https://www.rcesecurity.com/advisories/cve-2026-110355/ states "CVSSv4 Score: 10.0 (CVSS:4.0/AV:N/AC:L/AT:N/...)"; Previdian (and the CNA record) give 9.2 with AT:P. Fix: keep 9.2 if preferred and add one clause, e.g. "RCE Security scores it 10.0, the CVE record 9.2", cited to RCE Security and Previdian.
- code: F16
  category: org-triage
  entry: 2026-12-28/basware-intruders-took-historical-supplier-and-invoice
  claim_id: "1d6571170e"
  url_or_quote: "priority: notable"
  summary: >-
    No access vector, actor or behaviour beyond the data theft is stated (the body itself says "no attacker or entry point is named"; T1213 is the theft). By the incident bar that is routine, at most two sentences plus the relevance ground. Fix: set routine and compress (the facts the F8 findings ask for belong in the summary and action), or show a cited behaviour that lifts it.
- code: F17
  category: classification
  entry: 2026-12-28/basware-intruders-took-historical-supplier-and-invoice
  claim_id: "1d6571170e"
  url_or_quote: "verification: multi-source; credibility: 1"
  summary: >-
    Every account of the intrusion traces to one origin, Basware's notice to customers: "Basware has confirmed" (Islington), "According to Basware" (Equans), "Basware ... on ilmoittanut" (Metsähallitus); Yle reports what customers say, and the sourcing_note says the same. Restatements are not independent confirmation. Fix: verification single-source-victim (or single-source) and credibility 2.
- code: F11
  category: editorial-advisory
  entry: 2026-12-28/basware-intruders-took-historical-supplier-and-invoice
  claim_id: "57e22e3724"
  url_or_quote: "**Defender takeaway:** expect payment or account-change requests quoting genuine invoice details, and verify them through your usual trusted contact"
  summary: >-
    The takeaway repeats the action's verification step. Cut it and put "quoting genuine invoice details" into the action.
- code: F11
  category: editorial-advisory
  class: date
  entry: 2026-12-28/basware-intruders-took-historical-supplier-and-invoice
  claim_id: "614ee47648"
  url_or_quote: "Its own customer case study presents Rhätische Bahn as a user of its invoice automation"
  summary: >-
    The case study is undated but reports a 2019 rollout with figures to September 2020 ("From full implementation in 2019 to September 2020"), and it is the only Swiss link. Add "(describing a 2019 rollout)" so a reader does not take RhB for a confirmed current customer.
```

## Retro

Both entries' cached pages were small enough to print whole, which was cheaper than grepping; the scope passages added little beyond them.
The CNA score versus discloser score split showed only by reading the RCE advisory's own header; a cves[] row flagging a differing score on a cited page would surface it at composition.
