**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-31T07:50:48Z · ended_at=2026-12-31T08:07:33Z · duration_seconds=1005

## Verification report: 2026-12-27T1406Z-audit (iter2.s4, role post-fix)

### Deltas

- #14 (CWP) fixed. #15 applied (CCB citation added, CVSS 4.0 dropped) but the cited sentence now carries POST and user module that CCB lacks (new F3).
- #16, #17, #18 (CWP) fixed.
- #19 (iCagenda) fixed.
- #26, #27, #28, #29 (leaderboardcoup) fixed (port 406/408 added); #30 change line added but it names no port (F8); #31 declined pre-existing; #32 fixed (T1071.001 added).
- #42, #43 (AI infra) fixed.
- #44 (DGFiP) fixed (wording-slip sentence cut); #45 declined pre-existing (restated as F14 advisory).
- #56, #57 (nginx) fixed; #58 fixed in the section (the CVE record is named there, not in sourcing_note); #59 fixed; #70 fixed.
- #62, #63 (Xen) fixed; #64 fixed in the section, record summary still drops 'set through XenStore' (F3).
- #101 (FSB) fixed in sourcing_note but the correction section still says 'the FSB cluster' (F3); #102, #103, #104, #105 fixed.
- #122 (Arista) fixed (CSAF cited, CA rotation named), leaving an unrunnable 'look for requests' clause (F8); #123, #140 fixed; #149 not fixed (F11).
- #162, #163, #164 (Gunra) fixed; summary still narrows 'devices' to 'firewall and VPN appliances' (F11).
- #165, #166, #167, #168 (TP-Link) fixed; #169 applied but 'An attempt leaves a line' overstates the write-up (new F3).

### F3 Citation does not support the claim

#1 · 2026-07-13/fsb-centre-16-static-tundra-router-hijacking-advisory · claim d1f2b24167 · "while CERT Polska found a high overlap with the FSB cluster (https://cert.pl/en/posts/2026/01/incident-report-energy-sector-2025/)"
  CERT Polska's report gives a high overlap with Static Tundra (Cisco), Berserk Bear (CrowdStrike), Ghost Blizzard (Microsoft) and Dragonfly (Symantec) and names no FSB; the first-pass fix reached sourcing_note but not this section sentence. Write 'with the Static Tundra/Berserk Bear cluster'.
  class: attribution

#2 · 2026-07-03/cve-2026-57517-control-web-panel-pre-auth-sqli-to-rce · claim a18f8b356d · "The vulnerable input is the `userRes` POST parameter in the CWP user module (cited to https://ccb.belgium.be/advisories/warning-cve-2026-57517-cvss-98-blind-sql-injection-control-web-panel-lets)"
  CCB says only 'userRes parameter': no POST, no 'user module'. 'POST' is in Karma KIS-2026-12 ('userRes POST parameter to https://[CWP_Host]:2083/[CWP_Username]/'), and 'user module' is on neither page. Cite Karma on this sentence and drop 'CWP user module' (say user panel on port 2083).
  class: exploitation

#3 · 2026-12-02/xen-orchestra-appliance-unauthenticated-api-updater · claim 7440628dbf · "The SSH password stands in clear text in XenStore and its access log, so change it."
  The record summary drops the condition that only a password set through XenStore is exposed: GHSA-2rm4 describes 'a documented mechanism to set or recover the password ... by writing it to the XenStore entry'. The section was fixed, the summary was not. Add 'a password set through XenStore'.
  class: scope

#4 · 2026-08-22/cve-2026-19586-tp-link-omada-openvpn-preauth-injection · "An attempt leaves a line "User does not exist" with a quote or script code in the username in the gateway's VPN log (https://mattg.systems/posts/cve-2026-19586/); record summary: "it leaves a trace in the gateway's VPN log""
  The write-up's script writes that line only when the password lookup returns nothing and auth_type is neither radius nor ldap (line 91), and the lookup captures the awk output, so a payload that prints, like the write-up's own system("id") example, or a RADIUS/LDAP gateway leaves none. Say the line can appear and that its absence rules nothing out, in the section and the record summary.
  class: modality

