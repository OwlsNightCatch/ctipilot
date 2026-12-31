**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-31T05:08:06Z · ended_at=2026-12-31T05:17:59Z · duration_seconds=593

## Verification report: 2026-12-31T0355Z-intel (iter1.s7, role first)

### F3 Citation does not support the claim

#2 · 2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported · claim 79a2a12028, ba9677c83d · "title "CVE-2026-160795, SOGo: ... giving access to every mailbox"; summary "lets anyone read server files without logging in and reach mailboxes""
  Alinto's advisory, cited here for standalone SOGo, says of the stolen files "These may then give access to users' data and, depending on your setup, to their mailboxes." "Every mailbox" is mailcow's statement about mailcow ("read files of the SOGo container ... and with them get access to every mailbox"); this fire cut "in mailcow" from the title, so it now claims that for all SOGo. Fix: title ends "reported exploited" (or "every mailbox in mailcow"); summary "may reach mailboxes (in mailcow, every mailbox)".
  class: scope

#3 · 2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported · claim d56fa33968 · "**Exposure:** mailcow before 2026-12b with SOGo enabled, including 2026-12 and 2026-12a, and SOGo 5.12.14 and earlier ... ([Alinto, 2026-12-29](https://github.com/Alinto/sogo/security/advisories/GHSA-q32f-prv7-wr9v))"
  The Alinto advisory names no mailcow release. The 2026-12 and 2026-12a statement is The Hacker News' ("2026-12 on December 16 and 2026-12a on December 17, need to update again, because neither contains it"). This fire inserted the Alinto citation at the end of the sentence. Fix: cite The Hacker News (or the mailcow release) for the mailcow clause and Alinto for the SOGo clause.
  class: version

#12 · 2026-12-31/livewire-4-3-2-to-4-4-13-unauthenticated-remote-code · claim dccb95d4a0 · "A Livewire flaw lets an unauthenticated attacker run PHP code on Laravel applications"
  The advisory hedges the impact: "Using classes that ship with Laravel, this can expose the application's `APP_KEY` and configuration, read database records, and execute arbitrary PHP code". The body keeps "can", the summary drops it. Fix: "can let an unauthenticated attacker run PHP code".
  class: modality

#16 · 2026-12-24/cve-2026-137688-qemu-vhost-net-use-after-free-lets-guest · claim e08f885da2 · "restart the guest and verify that its QEMU command line shows `vhost=off` or no vhost option"
  "Restart" says more than the page allows: "Shut down the guest VM (a reboot from inside the guest is not sufficient)." Same wording in the record summary. Fix: "shut the guest down, set the backend, start it again (a reboot from inside the guest is not enough)".
  class: fix

