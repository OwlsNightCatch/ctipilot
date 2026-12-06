---
schema: 1
kind: vulnerability
title: "Mitel MiCollab 10.3 and earlier, MISA-2026-0012: five unauthenticated AWV flaws, among them a blind command injection (CVE-2026-133323, CVSS 3.1 10.0)"
headline: "Mitel MiCollab AWV flaws exploited; CERT-FR knows of compromises, NCSC-NL says patched servers may be hit too"
summary: >
  Mitel's advisory MISA-2026-0012 of 2026-11-16, revised on 2026-11-24 to list the CVE ids, covers five flaws in the Audio, Web and Video Conferencing (AWV) component of MiCollab 10.3 (10.3.0.18) and earlier, led by an unauthenticated blind command injection scored CVSS 3.1 10.0 (CVE-2026-133323) and an unauthenticated XML injection scored 9.0 that could run commands (CVE-2026-133303). CISA added all five to its Known Exploited Vulnerabilities catalogue on 2026-11-25 without naming an actor, victim or technique, while Mitel's own page says nothing on attacks; Accenture APEX Labs reports exploitation before Mitel's 2026-11-16 advisory, with web-shell activity at one victim before 23:00 UTC on 2026-11-15 and root within about 30 minutes, CERT-FR's alert of 2026-12-02 says it knows of several compromises and lists indicators to hunt, among them files in the Windows temp directory, and NCSC-NL raised its advisory to High/High on 2026-12-01, saying it sees signals that already-updated systems may also have been compromised and that the cause is unknown, so a patched server cannot be assumed clean. Mitel offers a patch through its portal (KB000129195) and says the risk may be mitigated by restricting external access to the AWV component; the 10.3.0.18 release that Mitel named as the fix for its July advisory is itself in the affected range.
discovered_at: "2026-11-18T05:11:00Z"
updated_at: "2026-12-06T14:55:25Z"
event_date: "2026-11-16"
run_id: 2026-11-18T0356Z-intel
priority: high
immediate_action: null
tags: [vulnerabilities, rce, pre-auth, actively-exploited, cisa-kev, patch-available]
regions: [global]
sectors: [technology]
entities: ["product:mitel-micollab"]
techniques: [T1190, T1059, T1505.003, T1558.003, T1685.006, T1078.002, T1560, T1068, T1041, T1105, T1087.002, T1552.001, T1572]
affected_products: ["Mitel MiCollab"]
cves:
  - id: CVE-2026-133323
    cvss: "10.0"
    epss: null
    type: rce
    vector: zero-click
    auth: pre-auth
    status: [cisa-kev, exploited, patch-available]
    affected: "MiCollab 10.3 (10.3.0.18) and earlier, Audio, Web and Video Conferencing component"
    fixed: "patch for release 10.3 (10.3.0.18), KB000129195, or a later release"
  - id: CVE-2026-133303
    cvss: "9.0"
    epss: null
    type: rce
    vector: zero-click
    auth: pre-auth
    status: [cisa-kev, exploited, patch-available]
    affected: "MiCollab 10.3 (10.3.0.18) and earlier, Audio, Web and Video Conferencing component"
    fixed: "patch for release 10.3 (10.3.0.18), KB000129195, or a later release"
  - id: CVE-2026-133275
    cvss: "5.3"
    epss: null
    type: logic-flaw
    vector: zero-click
    auth: pre-auth
    status: [cisa-kev, exploited, patch-available]
    affected: "MiCollab 10.3 (10.3.0.18) and earlier, Audio, Web and Video Conferencing component"
    fixed: "patch for release 10.3 (10.3.0.18), KB000129195, or a later release"
  - id: CVE-2026-133311
    cvss: "5.9"
    epss: null
    type: info-disclosure
    vector: zero-click
    auth: pre-auth
    status: [cisa-kev, exploited, patch-available]
    affected: "MiCollab 10.3 (10.3.0.18) and earlier, Audio, Web and Video Conferencing component"
    fixed: "patch for release 10.3 (10.3.0.18), KB000129195, or a later release"
  - id: CVE-2026-133324
    cvss: "5.3"
    epss: null
    type: auth-bypass
    vector: zero-click
    auth: pre-auth
    status: [cisa-kev, exploited, patch-available]
    affected: "MiCollab 10.3 (10.3.0.18) and earlier, Audio, Web and Video Conferencing component"
    fixed: "patch for release 10.3 (10.3.0.18), KB000129195, or a later release"
