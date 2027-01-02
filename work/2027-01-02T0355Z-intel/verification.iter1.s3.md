**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2027-01-02T05:18:57Z · ended_at=2027-01-02T05:23:12Z · duration_seconds=255

## Verification report: 2027-01-02T0355Z-intel (iter1.s3, role first)

### F3 Citation does not support the claim

#1 · 2027-01-02/lupovis-crew-server-files-show-a-domain-admin-to-rhysida · claim f3b3edd545 · "Registry: policy values under `HKLM\SOFTWARE\Policies\Microsoft\Windows Defender` written outside management"
  Lupovis says the opposite scope: "Alert on the policy values themselves, whatever sets them: DisableAntiSpyware, and under Real-Time Protection, DisableRealtimeMonitoring and DisableBehaviorMonitoring." The entry narrows the alert to writes outside management and drops the three value names, so the line cannot be run. Fix: "Registry: `DisableAntiSpyware`, `DisableRealtimeMonitoring` or `DisableBehaviorMonitoring` written under that key, whatever sets them" (the last two sit under `Real-Time Protection`).
  class: scope

### F4 Unsupported / hallucinated facts

#2 · 2027-01-02/lupovis-crew-server-files-show-a-domain-admin-to-rhysida · claim bcefa41189 · "**Triage:** management tools write policy and create tasks too."
  No cited fact carries this benign lookalike. The page says nothing about management tools creating tasks, and on the Defender values it says "Legitimate management tools do not write these on servers at 10 p.m." Fix: delete the first sentence and keep the two discriminators that follow. The freed words can go to the missing upload line.
  class: uncited

#3 · 2027-01-02/cve-2026-159748-locatoraid-store-locator-unauthenticated-sql · claim 9bbc18e6b7 · "**Triage:** locator searches carry odd input too; SQL keywords or quoting in a parameter are the signal."
  No cited fact supports this discriminator: the Patchstack page states no request pattern, no parameter and nothing about normal search input. "Quoting in a parameter" is also a weak signal on a store search, where apostrophes in place names are ordinary. Fix: delete the Triage line. The Detection line already names SQL syntax in request parameters.
  class: uncited

### F8 Needs more research

#4 · 2027-01-02/lupovis-crew-server-files-show-a-domain-admin-to-rhysida · "It then forced off virtual machines, deleted backup sets and launched the Rhysida encryptor"
  Data theft is missing from title, headline, summary, body and Detection, though T1567.002 is in techniques. Lupovis: "an uploader that pushes data in 500 MB blocks to an Azure Blob container the crew named exfil" and "Its log shows a 674 MB database going out on 20 December", with the total sent unknown. Decision: treat as a data breach, not only encryption. Detection: "curl.exe on a server sending PUT requests to *.blob.core.windows[.]net with a comp=block query, for hours, from a folder under C:\ProgramData". Add one clause to the body and one Detection line. It can replace the unsupported Triage sentence and the second Exposure sentence.

#5 · 2027-01-02/lupovis-crew-server-files-show-a-domain-admin-to-rhysida · "**Detection:**"
  The Detection block omits the sign Lupovis calls "the easiest thing in this whole intrusion to detect": a service installed with a `cmd.exe /c` image path running a batch file (System 7045, Security 4697 if audited), followed by 7009 or 7000. "On a network where new services are rare, that pair is a ransomware alarm with almost no false positives." This is how the antivirus kill and the hypervisor encryption ran. Add it as the first Detection line, without the attacker's folder or service names. It can replace the Defender Operational line or be paid for by merging that line with the Registry line.

#6 · 2027-01-02/lupovis-crew-server-files-show-a-domain-admin-to-rhysida · "Where this chain is found, reset the used account, rotate `krbtgt` twice and check every Group Policy startup script."
  The response steps are cut in ways that change what a responder does. Lupovis: rotate krbtgt twice "with replication in between, then every privileged and service account. Remove the SockDc, TunDc and SysyService tasks", and for a planted startup script "remove it and bump the policy version before anyone reboots: every restart is a fresh encryption". A reader following the takeaway leaves the SYSTEM proxy and tunnel tasks in place and may let machines reboot. Add: remove the proxy and tunnel tasks, pull the script and bump the GPO version before any reboot, then reset every privileged and service account. It can replace the takeaway's first sentence if the tamper protection point stays on the Exposure line.

