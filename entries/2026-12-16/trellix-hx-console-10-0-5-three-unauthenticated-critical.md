---
schema: 1
kind: vulnerability
title: >
  Trellix HX Console 10.0.5 and earlier: three unauthenticated flaws (CVE-2026-13403, CVSS 4.0
  10.0); CISA lists all three as exploited
headline: >
  Trellix confirms exploited HX zero-day that could hand over internet-facing appliances; check
  Security Content 999.108
summary: >
  Trellix says it remediated a zero-day in its HX appliances that could let an unauthenticated user
  gain control of an internet-facing appliance, after reports of exploitation from a small number of
  customers that its Threat Research confirmed on 2026-12-05. Its fixes cover CVE-2026-13403, an
  SSRF that executes commands (CVSS 4.0 10.0), the authorization bypass CVE-2026-107105, which
  uploads files to the security content update directory, and the host-header authentication bypass
  CVE-2026-107101 (9.2 each). Trellix deployed automatic hotfixes from 2026-12-12; customers confirm
  Security Content 999.108 (999.208 for Managed Defense) or higher, disconnect HX-DMZ appliances and
  apply HX-DMZ Hotfix 1.
discovered_at: "2026-12-16T04:36:30Z"
updated_at: "2026-12-31T04:51:01Z"
event_date: "2026-12-14"
run_id: 2026-12-16T0355Z-intel
priority: high
immediate_action: null
tags: [vulnerabilities, rce, pre-auth, auth-bypass, actively-exploited, patch-available]
regions: [global]
sectors: [technology]
entities: ["product:trellix-hx-console"]
techniques: [T1190]
affected_products: ["Trellix HX Console"]
cves:
  - id: CVE-2026-13403
    cvss: "10.0"
    epss: null
    type: rce
    vector: zero-click
    auth: pre-auth
    status: [exploited, patch-available, cisa-kev]
    affected: "10.0.5 and all prior versions"
    fixed: "Security Content 999.108/999.208 or higher (999.109/999.209 on HX 5.3.0 to 5.3.2); HX-DMZ Hotfix 1 with 999.110/999.210"
  - id: CVE-2026-107105
    cvss: "9.2"
    epss: null
    type: auth-bypass
    vector: zero-click
    auth: pre-auth
    status: [exploited, patch-available, cisa-kev]
    affected: "10.0.5 and all prior versions"
    fixed: "Security Content 999.108/999.208 or higher (999.109/999.209 on HX 5.3.0 to 5.3.2); HX-DMZ Hotfix 1 with 999.110/999.210"
  - id: CVE-2026-107101
    cvss: "9.2"
    epss: null
    type: auth-bypass
    vector: zero-click
    auth: pre-auth
    status: [exploited, patch-available, cisa-kev]
    affected: "10.0.5 and all prior versions"
    fixed: "Security Content 999.108/999.208 or higher (999.109/999.209 on HX 5.3.0 to 5.3.2); HX-DMZ Hotfix 1 with 999.110/999.210"
sources:
  - url: "https://www.trellix.com/trust/security-update-for-trellix-hx-appliances/"
    publisher: "Trellix (Security Update for Trellix HX Appliances)"
    date: "2026-12-14"
    role: primary
  - url: "https://advisories.ncsc.nl/advisory?id=NCSC-2026-0568"
    publisher: "NCSC-NL (NCSC-2026-0568)"
    date: "2026-12-15"
    role: corroborating
  - url: "https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-155649"
    publisher: "ENISA EUVD (CNA record by Trellix, CVE-2026-13403)"
    date: "2026-12-14"
    role: corroborating
  - url: "https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-155651"
    publisher: "ENISA EUVD (CNA record by Trellix, CVE-2026-107105)"
    date: "2026-12-14"
    role: corroborating
  - url: "https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-155652"
    publisher: "ENISA EUVD (CNA record by Trellix, CVE-2026-107101)"
    date: "2026-12-14"
    role: corroborating
  - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
    publisher: "CISA Known Exploited Vulnerabilities catalogue"
    date: "2026-12-30"
    role: corroborating
