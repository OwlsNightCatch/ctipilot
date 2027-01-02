---
schema: 1
kind: vulnerability
title: "Zimbra Collaboration Suite: 26 of 32 flaws in Rapid7's disclosure and CNA records have no confirmed fix in ZCS 10.1.22"
headline: "Zimbra: 26 of 32 Rapid7-disclosed flaws unfixed in ZCS 10.1.22; hunt loginAs grants after upgrading"
summary: >
  Rapid7 published details and proof-of-concept code on 2026-12-02 for nine Zimbra Collaboration Suite flaws: three iCalendar forgeries, four stored XSS flaws rated CVSS 9.3 and two mailbox-delegation flaws, and its tracker now lists 23 further findings under CVE-2026-137834 to CVE-2026-137857 in the web clients, delegated administration, Ubuntu packaging and pre-authentication denial of service. As of 2026-12-05 the tracker lists 26 of the 32 with no confirmed fix in ZCS 10.1.22 of 2026-12-02, which it says updates NGINX and its proxy packages, while NCSC-NL and the CNA record scope the further ids through 10.1.21. The tracker's index lists 44 findings with no confirmed fix in all, 18 of them outside these 32 ids. Neither Rapid7's post nor its tracker describes in-the-wild exploitation.
discovered_at: "2026-12-02T18:58:42Z"
updated_at: "2026-12-05T04:41:54Z"
event_date: "2026-12-02"
run_id: 2026-12-02T1823Z-intel
priority: notable
immediate_action: null
tags: [vulnerabilities, poc-public, patch-available, no-patch, zero-click]
regions: [global]
sectors: []
entities: ["product:zimbra-collaboration"]
techniques: [T1190, T1059.007, T1098.002, T1114.003, T1068, T1499.004, T1136.001]
affected_products: ["Zimbra Collaboration Suite"]
cves:
  - id: CVE-2026-93627
    cvss: "5.3"
    epss: null
    type: logic-flaw
    vector: zero-click
    auth: pre-auth
    status: [poc-public, no-patch]
    affected: "10.1.16 and 10.1.21 to 10.1.22, complete range unknown (Rapid7 tracker); needs an existing meeting's UID, organizer and sequence"
    fixed: "No confirmed fix (Rapid7 tracker)"
  - id: CVE-2026-93628
    cvss: "5.3"
    epss: null
    type: logic-flaw
    vector: zero-click
    auth: pre-auth
    status: [poc-public, no-patch]
    affected: "10.1.16 and 10.1.21 to 10.1.22, complete range unknown (Rapid7 tracker); needs an existing meeting's UID, organizer, attendee and sequence"
    fixed: "No confirmed fix (Rapid7 tracker)"
  - id: CVE-2026-93629
    cvss: "5.3"
    epss: null
    type: logic-flaw
    vector: zero-click
    auth: pre-auth
    status: [poc-public, no-patch]
    affected: "10.1.16 and 10.1.21 to 10.1.22, complete range unknown (Rapid7 tracker), auto-add enabled (default in the tested release)"
    fixed: "No confirmed fix (Rapid7 tracker)"
  - id: CVE-2026-93647
    cvss: "9.3"
    epss: null
    type: xss
    vector: user-interaction
    auth: pre-auth
    status: [poc-public, patch-available]
    affected: "Before 10.1.21 (Rapid7 tracker)"
    fixed: "ZCS 10.1.21"
  - id: CVE-2026-93648
    cvss: "9.3"
    epss: null
    type: xss
    vector: user-interaction
    auth: pre-auth
    status: [poc-public, no-patch]
    affected: "10.1.0 to 10.1.22 (Rapid7 tracker), Classic client with Group Calendar enabled"
    fixed: "No confirmed fix (Rapid7 tracker); ZCS 10.1.22 leaves it unchanged"
  - id: CVE-2026-93641
    cvss: "9.3"
    epss: null
    type: xss
    vector: user-interaction
    auth: pre-auth
    status: [poc-public, patch-available]
    affected: "Before 10.1.21 (Rapid7 tracker)"
    fixed: "ZCS 10.1.21"
  - id: CVE-2026-93642
    cvss: "9.3"
    epss: null
    type: xss
    vector: user-interaction
    auth: pre-auth
    status: [poc-public, patch-available]
    affected: "Before 10.1.21 (Rapid7 tracker)"
    fixed: "ZCS 10.1.21"
  - id: CVE-2026-50054
    cvss: "7.1"
    epss: null
    type: logic-flaw
    vector: zero-click
    auth: post-auth
    status: [poc-public, patch-available]
    affected: "ZCS 10.1.16 through 10.1.19, earliest affected release unknown (Rapid7 tracker)"
    fixed: "ZCS 10.1.20 blocks the original request path"
  - id: CVE-2026-137843
    cvss: "8.1"
    epss: null
    type: logic-flaw
    vector: zero-click
    auth: post-auth
    status: [poc-public, no-patch]
    affected: "10.1.0 to 10.1.22 (Rapid7 tracker), legacy GrantPermission request"
    fixed: "No confirmed fix (Rapid7 tracker)"
  - id: CVE-2026-137847
    cvss: "7.5"
    epss: null
    type: auth-bypass
    vector: zero-click
    auth: post-auth
    status: [patch-available]
    affected: "10.1.0–10.1.20 with password recovery enabled (Rapid7 tracker)"
    fixed: "ZCS 10.1.21 (Rapid7 tracker)"
  - id: CVE-2026-137834
    cvss: "9.3"
    epss: null
    type: xss
    vector: user-interaction
    auth: pre-auth
    status: [no-patch]
    affected: "10.1.0–10.1.22 in the Classic Web Client (Rapid7 tracker)"
    fixed: "No confirmed fix (Rapid7 tracker)"
  - id: CVE-2026-137835
    cvss: "9.3"
    epss: null
    type: xss
    vector: user-interaction
    auth: pre-auth
    status: [no-patch]
    affected: "10.1.0–10.1.22 with the Attach Mail Zimlet enabled (Rapid7 tracker)"
    fixed: "No confirmed fix (Rapid7 tracker)"
  - id: CVE-2026-137836
    cvss: "9.3"
    epss: null
    type: xss
    vector: user-interaction
    auth: pre-auth
    status: [no-patch]
    affected: "10.1.0–10.1.22 (Rapid7 tracker)"
    fixed: "No confirmed fix (Rapid7 tracker)"
  - id: CVE-2026-137837
    cvss: "9.3"
    epss: null
    type: xss
    vector: user-interaction
    auth: pre-auth
    status: [no-patch]
    affected: "10.1.0–10.1.22 (Rapid7 tracker)"
    fixed: "No confirmed fix (Rapid7 tracker)"
  - id: CVE-2026-137838
    cvss: "8.7"
    epss: null
    type: xss
    vector: user-interaction
    auth: post-auth
    status: [no-patch]
    affected: "10.1.0–10.1.22 in the Standard HTML client (Rapid7 tracker)"
    fixed: "No confirmed fix (Rapid7 tracker)"
  - id: CVE-2026-137839
    cvss: "8.7"
    epss: null
    type: xss
    vector: user-interaction
    auth: post-auth
    status: [no-patch]
    affected: "10.1.0–10.1.22 in the Standard HTML client (Rapid7 tracker)"
    fixed: "No confirmed fix (Rapid7 tracker)"
  - id: CVE-2026-137840
    cvss: "8.7"
    epss: null
    type: xss
    vector: user-interaction
    auth: post-auth
    status: [no-patch]
    affected: "10.1.0–10.1.22 (Rapid7 tracker)"
    fixed: "No confirmed fix (Rapid7 tracker)"
  - id: CVE-2026-137841
    cvss: "8.7"
    epss: null
    type: xss
    vector: user-interaction
    auth: post-auth
    status: [no-patch]
    affected: "10.1.0–10.1.22 in the Classic Web Client (Rapid7 tracker)"
    fixed: "No confirmed fix (Rapid7 tracker)"
  - id: CVE-2026-137842
    cvss: "4.7"
    epss: null
    type: logic-flaw
    vector: user-interaction
    auth: pre-auth
    status: [no-patch]
    affected: "10.1.0–10.1.22 in the Classic Web Client (Rapid7 tracker)"
    fixed: "No confirmed fix (Rapid7 tracker)"
  - id: CVE-2026-137844
    cvss: "8.1"
    epss: null
    type: auth-bypass
    vector: zero-click
    auth: post-auth
    status: [no-patch]
    affected: "10.1.0–10.1.22 with the applicable two-factor and app-password features enabled (Rapid7 tracker)"
    fixed: "No confirmed fix (Rapid7 tracker)"
  - id: CVE-2026-137845
    cvss: "8.1"
    epss: null
    type: auth-bypass
    vector: zero-click
    auth: post-auth
    status: [no-patch]
    affected: "10.1.0–10.1.22 (Rapid7 tracker)"
    fixed: "No confirmed fix (Rapid7 tracker)"
  - id: CVE-2026-137846
    cvss: "6.8"
    epss: null
    type: auth-bypass
    vector: zero-click
    auth: post-auth
    status: [no-patch]
    affected: "10.1.17–10.1.22 for the patched delegated SaveDraftRequest path (Rapid7 tracker)"
    fixed: "No confirmed fix (Rapid7 tracker)"
  - id: CVE-2026-137848
    cvss: "8.8"
    epss: null
    type: priv-esc
    vector: zero-click
    auth: post-auth
    status: [no-patch]
    affected: "10.1.0–10.1.22 with Archiving and Discovery enabled (Rapid7 tracker)"
    fixed: "No confirmed fix (Rapid7 tracker)"
  - id: CVE-2026-137849
    cvss: "8.1"
    epss: null
    type: priv-esc
    vector: zero-click
    auth: post-auth
    status: [no-patch]
    affected: "10.1.0–10.1.22 with the applicable Network HSM and object-store licence features enabled (Rapid7 tracker)"
    fixed: "No confirmed fix (Rapid7 tracker)"
  - id: CVE-2026-137850
    cvss: "7.8"
    epss: null
    type: lpe
    vector: local
    auth: post-auth
    status: [no-patch]
    affected: "10.1.0–10.1.22 on Ubuntu 22.04 (Rapid7 tracker)"
    fixed: "No confirmed fix (Rapid7 tracker)"
  - id: CVE-2026-137851
    cvss: "7.3"
    epss: null
    type: lpe
    vector: local
    auth: post-auth
    status: [no-patch]
    affected: "10.1.0–10.1.22 on Ubuntu 22.04 (Rapid7 tracker)"
    fixed: "No confirmed fix (Rapid7 tracker)"
  - id: CVE-2026-137852
    cvss: "7.3"
    epss: null
    type: lpe
    vector: local
    auth: post-auth
    status: [no-patch]
    affected: "10.1.7–10.1.22 on Ubuntu 22.04 (Rapid7 tracker)"
    fixed: "No confirmed fix (Rapid7 tracker)"
  - id: CVE-2026-137853
    cvss: "7.3"
    epss: null
    type: lpe
    vector: local
    auth: post-auth
    status: [patch-available]
    affected: "10.1.0–10.1.20; conditional on 10.1.21–10.1.22 (Rapid7 tracker)"
    fixed: "10.1.21 normally restricts ownership; extended repair reopens it (Rapid7 tracker)"
  - id: CVE-2026-137854
    cvss: "7.3"
    epss: null
    type: lpe
    vector: local
    auth: post-auth
    status: [no-patch]
    affected: "10.1.0–10.1.22 on Ubuntu 22.04 (Rapid7 tracker)"
    fixed: "No confirmed fix (Rapid7 tracker)"
  - id: CVE-2026-137855
    cvss: "4.3"
    epss: null
    type: xss
    vector: user-interaction
    auth: pre-auth
    status: [no-patch]
    affected: "10.1.0–10.1.22 (Rapid7 tracker)"
    fixed: "No confirmed fix (Rapid7 tracker)"
  - id: CVE-2026-137856
    cvss: "7.5"
    epss: null
    type: dos
    vector: zero-click
    auth: pre-auth
    status: [no-patch]
    affected: "10.1.0–10.1.22 with GraphQL enabled (Rapid7 tracker)"
    fixed: "No confirmed fix (Rapid7 tracker)"
  - id: CVE-2026-137857
    cvss: "7.5"
    epss: null
    type: dos
    vector: zero-click
    auth: pre-auth
    status: [no-patch]
    affected: "10.1.0–10.1.22 (Rapid7 tracker)"
    fixed: "No confirmed fix (Rapid7 tracker)"
