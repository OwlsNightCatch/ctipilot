# DR1 deep read — run 2026-12-02T0355Z-intel

Bodies are in `work/2026-12-02T0355Z-intel/bodies/`. Quote lines use the form `Q <file> | <quote>`; every one was machine-checked as a contiguous substring of the named file (script result at the end). Transport: all `extract` (trafilatura-direct) except turnitin.1 and turnitin.2 (jina-served after the direct rung failed, markdown output). HPE CSAF .txt files are HARD-WRAPPED at about 65 characters, so a quote that spans a line break will not `grep -F`; the quotes below stay inside one line.

---------------------------------------------------------------------------
## 1. hpe-cop — HPESBNW05189 (files hpe-cop.1.txt) and HPESBNW05199 (hpe-cop.2.txt)

### 1a. HPESBNW05189 header and product facts (as stated)
- Advisory ID HPESBNW05189; Publication Date 2026-Dec-1; Status FINAL; Last Updated 2026-Dec-1; Severity Critical; Revision 1 (initial release only). PGP-clearsigned text.
- Title: "Multiple Vulnerabilities in HPE Networking Central On-Premises (COP)".
- Affected: HPE Networking Central On-Premises (COP) 2.5.8.12 and below. Nothing else listed. "Unaffected Products" section: any other HPE Networking products and software versions not specifically listed are not affected (so COP 3.0.x is outside this bulletin by that clause).
- Fixed: COP 2.5.8.13 and above, from the HPE Networking Support Portal (networkingsupport.hpe.com).
- EoM/EoS note: EoM versions presumed affected but not covered; EoS versions not assessed and "should be considered potentially impacted".
- Workaround (no config-specific mitigation): restrict CLI and web management interfaces to a dedicated layer 2 segment/VLAN and/or firewall policy at layer 3 and above, with accounting controls.
- Exploitation statement: found through internal HPE research; as of 2026-Dec-1 HPE not aware of public discussion or exploit code; customers "strongly urged to patch".
- Acknowledgements for every CVE: "Internal security research (HPE Networking)". Internal refs VULN-1553 to VULN-1575.
- CVSS: only CVSS v3.1 is given, one score per CVE, no CVSS 4.0, no separate CNA-vs-discloser score. The advisory does not say who the CNA is.

### 1b. All 21 CVEs (score, vector, class, one line as the advisory words it)
Unauth/net = PR:N and AV:N. All CVSS v3.1. "Label" = the Severity word printed in the advisory.

| CVE | CVSS 3.1 | Vector | Label | Auth / reach | Description |
|---|---|---|---|---|---|
| CVE-2026-137285 | 10.0 | AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:H | Critical | unauth, network | Hard-coded credentials; unauthenticated attacker with network access can log in to the appliance over SSH and gain full administrative control (VULN-1553) |
| CVE-2026-137286 | 10.0 | AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:N | Critical | unauth, network | Hard-coded credentials; unauthenticated remote attacker can obtain and/or modify sensitive information (VULN-1570) |
| CVE-2026-137287 | 9.9 | AV:N/AC:L/PR:L/UI:N/S:C/C:H/I:H/A:H | Critical | low-priv auth | Privilege escalation in the API layer to administrative access (VULN-1558) |
| CVE-2026-137288 | 9.9 | AV:N/AC:L/PR:L/UI:N/S:C/C:H/I:H/A:L | High (label) | low-priv auth | Command injection (plural); access to "an internal service", view/modify its information, disrupt the service (VULN-1559) |
| CVE-2026-137289 | 9.8 | AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H | Critical | unauth, network | Insecure deserialization (plural) in an API endpoint; circumvent authentication; access to sensitive information and resources on the system and adjacent hosts (VULN-1574, VULN-1575) |
| CVE-2026-137290 | 9.6 | AV:N/AC:L/PR:L/UI:N/S:C/C:H/I:H/A:N | Critical | low-priv auth | SSRF in the API; obtain and/or modify sensitive information (VULN-1557) |
| CVE-2026-137291 | 9.3 | AV:N/AC:L/PR:N/UI:N/S:C/C:L/I:H/A:N | Critical | unauth, network | API authentication bypass; unauthorized read-write access to sensitive system information (VULN-1571) |
| CVE-2026-137292 | 9.3 | AV:N/AC:L/PR:N/UI:R/S:C/C:H/I:H/A:N | Critical | unauth, user interaction | CSRF in the web-based management interface; actions on behalf of an authenticated user "when certain preconditions are met" (VULN-1572) |
| CVE-2026-137293 | 9.3 | AV:N/AC:L/PR:N/UI:N/S:C/C:L/I:H/A:N | High (label) | unauth, network | API authentication bypass; send arbitrary email messages on behalf of the affected system (VULN-1560) |
| CVE-2026-137294 | 9.1 | AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:N | Critical | unauth, network | Hard-coded credentials "in On-Premises deployments"; unauthorized access to the affected system (VULN-1555) |
| CVE-2026-137295 | 9.1 | AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:N | Critical | unauth, network | Broken authentication (plural) in the affected interface; can modify the configuration of managed devices (VULN-1568, VULN-1569) |
| CVE-2026-137296 | 9.0 | AV:N/AC:H/PR:N/UI:N/S:C/C:H/I:H/A:H | Critical | unauth, network, high complexity | API authentication bypass; unauthorized access to the affected system (VULN-1563) |
| CVE-2026-137297 | 8.3 | AV:A/AC:H/PR:N/UI:N/S:C/C:H/I:H/A:H | High | SEE CONFLICT BELOW | Command injection (plural) in the API endpoint; arbitrary commands on the underlying host with elevated privileges (VULN-1564) |
| CVE-2026-137298 | 7.7 | AV:N/AC:L/PR:L/UI:N/S:C/C:H/I:N/A:N | High | low-priv auth | Prototype pollution in the API; read device configuration (VULN-1561) |
| CVE-2026-137299 | 7.5 | AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N | High | unauth, network | Query string injection in the API; unauthorized read of sensitive information (VULN-1554) |
| CVE-2026-137300 | 7.3 | AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:L/A:L | High | unauth, network | Authentication bypass in the session handler (VULN-1556) |
| CVE-2026-137301 | 7.3 | AV:N/AC:L/PR:L/UI:R/S:U/C:H/I:H/A:N | High | low-priv auth, user interaction | Stored XSS in the web management interface, "when certain preconditions are met" (VULN-1567) |
| CVE-2026-137302 | 7.1 | AV:N/AC:L/PR:N/UI:R/S:U/C:L/I:H/A:N | High | unauth, user interaction | CSRF in the web interface, "when certain preconditions are met" (VULN-1562) |
| CVE-2026-137303 | 7.1 | AV:N/AC:H/PR:L/UI:N/S:C/C:N/I:H/A:L | High | low-priv auth, high complexity | Path traversal to arbitrary file overwrite in the API, possibly denial of service (VULN-1566) |
| CVE-2026-137304 | 7.1 | AV:N/AC:L/PR:N/UI:R/S:U/C:N/I:H/A:L | High | unauth, user interaction | CSRF in the web management interface; unauthorized configuration changes for certain managed devices (VULN-1573) |
| CVE-2026-95799 | 6.1 | AV:A/AC:L/PR:N/UI:N/S:C/C:N/I:L/A:L | Medium | unauth, ADJACENT | Limited path traversal in the API; create or overwrite files in an ephemeral directory (VULN-1565) |

Counts from the vectors: 21 CVEs. Twelve score 9.0 to 10.0 (137285 to 137296). Of those twelve, nine are PR:N (137285, 137286, 137289, 137291, 137292, 137293, 137294, 137295, 137296) and three are PR:L (137287, 137288, 137290). Ten CVEs are PR:N/AV:N/UI:N (137285, 137286, 137289, 137291, 137293, 137294, 137295, 137296, 137299, 137300). Three more are PR:N but need user interaction (137292, 137302, 137304). Six need a low-privilege login (137287, 137288, 137290, 137298, 137301, 137303). Two are adjacent-network (137297, 95799).

Quotes (HPESBNW05189):
Q hpe-cop.1.txt | HPE Networking Central On-Premises (COP) 2.5.8.12 and below
Q hpe-cop.1.txt | HPE Networking Central On-Premises (COP) 2.5.8.13 and above
Q hpe-cop.1.txt | Hard-coded credentials in HPE Networking Central On-Premises
Q hpe-cop.1.txt | could allow an unauthenticated attacker with network access
Q hpe-cop.1.txt | to log in to the appliance over SSH. Successful exploitation
Q hpe-cop.1.txt | CVSS v3.1 Vector: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:H
Q hpe-cop.1.txt | this advisory, HPE Networking is not aware of any public discussion
Q hpe-cop.1.txt | Customers are strongly urged to patch their instances due to the
Q hpe-cop.1.txt | dedicated layer 2 segment/VLAN and/or controlled by firewall
Q hpe-cop.1.txt | Any other HPE Networking products and software versions not