#8 · 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills · claim 32afe2aa1a · "long-lived, unencrypted WebSocket connections to TCP port 406 or 408"
  (low confidence) JFrog never says long-lived; its hunting rule is 'any outbound connection to TCP 406 or 408'. Drop 'long-lived'.
  class: scope

#9 · 2026-08-31/ai-infrastructure-litellm-ragflow-kestra-intrusions · claim b9c7903a5a · "not as isolated applications"
  (pre-existing) Microsoft writes 'not only as isolated applications'; the entry drops 'only'.
  class: scope

### F5 Claims missing inline citation

#5 · 2026-07-03/cve-2026-57517-control-web-panel-pre-auth-sqli-to-rce · claim d725b461e5 · "Defender takeaway: the login URL carries the account name, so do not count on usernames staying secret"
  New text with no citation and stated nowhere else in the entry; Karma shows the request URL https://[CWP_Host]:2083/[CWP_Username]/ but does not call it a login URL. Cite Karma and word it as the affected request URL, or cut.
  class: uncited

### F8 Needs more research

#6 · 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills · claim b8fbf4bdbd · "look for new Defender exclusions and outbound WebSocket traffic"
  The change line names no runnable sign (outbound WebSocket traffic is ubiquitous) while the section and Detection line give TCP port 406 (408 for one variant), and 'a skill' means a skill from that one repository. Write '... WebSocket traffic to TCP port 406'.
  class: actions

#7 · 2026-07-28/cve-2026-16812-arista-velocloud-orchestrator-exploited · "Its CSAF file places the flaw in an endpoint for CA rotation that needs no login, so look for requests to it in the web logs."
  A detection that cannot be run: the CSAF says only 'unauthN'ed endpoint for CA rotation' and the advisory gives no path, so there is nothing to search for. Cut 'so look for requests to it in the web logs' or say no path is published.
  class: fix

### F11 Editorial / less-is-more flags

#12 · 2026-07-03/cve-2026-57517-control-web-panel-pre-auth-sqli-to-rce · claim e3c70c1e59 · "logs that record request bodies, such as a web application firewall or the database query log, ... in the userRes POST parameter"
  A database query log records SQL statements, not request bodies or parameter names; split it into WAF/body logs for userRes and query logs for the injected SQL.

#13 · 2026-07-03/cve-2026-57517-control-web-panel-pre-auth-sqli-to-rce · "Exploitation has a condition the first version left out: the attacker must know or correctly guess the username of a valid non-root account on the instance."
  Record summary omits that the section also adds a public proof of concept and the web-shell location.

#14 · 2026-07-03/cve-2026-57517-control-web-panel-pre-auth-sqli-to-rce · "instances left unpatched since the silent fix remain exposed today"
  (pre-existing) Relative date 'today' in reader-facing text; write 'remain exposed' or an 'as of' date.
  class: date

#15 · 2026-08-31/ai-infrastructure-litellm-ragflow-kestra-intrusions · "Correction — 2026-12-31T07:44:21Z: Microsoft does not confirm that the LiteLLM vulnerability chain was used."
  The LiteLLM point repeats the 2026-12-20T15:17:46Z correction section; only the RAGFlow 'possible SSRF-style reconnaissance' point is new, so cut the repeat.

#16 · 2026-08-15/france-dgfip-tax-authority-credential-intrusion · claim fe603fb316 · "which the takeaway of 21 August had put in its place"
  Narration about the earlier wording (which has since been edited); the record summary states the already-published fact that MFA was missing and omits the correction that MFA belongs beside export-volume monitoring.