sources:
  - url: "https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0012"
    publisher: "Mitel (MISA-2026-0012)"
    date: "2026-11-16"
    role: primary
  - url: "https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0006"
    publisher: "Mitel (MISA-2026-0006)"
    date: "2026-07-22"
    role: corroborating
  - url: "https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1547/"
    publisher: "CERT-FR (CERTFR-2026-AVI-1547)"
    date: "2026-11-17"
    role: corroborating
  - url: "https://wid.cert-bund.de/.well-known/csaf/white/2026/wid-sec-w-2026-4608.json"
    publisher: "BSI CERT-Bund (WID-SEC-W-2026-4608, CSAF record revision 2)"
    date: "2026-11-25"
    role: corroborating
  - url: "https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-130382"
    publisher: "ENISA EUVD (EUVD-2026-130382)"
    date: "2026-11-19"
    role: corroborating
  - url: "https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-130376"
    publisher: "ENISA EUVD (EUVD-2026-130376)"
    date: "2026-11-19"
    role: corroborating
  - url: "https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-130372"
    publisher: "ENISA EUVD (EUVD-2026-130372)"
    date: "2026-11-19"
    role: corroborating
  - url: "https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-130381"
    publisher: "ENISA EUVD (EUVD-2026-130381)"
    date: "2026-11-19"
    role: corroborating
  - url: "https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-130384"
    publisher: "ENISA EUVD (EUVD-2026-130384)"
    date: "2026-11-19"
    role: corroborating
  - url: "https://www.cisa.gov/news-events/alerts/2026/11/25/cisa-adds-10-known-exploited-vulnerabilities-catalog"
    publisher: "CISA"
    date: "2026-11-25"
    role: corroborating
  - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
    publisher: "CISA KEV catalogue"
    date: "2026-11-25"
    role: corroborating
  - url: "https://accenture.github.io/cyber-intelligence/micollab-exploitation/"
    publisher: "Accenture APEX Labs"
    date: "2026-11-24"
    role: corroborating
  - url: "https://advisories.ncsc.nl/csaf/v2/2026/ncsc-2026-0514.json"
    publisher: "NCSC-NL (advisory NCSC-2026-0514, CSAF record, version 1.0.1)"
    date: "2026-12-01"
    role: corroborating
  - url: "https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-018/"
    publisher: "CERT-FR (alert CERTFR-2026-ALE-018)"
    date: "2026-12-02"
    role: corroborating
closed_sources: []
evidence:
  - quote: "could allow an unauthenticated attacker to conduct a blind command injection attack due to insufficient parameter sanitization."
    publisher: "Mitel (MISA-2026-0012)"
    source_url: "https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0012"
  - quote: "the risk may be mitigated by restricting external access to the AWV component."
    publisher: "Mitel (MISA-2026-0012)"
    source_url: "https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0012"
  - quote: "Mitel MiCollab contains an improper neutralization of special elements used in an OS command (OS command injection) vulnerability in its Audio, Web, and Video Conferencing (AWV) component that could allow an unauthenticated attacker to execute arbitrary system commands."
    publisher: "CISA KEV catalogue"
    source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
  - quote: "We have high confidence in this judgment based on evidence from one victim organization showing web shell activity before 23:00 UTC on 15 November 2026."
    publisher: "Accenture APEX Labs"
    source_url: "https://accenture.github.io/cyber-intelligence/micollab-exploitation/"
  - quote: "A clean MiCollab log and an uncompromised perimeter proxy, on their own, do not demonstrate that a MiCollab server was unaffected."
    publisher: "Accenture APEX Labs"
    source_url: "https://accenture.github.io/cyber-intelligence/micollab-exploitation/"
  - quote: "signals that malicious actors may have succeeded in also compromising systems that have already been updated"
    original: "signalen dat kwaadwillenden er mogelijk in geslaagd zijn om ook systemen die reeds upgedate zijn te compromitteren"
    publisher: "NCSC-NL (advisory NCSC-2026-0514, CSAF record, version 1.0.1)"
    source_url: "https://advisories.ncsc.nl/csaf/v2/2026/ncsc-2026-0514.json"
  - quote: "CERT-FR is aware of several compromises in which these vulnerabilities were exploited, with strong suspicions that an automated agent was used"
    original: "Le CERT-FR a connaissance de plusieurs compromissions dans lesquelles ces vulnérabilités ont été exploitées avec de forts soupçons de l'utilisation d'un agent automatisé."
    publisher: "CERT-FR (alert CERTFR-2026-ALE-018)"
    source_url: "https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-018/"