### 1c. Where S1 is wrong, overstated or unsupported (HPESBNW05189)
1. CVE-2026-137297: S1 lists it among "unauthenticated, network-reachable classes" and calls it "an unauthenticated API command injection (8.3)". The source contradicts itself. Title: "Unauthenticated Command Injection Vulnerabilities in the API Endpoint". Description: "a remote low-privilege authenticated attacker". Vector: AV:A/AC:H/PR:N (adjacent, high complexity, no privileges). Do not state it as unauthenticated-network; report the three-way inconsistency.
   Q hpe-cop.1.txt | Unauthenticated Command Injection Vulnerabilities in the API Endpoint
   Q hpe-cop.1.txt | low-privilege authenticated attacker to perform actions on the
   Q hpe-cop.1.txt | CVSS v3.1 Vector: CVSS:3.1/AV:A/AC:H/PR:N/UI:N/S:C/C:H/I:H/A:H
2. "HPE is the CNA for these CVEs" (S1 extended_notes) is not in the advisory; unsupported from this source.
3. S1's "unauthenticated" list mixes in CVE-2026-137292 (needs UI:R and "certain preconditions") and mentions 137296 (AC:H). Both are PR:N but neither is a plain unauthenticated one-shot; CVE-2026-95799 is adjacent only.
4. Severity labels do not follow the scores: CVE-2026-137288 (9.9) and CVE-2026-137293 (9.3) are labelled "High", not "Critical". Use the score, not the label, when ranking.
5. S1 says it is "Not stated by HPE: whether New Central On-Premises (CNXOP) shares the code". 05189 does state a position by exclusion: only 2.5.8.12 and below is listed and unlisted versions are "not affected". The COP 3.0.4.4-and-below build appears only in 05199 (nginx). S1's CNXOP/3.0.x linkage comes from HPESBNW05198, which I did not re-read (not in scope).
6. Everything else in S1's item (12 of 21 at 9.0+, fixed 2.5.8.13, no public exploit, L2/L3 workaround, the 137285 SSH-credential flaw at 10.0 and 137289 at 9.8) matches the source.

### 1d. What the advisory does NOT say
- No exploitation, no PoC, no actor, no KEV; explicitly "not aware of any public discussion or exploit code".
- Not which hard-coded credentials, which account, or whether the SSH service is reachable by default; nothing about default listeners or ports.
- No detection guidance, no IoC, no log names, no "how to check your version" instruction.
- No mitigation other than the segmentation workaround; no config switch that removes any of the CVEs.
- No statement on cloud-hosted Central (only COP is addressed in this bulletin).
- No CNA named; no CVSS 4.0; no per-CVE separation of "internal research" origin from any external reporter (all internal).
- Hard-coded-credential CVEs are three (137285, 137286, 137294); the advisory does not say whether one credential set underlies them.

### 1e. HPESBNW05199 (NGINX2Root, hpe-cop.2.txt) — exactly as stated
- Header: Advisory ID HPESBNW05199; CVE-2026-123007, CVE-2026-123633; Publication 2026-Dec-01; Status **Investigating**; Last Updated 2026-Dec-01; Severity HIGH; Revision 1. Not PGP-signed in this text file.
- Overview: "Vulnerabilities in the NGINX component when configured to use HTTP/2 can result in a complete system takeover."
- Details: one entry for both CVEs; CVSS v3.1 8.1, vector AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:H/A:H (internal reference PUBCVE-3); heap buffer overflow in HTTP/2 flow-control, typically ending in an NGINX worker segfault; code execution on systems with ASLR disabled or where the attacker can bypass ASLR. Acknowledgements and technical detail: refers to nginx2root.com.
- Affected products and builds:
  - Central On-Premises (COP): COP 2.5.8.13 and below; COP 3.0.4.4 and below. Resolution: **TBD** (no fixed build named).
  - Private 5G Management Dashboard: P5G Dashboard 1.25.2.2 and below. Resolution: **P5G Dashboard 1.25.2.3 and above**.
  - ArubaOS-CX (AOS-CX): only impacted if gNMI is enabled and port 9339 is reachable; gNMI is not enabled by default and must be explicitly set per VRF; only the 10.17 and 10.18 branches with the configuration enabled; 10.16 and below unaffected; customers urged to strictly control inbound port 9339. Resolution: **TBD** ("Impact should be limited and does not occur by default").
  - SD-WAN Orchestrator: "Orchestrator 9.7.0 and above"; "Orchestrator 9.6.0 and above only affected on IPv6, IPv4 is not affected" (the two lines overlap as printed; the natural reading is 9.7.0+ affected, 9.6.x IPv6 only, but HPE does not spell out the 9.6.x upper bound). Resolution for on-premises Orchestrators (private or public datacenter, self-managed): as admin run `sudo dnf --enablerepo=security update "nginx"` then `sudo systemctl restart nginx`; verify with `rpm -q nginx` and `dnf changelog nginx | grep -i CVE-2026-123007`; with no Internet access, download the combined Linux security RPM tarball from the Networking Support Portal and install the RPMs. No fixed Orchestrator version number; nothing is said about HPE-hosted Orchestrators.
- Under investigation: Central, CloudAuth, CloudGuest.
- Unaffected (explicit list): ClearPass; AOS-8 (Conductors, Controllers, Gateways) and Instant APs; AOS-10 (Conductors, Controllers, Gateways) and APs; Fabric Composer (AFC); ArubaOS-Switch (AOS-S); NetEdit; ALE; AirWave; Instant On (ION); Meridian; IOT; UXI; Edge-Connect (ECOS); Mist Cloud, Wireless/Wired Assurance, Location Services, Access Assurance, Premium Analytics, Mist APs, Mist Edge. Anything else "was not evaluated" and is out of scope.
- Exploitation statement: "HPE Networking is not aware of any public discussion or exploit code that targets the listed vulnerability on our products as of the release date"; technical details are public at nginx2root.com.
- Workaround: the same segment/VLAN/firewall wording as 05189.
- Note for the 05189/05199 relationship: 05199 lists COP 2.5.8.13 as still affected, so the 05189 fix build does not close the nginx flaws.

Quotes (HPESBNW05199):
Q hpe-cop.2.txt | Status: Investigating
Q hpe-cop.2.txt | use HTTP/2 can result in a complete system takeover.
Q hpe-cop.2.txt | Only impacted if gNMI is enabled and port 9339 is
Q hpe-cop.2.txt | reachable. gNMI is not enabled by default and must be
Q hpe-cop.2.txt | AOS-CX 10.16 and below branches are unaffected.
Q hpe-cop.2.txt | P5G Dashboard 1.25.2.3 and above
Q hpe-cop.2.txt | Orchestrator 9.6.0 and above   only affected on IPv6,
Q hpe-cop.2.txt | sudo dnf --enablerepo=security update "nginx"
Q hpe-cop.2.txt | HPE Networking is not aware of any public discussion or

### 1f. S1 vs 05199
S1's 05199 item matches the source on every build and condition I checked. Points to keep straight: status is "Investigating" (not final); COP fix is TBD (S1 says so); the Orchestrator row is ambiguous on 9.6.x; "9.6.0 and above only affected on IPv6" is HPE's wording; S1 `summary` omits that CloudAuth, CloudGuest and Central proper are "under investigation" only in passing (it mentions them); the SD-WAN Orchestrator remedy is OS-package based (dnf) rather than an HPE software version.

---------------------------------------------------------------------------
## 2. pplhost — Unit 42 (pplhost.1.txt), PoC README (pplhost.2.txt, raw README pplhost.4.txt), MSRC record (pplhost.3.msrc-cve-2024-26230.json.txt), repo listing (pplhost.5, pplhost.6)

### 2a. Article facts
- Title "Pushing the Boundaries of PPL: EDR Tampering via PPLhost"; authors Oriel Cochavi and Eli Birkan; Unit 42; dated 2026-12-01 (the credits section thanks Dan Yashnik).
- Prerequisite stated up front: PPL bypass "in the event of a compromised administrative account". Two techniques named BYOVSDLL and Custom Service Routine; PoC called PPLhost.
- Microsoft's position (as Unit 42 relays it): they shared findings with Microsoft; Microsoft "noted that because the techniques require admin rights, they do not cross a security servicing boundary". No CVE, no patch, no servicing plan is stated.
- Windows versions: the article names NO Windows version or build. It says only that the old tapisrv.dll was copied "to an updated machine". The PoC README says "for Windows 11", names tapisrv.dll build 22621.1702, and uses a "22H2" svchost.exe (README only, not the article).
- Not named: any EDR product that was terminated, any ITW use, any threat actor.