#17 · 2026-08-15/france-dgfip-tax-authority-credential-intrusion · claim ef81da3bd2 · "The earlier entry recorded ... The delta is that ... this entry carries it at that weight"
  (pre-existing) Pipeline narration in the 21 August section (and 'The delta here is operational' on 31 August).

#18 · 2026-07-28/cve-2026-16812-arista-velocloud-orchestrator-exploited · "Hosted orchestrators are affected too, and Arista patches the Hosted and Dedicated ones itself. The flaw sits in an endpoint for CA rotation that needs no login."
  First-pass #149 not fixed: the record summary still omits the section's third statement, that recovery 'may include' credential rotation and a check of managed devices.

#19 · 2026-08-11/gunra-raas-fortios-mfa-backdoor-linux-prng-recoverable · "Initial access is primarily exploitation of known vulnerabilities in internet-facing firewall and VPN appliances"
  The advisory says 'internet-facing devices, including firewall and VPN appliances'; the summary narrows devices to the two appliance kinds (the section and record summary are right).
  class: scope

#20 · 2026-08-22/cve-2026-19586-tp-link-omada-openvpn-preauth-injection · "A proof of concept for CVE-2026-19586 is public, which the first version denied."
  The first version did not deny a proof of concept, it said no source reported one; and a record that replaces a wrong statement is a correction, not an improvement. Say 'which the first version did not know' or retype.

### F14 Quantifier without source

#10 · 2026-08-31/ai-infrastructure-litellm-ragflow-kestra-intrusions · claim 7d867e7a29 · "the RAGFlow intrusion pursued only future-credential interception"
  (pre-existing) Microsoft says the RAGFlow activity was 'primarily focused on LLM credential collection rather than host monetization' and that SSH-key material was also written inside the container; 'only' is unsupported.
  class: scope

#11 · 2026-08-15/france-dgfip-tax-authority-credential-intrusion · claim 976d9248bb · "teacher unions warn some classes may open in September with no assigned teacher"
  (pre-existing) Only one union (SNES-FSU) is quoted on the cited page; the plural 'unions' is unsupported. Repeats first-pass #45, declined then.
  class: count

### Verdict

NEEDS_FIXES (truth: 4, editorial: 3, advisory: 13)

Coverage: no missed angle found (shard s4 runs no whole-run check)
Claims: 100 in scope, 100 with a verdict row (F14 2, F3 5, F5 1, ok 92)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-07-13/fsb-centre-16-static-tundra-router-hijacking-advisory
  claim_id: "d1f2b24167"
  url_or_quote: "while CERT Polska found a high overlap with the FSB cluster (https://cert.pl/en/posts/2026/01/incident-report-energy-sector-2025/)"
  summary: "CERT Polska's report gives a high overlap with Static Tundra (Cisco), Berserk Bear (CrowdStrike), Ghost Blizzard (Microsoft) and Dragonfly (Symantec) and names no FSB; the first-pass fix reached sourcing_note but not this section sentence. Write 'with the Static Tundra/Berserk Bear cluster'."
- code: F3
  category: claim-not-supported
  class: exploitation
  entry: 2026-07-03/cve-2026-57517-control-web-panel-pre-auth-sqli-to-rce
  claim_id: "a18f8b356d"
  url_or_quote: "The vulnerable input is the `userRes` POST parameter in the CWP user module (cited to https://ccb.belgium.be/advisories/warning-cve-2026-57517-cvss-98-blind-sql-injection-control-web-panel-lets)"
  summary: "CCB says only 'userRes parameter': no POST, no 'user module'. 'POST' is in Karma KIS-2026-12 ('userRes POST parameter to https://[CWP_Host]:2083/[CWP_Username]/'), and 'user module' is on neither page. Cite Karma on this sentence and drop 'CWP user module' (say user panel on port 2083)."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-02/xen-orchestra-appliance-unauthenticated-api-updater
  claim_id: "7440628dbf"
  url_or_quote: "The SSH password stands in clear text in XenStore and its access log, so change it."
  summary: "The record summary drops the condition that only a password set through XenStore is exposed: GHSA-2rm4 describes 'a documented mechanism to set or recover the password ... by writing it to the XenStore entry'. The section was fixed, the summary was not. Add 'a password set through XenStore'."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-08-22/cve-2026-19586-tp-link-omada-openvpn-preauth-injection
  url_or_quote: "An attempt leaves a line \"User does not exist\" with a quote or script code in the username in the gateway's VPN log (https://mattg.systems/posts/cve-2026-19586/); record summary: \"it leaves a trace in the gateway's VPN log\""
  summary: "The write-up's script writes that line only when the password lookup returns nothing and auth_type is neither radius nor ldap (line 91), and the lookup captures the awk output, so a payload that prints, like the write-up's own system(\"id\") example, or a RADIUS/LDAP gateway leaves none. Say the line can appear and that its absence rules nothing out, in the section and the record summary."
