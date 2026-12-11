**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-11T05:12:29Z · ended_at=2026-12-11T05:18:40Z · duration_seconds=371

## Verification report: 2026-12-11T0355Z-intel (iter1.s3, role first)

### F3 Citation does not support the claim

#1 · 2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart · claim ce8413e040 · "GTIG says to rebuild a compromised appliance from trusted media and to rotate ASP.NET machine keys twice across all nodes after evicting the implant"
  The GTIG post attributes the rebuild guidance to NetScaler and scopes it by platform: 'NetScaler recommends following its incident response guidance in CTX694799 ... rebuild rather than attempting to clean the appliance in place: Virtual appliances (VPX): Destroy the compromised virtual machine ... deploy a fresh VPX instance from trusted installation media ... Multi-tenant appliances (SDX): Perform an SDX factory reset ... Physical appliances (MPX): ... engage NetScaler Support for recovery assistance.' Only the key-rotation-twice step is GTIG's own. Fix: attribute the rebuild step to NetScaler's guidance relayed by GTIG and say it is rebuild from trusted media for VPX, factory reset for SDX, NetScaler Support for MPX.
  class: attribution

#2 · 2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart · claim 1358b3da42 · "On every internet-facing NetScaler ADC and Gateway, audit the configuration file and its backups ... where either is found, rebuild from trusted media instead of upgrading."
  Same GTIG passage: trusted-media rebuild is the VPX path only; SDX is 'a factory reset, which clears the bootkit, then redeploy patched VPX instances' and MPX is 'engage NetScaler Support for recovery assistance' because self-service resets and upgrades do not reliably clear the loader. As written the action is not executable on physical MPX or SDX appliances. Fix: 'rebuild (VPX: fresh instance from trusted media; SDX: factory reset and redeploy; MPX: engage NetScaler Support) instead of upgrading'.
  class: scope

#3 · 2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart · claim 5a3e8b407f · "(low confidence) Detection: GTIG's guidance names these telemetry classes ... Network: outbound SMB, WinRM and RPC from `w3wp.exe`."
  (low confidence) The page lists this under 'Restrict Web-Tier Lateral Egress: Block IIS worker processes (`w3wp.exe`) on SharePoint and StoreFront servers from initiating outbound connections over SMB (TCP port 445), WinRM (TCP ports 5985 and 5986), and RPC (TCP port 135) ... unless explicitly required', a prevention control, not a named telemetry class. Say 'GTIG recommends blocking, so such connections from w3wp.exe are worth alerting on' or move it out of the detection list.
  class: modality

#4 · 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · claim 25df4b0d6c · "Ubuntu, as of 2026-12-10, lists fixed kernels for 26.04 LTS and 26.10 only"
  Ubuntu's page (Last updated 10 December 2026, read fresh) lists fixed kernels for 24.04 LTS noble too: 'linux-aws-7.0 | 24.04 LTS noble | Fixed in 7.0.0-1021.22~24.04.1', 'linux-azure-fde-7.0 ... Fixed in 7.0.0-1023.23~24.04.1', 'linux-gcp-7.0 ... Fixed in 7.0.0-1021.23~24.04.1', 'linux-oracle-7.0 ... Fixed in 7.0.0-1020.24~24.04.1'. Only the generic `linux` package is vulnerable (work in progress) on 24.04 LTS and 22.04 LTS. Fix: scope to 'for the main linux package' and name the four 24.04 cloud 7.0 flavours, or drop 'only'.
  class: scope

### F4 Unsupported / hallucinated facts

#5 · 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · claim 58694d836f · "No fixed kernel is listed for 24.04 LTS or 22.04 LTS yet, so the TCP 2049 restriction stays in place on NFS servers running them."
  Uncited and contradicted for 24.04 LTS by Ubuntu's page: linux-aws-7.0, linux-azure-fde-7.0, linux-gcp-7.0 and linux-oracle-7.0 each show '24.04 LTS noble | Fixed in 7.0.0-10xx...~24.04.1'. 22.04 LTS has no fixed row. Fix: 'No fixed generic linux kernel is listed for 24.04 LTS or 22.04 LTS yet', and cite Ubuntu.
  class: scope

