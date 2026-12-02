---
schema: 1
kind: vulnerability
title: "Zimbra Collaboration Suite: Rapid7 PoCs for nine flaws in calendar handling, web-client XSS and mailbox delegation, five without a public fix in ZCS 10.1.22"
headline: "Zimbra: public PoCs for nine flaws, five unfixed in ZCS 10.1.22; hunt loginAs grants after upgrading"
summary: >
  Rapid7 published details and proof-of-concept code on 2026-12-02 for nine Zimbra Collaboration Suite flaws: three iCalendar forgeries that an unauthenticated sender triggers during mail delivery, four stored XSS flaws rated CVSS 9.3 that run when a recipient selects a crafted message or uses its calendar or sharing controls, and two mailbox-delegation flaws that leave a persistent loginAs grant once a payload supplies the victim's authenticated session. ZCS 10.1.21 fixes three of the XSS flaws and 10.1.20 blocked the original delegation path, while Rapid7 lists no public fix for the other five and says ZCS 10.1.22 of 2026-12-02 leaves them unchanged. Rapid7's post describes no in-the-wild exploitation.
discovered_at: "2026-12-02T18:58:42Z"
updated_at: null
event_date: "2026-12-02"
run_id: 2026-12-02T1823Z-intel
priority: notable
immediate_action: null
tags: [vulnerabilities, poc-public, patch-available, no-patch, zero-click]
regions: [global]
sectors: []
entities: ["product:zimbra-collaboration"]
techniques: [T1190, T1059.007, T1098.002, T1114.003]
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
closed_sources: []
evidence: []
verification: single-source
sourcing_note: >
  Rapid7 is the discoverer and the only source for the nine findings, their scores and their fix status; the CVSS values are Rapid7's table except CVE-2026-50054, where Rapid7 as CNA records 7.1 and its own table gives 8.1 (the tracker shows a separate CNA score for no other of the nine). The affected ranges come from Rapid7's living tracker as read on 2026-12-02, which Rapid7 updates as fixes ship. Zimbra's own release page confirms what ZCS 10.1.22 fixes. Rapid7's page metadata marks 2026-11-30 as the publication date, while the post's own timeline and its feed item date the disclosure to 2026-12-02, which is the date used. The post describes no in-the-wild exploitation, and no source read states any.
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
updates: []
migrated_from: null
---

Rapid7 published part two of its four-part Zimbra Collaboration Suite (ZCS) research on 2026-12-02: nine flaws, with full analyses and proof-of-concept code in a public tracker ([Rapid7, 2026-12-02](https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2)). An attacker needs no Zimbra account to alter another user's calendar or to deliver stored XSS to the Classic and Modern web clients ([Rapid7, 2026-12-02](https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2)). The calendar changes happen during email delivery, before the recipient reads it, and the XSS payloads run when the recipient selects a message or uses its calendar or sharing controls ([Rapid7, 2026-12-02](https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2)).

Three iCalendar flaws, scored CVSS 5.3 by Rapid7, let an unauthenticated sender cancel or modify an existing meeting (CVE-2026-93627), change an attendee's response (CVE-2026-93628) or create an event with a reminder under a claimed organizer (CVE-2026-93629) ([Rapid7, 2026-12-02](https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2)). The first two need an existing meeting's UID, organizer and sequence, plus the attendee for the RSVP forgery, all of which an event shared with the attacker exposes ([Rapid7, 2026-12-02](https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2)).

Four stored XSS flaws are scored CVSS 9.3 by Rapid7: a COUNTER sender address (CVE-2026-93647) and forged share invitations in the Classic (CVE-2026-93641) and Modern (CVE-2026-93642) clients, all fixed in ZCS 10.1.21, and an organizer address in the Classic Scheduler (CVE-2026-93648), which has no public fix listed and needs an online Classic user with Group Calendar ([Rapid7, 2026-12-02](https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2)). A payload that runs can read the victim's private correspondence, send genuine mail from the account, and install forwarding or, through the delegation flaw, keep mailbox access after the browser session ends ([Rapid7, 2026-12-02](https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2)).

CVE-2026-50054 (persistent mailbox delegation through GrantRights, 7.1 in its CNA record and 8.1 by Rapid7) was blocked on its original request path in ZCS 10.1.20 ([Rapid7 tracker, 2026-12-02](https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-50054.md)), and CVE-2026-137843 (8.1), a bypass through the legacy GrantPermission request, has no public fix ([Rapid7, 2026-12-02](https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2)). The grant request must run with authority over the victim's account, which the XSS findings supply through the victim's authenticated session, and the resulting loginAs entry in LDAP survives a password change or session revocation ([Rapid7, 2026-12-02](https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2)). ZCS 10.1.22, released on 2026-12-02, lists a single security-fix row, the NGINX2Root patches for the bundled NGINX proxy ([Zimbra, 2026-12-02](https://wiki.zimbra.com/wiki/Zimbra_Releases/10.1.22)), and Rapid7 says it leaves the remaining calendar, Scheduler and delegation flaws unchanged ([Rapid7, 2026-12-02](https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2)). Rapid7's post describes no in-the-wild exploitation ([Rapid7, 2026-12-02](https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2)).

**Exposure:** self-hosted ZCS 10.1.x with the Classic or Modern client. The tracker lists the three flaws fixed in 10.1.21 as affecting earlier versions and the Scheduler XSS and the GrantPermission bypass as affecting 10.1.0 through 10.1.22 ([Rapid7 tracker, 2026-12-02](https://github.com/jburgess-r7/zimbra-vulnerability-tracker)); for the three calendar forgeries it lists 10.1.16 and 10.1.21 through 10.1.22 with the complete range unknown ([Rapid7 tracker, 2026-12-02](https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93627.md); [Rapid7 tracker, 2026-12-02](https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93628.md); [Rapid7 tracker, 2026-12-02](https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93629.md)).

**Detection:** for a suspicious calendar change, compare the RFC From, METHOD, UID, SEQUENCE, ORGANIZER and ATTENDEE fields and, where SMTP AUTH was used, the submitting account ([Rapid7, 2026-12-02](https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2)). A markup-bearing quoted From on a METHOD:COUNTER message is a direct indicator for CVE-2026-93647 ([Rapid7, 2026-12-02](https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2)). After a suspected browser compromise, inventory effective loginAs ACEs in LDAP and Sieve forwarding rules against expected delegation and forwarding policy, since the client may show neither in the interface the user normally checks ([Rapid7, 2026-12-02](https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2)).

**Defender takeaway:** upgrade to the latest supported release as Rapid7 advises, then review loginAs grants and forwarding rules and remove any nobody assigned deliberately, because an upgrade does not remove objects created before it ([Rapid7, 2026-12-02](https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2)).
