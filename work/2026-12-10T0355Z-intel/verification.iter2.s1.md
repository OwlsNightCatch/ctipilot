**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-10T05:26:06Z · ended_at=2026-12-10T05:33:26Z · duration_seconds=440

## Verification report: 2026-12-10T0355Z-intel (iter2.s1, role post-fix)

### Deltas

- 13 run record bridge_uses: fixed (four new entries plus one KEV-tag record); the Published paragraph is stale on PAN-OS (new F4) and the facts line keeps the Phase 0 KEV count (F11)
- 14 NemesIIS Exposure attribution: confirmed fixed (CERT-EU for Exchange Server and SharePoint Server, Huntress for Outlook on the web, RD Web Access, WSUS)
- 15 NemesIIS exploitation date: confirmed fixed (Huntress 'observed exploitation starting on December 9', window since 2026-12-08)
- 16 NemesIIS legacy path handling: prerequisite and interim measures added, but both hedges dropped (new F3 on claim 1f88b47986)
- 17 NemesIIS techniques: confirmed fixed (T1059.001 PowerShell reverse shell, T1496.001 cryptominers, both on the Huntress page)
- 18 CODESYS 4 December dating: confirmed fixed (changelog item dated 4 December, honeypot item 5 December)
- 19 CODESYS record summary: confirmed fixed
- 20 Publica first official account: confirmed fixed
- 21 Publica spouses and data list: confirmed fixed against the German
- 22 Publica analyses unattributed in the section: confirmed fixed
- 23 Publica record summary: attribution fixed, but it now says 'not anonymised' where the answer says 'nicht vollstaendig anonymisiert' (new F3 on claim 50d0991c86)
- 41 Shibboleth Triage hedge: confirmed fixed
- 42-44 Linux fixed list: confirmed fixed, matches the eight patch entries on EUVD-2026-38034 in body, summary and cves[].fixed
- 45-47 Linux race-condition wording: confirmed fixed in title, headline, body (CISA and EUVD terms)
- 48-49 Linux sourcing_note and takeaway citations: confirmed fixed; a revision-date nuance remains on the EUVD clause (low confidence F3)
- 50 Linux verification single-source-national-cert: confirmed fixed
- 51 Linux durations replaced by dates: confirmed fixed

### F3 Citation does not support the claim

#1 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · claim 1019c5a846 · "Huntress counts 2,261 hosts with exploitation activity as of 2026-12-10 02:30 UTC: most only probed to confirm code execution, a minority with web shells, credential theft attempts and cryptominers, and a few with hands-on-keyboard activity, including a PowerShell reverse shell on a domain controller"
  Splices two Huntress figures. Update #3 gives only "As of December 10 at 2:30 UTC, we've seen 2261 hosts impacted by exploitation activity"; the breakdown ("most of the compromised servers have only been probed so far", "A minority of servers saw follow-on activity", "In a small number of servers, we saw hands-on-keyboard activity ... PowerShell reverse shell on a domain controller") sits in Update #2, "As of December 9 at 21:00 UTC, we have seen more than 1,579 servers". State the breakdown against the 1,579 snapshot of 2026-12-09 21:00 UTC (or drop the colon clause) and keep 2,261 as the later count.
  class: count

#2 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · claim 1f88b47986 · "Exploitation needs legacy path handling, on in a default web.config and for applications targeting a framework older than 4.6.2"
  Both cited pages hedge: Huntress "Reports also say the exploit needs legacy path handling, which is on for a default web.config and for applications that target a framework older than 4.6.2"; watchTowr "Legacy path handling is currently believed to be a requirement for exploitation to be possible." The entry states it as established fact. Restore the hedge ("Huntress and watchTowr report that exploitation is believed to need ...").
  class: modality

#3 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · claim 90fc1aa943 · "(low confidence) The canton of Neuchâtel disabled its internet-exposed services on 2026-12-09 after alerts of critical web-publishing server flaws"
  (low confidence) The release is dated "Publié le 09 décembre 2026" and says "a décidé de désactiver temporairement ... l'accès à l'ensemble des services concernés a été suspendu"; it gives no date for the shutdown itself, only for the release and for "le correctif publié le 9 décembre 2026". Write "said on 2026-12-09 that it had disabled".
  class: date

