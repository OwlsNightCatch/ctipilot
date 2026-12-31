**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-31T06:39:12Z · ended_at=2026-12-31T06:44:58Z · duration_seconds=346

## Verification report: 2026-12-31T0355Z-intel (iter6.s2, role post-fix)

### Deltas

- F11 us-agencies takeaway: confirmed fixed; NSA's 'DSA, the deprecated Diffie-Hellman groups, and pairing-based cryptography' is kept as a set, IKE 22 to 24 as examples.
- F8 clickdimensions change line: declined, accepted and not re-raised; tools/entry_record.py refuses a change kind the diff does not show, and this diff only widens an existing action.
- F8 clickdimensions Detection baseline: confirmed fixed; the status page lists the source networks and two client identifiers for sign-ins from 16 December, and no value is printed.
- F8 darksword takeaway: confirmed fixed; ReconX's waves table runs 10 July to 12 December, largest 13 August, and its advice is to search every script file to the last line.
- F3 yootheme action: confirmed fixed; 'one can restore deleted files' matches the baby.php hedge and nothing new is introduced.

### F3 Citation does not support the claim

#1 · 2026-12-31/us-agencies-name-public-key-algorithms-to-migrate-first · claim b9dff8ea8f · "a later update of the post says locally trusted private PKIs are not blocked"
  An undated publisher revision. The page prints 'Update (12/11/2026): This post has been updated to clarify ...' (11 December 2026, dateModified 2026-12-11), so the sentence cited to the 2026-12-03 post must name it. Fix: 'an update of 11 December says locally trusted private PKIs are not blocked'.
  class: date

#2 · 2026-12-31/zabbix-server-and-proxy-psk-and-certificate-checks-skipped · claim 7e1589b3e4 · "published with a reproducer, that Zabbix has not confirmed; the ticket was unresolved as of 31 December 2026, and CERT-Bund marks the flaw unpatched ([BSI CERT-Bund, 2026-12-29](https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5599))"
  Low severity: the ticket facts are cited only to CERT-Bund, whose 29 December record (version 1) carries no ticket status and no reproducer and only lists ZBX-28543 as a reference; the 'unpatched' half holds (portal flag noPatch: true). The ticket itself shows 'Resolution: Unresolved' and a 'Reproducer' section (https://support.zabbix.com/browse/ZBX-28543). Fix: cite ([Ada Logics, 2026-12-29](https://support.zabbix.com/browse/ZBX-28543)) after 'as of 31 December 2026', keeping the CERT-Bund citation on its own clause.
  class: date

### Verdict

NEEDS_FIXES (truth: 2, editorial: 0, advisory: 0)

Coverage: no missed angle found (whole-run checks belong to shard s1)
Claims: 29 in scope, 29 with a verdict row (F3 2, ok 27)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: date
  entry: "2026-12-31/us-agencies-name-public-key-algorithms-to-migrate-first"
  claim_id: "b9dff8ea8f"
  url_or_quote: "a later update of the post says locally trusted private PKIs are not blocked"
  summary: "An undated publisher revision. The page prints 'Update (12/11/2026): This post has been updated to clarify ...' (11 December 2026, dateModified 2026-12-11), so the sentence cited to the 2026-12-03 post must name it. Fix: 'an update of 11 December says locally trusted private PKIs are not blocked'."
- code: F3
  category: claim-not-supported
  class: date
  entry: "2026-12-31/zabbix-server-and-proxy-psk-and-certificate-checks-skipped"
  claim_id: "7e1589b3e4"
  url_or_quote: "published with a reproducer, that Zabbix has not confirmed; the ticket was unresolved as of 31 December 2026, and CERT-Bund marks the flaw unpatched ([BSI CERT-Bund, 2026-12-29](https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5599))"
  summary: "Low severity: the ticket facts are cited only to CERT-Bund, whose 29 December record (version 1) carries no ticket status and no reproducer and only lists ZBX-28543 as a reference; the 'unpatched' half holds (portal flag noPatch: true). The ticket itself shows 'Resolution: Unresolved' and a 'Reproducer' section (https://support.zabbix.com/browse/ZBX-28543). Fix: cite ([Ada Logics, 2026-12-29](https://support.zabbix.com/browse/ZBX-28543)) after 'as of 31 December 2026', keeping the CERT-Bund citation on its own clause."
```

## Retro

CERT-Bund's 'unpatched' flag is in neither the cached extract nor the CSAF, only the portal API's noPatch field; it took four extra calls. Printing noPatch in the WID extract would remove that cost.
