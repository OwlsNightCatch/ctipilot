**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-27T16:08:40Z · ended_at=2026-12-27T16:22:31Z · duration_seconds=831

## Verification report: 2026-12-27T1406Z-audit (iter1.s7, role first)

### F3 Citation does not support the claim

#1 · 2026-12-27/hcl-domino-server-intrusion-a-java-remote-shell-run · claim 320a00b10c · "title: "a signed driver altered to pass hash blocklists""
  Unit 42 says the altered driver keeps its Authentihash and changes its SHA-256, "bypassing SHA-256 blocklists", and advises "Block by Authentihash, not only SHA-256". An Authentihash is a hash too, so "pass hash blocklists" is wider than the page. Write "SHA-256 blocklists" (headline and body already do not overstate it).
  class: scope

#3 · 2026-12-27/hcl-domino-server-intrusion-a-java-remote-shell-run · claim 4a4c42eb88 · ""a Java process that runs a new archive from a product's own JVM folder, or that starts `cmd.exe`""
  Unit 42 words the sign as "spawning an interactive cmd.exe". Without "interactive" any Java service that calls cmd.exe matches. Add the word back.
  class: scope

#5 · 2026-07-08/cve-2026-55255-langflow-idor-kev-chained-with-rce · claim b0313d3444 · ""Its CVSS score is 9.9, not 8.4 (Sysdig)""
  The cited Sysdig page gives 9.9 and never mentions 8.4. The dispute is live: GitHub Advisory Database https://github.com/advisories/GHSA-qrpv-q767-xqq2 (updated 2026-12-16) reads "Severity: High" with vector AV:N/AC:H/PR:L/UI:N/S:C/C:H/I:H/A:L (8.4), as does the CVE record, while the maintainer advisory and Sysdig give 9.9. The fire set cves[].cvss to 9.9 and dropped the earlier disclosure of the two scores. Write "the maintainer and Sysdig score it 9.9, the CVE record and GitHub's reviewed advisory 8.4", and cite both.
  class: cvss

#7 · 2026-07-09/cve-2026-53359-januscape-kvm-x86-guest-to-host-vm-escape · claim fd9933a0b9 · ""CCB's remark that \"Distributions like RHEL can allow an unprivileged user to gain root privileges\" concerns the host, where a world-writable `/dev/kvm` turns Januscape into a local root exploit (CCB)""
  The cited CCB page has only the RHEL sentence: no /dev/kvm and no host-local path. V4bel carries it ("On distributions such as RHEL, `/dev/kvm` is world-writable (`0666`), so an unprivileged user can also use this vulnerability as a reliable LPE to gain root"). Cite https://github.com/V4bel/Januscape for the /dev/kvm reading.

#8 · 2026-07-09/cve-2026-53359-januscape-kvm-x86-guest-to-host-vm-escape · claim d3b2c57c77 · ""on rented cloud instances guest root is simply what the tenant has""
  The citation that covers it (CCB) says only "Public cloud instances can pose a higher risk since they are publicly accessible and utilize KVM". V4bel says "you usually have root on your own VM". The hedge is dropped and the page that carries the point is not the one cited. Write "a tenant usually has root in its own VM" and cite V4bel.
  class: modality

#9 · 2026-07-09/cve-2026-53359-januscape-kvm-x86-guest-to-host-vm-escape · claim 980939c42e · ""Shared Linux hosts with KVM loaded need the kernel fix even when they run no guests.""
  (low confidence) The host-local path V4bel describes needs a world-writable /dev/kvm ("On distributions such as RHEL, `/dev/kvm` is world-writable"). The sentence drops that condition. The sentence before it names it, so a reader may carry it over. "Shared hosts where /dev/kvm is world-writable" removes the doubt.
  class: scope

#12 · 2026-08-11/gunra-raas-fortios-mfa-backdoor-linux-prng-recoverable · claim 0cc2f77170 · "summary: "Initial access is primarily exploitation of the FortiOS and FortiProxy authentication-bypass flaws CVE-2024-55591 and CVE-2025-24472.""
  (low confidence) The advisory puts "primarily" on the class: "primarily through the exploitation of known vulnerabilities in internet-facing devices [T1190], including firewall and VPN appliances. The FBI observed exploits based on the following" CVEs, which are these two. Safer: "primarily exploitation of known vulnerabilities in internet-facing firewall and VPN appliances; the FBI observed CVE-2024-55591 and CVE-2025-24472".
  class: exploitation

