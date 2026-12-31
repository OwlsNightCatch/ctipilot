**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-31T05:08:06Z · ended_at=2026-12-31T05:17:26Z · duration_seconds=560

## Verification report: 2026-12-31T0355Z-intel (iter1.s3, role first)

### F3 Citation does not support the claim

#2 · 2026-12-31/darksword-and-coruna-iphone-exploit-code-planted-on-more · claim e27156a8e4 · "samples also carry a separate attack for iOS 26.6 to 26.6.2"
  Stated as a working capability. ReconX reports what notes in the malware say and lists 'Whether the path for iOS 26 works outside the attackers' own tests' as unknown; Nextgov: 'could not verify that the attack worked', and iVerify: 'We've yet to see a working exploit for iOS 26x deployed along DarkSword in mass attacks'. Fix: 'notes in samples describe a separate, unverified attack for iOS 26.6 to 26.6.2; iVerify says it has seen no working exploit on iOS 26'.
  class: modality

#3 · 2026-12-31/darksword-and-coruna-iphone-exploit-code-planted-on-more · claim bfb30da4df · "Over 2,000 sites serve or load DarkSword or Coruna iPhone exploits"
  Headline puts a cumulative find count in the present tense. ReconX: 'had found ... by 30 December'; nine news sites 'were clean on 28 December'; Roll Call's script was replaced on 30 December; some listed sites had removed the code. Fix: 'DarkSword or Coruna iPhone exploit code found on over 2,000 sites; update iPhones, check scripts'.
  class: modality

#4 · 2026-12-31/darksword-and-coruna-iphone-exploit-code-planted-on-more · claim e920c8986e · "[WhatsApp, 2026-12-29](https://faq.whatsapp.com/2360246068136496)"
  The page prints only 'Updated December 2026' and carries no publication date (extract: date_guess inferred). The 29 appears to be the time in ReconX's source list ('29 Dec 2026, 16:00 UTC'); tech-ish on 25 December already quoted the same 'From January' sentence from this URL (https://tech-ish.com/2026/12/25/iphone-lose-whatsapp-january-2027/). Fix the citation label and sources[].date: do not present 29 December as the page's date; name the page as read on 31 December.
  class: date

#8 · 2026-12-31/zabbix-server-and-proxy-psk-and-certificate-checks-skipped · claim 9295eb950d · "Zabbix server and proxy skip PSK and certificate checks, so anyone who reaches the trapper port and knows a host name can read its active checks and secret macro values."
  The summary drops every condition. The ticket: checks are skipped only when the connection type differs from the last connection; on a server an autoregistration action must be enabled and the real agent must have connected before; TLSListen=required blocks it. Fix: 'When a host's connection type changes, Zabbix skips its PSK and certificate check. Where the real agent has connected before and, on a server, an autoregistration action is enabled, an unencrypted client that knows the host name can read ...'.
  class: scope

#9 · 2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives · claim 9eadb6a0a6 · "where that waits, add `install tls /bin/false` and run `modprobe -r bonding tls` (this disables bonded interfaces)"
  The action drops the cited exclusion and tells a reader to run it on any host that cannot be patched yet. agus.red: 'Hosts that rely on either should update the kernel instead'; CloudLinux (now cited): 'Don't use this on servers with bonded network interfaces (LACP included) ... takes the network down', also not where a network driver such as mlx5_core depends on tls. Fix: 'where that waits and the host uses no bonding, no kTLS and no network driver that depends on tls, add ...; otherwise livepatch or patch'.
  class: actions

#10 · 2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives · claim 379b234001 · "ENISA now marks Dirty Wrap exploited since 30 December. Patch or livepatch multi-user Linux hosts, or stop the tls module from loading."
  The change line is wider than its section (the section says nothing about blocking the tls module), offers that block without its bonding exclusion, and narrows who must act to 'multi-user' hosts, against the entry's own Exposure (any host where an account or foothold can run code, container hosts included). Fix: 'ENISA now marks Dirty Wrap exploited since 30 December. Patch or livepatch Linux hosts where users or footholds can run code, and reboot any you suspect was attacked.'
  class: scope