#6 · 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · claim d3105be18b · "NFS2ROOT: Linux nfsd pre-auth heap overflow, root shell claimed; no Ubuntu 24.04 or 22.04 kernel yet; limit TCP 2049"
  Headline repeats the same overstatement: Ubuntu's page lists fixed 24.04 LTS kernels for the cloud 7.0 flavours (linux-aws-7.0, linux-azure-fde-7.0, linux-gcp-7.0, linux-oracle-7.0). Narrow to 'no fixed generic Ubuntu 24.04 or 22.04 kernel yet'.
  class: scope

#7 · 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · claim a486fd9238 · "as of 2026-12-10 Ubuntu lists fixed kernels for 26.04 LTS and 26.10 only, with 24.04 LTS and 22.04 LTS marked vulnerable, work in progress"
  Summary: 'only' is contradicted by Ubuntu's page, which marks 24.04 LTS noble 'Fixed in 7.0.0-1021.22~24.04.1' (linux-aws-7.0) and three other 7.0 cloud flavours; the generic `linux` package is the one marked 'Vulnerable work in progress'. Scope the sentence to the generic kernel package.
  class: scope

#8 · 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · claim 9f279dcb3f · "Ubuntu 26.04 LTS and 26.10; Ubuntu 24.04 LTS and 22.04 LTS list none yet"
  actions[0]: Ubuntu 24.04 LTS lists fixed kernels in linux-aws-7.0, linux-azure-fde-7.0, linux-gcp-7.0 and linux-oracle-7.0 ('24.04 LTS noble | Fixed in ...~24.04.1'); only 22.04 LTS lists none. Say 'the generic Ubuntu 24.04 LTS and 22.04 LTS kernels list none yet'.
  class: actions

### F9 Surface contradiction

