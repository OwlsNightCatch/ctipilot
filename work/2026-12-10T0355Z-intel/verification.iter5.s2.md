**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-10T05:57:20Z · ended_at=2026-12-10T06:02:59Z · duration_seconds=339

## Verification report: 2026-12-10T0355Z-intel (iter5.s2, role post-fix)

### Deltas

- 3. Apereo sourcing_note 'CERT-FR also published the September advisory': confirmed fixed. CERTFR-2026-AVI-1150 says 'Se référer au bulletin de sécurité de l'éditeur pour l'obtention des correctifs' and lists the Apereo bulletin of 2026-09-08 under Documentation; first version 10 septembre 2026. No new defect introduced.
- 15. ARTEX record summary 'confirms with high confidence the Agriculture Department among the victims': confirmed fixed. SpyCloud says 'The victims we can confirm with high confidence include the US Department of Agriculture (USDA)'; the section sentence and the record summary now agree with it.

### F18 Action-item discipline

#1 · 2026-09-11/apereo-cas-embargoed-rce-7-3-8-3-patch-now · claim 9457873e9b · "review child processes of the Java CAS process and outbound connections from the host, and where either shows activity rotate the SAML and OAuth signing keys, Kerberos keytabs, TOTP secrets and service credentials the server could read"
  actions[1] is assembled from two lines the body already carries. The body's Detection line says 'process-creation telemetry for children of the Java CAS process ... egress logs for connections the server does not normally make', and the Defender takeaway says 'on any server exposed before updating review children of the CAS process and egress and rotate the signing keys, TOTP secrets, keytabs and service credentials it could read if anything shows'. This is check 17(b), the same shape as the Shibboleth (iteration 2) and Synology (iteration 4) actions[1] that were removed for restating Detection. Keep actions[0] (the update to 7.3.9 and 8.0.5 with the 7.3.8.3 floor) and drop actions[1], or replace it with a task the Detection and takeaway lines do not already state.
  class: actions

### Verdict

NEEDS_FIXES (truth: 0, editorial: 1, advisory: 0)

Coverage: no missed angle found (whole-run checks 19 and 20 belong to shard s1)
Claims: 60 in scope, 60 with a verdict row (F18 1, ok 59)

### Findings summary (machine-readable)

```yaml
- code: F18
  category: action-item-discipline
  class: actions
  entry: 2026-09-11/apereo-cas-embargoed-rce-7-3-8-3-patch-now
  claim_id: 9457873e9b
  url_or_quote: "review child processes of the Java CAS process and outbound connections from the host, and where either shows activity rotate the SAML and OAuth signing keys, Kerberos keytabs, TOTP secrets and service credentials the server could read"
  summary: "actions[1] is assembled from two lines the body already carries. The body's Detection line says 'process-creation telemetry for children of the Java CAS process ... egress logs for connections the server does not normally make', and the Defender takeaway says 'on any server exposed before updating review children of the CAS process and egress and rotate the signing keys, TOTP secrets, keytabs and service credentials it could read if anything shows'. This is check 17(b), the same shape as the Shibboleth (iteration 2) and Synology (iteration 4) actions[1] that were removed for restating Detection. Keep actions[0] (the update to 7.3.9 and 8.0.5 with the 7.3.8.3 floor) and drop actions[1], or replace it with a task the Detection and takeaway lines do not already state."
```

## Retro

The CrowdStrike cached extract stops before Case 2, Case 3 and the Recommendations, so the case-detail and recommendation claims had to be read from the raw page text (html.txt); a note in the scope pages block that the extract was cut would save a grep.
none beyond that: the page-by-page greps and the review views carried the pass.
