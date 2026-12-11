**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-11T05:32:16Z · ended_at=2026-12-11T05:38:53Z · duration_seconds=397

## Verification report: 2026-12-11T0355Z-intel (iter2.s3, role post-fix)

### Deltas

- 17 PLUME rebuild guidance attributed to NetScaler via GTIG and split by VPX/SDX/MPX: confirmed fixed against the GTIG 'Cleaning and Recovering Compromised Devices' passage
- 18 PLUME actions[0] per-platform rebuild paths: confirmed fixed (VPX fresh instance, SDX factory reset and redeploy, MPX NetScaler Support)
- 19 PLUME network egress line is GTIG's recommendation to block outbound SMB/WinRM/RPC from w3wp.exe: confirmed fixed
- 25 Xerox exploitation/CVSS scoping: the exploitation and CVSS scoping is right against XRX26-022, but the same sourcing_note still says Xerox states no authentication requirement (XRX26-022 states an unauthenticated remote vector), and the update never reached XRX26-016 v7 (2026-11-13); two new F4 findings
- 26 PLUME headline now says stolen keys and the zero-day reopen patched servers: confirmed fixed (GTIG: re-establish access to previously compromised and recently patched SharePoint servers)
- 28 Vapor Panda 'in a subset of recovered transcripts': confirmed fixed against the CrowdStrike new-details page
- 31 Vapor Panda two new implants plus Cobalt Strike newly reported, no deployment observed: confirmed fixed against Table 1
- 32 FortiManager CISA alert source, evidence quote, cisa-kev tag and sourcing_note: confirmed; CISA alert and cisa-kev recipe (added 2026-12-10) match
- 33 TeamCity CISA alert source, evidence, cisa-kev tag, sourcing_note: confirmed; headline and summary keeping watchTowr's attempts is acceptable
- 37 Vapor Panda implant names Pressgang and Graphode given in section and record: confirmed fixed; new finding on the omitted 'one telecom provider' bound of the identity-layer sentence

### F3 Citation does not support the claim

#5 · 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries · claim 8f34763c4f · "The actor harvested signed SAML responses from verbose SSO debug logs on two identity provider servers, and also obtained the domain's krbtgt account hash, forged a golden ticket and reached a likely domain controller through a reverse SSH tunnel to its infrastructure"
  The page scopes all of it to one victim: 'At one targeted telecom provider, VAPOR PANDA targeted the identity layer. They harvested signed SAML responses from verbose SSO debug logs on two identity provider (IdP) servers. VAPOR PANDA also obtained the domain's krbtgt account hash, forged a golden ticket ...' (https://www.crowdstrike.com/en-us/blog/new-details-vapor-panda-global-artex-campaign/). The section drops the bound and reads as general actor tradecraft; add 'at one telecommunications provider'.
  class: scope