sources:
  - url: "https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2"
    publisher: "Rapid7 (Untrusted Email to Browser Authority: Calendar Forgery and Stored XSS in Zimbra, Part 2)"
    date: "2026-12-02"
    role: primary
  - url: "https://wiki.zimbra.com/wiki/Zimbra_Releases/10.1.22"
    publisher: "Zimbra (ZCS 10.1.22 release notes)"
    date: "2026-12-02"
    role: corroborating
  - url: "https://github.com/jburgess-r7/zimbra-vulnerability-tracker"
    publisher: "Rapid7 (Zimbra vulnerability tracker, living page)"
    date: "2026-12-02"
    role: corroborating
  - url: "https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-50054.md"
    publisher: "Rapid7 (tracker entry for CVE-2026-50054, living page)"
    date: "2026-12-02"
    role: corroborating
  - url: "https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93627.md"
    publisher: "Rapid7 (tracker entry for CVE-2026-93627, living page)"
    date: "2026-12-02"
    role: corroborating
  - url: "https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93628.md"
    publisher: "Rapid7 (tracker entry for CVE-2026-93628, living page)"
    date: "2026-12-02"
    role: corroborating
  - url: "https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93629.md"
    publisher: "Rapid7 (tracker entry for CVE-2026-93629, living page)"
    date: "2026-12-02"
    role: corroborating
  - url: "https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md"
    publisher: "Rapid7 (Zimbra vulnerability tracker index, living page)"
    date: "2026-12-03"
    role: corroborating
  - url: "https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/vulnerabilities/CVE-2026-137848.md"
    publisher: "Rapid7 (Zimbra vulnerability tracker, CVE-2026-137848 analysis, living page)"
    date: "2026-12-03"
    role: corroborating
  - url: "https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-143284"
    publisher: "ENISA EUVD (record for CVE-2026-137834, assigned by Rapid7 as CNA)"
    date: "2026-12-03"
    role: corroborating
  - url: "https://wid.cert-bund.de/.well-known/csaf/white/2026/wid-sec-w-2026-4985.json"
    publisher: "BSI CERT-Bund (WID-SEC-2026-4985)"
    date: "2026-12-03"
    role: corroborating
  - url: "https://advisories.ncsc.nl/csaf/v2/2026/ncsc-2026-0531.json"
    publisher: "NCSC-NL (NCSC-2026-0531)"
    date: "2026-12-04"
    role: corroborating
  - url: "https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1675/"
    publisher: "CERT-FR (CERTFR-2026-AVI-1675)"
    date: "2026-12-04"
    role: corroborating
