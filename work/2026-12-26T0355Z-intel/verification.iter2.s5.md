**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-26T05:09:22Z · ended_at=2026-12-26T05:14:09Z · duration_seconds=287

## Verification report: 2026-12-26T0355Z-intel (iter2.s5, role post-fix)

### Deltas

- 15 confirmed fixed: summary offers disabling or filtering CT-KIP only if patching must wait.
- 16 confirmed fixed: actions[1] limits the WAF option to an existing WAF/proxy and blocks direct CT-KIP traffic; RSA page agrees (pronoun advisory raised).
- 17 confirmed fixed: event_date 2026-11-16, body says the advisory predates the 25 December CVE record; the late-coverage note is in the run record (shard s1).
- 18 confirmed fixed: CVE-2026-90436 cvss is null.
- 19 confirmed fixed: the unsupported absolute sentence is gone.
- 20 confirmed fixed: Detection now names CT-KIP requests carrying a SOAP fault (wording advisory raised).
- 21 confirmed fixed in substance: body says RSA lists this flaw with the Axis flaw and names CVE-2026-90436 later (naming advisory raised).
- 27 confirmed fixed: quote is English with '(translated from Dutch)' and the Dutch sentence, verbatim on the NCSC page, is in original.
- 42 confirmed fixed: Exposure covers releases before 14.0.2895.26300, older major versions included.
- 43 confirmed fixed: cves affected reads all releases before 14.0.2895.26300.
- 49 confirmed fixed: Detection names /Discovery/UploadSnapshot/, which the RedTeam page carries.
- 50 confirmed fixed: composition wording removed from sourcing_note.
- 51 confirmed fixed: exploitation statement narrowed to RedTeam, Docusnap and the CVE record.

### F11 Editorial / less-is-more flags

#1 · 2026-12-26/cve-2026-103052-rsa-authentication-manager-ct-kip · "actions[1]: "block direct CT-KIP traffic to the Web Tier and have it validate requests against the CtkipService WSDL.""
  'it' reads as the Web Tier, the nearest noun; RSA-2026-21 puts the check on the proxy ('Enforce the structural validation in the WAF or reverse proxy'). Write 'have the WAF or proxy validate requests against the CtkipService WSDL'.

#2 · 2026-12-26/cve-2026-103052-rsa-authentication-manager-ct-kip · "RSA's advisory lists this flaw and the Axis flaw together"
  The body never names CVE-2026-103052, and the sentence before it describes one flaw caused by bundled Axis, so 'this flaw and the Axis flaw' is unreadable as two ids; RSA's 'CVE Identier(s)' line gives 'CVE-2026-103052, CVE-2026-90436'. Write 'RSA's advisory lists CVE-2026-103052 together with the Axis flaw CVE-2026-90436'.

#3 · 2026-12-26/cve-2026-103052-rsa-authentication-manager-ct-kip · "**Detection:** web access logs on Web Tier hosts and appliances for CT-KIP requests carrying a SOAP fault, the delivery CISA describes for the Axis flaw (...), where request bodies are logged, and process starts under the web application server."
  Access logs do not normally hold request bodies, and the condition 'where request bodies are logged' sits after the citation, so it reads as attached to CISA's description. Lead with the runnable sign: 'process starts under the web application server and, where a WAF or proxy logs request bodies, CT-KIP requests carrying a SOAP fault', keeping the citation on the SOAP clause.

#4 · 2026-12-26/cve-2026-108172-docusnap-server-unauthenticated-command · "headline: "Docusnap Server flaw with public proof of concept runs commands without login: patch, restrict port 9001""
  As written the flaw itself runs the commands; RedTeam says 'unauthenticated attackers with network access to the Docusnap HTTPS API can send malicious snapshots to run arbitrary system commands'. Write 'Docusnap Server flaw with public proof of concept lets attackers run commands without login: patch, restrict port 9001'.