verification: multi-source
sourcing_note: >-
  Mitel discloses its own flaws and CERT-FR and BSI restate them, while exploitation rests on
  Accenture APEX Labs' evidence from two victims, which gives no flaw ids, NCSC-NL's assessment of
  2026-12-01, which names CVE-2026-133323, and CERT-FR's alert of 2026-12-02 (revised 2026-12-03),
  which ties its indicator list to no single flaw. Mitel's advisory, at revision 2.0 as of 2026-12-06, makes no exploitation statement, and the APEX
  page prints only "Published November 2026", so its 2026-11-24 date is the Last-Modified
  value the page carried when first read.
confidence: high
references: ["2026-07-24/mitel-micollab-awv-unauth-command-injection", "2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities"]
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: A
  credibility: 2
watchlist_hit: false
actions:
  - "On every MiCollab on 10.3 (10.3.0.18) or earlier whose AWV component was reachable from outside, including through a MiVoice Border Gateway web proxy and including servers already patched, take a forensic image first, then apply Mitel's patch KB000129195 (after moving to 10.3.0.18 where needed), restrict external access to the Audio, Web and Video Conferencing component, compare the server's logs with proxy and WAF logs, search the Windows hosts the server can reach for the temp-directory files CERT-FR lists, and on any sign of compromise reset the LDAP connector account and any Kerberoastable service accounts and rotate administrator, SIP trunk and file-share credentials, because APEX Labs found exploitation before Mitel's advisory, root within about 30 minutes and directory credentials taken from the LDAP configuration, and NCSC-NL reports signals that updated systems may also have been compromised."
updates:
  - at: "2026-11-20T05:11:16Z"
    run_id: 2026-11-20T0356Z-intel
    type: improvement
    summary: >
      MITRE assigned CVE ids to all five flaws on 2026-11-19: CVE-2026-133323 for the CVSS 10.0 command
      injection and CVE-2026-133303 for the 9.0 XML injection, with CVE-2026-133275, CVE-2026-133311 and
      CVE-2026-133324 for the three medium flaws. Mitel's advisory page still lists only its own tracking
      ids.
    fields: [title, summary, cves, sources, body, entities]
  - at: "2026-11-26T05:05:30Z"
    run_id: 2026-11-26T0356Z-intel
    type: update
    summary: >
      CISA added all five MiCollab AWV flaws, among them the unauthenticated CVSS 10.0 command injection, to its Known
      Exploited Vulnerabilities catalogue on 2026-11-25 without naming an actor, victim or technique; Mitel's advisory,
      revised to version 2.0 on 2026-11-24, now lists the CVE ids and makes no exploitation statement. Priority moves to
      high.
    fields: [title, headline, summary, priority, tags, techniques, cves, sources, evidence, verification, sourcing_note, actions, body, updated_at]
  - at: "2026-11-27T04:52:00Z"
    run_id: 2026-11-27T0355Z-intel
    type: update
    summary: >
      Accenture APEX Labs reports that the AWV flaws were exploited before Mitel's advisory and patch: web-shell activity at one
      victim before 23:00 UTC on 2026-11-15, root within about 30 minutes, directory credentials recovered from MiCollab's LDAP
      configuration and used against a domain controller, local logs edited, and a second organisation's server talking to the
      same actor since 2026-11-09. A patched server cannot be assumed clean.
    fields: [title, headline, summary, techniques, sources, evidence, sourcing_note, actions, body, updated_at]
  - at: "2026-11-29T14:38:37Z"
    run_id: 2026-11-29T1406Z-audit
    type: correction
    internal: true
    summary: >
      A BSI CERT-Bund source record whose last citation an earlier record removed is dropped, and a dated
      sentence in the 2026-11-26 section loses a process word and is narrowed to what its sources state.
    fields: [sources, body]
  - at: "2026-12-02T12:04:39Z"
    run_id: 2026-12-02T1135Z-intel
    type: update
    summary: >
      NCSC-NL revised its MiCollab advisory on 2026-12-01 and raised it to High/High, citing observed
      exploitation of CVE-2026-133323 and security updates that may not be sufficient; it says it receives
      signals that already-updated systems may also have been compromised and does not yet know whether
      the same or other unfixed flaws are used. NCSC-NL names no actor, victim or technique, and Mitel's
      advisory is unchanged at revision 2.0.
    fields: [actions, body, evidence, headline, sources, sourcing_note, summary]
  - at: "2026-12-02T19:01:35Z"
    run_id: 2026-12-02T1823Z-intel
    type: update
    summary: >
      CERT-FR published alert CERTFR-2026-ALE-018 on 2026-12-02, saying it knows of several compromises in
      which the five AWV flaws were exploited and listing indicators to hunt, among them files named
      lsass.dmp and sec.hiv in the Windows temp directory. The alert names no actor, victim or vector, and
      as of 2026-12-02 Mitel's advisory is unchanged at revision 2.0.
    fields: [actions, body, evidence, headline, sources, sourcing_note, summary, title]
  - at: "2026-12-06T14:55:25Z"
    run_id: 2026-12-06T1406Z-audit
    type: update
    summary: >
      CERT-FR's alert, revised on 2026-12-03, adds Mitel's MISA-2026-0015: new exploited flaws without CVE
      ids or a fix yet in MiCollab 10.3.0.18 and earlier and MiVoice Business SVI R2.1.0.9-2 and earlier.
      CERT-FR also says it strongly suspects an automated agent was used in the compromises it knows of.
      The Windows files in the 2026-12-02 update are described by type, among them an LSASS memory dump
      and a saved registry hive, the action points to the temp-directory files CERT-FR lists, and the
      sourcing note states what each exploitation source ties to a flaw.
    fields: [body, evidence, references, sourcing_note, actions]
