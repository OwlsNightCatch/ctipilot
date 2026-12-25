**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-25T04:33:03Z · ended_at=2026-12-25T04:39:28Z · duration_seconds=385

## Verification report: 2026-12-25T0355Z-intel (iter1.s3, role first)

### F3 Citation does not support the claim

#2 · 2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command · claim b78f7ce8b5 · "a flaw in the Listing Framework (used by the admin panel and Data API) that could allow arbitrary code execution"
  This fire swapped the sentence's citation from movabletype.org mt-933 to Six Apart Japan and JVN. Neither says the Listing Framework is used by the admin panel or Data API (the JVN page never mentions a Listing Framework; the sixapart.jp page only lists "mt.cgi, mt-data-api.cgi のアクセス制限" as a mitigation). The fact is on https://movabletype.org/news/2026/12/mt-933-released.html ("used internally by the Admin Panel (mt.cgi) and the Data API (mt-data-api.cgi)"). Restore that citation on the clause.
  class: attribution

#3 · 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing · claim 798163dd6c · "Review the application and server logs for unknown administrator or user accounts, accounts created and later deleted, unexpected changes to administrator rights, scan actions, Site Servers or configuration changes nobody made, plugin files you did not install under `[install dir]/server/lib-ext/`"
  PaperCut lists these as separate checks, not log searches: only the create-then-delete and rights changes are "App log entries". Unknown accounts, changes to scan actions or Site Servers, and "Plugin files you didn't install in `[install dir]/server/lib-ext/`" are account-list, configuration and filesystem checks. As written a responder looks for plugin files and unknown accounts in the logs. Split by data source (accounts and configuration in the admin console, lib-ext on disk, app log and server.log, network logs).
  class: scope

### F4 Unsupported / hallucinated facts

#1 · 2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command · "Six Apart's Movable Type content management system has two flaws the vendor says are being attacked, and CISA added both"
  The main analysis's first sentence is superseded by this fire's update: title, headline, summary and section now say three flaws are exploited (sixapart.jp note of 24 December 15:00: "CVE-2026-139968 についても攻撃を観測しています"; JVN: attacks exploiting CVE-2026-139968 and CVE-2026-144980 observed). The sentence still says two. Say three flaws are attacked, two of which CISA added on 2026-12-23.
  class: count