closed_sources: []
evidence:
  - quote: "Trellix has released updates to HX appliances to remediate a zero-day vulnerability for which we had received reports of exploitation from a small number of HX customers."
    publisher: "Trellix"
    source_url: "https://www.trellix.com/trust/security-update-for-trellix-hx-appliances/"
  - quote: "NCSC-NL: it is known from reliable sources that these vulnerabilities were exploited. (translated from Dutch)"
    original: "Uit betrouwbare bronnen is bekend dat deze kwetsbaarheden misbruikt waren."
    publisher: "NCSC-NL"
    source_url: "https://advisories.ncsc.nl/advisory?id=NCSC-2026-0568"
  - quote: "Trellix HX Console Authentication Bypass by Spoofing Vulnerability"
    publisher: "CISA Known Exploited Vulnerabilities catalogue"
    source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
  - quote: "Trellix HX Console Authentication Bypass Using an Alternate Path or Channel Vulnerability"
    publisher: "CISA Known Exploited Vulnerabilities catalogue"
    source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
  - quote: "Trellix HX Console Server-Side Request Forgery Vulnerability"
    publisher: "CISA Known Exploited Vulnerabilities catalogue"
    source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
verification: multi-source
sourcing_note: >
  Trellix confirms the exploitation of a zero-day but does not say which of the three CVEs it was, NCSC-NL's statement rests on unnamed reliable sources, and CISA's exploited-vulnerability catalogue lists all three since 2026-12-30. Trellix's support article is behind a sign-in, and its public advisory gives the Security Content versions instead of build numbers.
confidence: medium
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: A
  credibility: 1
watchlist_hit: false
actions:
  - "Confirm every HX appliance runs the Security Content version Trellix lists for its release (999.108/999.208 or higher on HX Primary 10.0.x and 5.3.3), disconnect HX-DMZ appliances and apply HX-DMZ Hotfix 1, limit direct internet access to the controller, and restrict WebUI and SSH access to trusted IP ranges and management port 3000, as Trellix advises, because Trellix confirms reports of an exploited zero-day that could let an unauthenticated user take control of an internet-facing appliance."
  - "Ask Trellix for its indicators of compromise and check every appliance that faced the internet with Trellix's check or an offline disk image, accepting a clean result only after a reboot, and rotate PKI keys and redeploy agents on any hit, because Trellix says on-box checks may not be reliable on a compromised appliance."
updates:
  - at: "2026-12-20T15:50:42Z"
    run_id: 2026-12-20T1406Z-audit
    type: update
    summary: >
      Trellix's own advisory reports exploitation of a zero-day from a small number of HX customers, says
      the zero-day could let an unauthenticated user gain control of an internet-facing appliance,
      deployed automatic hotfixes from 2026-12-12 and requires Security Content 999.108 or higher and
      HX-DMZ Hotfix 1, and tells customers how to check for compromise.
    fields: [actions, body, cves, evidence, headline, sources, sourcing_note, summary, title, verification]
  - at: "2026-12-31T04:51:01Z"
    run_id: 2026-12-31T0355Z-intel
    type: update
    summary: >
      CISA added CVE-2026-107101, CVE-2026-107105 and CVE-2026-13403 to its Known Exploited
      Vulnerabilities catalogue on 2026-12-30, so all three are listed as exploited.
    fields: [body, classification, cves, evidence, sources, sourcing_note, title]
  - at: "2026-12-31T07:44:21Z"
    run_id: 2026-12-27T1406Z-audit
    type: correction
    summary: >
      Trellix does not ask customers to cut the console off from every untrusted network. It asks them to
      limit direct internet access to the controller and to restrict WebUI and SSH access to trusted IP
      ranges.
    fields: [actions, body]
migrated_from: null
---

NCSC-NL's advisory NCSC-2026-0568 of 2026-12-15 reports that Trellix fixed multiple flaws in HX Console 10.0.5 and released a hotfix for that version; it says the flaws can be exploited without authentication and that, according to reliable sources, they were exploited (translated from Dutch) ([NCSC-NL, 2026-12-15](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0568)). Trellix, as CNA, lists 10.0.5 and all prior versions as affected. CVE-2026-13403 is an unauthenticated server-side request forgery in an exposed PDF generation endpoint that executes arbitrary commands through a crafted query parameter (CVSS 4.0 10.0) ([ENISA EUVD, 2026-12-14](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-155649)). CVE-2026-107105 lets an unauthenticated remote attacker bypass authorization controls and upload arbitrary files to the security content update directory (9.2) ([ENISA EUVD, 2026-12-14](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-155651)). CVE-2026-107101 is an authentication bypass through host header injection that exposes protected information (9.2) ([ENISA EUVD, 2026-12-14](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-155652)). NCSC-NL names no actor, victim, date or technique ([NCSC-NL, 2026-12-15](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0568)); Trellix has since confirmed the exploitation of a zero-day without naming its CVE ([Trellix, 2026-12-14](https://www.trellix.com/trust/security-update-for-trellix-hx-appliances/)), and CISA added all three CVEs to its Known Exploited Vulnerabilities catalogue on 2026-12-30 ([CISA KEV, 2026-12-30](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)).

