**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-27T16:08:38Z · ended_at=2026-12-27T16:23:57Z · duration_seconds=919

## Verification report: 2026-12-27T1406Z-audit (iter1.s3, role first)

### F3 Citation does not support the claim

#1 · 2026-08-03/cve-2026-18577-n-able-n-central-auth-bypass-exploited · claim 45be8a02ce · "actions[0]: "hunt every server that ran an older build while reachable from the internet for new accounts, a renamed tunnel client and a kernel driver in a remote-support tool's ProgramData directory""
  Sophos puts the renamed cloudflared "on several hosts" reached from the console and the k.sys driver in C:\ProgramData\AnyDesk on victim Windows hosts; the N-central server is an AlmaLinux 9 appliance, and this fire's own correction says Sophos does not say the account was created on it. Fix: aim the hunt at the managed endpoints and domain reachable from the server, keeping only server-side checks a cited page names.
  class: actions

#2 · 2026-08-03/cve-2026-18577-n-able-n-central-auth-bypass-exploited · claim f6967fb2a3 · "section 2026-08-12: "while Huntress's own post now says almost all cloud-hosted servers are patched ([The Record, 2026-08-10])""
  The Record carries no such statement; Huntress's post does ("As of publication of this latest update, almost all of the cloud-hosted servers are now patched"). Fix: cite Huntress for that clause and drop the relative "now".
  class: attribution

#3 · 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack · claim c7fa797be6 · "section 2026-10-15: "CVE-2025-41450 (March 2025), which Censys says could allow an unauthenticated actor to log in as an administrator""
  Censys page: "CVE-2025-41450, disclosed in March 2025, allowed an unauthenticated actor to log in as an administrator using a code that could be computed from the current calendar date"; only CVE-2025-41451/41452 are "could allow". This fire's correction introduced the hedge; the earlier wording was right. Fix: restore the flat statement.
  class: modality

#4 · 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack · claim b077edfdee · "section 2026-12-27: "Censys says CVE-2025-41450 could allow an unauthenticated administrator login""
  Censys page: "CVE-2025-41450, disclosed in March 2025, allowed an unauthenticated actor to log in as an administrator using a code that could be computed from the current calendar date"; only CVE-2025-41451/41452 are "could allow". Fix: drop this half of the correction (and restore the earlier clause).
  class: modality

#5 · 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack · claim 27684d3e7b · "section and record summary 2026-12-27: "Three statements were firmer than their sources.""
  The Censys statement was not firmer than its source (Censys page: "CVE-2025-41450, disclosed in March 2025, allowed an unauthenticated actor to log in as an administrator using a code that could be computed from the current calendar date"; only CVE-2025-41451/41452 are "could allow".), so the count is wrong. Fix: after restoring the Censys wording, rewrite the summary and section as the facts they state.
  class: count

#6 · 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws · claim 14f7f8fc06 · ""NGINX Plus 37.2.0.1 and 37.0.7.1 do not fix the mail proxy flaw CVE-2026-113425: every build before 37.3.0.1 and 37.0.8.1 is affected." (cited to Wiz)"
  Wiz's NGINX Plus table covers only CVE-2026-123633 and CVE-2026-123007; for CVE-2026-113425 it gives only the Open Source range "0.5.33-1.31.8". Fix: cite the F5 NGINX Plus release notes (https://docs.nginx.com/nginx/releases/, already in sources[]), which list the mail proxy fix under 37.3.0.1 and 37.0.8.1 and not under 37.2.0.1 or 37.0.7.1.
  class: fix

#7 · 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws · claim 0b304451e8 · ""R33 is affected by CVE-2026-123007 and CVE-2026-123633 as well, and no fix is listed for R33 to R36 ([Wiz, 2026-11-18])""
  Wiz gives "R33; 37.0.0" as first affected and 37.x fixes, and never names R34, R35 or R36. CERT.at says "Für NGINX Plus R33 bis R36 sind derzeit keine Updates verfügbar." Fix: cite CERT.at for the no-fix clause.
  class: scope