#9 · 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november · "The bulletin gives no statement on exploitation of Xerox devices (summary and body); sourcing_note: 'it gives no CVSS score ... gives no statement on exploitation of Xerox devices'; cves[].cvss: null"
  The source this fire added to sources[] (Xerox XRX26-022, 2026-12-10) says 'Known Exploitation: Publicly disclosed; exploitation against PHP web servers publicly reported. Not detected on Xerox devices', 'Xerox is not aware of any malicious use of the vulnerabilities described in this bulletin against Xerox products', and 'CVSSv4 Base Score 9.2 (each CVE)', Xerox severity Critical. XRX26-016 v6 indeed carries none of these, so the limitation is true only of XRX26-016, but the entry now cites a Xerox bulletin that contradicts it, and the new section omits these facts (genuine delta: Xerox's own exploitation statement and score). Fix: add a sentence to the update section, scope the summary/body/sourcing_note limitation to XRX26-016, and set cves[].cvss to 9.2 (CVSS v4, Xerox-adopted from the PHP project) or say why null.
  class: exploitation

### F11 Editorial / less-is-more flags

#10 · 2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart · claim 7431daf52a · "(low confidence) PLUME CASTLE: NetScaler bootkit survives upgrades; stolen ASP.NET keys and a SharePoint zero-day outlast patching"
  (low confidence) Headline lumps the SharePoint zero-day with persistence that 'outlasts patching', but CVE-2026-56164 has a vendor fix (MSRC, released 2026-07-14, patch-available in cves[]); GTIG's point is that the actor used the zero-day to return to servers it had already compromised and patched. Consider 'a SharePoint zero-day reopened access to patched servers'.
  class: scope

### Verdict

NEEDS_FIXES (truth: 7, editorial: 1, advisory: 2)

Coverage: no missed angle found (whole-run checks 19 and 20 belong to shard s1)
Claims: 52 in scope, 52 with a verdict row (F3 4, F4 4, ok 44)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart
  claim_id: ce8413e040
  url_or_quote: "GTIG says to rebuild a compromised appliance from trusted media and to rotate ASP.NET machine keys twice across all nodes after evicting the implant"
  summary: "The GTIG post attributes the rebuild guidance to NetScaler and scopes it by platform: 'NetScaler recommends following its incident response guidance in CTX694799 ... rebuild rather than attempting to clean the appliance in place: Virtual appliances (VPX): Destroy the compromised virtual machine ... deploy a fresh VPX instance from trusted installation media ... Multi-tenant appliances (SDX): Perform an SDX factory reset ... Physical appliances (MPX): ... engage NetScaler Support for recovery assistance.' Only the key-rotation-twice step is GTIG's own. Fix: attribute the rebuild step to NetScaler's guidance relayed by GTIG and say it is rebuild from trusted media for VPX, factory reset for SDX, NetScaler Support for MPX."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart
  claim_id: 1358b3da42
  url_or_quote: "On every internet-facing NetScaler ADC and Gateway, audit the configuration file and its backups ... where either is found, rebuild from trusted media instead of upgrading."
  summary: "Same GTIG passage: trusted-media rebuild is the VPX path only; SDX is 'a factory reset, which clears the bootkit, then redeploy patched VPX instances' and MPX is 'engage NetScaler Support for recovery assistance' because self-service resets and upgrades do not reliably clear the loader. As written the action is not executable on physical MPX or SDX appliances. Fix: 'rebuild (VPX: fresh instance from trusted media; SDX: factory reset and redeploy; MPX: engage NetScaler Support) instead of upgrading'."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart
  claim_id: 5a3e8b407f
  url_or_quote: "(low confidence) Detection: GTIG's guidance names these telemetry classes ... Network: outbound SMB, WinRM and RPC from `w3wp.exe`."
  summary: "(low confidence) The page lists this under 'Restrict Web-Tier Lateral Egress: Block IIS worker processes (`w3wp.exe`) on SharePoint and StoreFront servers from initiating outbound connections over SMB (TCP port 445), WinRM (TCP ports 5985 and 5986), and RPC (TCP port 135) ... unless explicitly required', a prevention control, not a named telemetry class. Say 'GTIG recommends blocking, so such connections from w3wp.exe are worth alerting on' or move it out of the detection list."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root
  claim_id: 25df4b0d6c
  url_or_quote: "Ubuntu, as of 2026-12-10, lists fixed kernels for 26.04 LTS and 26.10 only"
  summary: "Ubuntu's page (Last updated 10 December 2026, read fresh) lists fixed kernels for 24.04 LTS noble too: 'linux-aws-7.0 | 24.04 LTS noble | Fixed in 7.0.0-1021.22~24.04.1', 'linux-azure-fde-7.0 ... Fixed in 7.0.0-1023.23~24.04.1', 'linux-gcp-7.0 ... Fixed in 7.0.0-1021.23~24.04.1', 'linux-oracle-7.0 ... Fixed in 7.0.0-1020.24~24.04.1'. Only the generic `linux` package is vulnerable (work in progress) on 24.04 LTS and 22.04 LTS. Fix: scope to 'for the main linux package' and name the four 24.04 cloud 7.0 flavours, or drop 'only'."
- code: F4
  category: hallucinated-fact
  class: scope
  entry: 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root
  claim_id: 58694d836f
  url_or_quote: "No fixed kernel is listed for 24.04 LTS or 22.04 LTS yet, so the TCP 2049 restriction stays in place on NFS servers running them."
  summary: "Uncited and contradicted for 24.04 LTS by Ubuntu's page: linux-aws-7.0, linux-azure-fde-7.0, linux-gcp-7.0 and linux-oracle-7.0 each show '24.04 LTS noble | Fixed in 7.0.0-10xx...~24.04.1'. 22.04 LTS has no fixed row. Fix: 'No fixed generic linux kernel is listed for 24.04 LTS or 22.04 LTS yet', and cite Ubuntu."
- code: F4
  category: hallucinated-fact
  class: scope
  entry: 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root
  claim_id: d3105be18b
  url_or_quote: "NFS2ROOT: Linux nfsd pre-auth heap overflow, root shell claimed; no Ubuntu 24.04 or 22.04 kernel yet; limit TCP 2049"
  summary: "Headline repeats the same overstatement: Ubuntu's page lists fixed 24.04 LTS kernels for the cloud 7.0 flavours (linux-aws-7.0, linux-azure-fde-7.0, linux-gcp-7.0, linux-oracle-7.0). Narrow to 'no fixed generic Ubuntu 24.04 or 22.04 kernel yet'."
- code: F4
  category: hallucinated-fact
  class: scope
  entry: 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root
  claim_id: a486fd9238
  url_or_quote: "as of 2026-12-10 Ubuntu lists fixed kernels for 26.04 LTS and 26.10 only, with 24.04 LTS and 22.04 LTS marked vulnerable, work in progress"
  summary: "Summary: 'only' is contradicted by Ubuntu's page, which marks 24.04 LTS noble 'Fixed in 7.0.0-1021.22~24.04.1' (linux-aws-7.0) and three other 7.0 cloud flavours; the generic `linux` package is the one marked 'Vulnerable work in progress'. Scope the sentence to the generic kernel package."
- code: F4
  category: hallucinated-fact
  class: actions
  entry: 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root
  claim_id: 9f279dcb3f
  url_or_quote: "Ubuntu 26.04 LTS and 26.10; Ubuntu 24.04 LTS and 22.04 LTS list none yet"
  summary: "actions[0]: Ubuntu 24.04 LTS lists fixed kernels in linux-aws-7.0, linux-azure-fde-7.0, linux-gcp-7.0 and linux-oracle-7.0 ('24.04 LTS noble | Fixed in ...~24.04.1'); only 22.04 LTS lists none. Say 'the generic Ubuntu 24.04 LTS and 22.04 LTS kernels list none yet'."
- code: F9
  category: surface-contradiction
  class: exploitation
  entry: 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november
  url_or_quote: "The bulletin gives no statement on exploitation of Xerox devices (summary and body); sourcing_note: 'it gives no CVSS score ... gives no statement on exploitation of Xerox devices'; cves[].cvss: null"
  summary: "The source this fire added to sources[] (Xerox XRX26-022, 2026-12-10) says 'Known Exploitation: Publicly disclosed; exploitation against PHP web servers publicly reported. Not detected on Xerox devices', 'Xerox is not aware of any malicious use of the vulnerabilities described in this bulletin against Xerox products', and 'CVSSv4 Base Score 9.2 (each CVE)', Xerox severity Critical. XRX26-016 v6 indeed carries none of these, so the limitation is true only of XRX26-016, but the entry now cites a Xerox bulletin that contradicts it, and the new section omits these facts (genuine delta: Xerox's own exploitation statement and score). Fix: add a sentence to the update section, scope the summary/body/sourcing_note limitation to XRX26-016, and set cves[].cvss to 9.2 (CVSS v4, Xerox-adopted from the PHP project) or say why null."
- code: F11
  category: editorial-advisory
  class: scope
  entry: 2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart
  claim_id: 7431daf52a
  url_or_quote: "(low confidence) PLUME CASTLE: NetScaler bootkit survives upgrades; stolen ASP.NET keys and a SharePoint zero-day outlast patching"
  summary: "(low confidence) Headline lumps the SharePoint zero-day with persistence that 'outlasts patching', but CVE-2026-56164 has a vendor fix (MSRC, released 2026-07-14, patch-available in cves[]); GTIG's point is that the actor used the zero-day to return to servers it had already compromised and patched. Consider 'a SharePoint zero-day reopened access to patched servers'."
```

## Retro

The Ubuntu CVE page lists 170+ package rows; a per-release-only grep misses flavour packages, so the scope passage for Ubuntu claims should point at the whole Status table, not the first linux rows.
The XRX26-022 PDF cache is one JSON string; a scope passage for a newly added source should surface its severity/exploitation sections (the entry's own limitation statements are not claims in scope, so a stale sourcing_note only shows by reading the review file).
none beyond the above
