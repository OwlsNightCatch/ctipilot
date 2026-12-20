import json
R="work/2026-12-20T1406Z-audit/"
CISA="https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-222a"
FORT="https://fortiguard.fortinet.com/psirt/FG-IR-24-535"
MS="https://www.microsoft.com/en-us/security/blog/2026/08/26/when-ai-infrastructure-becomes-target-securing-gateways-control-points/"
GH="https://github.com/BerriAI/litellm/security/advisories/GHSA-v4p8-mg3p-g94g"
CIRCL="https://vulnerability.circl.lu/vuln/CVE-2026-49869"
STAR="https://github.com/Kludex/starlette/security/advisories/GHSA-86qp-5c8j-p5mr"
SANS="https://sansec.io/research/adobe-commerce-account-takeover-apsb26-92"
KEV="https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
ADOBE="https://helpx.adobe.com/security/products/magento/apsb26-92.html"
CISCO="https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-nov2026-java-rce-eCa6ss9z"
SPL="https://advisory.splunk.com/advisories/SVD-2026-1102"
SIEM="https://cert-portal.siemens.com/productcert/csaf/ssa-810379.json"
SEHTML="https://cert-portal.siemens.com/productcert/html/ssa-810379.html"
SE="https://download.se.com/files?p_Doc_Ref=SEVD-2026-341-01&p_enDocType=Security+and+Safety+Notice&p_File_Name=SEVD-2026-341-01.pdf"
PLC="https://plc2shell.com/en/plc2shell-vulnerability/changelog/"
V116="https://certvde.com/en/advisories/VDE-2026-116/"
EUVD="https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151540"
rows=[
("ccfaf46a4c","ok",CISA,"If the incident involves a Gunra Linux variant, preserve encrypted files, file timestamps, ransom notes, and relevant system logs"),
("405d5a2511","ok",FORT,"| FortiOS 7.0 | 7.0.0 through 7.0.16 | Upgrade to 7.0.17 or above |"),
("d3c2ab1939","ok",FORT,"| FortiProxy 7.2 | 7.2.0 through 7.2.12 | Upgrade to 7.2.13 or above |"),
("73f732540e","ok",CISA,"Release Date › August 10, 2026"),
("34b8c506f1","ok",CISA,"Gunra ransomware appears to be based on, or significantly influenced by, the Conti ransomware source code leaked in 2022."),
("c11bda14cd","ok",FORT,"| FortiProxy 7.0 | 7.0.0 through 7.0.19 | Upgrade to 7.0.20 or above |"),
("5c71f936c8","ok",CISA,"exploit scheduled tasks on vulnerable FortiOS firewall devices to create a new, malicious persistent user forticloud-sync with super user privileges and a hard-coded password"),
("7cd375c078","F3",CISA,"Gunra’s Windows encryptor relies on native operating system (OS) application programming interfaces (APIs)"),
("10f94e7e74","ok",CISA,"the encryption keys use a weak pseudorandom number generator (PRNG) seeded with the predictable system `srand(time(NULL)`)"),
("5f40e8b5f6","ok",CISA,"Use of these tools and applications should not be attributed as malicious without analytical evidence to support threat actor use and/or control."),
("014249a250","ok",CISA,"span organizations across multiple sectors in the Americas, Europe, Middle East, Africa, and the Asia-Pacific."),
("43e3689f4e","ok",FORT,"Creating an admin account on the device with random user name"),
("340103b4fd","ok",CISA,"the volume of exfiltrated data ranged up to tens of terabytes."),
("3a921eab98","ok",CISA,"Defenders may leverage this to mathematically reconstruct the keys using file timestamps and recover files without paying the ransom."),
("0acd02ff0b","ok",CISA,"The actors modified the account configuration to bypass the mandatory password change requirement enforced on the account"),
("332920af1f","ok",FORT,"Please note that reports show this is being exploited in the wild."),
("44fddde36e","ok",FORT,"| FortiOS 7.2 | Not affected | Not Applicable |"),
("6c6ab946ad","ok",FORT,"| FortiOS 7.6 | Not affected | Not Applicable |"),
("0c467ce1f2","ok",FORT,"| FortiProxy 7.2 | Not affected | Not Applicable | ... FortiOS 6.4 | Not affected |"),
("1620ea513f","ok",MS,"Across the cases, telemetry showed credential collection, durable access mechanisms, and resource monetization, even though the execution path differed by product."),
("5794a341f7","ok",MS,"In recent investigations, Microsoft observed activity targeting three distinct AI workloads: a LiteLLM gateway, a RAGFlow deployment, and a Kestra workflow environment."),
("a1637a3abd","ok",GH,"Package: pip litellm · affected >=1.74.2, <1.83.7 · patched >=1.83.7"),
("fdf233b05c","ok",MS,"The sixth stage added persistence, command-and-control, and defence-evasion mechanisms."),
("60ef48798a","ok",MS,"Microsoft assesses with low confidence which specific vulnerability, if any, enabled that code execution."),
("fe6e756813","F5",CIRCL,"Prior to 1.0.45 and 1.3.21, AuthenticationFilter in Kestra OSS uses request.getPath().endsWith(  [CVE record: no Microsoft assessment]"),
("108892b703","ok",MS,"CVE-2026-48710 can weaken the authentication boundary in affected configurations, potentially making that capability reachable without valid credentials."),
("b669c87535","ok",MS,"Telemetry showed the payload reading /proc/1/environ, filtering for"),
("cd50a88074","F5",MS,"A later workflow-origin event used a curl-pipe-shell pattern for follow-on collection."),
("0e14eb9b5e","ok",MS,"Microsoft assesses with high confidence that initial access likely occurred through exploitation of the exposed LiteLLM gateway surface."),
("e235a7c057","ok",STAR,"Published: 2026-05-21T23:28:32Z · updated 2026-05-23T12:27:54Z"),
("cf8a340c33","ok",MS,"Remote script content was retrieved and executed directly by the shell without being written as a standalone script file first."),
("8a6539d89f","ok",MS,"consistent with the vulnerability chain involving CVE-2026-42271 and CVE-2026-48710."),
("4a0e94d84a","ok",KEV,"CVE-2026-71362 · added 2026-09-24 · Adobe Commerce and Magento (fetch_source cisa-kev; feed row dateAdded 2026-09-24)"),
("fbd92c6e18","ok",SANS,"an unauthenticated customer account takeover with a CVSS score of 9.1. Sansec Shield already blocks exploitation attempts."),
("3045543826","ok",ADOBE,"Adobe is not aware of any exploits in the wild for any of the issues addressed in these updates."),
("445c79a863","ok",SANS,"Merchants must run the latest `-p` release for their supported release line before applying the corresponding isolated patch."),
("c1d32ead6e","ok",ADOBE,"Authentication required to exploit? No; CVSS base score: 9.1; published 2026-08-11"),
("9f8639a4ba","ok",KEV,"\"cveID\": \"CVE-2026-71362\" ... \"dateAdded\": \"2026-09-24\""),
("221d71d4c3","F3",ADOBE,"Last updated on Aug 18, 2026 ... Adobe is not aware of any exploits in the wild for any of the issues addressed in these updates."),
("a452f98db9","F3",ADOBE,"Last updated on Aug 18, 2026"),
("ab18a2cead","ok",SANS,"Sansec reviewed the patch and confirmed that the vulnerability lets attackers switch a customer session to another customer account."),
("da80bb8ccc","F3",ADOBE,"Last updated on Aug 18, 2026"),
("3fb1d70e38","ok",SIEM,"none_available: Currently no fix is available (9 product(s): Desigo CC Advanced Reporting V8, Desigo CC Advanced Reporting V9,"),
("98b98d9ae1","ok",CISCO,"Patches are planned for releases 7.6.1, 7.6.0, and 7.5.3. Patch release date TBD. Secure Workload ... 4.1 (Feb 2027)"),
("fdfc366fe5","ok",CISCO,"Catalyst Center Not affected ... Identity Services Engine (ISE) Not affected - IOS XE Software Not affected"),
("facd8fb9c2","unreadable",CISCO,"1.4 Updated the status of affected products. Affected Products Interim 2026-NOV-23 (version-1.4 content not readable: live page is at 1.7, archive copy unreachable)"),
("0b14aa3d53","ok",CISCO,"Updated fix information for License (Smart Software Manager) On-Prem, Optical Networking Controller, Private 5G, and Unified Contact Center Express."),
("08795e0856","ok",SPL,"- 2026-12-16: Moved Splunk UBA from Affected Products to Unaffected Products."),
("441e956fca","ok",SIEM,"- 2026-12-17 v3: Sinteso FS20 EN engineering and SWING tools added to the list of known affected products"),
("e115f6ca30","ok",SEHTML,"V1.2 (2026-12-17): | Sinteso FS20 EN engineering and SWING tools added to the list of known affected products"),
("1b90dab019","ok",V116,"could allow unauthenticated remote attackers to disclose process memory contents, cause denial-of-service conditions, crash the runtime, or potentially execute arbitrary code"),
("2245ca3435","ok",SE,"Easy Modicon M310 All versions CVE-2026-127148 Mitigations Remediation for this vulnerability is planned for future versions of Modicon M310."),
("f3f0a5f3f3","ok",PLC,"Lenze published a pre-notification: PLC Designer, i950, the c430/c520/c530/c550 controllers and i650 motec are affected in all versions; fixes will follow"),
("ef553f6a3a","ok",SE,"Last Updated: 2026-12-18 Original Publication: 2026-12-07 Current Version: 4.0.0"),
("fc4b3f124a","ok",SE,"Battery Energy Storage System (BESS) All version CVE-2026-127148 Mitigations Remediation for this vulnerability is planned for future versions"),
("2748245f27","ok",EUVD,"Exploited since Dec 5, 2024, 12:00:00 AM."),
("6b7503fbfd","ok",EUVD,"Published Dec 9, 2026, 3:39:21 PM, updated Dec 16, 2026, 1:11:55 AM."),
("dda8764ff7","ok",EUVD,"updated Dec 16, 2026, 1:11:55 AM. CVSS 4.0 base score 9.3"),
]
assert len(rows)==58, len(rows)
with open(R+"verification.iter3.s4.claims.yaml","w") as f:
    f.write("claims:\n")
    for cid,v,u,p in rows:
        f.write("- {claim_id: %s, verdict: %s, source_url: %s, passage: %s}\n"%(json.dumps(cid),v,json.dumps(u),json.dumps(p[:200],ensure_ascii=False)))