#10 · 2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol · claim 90948470c2 · ""The Linux, ARM and PLC-vendor runtimes (Control for Linux SL, Linux ARM SL, PFC100 and PFC200 SL, PLCnext SL, Raspberry Pi SL and others) are fixed in 4.24.0.0 ... ([Limes Security, 2026-12-02])""
  The Limes page says only "the update for the Linux-based runtimes (4.24.0.0) followed on December 17, 2026" and names no PFC100, PFC200 or PLCnext SL. This fire replaced the CERT@VDE citation that carried the list. Fix: cite CODESYS Security Advisory 2026-17 (already in sources[]), which lists every product and 4.24.0.0.
  class: attribution

#11 · 2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol · claim abb1f16bf3 · ""Windows and RTE products (Control RTE SL, Control Win SL, the Runtime Toolkit, Gateway, HMI SL and others) are fixed in 3.5.22.50." (covered by the Limes citation)"
  The Limes page says "Update Windows-based products and toolkits to version 3.5.22.50" and names no CODESYS Gateway or HMI (SL). Fix: cite CODESYS Security Advisory 2026-17 for the paragraph.
  class: attribution

#12 · 2026-12-02/xen-orchestra-appliance-unauthenticated-api-updater · claim 8167475259 · "cves[CVE-2026-91974] status: [poc-public, patch-available]"
  (low confidence) Neither the updater flaw's GHSA-49m6-wr7w-2vch nor VSA-2026-071 carries a proof of concept; the only support is NCSC's post-level "Proof of Concept Available" over three CVEs, while the headline gives the public PoC to the LDAP bypass. Fix: drop poc-public from CVE-2026-91974 unless a page shows an updater PoC.
  class: exploitation

### F5 Claims missing inline citation

#8 · 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws · claim a6bd7ca265 · "cves[CVE-2026-121810]: "NGINX Plus before 37.3.0.1 and 37.0.8.1 and R33 to R36" / "none for NGINX Plus R33 to R36""
  This fire widened R34 to R33, but no cited page gives R33 for the HTTP/3 flaw: Wiz's Plus rows cover the two HTTP/2 flaws only and CERT.at says "R33 (nur CVE-2026-113425)". F5's CVE record does list R33, is not cited, and sourcing_note does not account for it. Fix: state in sourcing_note that F5's own CVE record lists R33 for this flaw while CERT.at lists R33 for the mail proxy flaw only.
  class: scope

### F8 Needs more research

#13 · 2026-12-02/xen-orchestra-appliance-unauthenticated-api-updater · "section: "Anyone who can read the XCP-ng host's XenStore access log, or a central copy of it, can take over the appliance""
  The cited GHSA-2rm4 also says an unprivileged user on appliances before 6.10.0 "can retrieve the password with `xo.getAllObjects`" and take control. That changes who may already hold the password. Fix: append "as can, before 6.10.0, any unprivileged Xen Orchestra user through xo.getAllObjects".
  class: scope

### F9 Surface contradiction

#9 · 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws · "CERT.at: "CVE-2026-113425: 37.1.0 bis 37.2.0 sowie 37.0.0 bis 37.0.7""
  The cited CERT.at range excludes 37.2.0.1 and 37.0.7.1 from the mail proxy flaw, while the new section and cves row say every build before 37.3.0.1 and 37.0.8.1 is affected (F5 release notes and CVE record). The entry resolves this silently. Fix: keep F5's range and say in the section or sourcing_note that CERT.at gives a narrower one.
  class: version

### F11 Editorial / less-is-more flags

#14 · 2026-12-02/xen-orchestra-appliance-unauthenticated-api-updater · ""The password flaw was missing here:""
  Narrates the edit in reader-facing text. Fix: start at "A password set for the `xoa` SSH account through XenStore stands there in clear text."

#15 · 2026-12-17/drupal-core-sa-core-2026-020-cve-2026-154269-json-api-access · ""The takeaway had read as if every release below 11.3 were without one.""
  Edit narration about an internal part of the entry; the preceding sentence already states the fact. Fix: cut the sentence.

#16 · 2026-08-03/cve-2026-18577-n-able-n-central-auth-bypass-exploited · "record summary 2026-12-27: "Build 2026.3.1.7 does not close this flaw for good.""
  The section also corrects the Sophos description (PhantomKiller, where the domain account was created); the summary omits that. Fix: add one sentence.

#17 · 2026-08-03/cve-2026-18577-n-able-n-central-auth-bypass-exploited · ""this window has repeatedly carried", "this pipeline's earlier coverage", "this pipeline has tracked", "already covered in the prior entries""
  (pre-existing) Workflow wording in reader-facing text of earlier sections and a cves field.