migrated_from: null
---

Mitel's advisory MISA-2026-0012, first issued on 2026-11-16, covers five flaws in the Audio, Web and Video Conferencing (AWV) component of MiCollab 10.3 (10.3.0.18) and earlier; Mitel's revision 2.0 of 2026-11-24 lists the CVE identifiers against its tracking ids ([Mitel, 2026-11-16](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0012)). MTLVULN-1864 lets an unauthenticated attacker conduct a blind command injection through insufficient parameter sanitization and is scored CVSS 3.1 10.0 with changed scope; MTLVULN-1862 lets an unauthenticated attacker leverage pre-staged malicious content for an XML injection that could run arbitrary commands, scored 9.0 with high attack complexity ([Mitel, 2026-11-16](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0012)). Three further flaws are rated Medium: an unauthenticated arbitrary file upload (MTLVULN-1861, 5.3), unauthorized access that needs a random identifier or pre-staged content (MTLVULN-1863, 5.9) and an authentication bypass (MTLVULN-1877, 5.3) ([Mitel, 2026-11-16](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0012)).

Accenture APEX Labs reports exploitation before the advisory: web-shell activity at one victim before 23:00 UTC on 2026-11-15, root within about 30 minutes, and the credentials stored for MiCollab's LDAP connector used against a domain controller 32 minutes after the first request ([Accenture APEX Labs, 2026-11-24](https://accenture.github.io/cyber-intelligence/micollab-exploitation/)). APEX gives no flaw ids for these steps ([Accenture APEX Labs, 2026-11-24](https://accenture.github.io/cyber-intelligence/micollab-exploitation/)).