### 2b. Technique 1 — BYOVSDLL, step by step as behavior (article order)
1. Starting observation: svchost.exe can be launched as PPL; the Service Control Manager reads the registry value LaunchProtected to decide whether a service launches as PPL; setting LaunchProtected to 2 (PPL) configures PPL for a chosen service. Going through the SCM gives standard service initialization (alternative of creating a PPL process directly with WinAPI is mentioned and not used).
2. Any Microsoft-signed vulnerable service DLL that gives code execution can then be abused by an admin. Unit 42 uses the public Use-After-Free exploit for Windows Telephony Server (tapisrv.dll), CVE-2024-26230 (Wa1nut4 repo), modified to run shellcode instead of loading a DLL because unsigned DLLs cannot load into a PPL process.
3. An older vulnerable tapisrv.dll is copied to an updated machine. It was not seen as validly signed because it lacked an embedded signature; fixed by installing the signed catalog file from the older Windows installation.
4. Registry edits: ServiceDll pointed at the old DLL; ObjectName changed so the service runs as SYSTEM instead of NetworkService; SeDebugPrivilege added to RequiredPrivileges; LaunchProtected set to 2. Article: "After applying all of the changes — LaunchProtected, ServiceDll, ObjectName and RequiredPrivileges — we restarted the service and ran our exploit."
5. Result: shellcode runs as PPL; LSASS memory dump; termination of protected EDR processes.
README additions (pplhost.4.txt): the service is raised to "LocalSystem + SeDebug + PPL-WindowsLight"; exploit goes over `ncalrpc:tapsrvlpc`; commands `pplhost.exe terminate <process.exe>`, `suspend <process.exe>` (NtSuspendProcess from PPL), `dump_lsass` (MiniDumpWriteDump to System32\lsass.dmp), `--rerun`; "Both tools must be run from an elevated prompt."

