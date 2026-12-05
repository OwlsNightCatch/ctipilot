**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-05T05:28:49Z · ended_at=2026-12-05T05:33:58Z · duration_seconds=309

## Verification report: 2026-12-05T0355Z-intel (iter3.s2, role post-fix)

### Deltas

- 1. F4 Confluence summary/body "no source reports exploitation of Confluence": confirmed fixed. Summary, body and sections now report Rapid7 MDR detection on 2026-11-13; ETR page says "On November 13, 2026, Rapid7 MDR detected exploitation of CVE-2026-90436 against Atlassian Confluence Data Center in a customer environment."
- 2. F4 Confluence sourcing_note: confirmed fixed; now names Rapid7 MDR as the source of the intrusion and keeps the CISA clause (KEV added 2026-11-18, page names no product or actor). Minor wording points filed as one F11.
- 3. F8 Confluence Detection: confirmed fixed; observed behavior (HTTP 500 POSTs, Bash/curl children, MySQL with Confluence credentials, Crowd, AS-REP attempt, M365 legacy-auth sign-in about twelve hours in) matches the ETR page clause by clause. One residual uncited element (XML-RPC endpoint) filed low confidence.
- 4. F16 Confluence priority: confirmed; high is the level the earlier finding asked for (at least high), and the ETR page, KEV, Metasploit module and Rapid7 emergency-remediation advice support it.
- 5. F9 Metasploit module date: confirmed fixed; section and summary say the ETR post dates the module to 2026-11-17 (PR 22153) and the 2026-12-04 wrap-up lists the same PR #22153 among its modules.

### F3 Citation does not support the claim

#1 · 2026-11-11/confluence-dc-cve-2026-90436-apache-axis-remote-api-rce · claim 0643365f65 · "its second revision notes that an exploit was added (translated from German) ([BSI CERT-Bund, 2026-11-10])"
  (low confidence) The prose names the revision marker but not its date. BSI CSAF for WID-SEC-2026-4427 (bsi-csaf recipe; the portal URL is a JS shell) lists revision 2, date 2026-11-16T23:00:00Z, summary "Exploit aufgenommen", while the label date 2026-11-10 is the initial release. Name the revision date in the clause ("second revision of 2026-11-16 (23:00 UTC)").
  class: revision

### F5 Claims missing inline citation

#2 · 2026-11-11/confluence-dc-cve-2026-90436-apache-axis-remote-api-rce · claim 459e8ca995 · "**Detection:** web access logs for requests to the soap-axis1 servlet path and the XML-RPC endpoint from unexpected sources"
  (low confidence) Rapid7 (ETR post) and Atlassian name only the soap-axis1/confluenceservice-v2 servlet path and Bash/curl child processes of the Java process. No cited page names an XML-RPC endpoint as an exploitation path, and the iteration-1 marker that this part was an inference from the mechanics was removed with the rewrite. Drop "and the XML-RPC endpoint" or mark it as inference.
  class: uncited

### F11 Editorial / less-is-more flags

#4 · 2026-11-11/confluence-dc-cve-2026-90436-apache-axis-remote-api-rce · "techniques: [T1190]"
  The new section documents behaviors with no id: Bash and curl launched by the Java process (T1059.004 Unix Shell), a failed AS-REP roast against a domain controller (T1558.004), reads of credential-named attachments and Confluence database credentials (T1552.001), and a Microsoft 365 sign-in with legacy authentication by a service account (T1078.004); all resolve in attack_data. Add those that fit; check 6 treats a clearly described behavior with no id as F11.

#5 · 2026-11-11/confluence-dc-cve-2026-90436-apache-axis-remote-api-rce · claim e8eaee37f3 · "sourcing_note: "Rapid7 MDR is the only source for the observed Confluence intrusion and for the Metasploit module's date. The N-able N-central exploitation rests on Huntback's count ... and Previdian's honeypot via BleepingComputer""
  (low confidence) Two imprecisions. The module date (2026-11-17) comes from Rapid7's emergent-threat post, not an MDR statement (MDR is the team that observed the intrusion). And the same Rapid7 post says "on November 13, 2026, N-able reported exploitation in the wild against N-central" and the new section cites Rapid7 for N-central exploitation, so "rests on Huntback ... and Previdian" omits the vendor notice. Say "Rapid7" for the date and add N-able's own notice as relayed by Rapid7.

### F14 Quantifier without source