#13 · 2026-08-11/gunra-raas-fortios-mfa-backdoor-linux-prng-recoverable · claim 4af308a00b · ""Exploited FortiOS and FortiProxy flaws are Gunra's primary way in, not the only one""
  (low confidence) Same shift as in the summary, in the section and the record summary: the quoted advisory words ("known vulnerabilities in internet-facing devices") do not name FortiOS as the primary way in. Name the class and then the two CVEs as the ones the FBI observed.
  class: exploitation

#22 · 2026-09-23/cve-2026-94127-f5-big-ip-apm-oauth-heap-overflow-rce · claim 43cdaf4f02 · "immediate_action: "Inventory every internet-facing APM system with an access policy that acts as an OAuth Authorization Server and apply the engineering hotfix now""
  The fire added "internet-facing" to the inventory-and-hotfix step. CERT-EU limits the flaw only by configuration ("if configured with an access policy and an OAuth profile on a virtual server") and no cited page limits patching to internet-facing systems. It also contradicts actions[0] ("internet-facing systems first") and the first sentence ("every BIG-IP APM"). Write "every APM system ..., internet-facing first".
  class: scope

### F4 Unsupported / hallucinated facts

#2 · 2026-12-27/hcl-domino-server-intrusion-a-java-remote-shell-run · claim be0d968eb3 · "event_date: "2026-12-21""
  2026-12-21 is the date Unit 42 published its note. The same page heads the intrusion "Intrusion timeline (UTC, 2026-12-05)" and the entry body opens "On 5 December 2026". Set event_date to 2026-12-05.
  class: date

#15 · 2026-08-22/cve-2026-19586-tp-link-omada-openvpn-preauth-injection · claim 6a2e965564 · "sourcing_note: "TP-Link's advisory is the one assessment of these flaws, and BSI CERT-Bund relays it. Neither states whether the OpenVPN Server feature is enabled by default on these gateways.""
  False. The finder, Matt Graham, published an independent analysis on 2026-08-21, https://mattg.systems/posts/cve-2026-19586/ , which the CVE record lists as a third-party advisory. It states: "It is off by default but commonly turned on". Cite it, restate the default state (also in the summary "no source states whether it is on by default" and the body), set verification to multi-source and revisit the credibility number.
  class: attribution

#16 · 2026-08-22/cve-2026-19586-tp-link-omada-openvpn-preauth-injection · claim 758defe368 · "section 2026-12-27T14:57:31Z: "The assessment rests on one source, TP-Link's own advisory, which BSI CERT-Bund relays without adding to it""
  False for the same reason: the finder write-up (2026-08-21) analyses checkpsw.sh and reproduces the flaw on an ER7212PC V2. The whole improvement record and its verification change to single-source should be replaced by one that adds the finder as a second primary.
  class: attribution

#17 · 2026-08-22/cve-2026-19586-tp-link-omada-openvpn-preauth-injection · claim 5d2c7a2ca1 · ""No source reported exploitation, scanning activity (as of 2026-08-22) or a public proof-of-concept for any of the three""
  False on the proof-of-concept part for CVE-2026-19586: the finder write-up of 2026-08-21 gives the payload and links https://github.com/mattgsys/CVE-2026-19586 ("Proof of Concept (PoC) for the TP-Link Omada SSL VPN Unauthenticated RCE (CVE-2026-19586)"). The same statement stands in the summary ("No exploitation, scanning or public proof-of-concept is reported by any source") and cves[].status lacks poc-public. Keep the no-exploitation part with its date, state the public PoC, and reconsider priority.
  class: exploitation

#18 · 2026-08-22/cve-2026-19586-tp-link-omada-openvpn-preauth-injection · claim c517365ba5 · ""The CVE record lists the affected builds per hardware revision as the vendor's table does, so an inventory can be matched against either.""
  The CVE record's row for ER706W-4G v1 has the product name "v1" only ("TP-Link Systems Inc. v1: 0 < 1.2.6 Build 20260723 Rel.41321"), the model name is missing. That is the very unit actions[0] warns about, so an inventory matched against the record misses it. Drop the sentence, or say the record omits the model name on that row. It is also uncited.
  class: version