#17 · 2026-12-24/cve-2026-137688-qemu-vhost-net-use-after-free-lets-guest · claim e08f885da2 · "Red Hat now advises disabling vhost-net ... ([Red Hat, 2026-12-22](https://access.redhat.com/security/cve/CVE-2026-137688))"
  A later revision of a page dated 2026-12-22 (this entry's 24 December text said Red Hat listed no usable mitigation) is stated as "now" with no date; the page prints no revision date. Fix: "As of 31 December, Red Hat's page advises ...".
  class: revision

#18 · 2026-08-24/synkloader-teams-helpdesk-impersonation-six-module-loader · claim 4a8dd17273 · "with three confirmed intrusions at one organisation, where operators bulk-uploaded files with 28 extensions"
  The upload is reported for two of them: "In two intrusions (Nov. 27 and Dec. 10), operators ran an identical 28-extension cloud upload command." Same wording in the record summary. Fix: "... three confirmed intrusions at one organisation; in two of them operators ran the same azcopy upload of files with 28 extensions".
  class: count

#22 · 2026-12-28/blackboard-lms-unauthorised-access-to-some-customer · claim 98edd6f696 · "and that technical integrations were not part of the vector"
  The page bounds it: "Based on our investigation to date, technical integrations were not part of the attack vector". Same in the record summary. Fix: "and that, on its investigation to date, technical integrations were not part of the vector".
  class: modality

#23 · 2026-12-28/blackboard-lms-unauthorised-access-to-some-customer · claim 98edd6f696 · "([Blackboard, 2026-12-29](https://www.blackboard.com/outage-updates))"
  29 December is the revision date ("Last Updated: December 29"), used as the citation label; the same URL is labelled 2026-12-27 in the main analysis and sources[] now lists it twice, the second as "corroborating" of itself. Fix: keep the label 2026-12-27, write "Blackboard's page, updated 29 December, says ..." and keep one sources[] record.
  class: date

### F4 Unsupported / hallucinated facts

#1 · 2026-08-24/synkloader-teams-helpdesk-impersonation-six-module-loader · "Single-source: Expel is the discovering party and no other publisher has covered this toolkit."
  This fire's own cited page disproves the sentence (sourcing_note, rendered to readers): Unit 42 on 2026-12-29 "tracked a fake IT support social engineering campaign" and says "this wave deploys SynkLoader (nn.py) variants", citing Expel as the original reference. Fix: set verification multi-source, rewrite sourcing_note to two sentences of provenance (Expel found it; Unit 42 later saw variants at one organisation) and add both fields to the record.
  class: scope

#13 · 2026-12-31/livewire-4-3-2-to-4-4-13-unauthenticated-remote-code · claim 18ca347594 · "**Triage:** normal pagination updates are frequent; a child process of the PHP worker is not."
  A discriminator no cited fact supports: the only source, the Livewire advisory, says nothing about request frequency or about child processes of PHP workers, and Laravel applications that start external programs would break it. Fix: cut the Triage line.

### F5 Claims missing inline citation

#4 · 2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported · claim 4f88c46e77, 18ae594c9f, 6bd72e0770, 80c1fb39ce · "update standalone SOGo and SOPE to 5.12.15"
  No cited page names SOPE 5.12.15: the advisory says "Update to SOGo 5.12.15", the sogo.nu news "Please update both SOGo as soon as possible" (no "and SOPE"), mailcow only "SOPE fixes". The vendor's release page, read fresh this pass, does say "Please update both SOGo and SOPE as soon as possible, then restart SOGo." Fix: add https://github.com/Alinto/sogo/releases/tag/SOGo-5.12.15 to sources[] and cite it in the section for "SOGo and SOPE 5.12.15, then restart"; summary, immediate_action, actions[2], cves[].fixed and the change line rest on it.
  class: version

### F8 Needs more research

#5 · 2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported · "A mailcow server that cannot update now: set SKIP_SOGO=y ... or add the project's nginx rules"
  Decision: what a standalone operator does when the update must wait. The cited Alinto advisory publishes a workaround: "Make sure the sogod port (20000 by default) is not reachable from outside, then add these rules" (Apache mod_rewrite per virtual host, or the nginx rules), and its default Apache configuration is the affected nocanon one. The entry gives standalone SOGo no interim step. Fix: widen actions[1] to standalone SOGo and name the workaround in the section, without pasting rule code.
  class: fix

#6 · 2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported · claim 9728871bb2, 18ae594c9f · "where logs show a successful request, change every password and secret"
  Dropped condition that decides who rotates secrets: "If you do not have enough logs and your server was exposed, we recommend changing these passwords anyway." actions[2]'s "after a hit" also reads as any hit, while the page says 403 or 404 only means no file was returned. Fix, same sentences: "after a status 200 hit, or if logs do not reach back far enough on an exposed server, change ...".
  class: actions

#8 · 2026-12-31/cve-2026-81735-ui-tars-mcp-servers-open-to-the-network · "**Exposure:** hosts that started a server with a port and no host argument on a reachable network"
  Two decisions are missing. Exposure: the unfixed path flaws hit every filesystem-server install, stdio included ("all 72 versions on npm, through 1.2.30"), so the line reads as if only HTTP hosts matter. Compromise check for the exploited flaw: "If a server with the vulnerable default was started with `--port` and no host on a reachable network, treat the machine as compromised", then "rotate the SSH keys, cloud credentials and tokens that the user could read, from a different machine". Fix: add both; the Triage sentence can give up its place.
  class: exploitation

#9 · 2026-12-31/cve-2026-81735-ui-tars-mcp-servers-open-to-the-network · "npm fix out, path flaws remain"
  What the fix does not do is absent: 1.2.30 in HTTP mode still accepts DNS rebinding, localhost included (Pluto: "even the patched code accepts DNS rebinding", scored 9.6, "Unpatched"; StepSecurity: "Version 1.2.30 does not add that check"). A team that upgrades and keeps --port on localhost believes it is done. Fix: one clause in the first paragraph, "HTTP mode stays open to DNS rebinding even on 1.2.30".
  class: fix

#10 · 2026-12-31/cve-2026-81735-ui-tars-mcp-servers-open-to-the-network · claim 237071c674 · "**Detection:** unexpected child processes of the server, and MCP logs for `symlink target outside allowed directories`"
  Detection a reader will misread or cannot run. The logged line says "Access denied", yet StepSecurity says it "can accompany a successful read or write", so it will be taken for a blocked attempt. "Unexpected child processes" has no baseline, and the command server exists to spawn processes. Fix: add "which marks a likely successful escape despite reading 'Access denied'", add review of ~/.zshrc, ~/.bashrc and ~/.ssh/authorized_keys (the page's own check), and drop or bound "unexpected".

#14 · 2026-12-31/livewire-4-3-2-to-4-4-13-unauthenticated-remote-code · claim dd9d94891a · "web logs for unusual Livewire component update requests against paginated components"
  A detection a reader cannot run: it names a log and no sign, "unusual" has no baseline, and the advisory gives no request pattern. Fix: cut the web-log half and keep the PHP child-process half.

#19 · 2026-08-24/synkloader-teams-helpdesk-impersonation-six-module-loader · claim 4a8dd17273 · "Unit 42 reports a fake IT-support campaign, 20 November to 10 December"
  The section never says the campaign is SynkLoader, the only reason it sits on this entry: "this wave deploys SynkLoader (nn.py) variants". It also drops the entry path that changes what to watch: "Actors pose as IT help desk staff over external chat and voice calls. Victims are guided to run remote-support tools, staged droppers, or shell transfer commands." Fix: say "SynkLoader variants" and "external chat and voice calls" in the first sentence.
  class: attribution

#20 · 2026-08-24/synkloader-teams-helpdesk-impersonation-six-module-loader · claim 1d06fe4b7e · "Watch for azcopy run from a user's Downloads folder and Python run from random user-profile folders."
  "Random user-profile folders" is not huntable. The page gives the sign: python.exe or pythonw.exe "from 9-character folders under %LOCALAPPDATA%" and "azcopy.exe from user Downloads using --include-after ... and 28-extension patterns". Fix, same sentence: "python(w).exe running from a random 9-character folder under %LOCALAPPDATA%, and azcopy.exe from Downloads with --include-after and a long extension list".

#24 · 2026-12-28/blackboard-lms-unauthorised-access-to-some-customer · "make your identity provider sign both the SAML response and the SAML assertion before service is restored for you"
  The cited 29 December page says LMS "has been restored and is fully operational for the vast majority of our customers", and to "Do we need to do any work on our side now that Blackboard LMS is back online?" answers "For most customers, no. For customers that have not yet updated their SAML configuration, they will need to take certain steps". The update omits both, so actions[0] and "expected all services within 24 to 36 hours" stand as current. Fix: one sentence in the section; reword actions[0] to institutions not yet restored or not yet on the new SAML configuration.
  class: actions

### F11 Editorial / less-is-more flags

#11 · 2026-12-31/cve-2026-81735-ui-tars-mcp-servers-open-to-the-network · claim f487586e77 · "Three MCP servers shipped with ByteDance's UI-TARS-desktop listen on every network interface"
  Present tense from the 28 December page, while the next sentence reports the 30 December npm fix that binds to 127.0.0.1. Write "listened, before 1.2.30,".

#21 · 2026-08-24/synkloader-teams-helpdesk-impersonation-six-module-loader · "techniques: [T1566.003, T1684.001, ... T1053.005]"
  The new section adds exfiltration to cloud storage and the page adds voice calls, neither mapped: add T1567.002 (and T1566.004 if the voice path is stated).

### F18 Action-item discipline

#7 · 2026-12-31/cve-2026-81735-ui-tars-mcp-servers-open-to-the-network · claim 2fc3ecdc20 · "upgrade to 1.2.30 (mcp-http-server 1.2.5) or remove them; run them over stdio without --port or --host."
  For the filesystem server a reader who does this stays exposed. StepSecurity: "Both flaws work over stdio, so switching to stdio ... does not remove them", 1.2.30 is affected, and "Replace the filesystem server. Remove ByteDance's package." Fix: "Remove @agent-infra/mcp-server-filesystem (the official server denied every escape in StepSecurity's tests); upgrade the command and browser servers to 1.2.30 or remove them, and run them over stdio without --port or --host."
  class: actions

#15 · 2026-12-24/cve-2026-137688-qemu-vhost-net-use-after-free-lets-guest · claim 3572ebe385 · "set the virtio interface backend to qemu, restart each guest and check"
  Red Hat: "Shut down the guest VM (a reboot from inside the guest is not sufficient)", then "Start the guest again." A team that has guests rebooted has not applied the mitigation. Fix: "shut each guest down and start it again (an in-guest reboot is not enough)". The page's steps are virsh edits and do not mention OpenShift in the mitigation, so scope the steps to libvirt hosts unless a page shows them for OpenShift.
  class: actions

### Verdict

NEEDS_FIXES (truth: 10, editorial: 12, advisory: 2)

Coverage: no missed angle found (shard s7; whole-run checks 19 and 20 belong to s1)
Claims: 53 in scope, 53 with a verdict row (F18 2, F3 7, F4 1, F5 4, ok 39)

### Findings summary (machine-readable)

```yaml
- code: F4
  category: hallucinated-fact
  class: scope
  entry: 2026-08-24/synkloader-teams-helpdesk-impersonation-six-module-loader
  url_or_quote: 'Single-source: Expel is the discovering party and no other publisher has covered this toolkit.'
  summary: >-
    This fire's own cited page disproves the sentence (sourcing_note, rendered to readers): Unit 42 on 2026-12-29 "tracked a fake IT support social engineering campaign" and says "this wave deploys SynkLoader (nn.py) variants", citing Expel as the original reference. Fix: set verification multi-source, rewrite sourcing_note to two sentences of provenance (Expel found it; Unit 42 later saw variants at one organisation) and add both fields to the record.
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported
  claim_id: [79a2a12028, ba9677c83d]
  url_or_quote: 'title "CVE-2026-160795, SOGo: ... giving access to every mailbox"; summary "lets anyone read server files without logging in and reach mailboxes"'
  summary: >-
    Alinto's advisory, cited here for standalone SOGo, says of the stolen files "These may then give access to users' data and, depending on your setup, to their mailboxes." "Every mailbox" is mailcow's statement about mailcow ("read files of the SOGo container ... and with them get access to every mailbox"); this fire cut "in mailcow" from the title, so it now claims that for all SOGo. Fix: title ends "reported exploited" (or "every mailbox in mailcow"); summary "may reach mailboxes (in mailcow, every mailbox)".
- code: F3
  category: claim-not-supported
  class: version
  entry: 2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported
  claim_id: d56fa33968
  url_or_quote: '**Exposure:** mailcow before 2026-12b with SOGo enabled, including 2026-12 and 2026-12a, and SOGo 5.12.14 and earlier ... ([Alinto, 2026-12-29](https://github.com/Alinto/sogo/security/advisories/GHSA-q32f-prv7-wr9v))'
  summary: >-
    The Alinto advisory names no mailcow release. The 2026-12 and 2026-12a statement is The Hacker News' ("2026-12 on December 16 and 2026-12a on December 17, need to update again, because neither contains it"). This fire inserted the Alinto citation at the end of the sentence. Fix: cite The Hacker News (or the mailcow release) for the mailcow clause and Alinto for the SOGo clause.
- code: F5
  category: missing-citation
  class: version
  entry: 2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported
  claim_id: [4f88c46e77, 18ae594c9f, 6bd72e0770, 80c1fb39ce]
  url_or_quote: 'update standalone SOGo and SOPE to 5.12.15'
  summary: >-
    No cited page names SOPE 5.12.15: the advisory says "Update to SOGo 5.12.15", the sogo.nu news "Please update both SOGo as soon as possible" (no "and SOPE"), mailcow only "SOPE fixes". The vendor's release page, read fresh this pass, does say "Please update both SOGo and SOPE as soon as possible, then restart SOGo." Fix: add https://github.com/Alinto/sogo/releases/tag/SOGo-5.12.15 to sources[] and cite it in the section for "SOGo and SOPE 5.12.15, then restart"; summary, immediate_action, actions[2], cves[].fixed and the change line rest on it.
- code: F8
  category: needs-more-research
  class: fix
  entry: 2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported
  url_or_quote: 'A mailcow server that cannot update now: set SKIP_SOGO=y ... or add the project''s nginx rules'
  summary: >-
    Decision: what a standalone operator does when the update must wait. The cited Alinto advisory publishes a workaround: "Make sure the sogod port (20000 by default) is not reachable from outside, then add these rules" (Apache mod_rewrite per virtual host, or the nginx rules), and its default Apache configuration is the affected nocanon one. The entry gives standalone SOGo no interim step. Fix: widen actions[1] to standalone SOGo and name the workaround in the section, without pasting rule code.
- code: F8
  category: needs-more-research
  class: actions
  entry: 2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported
  claim_id: [9728871bb2, 18ae594c9f]
  url_or_quote: 'where logs show a successful request, change every password and secret'
  summary: >-
    Dropped condition that decides who rotates secrets: "If you do not have enough logs and your server was exposed, we recommend changing these passwords anyway." actions[2]'s "after a hit" also reads as any hit, while the page says 403 or 404 only means no file was returned. Fix, same sentences: "after a status 200 hit, or if logs do not reach back far enough on an exposed server, change ...".
- code: F18
  category: action-item-discipline
  class: actions
  entry: 2026-12-31/cve-2026-81735-ui-tars-mcp-servers-open-to-the-network
  claim_id: 2fc3ecdc20
  url_or_quote: 'upgrade to 1.2.30 (mcp-http-server 1.2.5) or remove them; run them over stdio without --port or --host.'
  summary: >-
    For the filesystem server a reader who does this stays exposed. StepSecurity: "Both flaws work over stdio, so switching to stdio ... does not remove them", 1.2.30 is affected, and "Replace the filesystem server. Remove ByteDance's package." Fix: "Remove @agent-infra/mcp-server-filesystem (the official server denied every escape in StepSecurity's tests); upgrade the command and browser servers to 1.2.30 or remove them, and run them over stdio without --port or --host."
- code: F8
  category: needs-more-research
  class: exploitation
  entry: 2026-12-31/cve-2026-81735-ui-tars-mcp-servers-open-to-the-network
  url_or_quote: '**Exposure:** hosts that started a server with a port and no host argument on a reachable network'
  summary: >-
    Two decisions are missing. Exposure: the unfixed path flaws hit every filesystem-server install, stdio included ("all 72 versions on npm, through 1.2.30"), so the line reads as if only HTTP hosts matter. Compromise check for the exploited flaw: "If a server with the vulnerable default was started with `--port` and no host on a reachable network, treat the machine as compromised", then "rotate the SSH keys, cloud credentials and tokens that the user could read, from a different machine". Fix: add both; the Triage sentence can give up its place.
- code: F8
  category: needs-more-research
  class: fix
  entry: 2026-12-31/cve-2026-81735-ui-tars-mcp-servers-open-to-the-network
  url_or_quote: 'npm fix out, path flaws remain'
  summary: >-
    What the fix does not do is absent: 1.2.30 in HTTP mode still accepts DNS rebinding, localhost included (Pluto: "even the patched code accepts DNS rebinding", scored 9.6, "Unpatched"; StepSecurity: "Version 1.2.30 does not add that check"). A team that upgrades and keeps --port on localhost believes it is done. Fix: one clause in the first paragraph, "HTTP mode stays open to DNS rebinding even on 1.2.30".
- code: F8
  category: needs-more-research
  entry: 2026-12-31/cve-2026-81735-ui-tars-mcp-servers-open-to-the-network
  claim_id: 237071c674
  url_or_quote: '**Detection:** unexpected child processes of the server, and MCP logs for `symlink target outside allowed directories`'
  summary: >-
    Detection a reader will misread or cannot run. The logged line says "Access denied", yet StepSecurity says it "can accompany a successful read or write", so it will be taken for a blocked attempt. "Unexpected child processes" has no baseline, and the command server exists to spawn processes. Fix: add "which marks a likely successful escape despite reading 'Access denied'", add review of ~/.zshrc, ~/.bashrc and ~/.ssh/authorized_keys (the page's own check), and drop or bound "unexpected".
- code: F11
  category: editorial-advisory
  entry: 2026-12-31/cve-2026-81735-ui-tars-mcp-servers-open-to-the-network
  claim_id: f487586e77
  url_or_quote: 'Three MCP servers shipped with ByteDance''s UI-TARS-desktop listen on every network interface'
  summary: >-
    Present tense from the 28 December page, while the next sentence reports the 30 December npm fix that binds to 127.0.0.1. Write "listened, before 1.2.30,".
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-31/livewire-4-3-2-to-4-4-13-unauthenticated-remote-code
  claim_id: dccb95d4a0
  url_or_quote: 'A Livewire flaw lets an unauthenticated attacker run PHP code on Laravel applications'
  summary: >-
    The advisory hedges the impact: "Using classes that ship with Laravel, this can expose the application's `APP_KEY` and configuration, read database records, and execute arbitrary PHP code". The body keeps "can", the summary drops it. Fix: "can let an unauthenticated attacker run PHP code".
- code: F4
  category: hallucinated-fact
  entry: 2026-12-31/livewire-4-3-2-to-4-4-13-unauthenticated-remote-code
  claim_id: 18ca347594
  url_or_quote: '**Triage:** normal pagination updates are frequent; a child process of the PHP worker is not.'
  summary: >-
    A discriminator no cited fact supports: the only source, the Livewire advisory, says nothing about request frequency or about child processes of PHP workers, and Laravel applications that start external programs would break it. Fix: cut the Triage line.
- code: F8
  category: needs-more-research
  entry: 2026-12-31/livewire-4-3-2-to-4-4-13-unauthenticated-remote-code
  claim_id: dd9d94891a
  url_or_quote: 'web logs for unusual Livewire component update requests against paginated components'
  summary: >-
    A detection a reader cannot run: it names a log and no sign, "unusual" has no baseline, and the advisory gives no request pattern. Fix: cut the web-log half and keep the PHP child-process half.
- code: F18
  category: action-item-discipline
  class: actions
  entry: 2026-12-24/cve-2026-137688-qemu-vhost-net-use-after-free-lets-guest
  claim_id: 3572ebe385
  url_or_quote: 'set the virtio interface backend to qemu, restart each guest and check'
  summary: >-
    Red Hat: "Shut down the guest VM (a reboot from inside the guest is not sufficient)", then "Start the guest again." A team that has guests rebooted has not applied the mitigation. Fix: "shut each guest down and start it again (an in-guest reboot is not enough)". The page's steps are virsh edits and do not mention OpenShift in the mitigation, so scope the steps to libvirt hosts unless a page shows them for OpenShift.
- code: F3
  category: claim-not-supported
  class: fix
  entry: 2026-12-24/cve-2026-137688-qemu-vhost-net-use-after-free-lets-guest
  claim_id: e08f885da2
  url_or_quote: 'restart the guest and verify that its QEMU command line shows `vhost=off` or no vhost option'
  summary: >-
    "Restart" says more than the page allows: "Shut down the guest VM (a reboot from inside the guest is not sufficient)." Same wording in the record summary. Fix: "shut the guest down, set the backend, start it again (a reboot from inside the guest is not enough)".
- code: F3
  category: claim-not-supported
  class: revision
  entry: 2026-12-24/cve-2026-137688-qemu-vhost-net-use-after-free-lets-guest
  claim_id: e08f885da2
  url_or_quote: 'Red Hat now advises disabling vhost-net ... ([Red Hat, 2026-12-22](https://access.redhat.com/security/cve/CVE-2026-137688))'
  summary: >-
    A later revision of a page dated 2026-12-22 (this entry's 24 December text said Red Hat listed no usable mitigation) is stated as "now" with no date; the page prints no revision date. Fix: "As of 31 December, Red Hat's page advises ...".
- code: F3
  category: claim-not-supported
  class: count
  entry: 2026-08-24/synkloader-teams-helpdesk-impersonation-six-module-loader
  claim_id: 4a8dd17273
  url_or_quote: 'with three confirmed intrusions at one organisation, where operators bulk-uploaded files with 28 extensions'
  summary: >-
    The upload is reported for two of them: "In two intrusions (Nov. 27 and Dec. 10), operators ran an identical 28-extension cloud upload command." Same wording in the record summary. Fix: "... three confirmed intrusions at one organisation; in two of them operators ran the same azcopy upload of files with 28 extensions".
- code: F8
  category: needs-more-research
  class: attribution
  entry: 2026-08-24/synkloader-teams-helpdesk-impersonation-six-module-loader
  claim_id: 4a8dd17273
  url_or_quote: 'Unit 42 reports a fake IT-support campaign, 20 November to 10 December'
  summary: >-
    The section never says the campaign is SynkLoader, the only reason it sits on this entry: "this wave deploys SynkLoader (nn.py) variants". It also drops the entry path that changes what to watch: "Actors pose as IT help desk staff over external chat and voice calls. Victims are guided to run remote-support tools, staged droppers, or shell transfer commands." Fix: say "SynkLoader variants" and "external chat and voice calls" in the first sentence.
- code: F8
  category: needs-more-research
  entry: 2026-08-24/synkloader-teams-helpdesk-impersonation-six-module-loader
  claim_id: 1d06fe4b7e
  url_or_quote: 'Watch for azcopy run from a user''s Downloads folder and Python run from random user-profile folders.'
  summary: >-
    "Random user-profile folders" is not huntable. The page gives the sign: python.exe or pythonw.exe "from 9-character folders under %LOCALAPPDATA%" and "azcopy.exe from user Downloads using --include-after ... and 28-extension patterns". Fix, same sentence: "python(w).exe running from a random 9-character folder under %LOCALAPPDATA%, and azcopy.exe from Downloads with --include-after and a long extension list".
- code: F11
  category: editorial-advisory
  entry: 2026-08-24/synkloader-teams-helpdesk-impersonation-six-module-loader
  url_or_quote: 'techniques: [T1566.003, T1684.001, ... T1053.005]'
  summary: >-
    The new section adds exfiltration to cloud storage and the page adds voice calls, neither mapped: add T1567.002 (and T1566.004 if the voice path is stated).
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-28/blackboard-lms-unauthorised-access-to-some-customer
  claim_id: 98edd6f696
  url_or_quote: 'and that technical integrations were not part of the vector'
  summary: >-
    The page bounds it: "Based on our investigation to date, technical integrations were not part of the attack vector". Same in the record summary. Fix: "and that, on its investigation to date, technical integrations were not part of the vector".
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-12-28/blackboard-lms-unauthorised-access-to-some-customer
  claim_id: 98edd6f696
  url_or_quote: '([Blackboard, 2026-12-29](https://www.blackboard.com/outage-updates))'
  summary: >-
    29 December is the revision date ("Last Updated: December 29"), used as the citation label; the same URL is labelled 2026-12-27 in the main analysis and sources[] now lists it twice, the second as "corroborating" of itself. Fix: keep the label 2026-12-27, write "Blackboard's page, updated 29 December, says ..." and keep one sources[] record.
- code: F8
  category: needs-more-research
  class: actions
  entry: 2026-12-28/blackboard-lms-unauthorised-access-to-some-customer
  url_or_quote: 'make your identity provider sign both the SAML response and the SAML assertion before service is restored for you'
  summary: >-
    The cited 29 December page says LMS "has been restored and is fully operational for the vast majority of our customers", and to "Do we need to do any work on our side now that Blackboard LMS is back online?" answers "For most customers, no. For customers that have not yet updated their SAML configuration, they will need to take certain steps". The update omits both, so actions[0] and "expected all services within 24 to 36 hours" stand as current. Fix: one sentence in the section; reword actions[0] to institutions not yet restored or not yet on the new SAML configuration.
```

## Retro

The sogo.nu news cache drops 'and SOPE' from the release sentence; finding the GitHub release page that carries it took a cache-wide grep and two fresh reads.
Blackboard's FAQ questions are only in the raw URL cache, not in the extract, so checking what an answer replies to cost several calls; keeping accordion headings in extract would help.
none otherwise: the scope passages and pages block were enough for the other claims.
