---
schema: 1
kind: vulnerability
title: "Mitel MISA-2026-0015: MiCollab 10.3 and earlier and MiVB SVI R2.1.0.9 and earlier vulnerabilities exploited, no CVE ids, no security update as of 2026-12-10"
headline: "Mitel MiCollab and MiVB SVI flaws exploited, no update as of 2026-12-10; apply the service-impacting hardening"
summary: >
  Mitel advisory MISA-2026-0015 of 2026-12-02 says vulnerabilities affecting MiCollab 10.3 (10.3.0.18) and earlier and MiVoice Business Solution Virtual Instance R2.1.0.9 and earlier are being actively exploited, names no CVE ids, rates the overall severity critical, and as of 2026-12-10 (revision 2.0) still has no security update. Until updates ship, Mitel offers hardening guidance and scripts (KB000129466), the MiCollab script now also supported on v10.2 SP1 FP2 and v9.8 SP3 FP2, that restrict access to the affected services and that it says are service impacting; CERT-FR and the Canadian Cyber Centre relay the advisory.
discovered_at: "2026-12-04T04:27:57Z"
updated_at: "2026-12-11T04:40:27Z"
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
  - "Apply the Mitel hardening guidance from KB000129466 (scripts for MiCollab, supported on v10.3, v10.2 SP1 FP2 and v9.8 SP3 FP2) on every MiCollab 10.3 (10.3.0.18) or earlier and MiVB SVI R2.1.0.9 or earlier system, those reachable from untrusted networks first, accepting the service impact Mitel states, and install the security updates once MISA-2026-0015 lists them."
updates:
  - at: "2026-12-11T04:40:27Z"
    run_id: 2026-12-11T0355Z-intel
    type: update
    summary: >
      Mitel revised MISA-2026-0015 to revision 2.0 on 2026-12-10: the MiCollab hardening script is now
      supported on v10.2 SP1 FP2 and v9.8 SP3 FP2, the MiVB SVI affected-version row reads R2.1.0.9 and
      earlier where CERT-FR's relay of revision 1.0 gave R2.1.0.9-2 and earlier, and security updates are
      still in development.
    fields: [actions, body, headline, summary, title]
migrated_from: null
---

Mitel's advisory MISA-2026-0015, first issued on 2026-12-02 and last updated on 2026-12-10 (revision 2.0), says Mitel has become aware that vulnerabilities affecting MiCollab and MiVoice Business Solution Virtual Instance (MiVB SVI) are being actively exploited, and rates the overall severity as critical ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)). Affected are MiCollab 10.3 (10.3.0.18) and earlier and MiVB SVI R2.1.0.9 and earlier ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)); CERT-FR's relay of 2026-12-03 gave the MiVB SVI boundary as R2.1.0.9-2 and earlier ([CERT-FR, 2026-12-03](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1668/)). The advisory names no CVE ids, actor, victim or exploitation technique, and says security updates are in development and will be released through Mitel Security Advisories; as of 2026-12-10 the page, now revision 2.0, still says so ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)). CERT-FR states that Mitel reports actively exploited vulnerabilities without CVE ids and that fixes for MiCollab 10.3.x and MiVB SVI are pending ([CERT-FR, 2026-12-03](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1668/)), and the Canadian Cyber Centre relays that they are being exploited in the wild ([Canadian Cyber Centre, 2026-12-03](https://cyber.gc.ca/en/alerts-advisories/mitel-security-advisory-av26-1227)).

Until updates ship, Mitel offers configuration hardening guidance and scripts in Knowledge Base article KB000129466 that restrict access to the affected services, and states that the mitigations are service impacting to MiCollab and MiVB SVI functionality, so customers should weigh the operational impact against their exposure ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)).

**Exposure:** MiCollab 10.3 (10.3.0.18) and earlier and MiVB SVI R2.1.0.9 and earlier, above all systems accessible from untrusted networks, which is where Mitel directs the mitigations ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)). The advisory does not say which services are affected.

**Detection:** the advisory and the two relays describe no exploitation behavior, indicator or log source, so nothing beyond a review of which MiCollab and MiVB SVI services are reachable from untrusted networks can be derived from them.

**Defender takeaway:** apply the hardening measures from KB000129466 now on every affected system, those reachable from untrusted networks first, and accept the stated service impact until Mitel ships updates, then install them; Mitel says the advisory and the knowledge-base article will be updated as new information becomes available ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)).

## Update — 2026-12-11T04:40:27Z

Mitel revised the advisory on 2026-12-10 (revision 2.0, "Solution updated with additional compatibility for MiCollab hardening script"): the MiCollab hardening script is now stated as supported on v10.2 SP1 FP2 and v9.8 SP3 FP2, with instructions in KB000129466, beside the guidance and scripts for MiCollab v10.3 ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)). The affected-version row for MiVB SVI now reads R2.1.0.9 and earlier, where revision 1.0, as CERT-FR relayed it, read R2.1.0.9-2 and earlier ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)) ([CERT-FR, 2026-12-03](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1668/)). The page still says Mitel is aware the vulnerabilities are being actively exploited and that security updates are in development ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)).