#18 · 2026-08-24/bacs-halbjahresbericht-2026-1-poland-sabotage-dream-job · "record summary 2026-12-27: "No source links the help-desk case BACS describes to Expel's SynkLoader case ...""
  The section also corrects the fake-invoice ranking; the summary omits it. Fix: add one sentence.

#19 · 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack · "record summary 2026-12-27: "Three statements were firmer than their sources.""
  The summary narrates the edit and states no fact; the section names only two of the three changes (the KEV web-report wording is missing). Fix: state the corrected facts.

#20 · 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws · "record summary 2026-12-27: "NGINX Plus 37.2.0.1 and 37.0.7.1 do not fix the mail proxy flaw CVE-2026-113425 ...""
  The summary omits the other change of the section and cves rows (R33 affected, no fix for R33 to R36).

#21 · 2026-11-26/1password-employee-github-account-backend-compromise · "record summary 2026-12-27: "The copied contact details are names, email addresses and the language setting, not sign-in addresses.""
  The section also corrects the bot-token 404 scope; the summary omits it.

#22 · 2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol · "record summary 2026-12-27: "CODESYS released version 4.24.0.0 on 2026-12-17 ...""
  The section also reports VIVAVIS news (CU73x on release 5.x newly affected, a 9.x fixpack) and the fire changed the Dec 05 section's counts; the summary states neither.

### Verdict

NEEDS_FIXES (truth: 9, editorial: 3, advisory: 10)

Coverage: no missed angle found (the whole-run checks belong to s1)
Claims: 107 in scope, 107 with a verdict row (F3 10, F5 1, ok 96)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: actions
  entry: 2026-08-03/cve-2026-18577-n-able-n-central-auth-bypass-exploited
  claim_id: 45be8a02ce
  url_or_quote: 'actions[0]: "hunt every server that ran an older build while reachable from the internet for new accounts, a renamed tunnel client and a kernel driver in a remote-support tool''s ProgramData directory"'
  summary: 'Sophos puts the renamed cloudflared "on several hosts" reached from the console and the k.sys driver in C:\ProgramData\AnyDesk on victim Windows hosts; the N-central server is an AlmaLinux 9 appliance, and this fire''s own correction says Sophos does not say the account was created on it. Fix: aim the hunt at the managed endpoints and domain reachable from the server, keeping only server-side checks a cited page names.'
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-08-03/cve-2026-18577-n-able-n-central-auth-bypass-exploited
  claim_id: f6967fb2a3
  url_or_quote: 'section 2026-08-12: "while Huntress''s own post now says almost all cloud-hosted servers are patched ([The Record, 2026-08-10])"'
  summary: 'The Record carries no such statement; Huntress''s post does ("As of publication of this latest update, almost all of the cloud-hosted servers are now patched"). Fix: cite Huntress for that clause and drop the relative "now".'
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack
  claim_id: c7fa797be6
  url_or_quote: 'section 2026-10-15: "CVE-2025-41450 (March 2025), which Censys says could allow an unauthenticated actor to log in as an administrator"'
  summary: 'Censys page: "CVE-2025-41450, disclosed in March 2025, allowed an unauthenticated actor to log in as an administrator using a code that could be computed from the current calendar date"; only CVE-2025-41451/41452 are "could allow". This fire''s correction introduced the hedge; the earlier wording was right. Fix: restore the flat statement.'
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack
  claim_id: b077edfdee
  url_or_quote: 'section 2026-12-27: "Censys says CVE-2025-41450 could allow an unauthenticated administrator login"'
  summary: 'Censys page: "CVE-2025-41450, disclosed in March 2025, allowed an unauthenticated actor to log in as an administrator using a code that could be computed from the current calendar date"; only CVE-2025-41451/41452 are "could allow". Fix: drop this half of the correction (and restore the earlier clause).'
- code: F3
  category: claim-not-supported
  class: count
  entry: 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack
  claim_id: 27684d3e7b
  url_or_quote: 'section and record summary 2026-12-27: "Three statements were firmer than their sources."'
  summary: 'The Censys statement was not firmer than its source (Censys page: "CVE-2025-41450, disclosed in March 2025, allowed an unauthenticated actor to log in as an administrator using a code that could be computed from the current calendar date"; only CVE-2025-41451/41452 are "could allow".), so the count is wrong. Fix: after restoring the Censys wording, rewrite the summary and section as the facts they state.'
