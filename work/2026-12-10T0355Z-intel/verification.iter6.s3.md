**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-10T06:07:15Z · ended_at=2026-12-10T06:12:05Z · duration_seconds=290

## Verification report: 2026-12-10T0355Z-intel (iter6.s3, role post-fix)

### Deltas

- iter5 #2 F18 Apereo actions[1]: confirmed fixed. actions[] now holds one item (actions[0]); the dropped item's content stays in the Detection line and the Defender takeaway; the remaining action is cited to the 2026-09-08 and 2026-12-04 advisories and CrowdStrike and introduces no new defect.

### F3 Citation does not support the claim

#1 · 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed · claim 4f51242658 · "Organizations that build with HashiCorp tools or providers are exposed to the other credentials, releases and distribution processes HashiCorp has not finished assessing"
  (low confidence) HCSEC-2026-64 only says 'Our assessment of other potentially affected credentials, software releases, and distribution processes remains ongoing' and 'we have not identified evidence that published releases have been compromised'; the entry drops the 'potentially' and states exposure as fact. Suggested wording: such organizations may be exposed if the open assessment finds further credentials or releases affected.
  class: modality

### F11 Editorial / less-is-more flags

#2 · 2026-11-22/synology-dsm-oauth-api-cve-2026-120382-unauth-file-write · claim 97c0b01922 · "so every affected branch except DSM 6.2 now has a fixed release"
  This fire edited the 2026-11-29 section in place (added 'except DSM 6.2', 'as of 2026-11-29'), but the immutable 2026-11-29 record summary still reads 'so every branch affected by CVE-2026-120382 now has a fixed build', and the 2026-12-10 record summary does not declare the edit; section and record now disagree. Advisory only: the section text is correct against the revision table (rev 5, 2026-12-09, DSM 6.2); the residual is the same class as the accepted Shibboleth record residual.
  class: revision

### Verdict

CLEAN

Coverage: no missed angle found (shard 3 entries only; whole-run checks 19 and 20 belong to shard s1)
Claims: 44 in scope, 44 with a verdict row (F3 1, ok 43)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed
  claim_id: 4f51242658
  url_or_quote: "Organizations that build with HashiCorp tools or providers are exposed to the other credentials, releases and distribution processes HashiCorp has not finished assessing"
  summary: "(low confidence) HCSEC-2026-64 only says 'Our assessment of other potentially affected credentials, software releases, and distribution processes remains ongoing' and 'we have not identified evidence that published releases have been compromised'; the entry drops the 'potentially' and states exposure as fact. Suggested wording: such organizations may be exposed if the open assessment finds further credentials or releases affected."
- code: F11
  category: editorial-advisory
  class: revision
  entry: 2026-11-22/synology-dsm-oauth-api-cve-2026-120382-unauth-file-write
  claim_id: 97c0b01922
  url_or_quote: "so every affected branch except DSM 6.2 now has a fixed release"
  summary: "This fire edited the 2026-11-29 section in place (added 'except DSM 6.2', 'as of 2026-11-29'), but the immutable 2026-11-29 record summary still reads 'so every branch affected by CVE-2026-120382 now has a fixed build', and the 2026-12-10 record summary does not declare the edit; section and record now disagree. Advisory only: the section text is correct against the revision table (rev 5, 2026-12-09, DSM 6.2); the residual is the same class as the accepted Shibboleth record residual."
```

## Retro

Scope passages for the CrowdStrike claims pointed at the cached extract, which cuts case 2 and 3 detail; the raw html.txt copy carried the 9,000 TOTP seeds, LAPS and keytab sentences, so one grep of `other` was needed.
The mentions block on the Apereo immediate_action row listed SAML x0 on a page that prints SAML2; a word-boundary match on stems would avoid the false absence signal.
The dedup lookup with an empty CVE argument printed the whole drop list twice; a name-only form would be cheaper.