### 2c. Technique 2 — Custom Service Routine, step by step
1. No downgrade of a vulnerable service. Service DLL entry point is normally the export ServiceMain; a service can be registered with a custom ServiceMain, and the ServiceMain parameters are passed through StartServiceW.
2. Any export in any PCA-signed DLL with a signature of `int argc, char *argv[]` (or similar) is a target.
3. svchost.exe contains a mitigation: if the process is PPL it cannot use a custom ServiceMain. Bypass: a bring-your-own-svchost approach, supplying an older svchost.exe that predates the mitigation; that binary has an embedded signature, so no catalog install is needed.
4. Target function: in werui.dll, an export that performs a full memory dump of a process and matches the signature.
5. Registry changes are shown only in figures (11, 12) that the text capture does not contain.
README additions: service `ImagePath` is a 22H2 svchost.exe (which still honours `Parameters\ServiceMain` under PPL); `ServiceDll` = in-box werui.dll; `ServiceMain` = `WerUIReportSilentProcessExit`; started as PPL-WindowsLight with argv that makes WER write a full minidump of an arbitrary PID; dumps land in `C:\WerSpeDump\`; `--cleanup` option; `python werui\poc_werui_oldsvchost.py --name lsass.exe --ppl` / `--pid <N> --ppl`.
Article note: "It might also be possible to find target functions or primitives that would achieve arbitrary shellcode execution inside the process."

### 2d. CVE-2024-26230: what it is and how Unit 42 uses it
- Role: it is NOT a new vulnerability and NOT claimed to be exploited in the wild. It is the pre-existing, already-patched bug that technique 1 re-introduces by downgrading tapisrv.dll. Unit 42 uses a public third-party exploit (github Wa1nut4/CVE-2024-26230) modified to run shellcode in the PPL host.
- MSRC record (fetched by `msrc cve`): "Windows Telephony Server Elevation of Privilege Vulnerability", released 2024-04-09 (2024-Apr), latest revision 2024-04-09, CWE-416 Use After Free, severity Important, CVSS 3.1 7.8 (`AV:L/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H`, base; temporal 6.8; vector source Microsoft; issuing CNA Microsoft), "Exploitation More Likely", `publiclyDisclosed: No`, `exploited: No` (as of the record's last revision), FAQ: attacker could gain SYSTEM privileges. The MSRC response I fetched lists no product table.
- So S3's `cves: [CVE-2024-26230]` is only the component bug. A reader could take it as "a CVE for the new techniques"; it is not. No CVE is assigned to BYOVSDLL or Custom Service Routine (Unit 42 cites none).

### 2e. Detection and mitigation the source gives (all of it)
- Mitigations: enable Credential Guard (LSAISO in VTL1 holds NTLM hashes and TGTs, "not saved in LSASS", so an LSASS memory read yields no credentials); "deploying detections for tools and techniques that target PPL processes".
- Detection bullets (verbatim list): "Modifying ServiceDll and other critical service settings"; "Starting svchost.exe from a suspicious path"; "Creating handles to sensitive processes".
- Article sentence on telemetry: "The technique of modifying sensitive settings of system services could generate suspicious telemetry." (technique 1 section only).
- Vendor claim: Cortex XDR and XSIAM "monitoring, detecting and blocking both suspicious service tampering and unauthorized runtime process operations" (Figures 14 and 15, not captured as text). Idira EPM is mentioned for least-privilege. Findings shared with the Cyber Threat Alliance.
- Not given: event IDs, Sysmon IDs, registry key paths in text, KQL/Sigma, named EDRs tested, build numbers where it fails.
- Mechanical inferences, NOT stated by Unit 42 (label as such if used): registry writes to the target service's key (LaunchProtected, ServiceDll, ObjectName, RequiredPrivileges, ImagePath, Parameters\ServiceMain); catalog installation for an older tapisrv.dll; service restart of Telephony; an svchost.exe image older than the OS build or outside the system directory; a SYSTEM service with SeDebugPrivilege running as PPL; process-access or handle requests to lsass.exe and EDR processes from a service host; dump files at System32\lsass.dmp or C:\WerSpeDump\ per the README. The README calls both primitives "driverless", i.e. no vulnerable-driver load is involved (so BYOVD driver-load telemetry is absent).

### 2f. Repo facts (GitHub contents API, pplhost.5/6)
Directory PPLhost/ holds README.md, build.bat, PPLhost/pplhost_loader.cpp and .rc, werui/poc_werui_oldsvchost.py and 22h2_svchost.blob, CVE-2024-26230/exp and CVE-2024-26230/old_tapisrv. Latest commits are dated 2026-11-30 (20:41 to 20:46 UTC), the day before the article. The PoC is therefore fully public, source and the older binaries included. (The tree page extract carried only the README.)

### 2g. Where S3 is wrong, overstated or unsupported
1. README date: S3 gives the PoC README a 2026-12-01 date; the repo commits are 2026-11-30 (the page itself carries none).
2. S3 `extended_notes` / `summary` are otherwise accurate on registry values, svchost mitigation, werui.dll, Credential Guard, and Microsoft's servicing statement.
3. S3 "no actor is named and none is reported using it" is correct by absence; the article has no ITW statement either way.
4. S3 lists CVE-2024-26230 in `cves`; see 2d (component bug, 2024 patch, not exploited per MSRC).
5. S3's detection discriminator ("PPL-flagged service plus a ServiceDll or svchost image older than the OS build or outside the system directory") is S3's inference, not Unit 42's.
6. S3 says the PoC "terminates protected EDR processes": the article says it "terminate[s] protected EDR processes" without naming a product.

### 2h. What the source does NOT say
No Windows build matrix; no statement that Microsoft will patch or has mitigated svchost/ServiceMain further; no ITW or actor use; no named EDR defeated; no event IDs; no statement on Windows 10 or Server; no statement on Credential Guard bypass; admin rights are a prerequisite throughout (Microsoft's reason for not servicing).

Quotes (pplhost):
Q pplhost.1.txt | We shared our findings with Microsoft, who noted that because the techniques require admin rights, they do not cross a
Q pplhost.1.txt | This means that by setting LaunchProtected to 2 (PPL), we can configure PPL for a chosen service.
Q pplhost.1.txt | We modified the exploit’s code to run shellcode instead of loading a DLL, as unsigned DLLs cannot be loaded into a PPL process.
Q pplhost.1.txt | After applying all of the changes — LaunchProtected, ServiceDll, ObjectName and RequiredPrivileges — we restarted the service and ran our exploit.
Q pplhost.1.txt | We discovered that a mitigation exists in svchost.exe that ensures that if a process is PPL, it cannot use a custom ServiceMain
Q pplhost.1.txt | To bypass this mitigation, we can employ a bring-your-own svchost approach, by providing an older binary that predates the mitigation.
Q pplhost.1.txt | The technique of modifying sensitive settings of system services could generate suspicious telemetry.
Q pplhost.1.txt | Starting svchost.exe from a suspicious path
Q pplhost.4.txt | Two driverless **Admin → PPL** primitives for Windows 11.
Q pplhost.4.txt | Both tools must be run from an **elevated** prompt.
Q pplhost.3.msrc-cve-2024-26230.json.txt | "cveTitle": "Windows Telephony Server Elevation of Privilege Vulnerability"

---------------------------------------------------------------------------
## 3. ms-ai-linux — Microsoft Security Blog, 2026-12-01 (ms-ai-linux.1.txt)

Title "Threat actors use AI-assisted framework to target Linux systems"; authors Sumith Maniath, Jeremiah Jasmin, Microsoft Security Research; dated 2026-12-01. Page names NO CVE and NO threat-actor designation for the ISP operator (the only "Storm-0940" text is inside a reference URL for an earlier ARTEX post). No confidence level words ("high/moderate/low confidence") are used anywhere; Microsoft uses "consistent with", "assesses", "could have", "strongly suggests", "likely".

### 3a. ISP intrusion (anchor case), in the source's order and with its timings
1. Overall: rapid, adaptive activity across Linux systems at an ISP "consistent with AI-assisted orchestration"; Microsoft linked infrastructure used in the operation to an instance of CyberStrikeAI. Everything "happened within a few hours, from the first recovered console contact to containment". The timings cover observed activity only, not preparation.
2. Initial execution: "gaining command execution through the custom PHP application" (how that access was obtained is not stated). First commands established host context, account, kernel, PHP restrictions and relevant application files, then focused on application components that handled database access, not broad host discovery.
3. Credential/database access: the operation read security configuration, routines used to decode stored credentials, and database connection settings, then "called the application's own database helper with recovered credentials and a service identifier and ran SQL". Credentials came from application configuration; the application's own code path reached a database on another host.
4. T+about 7 minutes (after the first recovered command): queried subscriber records (telephone numbers, account identifiers, names, addresses, connection locations, network identifiers of subscriber equipment); then checked populated fields and joined subscriber, service and device records into compact output.
5. In parallel: inspected a peer application's upload handler and reused the discovered path to place PHP shells on three peer servers "within 13 minutes". Collection and lateral expansion overlapped.
6. Tooling: checked runtime restrictions and available libraries; created discovery helpers; revised a database probe's packet handling, timeout and output limits; tested a custom network-management client against a simulated local reply; helpers to shorten diagnostics, format query results, change remote-command request encoding. Native executables were staged on peer servers and launched shortly after related requests.
7. Internal discovery: replaced a parser (case, spacing, multiple addresses), probed the host list, reused another foothold's results, queried database roles, privileges and runtime capabilities.
8. Communications: when two peers could not connect directly to an external destination, another peer with working connectivity was configured as an internal relay and the affected hosts redirected through it "within minutes"; native executables contacted local listeners rather than public addresses ("hunts limited to binaries making direct internet connections could miss the activity"). Microsoft: the blocker "could not have been anticipated or scripted in advance", so the speed of diagnosis and workaround "strongly suggests AI-assisted orchestration".
9. Not economical: repeated host-identification checks, similar discovery across machines, overlapping relay configurations, continued probing after a path worked, multiple listeners to the same external destination; Microsoft says telemetry does not explain the duplication.

### 3b. CyberStrikeAI to ARTEX / "Hounded" linkage, exactly as worded
- Evidence: "compromised hosts communicated with" an IP address (not reproduced here); "When Microsoft analyzed the incident, the web interface at this address and its associated domain ... was a CyberStrikeAI console." Microsoft: this "links the operation to a threat actor–controlled CyberStrikeAI instance, though it doesn't show how each action was performed or how work was divided between the operator and AI capabilities."
- CyberStrikeAI is described as an AI-native platform "built for authorized penetration testing", self-hostable, operated through a web console, documented with agent planning, tool execution, multi-agent workflows, web-shell management and C2 functions.
- ARTEX: "Within the past month, the operator replaced the CyberStrikeAI console on the same infrastructure with a modified version of ARTEX, rebranded as 'Hounded.' Because ARTEX has been used by multiple unrelated actors, this change does not by itself link the operation to previously reported ARTEX activity."
- Reading: the console-to-operation link is stated as a fact by Microsoft (infrastructure link); the later swap to a modified ARTEX is an observation about the same infrastructure; any link to earlier ARTEX campaigns (including the Storm-0940 post in the references) is explicitly NOT made. Microsoft names no confidence level.

### 3c. The seven further cases (Table 2) — sector, foothold, behavior
All seven: "common task-ID naming pattern and similar shell command patterns as the ISP intrusion"; Microsoft "could not link them to a known AI console or framework or determine whether a single operator was involved"; "no shared infrastructure has been identified"; "These are not confirmed CyberStrikeAI operations or one campaign." Countries are not named for any case. Evidence wording on AI involvement: the lead paragraph says Microsoft "assesses that these intrusions were driven by AI-enabled offensive tooling"; the body says "likely also driven" (the lead is stronger than the body).
1. Government organization (enterprise application and identity infrastructure): WebLogic-origin command execution, then remote-administration and authentication-relay activity; a successful network logon was recorded from the relay host using a domain-controller machine account; Microsoft: the logon "does not establish certificate issuance, certificate use, or domain takeover".
2. Retail organization (integration and ERP): two Talend integration servers; dense burst of credential and configuration commands; gift-card data queries; access to a resource-planning host; output sent to public webhook/notification services.
3. Telecommunications and payments provider (web applications and databases): nodeJS application-based command execution; successive corrected variants of a custom database client; repeated scheduled-task changes; detached agent; interactive reverse shell; reads of application, database, orchestration and privileged-user credential material.
4. National Rail Transport Provider (content-management servers): shell access on compromised CMS servers; collected application configurations, cryptographic keys, local credential data; commands on additional hosts via authenticated application interfaces; requested cloud-role and directory-service credentials; tested database authentication; tried to retrieve cached application credentials and authorization tokens; probed booking and travel services.
5. Business school (CMS and database applications): existing PHP-based execution; enumerated application, database, SAML and local service configuration; searched for credentials, sessions, keys, certificates; redirected background-search results into an upload directory; tested web-accessible paths; assessed privilege and persistence; PHP scripts could change a website administrator account, modify executable snippet and option state, remove artifacts, invalidate sessions.
6. University (web application and identity material): accessed credential files, sessions, keys, certificates; placed implants in multiple upload locations; burst of privilege and configuration checks.
7. Shared hosting provider (hosting backups): selected password, authentication and signing-key material extracted from hosting backups and streamed through an existing application path without separate staging.
Initial footholds as Table 3 summarizes them: shells spawned by PHP-FPM, PHP-CGI, WebLogic, Talend and Next.js. The ATT&CK list maps initial access to T1190 for "PHP, WebLogic, Talend, and Next.js application execution paths". No vulnerability, product version or CVE is given for any foothold.

### 3d. Microsoft's guidance, near-verbatim
Mitigation bullets (all quoted from the page): reduce application exposure (inventory/patch internet-facing apps and dependencies; restrict admin interfaces to trusted management networks; remove unneeded internet-reachable features; block unauthorized file uploads and code changes; disable PHP functions that can run shell commands where the app allows); limit privileges and downstream trust (least-privileged service accounts; database listeners accept connections only from needed application hosts and accounts); protect credentials, keys and sessions (no secrets in config files, shell histories, backups readable by the app account; secrets manager; key-based SSH, disable password logins; monitor authorized_keys, sudoers, crontab changes; after compromise rotate database and service credentials, replace SSH keys, revoke tokens and sessions; SSO/directory accounts sharing exposed credentials: review sign-ins and reset; "Removing a shell does not invalidate access material that was already exposed"); constrain and monitor network paths (restrict outbound to approved destinations; "alert when a server starts forwarding traffic for its peers, opens unexpected listeners or rapidly probes the internal network"); watch for adaptive high-tempo behavior (bursts of distinct commands, retries with small changes, routes reconfigured after connection failures; default user agents such as curl, wget, Python HTTP clients may help but can be changed quickly); investigate related activity across systems in Defender XDR (first alert "may not reflect the earliest or most significant activity"); deception (honeypots, decoy credentials, decoy hosts, tarpits, "fake wins"; Sentinel Deception); contain, investigate and recover in parallel (check upload directories, deployed code, scheduled tasks, authorized keys, stored snippets, plugin settings, account changes, listeners, background processes; "Deleting one shell or script does not establish recovery").
Defender for Endpoint alert names in Table 3: Potential automated attack activity; Suspicious shell execution from PHP application; Suspicious process executed by a network service; Possible Web Server compromise activity; Suspicious processes indicative of a web shell; Suspicious piped command launched; Obfuscated command line was launched; Potential human-operated malicious activity; Enumeration of files with sensitive data; Suspicious access of sensitive files; Elevation of privilege exploit of known vulnerability; SSH key addition; Executable permission added to file or directory; Possible reverse shell; Suspicious file or content ingress; Remote exfiltration activity; Suspicious path deletion. Microsoft: "coverage varied, and several first alerts arrived after the operation had started."
Five advanced-hunting recipes (Defender XDR tables, thresholds to be tuned): (1) application runtimes (php*, java, node, httpd, apache2, nginx) as initiating process or parent spawning sh/bash/dash/zsh with echo-label lines starting `===`, `###` or `---`, at least five matching batches per host and runtime in a 15-minute window; (2) at least 20 distinct command lines per host in a one-minute window with PHP, Java or Node.js as initiating process or parent; (3) command lines combining cat/grep/find/head/tar with credential or key file names (.env, db.inc, credentials.php, wp-config.php, SerializedSystemIni.dat, authorized_keys, id_rsa, .netrc, DB_PASSWORD, mysql.sql-auth.json, proftpdpasswd) from php, java, node, sh or bash; (4) Linux curl uploads to the ntfy notification service with `--data-binary @`; (5) command lines referencing ntlmrelayx, printerbug, petitpotam, certfnsh.asp, --adcs or certipy. Security Copilot promptbooks are mentioned (not detection content).
ATT&CK list on the page: T1190, T1059.004, T1505.003, T1098.004, T1053.003, T1548.003, T1068, T1070.004, T1518.001, T1552.001, T1552.004, T1003.008, T1187, T1557.001, T1649 (AD CS with the DomainController template), T1082, T1083, T1046, T1021.004, T1570, T1005, T1213, T1090.001, T1105, T1041, T1567.004. IOC table (ISP case): two IPs, one domain, one SHA-256 for a PHP web shell; not carried.

