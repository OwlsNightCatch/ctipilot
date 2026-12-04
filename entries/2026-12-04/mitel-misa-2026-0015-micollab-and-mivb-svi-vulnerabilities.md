---
schema: 1
kind: vulnerability
title: "Mitel MISA-2026-0015: MiCollab 10.3 and earlier and MiVB SVI R2.1.0.9-2 and earlier vulnerabilities actively exploited, no CVE ids, no update as of 2026-12-04"
headline: "Mitel MiCollab and MiVB SVI flaws exploited, no update as of 2026-12-04; apply the service-impacting hardening"
summary: >
  Mitel advisory MISA-2026-0015 of 2026-12-02 says vulnerabilities affecting MiCollab 10.3 (10.3.0.18) and earlier and MiVoice Business Solution Virtual Instance R2.1.0.9-2 and earlier are being actively exploited, names no CVE ids, rates the overall severity critical, and as of 2026-12-04 is still revision 1.0 with no security update. Until updates ship, Mitel offers hardening guidance and scripts (KB000129466) that restrict access to the affected services and that it says are service impacting; CERT-FR and the Canadian Cyber Centre relay the advisory.
discovered_at: "2026-12-04T04:27:57Z"
updated_at: null
event_date: "2026-12-02"
run_id: 2026-12-04T0355Z-intel
priority: high
immediate_action: null
tags: [vulnerabilities, actively-exploited, no-patch]
regions: [global]
sectors: [technology]
entities: ["product:mitel-micollab", "product:mitel-mivoice-business-solution-virtual-instance-mivb-svi"]
techniques: [T1190]
affected_products: ["Mitel MiCollab", "Mitel MiVoice Business Solution Virtual Instance (MiVB SVI)"]
cves: []
sources:
  - url: "https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015"
    publisher: "Mitel (MISA-2026-0015)"
    date: "2026-12-02"
    role: primary
  - url: "https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1668/"
    publisher: "CERT-FR (CERTFR-2026-AVI-1668)"
    date: "2026-12-03"
    role: corroborating
  - url: "https://cyber.gc.ca/en/alerts-advisories/mitel-security-advisory-av26-1227"
    publisher: "Canadian Centre for Cyber Security (AV26-1227)"
    date: "2026-12-03"
    role: corroborating
closed_sources: []
evidence:
  - quote: "Mitel has become aware that vulnerabilities affecting Mitel MiCollab and MiVoice Business Solution Virtual Instance (MiVB SVI) are being actively exploited."
    publisher: "Mitel (MISA-2026-0015)"
    source_url: "https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015"
  - quote: "Security updates are in development and will be released through Mitel Security Advisories as soon as they are available."
    publisher: "Mitel (MISA-2026-0015)"
    source_url: "https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015"
verification: single-source
sourcing_note: >
  Mitel is the vendor and the exploitation statement is its own; CERT-FR and the Canadian Cyber Centre restate it without adding an independent assessment. The advisory carries no CVE ids and no score.
confidence: high
references:
  - 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: A
  credibility: 2
watchlist_hit: false
actions:
  - "Apply the Mitel hardening guidance from KB000129466 (scripts for MiCollab) on every MiCollab 10.3 (10.3.0.18) or earlier and MiVB SVI R2.1.0.9-2 or earlier system, those reachable from untrusted networks first, accepting the service impact Mitel states, and install the security updates once MISA-2026-0015 lists them."
updates: []
migrated_from: null
---

Mitel's advisory MISA-2026-0015, first issued and last updated on 2026-12-02 (revision 1.0), says Mitel has become aware that vulnerabilities affecting MiCollab and MiVoice Business Solution Virtual Instance (MiVB SVI) are being actively exploited, and rates the overall severity as critical ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)). Affected are MiCollab 10.3 (10.3.0.18) and earlier and MiVB SVI R2.1.0.9-2 and earlier ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)). The advisory names no CVE ids, actor, victim or exploitation technique, and says security updates are in development and will be released through Mitel Security Advisories; as of 2026-12-04 the page is still revision 1.0 ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)). CERT-FR states that Mitel reports actively exploited vulnerabilities without CVE ids and that fixes for MiCollab 10.3.x and MiVB SVI are pending ([CERT-FR, 2026-12-03](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1668/)), and the Canadian Cyber Centre relays that they are being exploited in the wild ([Canadian Cyber Centre, 2026-12-03](https://cyber.gc.ca/en/alerts-advisories/mitel-security-advisory-av26-1227)).

Until updates ship, Mitel offers configuration hardening guidance and scripts in Knowledge Base article KB000129466 that restrict access to the affected services, and states that the mitigations are service impacting to MiCollab and MiVB SVI functionality, so customers should weigh the operational impact against their exposure ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)).

**Exposure:** MiCollab 10.3 (10.3.0.18) and earlier and MiVB SVI R2.1.0.9-2 and earlier, above all systems accessible from untrusted networks, which is where Mitel directs the mitigations ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)). The advisory does not say which services are affected.

**Detection:** the advisory and the two relays describe no exploitation behavior, indicator or log source, so nothing beyond a review of which MiCollab and MiVB SVI services are reachable from untrusted networks can be derived from them.

**Defender takeaway:** apply the hardening measures from KB000129466 now on every affected system, those reachable from untrusted networks first, and accept the stated service impact until Mitel ships updates, then install them; Mitel says the advisory and the knowledge-base article will be updated as new information becomes available ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)).