### F9 Surface contradiction

#7 · 2027-01-02/cve-2026-159748-locatoraid-store-locator-unauthenticated-sql · "Patchstack shows it as "Known to be exploited! (KEV)""
  (low confidence) The same Patchstack page also reads "This vulnerability is highly dangerous and expected to become exploited", which looks like template risk text beside its exploited badge (its page data sets is_exploited true). The sourcing note says exploitation carries no date, volume or behaviour but not that the page words it both ways. Optional fix: add that to the note.
  class: exploitation

### F11 Editorial / less-is-more flags

#8 · 2027-01-02/cve-2026-159748-locatoraid-store-locator-unauthenticated-sql · "Patchstack shows it as "Known to be exploited! (KEV)""
  A reader takes "(KEV)" in the body for the CISA catalogue; the CVE is not in it (catalogue 2026.12.31) and only the sourcing note says so. Add "its own label; not in CISA KEV on 2 January 2027" to the body sentence, or word it as Patchstack marking it known exploited and leave the quote to evidence.

#9 · 2027-01-02/cve-2026-159748-locatoraid-store-locator-unauthenticated-sql · "**Defender takeaway:** update to 3.9.78 on any site that runs the plugin, and remove it where no location finder is needed."
  The takeaway repeats the headline and summary (update to 3.9.78), and the removal clause is generic advice that no cited page gives. Cut the line.

#10 · 2027-01-02/lupovis-crew-server-files-show-a-domain-admin-to-rhysida · "as services on hypervisors, on drives and workstation profiles over SMB"
  The phrase reads as if whole drives were also encrypted over SMB. The page lists "whole drives, every workstation profile over SMB" and runs the drive jobs on the individual servers. Reword to "on whole server drives, on workstation profiles over SMB".

### Verdict

NEEDS_FIXES (truth: 3, editorial: 3, advisory: 4)

Coverage: no missed angle noticed on this shard's two entries (whole-run checks 19 and 20 belong to shard s1 and were not run here)
Claims: 36 in scope, 36 with a verdict row (F3 1, F4 2, ok 33)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2027-01-02/lupovis-crew-server-files-show-a-domain-admin-to-rhysida
  claim_id: "f3b3edd545"
  url_or_quote: 'Registry: policy values under `HKLM\SOFTWARE\Policies\Microsoft\Windows Defender` written outside management'
  summary: 'Lupovis says the opposite scope: "Alert on the policy values themselves, whatever sets them: DisableAntiSpyware, and under Real-Time Protection, DisableRealtimeMonitoring and DisableBehaviorMonitoring." The entry narrows the alert to writes outside management and drops the three value names, so the line cannot be run. Fix: "Registry: `DisableAntiSpyware`, `DisableRealtimeMonitoring` or `DisableBehaviorMonitoring` written under that key, whatever sets them" (the last two sit under `Real-Time Protection`).'
- code: F4
  category: hallucinated-fact
  class: uncited
  entry: 2027-01-02/lupovis-crew-server-files-show-a-domain-admin-to-rhysida
  claim_id: "bcefa41189"
  url_or_quote: '**Triage:** management tools write policy and create tasks too.'
  summary: 'No cited fact carries this benign lookalike. The page says nothing about management tools creating tasks, and on the Defender values it says "Legitimate management tools do not write these on servers at 10 p.m." Fix: delete the first sentence and keep the two discriminators that follow. The freed words can go to the missing upload line.'
- code: F4
  category: hallucinated-fact
  class: uncited
  entry: 2027-01-02/cve-2026-159748-locatoraid-store-locator-unauthenticated-sql
  claim_id: "9bbc18e6b7"
  url_or_quote: '**Triage:** locator searches carry odd input too; SQL keywords or quoting in a parameter are the signal.'
  summary: 'No cited fact supports this discriminator: the Patchstack page states no request pattern, no parameter and nothing about normal search input. "Quoting in a parameter" is also a weak signal on a store search, where apostrophes in place names are ordinary. Fix: delete the Triage line. The Detection line already names SQL syntax in request parameters.'
