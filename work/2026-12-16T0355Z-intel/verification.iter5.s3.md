**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-16T05:59:08Z · ended_at=2026-12-16T06:04:06Z · duration_seconds=298

## Verification report: 2026-12-16T0355Z-intel (iter5.s3, role post-fix)

### Deltas

- 2 (TYPO3 SA-2026-040 clause): confirmed fixed. The clause now carries the Development-context switch, the system-maintainer and skipped sudo-mode impact and the backend administrator prerequisite, all verbatim on the SA-2026-040 page.
- 3 (TYPO3 Detection cache files): confirmed fixed. 'request-URI-derived content holds PHP code' matches SA-054 (the generator writes the request URI, header values and page content into the PHP cache files) and the directory typo3temp/assets/tx_staticfilecache/ is named there.
- 4 (TYPO3 November entry): partial decision accepted. references[] lists 2026-11-18/typo3-core-security-releases-2026-11-17-installer-chain, which exists; the December CVEs are not in KEV and no page reports exploitation of them, so the missing clause creates no false statement.
- 5 (TYPO3 sourcing_note self-reference): confirmed fixed. The note is two plain provenance sentences with no 'this finding' wording.
- Brief note 'verify_in_this_iteration': my three entries carry no 'not read' process statement and no em dash outside the Update headings; the Trellix SSVC anchors belong to another shard.

### F4 Unsupported / hallucinated facts

#1 · 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical · claim 1d17158526 · "An SVM whose management interface has been reachable from untrusted networks since the 2026-12-10 patch is the exposed class"
  (low confidence) No cited page starts the exposure at the patch date: CTX697390 lists every SVM build before 14.1-73.64 and 13.1-64.43 as affected, and The Hacker News says only 'restrict access to the SVM management interface, and ensure it's not exposed to untrusted networks', with no date for when exploitation or the public PoC began. The 'since the 2026-12-10 patch' bound is the entry's inference stated as the exposed class and would leave out an SVM that was reachable earlier and closed after the patch; say 'an SVM on a build before 14.1-73.64 or 13.1-64.43 whose management interface is reachable from untrusted networks'.
  class: date

### F11 Editorial / less-is-more flags

#2 · 2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure · claim 7d6f20b3f1 · "No source reports exploitation or a public proof of concept. (summary); CVE-2026-138254 ... lets an unauthenticated visitor read server parameters, environment variables and the site configuration through Form Framework placeholders"
  Advisory: the summary states the exploitation status with no 'as of' date (the body carries 'as of 2026-12-16'), and the CVE-2026-138254 clause drops the condition SA-2026-035 puts on the read ('a form field that a finisher option references'), which the Exposure line keeps. Add 'as of 2026-12-16' and, if room, 'where a finisher option references a form field'.
  class: scope

### Verdict

CLEAN

Coverage: no missed angle found
Claims: 42 in scope, 42 with a verdict row (F4 1, ok 41)

### Findings summary (machine-readable)

```yaml
- code: F4
  category: hallucinated-fact
  class: date
  entry: 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical
  claim_id: "1d17158526"
  url_or_quote: "An SVM whose management interface has been reachable from untrusted networks since the 2026-12-10 patch is the exposed class"
  summary: "(low confidence) No cited page starts the exposure at the patch date: CTX697390 lists every SVM build before 14.1-73.64 and 13.1-64.43 as affected, and The Hacker News says only 'restrict access to the SVM management interface, and ensure it's not exposed to untrusted networks', with no date for when exploitation or the public PoC began. The 'since the 2026-12-10 patch' bound is the entry's inference stated as the exposed class and would leave out an SVM that was reachable earlier and closed after the patch; say 'an SVM on a build before 14.1-73.64 or 13.1-64.43 whose management interface is reachable from untrusted networks'."
- code: F11
  category: editorial-advisory
  class: scope
  entry: 2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure
  claim_id: "7d6f20b3f1"
  url_or_quote: "No source reports exploitation or a public proof of concept. (summary); CVE-2026-138254 ... lets an unauthenticated visitor read server parameters, environment variables and the site configuration through Form Framework placeholders"
  summary: "Advisory: the summary states the exploitation status with no 'as of' date (the body carries 'as of 2026-12-16'), and the CVE-2026-138254 clause drops the condition SA-2026-035 puts on the read ('a form field that a finisher option references'), which the Exposure line keeps. Add 'as of 2026-12-16' and, if room, 'where a finisher option references a form field'."
```

## Retro

The scope passage for claim ff6a0cdbf2 (an absence claim) pointed at CERT-FR and CTX697402 date lines; a passage from the NCSC-CH 'No exploitation has been reported so far' line and the cached X post would have saved two greps.
The cached Fortinet extract dropped the 'Known Exploited' and CVSS rows that only the raw html.txt carries; naming the html.txt lines for table rows in the page's `other` entry would save a search.