#15 · 2026-12-29/claude-desktop-shipped-a-server-unlocked-device-check-module · claim 45fb070f2d · "never Team, Enterprise, API or Claude Code, with the collected data being deleted"
  Anthropic says 'Claude Code in the terminal', not Claude Code: the test ran in Claude Desktop, which this wording clears too widely. It also says data is deleted 'except in limited circumstances where we're legally required to keep it', and counts accounts 'using the app'. Same words stand in the record summary. Fix: 'never Team, Enterprise or API accounts, or Claude Code in the terminal; Anthropic says it is deleting the data, save where law requires keeping it'.
  class: scope

#18 · 2026-12-29/claude-desktop-shipped-a-server-unlocked-device-check-module · "title and headline: 'removed in 20.3155.2'"
  20.3155.2 is the fixed version of the stable channel only; the newly cited page says the latest channel needs 20.9373.0 or higher, so a latest-channel build between the two reads as fixed. Fix: 'removed in 20.3155.2 (stable); latest channel needs 20.9373.0', or drop the version from both.
  class: version

### F4 Unsupported / hallucinated facts

#1 · 2026-12-31/darksword-and-coruna-iphone-exploit-code-planted-on-more · claim 3566037ae8 · "The delivery differs from the expired tags of the [Deadtag campaign]"
  The cited primary says the opposite for part of the campaign: ReconX's table of where the code hides has 'A forgotten tag | The web address in an old script tag ran out, and somebody registered it again | A radio station in the United States'. No cited page states a difference. Fix: delete the sentence, or say that most of ReconX's finds are code injected into pages and scripts and one is a re-registered expired tag as in Deadtag.
  class: uncited