#20 · 2026-08-28/isolated-vm-toctou-type-confusion-sandbox-escape · claim ac5e2981c2 · ""The flaw needs code that already runs inside the sandbox, and Endor Labs' full escape takes several stages rather than one call""
  Both cited pages say the opposite for one path. Endor Labs: "Host code that forwards a caller-influenced array as `transferList` is affected directly, without any guest at all." Maintainer: "Host code that passes a caller-influenced array as `transferList` is affected directly, without any guest." A reader who has no untrusted guest code would wrongly close the ticket. Restate the exposure with both paths, in the section, the record summary and the summary of the correction.
  class: scope

#21 · 2026-08-28/isolated-vm-toctou-type-confusion-sandbox-escape · claim a26ab4ca3a · ""The attacker must already be able to run code inside the sandbox, which is exactly what these platforms let users or models do.""
  Same false precondition, added to the body by this fire. The GHSA advisory: "Host code that passes a caller-influenced array as `transferList` is affected directly, without any guest." Add that second path, or drop the sentence.
  class: scope

#23 · 2026-09-23/cve-2026-94127-f5-big-ip-apm-oauth-heap-overflow-rce · claim 51117aeec7 · ""An inventory by OAuth profile alone also lists systems that only consume tokens, so check the authorization servers first.""
  Uncited, and none of the cited pages (NCSC-NL, CERT-EU, SecurityOnline, Field Effect, watchTowr) says that token-consuming systems carry an OAuth profile. F5's own command reference (https://clouddocs.f5.com/cli/tmsh-reference/v14/modules/apm/apm_profile_oauth.html) shows "apm profile oauth" holding authorization-server settings (client-apps, access-token-lifetime, auth-url), which suggests the premise is wrong. Cut the sentence.
  class: uncited

### F8 Needs more research

#4 · 2026-12-27/hcl-domino-server-intrusion-a-java-remote-shell-run · "Detection bullet 2: "a Java process that runs a new archive from a product's own JVM folder, or that starts `cmd.exe`""
  The same Unit 42 line gives the sharper process-and-file sign: "javaw.exe or java.exe dropping winpty-agent.exe into a temp pty4j-win-x86-64-* directory or spawning an interactive cmd.exe". It can replace the second half of bullet 2 and changes what a hunter queries (both are legitimate binaries, so it is path and parent behaviour, not an indicator).

#19 · 2026-08-22/cve-2026-19586-tp-link-omada-openvpn-preauth-injection · ""Detection here is thin by nature: the vulnerable code runs inside the gateway's own OpenVPN service""
  The finder shows a runnable sign: checkpsw.sh logs "User does not exist: username=..." for unknown users and the injection travels in the username (a double quote closes the awk string, then awk code). Looking for such lines with a quote or awk syntax in the username can replace the thin-by-nature sentence and the generic abnormal-termination wording. The same page gives the default state (off) that narrows exposure.

### F11 Editorial / less-is-more flags

#6 · 2026-07-08/cve-2026-55255-langflow-idor-kev-chained-with-rce · "updates[] summary: "The operator ran the two flaws as separate plays against one host and did not chain them.""
  The record declares cves, title, headline and techniques changes, but its summary states only the no-chaining point and leaves out the CVSS change the section makes. Add the score sentence to the summary.

#11 · 2026-07-09/cve-2026-53359-januscape-kvm-x86-guest-to-host-vm-escape · ""a root user in just any KVM guest cannot use it, as first published""
  In the section and the record summary "as first published" reads as if the first publication said the guest user cannot use it, the opposite of what is meant. Say "not any KVM guest as this entry first implied" in neutral form, for example "only a guest that has nested virtualization can use it". "The RHEL remark" has no antecedent in the new section, and the record summary leaves out the RHEL local-root point the section adds.

#14 · 2026-08-11/gunra-raas-fortios-mfa-backdoor-linux-prng-recoverable · "updates[] 2026-12-27T15:05:03Z summary"
  The section also changes the detection statement ("File-integrity monitoring is one way to see the OTP backdoor. The same one-time-password value used across sessions or users is another."), replacing the earlier claim that it was the only control. The record summary does not mention it (check 10d).