### 3e. Where S3 is wrong, overstated or unsupported
1. S3 `summary`: "Microsoft ... assesses only that AI orchestration could shorten the retry loop". Too weak: Microsoft also says the ISP activity is "consistent with AI-assisted orchestration", that it "assesses that AI capabilities assisted portions of the operation", and that the relay reroute "strongly suggests AI-assisted orchestration". It also says the evidence "does not establish complete autonomy or a continuous end-to-end command-and-control session" (S3 has this part right).
2. S3 says the seven cases "were likely also driven": the body says that; the lead paragraph says "assesses that these intrusions were driven". Carry the hedge ("likely") and note the lead is stronger.
3. S3 title lists "(government, rail, telecom, universities)": the seven are government, retail, telecom/payments, national rail, business school, university, shared hosting; there is one university plus one business school.
4. S3's `techniques` include T1557.001 and T1649: the page lists them, but the source does not say which of the eight cases they belong to; state them as case-set level, not ISP-specific. T1187 (printerbug coercion) also unattributed to a case.
5. S3 relation `tool:hounded -> tool:artex` is fine as "modified version of ARTEX, rebranded"; but no actor-to-actor link exists.
6. S3 "uploaded PHP shells to three peer servers within 13 minutes": the lead ties both the 7-minute and 13-minute marks to the first recovered command; the body says the shell upload ran "in parallel". Fine as stated.

### 3f. What the source does NOT say
No CVE or product version for any foothold; no ISP name, country or size; no count of subscriber records or confirmation of exfiltration volume (output returned through HTTP responses is only an ATT&CK mapping); no threat-actor designation or nation-state attribution for the ISP operator; no confidence levels; no statement that the seven cases share infrastructure or an operator; no statement that a CyberStrikeAI or ARTEX console was seen in the seven; no Swiss or European victim; no patch or vendor advisory. Government and rail cases are unnamed and their countries unstated.

Quotes (ms-ai-linux):
Q ms-ai-linux.1.txt | Microsoft investigated an intrusion at an internet service provider where rapid, adaptive activity across Linux systems was consistent with AI-assisted orchestration.
Q ms-ai-linux.1.txt | About seven minutes after the first recovered command, the operation queried subscriber records; within 13 minutes, it uploaded PHP shells to three peer servers, and it later configured an internal relay after direct outbound connections failed.
Q ms-ai-linux.1.txt | the evidence does not establish complete autonomy or a continuous end-to-end command-and-control session.
Q ms-ai-linux.1.txt | Within the past month, the operator replaced the CyberStrikeAI console on the same infrastructure with a modified version of ARTEX, rebranded as “Hounded.” Because ARTEX has been used by multiple unrelated actors, this change does not by itself link the operation to previously reported ARTEX activity.
Q ms-ai-linux.1.txt | These are not confirmed CyberStrikeAI operations or one campaign.
Q ms-ai-linux.1.txt | Microsoft could not link them to a known AI console or framework or determine whether a single operator was involved.
Q ms-ai-linux.1.txt | Native executables contacted local listeners rather than public addresses, meaning hunts limited to binaries making direct internet connections could miss the activity.
Q ms-ai-linux.1.txt | Removing a shell does not invalidate access material that was already exposed.

---------------------------------------------------------------------------
## 4. pxecute — CVE-2026-97631 (pxecute.1 Google, .2 Anthropic, .3 TianoCore extract, .7 GHSA page text, .6 PR API, .4 Supermicro, .8 Supermicro raw HTML)

### 4a. CVSS (CNA vs discloser)
- TianoCore GHSA-99cj-7hg9-mp4m (published "Oct 22, 2026" per the page, publisher jkmathews): Severity Critical **9.5**, CVSS v4 base `CVSS:4.0/AV:N/AC:L/AT:P/PR:N/UI:N/VC:H/VI:H/VA:H/SC:H/SI:H/SA:H` (Attack Requirements: Present). at least CWE-120 and CWE-131 shown on the page (Google also cites CWE-787 and CWE-122 for the two bugs). CVE ID on the advisory: CVE-2026-97631. The CNA is not stated on any page I read (the cve.org record was not fetched).
- Supermicro: "Critical (9.5)" with the identical vector.
- Anthropic: "TianoCore ... rates the flaw 9.5 out of 10 under CVSS 4.0." Google: only says the upstream advisory scores it network-reachable (AV:N). Neither Google nor Anthropic assigns its own score. No CVSS 3.x anywhere. So: one score, 9.5, from the project's own advisory, repeated by Supermicro.
- The GHSA metadata still reads "Affected versions: EDK II master as of 2026-09-14" and "Patched versions: Not patched currently" at my fetch on 2026-12-02, although PR #13302 merged on 2026-10-15 (API: merged_at 2026-10-15T00:09:15Z, created 2026-10-14T03:43:57Z, opened by mdkinney; title "NetworkPkg/UefiPxeBcDxe: Fix ICMP buffer overflow in IPv4/IPv6 handle (CVE-2026-97631)").

### 4b. Affected component and mechanics (as stated)
- EDK II NetworkPkg/UefiPxeBcDxe, handlers PxeBcIcmpErrorDpcHandle (IPv4) and PxeBcIcmp6ErrorDpcHandle (IPv6); copy loop into fixed 504-byte Mode.IcmpError; two bugs: copies (running total minus 504) instead of remaining space (CWE-131/787) and advances the destination by the running total instead of the fragment length (CWE-122). Google: code dates from April 2008 (IPv4) and was duplicated for IPv6 in November 2010; 840 bytes past the start of the field sit the driver's timer and packet-completion event pointers; the corrupted event is dispatched on the next packet or timer tick via a forged event structure with a 4-byte signature; pre-boot code runs at full privilege with no ASLR, so heap layout is deterministic per firmware build. GHSA names CoreSignalEvent().
- Anthropic: present "in every EDK II release until the patch was merged"; related projects inherit it (Project Mu, OVMF, Arm and DPU forks). Google: older pre-2018 forks should also check the legacy PXE driver copy under MdeModulePkg, which carried the original IPv4 bug.
- Exposure window: from the moment the firmware gets its address until the boot program stops using PXE, "typically seconds to a few minutes per boot" (Anthropic); the listener exists only during a PXE network boot; once the OS or hypervisor exits UEFI boot services the code is inert (Google).

### 4c. Exposure tiers (Google, verbatim headings)
- Not exposed: local-disk boot with PXE disabled (or ordered behind healthy local media); UEFI HTTP(S) Boot (separate code path); LinuxBoot.
- Conditionally exposed: local-disk machines with PXE enabled lower in the boot order, reachable during bare-metal provisioning, scheduled re-imaging, or unplanned boot fall-through.
- Directly exposed: bare-metal infrastructure, HPC clusters, data centers that provision or recycle hosts by automated PXE boot; diskless workstation fleets in universities, labs, hospitals, retail.
- Google Cloud: standard Compute Engine VMs "do not boot over external PXE networks and require no customer action"; Anthropic: VMs that network-boot with OVMF are exposed to anything that can reach their virtual network.

### 4d. Attacker precondition
- Unauthenticated; must deliver a unicast ICMP/ICMPv6 error addressed to the booting client while it PXE-boots. Does not need to control the DHCP or TFTP server (Google).
- Reach: GHSA: "from any network distance". Google: routers forward ICMP unreachable / packet-too-big across subnets (PMTUD), and the packet must carry a plausible quoted inner IP and UDP header matching the client's IP; works across routed hops during the multi-second TFTP download. Anthropic: most realistic attacker is on the same segment (e.g. a compromised server waiting to be reimaged) and can learn the target's address and timing by watching the DHCP exchange; a host elsewhere can reach it if the provisioning network is not isolated but must learn address and timing some other way.
- Outcomes: hang of the boot is the reliable result ("the boot hangs (denial of OS provisioning / recovery)", GHSA; "reach and timing are enough to hang the boot"); code execution "requires tailoring the attack to the target's firmware build" (Anthropic) / "knows the target firmware build" (GHSA). Google PoC: under 80 bytes of x86-64 shellcode repaired heap pointers, patched in-memory authentication hooks to return success, handed control back to the boot manager; "With Secure Boot still enabled, the firmware booted an unsigned OS image without complaint." Google also states code there can hook TPM measurement protocols so a modified kernel boots with clean PCR hashes, swap an older signed bootloader onto the ESP, or stage NVRAM variables for pre-lock SMM bugs (stated as what Ring-0 execution "is enough to" allow, not as something demonstrated).