- code: F3
  category: claim-not-supported
  class: fix
  entry: 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws
  claim_id: 14f7f8fc06
  url_or_quote: '"NGINX Plus 37.2.0.1 and 37.0.7.1 do not fix the mail proxy flaw CVE-2026-113425: every build before 37.3.0.1 and 37.0.8.1 is affected." (cited to Wiz)'
  summary: 'Wiz''s NGINX Plus table covers only CVE-2026-123633 and CVE-2026-123007; for CVE-2026-113425 it gives only the Open Source range "0.5.33-1.31.8". Fix: cite the F5 NGINX Plus release notes (https://docs.nginx.com/nginx/releases/, already in sources[]), which list the mail proxy fix under 37.3.0.1 and 37.0.8.1 and not under 37.2.0.1 or 37.0.7.1.'
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws
  claim_id: 0b304451e8
  url_or_quote: '"R33 is affected by CVE-2026-123007 and CVE-2026-123633 as well, and no fix is listed for R33 to R36 ([Wiz, 2026-11-18])"'
  summary: 'Wiz gives "R33; 37.0.0" as first affected and 37.x fixes, and never names R34, R35 or R36. CERT.at says "Für NGINX Plus R33 bis R36 sind derzeit keine Updates verfügbar." Fix: cite CERT.at for the no-fix clause.'
- code: F5
  category: missing-citation
  class: scope
  entry: 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws
  claim_id: a6bd7ca265
  url_or_quote: 'cves[CVE-2026-121810]: "NGINX Plus before 37.3.0.1 and 37.0.8.1 and R33 to R36" / "none for NGINX Plus R33 to R36"'
  summary: 'This fire widened R34 to R33, but no cited page gives R33 for the HTTP/3 flaw: Wiz''s Plus rows cover the two HTTP/2 flaws only and CERT.at says "R33 (nur CVE-2026-113425)". F5''s CVE record does list R33, is not cited, and sourcing_note does not account for it. Fix: state in sourcing_note that F5''s own CVE record lists R33 for this flaw while CERT.at lists R33 for the mail proxy flaw only.'
- code: F9
  category: surface-contradiction
  class: version
  entry: 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws
  url_or_quote: 'CERT.at: "CVE-2026-113425: 37.1.0 bis 37.2.0 sowie 37.0.0 bis 37.0.7"'
  summary: 'The cited CERT.at range excludes 37.2.0.1 and 37.0.7.1 from the mail proxy flaw, while the new section and cves row say every build before 37.3.0.1 and 37.0.8.1 is affected (F5 release notes and CVE record). The entry resolves this silently. Fix: keep F5''s range and say in the section or sourcing_note that CERT.at gives a narrower one.'
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol
  claim_id: 90948470c2
  url_or_quote: '"The Linux, ARM and PLC-vendor runtimes (Control for Linux SL, Linux ARM SL, PFC100 and PFC200 SL, PLCnext SL, Raspberry Pi SL and others) are fixed in 4.24.0.0 ... ([Limes Security, 2026-12-02])"'
  summary: 'The Limes page says only "the update for the Linux-based runtimes (4.24.0.0) followed on December 17, 2026" and names no PFC100, PFC200 or PLCnext SL. This fire replaced the CERT@VDE citation that carried the list. Fix: cite CODESYS Security Advisory 2026-17 (already in sources[]), which lists every product and 4.24.0.0.'
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol
  claim_id: abb1f16bf3
  url_or_quote: '"Windows and RTE products (Control RTE SL, Control Win SL, the Runtime Toolkit, Gateway, HMI SL and others) are fixed in 3.5.22.50." (covered by the Limes citation)'
  summary: 'The Limes page says "Update Windows-based products and toolkits to version 3.5.22.50" and names no CODESYS Gateway or HMI (SL). Fix: cite CODESYS Security Advisory 2026-17 for the paragraph.'