#24 · 2026-09-23/cve-2026-94127-f5-big-ip-apm-oauth-heap-overflow-rce · ""F5's first wording was wider: \"...remote code execution (RCE)\" (...): the OAuth-profile request-handling logic writes attacker-influenced data into a heap alloc...""
  The colon chain hangs the root-cause explanation on the sentence about F5's earlier wording. Start a new sentence with its own attribution.

#25 · 2026-12-10/cve-2026-145717-f5-big-ip-apm-unauthenticated-code-execution · ""ENISA has changed its EUVD record: it now reads \"Exploited since Dec 5, 2026\"""
  The record's own stamp still reads "updated Dec 16, 2026", the same stamp it carried when it showed 2024, so the reader cannot see when it changed. Name the day it was read: "as read on 27 December 2026".

### F18 Action-item discipline

#10 · 2026-07-09/cve-2026-53359-januscape-kvm-x86-guest-to-host-vm-escape · claim 77ecfd2385 · "actions[0]: "On multi-tenant KVM estates, treat any unexplained host kernel panic/reboot that co-occurs with a single tenant's VM activity as a possible exploitation signal and preserve the host for forensics.""
  (pre-existing) An open-ended telemetry hunt that repeats the Triage text of the same entry, for a flaw with no reported exploitation (check 17b). Drop it from actions[] if the entry is edited again.
  class: actions

### Verdict

NEEDS_FIXES (truth: 14, editorial: 2, advisory: 9)

Coverage: no missed angle found (whole-run checks belong to shard s1)
Claims: 106 in scope, 106 with a verdict row (F18 1, F3 9, F4 8, ok 88)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-27/hcl-domino-server-intrusion-a-java-remote-shell-run
  claim_id: 320a00b10c
  url_or_quote: 'title: "a signed driver altered to pass hash blocklists"'
  summary: Unit 42 says the altered driver keeps its Authentihash and changes its SHA-256, "bypassing SHA-256 blocklists", and advises "Block by Authentihash, not only SHA-256". An Authentihash is a hash too, so "pass hash blocklists" is wider than the page. Write "SHA-256 blocklists" (headline and body already do not overstate it).
- code: F4
  category: hallucinated-fact
  class: date
  entry: 2026-12-27/hcl-domino-server-intrusion-a-java-remote-shell-run
  claim_id: be0d968eb3
  url_or_quote: 'event_date: "2026-12-21"'
  summary: 2026-12-21 is the date Unit 42 published its note. The same page heads the intrusion "Intrusion timeline (UTC, 2026-12-05)" and the entry body opens "On 5 December 2026". Set event_date to 2026-12-05.
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-27/hcl-domino-server-intrusion-a-java-remote-shell-run
  claim_id: 4a4c42eb88
  url_or_quote: '"a Java process that runs a new archive from a product''s own JVM folder, or that starts `cmd.exe`"'
  summary: Unit 42 words the sign as "spawning an interactive cmd.exe". Without "interactive" any Java service that calls cmd.exe matches. Add the word back.
- code: F8
  category: needs-more-research
  entry: 2026-12-27/hcl-domino-server-intrusion-a-java-remote-shell-run
  url_or_quote: 'Detection bullet 2: "a Java process that runs a new archive from a product''s own JVM folder, or that starts `cmd.exe`"'
  summary: 'The same Unit 42 line gives the sharper process-and-file sign: "javaw.exe or java.exe dropping winpty-agent.exe into a temp pty4j-win-x86-64-* directory or spawning an interactive cmd.exe". It can replace the second half of bullet 2 and changes what a hunter queries (both are legitimate binaries, so it is path and parent behaviour, not an indicator).'
- code: F3
  category: claim-not-supported
  class: cvss
  entry: 2026-07-08/cve-2026-55255-langflow-idor-kev-chained-with-rce
  claim_id: b0313d3444
  url_or_quote: '"Its CVSS score is 9.9, not 8.4 (Sysdig)"'
  summary: 'The cited Sysdig page gives 9.9 and never mentions 8.4. The dispute is live: GitHub Advisory Database https://github.com/advisories/GHSA-qrpv-q767-xqq2 (updated 2026-12-16) reads "Severity: High" with vector AV:N/AC:H/PR:L/UI:N/S:C/C:H/I:H/A:L (8.4), as does the CVE record, while the maintainer advisory and Sysdig give 9.9. The fire set cves[].cvss to 9.9 and dropped the earlier disclosure of the two scores. Write "the maintainer and Sysdig score it 9.9, the CVE record and GitHub''s reviewed advisory 8.4", and cite both.'