F=[
 dict(code="F5",category="missing-citation",cls="uncited",entry="2026-08-31/ai-infrastructure-litellm-ragflow-kestra-intrusions",claim_id="fe6e756813",
  q="Microsoft assesses with high confidence that the Kestra intrusion likely began with exploitation of CVE-2026-49869 (CVSS 10.0 Critical, affecting Kestra prior to 1.0.45 and 1.3.21, fixed in those releases — [Kestra GHSA-5vc5-wxxq-3fjx via the CVE Program](https://vulnerability.circl.lu/vuln/CVE-2026-49869))",
  s="The only link in the Case 3 paragraph is the CVE record, which carries the CVSS and the 'Prior to 1.0.45 and 1.3.21' range but no Microsoft assessment; the clause that gives Microsoft's high-confidence assessment has no Microsoft citation in its sentence or its paragraph (Microsoft's post says 'Microsoft assesses with high confidence that initial access likely occurred through exploitation of CVE-2026-49869'). Add the Microsoft Threat Intelligence 2026-08-26 citation to the clause."),
 dict(code="F5",category="missing-citation",cls="uncited",entry="2026-08-31/ai-infrastructure-litellm-ragflow-kestra-intrusions",claim_id="cd50a88074",
  q="A cryptominer (XMRig, RandomX-tuned) was then deployed, and a later workflow-origin event retrieved and executed a remote script via a curl-pipe-shell pattern without writing it as a standalone script file first, storing its output through Kestra's own key-value interface.",
  s="Same Case 3 paragraph: the sentence and its paragraph carry no Microsoft link (the only link is the circl CVE record), yet the miner, curl-pipe-shell and key-value facts are Microsoft's telemetry (Stage 3 and Stage 4 of its Kestra case). Fixed by the same Microsoft citation at the end of the paragraph."),
 dict(code="F3",category="claim-not-supported",cls="revision",entry="2026-08-16/cve-2026-71362-adobe-commerce-customer-account-takeover",claim_id="a452f98db9",
  q="though Adobe's bulletin still says it is not aware of exploits and no party names a compromised store ([CISA KEV catalogue, 2026-09-24](...); [Adobe PSIRT, 2026-08-11](https://helpx.adobe.com/security/products/magento/apsb26-92.html))",
  s="'still says' is a statement about the current state of a revisable page, with neither the revision nor the day read in the prose. The cached Adobe page prints 'Last updated on Aug 18, 2026' and, as read 2026-12-20, 'Adobe is not aware of any exploits in the wild for any of the issues addressed in these updates.' Write 'as of 2026-12-20 (the bulletin's revision of 2026-08-18) still says'."),
 dict(code="F3",category="claim-not-supported",cls="revision",entry="2026-08-16/cve-2026-71362-adobe-commerce-customer-account-takeover",claim_id="221d71d4c3",
  q="while Adobe's bulletin still says it is not aware of exploits.",
  s="Body paragraph 2 closes on the same present-state clause with no revision or read date (Adobe page: 'Last updated on Aug 18, 2026'); give the same 'as of 2026-12-20' anchor."),
 dict(code="F3",category="claim-not-supported",cls="revision",entry="2026-08-16/cve-2026-71362-adobe-commerce-customer-account-takeover",claim_id="da80bb8ccc",
  q="CISA has listed CVE-2026-71362 as known exploited since 2026-09-24, though Adobe's bulletin still says it is not aware of exploits",
  s="The record summary restates the undated 'still says' clause; once the section is anchored to 2026-12-20 the summary must carry the same anchor (Adobe's page is last updated 2026-08-18)."),
 dict(code="F3",category="claim-not-supported",cls="scope",entry="2026-08-11/gunra-raas-fortios-mfa-backdoor-linux-prng-recoverable",claim_id="7cd375c078",lowconf=True,
  q="The encryptor enumerates drives through native APIs, checks for a debugger, skips system directories to avoid encrypting non-critical files and encrypts with ChaCha20 and RSA-4096",
  s="CISA describes these behaviours for 'Gunra’s Windows encryptor' (the IsDebuggerPresent check, the C:\\Windows and C:\\Program Files exclusions, drive-letter enumeration); the entry says 'The encryptor' with no platform while the next paragraph covers the Linux ELF variant, whose build differs. Name the Windows encryptor. The ChaCha20 plus RSA-4096 part holds for both variants (Breakglass)."),
 dict(code="F11",category="editorial-advisory",cls="date",entry="2026-12-10/cve-2026-145717-f5-big-ip-apm-unauthenticated-code-execution",claim_id="6b7503fbfd",
  q="## Correction — 2026-12-13T15:24:53Z ... ENISA's EUVD record for CVE-2026-145717, updated on 2026-12-16, reads \"Exploited since Dec 5, 2024\"",
  s="The section is dated 2026-12-13 but now reports a record update of 2026-12-16, three days after its own heading, which reads as a time paradox. The EUVD read is right (fresh read: 'updated Dec 16, 2026, 1:11:55 AM ... Exploited since Dec 5, 2024'). Advisory only: say 'as read on 2026-12-20, the record was last updated 2026-12-16' or move the revision to the Detection line."),
]
with open(R+"verification.iter3.s4.findings.yaml","w") as f:
    for x in F:
        summ=("(low confidence) " if x.get("lowconf") else "")+x["s"]
        f.write("- code: %s\n  category: %s\n  class: %s\n  entry: %s\n  claim_id: %s\n  url_or_quote: %s\n  summary: %s\n"%(x["code"],x["category"],x["cls"],x["entry"],json.dumps(x["claim_id"]),json.dumps(x["q"],ensure_ascii=False),json.dumps(summ,ensure_ascii=False)))
