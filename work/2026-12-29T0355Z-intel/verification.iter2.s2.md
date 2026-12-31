**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-29T05:35:39Z · ended_at=2026-12-29T05:39:03Z · duration_seconds=204

## Verification report: 2026-12-29T0355Z-intel (iter2.s2, role post-fix)

### Deltas

- #10 (F3, notification and count cited to CTX697472): confirmed fixed, the notice carries 'notified affected customers directly' and The Hacker News carries 'has not said how many organizations are affected'.
- #11 (F3, dropped hedge on data list): confirmed fixed, 'this can include' matches The Hacker News and the notice.
- #12 (F3, dropped hedge on configured credentials): confirmed fixed, 'can also include'.
- #13 (F3, event_date): confirmed fixed, 2026-12-24 matches the notice.
- #16 (F3, re-enrolment condition): confirmed fixed, body ties re-enrolment to a different Apple ID only.
- #17 (F6, Citrix notice as primary): confirmed fixed, notice is first source and cited for the incident clauses (read from the run's cached Tech Zone feed, the article page answers 403).
- #18 (F8, NetScaler WAF signatures): confirmed fixed, takeaway states they help mitigate and do not replace the Hotfix.
- #19 (F8, data theft did not involve customer-run servers): confirmed fixed, Exposure line carries it and the notice supports it.
- #20 (F8, detection sign): confirmed fixed, SOAP Fault requests and shells or download tools under the Java server.
- #23 (F18, APNs condition in action): confirmed fixed.
- #24 (F18, compromise check without artifact): confirmed fixed, the action names web and proxy logs and the SOAP Fault sign.
- #25 (F17, rating): confirmed fixed, reliability B, credibility 2, single-source-victim.
- #51 (F8, Hitachi second mitigation): confirmed fixed in body and actions[0]; the summary it quoted did not need to change. See the advisory on the body never stating the first mitigation and the F3 on the action's class-file location.
- #52 (F11, 'suspicious' requests): confirmed fixed.

### F3 Citation does not support the claim

#1 · 2026-12-29/cve-2026-160357-hitachi-content-platform · claim 0ed6e4ac6b · "before any cleanup, record paths and hashes of unexpected JSP and class files in the gateway web root."
  The advisory (https://security.hitachivantara.com/api/v1/security-advisories/29294) puts only the JSP files in the web root: 'unexpected JSP files in the gateway web root, along with the Java and class files generated from them.' The action places the class files there too and drops the generated Java files, so a responder searching the web root alone can miss them when preserving evidence. The body's Detection line has it right. Fix: 'record paths and hashes of unexpected JSP files in the gateway web root and of the Java and class files generated from them'.
  class: scope

### F11 Editorial / less-is-more flags

#2 · 2026-12-29/cve-2026-160357-hitachi-content-platform · "The advisory names no fixed version, and disabling the query API affects applications that use the HCP Search API. The advisory adds a second mitigation"
  The analysis never states the first mitigation, so 'a second mitigation' has no first and the reader of the body is told the side effect of disabling the API without being told to disable it. The advisory: 'Mitigation 1: Disable the metadata query API (recommended)', and the second applies 'in addition to Mitigation 1, not instead of it'. Fix: 'The advisory names no fixed version and recommends disabling the metadata query API on the nodes, which affects applications that use the HCP Search API.'

### Verdict

NEEDS_FIXES (truth: 1, editorial: 0, advisory: 1)

Coverage: no missed angle found (whole-run coverage belongs to shard s1)
Claims: 42 in scope, 42 with a verdict row (F3 1, ok 41)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-29/cve-2026-160357-hitachi-content-platform
  claim_id: "0ed6e4ac6b"
  url_or_quote: "before any cleanup, record paths and hashes of unexpected JSP and class files in the gateway web root."
  summary: "The advisory (https://security.hitachivantara.com/api/v1/security-advisories/29294) puts only the JSP files in the web root: 'unexpected JSP files in the gateway web root, along with the Java and class files generated from them.' The action places the class files there too and drops the generated Java files, so a responder searching the web root alone can miss them when preserving evidence. The body's Detection line has it right. Fix: 'record paths and hashes of unexpected JSP files in the gateway web root and of the Java and class files generated from them'."
- code: F11
  category: editorial-advisory
  entry: 2026-12-29/cve-2026-160357-hitachi-content-platform
  url_or_quote: "The advisory names no fixed version, and disabling the query API affects applications that use the HCP Search API. The advisory adds a second mitigation"
  summary: "The analysis never states the first mitigation, so 'a second mitigation' has no first and the reader of the body is told the side effect of disabling the API without being told to disable it. The advisory: 'Mitigation 1: Disable the metadata query API (recommended)', and the second applies 'in addition to Mitigation 1, not instead of it'. Fix: 'The advisory names no fixed version and recommends disabling the metadata query API on the nodes, which affects applications that use the HCP Search API.'"
```

## Retro

The Citrix notice had body: null in the scope's pages block although its full text sits in a cached Tech Zone RSS file among about 1000 bodies; finding it cost a search and an extraction script.
The Hitachi advisory is a one-line JSON blob, so passages and greps arrive truncated; a text rendering of its sections in the cache would make it one read.