- code: F11
  category: editorial-advisory
  entry: 2026-07-08/cve-2026-55255-langflow-idor-kev-chained-with-rce
  url_or_quote: 'updates[] summary: "The operator ran the two flaws as separate plays against one host and did not chain them."'
  summary: The record declares cves, title, headline and techniques changes, but its summary states only the no-chaining point and leaves out the CVSS change the section makes. Add the score sentence to the summary.
- code: F3
  category: claim-not-supported
  entry: 2026-07-09/cve-2026-53359-januscape-kvm-x86-guest-to-host-vm-escape
  claim_id: fd9933a0b9
  url_or_quote: '"CCB''s remark that \"Distributions like RHEL can allow an unprivileged user to gain root privileges\" concerns the host, where a world-writable `/dev/kvm` turns Januscape into a local root exploit (CCB)"'
  summary: 'The cited CCB page has only the RHEL sentence: no /dev/kvm and no host-local path. V4bel carries it ("On distributions such as RHEL, `/dev/kvm` is world-writable (`0666`), so an unprivileged user can also use this vulnerability as a reliable LPE to gain root"). Cite https://github.com/V4bel/Januscape for the /dev/kvm reading.'
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-07-09/cve-2026-53359-januscape-kvm-x86-guest-to-host-vm-escape
  claim_id: d3b2c57c77
  url_or_quote: '"on rented cloud instances guest root is simply what the tenant has"'
  summary: The citation that covers it (CCB) says only "Public cloud instances can pose a higher risk since they are publicly accessible and utilize KVM". V4bel says "you usually have root on your own VM". The hedge is dropped and the page that carries the point is not the one cited. Write "a tenant usually has root in its own VM" and cite V4bel.
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-07-09/cve-2026-53359-januscape-kvm-x86-guest-to-host-vm-escape
  claim_id: 980939c42e
  url_or_quote: '"Shared Linux hosts with KVM loaded need the kernel fix even when they run no guests."'
  summary: (low confidence) The host-local path V4bel describes needs a world-writable /dev/kvm ("On distributions such as RHEL, `/dev/kvm` is world-writable"). The sentence drops that condition. The sentence before it names it, so a reader may carry it over. "Shared hosts where /dev/kvm is world-writable" removes the doubt.
- code: F18
  category: action-item-discipline
  class: actions
  entry: 2026-07-09/cve-2026-53359-januscape-kvm-x86-guest-to-host-vm-escape
  claim_id: 77ecfd2385
  url_or_quote: 'actions[0]: "On multi-tenant KVM estates, treat any unexplained host kernel panic/reboot that co-occurs with a single tenant''s VM activity as a possible exploitation signal and preserve the host for forensics."'
  summary: (pre-existing) An open-ended telemetry hunt that repeats the Triage text of the same entry, for a flaw with no reported exploitation (check 17b). Drop it from actions[] if the entry is edited again.
- code: F11
  category: editorial-advisory
  entry: 2026-07-09/cve-2026-53359-januscape-kvm-x86-guest-to-host-vm-escape
  url_or_quote: '"a root user in just any KVM guest cannot use it, as first published"'
  summary: In the section and the record summary "as first published" reads as if the first publication said the guest user cannot use it, the opposite of what is meant. Say "not any KVM guest as this entry first implied" in neutral form, for example "only a guest that has nested virtualization can use it". "The RHEL remark" has no antecedent in the new section, and the record summary leaves out the RHEL local-root point the section adds.
- code: F3
  category: claim-not-supported
  class: exploitation
  entry: 2026-08-11/gunra-raas-fortios-mfa-backdoor-linux-prng-recoverable
  claim_id: 0cc2f77170
  url_or_quote: 'summary: "Initial access is primarily exploitation of the FortiOS and FortiProxy authentication-bypass flaws CVE-2024-55591 and CVE-2025-24472."'
  summary: '(low confidence) The advisory puts "primarily" on the class: "primarily through the exploitation of known vulnerabilities in internet-facing devices [T1190], including firewall and VPN appliances. The FBI observed exploits based on the following" CVEs, which are these two. Safer: "primarily exploitation of known vulnerabilities in internet-facing firewall and VPN appliances; the FBI observed CVE-2024-55591 and CVE-2025-24472".'