closed_sources: []
evidence: []
verification: single-source
sourcing_note: >
  Rapid7 is the discoverer and the only source for the scores and fix status of all 32 findings; its post's metadata marks 2026-11-30 as published while its timeline gives 2026-12-02, which is used, and its tracker index prints no date, so 2026-12-03 is the CNA record's date for the first further id. NCSC-NL and the CNA record scope the further ids through 10.1.21, where Rapid7 reads 10.1.22.
confidence: medium
references: ["2026-07-22/zimbra-10-1-20-snmp-command-injection-rce-plus-stored-xss", "2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws"]
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: B
  credibility: 2
watchlist_hit: false
actions:
  - "Upgrade every self-hosted Zimbra Collaboration Suite to the latest release (10.1.22 carries the 10.1.21 fixes for the two forged-share XSS flaws and the COUNTER XSS flaw and the NGINX2Root patches for the bundled proxy), then list every account holding a loginAs ACE in LDAP and every Sieve forwarding rule and remove any nobody assigned deliberately, because an upgrade leaves earlier grants in place and a password reset does not end them."
updates:
  - at: "2026-12-05T04:41:54Z"
    run_id: 2026-12-05T0355Z-intel
    type: update
    summary: >
      Rapid7's tracker lists 23 further Zimbra Collaboration Suite findings under CVE-2026-137834 to
      CVE-2026-137857, 21 of them with no confirmed fix in ZCS 10.1.22 as of 2026-12-05, which brings the
      unfixed count among the 32 Rapid7-disclosed flaws to 26. NCSC-NL and the CNA record scope the
      further ids through ZCS 10.1.21, where Rapid7's tracker reads 10.1.22, and the tracker's index lists
      44 findings with no confirmed fix in all, 18 of them outside these 32 ids. For CVE-2026-137848 the
      tracker gives the attacker's prerequisites and a check for newly created global administrators.
    fields: [title, headline, summary, techniques, cves, sources, sourcing_note, body]