- code: F3
  category: claim-not-supported
  class: exploitation
  entry: 2026-12-02/xen-orchestra-appliance-unauthenticated-api-updater
  claim_id: '8167475259'
  url_or_quote: 'cves[CVE-2026-91974] status: [poc-public, patch-available]'
  summary: '(low confidence) Neither the updater flaw''s GHSA-49m6-wr7w-2vch nor VSA-2026-071 carries a proof of concept; the only support is NCSC''s post-level "Proof of Concept Available" over three CVEs, while the headline gives the public PoC to the LDAP bypass. Fix: drop poc-public from CVE-2026-91974 unless a page shows an updater PoC.'
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-12-02/xen-orchestra-appliance-unauthenticated-api-updater
  url_or_quote: 'section: "Anyone who can read the XCP-ng host''s XenStore access log, or a central copy of it, can take over the appliance"'
  summary: 'The cited GHSA-2rm4 also says an unprivileged user on appliances before 6.10.0 "can retrieve the password with `xo.getAllObjects`" and take control. That changes who may already hold the password. Fix: append "as can, before 6.10.0, any unprivileged Xen Orchestra user through xo.getAllObjects".'
- code: F11
  category: editorial-advisory
  entry: 2026-12-02/xen-orchestra-appliance-unauthenticated-api-updater
  url_or_quote: '"The password flaw was missing here:"'
  summary: 'Narrates the edit in reader-facing text. Fix: start at "A password set for the `xoa` SSH account through XenStore stands there in clear text."'
- code: F11
  category: editorial-advisory
  entry: 2026-12-17/drupal-core-sa-core-2026-020-cve-2026-154269-json-api-access
  url_or_quote: '"The takeaway had read as if every release below 11.3 were without one."'
  summary: 'Edit narration about an internal part of the entry; the preceding sentence already states the fact. Fix: cut the sentence.'
- code: F11
  category: editorial-advisory
  entry: 2026-08-03/cve-2026-18577-n-able-n-central-auth-bypass-exploited
  url_or_quote: 'record summary 2026-12-27: "Build 2026.3.1.7 does not close this flaw for good."'
  summary: 'The section also corrects the Sophos description (PhantomKiller, where the domain account was created); the summary omits that. Fix: add one sentence.'
- code: F11
  category: editorial-advisory
  entry: 2026-08-03/cve-2026-18577-n-able-n-central-auth-bypass-exploited
  url_or_quote: '"this window has repeatedly carried", "this pipeline''s earlier coverage", "this pipeline has tracked", "already covered in the prior entries"'
  summary: (pre-existing) Workflow wording in reader-facing text of earlier sections and a cves field.
- code: F11
  category: editorial-advisory
  entry: 2026-08-24/bacs-halbjahresbericht-2026-1-poland-sabotage-dream-job
  url_or_quote: 'record summary 2026-12-27: "No source links the help-desk case BACS describes to Expel''s SynkLoader case ..."'
  summary: 'The section also corrects the fake-invoice ranking; the summary omits it. Fix: add one sentence.'
- code: F11
  category: editorial-advisory
  entry: 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack
  url_or_quote: 'record summary 2026-12-27: "Three statements were firmer than their sources."'
  summary: 'The summary narrates the edit and states no fact; the section names only two of the three changes (the KEV web-report wording is missing). Fix: state the corrected facts.'
- code: F11
  category: editorial-advisory
  entry: 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws
  url_or_quote: 'record summary 2026-12-27: "NGINX Plus 37.2.0.1 and 37.0.7.1 do not fix the mail proxy flaw CVE-2026-113425 ..."'
  summary: The summary omits the other change of the section and cves rows (R33 affected, no fix for R33 to R36).
- code: F11
  category: editorial-advisory
  entry: 2026-11-26/1password-employee-github-account-backend-compromise
  url_or_quote: 'record summary 2026-12-27: "The copied contact details are names, email addresses and the language setting, not sign-in addresses."'
  summary: The section also corrects the bot-token 404 scope; the summary omits it.
- code: F11
  category: editorial-advisory
  entry: 2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol
  url_or_quote: 'record summary 2026-12-27: "CODESYS released version 4.24.0.0 on 2026-12-17 ..."'
  summary: The section also reports VIVAVIS news (CU73x on release 5.x newly affected, a 9.x fixpack) and the fire changed the Dec 05 section's counts; the summary states neither.
```

## Retro

The 1015-line scope file needed two Reads; page-by-page greps then settled most claims.
The cached drupal.org bodies are bot-challenge pages and needed WebFetch of classic.drupal.org.
Change: save the WebFetch text of walled pages into quote-bodies so verifiers can grep it.