- code: F3
  category: claim-not-supported
  class: exploitation
  entry: 2026-08-11/gunra-raas-fortios-mfa-backdoor-linux-prng-recoverable
  claim_id: 4af308a00b
  url_or_quote: '"Exploited FortiOS and FortiProxy flaws are Gunra''s primary way in, not the only one"'
  summary: '(low confidence) Same shift as in the summary, in the section and the record summary: the quoted advisory words ("known vulnerabilities in internet-facing devices") do not name FortiOS as the primary way in. Name the class and then the two CVEs as the ones the FBI observed.'
- code: F11
  category: editorial-advisory
  entry: 2026-08-11/gunra-raas-fortios-mfa-backdoor-linux-prng-recoverable
  url_or_quote: updates[] 2026-12-27T15:05:03Z summary
  summary: The section also changes the detection statement ("File-integrity monitoring is one way to see the OTP backdoor. The same one-time-password value used across sessions or users is another."), replacing the earlier claim that it was the only control. The record summary does not mention it (check 10d).
- code: F4
  category: hallucinated-fact
  class: attribution
  entry: 2026-08-22/cve-2026-19586-tp-link-omada-openvpn-preauth-injection
  claim_id: 6a2e965564
  url_or_quote: 'sourcing_note: "TP-Link''s advisory is the one assessment of these flaws, and BSI CERT-Bund relays it. Neither states whether the OpenVPN Server feature is enabled by default on these gateways."'
  summary: 'False. The finder, Matt Graham, published an independent analysis on 2026-08-21, https://mattg.systems/posts/cve-2026-19586/ , which the CVE record lists as a third-party advisory. It states: "It is off by default but commonly turned on". Cite it, restate the default state (also in the summary "no source states whether it is on by default" and the body), set verification to multi-source and revisit the credibility number.'
- code: F4
  category: hallucinated-fact
  class: attribution
  entry: 2026-08-22/cve-2026-19586-tp-link-omada-openvpn-preauth-injection
  claim_id: 758defe368
  url_or_quote: 'section 2026-12-27T14:57:31Z: "The assessment rests on one source, TP-Link''s own advisory, which BSI CERT-Bund relays without adding to it"'
  summary: 'False for the same reason: the finder write-up (2026-08-21) analyses checkpsw.sh and reproduces the flaw on an ER7212PC V2. The whole improvement record and its verification change to single-source should be replaced by one that adds the finder as a second primary.'
- code: F4
  category: hallucinated-fact
  class: exploitation
  entry: 2026-08-22/cve-2026-19586-tp-link-omada-openvpn-preauth-injection
  claim_id: 5d2c7a2ca1
  url_or_quote: '"No source reported exploitation, scanning activity (as of 2026-08-22) or a public proof-of-concept for any of the three"'
  summary: 'False on the proof-of-concept part for CVE-2026-19586: the finder write-up of 2026-08-21 gives the payload and links https://github.com/mattgsys/CVE-2026-19586 ("Proof of Concept (PoC) for the TP-Link Omada SSL VPN Unauthenticated RCE (CVE-2026-19586)"). The same statement stands in the summary ("No exploitation, scanning or public proof-of-concept is reported by any source") and cves[].status lacks poc-public. Keep the no-exploitation part with its date, state the public PoC, and reconsider priority.'
- code: F4
  category: hallucinated-fact
  class: version
  entry: 2026-08-22/cve-2026-19586-tp-link-omada-openvpn-preauth-injection
  claim_id: c517365ba5
  url_or_quote: '"The CVE record lists the affected builds per hardware revision as the vendor''s table does, so an inventory can be matched against either."'
  summary: 'The CVE record''s row for ER706W-4G v1 has the product name "v1" only ("TP-Link Systems Inc. v1: 0 < 1.2.6 Build 20260723 Rel.41321"), the model name is missing. That is the very unit actions[0] warns about, so an inventory matched against the record misses it. Drop the sentence, or say the record omits the model name on that row. It is also uncited.'
