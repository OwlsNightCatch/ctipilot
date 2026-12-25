---
schema: 1
kind: vulnerability
title: "Mitel MISA-2026-0015: MiCollab and MiVB SVI vulnerabilities, 15 CVEs of which eight are confirmed exploited (CVSS 3.1 up to 10.0)"
headline: "Mitel MiCollab and MiVB SVI: 15 CVEs, eight confirmed exploited, fixed in MiCollab 10.3 HF1 and MiVB SVI R2.1.0.9-06"
summary: >
  Mitel's advisory MISA-2026-0015, revised to 3.0 on 2026-12-17, lists 15 CVEs in MiCollab 10.3 (10.3.0.18) and earlier, one of which also affects MiVB SVI R2.1.0.9-5 and earlier, and says Mitel has confirmed active exploitation of eight of them, among them the unauthenticated conferencing command injection CVE-2026-146888. Fixes are MiCollab 10.3 HF1 (10.3.0.105) and MiVB SVI R2.1.0.9-06; the hardening in KB000129466 remains and is service impacting. Previdian's sensors saw exploitation attempts from 24 December against a ninth, unauthenticated CVE-2026-155121, which Mitel does not list as exploited.
discovered_at: "2026-12-04T04:27:57Z"
updated_at: "2026-12-25T04:29:12Z"
event_date: "2026-12-02"
run_id: 2026-12-04T0355Z-intel
priority: high
immediate_action: null
tags: [vulnerabilities, rce, pre-auth, actively-exploited, patch-available]
regions: [global]
sectors: [technology]
entities: ["product:mitel-micollab", "product:mitel-mivoice-business-solution-virtual-instance-mivb-svi"]
techniques: [T1190, T1078.001, T1059]
affected_products: ["Mitel MiCollab", "Mitel MiVoice Business Solution Virtual Instance (MiVB SVI)"]
cves:
  - id: CVE-2026-146868
    cvss: "9.9"
    epss: null
    type: rce
    vector: zero-click
    auth: post-auth
    status: [exploited, patch-available, cisa-kev]
    affected: "MiCollab 10.3 (10.3.0.18) and earlier; MiVB SVI R2.1.0.9-5 and earlier"
    fixed: "MiCollab 10.3 HF1 (10.3.0.105); MiVB SVI R2.1.0.9-06"
  - id: CVE-2026-155121
    cvss: "10.0"
    epss: null
    type: rce
    vector: zero-click
    auth: pre-auth
    status: [patch-available, poc-public]
    affected: "MiCollab 10.3 (10.3.0.18) and earlier"
    fixed: "MiCollab 10.3 HF1 (10.3.0.105)"
  - id: CVE-2026-155120
    cvss: "10.0"
    epss: null
    type: rce
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "MiCollab 10.3 (10.3.0.18) and earlier"
    fixed: "MiCollab 10.3 HF1 (10.3.0.105)"
  - id: CVE-2026-155119
    cvss: "9.8"
    epss: null
    type: rce
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "MiCollab 10.3 (10.3.0.18) and earlier"
    fixed: "MiCollab 10.3 HF1 (10.3.0.105)"
  - id: CVE-2026-155117
    cvss: "7.8"
    epss: null
    type: lpe
    vector: local
    auth: post-auth
    status: [exploited, patch-available, cisa-kev]
    affected: "MiCollab 10.3 (10.3.0.18) and earlier"
    fixed: "MiCollab 10.3 HF1 (10.3.0.105)"
  - id: CVE-2026-155116
    cvss: "7.7"
    epss: null
    type: auth-bypass
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "MiCollab 10.3 (10.3.0.18) and earlier"
    fixed: "MiCollab 10.3 HF1 (10.3.0.105)"
  - id: CVE-2026-155115
    cvss: "5.3"
    epss: null
    type: logic-flaw
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "MiCollab 10.3 (10.3.0.18) and earlier"
    fixed: "MiCollab 10.3 HF1 (10.3.0.105)"
  - id: CVE-2026-155114
    cvss: "9.1"
    epss: null
    type: rce
    vector: zero-click
    auth: admin-required
    status: [patch-available]
    affected: "MiCollab 10.3 (10.3.0.18) and earlier"
    fixed: "MiCollab 10.3 HF1 (10.3.0.105)"
  - id: CVE-2026-146888
    cvss: "9.0"
    epss: null
    type: rce
    vector: zero-click
    auth: pre-auth
    status: [exploited, patch-available, cisa-kev]
    affected: "MiCollab 10.3 (10.3.0.18) and earlier"
    fixed: "MiCollab 10.3 HF1 (10.3.0.105)"
  - id: CVE-2026-155112
    cvss: "8.8"
    epss: null
    type: rce
    vector: zero-click
    auth: post-auth
    status: [exploited, patch-available, cisa-kev]
    affected: "MiCollab 10.3 (10.3.0.18) and earlier"
    fixed: "MiCollab 10.3 HF1 (10.3.0.105)"
  - id: CVE-2026-155111
    cvss: "8.1"
    epss: null
    type: rce
    vector: zero-click
    auth: pre-auth
    status: [exploited, patch-available, cisa-kev]
    affected: "MiCollab 10.3 (10.3.0.18) and earlier"
    fixed: "MiCollab 10.3 HF1 (10.3.0.105)"
  - id: CVE-2026-146857
    cvss: "7.2"
    epss: null
    type: sqli
    vector: zero-click
    auth: admin-required
    status: [exploited, patch-available, cisa-kev]
    affected: "MiCollab 10.3 (10.3.0.18) and earlier"
    fixed: "MiCollab 10.3 HF1 (10.3.0.105)"
  - id: CVE-2026-146859
    cvss: "7.2"
    epss: null
    type: rce
    vector: zero-click
    auth: admin-required
    status: [exploited, patch-available, cisa-kev]
    affected: "MiCollab 10.3 (10.3.0.18) and earlier"
    fixed: "MiCollab 10.3 HF1 (10.3.0.105)"
  - id: CVE-2026-155104
    cvss: "6.7"
    epss: null
    type: rce
    vector: local
    auth: admin-required
    status: [patch-available]
    affected: "MiCollab 10.3 (10.3.0.18) and earlier"
    fixed: "MiCollab 10.3 HF1 (10.3.0.105)"
  - id: CVE-2026-146879
    cvss: "6.5"
    epss: null
    type: auth-bypass
    vector: zero-click
    auth: pre-auth
    status: [exploited, patch-available, cisa-kev]
    affected: "MiCollab 10.3 (10.3.0.18) and earlier"
    fixed: "MiCollab 10.3 HF1 (10.3.0.105)"
