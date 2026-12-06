**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-06T04:21:55Z · ended_at=2026-12-06T04:28:56Z · duration_seconds=421

## Verification report: 2026-12-06T0355Z-intel (iter1, role first)

### F3 Citation does not support the claim

#1 · 2026-11-23/glinet-goodcloud-exploited-routers-kvm-malware-survives-fix · claim 084e26911c · "On 2026-12-04 GL.iNet said the root reverse shells and other connections to a destination it lists between 2026-11-20 19:13 UTC and 2026-11-21 12:57 UTC were its own investigation and remediation"
  The summary has GL.iNet itself calling them "the root reverse shells". The cited GL.iNet page (https://www.gl-inet.com/en-us/blogs/blog/goodcloud-security-incident-timeline-and-update-2026-12-04) says only "outbound investigation connections, including reverse-shell connections" and never says root. "Root" is RemoteToHome's and BleepingComputer's description (RemoteToHome: "root shells were opened on customers' routers"; BleepingComputer: "root-level reverse shells", attributed to RemoteToHome). Reword to "GL.iNet said the reverse-shell and other connections ... were its own investigation and remediation; RemoteToHome says those shells ran as root".
  class: attribution

#2 · 2026-11-23/glinet-goodcloud-exploited-routers-kvm-malware-survives-fix · claim 61559f9ef5 · "GL.iNet said on 2026-12-04 that the root reverse shells and other connections to a destination it lists between 2026-11-20 19:13 UTC and 2026-11-21 12:57 UTC were its own investigation and remediation"
  The updates[] record summary repeats the same overreach as the entry summary: the GL.iNet timeline page says "outbound investigation connections, including reverse-shell connections" and does not say root. Fix the record summary to match the corrected summary (root is RemoteToHome's characterisation).
  class: attribution

#3 · 2026-11-23/glinet-goodcloud-exploited-routers-kvm-malware-survives-fix · claim e2258c15fa · "RemoteToHome, whose page was last reviewed on 2026-12-05, claims that GL.iNet used the same AstroWarp/SD-WAN command injection the attackers used ([BleepingComputer, 2026-12-05](https://www.bleepingcomputer.com/news/security/glinet-admits-using-reverse-shells-on-routers-during-breach-response/))"
  The clause terminates on the BleepingComputer citation, but the BleepingComputer page carries only "RemoteToHome Consulting claims GL.iNet exploited the same AstroWarp/SD-WAN command injection vulnerability the threat actors used" and prints no review date for RemoteToHome's page. "Last reviewed: 2026-12-05 23:26 UTC" is on the RemoteToHome page (https://github.com/RemoteToHome-io/gl-security-incident-2026). Cite the RemoteToHome page for the review date (and keep BleepingComputer for the claim), or drop the date clause.
  class: date

### F4 Unsupported / hallucinated facts

#5 · runs/2026-12-06/2026-12-06T0355Z-intel · "- id: censys-advisories / change: "Notes: record URL is one advisory page and the listing 404s, recipe missing." / change: > Not recorded: no sources.json record carries this id (the revision-watch unreadable page); jina reads it."
  In the run record frontmatter (lines 469 to 473) the sources_changed item for censys-advisories carries two change keys and the second belongs to a different, unnamed source (the unreadable revision-watch page is the Acronis advisory SEC-12645, which the S1 coverage gap files under acronis-advisory-database). Parsed with PyYAML the item is {id: censys-advisories, change: "Not recorded: no sources.json record carries this id (the revision-watch unreadable page); jina reads it."}, so the censys-advisories note (listing 404s, recipe missing) is lost and censys-advisories is wrongly recorded as having no sources.json record. Add the missing "- id: acronis-advisory-database" line before the second change so each source keeps its own note.
  class: uncited

### F7 Drop

#7 · 2026-12-05/infomaniak-web-hosting-unauthorised-download-of-daily · "DPO Partage points out that an organisation whose site an agency built may not hold the hosting account, so the e-mail may have reached the agency or an unread technical mailbox; its first step is to ask the agency, the IT service and the account holder"
  (low confidence) The entry is routine and, per the incident floor (no vector, no actor, no behaviour beyond impact: routine and two sentences at most), already carries a 3-sentence first paragraph, a 3-sentence Exposure line and a 2-sentence takeaway. This update adds a 4-sentence section whose second paragraph repeats, almost word for word, the DPO Partage sentence this fire also added to the Exposure line ("DPO Partage notes that a site built by an agency or web provider may not sit in the organisation's own hosting account ..."). Drop the second section paragraph (the Exposure line already carries it) and keep only the status-entry delta, which is the genuine news. Confidence is low only on whether the bar counts the labelled lines.
  class: scope

### F9 Surface contradiction

#4 · 2026-11-23/glinet-goodcloud-exploited-routers-kvm-malware-survives-fix · "RemoteToHome Consulting reads the entry point as the router's GoodCloud client passing a value from a cloud message to the shell as root without checking it; on GL-AXT1800 and GL-MT6000 units it opened a root reverse shell"
  Main-analysis paragraph 2 still presents the root reverse shell on those units as a consequence of the attack. The RemoteToHome page's own finding row dates those shells "starting between 20:06 and 21:40 UTC on 20 November" and then adds "Added 4 December 2026: GL.iNet now says the connections to 170.39.226.219 on 20 and 21 November, the reverse shells included, were its own investigation and remediation; the rows above that call them the attacker's are as we wrote them." Both times sit inside GL.iNet's 19:13 to 12:57 UTC window, which this update's section and Triage line now attribute to GL.iNet. The sentence is not false (the same flaw), but the main analysis and the Detection line (outbound nc sessions running an interactive shell) read as attacker artefacts with no pointer to the Triage caveat, so source A (attack-consequence framing) and source B (GL.iNet's own-activity statement) are left unreconciled in the main text. Qualify the clause, for example "(shells opened inside GL.iNet's 2026-11-20 19:13 to 2026-11-21 12:57 UTC window are, on its word, its own; see Triage)".
  class: attribution

### F11 Editorial / less-is-more flags

#6 · 2026-11-23/glinet-goodcloud-exploited-routers-kvm-malware-survives-fix · "on a router without the security firmware a command placed in that message field still runs as root when it arrives through GoodCloud"
  "that message field" has no antecedent in the new section (the section never names a field). The RemoteToHome page means "the address field of a GoodCloud virtual_ip_info message". Name it ("the address field of the GoodCloud virtual_ip_info message RemoteToHome describes") or say "a cloud message value", so a time-poor reader does not have to open the page.
  class: scope

#8 · 2026-12-05/infomaniak-web-hosting-unauthorised-download-of-daily · "The entry names no access vector, actor, access period or data categories and gives no absolute customer count"
  "The entry" here means Infomaniak's status entry, but in a published CTI entry it reads as a reference to this document. Write "Infomaniak's status entry names no ...".
  class: scope

### Verdict

NEEDS_FIXES (truth: 4, editorial: 1, advisory: 3)

Coverage: no missed angle found (IONOS and FBI PSA drops are reasoned; two searches for in-window exploited-CVE or Swiss BACS items surfaced nothing the store lacks)
Claims: 24 in scope, 24 with a verdict row (F3 3, ok 21)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-11-23/glinet-goodcloud-exploited-routers-kvm-malware-survives-fix
  claim_id: 084e26911c
  url_or_quote: "On 2026-12-04 GL.iNet said the root reverse shells and other connections to a destination it lists between 2026-11-20 19:13 UTC and 2026-11-21 12:57 UTC were its own investigation and remediation"
  summary: |-
    The summary has GL.iNet itself calling them "the root reverse shells". The cited GL.iNet page (https://www.gl-inet.com/en-us/blogs/blog/goodcloud-security-incident-timeline-and-update-2026-12-04) says only "outbound investigation connections, including reverse-shell connections" and never says root. "Root" is RemoteToHome's and BleepingComputer's description (RemoteToHome: "root shells were opened on customers' routers"; BleepingComputer: "root-level reverse shells", attributed to RemoteToHome). Reword to "GL.iNet said the reverse-shell and other connections ... were its own investigation and remediation; RemoteToHome says those shells ran as root".
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-11-23/glinet-goodcloud-exploited-routers-kvm-malware-survives-fix
  claim_id: 61559f9ef5
  url_or_quote: "GL.iNet said on 2026-12-04 that the root reverse shells and other connections to a destination it lists between 2026-11-20 19:13 UTC and 2026-11-21 12:57 UTC were its own investigation and remediation"
  summary: |-
    The updates[] record summary repeats the same overreach as the entry summary: the GL.iNet timeline page says "outbound investigation connections, including reverse-shell connections" and does not say root. Fix the record summary to match the corrected summary (root is RemoteToHome's characterisation).
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-11-23/glinet-goodcloud-exploited-routers-kvm-malware-survives-fix
  claim_id: e2258c15fa
  url_or_quote: "RemoteToHome, whose page was last reviewed on 2026-12-05, claims that GL.iNet used the same AstroWarp/SD-WAN command injection the attackers used ([BleepingComputer, 2026-12-05](https://www.bleepingcomputer.com/news/security/glinet-admits-using-reverse-shells-on-routers-during-breach-response/))"
  summary: |-
    The clause terminates on the BleepingComputer citation, but the BleepingComputer page carries only "RemoteToHome Consulting claims GL.iNet exploited the same AstroWarp/SD-WAN command injection vulnerability the threat actors used" and prints no review date for RemoteToHome's page. "Last reviewed: 2026-12-05 23:26 UTC" is on the RemoteToHome page (https://github.com/RemoteToHome-io/gl-security-incident-2026). Cite the RemoteToHome page for the review date (and keep BleepingComputer for the claim), or drop the date clause.
- code: F9
  category: surface-contradiction
  class: attribution
  entry: 2026-11-23/glinet-goodcloud-exploited-routers-kvm-malware-survives-fix
  url_or_quote: "RemoteToHome Consulting reads the entry point as the router's GoodCloud client passing a value from a cloud message to the shell as root without checking it; on GL-AXT1800 and GL-MT6000 units it opened a root reverse shell"
  summary: |-
    Main-analysis paragraph 2 still presents the root reverse shell on those units as a consequence of the attack. The RemoteToHome page's own finding row dates those shells "starting between 20:06 and 21:40 UTC on 20 November" and then adds "Added 4 December 2026: GL.iNet now says the connections to 170.39.226.219 on 20 and 21 November, the reverse shells included, were its own investigation and remediation; the rows above that call them the attacker's are as we wrote them." Both times sit inside GL.iNet's 19:13 to 12:57 UTC window, which this update's section and Triage line now attribute to GL.iNet. The sentence is not false (the same flaw), but the main analysis and the Detection line (outbound nc sessions running an interactive shell) read as attacker artefacts with no pointer to the Triage caveat, so source A (attack-consequence framing) and source B (GL.iNet's own-activity statement) are left unreconciled in the main text. Qualify the clause, for example "(shells opened inside GL.iNet's 2026-11-20 19:13 to 2026-11-21 12:57 UTC window are, on its word, its own; see Triage)".
- code: F4
  category: hallucinated-fact
  class: uncited
  entry: runs/2026-12-06/2026-12-06T0355Z-intel
  url_or_quote: "- id: censys-advisories / change: \"Notes: record URL is one advisory page and the listing 404s, recipe missing.\" / change: > Not recorded: no sources.json record carries this id (the revision-watch unreadable page); jina reads it."
  summary: |-
    In the run record frontmatter (lines 469 to 473) the sources_changed item for censys-advisories carries two change keys and the second belongs to a different, unnamed source (the unreadable revision-watch page is the Acronis advisory SEC-12645, which the S1 coverage gap files under acronis-advisory-database). Parsed with PyYAML the item is {id: censys-advisories, change: "Not recorded: no sources.json record carries this id (the revision-watch unreadable page); jina reads it."}, so the censys-advisories note (listing 404s, recipe missing) is lost and censys-advisories is wrongly recorded as having no sources.json record. Add the missing "- id: acronis-advisory-database" line before the second change so each source keeps its own note.
- code: F11
  category: editorial-advisory
  class: scope
  entry: 2026-11-23/glinet-goodcloud-exploited-routers-kvm-malware-survives-fix
  url_or_quote: "on a router without the security firmware a command placed in that message field still runs as root when it arrives through GoodCloud"
  summary: |-
    "that message field" has no antecedent in the new section (the section never names a field). The RemoteToHome page means "the address field of a GoodCloud virtual_ip_info message". Name it ("the address field of the GoodCloud virtual_ip_info message RemoteToHome describes") or say "a cloud message value", so a time-poor reader does not have to open the page.
- code: F7
  category: drop
  class: scope
  entry: 2026-12-05/infomaniak-web-hosting-unauthorised-download-of-daily
  url_or_quote: "DPO Partage points out that an organisation whose site an agency built may not hold the hosting account, so the e-mail may have reached the agency or an unread technical mailbox; its first step is to ask the agency, the IT service and the account holder"
  summary: |-
    (low confidence) The entry is routine and, per the incident floor (no vector, no actor, no behaviour beyond impact: routine and two sentences at most), already carries a 3-sentence first paragraph, a 3-sentence Exposure line and a 2-sentence takeaway. This update adds a 4-sentence section whose second paragraph repeats, almost word for word, the DPO Partage sentence this fire also added to the Exposure line ("DPO Partage notes that a site built by an agency or web provider may not sit in the organisation's own hosting account ..."). Drop the second section paragraph (the Exposure line already carries it) and keep only the status-entry delta, which is the genuine news. Confidence is low only on whether the bar counts the labelled lines.
- code: F11
  category: editorial-advisory
  class: scope
  entry: 2026-12-05/infomaniak-web-hosting-unauthorised-download-of-daily
  url_or_quote: "The entry names no access vector, actor, access period or data categories and gives no absolute customer count"
  summary: |-
    "The entry" here means Infomaniak's status entry, but in a published CTI entry it reads as a reference to this document. Write "Infomaniak's status entry names no ...".
```

## Retro

Scope file listed no run-record rows, so the run-record sources_changed duplicate key had to be found by parsing the frontmatter myself; a ledger or close-time YAML duplicate-key check on runs/ would catch it.
French Breaches was cited in the sourcing_note claims but absent from the scope pages block, so one fresh extract was needed for the 'none of them' clause.