- code: F5
  category: missing-citation
  class: uncited
  entry: 2026-07-03/cve-2026-57517-control-web-panel-pre-auth-sqli-to-rce
  claim_id: "d725b461e5"
  url_or_quote: "Defender takeaway: the login URL carries the account name, so do not count on usernames staying secret"
  summary: "New text with no citation and stated nowhere else in the entry; Karma shows the request URL https://[CWP_Host]:2083/[CWP_Username]/ but does not call it a login URL. Cite Karma and word it as the affected request URL, or cut."
- code: F8
  category: needs-more-research
  class: actions
  entry: 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills
  claim_id: "b8fbf4bdbd"
  url_or_quote: "look for new Defender exclusions and outbound WebSocket traffic"
  summary: "The change line names no runnable sign (outbound WebSocket traffic is ubiquitous) while the section and Detection line give TCP port 406 (408 for one variant), and 'a skill' means a skill from that one repository. Write '... WebSocket traffic to TCP port 406'."
- code: F8
  category: needs-more-research
  class: fix
  entry: 2026-07-28/cve-2026-16812-arista-velocloud-orchestrator-exploited
  url_or_quote: "Its CSAF file places the flaw in an endpoint for CA rotation that needs no login, so look for requests to it in the web logs."
  summary: "A detection that cannot be run: the CSAF says only 'unauthN'ed endpoint for CA rotation' and the advisory gives no path, so there is nothing to search for. Cut 'so look for requests to it in the web logs' or say no path is published."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills
  claim_id: "32afe2aa1a"
  url_or_quote: "long-lived, unencrypted WebSocket connections to TCP port 406 or 408"
  summary: "(low confidence) JFrog never says long-lived; its hunting rule is 'any outbound connection to TCP 406 or 408'. Drop 'long-lived'."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-08-31/ai-infrastructure-litellm-ragflow-kestra-intrusions
  claim_id: "b9c7903a5a"
  url_or_quote: "not as isolated applications"
  summary: "(pre-existing) Microsoft writes 'not only as isolated applications'; the entry drops 'only'."
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-08-31/ai-infrastructure-litellm-ragflow-kestra-intrusions
  claim_id: "7d867e7a29"
  url_or_quote: "the RAGFlow intrusion pursued only future-credential interception"
  summary: "(pre-existing) Microsoft says the RAGFlow activity was 'primarily focused on LLM credential collection rather than host monetization' and that SSH-key material was also written inside the container; 'only' is unsupported."
- code: F14
  category: quantifier-without-source
  class: count
  entry: 2026-08-15/france-dgfip-tax-authority-credential-intrusion
  claim_id: "976d9248bb"
  url_or_quote: "teacher unions warn some classes may open in September with no assigned teacher"
  summary: "(pre-existing) Only one union (SNES-FSU) is quoted on the cited page; the plural 'unions' is unsupported. Repeats first-pass #45, declined then."