### 4e. What is public
- Public: the fix PR #13302 with unit tests; GHSA text; Google's blog with the vulnerable loop's source, bug analysis, heap-layout facts and the PoC's behavior; Anthropic's overview. Google says a downstream developer's mistaken public PR #13200 "ended the embargo immediately" (the fix was therefore visible before the vendor BIOS updates).
- Not published as far as these pages show: a PoC or exploit code. Google: "built an end-to-end proof of concept"; Anthropic: "confirmed code execution using a test harness" on reference firmware in a controlled lab. Neither says a PoC is released.
- Anthropic's warning: attackers "can rediscover a flaw on their own or work it out from a public patch, meaning an exploit may be ready long before the update reaches deployed machines."

### 4f. In-the-wild statements
- Google: "No in-the-wild exploitation has been observed." (Google Cloud customer-impact box, 2026-11-25).
- Supermicro: "Supermicro is not aware of any public announcements or malicious use of the vulnerabilities described in this advisory."
- Anthropic: no ITW statement either way. TianoCore GHSA: none.

### 4g. Mitigations (Google table, verbatim components)
Provisioning router/switch ACLs: "Drop inbound ICMPv4 types 3, 4, 5, 11, 12 and ICMPv6 types 1, 2, 3, 4 exceeding 500 bytes, and drop IP-fragmented ICMP/ICMPv6 packets toward PXE subnets." Traps named: blocking all ICMP breaks Path MTU Discovery; filtering only oversized ICMPv4 type 3 is not enough; fragmentation feeds the quadratic pointer advance and bypasses stateless per-packet length checks. Boot architecture: "Disable PXE boot where unused, place local disk ahead of PXE in the boot order, or migrate network provisioning to UEFI HTTP(S) Boot." Firmware: apply vendor BIOS updates incorporating PR #13302. Anthropic: operators "can't patch firmware themselves", best interim steps are isolating the networks used to set up machines and turning off network boot where not needed.

### 4h. Coordinated vendors and fixed BIOS versions
- Anthropic: "we have been coordinating with TianoCore and vendors including AMI, Insyde, AMD, Intel, Dell, and Supermicro" (the "including" is non-exhaustive); expects "months" for fixes to reach deployed machines. Disclosure ran through the Linux Foundation-hosted Akrites initiative. Google's acknowledgments name Intel (Michael Kinney), AMI (Brian Mullen), AMD (Bruce Monroe), the TianoCore community, Linux Foundation/Akrites staff and Anthropic's Alex Matrosov; a "major silicon vendor" also found it independently (unnamed). Discovery: Google May 2026 (Gemini-based firmware review pipeline), Anthropic early September 2026 (unreleased internal research model), a third team unnamed; fix merged 2026-10-15; GHSA 2026-10-22.
- Supermicro page (title "PXE Network Boot Buffer Overflow in EDK II Vulnerability, October 2026"; the page text carries NO publication or revision date; extract metadata "2000-01-01" is a placeholder): lists fixed BIOS versions per board. Examples as stated: X13 Alder Lake (X13SAE etc.) v 5.3a; A4 Amston Lake v 1.6; X14 Arrow Lake X14SAE v 2.1a (X14SAV-TLN4F/F and X14SAZ-TLN4F/F v 2.0a); X14 Birch Stream mostly v 2.0 (X14DBT-B v 2.0a, X14DBT-G v 1.5c); X13 Catlow v 2.7; X12 Cedar Island X12QCH+ v 2.4a; X12 Comet Lake v 3.7 (X12SCV-LVDS, X12SCV-W, C9Z490-PGW v 3.6a); X13 Eagle Stream v 3.1/3.2 mostly (X13DEG-R and X13SEED-F/SF v 2.9a; X13SEDW-F, X13SEW v 3.1a); X13 FishHawk Falls v 2.8; X14 Granite Rapids WS v 1.0a to 1.3; X14 Kaseyville v 1.4a to 1.7; X14 Panther Lake X14SPN v 1.2; X13 Raptor Lake X13SRN v 5.3a; X12 Tatlow v 2.7; X12 Idaville v 2.3a; X12 Whitley mostly v 2.7; R13 AmpereOne R13SPD v 1.6a; R14 R14SPD v 1.1; AMD H11 and H12 mostly 3.7a (H12DSG-O-CPU 3.7 Milan / 3.8 Rome); H13 2.2 to 4.1a; H14 1.1 to 2.2a; H15 Venice 1.0 to 1.1; client boards 1.9 to 2.9. The full per-board table is in pxecute.4.txt.
- **84 table rows read "By request" instead of a version** (whole families: X11 Greenlow, Mehlow, Purley, Whiskey Lake-U; A3 Elkhart Lake, Jacobsville; X12 Rocket Lake, Tiger Lake X12STN; X12SAE-5, X12SCA-5F, C9Z590). So for those boards the page gives no BIOS version.
- Supermicro mitigation text: "Supermicro updated BIOS firmware to mitigate this issue. Please check the release notes for resolution." No workaround beyond that.
- No other vendor's advisory (HPE, Dell, AMI, Insyde, Lenovo...) was in scope for this read; THN's vendor statuses in S3 are unverified here.

### 4i. Where S3 is wrong, overstated or unsupported
1. S3: "CVSS 4.0 9.5 per TianoCore and Supermicro" is correct (confirmed on the GHSA page and the Supermicro page; the plain `extract` of the GHSA page drops the score box, the raw HTML carries it).
2. S3 says Supermicro "lists fixed BIOS versions per X13, X14 and other board families" and omits that 84 rows are "By request" (no version listed), including whole generations (X11). Overstates availability for older boards.
3. S3's "Anthropic lists AMI, Insyde, AMD, Intel, Dell and Supermicro as coordinated vendors": non-exhaustive ("including").
4. S3's statement that the GHSA page "still listed the patched version as not patched" is true; the GHSA affected-versions field is "EDK II master as of 2026-09-14" (not a release range).
5. S3's dates: Anthropic 2026-11-30, Google 2026-11-25, GHSA 2026-10-22, merge 2026-10-15 all verified. The Supermicro advisory date "2026-10" is inferred from the URL/title only.
6. "the code became public early after a mistaken public pull request": Google's PR #13200 account; Anthropic and the GHSA say nothing of it.
7. Anything S3 attributes to HPE, Red Hat, Debian, Ubuntu, Amazon or AMD pages is not supported by these primaries.

### 4j. What the sources do NOT say
No exploitation in the wild (Google and Supermicro say none known); no public PoC; no statement of which Dell/HPE/Lenovo/AMI/Insyde builds are fixed; no CVSS 3.x; no actor; no statement that Secure Boot or TPM measurement defeat is repeatable on arbitrary firmware (the PoC is build-specific); no timeline for vendor fixes beyond "months"; no EDK II release number carrying the fix on the GHSA page.

Quotes (pxecute):
Q pxecute.2.txt | An unauthenticated attacker who can deliver a crafted ICMP error message to a machine while it boots over the network using PXE (the Preboot Execution Environment) can corrupt firmware memory and execute code in the pre-boot environment.
Q pxecute.2.txt | TianoCore, the project behind EDK II, rates the flaw 9.5 out of 10 under CVSS 4.0.
Q pxecute.2.txt | In each case, reach and timing are enough to hang the boot, while running code also requires tailoring the attack to the target’s firmware build.
Q pxecute.2.txt | we have been coordinating with TianoCore and vendors including AMI, Insyde, AMD, Intel, Dell, and Supermicro
Q pxecute.1.txt | No in-the-wild exploitation has been observed.
Q pxecute.1.txt | With Secure Boot still enabled, the firmware booted an unsigned OS image without complaint.
Q pxecute.1.txt | Drop inbound ICMPv4 types 3, 4, 5, 11, 12 and ICMPv6 types 1, 2, 3, 4 exceeding 500 bytes, and drop IP-fragmented ICMP/ICMPv6 packets toward PXE subnets.
Q pxecute.3.txt | The attacker needs only to deliver a unicast ICMP error message addressed to the client's IP, from any network distance; the exposure window is the duration of the PXE boot.
Q pxecute.7.ghsa-text.txt | Patched versions Not patched currently
Q pxecute.7.ghsa-text.txt | Severity Critical 9.5 CVSS overall score
Q pxecute.4.txt | Supermicro is not aware of any public announcements or malicious use of the vulnerabilities described in this advisory.
Q pxecute.4.txt | CVSS:4.0/AV:N/AC:L/AT:P/PR:N/UI:N/VC:H/VI:H/VA:H/SC:H/SI:H/SA:H
Q pxecute.6.pr13302.json.txt | "merged_at":"2026-10-15T00:09:15Z"