- code: F8
  category: needs-more-research
  entry: 2026-08-22/cve-2026-19586-tp-link-omada-openvpn-preauth-injection
  url_or_quote: '"Detection here is thin by nature: the vulnerable code runs inside the gateway''s own OpenVPN service"'
  summary: 'The finder shows a runnable sign: checkpsw.sh logs "User does not exist: username=..." for unknown users and the injection travels in the username (a double quote closes the awk string, then awk code). Looking for such lines with a quote or awk syntax in the username can replace the thin-by-nature sentence and the generic abnormal-termination wording. The same page gives the default state (off) that narrows exposure.'
- code: F4
  category: hallucinated-fact
  class: scope
  entry: 2026-08-28/isolated-vm-toctou-type-confusion-sandbox-escape
  claim_id: ac5e2981c2
  url_or_quote: '"The flaw needs code that already runs inside the sandbox, and Endor Labs'' full escape takes several stages rather than one call"'
  summary: 'Both cited pages say the opposite for one path. Endor Labs: "Host code that forwards a caller-influenced array as `transferList` is affected directly, without any guest at all." Maintainer: "Host code that passes a caller-influenced array as `transferList` is affected directly, without any guest." A reader who has no untrusted guest code would wrongly close the ticket. Restate the exposure with both paths, in the section, the record summary and the summary of the correction.'
- code: F4
  category: hallucinated-fact
  class: scope
  entry: 2026-08-28/isolated-vm-toctou-type-confusion-sandbox-escape
  claim_id: a26ab4ca3a
  url_or_quote: '"The attacker must already be able to run code inside the sandbox, which is exactly what these platforms let users or models do."'
  summary: 'Same false precondition, added to the body by this fire. The GHSA advisory: "Host code that passes a caller-influenced array as `transferList` is affected directly, without any guest." Add that second path, or drop the sentence.'
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-09-23/cve-2026-94127-f5-big-ip-apm-oauth-heap-overflow-rce
  claim_id: 43cdaf4f02
  url_or_quote: 'immediate_action: "Inventory every internet-facing APM system with an access policy that acts as an OAuth Authorization Server and apply the engineering hotfix now"'
  summary: The fire added "internet-facing" to the inventory-and-hotfix step. CERT-EU limits the flaw only by configuration ("if configured with an access policy and an OAuth profile on a virtual server") and no cited page limits patching to internet-facing systems. It also contradicts actions[0] ("internet-facing systems first") and the first sentence ("every BIG-IP APM"). Write "every APM system ..., internet-facing first".
- code: F4
  category: hallucinated-fact
  class: uncited
  entry: 2026-09-23/cve-2026-94127-f5-big-ip-apm-oauth-heap-overflow-rce
  claim_id: 51117aeec7
  url_or_quote: '"An inventory by OAuth profile alone also lists systems that only consume tokens, so check the authorization servers first."'
  summary: Uncited, and none of the cited pages (NCSC-NL, CERT-EU, SecurityOnline, Field Effect, watchTowr) says that token-consuming systems carry an OAuth profile. F5's own command reference (https://clouddocs.f5.com/cli/tmsh-reference/v14/modules/apm/apm_profile_oauth.html) shows "apm profile oauth" holding authorization-server settings (client-apps, access-token-lifetime, auth-url), which suggests the premise is wrong. Cut the sentence.
- code: F11
  category: editorial-advisory
  entry: 2026-09-23/cve-2026-94127-f5-big-ip-apm-oauth-heap-overflow-rce
  url_or_quote: '"F5''s first wording was wider: \"...remote code execution (RCE)\" (...): the OAuth-profile request-handling logic writes attacker-influenced data into a heap alloc..."'
  summary: The colon chain hangs the root-cause explanation on the sentence about F5's earlier wording. Start a new sentence with its own attribution.
- code: F11
  category: editorial-advisory
  entry: 2026-12-10/cve-2026-145717-f5-big-ip-apm-unauthenticated-code-execution
  url_or_quote: '"ENISA has changed its EUVD record: it now reads \"Exploited since Dec 5, 2026\""'
  summary: 'The record''s own stamp still reads "updated Dec 16, 2026", the same stamp it carried when it showed 2024, so the reader cannot see when it changed. Name the day it was read: "as read on 27 December 2026".'
```

## Retro

Refuting absence claims (no source states a default, no public PoC) needed pages outside the entry: the CVE record listed the finder write-up. A scope block that prints the CVE record references next to absence claims would save those searches.
The rest of the cost was settling which words of an updated section the fire had changed; a word diff per claim row would avoid rereading whole sections.