#4 · 2026-12-10/cve-2026-52910-linux-kernel-bpf-socket-reuseport-use-after · claim b3ed17641b · "(low confidence) ENISA's EUVD record lists the flaw as exploited since 2026-12-09 and scores it CVSS 3.1 7.8 ([ENISA EUVD, 2026-06-19])"
  (low confidence) The exploited flag is current state of a record revised in place: page header "Published Jun 19, 2026, 2:43:33 PM, updated Dec 9, 2026, 9:32:29 PM ... Exploited since Dec 9, 2026". The clause carries the 2026-06-19 publication label without naming the record's update of 2026-12-09; say "the record, updated 2026-12-09, lists ...".
  class: revision

#5 · 2026-10-09/publica-pk-softech-supplier-malware-intrusion-data-outflow · claim 50d0991c86 · "says analyses found the test data only pseudonymised, not anonymised as the supplier had stated, which Publica had not technically checked"
  The answer says "Die Analysen zeigten jedoch, dass die Daten lediglich pseudonymisiert und nicht vollständig anonymisiert wurden" (not fully anonymised), and the section itself writes "only pseudonymised and not fully anonymised". The record summary drops "fully" and so states more than the section; also "which" can read as the pseudonymisation rather than the anonymisation process Publica had not checked. Write "not fully anonymised" and name the process.
  class: scope

### F4 Unsupported / hallucinated facts

#7 · runs/2026-12-10/2026-12-10T0355Z-intel · "**Published.** Five critical vulnerability entries (NemesIIS .NET Framework, F5 BIG-IP APM, Cisco Secure Email Gateway, FortiManager/FortiAnalyzer, plus the Apereo CAS record rewritten to critical), one high (PAN-OS SAML signature flaw, vendor says exploit attempts, not confirmed exploitation)"
  entries/2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw.md carries `priority: critical` (iteration 1 raised it, and the run record's own generated facts line lists five new vulnerability/critical entries). The Published paragraph still calls PAN-OS "one high" and counts the critical entries without it. Rewrite as five new critical vulnerability entries (NemesIIS, F5 BIG-IP APM, Cisco Secure Email Gateway, FortiManager/FortiAnalyzer, PAN-OS) plus the Apereo CAS record rewritten to critical; the same sentence also groups HashiCorp (notable incident) and Dragos (notable threat) under "an incident at the routine floor", which only Nestlé is.

### F11 Editorial / less-is-more flags

#8 · 2026-12-10/cve-2026-52910-linux-kernel-bpf-socket-reuseport-use-after · claim 243eaef7d3 · "ENISA's EUVD record, published 2026-06-19, lists it as exploited since the same day"
  Advisory: "the same day" sits next to 2026-06-19 and reads as that date, while the EUVD flag says "Exploited since Dec 9, 2026" (the catalogue day). Write "since 2026-12-09".

#9 · runs/2026-12-10/2026-12-10T0355Z-intel · "KEV window 7 addition(s), 6 not covered"
  Advisory: the generated facts line keeps the Phase 0 count, while `python3 tools/kev_window_diff.py --since 2026-12-07` now reports 7 additions with 2 not covered (CVE-2026-144435 mention-only, CVE-2026-23871 not covered) and the notes below say five covered. A reader meets two numbers; say in the KEV paragraph that the facts line is the Phase 0 count.

#10 · 2026-12-10/cve-2026-52910-linux-kernel-bpf-socket-reuseport-use-after · "(low confidence) cves_seen: Linux kernel BPF reuseport use-after-free race, in CISA KEV"
  (low confidence) Advisory, state not entry: `coverage_lookup.py check` still prints the registry summary for CVE-2026-52910 as "use-after-free race", the term iteration 1 removed from the entry because no cited page says it (CISA: "Race Condition"; EUVD: "resulting in various bugs"). Align the cves_seen label.

### F18 Action-item discipline

#6 · 2026-12-02/shibboleth-sp-opensaml-c-critical-forged-session-flaw-in-the · claim a2771852b9 · "(low confidence) Search the web server's access logs (not the Service Provider's own) over the full retention period for requests to the ECP endpoint path whose query string carries SAMLResponse, Signature or SigAlg parameters."
  (low confidence) actions[1] restates the body's **Detection:** line almost word for word (web-server logs, not the SP's own, ECP endpoint, SAMLResponse/Signature/SigAlg, "search the full retention period"), which F18(b) names; keep it only if the action carries something the Detection line does not (for example the concrete log source or time window).
  class: actions