sources:
  - url: "https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015"
    publisher: "Mitel (MISA-2026-0015)"
    date: "2026-12-02"
    role: primary
  - url: "https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1668/"
    publisher: "CERT-FR (CERTFR-2026-AVI-1668)"
    date: "2026-12-03"
    role: corroborating
  - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
    publisher: "CISA Known Exploited Vulnerabilities catalogue"
    date: "2026-12-18"
    role: corroborating
  - url: "https://previdian.com/CVE-2026-155121"
    publisher: "Previdian"
    date: "2026-12-18"
    role: corroborating
closed_sources: []
evidence:
  - quote: "Mitel has become aware that vulnerabilities affecting Mitel MiCollab and MiVoice Business Solution Virtual Instance (MiVB SVI) are being actively exploited."
    publisher: "Mitel (MISA-2026-0015)"
    source_url: "https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015"
  - quote: "Mitel has confirmed active exploitation of CVE-2026-146888, CVE-2026-146879, CVE-2026-146868, CVE-2026-146859, CVE-2026-146857, CVE-2026-155117, CVE-2026-155111 and CVE-2026-155112."
    publisher: "Mitel (MISA-2026-0015)"
    source_url: "https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015"
  - quote: "Mitel MiCollab SQL Injection Vulnerability"
    publisher: "CISA Known Exploited Vulnerabilities catalogue"
    source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
  - quote: "Mitel MiCollab OS Command Injection Vulnerability"
    publisher: "CISA Known Exploited Vulnerabilities catalogue"
    source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
  - quote: "Mitel MiCollab and MiVoice Unrestricted Upload of File with Dangerous Type Vulnerability"
    publisher: "CISA Known Exploited Vulnerabilities catalogue"
    source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
  - quote: "Mitel MiCollab Use of Hard-coded Credentials Vulnerability"
    publisher: "CISA Known Exploited Vulnerabilities catalogue"
    source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
  - quote: "Mitel MiCollab Initialization of a Resource with an Insecure Default Vulnerability"
    publisher: "CISA Known Exploited Vulnerabilities catalogue"
    source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
  - quote: "Mitel MiCollab Untrusted Search Path Vulnerability"
    publisher: "CISA Known Exploited Vulnerabilities catalogue"
    source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