#3 · 2026-11-11/confluence-dc-cve-2026-90436-apache-axis-remote-api-rce · claim c99d0b4af8 · "actions[0]: "On every Confluence Data Center instance, open General Configuration, Further Configuration and clear the Remote API (XML-RPC & SOAP) checkbox now""
  (low confidence) Atlassian: "This feature was fully removed in Confluence 10.0" and "Confluence 10.x and above are not impacted", so on 10.x there is no checkbox to clear. Scope the action to instances on 9.x or earlier (the body Exposure line already does).
  class: scope

### Verdict

CLEAN

Coverage: not assessed in shard s2 (checks 19 and 20 belong to s1); no missed angle seen from the two entries read
Claims: 33 in scope, 33 with a verdict row (F14 1, F3 1, F5 1, ok 30)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: revision
  entry: 2026-11-11/confluence-dc-cve-2026-90436-apache-axis-remote-api-rce
  claim_id: 0643365f65
  url_or_quote: its second revision notes that an exploit was added (translated from German) ([BSI CERT-Bund, 2026-11-10])
  summary: (low confidence) The prose names the revision marker but not its date. BSI CSAF for WID-SEC-2026-4427 (bsi-csaf recipe; the portal URL is a JS shell) lists revision 2, date 2026-11-16T23:00:00Z, summary "Exploit aufgenommen", while the label date 2026-11-10 is the initial release. Name the revision date in the clause ("second revision of 2026-11-16 (23:00 UTC)").
- code: F5
  category: missing-citation
  class: uncited
  entry: 2026-11-11/confluence-dc-cve-2026-90436-apache-axis-remote-api-rce
  claim_id: 459e8ca995
  url_or_quote: '**Detection:** web access logs for requests to the soap-axis1 servlet path and the XML-RPC endpoint from unexpected sources'
  summary: (low confidence) Rapid7 (ETR post) and Atlassian name only the soap-axis1/confluenceservice-v2 servlet path and Bash/curl child processes of the Java process. No cited page names an XML-RPC endpoint as an exploitation path, and the iteration-1 marker that this part was an inference from the mechanics was removed with the rewrite. Drop "and the XML-RPC endpoint" or mark it as inference.
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-11-11/confluence-dc-cve-2026-90436-apache-axis-remote-api-rce
  claim_id: c99d0b4af8
  url_or_quote: 'actions[0]: "On every Confluence Data Center instance, open General Configuration, Further Configuration and clear the Remote API (XML-RPC & SOAP) checkbox now"'
  summary: '(low confidence) Atlassian: "This feature was fully removed in Confluence 10.0" and "Confluence 10.x and above are not impacted", so on 10.x there is no checkbox to clear. Scope the action to instances on 9.x or earlier (the body Exposure line already does).'
- code: F11
  category: editorial-advisory
  entry: 2026-11-11/confluence-dc-cve-2026-90436-apache-axis-remote-api-rce
  url_or_quote: 'techniques: [T1190]'
  summary: 'The new section documents behaviors with no id: Bash and curl launched by the Java process (T1059.004 Unix Shell), a failed AS-REP roast against a domain controller (T1558.004), reads of credential-named attachments and Confluence database credentials (T1552.001), and a Microsoft 365 sign-in with legacy authentication by a service account (T1078.004); all resolve in attack_data. Add those that fit; check 6 treats a clearly described behavior with no id as F11.'
- code: F11
  category: editorial-advisory
  entry: 2026-11-11/confluence-dc-cve-2026-90436-apache-axis-remote-api-rce
  claim_id: e8eaee37f3
  url_or_quote: 'sourcing_note: "Rapid7 MDR is the only source for the observed Confluence intrusion and for the Metasploit module''s date. The N-able N-central exploitation rests on Huntback''s count ... and Previdian''s honeypot via BleepingComputer"'
  summary: (low confidence) Two imprecisions. The module date (2026-11-17) comes from Rapid7's emergent-threat post, not an MDR statement (MDR is the team that observed the intrusion). And the same Rapid7 post says "on November 13, 2026, N-able reported exploitation in the wild against N-central" and the new section cites Rapid7 for N-central exploitation, so "rests on Huntback ... and Previdian" omits the vendor notice. Say "Rapid7" for the date and add N-able's own notice as relayed by Rapid7.
```

## Retro

The BSI WID portal URL is an Angular shell in every transport (extract, cached body, fresh); only the bsi-csaf recipe returned the revision history. A scope note naming the recipe for wid.cert-bund.de rows would save a probe.
Rows without passages (9753916cb0, 399e38798b, 662a4e072d) cost a manual grep each; the cisco and NCSC sources for 662a4e072d were not on the page list at all.
none beyond that
