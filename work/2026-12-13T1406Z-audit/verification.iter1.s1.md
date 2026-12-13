**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-13T16:19:16Z · ended_at=2026-12-13T16:32:29Z · duration_seconds=793

## Verification report: 2026-12-13T1406Z-audit (iter1.s1, role first)

### F3 Citation does not support the claim

#4 · 2026-12-13/cve-2026-126124-ivanti-it-service-management-unauthenticated · claim fcbfe49857 · "upgrade vTM to 22.9R7, keep its admin panel on an internal interface restricted to trusted IP addresses, and review its administrator accounts after the upgrade ([NCSC-CH, 2026-12-10]"
  The NCSC-CH post 13350 (read via ncsc-csh post 13350) says only 'Vendor patches are available for on-premises ITSM and vTM' and gives the admin-panel and trusted-IP mitigation; it does not name 22.9R7. The fixed build is on CERT-FR AVI-1704 and hol.org, which the narrative cites. Fix: cite the CERT-FR advisory for 22.9R7 in the takeaway or move the version out of the NCSC-cited clause.
  class: fix

#5 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · claim dfaffc9762 · "event_date: "2026-12-09""
  (low confidence) (pre-existing) event_date is 2026-12-09, but the primary (Microsoft's fix and advisory) is dated 2026-12-08 and the entry's own Defender takeaway and evidence quote cite Huntress 'since the first exploitation we observed on December 8'. 2026-12-09 is the date of Huntress's blog post, not of the underlying event. Not touched by this fire's update; advisory only.
  class: date

### F4 Unsupported / hallucinated facts

#1 · 2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol · "Limes counted 1,094 internet-reachable controllers, none of the 417 with a known version patched."
  Frontmatter `summary` (last sentence) still carries Limes' first count. The newest section (2026-12-13T15:23:22Z) and the live exposure page (https://plc2shell.com/en/plc2shell-vulnerability/, scan of 3 December) give 1,287 confirmed controllers in 44 countries, none of the 591 with a known version patched, so the summary asserts a superseded figure (check 10g). The correction record declares fields: [body] only, so the summary was never moved to the current state; the audit's own truth pass TE (truth-TE.yaml) flagged the same summary. Fix: restate the clause as 1,287 / 44 countries / 0 of 591 (the 3 December scan, as Limes now states it) and add summary to the record's fields.
  class: count

#2 · docs/audits/2026-12-13-quality-audit.md · "so nine of them needed small fixes inside the same internal record"
  The same sentence enumerates ten distinct entries (Balbooa, MassTraction, Adobe Commerce, the third N-able chain, CitrixBleed 2, Rapid7 WebDAV, Lazarus, StyleSmuggler, LiteLLM, JFrog; N-able and StyleSmuggler are named twice), and the internal records' `fields` on disk show ten tagged entries with non-cves changes. Section 5 of the report says nine, and runs/2026-12-13/2026-12-13T1406Z-audit.md line 649 repeats 'nine of the tagged entries needed small fixes'. Fix: ten in both places, or recount against the records.
  class: count

#3 · docs/audits/2026-12-13-quality-audit.md · "2.9 techniques per entry."
  Window composition item 5: the 26 window entries carry 78 `techniques[]` ids on disk, 78/26 = 3.0 per entry. The 2.9 figure matches the state before the NemesIIS update added T1685 and T1574.001 (76/26 = 2.92). Fix: 3.0, or take the figure after the last entry edit.
  class: count

### F17 Classification missing or inconsistent

#6 · 2026-12-13/cve-2026-126124-ivanti-it-service-management-unauthenticated · claim 91745cb695 · "classification: {reliability: A, credibility: 1}"
  (low confidence) credibility 1 while the vulnerability facts (CVE list, scores, affected versions) trace to one origin, Ivanti, which NCSC-CH and CERT-FR restate, and the one independent observation (Previdian's honeypot attempt) corroborates only the exploitation attempt. The store's own convention (JFrog sourcing note) keeps credibility at 2 for national-CERT restatements of a vendor advisory. Consider credibility 2.
  class: attribution

### F18 Action-item discipline

#7 · 2026-07-10/citrixbleed-2-dragonforce-iab-kill-chain-stac3725 · "Hunt NetScaler ns.log for a burst of AAA LOGIN_FAILED events carrying binary/unprintable User values from a single source IP"
  (low confidence) (pre-existing) actions[1] restates the body's Defender takeaway detection (binary/unprintable data leaking through the login failures), the same class as the three actions this fire dropped as restating the body. Not changed by this fire; advisory only.
  class: actions

### Verdict

NEEDS_FIXES (truth: 4, editorial: 0, advisory: 3)

Coverage: no missed angle found
Claims: 64 in scope, 64 with a verdict row (F17 1, F3 2, ok 61)

### Findings summary (machine-readable)

```yaml
- code: F4
  category: hallucinated-fact
  class: count
  entry: 2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol
  url_or_quote: Limes counted 1,094 internet-reachable controllers, none of the 417 with a known version patched.
  summary: 'Frontmatter `summary` (last sentence) still carries Limes'' first count. The newest section (2026-12-13T15:23:22Z) and the live exposure page (https://plc2shell.com/en/plc2shell-vulnerability/, scan of 3 December) give 1,287 confirmed controllers in 44 countries, none of the 591 with a known version patched, so the summary asserts a superseded figure (check 10g). The correction record declares fields: [body] only, so the summary was never moved to the current state; the audit''s own truth pass TE (truth-TE.yaml) flagged the same summary. Fix: restate the clause as 1,287 / 44 countries / 0 of 591 (the 3 December scan, as Limes now states it) and add summary to the record''s fields.'
- code: F4
  category: hallucinated-fact
  class: count
  entry: docs/audits/2026-12-13-quality-audit.md
  url_or_quote: so nine of them needed small fixes inside the same internal record
  summary: 'The same sentence enumerates ten distinct entries (Balbooa, MassTraction, Adobe Commerce, the third N-able chain, CitrixBleed 2, Rapid7 WebDAV, Lazarus, StyleSmuggler, LiteLLM, JFrog; N-able and StyleSmuggler are named twice), and the internal records'' `fields` on disk show ten tagged entries with non-cves changes. Section 5 of the report says nine, and runs/2026-12-13/2026-12-13T1406Z-audit.md line 649 repeats ''nine of the tagged entries needed small fixes''. Fix: ten in both places, or recount against the records.'
- code: F4
  category: hallucinated-fact
  class: count
  entry: docs/audits/2026-12-13-quality-audit.md
  url_or_quote: 2.9 techniques per entry.
  summary: 'Window composition item 5: the 26 window entries carry 78 `techniques[]` ids on disk, 78/26 = 3.0 per entry. The 2.9 figure matches the state before the NemesIIS update added T1685 and T1574.001 (76/26 = 2.92). Fix: 3.0, or take the figure after the last entry edit.'
- code: F3
  category: claim-not-supported
  class: fix
  entry: 2026-12-13/cve-2026-126124-ivanti-it-service-management-unauthenticated
  claim_id: fcbfe49857
  url_or_quote: upgrade vTM to 22.9R7, keep its admin panel on an internal interface restricted to trusted IP addresses, and review its administrator accounts after the upgrade ([NCSC-CH, 2026-12-10]
  summary: 'The NCSC-CH post 13350 (read via ncsc-csh post 13350) says only ''Vendor patches are available for on-premises ITSM and vTM'' and gives the admin-panel and trusted-IP mitigation; it does not name 22.9R7. The fixed build is on CERT-FR AVI-1704 and hol.org, which the narrative cites. Fix: cite the CERT-FR advisory for 22.9R7 in the takeaway or move the version out of the NCSC-cited clause.'
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
  claim_id: dfaffc9762
  url_or_quote: 'event_date: "2026-12-09"'
  summary: (low confidence) (pre-existing) event_date is 2026-12-09, but the primary (Microsoft's fix and advisory) is dated 2026-12-08 and the entry's own Defender takeaway and evidence quote cite Huntress 'since the first exploitation we observed on December 8'. 2026-12-09 is the date of Huntress's blog post, not of the underlying event. Not touched by this fire's update; advisory only.
- code: F17
  category: classification
  class: attribution
  entry: 2026-12-13/cve-2026-126124-ivanti-it-service-management-unauthenticated
  claim_id: 91745cb695
  url_or_quote: 'classification: {reliability: A, credibility: 1}'
  summary: (low confidence) credibility 1 while the vulnerability facts (CVE list, scores, affected versions) trace to one origin, Ivanti, which NCSC-CH and CERT-FR restate, and the one independent observation (Previdian's honeypot attempt) corroborates only the exploitation attempt. The store's own convention (JFrog sourcing note) keeps credibility at 2 for national-CERT restatements of a vendor advisory. Consider credibility 2.
- code: F18
  category: action-item-discipline
  class: actions
  entry: 2026-07-10/citrixbleed-2-dragonforce-iab-kill-chain-stac3725
  url_or_quote: Hunt NetScaler ns.log for a burst of AAA LOGIN_FAILED events carrying binary/unprintable User values from a single source IP
  summary: (low confidence) (pre-existing) actions[1] restates the body's Defender takeaway detection (binary/unprintable data leaking through the login failures), the same class as the three actions this fire dropped as restating the body. Not changed by this fire; advisory only.
```

## Retro

The NCSC.ch hub citation URL caches no body, so every claim on post 13350 needed the ncsc-csh recipe by hand; mapping the hash URL to the cached api/v1/posts/<id>/details body in the scope pages block would save the lookup.
The audit report and run record carry many derived counts (techniques per entry, nine/ten fixes, EPSS 25 of 84); a generated facts block for those figures beside the existing facts line would make them checkable in one call.
none further