migrated_from: null
---

Rapid7 published part two of its four-part Zimbra Collaboration Suite (ZCS) research on 2026-12-02: nine flaws, with full analyses and proof-of-concept code in a public tracker ([Rapid7, 2026-12-02](https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2)). An attacker needs no Zimbra account to alter another user's calendar or to deliver stored XSS to the Classic and Modern web clients ([Rapid7, 2026-12-02](https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2)). The calendar changes happen during email delivery, before the recipient reads it, and the XSS payloads run when the recipient selects a message or uses its calendar or sharing controls ([Rapid7, 2026-12-02](https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2)).

Three iCalendar flaws, scored CVSS 5.3 by Rapid7, let an unauthenticated sender cancel or modify an existing meeting (CVE-2026-93627), change an attendee's response (CVE-2026-93628) or create an event with a reminder under a claimed organizer (CVE-2026-93629) ([Rapid7, 2026-12-02](https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2)). The first two need an existing meeting's UID, organizer and sequence, plus the attendee for the RSVP forgery, all of which an event shared with the attacker exposes ([Rapid7, 2026-12-02](https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2)).

Four stored XSS flaws are scored CVSS 9.3 by Rapid7: a COUNTER sender address (CVE-2026-93647) and forged share invitations in the Classic (CVE-2026-93641) and Modern (CVE-2026-93642) clients, all fixed in ZCS 10.1.21, and an organizer address in the Classic Scheduler (CVE-2026-93648), which has no public fix listed and needs an online Classic user with Group Calendar ([Rapid7, 2026-12-02](https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2)). A payload that runs can read the victim's private correspondence, send genuine mail from the account, and install forwarding or, through the delegation flaw, keep mailbox access after the browser session ends ([Rapid7, 2026-12-02](https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2)).

