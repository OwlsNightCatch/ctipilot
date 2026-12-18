**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-18T05:08:26Z · ended_at=2026-12-18T05:13:09Z · duration_seconds=283

## Verification report: 2026-12-18T0355Z-intel (iter2.s5, role post-fix)

### Deltas

- 38 (SonicWall summary 12.5 boundary): confirmed fixed. Summary reads 'not affected on 12.5.0-03082 or earlier 12.5.x', matching the advisory note.
- 39 (SSL-VPN / SMA 100 note): confirmed fixed. The clause now cites the psirtapi record, which carries 'does not affect SSL-VPN functionality on SonicWall firewalls or the SMA 100 Series product line'.
- 40 (fixed version 12.4.3-04052): confirmed fixed. Clause cites the psirtapi Fixed Version table ('12.4.3-04052 (platform-hotfix) and higher versions').
- 41 ('once it is released' contradiction): confirmed fixed. Body states it with the verbatim phrase, supported by the psirtapi mitigation text.
- 47 (five of the eight sources): confirmed fixed for the second request (Lava's account table lists five); the same sentence's 'each sending a first request' is a residual, low confidence, F14 4488f62a3f.
- 50 (report of the scanning tool): confirmed fixed. sourcing_note reads 'the report of the scanning tool' as Censys's own.
- 51 (T1110.001, T1602.002): confirmed fixed. Both ids are active in attack_data and both behaviors (more than 120 password guesses, full configuration backup download) are in the Lava section.

### F8 Needs more research

#1 · 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path · "Detection: "management-API requests that reach those functions without a preceding login ... configuration-backup requests are the telemetry to read"; first paragraph: "neither the advisory nor the NCSC-CH text describes the vulnerable path or the request format"; new section: "through a specially written web address""
  The Lava page the entry now cites (https://lava.security/blog/fortiweb-cve-2026-142383-exploited-in-the-wild) prints the observable request behavior and the entry drops it to prose a hunter cannot query: the exploit request "GET /api/v2.0/system/status.systemstatus%3f/../../../../cgi-bin/fwbcgi" with a "Cgiinfo" header carrying a base64 identity claiming the built-in admin and a Redirect_Status 200 response, the backup download "GET /api/v2.0/system/maintenance.backupconfiguration?type=entire", and the pivot "PUT /api/v2.0/cmdb/server-policy/server-pool/pserver-list?mkey=<pool name>&id=1" repeated with a new internal address each time. These are the appliance's own paths (behavior, not attacker indicators). Add them to the Detection line (a traversal ".." in an /api/v2.0/ request ending in /cgi-bin/fwbcgi, the Cgiinfo header, backupconfiguration requests, repeated server-pool pserver-list changes), and qualify the first-paragraph sentence that the request format is undisclosed, now that Lava describes it.
  class: uncited

### F9 Surface contradiction

#2 · 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path · "Update 2026-12-16: "public proof-of-concept code has been on GitHub since 2026-12-10" (Censys) versus Lava: "A public proof of concep t appeared around December 13.""
  Censys (https://censys.com/advisory/cve-2026-142383/) says "Public proof-of-concept code has appeared on GitHub since December 10, 2026"; Lava (https://lava.security/blog/fortiweb-cve-2026-142383-exploited-in-the-wild), now cited by the entry, says "A public proof of concept appeared around December 13." The entry carries only the Censys date and does not note the later date from its new source. Add one clause to the 2026-12-18 section (or the PoC sentence) saying Lava dates the public proof of concept to around 2026-12-13 against Censys's 2026-12-10.
  class: date

### F14 Quantifier without source

#3 · 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path · claim 4488f62a3f · "section 2026-12-18: "eight sources between 15 and 16 December, each sending a first request that checks the device, five of which went on to send a second""
  (low confidence) Lava says "Attackers first send a request like this one to check that the device is vulnerable. They then send a second request that creates a new administrator account of their own" in general terms, and its "eight sources" key finding does not say each of the eight sent the check request first. Drop "each", or say Lava describes the check request as the first step without counting which sources sent it.
  class: scope

#4 · 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path · claim 1df2585cb0 · "immediate_action: "rotate every credential and certificate stored on the appliance""
  (low confidence) Lava (https://lava.security/blog/fortiweb-cve-2026-142383-exploited-in-the-wild) advises: "Rotate the admin, directory, RADIUS, SNMP and backup credentials stored on the device, and reissue the certificates whose private keys it holds." The immediate_action widens that to "every credential and certificate stored on the appliance", while actions[1] and the section keep Lava's narrower list. Use Lava's list in the immediate_action, or say "every credential class Lava lists".
  class: scope

### F18 Action-item discipline

#5 · 2026-12-18/cve-2026-152654-sonicwall-sma-1000-management-api · claim 19fa3b43b8 · "actions[0]: "run SonicWall's compromise check (unexpected configuration exports, changed SSH settings or allowed-host lists, unknown authorized keys, new or changed accounts, scheduled tasks or startup scripts)" and "restrict the management interface (TCP 8443) ... and block inbound SSH (TCP 22)""
  (low confidence) The single action bundles the upgrade with the interim hardening and the compromise check, and the check list repeats the Detection line almost word for word and the hardening repeats the Defender takeaway (F18 b). The v4.141 exception covers an exploited flaw's bounded compromise check, and here SonicWall says exploitation affecting customer systems "remains unconfirmed", so the exception may not apply. Keep the upgrade as the action, and shorten the compromise check to the bounded form (appliances whose management interface was ever reachable from an untrusted network: check the SonicWall indicators in the advisory) or move the interim hardening to the takeaway only.
  class: actions

### Verdict

NEEDS_FIXES (truth: 0, editorial: 2, advisory: 3)

Coverage: no missed angle found (run record and whole-run checks 19, 20 belong to s1)
Claims: 35 in scope, 35 with a verdict row (F14 2, F18 1, ok 32)

### Findings summary (machine-readable)

```yaml
- code: F8
  category: needs-more-research
  class: uncited
  entry: 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path
  url_or_quote: 'Detection: "management-API requests that reach those functions without a preceding login ... configuration-backup requests are the telemetry to read"; first paragraph: "neither the advisory nor the NCSC-CH text describes the vulnerable path or the request format"; new section: "through a specially written web address"'
  summary: 'The Lava page the entry now cites (https://lava.security/blog/fortiweb-cve-2026-142383-exploited-in-the-wild) prints the observable request behavior and the entry drops it to prose a hunter cannot query: the exploit request "GET /api/v2.0/system/status.systemstatus%3f/../../../../cgi-bin/fwbcgi" with a "Cgiinfo" header carrying a base64 identity claiming the built-in admin and a Redirect_Status 200 response, the backup download "GET /api/v2.0/system/maintenance.backupconfiguration?type=entire", and the pivot "PUT /api/v2.0/cmdb/server-policy/server-pool/pserver-list?mkey=<pool name>&id=1" repeated with a new internal address each time. These are the appliance''s own paths (behavior, not attacker indicators). Add them to the Detection line (a traversal ".." in an /api/v2.0/ request ending in /cgi-bin/fwbcgi, the Cgiinfo header, backupconfiguration requests, repeated server-pool pserver-list changes), and qualify the first-paragraph sentence that the request format is undisclosed, now that Lava describes it.'
- code: F9
  category: surface-contradiction
  class: date
  entry: 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path
  url_or_quote: 'Update 2026-12-16: "public proof-of-concept code has been on GitHub since 2026-12-10" (Censys) versus Lava: "A public proof of concep t appeared around December 13."'
  summary: 'Censys (https://censys.com/advisory/cve-2026-142383/) says "Public proof-of-concept code has appeared on GitHub since December 10, 2026"; Lava (https://lava.security/blog/fortiweb-cve-2026-142383-exploited-in-the-wild), now cited by the entry, says "A public proof of concept appeared around December 13." The entry carries only the Censys date and does not note the later date from its new source. Add one clause to the 2026-12-18 section (or the PoC sentence) saying Lava dates the public proof of concept to around 2026-12-13 against Censys''s 2026-12-10.'
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path
  claim_id: "4488f62a3f"
  url_or_quote: 'section 2026-12-18: "eight sources between 15 and 16 December, each sending a first request that checks the device, five of which went on to send a second"'
  summary: '(low confidence) Lava says "Attackers first send a request like this one to check that the device is vulnerable. They then send a second request that creates a new administrator account of their own" in general terms, and its "eight sources" key finding does not say each of the eight sent the check request first. Drop "each", or say Lava describes the check request as the first step without counting which sources sent it.'
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path
  claim_id: "1df2585cb0"
  url_or_quote: 'immediate_action: "rotate every credential and certificate stored on the appliance"'
  summary: '(low confidence) Lava (https://lava.security/blog/fortiweb-cve-2026-142383-exploited-in-the-wild) advises: "Rotate the admin, directory, RADIUS, SNMP and backup credentials stored on the device, and reissue the certificates whose private keys it holds." The immediate_action widens that to "every credential and certificate stored on the appliance", while actions[1] and the section keep Lava''s narrower list. Use Lava''s list in the immediate_action, or say "every credential class Lava lists".'
- code: F18
  category: action-item-discipline
  class: actions
  entry: 2026-12-18/cve-2026-152654-sonicwall-sma-1000-management-api
  claim_id: "19fa3b43b8"
  url_or_quote: 'actions[0]: "run SonicWall''s compromise check (unexpected configuration exports, changed SSH settings or allowed-host lists, unknown authorized keys, new or changed accounts, scheduled tasks or startup scripts)" and "restrict the management interface (TCP 8443) ... and block inbound SSH (TCP 22)"'
  summary: '(low confidence) The single action bundles the upgrade with the interim hardening and the compromise check, and the check list repeats the Detection line almost word for word and the hardening repeats the Defender takeaway (F18 b). The v4.141 exception covers an exploited flaw''s bounded compromise check, and here SonicWall says exploitation affecting customer systems "remains unconfirmed", so the exception may not apply. Keep the upgrade as the action, and shorten the compromise check to the bounded form (appliances whose management interface was ever reachable from an untrusted network: check the SonicWall indicators in the advisory) or move the interim hardening to the takeaway only.'
```

## Retro

The SonicWall psirt.global page lacks the affected/fixed tables and the SMA 100 note; the psirtapi record carries them. The scope's pages block named both, so one grep each was enough.
Lava's FortiWeb page was shorter than its scope passages implied and was cheaper to read whole once than to grep per claim; scope could flag pages under about 3000 words as read-whole.