#5 · 2026-12-24/cve-2026-125351-ibm-verify-identity-access-unauthenticated · "updates[] summary: "NCSC-NL expects exploitation attempts against the second bulletin's flaws and rates both likelihood and damage high, ...""
  The record summary leaves out the section's bound, 'IBM reports no observed exploitation or attempts' (NCSC: 'IBM maakt in het beveiligingsadvies geen melding van waargenomen misbruik of pogingen daartoe'). Append it to the summary so the timeline line cannot read as observed activity.

### Verdict

CLEAN

Coverage: no missed angle found (whole-run checks 19 and 20 belong to shard s1)
Claims: 41 in scope, 41 with a verdict row (ok 41)

### Findings summary (machine-readable)

```yaml
- code: F11
  category: editorial-advisory
  entry: 2026-12-26/cve-2026-103052-rsa-authentication-manager-ct-kip
  url_or_quote: "actions[1]: \"block direct CT-KIP traffic to the Web Tier and have it validate requests against the CtkipService WSDL.\""
  summary: "'it' reads as the Web Tier, the nearest noun; RSA-2026-21 puts the check on the proxy ('Enforce the structural validation in the WAF or reverse proxy'). Write 'have the WAF or proxy validate requests against the CtkipService WSDL'."
- code: F11
  category: editorial-advisory
  entry: 2026-12-26/cve-2026-103052-rsa-authentication-manager-ct-kip
  url_or_quote: "RSA's advisory lists this flaw and the Axis flaw together"
  summary: "The body never names CVE-2026-103052, and the sentence before it describes one flaw caused by bundled Axis, so 'this flaw and the Axis flaw' is unreadable as two ids; RSA's 'CVE Identier(s)' line gives 'CVE-2026-103052, CVE-2026-90436'. Write 'RSA's advisory lists CVE-2026-103052 together with the Axis flaw CVE-2026-90436'."
- code: F11
  category: editorial-advisory
  entry: 2026-12-26/cve-2026-103052-rsa-authentication-manager-ct-kip
  url_or_quote: "**Detection:** web access logs on Web Tier hosts and appliances for CT-KIP requests carrying a SOAP fault, the delivery CISA describes for the Axis flaw (...), where request bodies are logged, and process starts under the web application server."
  summary: "Access logs do not normally hold request bodies, and the condition 'where request bodies are logged' sits after the citation, so it reads as attached to CISA's description. Lead with the runnable sign: 'process starts under the web application server and, where a WAF or proxy logs request bodies, CT-KIP requests carrying a SOAP fault', keeping the citation on the SOAP clause."
- code: F11
  category: editorial-advisory
  entry: 2026-12-26/cve-2026-108172-docusnap-server-unauthenticated-command
  url_or_quote: "headline: \"Docusnap Server flaw with public proof of concept runs commands without login: patch, restrict port 9001\""
  summary: "As written the flaw itself runs the commands; RedTeam says 'unauthenticated attackers with network access to the Docusnap HTTPS API can send malicious snapshots to run arbitrary system commands'. Write 'Docusnap Server flaw with public proof of concept lets attackers run commands without login: patch, restrict port 9001'."
- code: F11
  category: editorial-advisory
  entry: 2026-12-24/cve-2026-125351-ibm-verify-identity-access-unauthenticated
  url_or_quote: "updates[] summary: \"NCSC-NL expects exploitation attempts against the second bulletin's flaws and rates both likelihood and damage high, ...\""
  summary: "The record summary leaves out the section's bound, 'IBM reports no observed exploitation or attempts' (NCSC: 'IBM maakt in het beveiligingsadvies geen melding van waargenomen misbruik of pogingen daartoe'). Append it to the summary so the timeline line cannot read as observed activity."
```

## Retro

The RSA advisory has no cached body and neither extract nor jina renders it; only WebFetch reads it, so three body claims rest on a summariser.
One change: cache the WebFetch or rendered text of client-shell vendor advisories at compose time.