#4 · 2026-12-25/railaway-web-shop-data-theft-at-sbb-subsidiary-partner · claim e0b3aeb865 · "RailAway (SBB subsidiary): data of about 31,000 web-shop customers downloaded via a technology partner's flaw"
  The only cited page (Swissinfo) nowhere says RailAway is an SBB subsidiary (neither the extract nor the raw page has "Tochter"). It is true: the Keystone-ATS wire says "RailAway SA est une filiale des CFF" (https://www.bluewin.ch/fr/infos/economie/une-faille-informatique-touche-31-000-clients-de-railaway-li.3727687) and nau.ch says "SBB-Tochter RailAway". Add that source (it also fixes the F8 below) and state it in the body.
  class: attribution

### F8 Needs more research

#5 · 2026-12-25/railaway-web-shop-data-theft-at-sbb-subsidiary-partner · "download address and birth-date data of about 31,000 RailAway web-shop customers"
  The stolen data set is under-reported. The same-day Keystone-ATS wire lists "des noms, des prénoms, des adresses postales, des adresses électroniques ainsi que des dates de naissance", varying by profile, with payment data, passwords and phone numbers not compromised (https://www.bluewin.ch/fr/infos/economie/une-faille-informatique-touche-31-000-clients-de-railaway-li.3727687, same text on watson.ch and blick.ch). Names and e-mail addresses are the phishing vector the Defender takeaway omits. Add them to headline, summary, body, takeaway and registry summary, citing that page. 20 Minuten FR says RailAway issued its own communiqué; I could not locate it.
  class: scope

#6 · 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing · "Exposure: NG and MF servers reachable from the internet, including through a reverse proxy, are the ones being exploited"
  The body never says which versions are affected or what a version 24 or earlier site must do; only the summary mentions that 24 and earlier get no backport. CERT-FR (cited) lists "versions 24 et antérieures", 25.0.x before 25.0.15 and 26.0.x before 26.0.8 for both NG and MF, and PaperCut says "upgrade to version 26 as soon as you can and then apply the release". Add both to the Exposure line or Defender takeaway, since a v24 site must upgrade to 26 now rather than wait for 29 December.
  class: version

### F11 Editorial / less-is-more flags

#7 · 2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command · claim 0eaec2e595 · "Upgrade to 9.3.3, 9.0.13 or 8.8.9 (Premium 2.21), or delete mt-wizard.cgi and restrict the Data API and mt.cgi."
  This fire replaced "until then delete" with "or delete", which reads as an equal alternative. movabletype.org calls these "temporary mitigation steps" for those who cannot upgrade and says upgrading "is the only way to fully resolve the issues" (the 24 December Japanese note does say update or mitigate). Restore "until you can upgrade".
  class: modality

#8 · 2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command · claim b78f7ce8b5 · "(text injection into password-reset e-mails); Attacks on CVE-2026-139968 were observed by 24 December"
  Capital "Attacks" after a semicolon in the edited analysis sentence. Start a new sentence.

#9 · 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing · claim b761e70ecd · "NG and MF servers reachable from the internet, including through a reverse proxy, are the ones being exploited"
  PaperCut says "targeted exploitation of servers that can be reached from the internet". "Are the ones being exploited" drops "targeted" and reads as if every exposed server is being hit. Write "are the ones under targeted exploitation".
  class: modality

### Verdict

NEEDS_FIXES (truth: 4, editorial: 2, advisory: 3)

Coverage: no missed angle found in shard scope; whole-run checks 19 and 20 belong to shard s1
Claims: 37 in scope, 37 with a verdict row (F3 2, F4 1, ok 34)

### Findings summary (machine-readable)

```yaml
- code: F4
  category: hallucinated-fact
  class: count
  entry: 2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command
  url_or_quote: >-
    Six Apart's Movable Type content management system has two flaws the vendor says are being attacked, and CISA added both
  summary: >-
    The main analysis's first sentence is superseded by this fire's update: title, headline, summary and section now say three flaws are exploited (sixapart.jp note of 24 December 15:00: "CVE-2026-139968 についても攻撃を観測しています"; JVN: attacks exploiting CVE-2026-139968 and CVE-2026-144980 observed). The sentence still says two. Say three flaws are attacked, two of which CISA added on 2026-12-23.
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command
  claim_id: "b78f7ce8b5"
  url_or_quote: >-
    a flaw in the Listing Framework (used by the admin panel and Data API) that could allow arbitrary code execution
  summary: >-
    This fire swapped the sentence's citation from movabletype.org mt-933 to Six Apart Japan and JVN. Neither says the Listing Framework is used by the admin panel or Data API (the JVN page never mentions a Listing Framework; the sixapart.jp page only lists "mt.cgi, mt-data-api.cgi のアクセス制限" as a mitigation). The fact is on https://movabletype.org/news/2026/12/mt-933-released.html ("used internally by the Admin Panel (mt.cgi) and the Data API (mt-data-api.cgi)"). Restore that citation on the clause.
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing
  claim_id: "798163dd6c"
  url_or_quote: >-
    Review the application and server logs for unknown administrator or user accounts, accounts created and later deleted, unexpected changes to administrator rights, scan actions, Site Servers or configuration changes nobody made, plugin files you did not install under `[install dir]/server/lib-ext/`
  summary: >-
    PaperCut lists these as separate checks, not log searches: only the create-then-delete and rights changes are "App log entries". Unknown accounts, changes to scan actions or Site Servers, and "Plugin files you didn't install in `[install dir]/server/lib-ext/`" are account-list, configuration and filesystem checks. As written a responder looks for plugin files and unknown accounts in the logs. Split by data source (accounts and configuration in the admin console, lib-ext on disk, app log and server.log, network logs).
- code: F4
  category: hallucinated-fact
  class: attribution
  entry: 2026-12-25/railaway-web-shop-data-theft-at-sbb-subsidiary-partner
  claim_id: "e0b3aeb865"
  url_or_quote: >-
    RailAway (SBB subsidiary): data of about 31,000 web-shop customers downloaded via a technology partner's flaw
  summary: >-
    The only cited page (Swissinfo) nowhere says RailAway is an SBB subsidiary (neither the extract nor the raw page has "Tochter"). It is true: the Keystone-ATS wire says "RailAway SA est une filiale des CFF" (https://www.bluewin.ch/fr/infos/economie/une-faille-informatique-touche-31-000-clients-de-railaway-li.3727687) and nau.ch says "SBB-Tochter RailAway". Add that source (it also fixes the F8 below) and state it in the body.
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-12-25/railaway-web-shop-data-theft-at-sbb-subsidiary-partner
  url_or_quote: >-
    download address and birth-date data of about 31,000 RailAway web-shop customers
  summary: >-
    The stolen data set is under-reported. The same-day Keystone-ATS wire lists "des noms, des prénoms, des adresses postales, des adresses électroniques ainsi que des dates de naissance", varying by profile, with payment data, passwords and phone numbers not compromised (https://www.bluewin.ch/fr/infos/economie/une-faille-informatique-touche-31-000-clients-de-railaway-li.3727687, same text on watson.ch and blick.ch). Names and e-mail addresses are the phishing vector the Defender takeaway omits. Add them to headline, summary, body, takeaway and registry summary, citing that page. 20 Minuten FR says RailAway issued its own communiqué; I could not locate it.
- code: F8
  category: needs-more-research
  class: version
  entry: 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing
  url_or_quote: >-
    Exposure: NG and MF servers reachable from the internet, including through a reverse proxy, are the ones being exploited
  summary: >-
    The body never says which versions are affected or what a version 24 or earlier site must do; only the summary mentions that 24 and earlier get no backport. CERT-FR (cited) lists "versions 24 et antérieures", 25.0.x before 25.0.15 and 26.0.x before 26.0.8 for both NG and MF, and PaperCut says "upgrade to version 26 as soon as you can and then apply the release". Add both to the Exposure line or Defender takeaway, since a v24 site must upgrade to 26 now rather than wait for 29 December.
- code: F11
  category: editorial-advisory
  class: modality
  entry: 2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command
  claim_id: "0eaec2e595"
  url_or_quote: >-
    Upgrade to 9.3.3, 9.0.13 or 8.8.9 (Premium 2.21), or delete mt-wizard.cgi and restrict the Data API and mt.cgi.
  summary: >-
    This fire replaced "until then delete" with "or delete", which reads as an equal alternative. movabletype.org calls these "temporary mitigation steps" for those who cannot upgrade and says upgrading "is the only way to fully resolve the issues" (the 24 December Japanese note does say update or mitigate). Restore "until you can upgrade".
- code: F11
  category: editorial-advisory
  entry: 2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command
  claim_id: "b78f7ce8b5"
  url_or_quote: >-
    (text injection into password-reset e-mails); Attacks on CVE-2026-139968 were observed by 24 December
  summary: >-
    Capital "Attacks" after a semicolon in the edited analysis sentence. Start a new sentence.
- code: F11
  category: editorial-advisory
  class: modality
  entry: 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing
  claim_id: "b761e70ecd"
  url_or_quote: >-
    NG and MF servers reachable from the internet, including through a reverse proxy, are the ones being exploited
  summary: >-
    PaperCut says "targeted exploitation of servers that can be reached from the internet". "Are the ones being exploited" drops "targeted" and reads as if every exposed server is being hit. Write "are the ones under targeted exploitation".
```

## Retro

The RailAway entry rests on one short German ticker; a second-language wire copy of the same statement (Keystone-ATS) carried the full data categories, which cost four searches to surface.
A composer-side check for citation swaps on changed sentences would have caught the Movable Type admin-panel clause.