The fix is a patch for release 10.3 (10.3.0.18), delivered through knowledge-base article KB000129195, or an upgrade to a later release that Mitel does not name; Mitel directs customers without access to the article to an authorised partner ([Mitel, 2026-11-16](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0012)). Mitel's July advisory named 10.3 (10.3.0.18) as the release that fixed its earlier AWV command injection, so a system moved there in July is inside the new affected range ([Mitel, 2026-07-22](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0006)). CERT-FR lists the advisory on 2026-11-17 ([CERT-FR, 2026-11-17](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1547/)) and, in its 2026-12-02 alert (translated from French), says it knows of several compromises through the five flaws ([CERT-FR, 2026-12-02](https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-018/)); BSI's revision of 2026-11-25 rates it critical and says active exploitation was reported ([BSI, 2026-11-25](https://wid.cert-bund.de/.well-known/csaf/white/2026/wid-sec-w-2026-4608.json)).

**Exposure:** MiCollab 10.3 (10.3.0.18) and earlier whose AWV component external users can reach, including through a reverse proxy or MiVoice Border Gateway web proxy, which APEX says cannot be assumed to protect it ([Accenture APEX Labs, 2026-11-24](https://accenture.github.io/cyber-intelligence/micollab-exploitation/)); Mitel assesses only supported versions and states no branch before 10.3 ([Mitel, 2026-11-16](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0012)).

**Detection:** child processes of the AWV service, new files in the component's upload paths and unauthenticated requests to conferencing endpoints that carry shell metacharacters or XML payloads, which follow from the mechanisms the advisory names ([Mitel, 2026-11-16](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0012)). APEX adds POSTs to AWV CGI scripts from unfamiliar sources followed by requests for new files in the web pictures directory, the LDAP connector account authenticating to many domain controllers, and system logs that suddenly shrink ([Accenture APEX Labs, 2026-11-24](https://accenture.github.io/cyber-intelligence/micollab-exploitation/)). CERT-FR's indicator list adds an IP address, a hidden file in a Linux cache directory and Windows temp-directory files, among them two named for a memory dump and a registry hive ([CERT-FR, 2026-12-02](https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-018/)).

**Defender takeaway:** apply the patch now; where that waits, restrict external access to the AWV component, the mitigation Mitel names ([Mitel, 2026-11-16](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0012)). APEX says patching alone will not close an intrusion that started earlier ([Accenture APEX Labs, 2026-11-24](https://accenture.github.io/cyber-intelligence/micollab-exploitation/)), NCSC-NL adds that updated systems may also have been compromised ([NCSC-NL, 2026-12-01](https://advisories.ncsc.nl/csaf/v2/2026/ncsc-2026-0514.json)), and the actor filtered local logs: image the server first, patched or not, compare its logs with proxy and WAF logs, and treat a suspected compromise as a directory compromise by resetting the LDAP connector account and Kerberoastable service accounts ([Accenture APEX Labs, 2026-11-24](https://accenture.github.io/cyber-intelligence/micollab-exploitation/)).

## Improvement — 2026-11-20T05:11:16Z

MITRE published CVE records for all five flaws on 2026-11-19, which Mitel's advisory page did not yet list on that date. MTLVULN-1864 is CVE-2026-133323, the blind command injection (CVSS 3.1 10.0) ([ENISA EUVD, 2026-11-19](https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-130382)); MTLVULN-1862 is CVE-2026-133303, the XML injection that leverages pre-staged content (9.0) ([ENISA EUVD, 2026-11-19](https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-130376)); MTLVULN-1861 is CVE-2026-133275, the file upload (5.3) ([ENISA EUVD, 2026-11-19](https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-130372)); MTLVULN-1863 is CVE-2026-133311, the unauthorized access that needs an identifier or pre-staged content (5.9) ([ENISA EUVD, 2026-11-19](https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-130381)); and MTLVULN-1877 is CVE-2026-133324, the authentication bypass (5.3) ([ENISA EUVD, 2026-11-19](https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-130384)). Each record's score and affected range match Mitel's table, so the patch and the access restriction above are unchanged.

## Update — 2026-11-26T05:05:30Z

CISA added all five MiCollab AWV flaws to its Known Exploited Vulnerabilities catalogue on 2026-11-25 ([CISA, 2026-11-25](https://www.cisa.gov/news-events/alerts/2026/11/25/cisa-adds-10-known-exploited-vulnerabilities-catalog)). The catalogue describes CVE-2026-133323 as an OS command injection in the Audio, Web and Video Conferencing component that could allow an unauthenticated attacker to execute arbitrary system commands, and lists CVE-2026-133303 (XML injection), CVE-2026-133275 (unrestricted file upload), CVE-2026-133311 (weak authentication) and CVE-2026-133324 (not failing securely) with it ([CISA KEV catalogue, 2026-11-25](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)). The catalogue names no actor, victim, campaign or technique and does not say which of the five was used.

Mitel's advisory, revised to version 2.0 on 2026-11-24, lists the CVE ids against its tracking ids, still makes no exploitation statement, and adds that the security update will be included in later MiCollab releases without naming one; the affected range, the patch and the access restriction are unchanged ([Mitel, 2026-11-16](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0012)). As of that revision, no cited source named an exploiting actor or a victim.

## Update — 2026-11-27T04:52:00Z

Accenture APEX Labs reports that the MISA-2026-0012 flaws were exploited before Mitel published its advisory and patch. At one victim organisation it places web-shell activity before 23:00 UTC on 2026-11-15, with high confidence, when it was still 15 November in every time zone from UTC−12 to UTC+1 and Mitel dated its advisory 16 November ([Accenture APEX Labs, 2026-11-24](https://accenture.github.io/cyber-intelligence/micollab-exploitation/)). Counted from the first observed request, the actor checked the version, bypassed authentication within a minute, had two uploads accepted at 9 minutes, ran its first web-shell command as the web service account at 12 minutes, reached root between 15 and 30 minutes with system logs reset as a side effect, and at 32 minutes used the credentials recovered from MiCollab's LDAP configuration to authenticate to a domain controller over LDAPS; it then filtered web-shell requests out of the local web, error and admin logs and, 20 to 23 hours in, dumped databases on a backup server and a database server and uploaded the archives over many short HTTPS sessions ([Accenture APEX Labs, 2026-11-24](https://accenture.github.io/cyber-intelligence/micollab-exploitation/)). APEX withholds how root was obtained and gives no flaw ids for these steps.

A second organisation's MiCollab server, on a 10.0-series release exposed to this advisory and to the July one, has held a persistent HTTPS channel to the same actor server since 2026-11-09, and APEX has not determined how it was compromised. APEX assesses that AI-assisted tooling operating on the actor's server drove parts of the intrusion, an inference from sampled traffic to two commercial AI API services that it says cannot show exactly how they were used, and it names no group ([Accenture APEX Labs, 2026-11-24](https://accenture.github.io/cyber-intelligence/micollab-exploitation/)). Mitel's advisory is unchanged at revision 2.0 and makes no exploitation statement; BSI's revision of 2026-11-25 rates it critical and says active exploitation was reported ([BSI, 2026-11-25](https://wid.cert-bund.de/.well-known/csaf/white/2026/wid-sec-w-2026-4608.json)).

## Update — 2026-12-02T12:04:39Z

NCSC-NL revised its advisory NCSC-2026-0514 on 2026-12-01 (version 1.0.1) and raised it to High likelihood and High damage; the revision note reads "Opgeschaald naar High/High: Actief misbruik CVE-2026-133323 waargenomen, geboden security updates mogelijk niet voldoende", translated from Dutch as escalated to High/High on observed active exploitation of CVE-2026-133323 and security updates that may not be sufficient ([NCSC-NL, 2026-12-01](https://advisories.ncsc.nl/csaf/v2/2026/ncsc-2026-0514.json)). Its text adds that exploitation of at least CVE-2026-133323 is known, that NCSC-NL receives signals that malicious actors may also have succeeded in compromising systems that were already updated, and that it is not yet known whether this happens through the same flaws or through other zero-day flaws that remain unfixed ([NCSC-NL, 2026-12-01](https://advisories.ncsc.nl/csaf/v2/2026/ncsc-2026-0514.json)).

NCSC-NL names no actor, victim or technique and details none of the signals, so this is an assessment, not a confirmed second vulnerability; Mitel's advisory stays at revision 2.0 of 2026-11-24 and says nothing on exploitation or on updated systems ([Mitel, 2026-11-16](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0012)). This differs from the finding above that a patch does not remove an intruder who entered before it: NCSC-NL points at possible compromise of servers that were already patched, so the forensic-image-first guidance applies to patched servers too.

## Update — 2026-12-02T19:01:35Z

CERT-FR published alert CERTFR-2026-ALE-018 on 2026-12-02 for the five AWV flaws and says, translated from French, that it knows of several compromises in which they were exploited ([CERT-FR, 2026-12-02](https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-018/)). Its indicator list holds a raw IP address and an sslip.io hostname, a hidden file in a Linux cache directory and, in the Windows temp directory, an executable, three batch scripts, a text file, an LSASS memory dump and a saved registry hive ([CERT-FR, 2026-12-02](https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-018/)).

CERT-FR names no actor, victim or flaw used, does not tie the checklist to one of the five CVEs, and repeats Mitel's interim measure of limiting access to the AWV component and the patch route through KB000129195, which CERT-FR says is obtained through a Mitel partner ([CERT-FR, 2026-12-02](https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-018/)). As of 2026-12-02 Mitel's advisory is unchanged at revision 2.0 ([Mitel, 2026-11-16](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0012)), so the affected range, the patch and the access restriction above stand.

## Update — 2026-12-06T14:55:25Z

CERT-FR revised its alert on 2026-12-03 to add Mitel's MISA-2026-0015 of 2026-12-02: new vulnerabilities without CVE ids in MiCollab 10.3.0.18 and earlier and MiVoice Business Solution Virtual Instance R2.1.0.9-2 and earlier, which Mitel says are actively exploited, with fixes still pending and Mitel's KB000129466 configuration instructions and hardening scripts as the interim measure ([CERT-FR, 2026-12-02](https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-018/)). The alert's exploitation statement continues beyond what the 2026-12-02 update quoted: CERT-FR has strong suspicions that an automated agent was used in the compromises it knows of ([CERT-FR, 2026-12-02](https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-018/)).