#6 · 2026-12-31/zabbix-server-and-proxy-psk-and-certificate-checks-skipped · claim 179f816b30 · "Zabbix's own ticket is the only first-hand account; CERT-Bund relays it."
  The ticket is not Zabbix's account. It is a third-party report filed on Zabbix's tracker by Adam Korczynski: 'Please attribute Anthropic and Ada Logics ... I have helped validate the found issue, create the report and communicate it to you'. The Jira record shows status Open, priority Trivial, no comments, no fix version: Zabbix has not confirmed it (https://support.zabbix.com/rest/api/2/issue/ZBX-28543). The 'I consider it to be true' line is the reporter's. Fix: sources[0] and evidence publisher to the reporter (Ada Logics for Anthropic, on Zabbix's tracker); sourcing_note 'A researcher's report on Zabbix's public tracker, which CERT-Bund relays. Zabbix has not answered or confirmed it.'; say in the body that Zabbix has not confirmed it.
  class: attribution

#16 · 2026-12-29/claude-desktop-shipped-a-server-unlocked-device-check-module · "sourcing_note: 'One independent analysis; the vendor's statement is read through IT-Connect.'"
  No longer true: this run added Anthropic's own help article as a source and cites it in the body. Fix: 'One independent analysis; Anthropic's help article confirms the test, its dates, the accounts and the fixed versions.'
  class: attribution

### F8 Needs more research

#5 · 2026-12-31/darksword-and-coruna-iphone-exploit-code-planted-on-more · "**Detection:** file-integrity monitoring on web script files ... / actions[1] 'for appended code that loads remote scripts'"
  Both miss the most common form the cited page reports: in 284 of 419 organisations the code is in the page itself (a one-pixel frame outside the screen), and it also sits in third-party files (ad script in cloud storage, shared website-builder script, re-registered tag). A site owner following them can clear a compromised site. Replace with: 'served pages for hidden off-screen frames, and every script they load, own or third-party, for appended lines'.

#11 · 2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives · "When The Hacker News first reported, ... Red Hat had listed no fixed packages and Ubuntu had published no page for the CVE"
  The updated entry never says RHEL is fixable now. Red Hat's record lists fixed kernels since 21-22 December: RHEL 8 4.18.0-553.201.1.el8_10, RHEL 9 5.14.0-741.38.1.el9_9, RHEL 10 6.12.0-264.29.1.el10_3 (https://access.redhat.com/hydra/rest/securitydata/cve/CVE-2026-145930.json). Ubuntu's page, updated 27 December, still shows its linux packages vulnerable with work in progress (https://ubuntu.com/security/CVE-2026-145930). This decides patch now versus workaround. Replace the stale 'first reported' sentence with these two states and add RHEL to cves[].fixed.

#14 · 2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives · "record 2026-12-31T04:50:55Z summary: 'ENISA's vulnerability database has marked the flaw as exploited since 30 December and names no source.'"
  The record summary states less than its section: it omits CloudLinux's report of the public exploit file on shared hosting servers since 17 December, the strongest sign of use in the entry, and the AlmaLinux and CloudLinux fixed kernels. Add both to the summary.

#19 · 2026-12-29/claude-desktop-shipped-a-server-unlocked-device-check-module · "**Exposure:** personal Free, Pro, Max or Ultra accounts ... between December 15 and 27"
  The same Anthropic page says 'Our iOS and Android apps also included code related to a similar test', now turned off, with app updates still to come. This changes who is exposed (staff phones): 'Fixed versions are out for every release channel' reads as everything fixed while the mobile updates are pending. Add one clause to Exposure.

### F10 Missed angles

#20 · 2026-12-29/claude-desktop-shipped-a-server-unlocked-device-check-module · "cut: 'Windows, macOS and Linux builds since at least 15 December 2026.'"
  The run cut a sentence that is still true and that nothing newer replaces (the IT-Connect evidence quote for it is still in the frontmatter); the body no longer names macOS at all. Restore the platforms in Exposure. Search query: 'Claude Desktop umber-finch Windows macOS Linux'.

### F11 Editorial / less-is-more flags

#21 · 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code · "tags: [vulnerabilities, rce, pre-auth, data-breach, patch-available]"
  cves[] now records status exploited and cisa-kev; the tags carry neither actively-exploited nor cisa-kev. Add both.

### F16 Org-triage or priority miscalibration

#12 · 2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives · "priority: notable"
  The flaw is now flagged exploited, has a deterministic public exploit, CloudLinux reports the exploit file on shared hosting servers, and it covers every kernel since 4.20 on servers and container hosts this constituency runs. Patch, livepatch or block is a decision within 7 days beyond the regular cycle: set high.
  class: exploitation

### F17 Classification missing or inconsistent

#7 · 2026-12-31/zabbix-server-and-proxy-psk-and-certificate-checks-skipped · claim b6538927a8 · "classification: {reliability: A, credibility: 2}"
  A is for a vendor's own statement on its product; here the only first-hand account is an outside researcher's unconfirmed report on the vendor's tracker. Set reliability B.

#13 · 2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives · "credibility: 3 / verification: single-source"
  The run added CloudLinux, which looked for itself (exploit file found on shared hosting servers; its own test of the module block against the public exploit) and ENISA's exploitation flag, but left the rating as it was. Set verification multi-source and credibility 2 or 1, and name CloudLinux in the sourcing_note.

#17 · 2026-12-29/claude-desktop-shipped-a-server-unlocked-device-check-module · "verification: single-source / classification: {reliability: C, credibility: 2}"
  The vendor has now confirmed the test, its dates and what it collected on its own page, independently of the analysis. Set verification multi-source and credibility 1.

### Verdict

NEEDS_FIXES (truth: 11, editorial: 9, advisory: 1)

Coverage: 1 F10 (a still-true platform sentence cut from the Claude Desktop entry); whole-run checks belong to shard s1
Claims: 52 in scope, 52 with a verdict row (F17 1, F3 7, F4 2, ok 42)

### Findings summary (machine-readable)

```yaml
- code: F4
  category: hallucinated-fact
  class: uncited
  entry: 2026-12-31/darksword-and-coruna-iphone-exploit-code-planted-on-more
  claim_id: 3566037ae8
  url_or_quote: The delivery differs from the expired tags of the [Deadtag campaign]
  summary: 'The cited primary says the opposite for part of the campaign: ReconX''s table of where the code hides has ''A forgotten tag | The web address in an old script tag ran out, and somebody registered it again | A radio station in the United States''. No cited page states a difference. Fix: delete the sentence, or say that most of ReconX''s finds are code injected into pages and scripts and one is a re-registered expired tag as in Deadtag.'
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-31/darksword-and-coruna-iphone-exploit-code-planted-on-more
  claim_id: e27156a8e4
  url_or_quote: samples also carry a separate attack for iOS 26.6 to 26.6.2
  summary: 'Stated as a working capability. ReconX reports what notes in the malware say and lists ''Whether the path for iOS 26 works outside the attackers'' own tests'' as unknown; Nextgov: ''could not verify that the attack worked'', and iVerify: ''We''ve yet to see a working exploit for iOS 26x deployed along DarkSword in mass attacks''. Fix: ''notes in samples describe a separate, unverified attack for iOS 26.6 to 26.6.2; iVerify says it has seen no working exploit on iOS 26''.'
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-31/darksword-and-coruna-iphone-exploit-code-planted-on-more
  claim_id: bfb30da4df
  url_or_quote: Over 2,000 sites serve or load DarkSword or Coruna iPhone exploits
  summary: 'Headline puts a cumulative find count in the present tense. ReconX: ''had found ... by 30 December''; nine news sites ''were clean on 28 December''; Roll Call''s script was replaced on 30 December; some listed sites had removed the code. Fix: ''DarkSword or Coruna iPhone exploit code found on over 2,000 sites; update iPhones, check scripts''.'
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-12-31/darksword-and-coruna-iphone-exploit-code-planted-on-more
  claim_id: e920c8986e
  url_or_quote: '[WhatsApp, 2026-12-29](https://faq.whatsapp.com/2360246068136496)'
  summary: 'The page prints only ''Updated December 2026'' and carries no publication date (extract: date_guess inferred). The 29 appears to be the time in ReconX''s source list (''29 Dec 2026, 16:00 UTC''); tech-ish on 25 December already quoted the same ''From January'' sentence from this URL (https://tech-ish.com/2026/12/25/iphone-lose-whatsapp-january-2027/). Fix the citation label and sources[].date: do not present 29 December as the page''s date; name the page as read on 31 December.'
- code: F8
  category: needs-more-research
  entry: 2026-12-31/darksword-and-coruna-iphone-exploit-code-planted-on-more
  url_or_quote: '**Detection:** file-integrity monitoring on web script files ... / actions[1] ''for appended code that loads remote scripts'''
  summary: 'Both miss the most common form the cited page reports: in 284 of 419 organisations the code is in the page itself (a one-pixel frame outside the screen), and it also sits in third-party files (ad script in cloud storage, shared website-builder script, re-registered tag). A site owner following them can clear a compromised site. Replace with: ''served pages for hidden off-screen frames, and every script they load, own or third-party, for appended lines''.'
- code: F4
  category: hallucinated-fact
  class: attribution
  entry: 2026-12-31/zabbix-server-and-proxy-psk-and-certificate-checks-skipped
  claim_id: 179f816b30
  url_or_quote: Zabbix's own ticket is the only first-hand account; CERT-Bund relays it.
  summary: 'The ticket is not Zabbix''s account. It is a third-party report filed on Zabbix''s tracker by Adam Korczynski: ''Please attribute Anthropic and Ada Logics ... I have helped validate the found issue, create the report and communicate it to you''. The Jira record shows status Open, priority Trivial, no comments, no fix version: Zabbix has not confirmed it (https://support.zabbix.com/rest/api/2/issue/ZBX-28543). The ''I consider it to be true'' line is the reporter''s. Fix: sources[0] and evidence publisher to the reporter (Ada Logics for Anthropic, on Zabbix''s tracker); sourcing_note ''A researcher''s report on Zabbix''s public tracker, which CERT-Bund relays. Zabbix has not answered or confirmed it.''; say in the body that Zabbix has not confirmed it.'
- code: F17
  category: classification
  entry: 2026-12-31/zabbix-server-and-proxy-psk-and-certificate-checks-skipped
  claim_id: b6538927a8
  url_or_quote: 'classification: {reliability: A, credibility: 2}'
  summary: A is for a vendor's own statement on its product; here the only first-hand account is an outside researcher's unconfirmed report on the vendor's tracker. Set reliability B.
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-31/zabbix-server-and-proxy-psk-and-certificate-checks-skipped
  claim_id: 9295eb950d
  url_or_quote: Zabbix server and proxy skip PSK and certificate checks, so anyone who reaches the trapper port and knows a host name can read its active checks and secret macro values.
  summary: 'The summary drops every condition. The ticket: checks are skipped only when the connection type differs from the last connection; on a server an autoregistration action must be enabled and the real agent must have connected before; TLSListen=required blocks it. Fix: ''When a host''s connection type changes, Zabbix skips its PSK and certificate check. Where the real agent has connected before and, on a server, an autoregistration action is enabled, an unencrypted client that knows the host name can read ...''.'
- code: F3
  category: claim-not-supported
  class: actions
  entry: 2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives
  claim_id: 9eadb6a0a6
  url_or_quote: where that waits, add `install tls /bin/false` and run `modprobe -r bonding tls` (this disables bonded interfaces)
  summary: 'The action drops the cited exclusion and tells a reader to run it on any host that cannot be patched yet. agus.red: ''Hosts that rely on either should update the kernel instead''; CloudLinux (now cited): ''Don''t use this on servers with bonded network interfaces (LACP included) ... takes the network down'', also not where a network driver such as mlx5_core depends on tls. Fix: ''where that waits and the host uses no bonding, no kTLS and no network driver that depends on tls, add ...; otherwise livepatch or patch''.'
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives
  claim_id: 379b234001
  url_or_quote: ENISA now marks Dirty Wrap exploited since 30 December. Patch or livepatch multi-user Linux hosts, or stop the tls module from loading.
  summary: 'The change line is wider than its section (the section says nothing about blocking the tls module), offers that block without its bonding exclusion, and narrows who must act to ''multi-user'' hosts, against the entry''s own Exposure (any host where an account or foothold can run code, container hosts included). Fix: ''ENISA now marks Dirty Wrap exploited since 30 December. Patch or livepatch Linux hosts where users or footholds can run code, and reboot any you suspect was attacked.'''
- code: F8
  category: needs-more-research
  entry: 2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives
  url_or_quote: When The Hacker News first reported, ... Red Hat had listed no fixed packages and Ubuntu had published no page for the CVE
  summary: 'The updated entry never says RHEL is fixable now. Red Hat''s record lists fixed kernels since 21-22 December: RHEL 8 4.18.0-553.201.1.el8_10, RHEL 9 5.14.0-741.38.1.el9_9, RHEL 10 6.12.0-264.29.1.el10_3 (https://access.redhat.com/hydra/rest/securitydata/cve/CVE-2026-145930.json). Ubuntu''s page, updated 27 December, still shows its linux packages vulnerable with work in progress (https://ubuntu.com/security/CVE-2026-145930). This decides patch now versus workaround. Replace the stale ''first reported'' sentence with these two states and add RHEL to cves[].fixed.'
- code: F16
  category: org-triage
  class: exploitation
  entry: 2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives
  url_or_quote: 'priority: notable'
  summary: 'The flaw is now flagged exploited, has a deterministic public exploit, CloudLinux reports the exploit file on shared hosting servers, and it covers every kernel since 4.20 on servers and container hosts this constituency runs. Patch, livepatch or block is a decision within 7 days beyond the regular cycle: set high.'
- code: F17
  category: classification
  entry: 2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives
  url_or_quote: 'credibility: 3 / verification: single-source'
  summary: The run added CloudLinux, which looked for itself (exploit file found on shared hosting servers; its own test of the module block against the public exploit) and ENISA's exploitation flag, but left the rating as it was. Set verification multi-source and credibility 2 or 1, and name CloudLinux in the sourcing_note.
- code: F8
  category: needs-more-research
  entry: 2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives
  url_or_quote: 'record 2026-12-31T04:50:55Z summary: ''ENISA''s vulnerability database has marked the flaw as exploited since 30 December and names no source.'''
  summary: 'The record summary states less than its section: it omits CloudLinux''s report of the public exploit file on shared hosting servers since 17 December, the strongest sign of use in the entry, and the AlmaLinux and CloudLinux fixed kernels. Add both to the summary.'
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-29/claude-desktop-shipped-a-server-unlocked-device-check-module
  claim_id: 45fb070f2d
  url_or_quote: never Team, Enterprise, API or Claude Code, with the collected data being deleted
  summary: 'Anthropic says ''Claude Code in the terminal'', not Claude Code: the test ran in Claude Desktop, which this wording clears too widely. It also says data is deleted ''except in limited circumstances where we''re legally required to keep it'', and counts accounts ''using the app''. Same words stand in the record summary. Fix: ''never Team, Enterprise or API accounts, or Claude Code in the terminal; Anthropic says it is deleting the data, save where law requires keeping it''.'
- code: F4
  category: hallucinated-fact
  class: attribution
  entry: 2026-12-29/claude-desktop-shipped-a-server-unlocked-device-check-module
  url_or_quote: 'sourcing_note: ''One independent analysis; the vendor''s statement is read through IT-Connect.'''
  summary: 'No longer true: this run added Anthropic''s own help article as a source and cites it in the body. Fix: ''One independent analysis; Anthropic''s help article confirms the test, its dates, the accounts and the fixed versions.'''
- code: F17
  category: classification
  entry: 2026-12-29/claude-desktop-shipped-a-server-unlocked-device-check-module
  url_or_quote: 'verification: single-source / classification: {reliability: C, credibility: 2}'
  summary: The vendor has now confirmed the test, its dates and what it collected on its own page, independently of the analysis. Set verification multi-source and credibility 1.
- code: F3
  category: claim-not-supported
  class: version
  entry: 2026-12-29/claude-desktop-shipped-a-server-unlocked-device-check-module
  url_or_quote: 'title and headline: ''removed in 20.3155.2'''
  summary: '20.3155.2 is the fixed version of the stable channel only; the newly cited page says the latest channel needs 20.9373.0 or higher, so a latest-channel build between the two reads as fixed. Fix: ''removed in 20.3155.2 (stable); latest channel needs 20.9373.0'', or drop the version from both.'
- code: F8
  category: needs-more-research
  entry: 2026-12-29/claude-desktop-shipped-a-server-unlocked-device-check-module
  url_or_quote: '**Exposure:** personal Free, Pro, Max or Ultra accounts ... between December 15 and 27'
  summary: 'The same Anthropic page says ''Our iOS and Android apps also included code related to a similar test'', now turned off, with app updates still to come. This changes who is exposed (staff phones): ''Fixed versions are out for every release channel'' reads as everything fixed while the mobile updates are pending. Add one clause to Exposure.'
- code: F10
  category: missed-angle
  entry: 2026-12-29/claude-desktop-shipped-a-server-unlocked-device-check-module
  url_or_quote: 'cut: ''Windows, macOS and Linux builds since at least 15 December 2026.'''
  summary: 'The run cut a sentence that is still true and that nothing newer replaces (the IT-Connect evidence quote for it is still in the frontmatter); the body no longer names macOS at all. Restore the platforms in Exposure. Search query: ''Claude Desktop umber-finch Windows macOS Linux''.'
- code: F11
  category: editorial-advisory
  entry: 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code
  url_or_quote: 'tags: [vulnerabilities, rce, pre-auth, data-breach, patch-available]'
  summary: cves[] now records status exploited and cisa-kev; the tags carry neither actively-exploited nor cisa-kev. Add both.
```

## Retro

Cost most: Zabbix reporter and status sit outside the extract, and CERT-Bund noPatch is missing from the bsi-csaf extract.
Change: print Jira Reporter/Status and the BSI noPatch flag in those two fetch recipes.