#6 · 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries · claim 4b97cdecf0 · "signed SAML responses harvested from SSO debug logs, a forged golden ticket and a device-code phishing page against a government entity in North America"
  (low confidence) The series ends in 'against a government entity in North America', which can be read as the target of all three items. The page puts the SAML harvest and golden ticket at 'one targeted telecom provider' and only the two phishing pages at 'a North America-based government entity' (https://www.crowdstrike.com/en-us/blog/new-details-vapor-panda-global-artex-campaign/). Separate the victims in the clause.
  class: scope

#7 · 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries · claim b2e24d4fb5 · "signed SAML responses harvested from SSO debug logs, a forged golden ticket and a device-code phishing page against a government entity in North America"
  (low confidence) Same ambiguity as the summary clause: the page attributes the SAML harvest and golden ticket to one telecom provider and the device-code phishing page to a North America-based government entity; the record summary lets 'against a government entity in North America' cover all three.
  class: scope

### F4 Unsupported / hallucinated facts

#1 · 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november · claim 2e5f596b61 · "the pre-authentication, remote nature recorded for the CVEs is CISA's description of the PHP flaws, since Xerox does not state an authentication requirement"
  The XRX26-022 bulletin this fire added to sources[] does state it: 'Both vulnerabilities can be exploited by an unauthenticated remote attacker who sends crafted HTTP requests over the network ... No user interaction is required' and 'exploited remotely without authentication or user interaction', with CVSS:4.0/AV:N/PR:N/UI:N (https://security.business.xerox.com/wp-content/uploads/2026/12/Xerox-Security-Bulletin-XRX26-022-SPAR-Release-122.xxx_.056.31800-R26-08-Fixes-PHP2Shell-.pdf). Only XRX26-016 is silent on it. Rewrite the sentence to say XRX26-022 states the unauthenticated remote vector and XRX26-016 does not; the cves[].auth and vector values then rest on Xerox as well as CISA.
  class: scope

#2 · 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november · claim 968934b225 · "Xerox's security bulletin XRX26-016, updated on 2026-11-06, ... Fiery patches are due between 2026-11-09 and 2026-11-23 and the Worldwide Ticketing Tool fix is in development."
  Xerox's bulletin index (https://security.business.xerox.com/en-us/documents/bulletins/) lists XRX26-016 as 'v7 ... November 13, 2026', and the v7 PDF (https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v7.pdf) says 'Updated: November 13, 2026', 'Our Product Security team has completed its review', 'Worldwide Ticketing Tool | Remediated | Fix applied by Xerox; no customer action required' and 'Supplies Tracker | Remediated | Vulnerable PHP component removed by Xerox'. The entry cites only the superseded v6 (2026-11-06) and states 'fix is in development' as current. Same stale state elsewhere: the Exposure line 'says its review of other products is still underway', the first paragraph 'Worldwide Ticketing Tool fix is in development', and the Fiery lines. Fix: read v7 and add a dated update record and section (Ticketing Tool and Supplies Tracker remediated, review complete, Fiery dates unchanged), then correct the summary, body and cves[] wording; the sources[] primary should point at v7.
  class: revision

#3 · 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november · claim 07e2bda271 · "Worldwide Ticketing Tool (bulletin XRX26-016 of 2026-11-06)' in affected and 'Worldwide Ticketing Tool fix in development (bulletin of 2026-11-06)' in fixed"
  XRX26-016 v7 (2026-11-13) lists 'Worldwide Ticketing Tool | Remediated | Fix applied by Xerox; no customer action required', so the affected and fixed fields keep a superseded state of the product (see the finding on claim 968934b225 for the page and v7 URL). Remove the product from affected or state it as remediated by Xerox without customer action.
  class: revision

#4 · 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november · claim 372fb0b214 · "Worldwide Ticketing Tool (bulletin XRX26-016 of 2026-11-06)' in affected and 'Worldwide Ticketing Tool fix in development (bulletin of 2026-11-06)' in fixed"
  Same as claim 07e2bda271 for CVE-2026-109619: XRX26-016 v7 (2026-11-13) says 'Worldwide Ticketing Tool | Remediated | Fix applied by Xerox; no customer action required'; the affected and fixed fields keep the superseded 'fix in development' state.
  class: revision

### Verdict

NEEDS_FIXES (truth: 5, editorial: 0, advisory: 2)

Coverage: no missed angle found (the Xerox XRX26-016 v7 delta is raised as F4 findings on the entry)
Claims: 56 in scope, 56 with a verdict row (F3 3, F4 4, ok 49)

### Findings summary (machine-readable)

```yaml
- code: F4
  category: hallucinated-fact
  class: scope
  entry: 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november
  claim_id: 2e5f596b61
  url_or_quote: "the pre-authentication, remote nature recorded for the CVEs is CISA's description of the PHP flaws, since Xerox does not state an authentication requirement"
  summary: "The XRX26-022 bulletin this fire added to sources[] does state it: 'Both vulnerabilities can be exploited by an unauthenticated remote attacker who sends crafted HTTP requests over the network ... No user interaction is required' and 'exploited remotely without authentication or user interaction', with CVSS:4.0/AV:N/PR:N/UI:N (https://security.business.xerox.com/wp-content/uploads/2026/12/Xerox-Security-Bulletin-XRX26-022-SPAR-Release-122.xxx_.056.31800-R26-08-Fixes-PHP2Shell-.pdf). Only XRX26-016 is silent on it. Rewrite the sentence to say XRX26-022 states the unauthenticated remote vector and XRX26-016 does not; the cves[].auth and vector values then rest on Xerox as well as CISA."
- code: F4
  category: hallucinated-fact
  class: revision
  entry: 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november
  claim_id: 968934b225
  url_or_quote: "Xerox's security bulletin XRX26-016, updated on 2026-11-06, ... Fiery patches are due between 2026-11-09 and 2026-11-23 and the Worldwide Ticketing Tool fix is in development."
  summary: "Xerox's bulletin index (https://security.business.xerox.com/en-us/documents/bulletins/) lists XRX26-016 as 'v7 ... November 13, 2026', and the v7 PDF (https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v7.pdf) says 'Updated: November 13, 2026', 'Our Product Security team has completed its review', 'Worldwide Ticketing Tool | Remediated | Fix applied by Xerox; no customer action required' and 'Supplies Tracker | Remediated | Vulnerable PHP component removed by Xerox'. The entry cites only the superseded v6 (2026-11-06) and states 'fix is in development' as current. Same stale state elsewhere: the Exposure line 'says its review of other products is still underway', the first paragraph 'Worldwide Ticketing Tool fix is in development', and the Fiery lines. Fix: read v7 and add a dated update record and section (Ticketing Tool and Supplies Tracker remediated, review complete, Fiery dates unchanged), then correct the summary, body and cves[] wording; the sources[] primary should point at v7."
- code: F4
  category: hallucinated-fact
  class: revision
  entry: 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november
  claim_id: 07e2bda271
  url_or_quote: "Worldwide Ticketing Tool (bulletin XRX26-016 of 2026-11-06)' in affected and 'Worldwide Ticketing Tool fix in development (bulletin of 2026-11-06)' in fixed"
  summary: "XRX26-016 v7 (2026-11-13) lists 'Worldwide Ticketing Tool | Remediated | Fix applied by Xerox; no customer action required', so the affected and fixed fields keep a superseded state of the product (see the finding on claim 968934b225 for the page and v7 URL). Remove the product from affected or state it as remediated by Xerox without customer action."
- code: F4
  category: hallucinated-fact
  class: revision
  entry: 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november
  claim_id: 372fb0b214
  url_or_quote: "Worldwide Ticketing Tool (bulletin XRX26-016 of 2026-11-06)' in affected and 'Worldwide Ticketing Tool fix in development (bulletin of 2026-11-06)' in fixed"
  summary: "Same as claim 07e2bda271 for CVE-2026-109619: XRX26-016 v7 (2026-11-13) says 'Worldwide Ticketing Tool | Remediated | Fix applied by Xerox; no customer action required'; the affected and fixed fields keep the superseded 'fix in development' state."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries
  claim_id: 8f34763c4f
  url_or_quote: "The actor harvested signed SAML responses from verbose SSO debug logs on two identity provider servers, and also obtained the domain's krbtgt account hash, forged a golden ticket and reached a likely domain controller through a reverse SSH tunnel to its infrastructure"
  summary: "The page scopes all of it to one victim: 'At one targeted telecom provider, VAPOR PANDA targeted the identity layer. They harvested signed SAML responses from verbose SSO debug logs on two identity provider (IdP) servers. VAPOR PANDA also obtained the domain's krbtgt account hash, forged a golden ticket ...' (https://www.crowdstrike.com/en-us/blog/new-details-vapor-panda-global-artex-campaign/). The section drops the bound and reads as general actor tradecraft; add 'at one telecommunications provider'."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries
  claim_id: 4b97cdecf0
  url_or_quote: "signed SAML responses harvested from SSO debug logs, a forged golden ticket and a device-code phishing page against a government entity in North America"
  summary: "(low confidence) The series ends in 'against a government entity in North America', which can be read as the target of all three items. The page puts the SAML harvest and golden ticket at 'one targeted telecom provider' and only the two phishing pages at 'a North America-based government entity' (https://www.crowdstrike.com/en-us/blog/new-details-vapor-panda-global-artex-campaign/). Separate the victims in the clause."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries
  claim_id: b2e24d4fb5
  url_or_quote: "signed SAML responses harvested from SSO debug logs, a forged golden ticket and a device-code phishing page against a government entity in North America"
  summary: "(low confidence) Same ambiguity as the summary clause: the page attributes the SAML harvest and golden ticket to one telecom provider and the device-code phishing page to a North America-based government entity; the record summary lets 'against a government entity in North America' cover all three."
```

## Retro

The Xerox bulletin cache held only the versioned v6 PDF URL; the bulletins index page (fetched fresh) was the only place that showed v7 of 2026-11-13, so living vendor bulletins with versioned file names need an index check.
XRX26-016 grep hits on the v6 body looked complete; a cheap 'is there a newer revision' probe of the publisher index per cited versioned PDF would catch this earlier.
none otherwise: scope file with pre-located passages and page-by-page pages block worked well.