verification: single-source
sourcing_note: >
  Mitel is the vendor and the exploitation statement is its own; CERT-FR relayed the first revision, which carried no CVE ids, and adds no independent assessment. The 24 December attempts on CVE-2026-155121 rest on Previdian's sensors alone, and Previdian labels that page's summary assessment AI-generated.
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
  - "Upgrade every MiCollab 10.3 (10.3.0.18) and earlier to 10.3 HF1 (10.3.0.105) or later and every MiVB SVI R2.1.0.9-5 and earlier to R2.1.0.9-6 or later, systems reachable from untrusted networks first, applying the KB000129466 hardening where an upgrade must wait (Mitel says it is service impacting); on any system that was reachable from an untrusted network, before or after the 2026-12-02 advisory, check for unexpected commands from the web-server or NuPoint processes, unexpected uploaded files and unexpected conferences, because patching does not remove access already gained."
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
  - at: "2026-12-18T04:35:54Z"
    run_id: 2026-12-18T0355Z-intel
    type: update
    summary: >
      Mitel revised MISA-2026-0015 to revision 3.0 on 2026-12-17: the advisory now lists 15 CVEs, confirms
      active exploitation of eight of them and releases fixes (MiCollab 10.3 HF1 and MiVB SVI
      R2.1.0.9-06), where the page had said updates were in development; the page also no longer names the
      MiCollab hardening script for v10.2 SP1 FP2 and v9.8 SP3 FP2.
    fields: [actions, body, cves, evidence, headline, sources, sourcing_note, summary, tags, techniques, title]
  - at: "2026-12-19T04:45:52Z"
    run_id: 2026-12-19T0355Z-intel
    type: update
    internal: true
    summary: >
      CISA lists CVE-2026-146857, CVE-2026-146859, CVE-2026-146868, CVE-2026-146879, CVE-2026-146888,
      CVE-2026-155111, CVE-2026-155112, CVE-2026-155117 in its Known Exploited Vulnerabilities catalog,
      which the CVE status now records.
    fields: [cves, evidence, sources]
  - at: "2026-12-25T04:29:12Z"
    run_id: 2026-12-25T0355Z-intel
    type: update
    summary: >
      Previdian reports exploitation attempts from 24 December, seen by its sensors, against the
      unauthenticated NuPoint command injection CVE-2026-155121 and lists an unverified public proof of
      concept; Mitel does not list the flaw among those it has confirmed exploited.
    fields: [actions, body, cves, sources, sourcing_note, summary]
migrated_from: null
---

Mitel's advisory MISA-2026-0015, first issued on 2026-12-02 and revised to 3.0 on 2026-12-17, says Mitel has become aware that vulnerabilities affecting MiCollab and MiVoice Business Solution Virtual Instance (MiVB SVI) are being actively exploited; revision 3.0 lists 15 CVEs with severity ratings and CVSS 3.1 base scores and rates the overall severity critical ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)). Mitel has confirmed active exploitation of CVE-2026-146888, CVE-2026-146879, CVE-2026-146868, CVE-2026-146859, CVE-2026-146857, CVE-2026-155117, CVE-2026-155111 and CVE-2026-155112, and says the remaining vulnerabilities came from internal testing or researchers and it has not confirmed their exploitation ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)). The advisory names no actor, victim or technique.

The confirmed set, as the advisory describes it: an unauthenticated command injection in the Audio, Web and Video Conferencing (AWV) component that needs prior knowledge of an active conference call identifier (CVE-2026-146888, CVSS 9.0); hard-coded embedded service-account credentials in AWV that could give an unauthenticated remote attacker unauthorized access to conferencing functionality (CVE-2026-146879, 6.5); an authenticated arbitrary file upload in the MiCollab Client Service of MiCollab and MiVB SVI (CVE-2026-146868, 9.9); an administrator-authenticated command injection and an administrator-authenticated SQL injection in AWV (CVE-2026-146859 and CVE-2026-146857, 7.2 each); an authenticated command injection in AWV (CVE-2026-155112, 8.8); execution of pre-staged content through an insecure web server configuration in AWV, unauthenticated (CVE-2026-155111, 8.1); and a local privilege escalation in NuPoint Unified Messaging through improperly validated externally supplied configuration files (CVE-2026-155117, 7.8) ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)). Not confirmed exploited are the unauthenticated NuPoint command injections CVE-2026-155121 and CVE-2026-155120 (10.0 each) and CVE-2026-155119 (9.8), the administrator-authenticated AWV command injection CVE-2026-155114 (9.1) and three lower-rated flaws, CVE-2026-155116, CVE-2026-155115 and CVE-2026-155104 ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)). Mitel adds that exploiting the vulnerabilities together can significantly amplify their impact ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)).