### Verdict

NEEDS_FIXES (truth: 4, editorial: 0, advisory: 6)

Coverage: no missed angle found
Claims: 70 in scope, 70 with a verdict row (F18 1, F3 5, ok 64)

### Findings summary (machine-readable)

```yaml
- {"code": "F3", "category": "claim-not-supported", "class": "count", "entry": "2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net", "claim_id": "1019c5a846", "url_or_quote": "Huntress counts 2,261 hosts with exploitation activity as of 2026-12-10 02:30 UTC: most only probed to confirm code execution, a minority with web shells, credential theft attempts and cryptominers, and a few with hands-on-keyboard activity, including a PowerShell reverse shell on a domain controller", "summary": "Splices two Huntress figures. Update #3 gives only \"As of December 10 at 2:30 UTC, we've seen 2261 hosts impacted by exploitation activity\"; the breakdown (\"most of the compromised servers have only been probed so far\", \"A minority of servers saw follow-on activity\", \"In a small number of servers, we saw hands-on-keyboard activity ... PowerShell reverse shell on a domain controller\") sits in Update #2, \"As of December 9 at 21:00 UTC, we have seen more than 1,579 servers\". State the breakdown against the 1,579 snapshot of 2026-12-09 21:00 UTC (or drop the colon clause) and keep 2,261 as the later count."}
- {"code": "F3", "category": "claim-not-supported", "class": "modality", "entry": "2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net", "claim_id": "1f88b47986", "url_or_quote": "Exploitation needs legacy path handling, on in a default web.config and for applications targeting a framework older than 4.6.2", "summary": "Both cited pages hedge: Huntress \"Reports also say the exploit needs legacy path handling, which is on for a default web.config and for applications that target a framework older than 4.6.2\"; watchTowr \"Legacy path handling is currently believed to be a requirement for exploitation to be possible.\" The entry states it as established fact. Restore the hedge (\"Huntress and watchTowr report that exploitation is believed to need ...\")."}
- {"code": "F3", "category": "claim-not-supported", "class": "date", "entry": "2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net", "claim_id": "90fc1aa943", "url_or_quote": "(low confidence) The canton of Neuchâtel disabled its internet-exposed services on 2026-12-09 after alerts of critical web-publishing server flaws", "summary": "(low confidence) The release is dated \"Publié le 09 décembre 2026\" and says \"a décidé de désactiver temporairement ... l'accès à l'ensemble des services concernés a été suspendu\"; it gives no date for the shutdown itself, only for the release and for \"le correctif publié le 9 décembre 2026\". Write \"said on 2026-12-09 that it had disabled\"."}
- {"code": "F3", "category": "claim-not-supported", "class": "revision", "entry": "2026-12-10/cve-2026-52910-linux-kernel-bpf-socket-reuseport-use-after", "claim_id": "b3ed17641b", "url_or_quote": "(low confidence) ENISA's EUVD record lists the flaw as exploited since 2026-12-09 and scores it CVSS 3.1 7.8 ([ENISA EUVD, 2026-06-19])", "summary": "(low confidence) The exploited flag is current state of a record revised in place: page header \"Published Jun 19, 2026, 2:43:33 PM, updated Dec 9, 2026, 9:32:29 PM ... Exploited since Dec 9, 2026\". The clause carries the 2026-06-19 publication label without naming the record's update of 2026-12-09; say \"the record, updated 2026-12-09, lists ...\"."}
- {"code": "F3", "category": "claim-not-supported", "class": "scope", "entry": "2026-10-09/publica-pk-softech-supplier-malware-intrusion-data-outflow", "claim_id": "50d0991c86", "url_or_quote": "says analyses found the test data only pseudonymised, not anonymised as the supplier had stated, which Publica had not technically checked", "summary": "The answer says \"Die Analysen zeigten jedoch, dass die Daten lediglich pseudonymisiert und nicht vollständig anonymisiert wurden\" (not fully anonymised), and the section itself writes \"only pseudonymised and not fully anonymised\". The record summary drops \"fully\" and so states more than the section; also \"which\" can read as the pseudonymisation rather than the anonymisation process Publica had not checked. Write \"not fully anonymised\" and name the process."}
- {"code": "F18", "category": "action-item-discipline", "class": "actions", "entry": "2026-12-02/shibboleth-sp-opensaml-c-critical-forged-session-flaw-in-the", "claim_id": "a2771852b9", "url_or_quote": "(low confidence) Search the web server's access logs (not the Service Provider's own) over the full retention period for requests to the ECP endpoint path whose query string carries SAMLResponse, Signature or SigAlg parameters.", "summary": "(low confidence) actions[1] restates the body's **Detection:** line almost word for word (web-server logs, not the SP's own, ECP endpoint, SAMLResponse/Signature/SigAlg, \"search the full retention period\"), which F18(b) names; keep it only if the action carries something the Detection line does not (for example the concrete log source or time window)."}
- {"code": "F4", "category": "hallucinated-fact", "entry": "runs/2026-12-10/2026-12-10T0355Z-intel", "url_or_quote": "**Published.** Five critical vulnerability entries (NemesIIS .NET Framework, F5 BIG-IP APM, Cisco Secure Email Gateway, FortiManager/FortiAnalyzer, plus the Apereo CAS record rewritten to critical), one high (PAN-OS SAML signature flaw, vendor says exploit attempts, not confirmed exploitation)", "summary": "entries/2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw.md carries `priority: critical` (iteration 1 raised it, and the run record's own generated facts line lists five new vulnerability/critical entries). The Published paragraph still calls PAN-OS \"one high\" and counts the critical entries without it. Rewrite as five new critical vulnerability entries (NemesIIS, F5 BIG-IP APM, Cisco Secure Email Gateway, FortiManager/FortiAnalyzer, PAN-OS) plus the Apereo CAS record rewritten to critical; the same sentence also groups HashiCorp (notable incident) and Dragos (notable threat) under \"an incident at the routine floor\", which only Nestlé is."}
- {"code": "F11", "category": "editorial-advisory", "entry": "2026-12-10/cve-2026-52910-linux-kernel-bpf-socket-reuseport-use-after", "claim_id": "243eaef7d3", "url_or_quote": "ENISA's EUVD record, published 2026-06-19, lists it as exploited since the same day", "summary": "Advisory: \"the same day\" sits next to 2026-06-19 and reads as that date, while the EUVD flag says \"Exploited since Dec 9, 2026\" (the catalogue day). Write \"since 2026-12-09\"."}
- {"code": "F11", "category": "editorial-advisory", "entry": "runs/2026-12-10/2026-12-10T0355Z-intel", "url_or_quote": "KEV window 7 addition(s), 6 not covered", "summary": "Advisory: the generated facts line keeps the Phase 0 count, while `python3 tools/kev_window_diff.py --since 2026-12-07` now reports 7 additions with 2 not covered (CVE-2026-144435 mention-only, CVE-2026-23871 not covered) and the notes below say five covered. A reader meets two numbers; say in the KEV paragraph that the facts line is the Phase 0 count."}
- {"code": "F11", "category": "editorial-advisory", "entry": "2026-12-10/cve-2026-52910-linux-kernel-bpf-socket-reuseport-use-after", "url_or_quote": "(low confidence) cves_seen: Linux kernel BPF reuseport use-after-free race, in CISA KEV", "summary": "(low confidence) Advisory, state not entry: `coverage_lookup.py check` still prints the registry summary for CVE-2026-52910 as \"use-after-free race\", the term iteration 1 removed from the entry because no cited page says it (CISA: \"Race Condition\"; EUVD: \"resulting in various bugs\"). Align the cves_seen label."}
```

## Retro

The scope file is 765 lines and exceeds one Read; the first Read needed an offset follow-up, a page-count hint in the header would let the verifier plan parallel reads.
Huntress carries timed updates on one page; the ledger passage for a count claim shows only one update, so spliced figures are found only by reading the page whole, a passage for each as-of figure would help.
none further