- code: F11
  category: editorial-advisory
  entry: 2026-07-03/cve-2026-57517-control-web-panel-pre-auth-sqli-to-rce
  claim_id: "e3c70c1e59"
  url_or_quote: "logs that record request bodies, such as a web application firewall or the database query log, ... in the userRes POST parameter"
  summary: "A database query log records SQL statements, not request bodies or parameter names; split it into WAF/body logs for userRes and query logs for the injected SQL."
- code: F11
  category: editorial-advisory
  entry: 2026-07-03/cve-2026-57517-control-web-panel-pre-auth-sqli-to-rce
  url_or_quote: "Exploitation has a condition the first version left out: the attacker must know or correctly guess the username of a valid non-root account on the instance."
  summary: "Record summary omits that the section also adds a public proof of concept and the web-shell location."
- code: F11
  category: editorial-advisory
  class: date
  entry: 2026-07-03/cve-2026-57517-control-web-panel-pre-auth-sqli-to-rce
  url_or_quote: "instances left unpatched since the silent fix remain exposed today"
  summary: "(pre-existing) Relative date 'today' in reader-facing text; write 'remain exposed' or an 'as of' date."
- code: F11
  category: editorial-advisory
  entry: 2026-08-31/ai-infrastructure-litellm-ragflow-kestra-intrusions
  url_or_quote: "Correction — 2026-12-31T07:44:21Z: Microsoft does not confirm that the LiteLLM vulnerability chain was used."
  summary: "The LiteLLM point repeats the 2026-12-20T15:17:46Z correction section; only the RAGFlow 'possible SSRF-style reconnaissance' point is new, so cut the repeat."
- code: F11
  category: editorial-advisory
  entry: 2026-08-15/france-dgfip-tax-authority-credential-intrusion
  claim_id: "fe603fb316"
  url_or_quote: "which the takeaway of 21 August had put in its place"
  summary: "Narration about the earlier wording (which has since been edited); the record summary states the already-published fact that MFA was missing and omits the correction that MFA belongs beside export-volume monitoring."
- code: F11
  category: editorial-advisory
  entry: 2026-08-15/france-dgfip-tax-authority-credential-intrusion
  claim_id: "ef81da3bd2"
  url_or_quote: "The earlier entry recorded ... The delta is that ... this entry carries it at that weight"
  summary: "(pre-existing) Pipeline narration in the 21 August section (and 'The delta here is operational' on 31 August)."
- code: F11
  category: editorial-advisory
  entry: 2026-07-28/cve-2026-16812-arista-velocloud-orchestrator-exploited
  url_or_quote: "Hosted orchestrators are affected too, and Arista patches the Hosted and Dedicated ones itself. The flaw sits in an endpoint for CA rotation that needs no login."
  summary: "First-pass #149 not fixed: the record summary still omits the section's third statement, that recovery 'may include' credential rotation and a check of managed devices."
- code: F11
  category: editorial-advisory
  class: scope
  entry: 2026-08-11/gunra-raas-fortios-mfa-backdoor-linux-prng-recoverable
  url_or_quote: "Initial access is primarily exploitation of known vulnerabilities in internet-facing firewall and VPN appliances"
  summary: "The advisory says 'internet-facing devices, including firewall and VPN appliances'; the summary narrows devices to the two appliance kinds (the section and record summary are right)."
- code: F11
  category: editorial-advisory
  entry: 2026-08-22/cve-2026-19586-tp-link-omada-openvpn-preauth-injection
  url_or_quote: "A proof of concept for CVE-2026-19586 is public, which the first version denied."
  summary: "The first version did not deny a proof of concept, it said no source reported one; and a record that replaces a wrong statement is a correction, not an improvement. Say 'which the first version did not know' or retype."
```

## Retro

The brief's entry list and Deltas block (Arista, TP-Link, nginx, Gunra) did not match the scope file's 9 entries (CWP, iCagenda, Xen, AI infra, DGFiP, Jewelbug, Cisco); I checked both sets.
A scope written from the same shard assignment as the brief would save one pass over four entries.
none