**Exposure:** Trellix HX Console 10.0.5 and all prior versions; Trellix says exploitation needs network access to the controller's agent-facing web service, which is typically reachable when the appliance is exposed to the public internet ([Trellix, 2026-12-14](https://www.trellix.com/trust/security-update-for-trellix-hx-appliances/)). NCSC-NL says internet reachability depends on network architecture and firewall rules, and that isolating the management interface and its endpoints on a separate management network limits external exposure ([NCSC-NL, 2026-12-15](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0568)).

**Detection:** web access logs on the console for requests to the PDF generation endpoint with unusual query parameters and for Host header values that do not match the console's own names; file creation in the security content update directory outside the vendor's update process; child processes or outbound connections from the console's web service. Review that directory after patching: Trellix says its additional security measures are designed to detect and remove malicious code and artifacts, but also that on-box checks may not be reliable on a compromised appliance and that a clean result is only confirmed after a reboot ([Trellix, 2026-12-14](https://www.trellix.com/trust/security-update-for-trellix-hx-appliances/)).

**Defender takeaway:** confirm the Security Content version Trellix lists for each appliance, HX-DMZ Hotfix 1 on HX-DMZ appliances, limit direct internet access to the controller, and restrict WebUI and SSH access to trusted IP ranges ([Trellix, 2026-12-14](https://www.trellix.com/trust/security-update-for-trellix-hx-appliances/)); treat an appliance that faced the internet before the update as a compromise suspect until Trellix's check says otherwise.

## Update — 2026-12-20T15:50:42Z

Trellix's own advisory, first posted on 2026-12-14 and last updated on 2026-12-16, says it remediated a zero-day in its HX appliances after reports of exploitation from a small number of HX customers, and that the zero-day could let an unauthenticated user gain control of an internet-facing appliance; it does not say which of CVE-2026-13403, CVE-2026-107105 and CVE-2026-107101 was exploited ([Trellix, 2026-12-14](https://www.trellix.com/trust/security-update-for-trellix-hx-appliances/)). Trellix Threat Research confirmed exploitation on 2026-12-05, Trellix released a fix on 2026-12-07, and from 2026-12-12 it deployed an automatic update (5.3.x HF2 / 10.0.x HF3) that also disables and uninstalls the HX Host Remediation Module; Security Content 999.108 and 999.208 followed on 2026-12-14, and HX-DMZ appliances need HX-DMZ Hotfix 1 and should be disconnected from the network immediately ([Trellix, 2026-12-14](https://www.trellix.com/trust/security-update-for-trellix-hx-appliances/)). Trellix tells customers to request its indicators of compromise, to check with its own tool or offline disk images, and to rotate PKI keys and redeploy agents where indicators are found ([Trellix, 2026-12-14](https://www.trellix.com/trust/security-update-for-trellix-hx-appliances/)).

## Update — 2026-12-31T04:51:01Z

CISA added CVE-2026-107101, CVE-2026-107105 and CVE-2026-13403 to its Known Exploited Vulnerabilities catalogue on 2026-12-30, so all three are now listed as exploited ([CISA KEV, 2026-12-30](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)).

## Correction — 2026-12-31T07:44:21Z

Trellix does not ask customers to cut the console off from every untrusted network. It asks them to limit direct internet access to the controller and to restrict WebUI and SSH access to trusted IP ranges. Where agents must connect from the internet, DMZ appliances and agent addresses come off the internet or go behind an inspecting proxy ([Trellix, 2026-12-14](https://www.trellix.com/trust/security-update-for-trellix-hx-appliances/)).
