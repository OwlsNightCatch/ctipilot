**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-17T05:19:50Z · ended_at=2026-12-17T05:24:09Z · duration_seconds=259

## Verification report: 2026-12-17T0355Z-intel (iter2.s4, role post-fix)

### Deltas

- 39 (Barracuda Detection mechanism): fixed, Detection now cites Mandiant for the mail-log requirement; the clause adds 'inbound', which the page does not carry (new F3 a40f242553)
- 40 and 41 (discovery credit): fixed, body says 'Mandiant's disclosure' and sourcing_note says it 'describes the flaw but reports no exploitation'; no discoverer named
- 42 (2 November advisory): fixed, 'covered by Barracuda's advisory of 2 November 2026' matches the page
- 43, 44, 45 ('only' on automatic patching): fixed in headline, summary and actions[0]; no 'only' remains
- 46 (priority): confirmed, critical with immediate_action fits exploited, pre-auth, mail edge, first reported 2026-12-16, and no source says automatic patching is the default
- 64 (Zeek 'independent project' sentence): fixed, now 'Its free Zeek analyser, which Limes describes as an independent project not affiliated with CODESYS GmbH', matching the cod3-zeek section
- 65 (honeypot exploit attempt): fixed in headline, summary, Defender takeaway and a new Update section; record retyped update, updated_at equals the record's at, fields match the diff; Ostorlab's 2026-12-05 no-ITW statement is kept with its date

### F3 Citation does not support the claim

#1 · 2026-12-17/cve-2026-151754-barracuda-email-security-gateway · claim e41c3f979e · "Barracuda says patch BNSF-40690 has been deployed automatically to appliances that have automatic patching enabled and must be applied manually where it has not"
  the page's words are 'If the patch has not been automatically applied, customers should manually apply it as soon as possible.' The entry attributes a flat 'must' to Barracuda for the manual application (the page uses 'must' only for the 9.1.x or earlier firmware upgrade). Write 'should be applied manually as soon as possible where it has not'.
  class: modality

#2 · 2026-12-17/cve-2026-151754-barracuda-email-security-gateway · claim 090122e173 · "a customer that turned automatic patching off has to confirm the patch by hand"
  (low confidence) the page says 'If customers have turned off automatic patching, Barracuda recommends setting appliances to automatically receive patches' and, for every customer, 'confirm that patch BNSF-40690 has been applied'; it never says a customer with automatic patching off 'has to' confirm by hand. Use the page's recommend/should wording.
  class: modality

#3 · 2026-12-17/cve-2026-151754-barracuda-email-security-gateway · claim a40f242553 · "telemetry classes are the inbound-mail log records, where Mandiant says crafted mail metadata must be recorded for the endpoint to process it"
  the cited Mandiant page says 'crafted mail metadata to be accepted and recorded in a mail log handled by this endpoint' and 'a mail log-related web endpoint'; the word 'inbound' appears nowhere on the page (grep of both the cached body and the raw copy). Write 'mail log records' (or cite the source that says inbound).
  class: scope

#4 · 2026-12-17/cve-2026-151754-barracuda-email-security-gateway · claim 359c71bb94 · ""affected": "ESG firmware before 9.4.0.033""
  (low confidence) the vendor's own Affected Products table (in the raw copy eef4f661f0664475.html.txt, dropped from the extract) lists 9.4.x, 9.3.x, 9.2.x and 9.1.x and earlier as affected, patch BNSF-40690 for 9.4.x, 9.3.x and 9.2.x, and 'No patch will be released. Upgrade to firmware version 9.4.0.033' for 9.1.x and earlier. 'before 9.4.0.033' is Mandiant's boundary ('builds prior to 9.4.0.033'), not the vendor's, and excludes 9.4.0.033 and later 9.4.x builds that Barracuda still lists as affected. Carry the vendor's affected list or name both boundaries.
  class: version

#5 · 2026-12-17/cve-2026-151754-barracuda-email-security-gateway · claim 9ccaeea3c0 · "the patch does not remove files or configuration changes an attacker already made"
  (low confidence) the page says 'it does not remove files or configuration changes an attacker may already have made on an appliance'; the 'may' is dropped, so the clause asserts such changes exist. Same shape in the summary, immediate_action, actions[1] and Defender takeaway ('what an attacker already left'), where the generic reading is harmless; the body clause is the declarative one.
  class: modality

### F11 Editorial / less-is-more flags