CVE-2026-50054 (persistent mailbox delegation through GrantRights, 7.1 in its CNA record and 8.1 by Rapid7) was blocked on its original request path in ZCS 10.1.20 ([Rapid7 tracker, 2026-12-02](https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-50054.md)), and CVE-2026-137843 (8.1), a bypass through the legacy GrantPermission request, has no public fix ([Rapid7, 2026-12-02](https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2)). The grant request must run with authority over the victim's account, which the XSS findings supply through the victim's authenticated session, and the resulting loginAs entry in LDAP survives a password change or session revocation ([Rapid7, 2026-12-02](https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2)). ZCS 10.1.22, released on 2026-12-02, lists a single security-fix row, the NGINX2Root patches for the bundled NGINX proxy ([Zimbra, 2026-12-02](https://wiki.zimbra.com/wiki/Zimbra_Releases/10.1.22)), and Rapid7 says it leaves the remaining calendar, Scheduler and delegation flaws unchanged ([Rapid7, 2026-12-02](https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2)). Rapid7's post describes no in-the-wild exploitation ([Rapid7, 2026-12-02](https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2)).

**Exposure:** self-hosted ZCS 10.1.x with the Classic or Modern client. The tracker lists the three flaws fixed in 10.1.21 as affecting earlier versions and the Scheduler XSS and the GrantPermission bypass as affecting 10.1.0 through 10.1.22 ([Rapid7 tracker, 2026-12-02](https://github.com/jburgess-r7/zimbra-vulnerability-tracker)); for the three calendar forgeries it lists 10.1.16 and 10.1.21 through 10.1.22 with the complete range unknown ([Rapid7 tracker, 2026-12-02](https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93627.md); [Rapid7 tracker, 2026-12-02](https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93628.md); [Rapid7 tracker, 2026-12-02](https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93629.md)).

**Detection:** for a suspicious calendar change, compare the RFC From, METHOD, UID, SEQUENCE, ORGANIZER and ATTENDEE fields and, where SMTP AUTH was used, the submitting account ([Rapid7, 2026-12-02](https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2)). A markup-bearing quoted From on a METHOD:COUNTER message is a direct indicator for CVE-2026-93647 ([Rapid7, 2026-12-02](https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2)). After a suspected browser compromise, inventory effective loginAs ACEs in LDAP and Sieve forwarding rules against expected delegation and forwarding policy, since the client may show neither in the interface the user normally checks ([Rapid7, 2026-12-02](https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2)).

**Defender takeaway:** upgrade to the latest supported release as Rapid7 advises, then review loginAs grants and forwarding rules and remove any nobody assigned deliberately, because an upgrade does not remove objects created before it ([Rapid7, 2026-12-02](https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2)).

## Update — 2026-12-05T04:41:54Z

Rapid7's tracker now lists 23 further findings under CVE-2026-137834 to CVE-2026-137857, a range that also holds CVE-2026-137843, covered above ([Rapid7 tracker, 2026-12-03](https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md)). The CNA record for CVE-2026-137834 is dated 2026-12-03 ([ENISA EUVD, 2026-12-03](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-143284)).

As of 2026-12-05 the tracker lists 21 of the 23 as having no confirmed fix in ZCS 10.1.22, CVE-2026-137847 (predictable password-recovery codes, 7.5) as fixed in ZCS 10.1.21, and CVE-2026-137853 (local privilege escalation, 7.3) as restricted in 10.1.21 under normal conditions, with extended repair reopening it ([Rapid7 tracker, 2026-12-03](https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md)). It says ZCS 10.1.22 updates NGINX and its proxy packages and leaves the application packages relevant to these findings unchanged from 10.1.21 ([Rapid7 tracker, 2026-12-03](https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md)).

Four of the 21 further unfixed flaws are rated 9.3: stored XSS from a resource attendee in the Classic appointment view (CVE-2026-137834), stored XSS when the Classic Attach Mail picker lists the Inbox, with the Attach Mail Zimlet enabled (CVE-2026-137835), and two XML sanitization bypasses involving attachment content (CVE-2026-137836, CVE-2026-137837) ([Rapid7 tracker, 2026-12-03](https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md)). The CNA record for CVE-2026-137834 says an unauthenticated email sender triggers it through a crafted iCalendar resource attendee address when automatic invitation insertion and Calendar resource or GAL support are enabled, and that the payload runs when the signed-in recipient opens the event ([ENISA EUVD, 2026-12-03](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-143284)).

The unfixed set also includes a delegated-admin bypass that creates a chosen-password global administrator where Archiving and Discovery is enabled (CVE-2026-137848, 8.8), cross-account app-password and two-factor control (CVE-2026-137844, 8.1, with the applicable two-factor and app-password features enabled) and an upgrade of a mail-protocol app password to a web session (CVE-2026-137845, 8.1) ([Rapid7 tracker, 2026-12-03](https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md)). It also includes four stored XSS flaws rated 8.7 in the Standard HTML print view, the Classic shared-contact view and public REST preview (CVE-2026-137838 to CVE-2026-137841), four local privilege escalations on Ubuntu 22.04 (CVE-2026-137850, CVE-2026-137851, CVE-2026-137852 and CVE-2026-137854, 7.3 to 7.8), and two pre-authentication denial-of-service flaws, unbounded GraphQL mutation aliases with GraphQL enabled and AutoDiscover XML parsing (CVE-2026-137856, CVE-2026-137857, 7.5) ([Rapid7 tracker, 2026-12-03](https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md)).

The sources differ on scope. The CNA record lists ZCS 10.1.0 through 10.1.21 as affected by CVE-2026-137834 ([ENISA EUVD, 2026-12-03](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-143284)), and NCSC-NL writes that Zimbra fixed several flaws, specifically in versions 10.1.0 through 10.1.21 (translated from Dutch) ([NCSC-NL, 2026-12-04](https://advisories.ncsc.nl/csaf/v2/2026/ncsc-2026-0531.json)), while Rapid7's tracker lists 10.1.22 as affected and unfixed ([Rapid7 tracker, 2026-12-03](https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md)). CERT-FR's roll-up of the vendor bulletin lists versions before 10.1.22 as affected and references none of the 23 further ids (translated from French) ([CERT-FR, 2026-12-04](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1675/)). BSI's roll-up of 2026-12-03 carries the aggregate severity critical (translated from German) and names privilege escalation to root or global administrator among the effects ([BSI CERT-Bund, 2026-12-03](https://wid.cert-bund.de/.well-known/csaf/white/2026/wid-sec-w-2026-4985.json)).

The tracker's index lists 44 findings in all with no confirmed fix, 18 of them outside these 32 ids, and upgrading to 10.1.22 does not close the 21 further unfixed ones ([Rapid7 tracker, 2026-12-03](https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md)). For CVE-2026-137848 the tracker says the attacker needs a delegated-administrator account with archive-management authority over one source account and direct HTTPS access to admin SOAP on port 7071, and it advises comparing newly created global administrators with approved accounts and preceding archive operations ([Rapid7 tracker, 2026-12-03](https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/vulnerabilities/CVE-2026-137848.md)).