---------------------------------------------------------------------------
## 5. datadog-entra — Datadog Security Labs, Part 2 (datadog-entra.1.txt) and Part 1 (datadog-entra.2.txt)

Part 2 title "Age of Entitlement: Attacking Entra's access packages", author Katie Knowles, dated 2026-12-01. Part 1 "Age of Entitlement: Privileges in Entra's access packages", dated 2026-11-19, "presented at Hybrid Identity Protection Conference (HIPConf) on September 10, 2026". Both are configuration-abuse research on Microsoft Entra ID Governance entitlement management; no CVE, no patch, no vendor advisory, no exploitation report.

### 5a. Background facts (Part 1)
- Entitlement management bundles access in access packages; structure: catalogs hold resources; packages bundle resources; policies decide who can request, justification, approval (up to three rounds), lifecycle.
- Entitlement management "disallows" Entra-defined privileged roles (e.g. Global Administrator) in packages (Datadog cites Microsoft's documentation for this), but can still deliver: Entra roles not marked privileged yet powerful outside Entra (Billing Administrator, Exchange Administrator, Power Platform Administrator, Azure DevOps Administrator), role-assignable groups that hold privileged roles (e.g. Global Administrator), ARM role assignments, Teams, SharePoint sites, application access.
- Who controls entitlement management: Entra roles Global Administrator and Identity Governance Administrator (the latter must own a resource to add it to a catalog, so it cannot add Entra roles); custom role permission `microsoft.directory/entitlementManagement/allProperties/allTasks`; ID Governance roles Catalog Owner (most powerful), Catalog Creator (auto Catalog Owner of what it creates), Access Package Manager, Access Package Assignment Manager, Connected Organization Administrator; Graph application permission `EntitlementManagement.ReadWrite.All` for service principals. Datadog: ID Governance roles live outside Entra role assignments and "must be reviewed within the identity governance panel" (catalog "Roles and administrators" tab; Catalog Creator and Connected Organization Administrator in the entitlement management "Roles and administrators" section).
- Licensing: the only licensing statements are "E7 or Agent 365 licensing" for agent identities in policies and for appRoles/oauth2 scopes as resources. No ID Governance or Entra P1/P2 licence requirement is stated in either part.

### 5b. Escalation routes in Part 2 (behavior, prerequisite first)
Common assumption: examples use packages with NO approval ("Our examples below consider scenarios in which no approvals are required").
1. Direct eligibility. Prereq: a compromised user listed in an access package policy (or in a group included in it). Behavior: open the My Access portal (myaccess.microsoft.com), review/request the package, status goes to "Delivering" immediately when auto-approved, role assigned during delivery (example: "Exchange Admins Access" granting Exchange Administrator). Described with a screenshot walkthrough.
2. Indirect eligibility. Prereq: any of the following; then request the package as in 1.
   a. Dynamic groups: any role with `microsoft.directory/users/basic/update` (typically limited to privileged Entra roles, "not considered privileged on its own when included in a custom role"); change a basic attribute (example: department to IT for a filter `user.department -eq "IT"`) so the account joins the group "the next time the dynamic filter updates membership".
   b. Group owners: owner of a group named in a package policy adds themselves.
   c. Entra Agent IDs (E7 or Agent 365 licensing): owner of the agent blueprint adds a credential to the blueprint, authenticates as the agent identity, which has package eligibility (earlier Datadog post on agent identity takeovers is linked).
3. Malicious access packages. Prereq: Catalog Owner or Access Package Manager role over a catalog. Behavior: create a new package from the catalog's existing resources (example: add the catalog's role-assignable "Global Admin Role Group"), create a policy that lets the attacker request it, disable justification and approval, request it from My Access, receive Global Administrator via group membership. Datadog calls putting such a group in a catalog "an inadvisable way to use access packages, but not unthinkable". Described with a screenshot walkthrough.
4. Tampering with existing packages and assignments. Prereq: Catalog Owner, Access Package Manager, or Access Package Assignment Manager (assignment only). Behavior: directly assign a package to one's own account, bypassing request and approval workflow; Catalog Owner and Access Package Manager can also disable required approvals and lifecycle settings in a policy. No worked scenario.
5. Adding malicious organizations. Prereq: Connected Organization Administrator plus a role allowing package policy modification. Behavior: add an attacker-controlled external organization, add it to a package policy, later add the attacker's own guest users who receive bundled access. No worked scenario.
6. Lifecycle workflow misuse. Prereq: Lifecycle Workflow Administrator (or custom permission `microsoft.directory/lifecycleWorkflows/workflows/allProperties/allTasks`, or application permissions `LifecycleWorkflows.ReadWrite.All` / `LifecycleWorkflows-Workflow.ReadWrite.All`). Behavior: create a workflow with the "Add user to groups" task targeting a non-role-assignable group that a package policy treats as eligible (example "IT Admin Management Group"), run it on demand against one's own account ("any Lifecycle Workflow Administrator can run the policy on demand"), then request the package and receive Global Administrator through "Global Admin Role Group"; or use the "Update user attributes" task to change basic attributes that feed a dynamic group. Datadog notes lifecycle workflows have built-in limits (users added only to non-role-assignable groups; modified users cannot be in role-assignable groups or hold role assignments; temporary access pass only for users with no logins, no roles, no MFA) and says the above remains possible "when certain configurations are in place".
Datadog's own framing is "three categories of access package abuse" (existing packages, malicious packages, lifecycle workflows); S3 counted four routes.

### 5c. Audit-log operation names, Microsoft's position, mitigations
- Audit-log / operation names: NONE. Neither part cites a single Entra audit-log operation name, log category or detection rule (grep for audit/log/operation: only "Auditing permissions for entitlement management requires reviewing Entra ID's role assignments, as well as role assignments in ID Governance").
- Microsoft's position: no statement from Microsoft about this research, no MSRC response, no "by design" language in either part. Part 1 cites Microsoft documentation that packages cannot contain Entra-defined privileged roles; Part 2 links Microsoft documentation on evaluating attribute-write permissions before using them in dynamic group rules and on lifecycle workflow task limits (these are Microsoft documentation links, not statements about this research).
- Mitigations/audit steps: none are given in Parts 1 or 2 beyond "Putting approvals in place reduces the likelihood" and the audit point above (review both Entra role assignments and ID Governance catalog role assignments). Datadog defers guidance.
- Part 3 promise (Part 2 text): "Our next post will provide guidance on improving security for access package configurations like those we targeted today, monitoring your environment for suspicious access package changes, and removing unwanted access package assignments." and "In our next post, we'll cover how you can improve the security of these access package configurations." The posts do not number it "Part 3" or give a date.