- code: F8
  category: needs-more-research
  entry: 2027-01-02/lupovis-crew-server-files-show-a-domain-admin-to-rhysida
  url_or_quote: 'It then forced off virtual machines, deleted backup sets and launched the Rhysida encryptor'
  summary: 'Data theft is missing from title, headline, summary, body and Detection, though T1567.002 is in techniques. Lupovis: "an uploader that pushes data in 500 MB blocks to an Azure Blob container the crew named exfil" and "Its log shows a 674 MB database going out on 20 December", with the total sent unknown. Decision: treat as a data breach, not only encryption. Detection: "curl.exe on a server sending PUT requests to *.blob.core.windows[.]net with a comp=block query, for hours, from a folder under C:\ProgramData". Add one clause to the body and one Detection line. It can replace the unsupported Triage sentence and the second Exposure sentence.'
- code: F8
  category: needs-more-research
  entry: 2027-01-02/lupovis-crew-server-files-show-a-domain-admin-to-rhysida
  url_or_quote: '**Detection:**'
  summary: 'The Detection block omits the sign Lupovis calls "the easiest thing in this whole intrusion to detect": a service installed with a `cmd.exe /c` image path running a batch file (System 7045, Security 4697 if audited), followed by 7009 or 7000. "On a network where new services are rare, that pair is a ransomware alarm with almost no false positives." This is how the antivirus kill and the hypervisor encryption ran. Add it as the first Detection line, without the attacker''s folder or service names. It can replace the Defender Operational line or be paid for by merging that line with the Registry line.'
- code: F8
  category: needs-more-research
  entry: 2027-01-02/lupovis-crew-server-files-show-a-domain-admin-to-rhysida
  url_or_quote: 'Where this chain is found, reset the used account, rotate `krbtgt` twice and check every Group Policy startup script.'
  summary: 'The response steps are cut in ways that change what a responder does. Lupovis: rotate krbtgt twice "with replication in between, then every privileged and service account. Remove the SockDc, TunDc and SysyService tasks", and for a planted startup script "remove it and bump the policy version before anyone reboots: every restart is a fresh encryption". A reader following the takeaway leaves the SYSTEM proxy and tunnel tasks in place and may let machines reboot. Add: remove the proxy and tunnel tasks, pull the script and bump the GPO version before any reboot, then reset every privileged and service account. It can replace the takeaway''s first sentence if the tamper protection point stays on the Exposure line.'
- code: F9
  category: surface-contradiction
  class: exploitation
  entry: 2027-01-02/cve-2026-159748-locatoraid-store-locator-unauthenticated-sql
  url_or_quote: 'Patchstack shows it as "Known to be exploited! (KEV)"'
  summary: '(low confidence) The same Patchstack page also reads "This vulnerability is highly dangerous and expected to become exploited", which looks like template risk text beside its exploited badge (its page data sets is_exploited true). The sourcing note says exploitation carries no date, volume or behaviour but not that the page words it both ways. Optional fix: add that to the note.'
- code: F11
  category: editorial-advisory
  entry: 2027-01-02/cve-2026-159748-locatoraid-store-locator-unauthenticated-sql
  url_or_quote: 'Patchstack shows it as "Known to be exploited! (KEV)"'
  summary: 'A reader takes "(KEV)" in the body for the CISA catalogue; the CVE is not in it (catalogue 2026.12.31) and only the sourcing note says so. Add "its own label; not in CISA KEV on 2 January 2027" to the body sentence, or word it as Patchstack marking it known exploited and leave the quote to evidence.'
- code: F11
  category: editorial-advisory
  entry: 2027-01-02/cve-2026-159748-locatoraid-store-locator-unauthenticated-sql
  url_or_quote: '**Defender takeaway:** update to 3.9.78 on any site that runs the plugin, and remove it where no location finder is needed.'
  summary: 'The takeaway repeats the headline and summary (update to 3.9.78), and the removal clause is generic advice that no cited page gives. Cut the line.'
- code: F11
  category: editorial-advisory
  entry: 2027-01-02/lupovis-crew-server-files-show-a-domain-admin-to-rhysida
  url_or_quote: 'as services on hypervisors, on drives and workstation profiles over SMB'
  summary: 'The phrase reads as if whole drives were also encrypted over SMB. The page lists "whole drives, every workstation profile over SMB" and runs the drive jobs on the individual servers. Reword to "on whole server drives, on workstation profiles over SMB".'
```

## Retro

The Patchstack exploited badge is only in the raw page, not in the extract or the scope passages; a raw-page passage on exploitation rows would save a grep.
Reading the Lupovis page whole was needed for the Detection omissions; the per-claim passages alone would not have shown them.
