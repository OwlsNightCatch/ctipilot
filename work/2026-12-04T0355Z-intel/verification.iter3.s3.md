**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-04T04:58:38Z · ended_at=2026-12-04T05:01:10Z · duration_seconds=152

## Verification report: 2026-12-04T0355Z-intel (iter3.s3, role post-fix)

### Deltas

- 13 (Mitel title/headline as-of): confirmed fixed, both now read 'no update as of 2026-12-04' and the fresh page read still prints Revision 1.0, Last Updated 2026-12-02
- 14 (Mitel takeaway scope): confirmed fixed, 'every affected system, those reachable from untrusted networks first' matches 'particularly for systems accessible from untrusted networks, should apply the available mitigations ... without delay'; one new low-confidence point (scripts named only for MiCollab) is finding F3
- 15 (Mitel action scope): confirmed fixed, action says every MiCollab/MiVB SVI system, untrusted-network-reachable first; same scripts-vs-guidance nuance applies as to delta 14 (not raised separately)

### F3 Citation does not support the claim

#1 · 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities · claim 84a24e3573 · "apply the hardening scripts from KB000129466 now on every affected system"
  (low confidence) The Mitel affected-products table gives scripts for MiCollab only ('Mitel has provided configuration hardening guidance and scripts for MiCollab v10.3') and 'configuration hardening guidance' without scripts for MiVB SVI ('Mitel has provided configuration hardening guidance for R2.1.0.9-2 ... apply the provided hardening measures'). The takeaway ('hardening scripts ... on every affected system') and the headline ('apply the service-impacting hardening scripts') read as scripts for both products; the Mitigations section is generic ('guidance and scripts to restrict access to the affected services'). Say 'hardening guidance (scripts for MiCollab)' or 'the KB000129466 hardening measures'.
  class: scope

### F18 Action-item discipline

#2 · 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve · "then check protection plans and pre/post commands in Backup Options for changes nobody made."
  (low confidence) The tail of actions[0] repeats the body's Detection line ('Acronis lists unexpected changes to protection plans and unknown pre/post commands configured in Backup Options as the signs to check'), which is detection guidance restated in an action (check 17b). The update/downgrade builds are the action; keep the check only in Detection and the takeaway, or leave it if the post-update check is judged the start-now step.

### Verdict

CLEAN

Coverage: no missed angle found (shard s3 does not own checks 19 and 20)
Claims: 29 in scope, 29 with a verdict row (F3 1, ok 28)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities
  claim_id: 84a24e3573
  url_or_quote: "apply the hardening scripts from KB000129466 now on every affected system"
  summary: "(low confidence) The Mitel affected-products table gives scripts for MiCollab only ('Mitel has provided configuration hardening guidance and scripts for MiCollab v10.3') and 'configuration hardening guidance' without scripts for MiVB SVI ('Mitel has provided configuration hardening guidance for R2.1.0.9-2 ... apply the provided hardening measures'). The takeaway ('hardening scripts ... on every affected system') and the headline ('apply the service-impacting hardening scripts') read as scripts for both products; the Mitigations section is generic ('guidance and scripts to restrict access to the affected services'). Say 'hardening guidance (scripts for MiCollab)' or 'the KB000129466 hardening measures'."
- code: F18
  category: action-item-discipline
  entry: 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve
  url_or_quote: "then check protection plans and pre/post commands in Backup Options for changes nobody made."
  summary: "(low confidence) The tail of actions[0] repeats the body's Detection line ('Acronis lists unexpected changes to protection plans and unknown pre/post commands configured in Backup Options as the signs to check'), which is detection guidance restated in an action (check 17b). The update/downgrade builds are the action; keep the check only in Detection and the takeaway, or leave it if the post-update check is judged the start-now step."
```

## Retro

Acronis SEC-12645 is a JS shell: the fresh extract returns an empty app div and only the jina copy carries text, so each Acronis claim row's passage is a meta-tag pointer; claims resolved from the jina copy, and the atom feed gave the date.
none for the scope file otherwise: page-by-page grep resolved 29 claims in about six calls.