#6 · 2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol · "record 2026-12-17T04:44:39Z summary: 'its detection guide of 2026-12-16 adds the network signal ..., the default CODESYS ports to watch, signs of a break-in and the file and package versions that mark a fixed runtime.'"
  (low confidence) the section also states the free Zeek analyser's out-of-order-block alert (eight or more missing blocks) and the command ID 0xFFFF request the public exploits send; the record summary names neither. Advisory only: add the analyser alert to the summary if the record should state what the section states.

### Verdict

NEEDS_FIXES (truth: 2, editorial: 0, advisory: 4)

Coverage: no missed angle found (shard s4 holds no whole-run checks)
Claims: 33 in scope, 33 with a verdict row (F3 5, ok 28)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-17/cve-2026-151754-barracuda-email-security-gateway
  claim_id: "e41c3f979e"
  url_or_quote: "Barracuda says patch BNSF-40690 has been deployed automatically to appliances that have automatic patching enabled and must be applied manually where it has not"
  summary: "the page's words are 'If the patch has not been automatically applied, customers should manually apply it as soon as possible.' The entry attributes a flat 'must' to Barracuda for the manual application (the page uses 'must' only for the 9.1.x or earlier firmware upgrade). Write 'should be applied manually as soon as possible where it has not'."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-17/cve-2026-151754-barracuda-email-security-gateway
  claim_id: "090122e173"
  url_or_quote: "a customer that turned automatic patching off has to confirm the patch by hand"
  summary: "(low confidence) the page says 'If customers have turned off automatic patching, Barracuda recommends setting appliances to automatically receive patches' and, for every customer, 'confirm that patch BNSF-40690 has been applied'; it never says a customer with automatic patching off 'has to' confirm by hand. Use the page's recommend/should wording."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-17/cve-2026-151754-barracuda-email-security-gateway
  claim_id: "a40f242553"
  url_or_quote: "telemetry classes are the inbound-mail log records, where Mandiant says crafted mail metadata must be recorded for the endpoint to process it"
  summary: "the cited Mandiant page says 'crafted mail metadata to be accepted and recorded in a mail log handled by this endpoint' and 'a mail log-related web endpoint'; the word 'inbound' appears nowhere on the page (grep of both the cached body and the raw copy). Write 'mail log records' (or cite the source that says inbound)."
- code: F3
  category: claim-not-supported
  class: version
  entry: 2026-12-17/cve-2026-151754-barracuda-email-security-gateway
  claim_id: "359c71bb94"
  url_or_quote: "\"affected\": \"ESG firmware before 9.4.0.033\""
  summary: "(low confidence) the vendor's own Affected Products table (in the raw copy eef4f661f0664475.html.txt, dropped from the extract) lists 9.4.x, 9.3.x, 9.2.x and 9.1.x and earlier as affected, patch BNSF-40690 for 9.4.x, 9.3.x and 9.2.x, and 'No patch will be released. Upgrade to firmware version 9.4.0.033' for 9.1.x and earlier. 'before 9.4.0.033' is Mandiant's boundary ('builds prior to 9.4.0.033'), not the vendor's, and excludes 9.4.0.033 and later 9.4.x builds that Barracuda still lists as affected. Carry the vendor's affected list or name both boundaries."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-17/cve-2026-151754-barracuda-email-security-gateway
  claim_id: "9ccaeea3c0"
  url_or_quote: "the patch does not remove files or configuration changes an attacker already made"
  summary: "(low confidence) the page says 'it does not remove files or configuration changes an attacker may already have made on an appliance'; the 'may' is dropped, so the clause asserts such changes exist. Same shape in the summary, immediate_action, actions[1] and Defender takeaway ('what an attacker already left'), where the generic reading is harmless; the body clause is the declarative one."
- code: F11
  category: editorial-advisory
  entry: 2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol
  url_or_quote: "record 2026-12-17T04:44:39Z summary: 'its detection guide of 2026-12-16 adds the network signal ..., the default CODESYS ports to watch, signs of a break-in and the file and package versions that mark a fixed runtime.'"
  summary: "(low confidence) the section also states the free Zeek analyser's out-of-order-block alert (eight or more missing blocks) and the command ID 0xFFFF request the public exploits send; the record summary names neither. Advisory only: add the analyser alert to the summary if the record should state what the section states."
```

## Retro

The extract of the Barracuda advisory dropped the Affected Products table; only the raw html copy carried it, so the version boundary needed a separate grep of the raw page.
VDE-2026-169 cached and fresh extracts carry no CVE id or CVSS (collapsed JS sections); a CSAF recipe for certvde would save a read.
none other