### 5d. Where S3 is wrong, overstated or unsupported
1. "all demonstrated by hand": walkthroughs exist for direct eligibility, malicious package creation and the lifecycle-workflow group route; the dynamic-group, group-owner, agent-ID, tampering and connected-organization routes are described without a worked scenario in the text capture (screenshots not visible to the extractor).
2. S3's detection list ("Entra audit-log records for access-package creation and policy edits ... lifecycle workflow creation and on-demand runs ...") is S3's own inference; Datadog names no events. The S3 text does say event names "are not yet published", which is accurate.
3. "Prerequisites: ... a compromised account that is already eligible for a privileged package" is fine; note route 3 can reach Global Administrator only if a role-assignable privileged group is in the same catalog (Datadog's example; "inadvisable").
4. S3 `techniques` (T1098.003, T1078.004, T1136.003, T1098) are S3's mapping; Datadog gives none. T1136.003 (cloud account creation) is not described by either post (guest users via a connected organization is the nearest behavior).

### 5e. What the source does NOT say
No ITW exploitation; no Microsoft response or fix; no licence tier for entitlement management itself; no audit-log operation names; no detection rules; no mitigation list yet; no version/date of when behaviors were tested; no statement that PIM or Conditional Access prevents any route.

Quotes (datadog-entra):
Q datadog-entra.1.txt | This post demonstrates how an attacker with access to certain access packages or ID Governance management roles can escalate their access to privileged roles.
Q datadog-entra.1.txt | Our examples below consider scenarios in which no approvals are required for a user to gain assignment to an access package.
Q datadog-entra.1.txt | Users with these roles can directly assign access packages to their own account. This will bypass the request and approval workflow specified by the access package's policy.
Q datadog-entra.1.txt | This results in the attacker joining the group the next time the dynamic filter updates membership.
Q datadog-entra.1.txt | Our next post will provide guidance on improving security for access package configurations like those we targeted today, monitoring your environment for suspicious access package changes, and removing unwanted access package assignments.
Q datadog-entra.2.txt | While entitlement management prevents direct assignment of privileged Entra roles, there are still ways an administrator or attacker may work around this.
Q datadog-entra.2.txt | Auditing permissions for entitlement management requires reviewing Entra ID's role assignments, as well as role assignments in ID Governance.

---------------------------------------------------------------------------
## 6. turnitin — CEO letter (turnitin.1.txt, jina-served), key-rotation guide (turnitin.2.txt, jina-served), UZH OLAT (turnitin.3.txt)

### 6a. CEO letter (help-center article titled "Letter from Turnitin CEO Chris Caren to customers on 30 November 2026"; page header "Updated 1 day ago", no absolute timestamp; the page also reproduces the 23 November letter)
- Audience line: "You are receiving this communication because your institution was impacted."
- 23 November letter: "recently identified unauthorized activity involving certain customer-facing Turnitin systems"; incident response plan, external specialists, "notified law enforcement and cyber regulators"; systems "fully operational and safe to use"; these customer-facing systems "do not collect government identification credentials or institutional financial information"; "monitoring our customer-facing systems for any additional unauthorized activity".
- 30 November update, scope: "Between 1 October and 23 November 2026, there was unauthorised access to certain Turnitin systems supporting our integrity products (Similarity, SimCheck, iThenticate and Turnitin Feedback Studio)." (The 54-day figure is not in the letter; it is the arithmetic of 1 Oct to 23 Nov inclusive.)
- Vector wording (complete): "The investigation found exploitation of vulnerabilities affecting certain application functionalities. Turnitin has identified the attack vectors used and validated the containment measures addressing them." No CVE, product component, actor, or count.
- Data wording: "Across affected institutions, it may include Turnitin account information for Turnitin integrity product(s), including names and email addresses for a subset of users." (the word "including" leaves the list of account-information fields open); "We currently have no indication that student submissions, including papers, were accessed."
- Not affected (stated): "ExamSoft, Gradescope, LiftUpp and ProctorExam were not impacted." Affected products: Similarity, SimCheck, iThenticate, Turnitin Feedback Studio (the "integrity products").
- Key dates (as printed): "By 14 December: Each impacted institution will receive a formal notification from Kroll ... to provide institution-specific details and the information needed to assess your regulatory obligations." "By 8 January: Deadline to opt in if customers want Turnitin to notify affected individuals on their behalf." The letter prints no year for 8 January (2027 is the only sensible reading; the S4 quote for the year comes from Cyber Security News, not Turnitin).
- Further statement: "will not have additional information to share until 14 December."
- Obligations: institutions assess their own regulatory obligations using Kroll's notice; opt in by 8 January for Turnitin-sent individual notices. Kroll is "a leading cybersecurity firm whom we engaged to support our forensic investigation". No statement on notifying regulators on behalf of customers beyond Turnitin having notified law enforcement and cyber regulators itself.

### 6b. Key-rotation guide ("How do I rotate the integration keys for my Turnitin Integrity account?", header "Updated 11 hours ago")
- Purpose line: "This article provides instructions for managing integration keys, including how to rotate them in accordance with your institution's security policy." It never mentions the incident, a compromise, a recommendation to rotate, or a deadline. It is linked in the help-center sidebar next to the CEO letter (same article list), which is the only association on the page.
- Content: verify which integration you use first (open a ticket if unsure). Per integration: LTI 1.1 shared key (generate a new key under admin account > Integrations > LTI API, save, then update the Consumer Key/shared key in the LMS, "exact order", integration interrupted until both match); LTI 1.3 ("Manual key rotation is not required ... due to the use of Keyset URLs and no static keys"; Turnitin manages rotation); Canvas Plagiarism Framework (re-register under the same Turnitin account via LTI 2 registration URL, then delete the old app entry); Moodle Direct V2 and Moodle Plagiarism Plugin (new key under Integrations > Moodle Direct, update in Moodle Turnitin account configuration, test connection); D2L Brightspace V2 (new key via LTI API, update the `d2l.3rdParty.Turnitin.LTI.SharedKey` config variable). Platform-specific interruption warnings throughout.
- Date: no absolute date on the page (relative "Updated 11 hours ago" at fetch time 2026-12-02 early UTC, so about 2026-12-01). S4's "2026-12-01" is derived from that.
- S4's summary says the guide documents rotation "for LTI 1.1 integrations (LTI 1.3 needs none)"; the page also covers Canvas, Moodle Direct V2, Moodle Plagiarism Plugin and D2L Brightspace V2.

### 6c. UZH OLAT page ("Course element 'Turnitin'", docs.olat.uzh.ch; no date on the page)
- "The Turnitin similarity assessment software has been UZH's official program for detecting plagiarism in academic assignments." (present-perfect; the page does not say whether it is still current, and has no date).
- Mechanics: OLAT course element "Turnitin" (available since OLAT 7.2.0), restricted to UZH members; opens in a new window or embedded; a debug option shows all data sent to Turnitin on launch; participants upload documents; settings in Turnitin; "Index Submitted Works: On = all submissions will be included in the university repository"; plus a self-service course "Plagiatsprüfung/Plagiarism Check: Self-Service" for UZH students whose uploads "are not stored or further analyzed outside of the course" and "Documents older than six months are deleted at regular intervals" (applies to the self-service course).
- What it does NOT say: which Turnitin product(s) UZH uses (Feedback Studio, Similarity...), the integration type (LTI 1.1 / 1.3), whether UZH is one of the "impacted institutions", any mention of the incident, a Kroll notice or key rotation. So the page establishes only that UZH documents Turnitin as its plagiarism tool; it does not establish that UZH was affected.

### 6d. Where S4 is wrong, overstated or unsupported
1. S4 summary: the data "may include account names and e-mail addresses for a subset of users": the letter says "Turnitin account information ... including names and email addresses for a subset of users" (open-ended).
2. S4 title/summary give "2027-01-08" as the opt-in date; the Turnitin primary prints only "By 8 January". The year is inference (the S4 evidence quote for it is from Cyber Security News).
3. S4 title "attackers exploited application vulnerabilities in four integrity products from 2026-10-01 to 2026-11-23": the letter says unauthorised access to "certain Turnitin systems supporting our integrity products" and exploitation of vulnerabilities affecting "certain application functionalities". It does not say the vulnerabilities were in the four products as such, nor that all four products were each compromised ("systems supporting" them).
4. S4 evidence about the rotation guide's date (2026-12-01) is derived from a relative timestamp.
5. S4 "UZH confirmed as a customer by its own documentation": supportable only as "documents Turnitin as its official plagiarism program"; page undated; see 6c.
6. S4 says the 30 November letter "gave the scope ... on 2026-11-30": the page date is the title's 30 November; fetch showed no machine timestamp.

### 6e. What the sources do NOT say
No CVE or vulnerable component; no actor, motive or extortion/ransom statement; no number of institutions or individuals; no indicators or any hunt guidance; no list of affected countries or regions (Swiss or otherwise); no statement that integration keys or LTI shared keys were exposed; no recommendation to rotate keys; no date for when the intrusion was detected other than the end of the window (23 November, the date of the first letter); no confirmation that the 23 November event and the 1 Oct to 23 Nov window have the same ending cause.

Quotes (turnitin):
Q turnitin.1.txt | Between 1 October and 23 November 2026, there was unauthorised access to certain Turnitin systems supporting our integrity products (Similarity, SimCheck, iThenticate and Turnitin Feedback Studio).
Q turnitin.1.txt | The investigation found exploitation of vulnerabilities affecting certain application functionalities.
Q turnitin.1.txt | Turnitin has identified the attack vectors used and validated the containment measures addressing them.
Q turnitin.1.txt | Across affected institutions, it may include Turnitin account information for Turnitin integrity product(s), including names and email addresses for a subset of users.
Q turnitin.1.txt | We currently have no indication that student submissions, including papers, were accessed.
Q turnitin.1.txt | ExamSoft, Gradescope, LiftUpp and ProctorExam were not impacted.
Q turnitin.1.txt | Deadline to opt in if customers want Turnitin to notify affected individuals on their behalf.
Q turnitin.1.txt | You are receiving this communication because your institution was impacted.
Q turnitin.2.txt | This article provides instructions for managing integration keys, including how to rotate them in accordance with your institution’s security policy.
Q turnitin.2.txt | Manual key rotation is not required for the Turnitin Feedback Studio LTI 1.3 integration, due to the use of Keyset URLs and no static keys.
Q turnitin.3.txt | The Turnitin similarity assessment software has been UZH’s official program for detecting plagiarism in academic assignments.
Q turnitin.3.txt | Use of the Turnitin course element is restricted to UZH members.

---------------------------------------------------------------------------
## Cross-item notes for the composer
- Hard-wrapped CSAF text (HPE): use only single-line substrings for evidence quotes, or whitespace-normalise before the literal check.
- The GHSA page's score box and "Not patched currently" field are visible only in raw HTML (pxecute.7.ghsa-raw.html / pxecute.7.ghsa-text.txt), not in `extract` output (pxecute.3.txt).
- Supermicro advisory carries no date on the page; do not cite a publication date from it.
- Two Turnitin pages came through the jina reader (credit-metered); the UZH page, Unit 42, GitHub README, Microsoft, Google, Anthropic, TianoCore, Supermicro, Datadog came through trafilatura-direct. PoC README raw copy via `url --direct` raw.githubusercontent.com.
