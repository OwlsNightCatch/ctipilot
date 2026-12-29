---
schema: 1
kind: vulnerability
title: "Cacti 1.2.0 to 1.2.31 behind nginx with PHP-FPM and no file check: unauthenticated administrator creation, no fixed release (GHSA-qpc4-4j9q-wc9g)"
headline: "Cacti: login bypass creates admin accounts behind nginx without a file check; no patch as of 29 December"
summary: >
  Behind nginx with PHP-FPM and no file check, anyone can create a Cacti administrator account. No patched version is
  listed and public exploit code exists; add the nginx check now.
discovered_at: "2026-12-29T04:38:00Z"
updated_at: null
event_date: "2026-12-27"
run_id: 2026-12-29T0355Z-intel
priority: notable
immediate_action: null
tags: [vulnerabilities, auth-bypass, pre-auth, no-patch, poc-public]
regions: [global]
sectors: [technology]
entities:
  - product:cacti
techniques: [T1190, T1136.001]
affected_products: ["Cacti"]
cves: []
sources:
  - url: "https://github.com/Cacti/cacti/security/advisories/GHSA-qpc4-4j9q-wc9g"
    publisher: "Cacti project (GitHub advisory)"
    date: "2026-12-27"
    role: primary
  - url: "https://fieldeffect.com/blog/two-unpatched-cacti-vulnerabilities-require-mitigation"
    publisher: "Field Effect"
    date: "2026-12-28"
    role: corroborating
closed_sources: []
evidence:
  - quote: "a stranger without a login can open any page and create a permanent administrator account"
    publisher: "Cacti project (GitHub advisory)"
    source_url: "https://github.com/Cacti/cacti/security/advisories/GHSA-qpc4-4j9q-wc9g"
  - quote: "Exploitation in the wild has not been confirmed."
    publisher: "Field Effect"
    source_url: "https://fieldeffect.com/blog/two-unpatched-cacti-vulnerabilities-require-mitigation"
verification: single-source
sourcing_note: "The flaw rests on the Cacti project's advisory with the reporter's research; Field Effect restates it."
confidence: high
references:
  - 2026-11-28/cacti-1-2-31-4http2root-guest-session-rce-zero-day
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: A
  credibility: 2
surface_hit: false
actions:
  - "Cacti behind nginx and PHP-FPM: add `if (!-f $document_root$fastcgi_script_name) { return 404; }` to every PHP location that lacks a file check (or set cgi.fix_pathinfo=0 for the pool after testing the other applications on it), then review all administrator accounts."
updates: []
migrated_from: null
---

Behind nginx with PHP-FPM and without a file check, a request that appends a login-exempt page such as `logout.php` to an administrative page runs it without authentication and can create a permanent administrator account, because Cacti decides which pages skip the login check from the script name. Releases 1.2.0 to 1.2.31 and develop are affected, and no patched version is listed ([Cacti, 2026-12-27](https://github.com/Cacti/cacti/security/advisories/GHSA-qpc4-4j9q-wc9g)). Public proof-of-concept code exists and exploitation in the wild is not confirmed ([Field Effect, 2026-12-28](https://fieldeffect.com/blog/two-unpatched-cacti-vulnerabilities-require-mitigation)).

**Exposure:** Cacti behind nginx with PHP-FPM where nginx does not check that the PHP file exists. That includes Rocky 9's packaged default server (the Fedora, CentOS Stream and Alma PHP packages ship the same text), nginx's published PHP example and a server set up by Cacti's nginx guide for Rocky 9/10. The EPEL package 1.2.30-2.el9 with its own nginx file is not exposed ([Cacti, 2026-12-27](https://github.com/Cacti/cacti/security/advisories/GHSA-qpc4-4j9q-wc9g)).

**Detection:** nginx access logs for requests with more than one PHP filename, such as an administrative script followed by `logout.php`, and a review of administrator accounts ([Field Effect, 2026-12-28](https://fieldeffect.com/blog/two-unpatched-cacti-vulnerabilities-require-mitigation)).

**Defender takeaway:** fixing nginx does not remove an account already created through the bypass, and the bypass also reads device SNMP community strings without creating any account, so where the pattern shows, rotate them ([Cacti, 2026-12-27](https://github.com/Cacti/cacti/security/advisories/GHSA-qpc4-4j9q-wc9g), [Field Effect, 2026-12-28](https://fieldeffect.com/blog/two-unpatched-cacti-vulnerabilities-require-mitigation)).