notes={
"model":"Sonnet 5.5 (`claude-sonnet-5-5`)",
"deltas":[
 "17 Adobe F5 (Sansec citation in correction section): confirmed fixed, the sentence now ends in the Sansec link and the page says 'switch a customer session to another customer account'",
 "21 Adobe tags: confirmed fixed, tags carry actively-exploited and cisa-kev",
 "33 F5 EUVD revision: fixed (Detection and the 2026-12-13 section name the 2026-12-16 update, confirmed on a fresh read); new F11 advisory that a section dated 2026-12-13 reports a 2026-12-16 update",
 "39 Gunra encryptor sentence: fixed (CISA's 'To avoid dedicating encryption resources to non-critical files' cited); residual low-confidence scope point, the page says Windows encryptor",
 "42 Gunra Triage antecedent: confirmed fixed (AnyDesk, 7-Zip, RClone, FileZilla named, cited; the Leveraged Tools disclaimer supports 'presence alone is no signal')",
 "49 RAGFlow modality: confirmed fixed ('likely' and 'if any' restored, matches Microsoft's wording)"],
"coverage":"no missed angle found",
"retro":[
 "Version-bound claims on live vendor pages (Cisco v1.4) cannot be read from the cache and the archive host is egress-blocked: the ledger could flag a revision_bound row when a clause names an older version",
 "The cves[] row of a multi-vendor product (98b98d9ae1) needed seven separate vendor pages; the scope's two passages cover one vendor only, a per-vendor split of that row would save reads",
 "none beyond that"],
"telemetry":"webfetch_calls=0 websearch_calls=0 bridge_fetches=8 urls_checked=42",
}
with open(R+"verification.iter3.s4.notes.yaml","w") as f:
    for k,v in notes.items():
        if isinstance(v,list):
            f.write(k+":\n")
            for i in v: f.write("  - "+json.dumps(i,ensure_ascii=False)+"\n")
        else:
            f.write(k+": "+json.dumps(v,ensure_ascii=False)+"\n")