Mitel lists MiCollab 10.3 (10.3.0.18) and earlier and MiVB SVI R2.1.0.9-5 and earlier as affected, MiVB SVI only through CVE-2026-146868, and says the issues are corrected in MiCollab 10.3 HF1 (10.3.0.105) and MiVB SVI R2.1.0.9-06; HF1 also includes the remediation for MISA-2026-0012 ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)). HF1 adds hardening that restricts access to selected interfaces from untrusted networks, which Mitel says is service impacting to MiCollab functionality, and KB000129466 carries the hardening guidance and script for customers who cannot upgrade in time ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)).

**Exposure:** MiCollab 10.3 (10.3.0.18) and earlier, and MiVB SVI R2.1.0.9-5 and earlier for CVE-2026-146868, above all systems reachable from untrusted networks, which Mitel names as the priority ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)). Several confirmed conferencing flaws and the probed NuPoint injection need no login, so their reachability decides exposure.

**Detection:** the advisory carries no indicators or log guidance; from the CVE descriptions, hunt for commands spawned by the web-server processes of AWV and the MiCollab Client Service, unexpected commands run by NuPoint processes, files uploaded through the MiCollab Client Service, and conferences created or scheduled that no user made, the use the hard-coded service account could allow ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)). Mitel already reported active exploitation in the advisory's first revision of 2026-12-02 ([CERT-FR, 2026-12-03](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1668/)), so patching does not tell you whether a system was entered earlier.

**Defender takeaway:** upgrade to MiCollab 10.3 HF1 and MiVB SVI R2.1.0.9-06 now, systems reachable from untrusted networks first, and apply the KB000129466 hardening where the upgrade must wait, accepting the stated service impact ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)). Treat a system that was reachable from an untrusted network, including before 2026-12-02, as possibly entered until the checks above are clean.

## Update — 2026-12-11T04:40:27Z

Mitel revised the advisory on 2026-12-10 (revision 2.0, "Solution updated with additional compatibility for MiCollab hardening script"): the MiCollab hardening script is now stated as supported on v10.2 SP1 FP2 and v9.8 SP3 FP2, with instructions in KB000129466, beside the guidance and scripts for MiCollab v10.3 ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)). The affected-version row for MiVB SVI now reads R2.1.0.9 and earlier, where revision 1.0, as CERT-FR relayed it, read R2.1.0.9-2 and earlier ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)) ([CERT-FR, 2026-12-03](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1668/)). The page still says Mitel is aware the vulnerabilities are being actively exploited and that security updates are in development ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)).

## Update — 2026-12-18T04:35:54Z

Mitel revised the advisory to revision 3.0 on 2026-12-17 ("Added vulnerability descriptions, severity ratings, and CVSS v3.1 base scores; updated affected products and solution information; and revised recommended actions") ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)). It lists 15 CVEs and says Mitel has confirmed active exploitation of eight of them, CVE-2026-146888, CVE-2026-146879, CVE-2026-146868, CVE-2026-146859, CVE-2026-146857, CVE-2026-155117, CVE-2026-155111 and CVE-2026-155112 ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)).

Security updates are now released: MiCollab 10.3 HF1 (10.3.0.105) for MiCollab 10.3 (10.3.0.18) and earlier, and MiVB SVI R2.1.0.9-06 for MiVB SVI R2.1.0.9-5 and earlier, which the advisory lists as affected through CVE-2026-146868 alone ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)). The page no longer says updates are in development, and the hardening in KB000129466 stays as the step for systems that cannot upgrade yet, with the service impact Mitel states ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)). The revised page no longer names the hardening script for MiCollab v10.2 SP1 FP2 and v9.8 SP3 FP2, which revision 2.0 had listed ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)).

## Update — 2026-12-25T04:29:12Z

Previdian's page, updated 24 December, reports that its sensors observed exploitation attempts starting that day against CVE-2026-155121, the unauthenticated command injection in MiCollab's NuPoint Unified Messaging component (CVSS 10.0); Previdian says the attempts do not show that a target was vulnerable or that an attempt succeeded, and lists an unverified public proof of concept ([Previdian, 2026-12-18](https://previdian.com/CVE-2026-155121)). Mitel's advisory, revision 3.0 as of 25 December, does not include this flaw among those it has confirmed exploited ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)).
