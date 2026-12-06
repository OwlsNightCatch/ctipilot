# review entries/2026-11-20/vmware-vcenter-cve-2026-123890-auth-bypass-exploited-gtig.md against 08fbd88231e9971af78932bea5c00a5e5298f9f9 for 2026-12-06T1406Z-audit: current state and every change whole; collapsed: evidence 6/7, updates 4/5, sections 1/2 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-123890, VMware vCenter Server: an unauthenticated authentication bypass in the Directory Service gives an administrator session; GTIG reports the suspected China-nexus actor ARMORY CASTLE exploited it from early September, Broadcom lists no workaround; first fixed in 8.0 U3m, 9.0.2.0200 and 9.1.1.0200, with 9.1.2 and 9.0.2.0300 now superseding the 9.x builds (CVSS 3.1 9.8)"
    5  headline: "vCenter auth bypass exploited since September; Metasploit module in public review: patch to 9.1.2, 9.0.2.0300 or 8.0 U3m"
    6  summary: >
    7    Broadcom's advisory VMSA-2026-0009 of 2026-11-19 fixes CVE-2026-123890, an authentication bypass in the VMware Directory Service of vCenter that needs only network access to vCenter (CVSS 3.1 9.8), with no workaround and, in Broadcom's words, an emergency change. Google Threat Intelligence Group and Mandiant say ARMORY CASTLE, a suspected PRC-nexus actor, exploited it from early September 2026 to move from a compromised remote-support appliance to vCenter, forge administrator SAML sessions and extract domain-controller data from guest virtual disks on ESXi; Broadcom's advisory does not state exploitation. Fixed builds for this flaw are 8.0 U3m, 9.0.2.0200, 9.1.1.0200 and VMware Cloud Foundation 5.2.5, but a second Directory Service bypass fixed on 2026-11-24 leaves 9.1.1.0200 and 9.0.2.0200 affected (9.1.2, 9.0.2.0300 and 8.0 U3m cover both). Rapid7 published a root-cause analysis and a Metasploit module is in a public pull request; vCenter 7.0 has no public fix.
    8  discovered_at: "2026-11-20T05:02:00Z"
    9  updated_at: "2026-11-25T04:46:36Z"
   10  event_date: "2026-11-19"
   11  run_id: 2026-11-20T0356Z-intel
   12  priority: high
   13  immediate_action: null
   14  tags: [vulnerabilities, zero-day, actively-exploited, cisa-kev, poc-public, auth-bypass, pre-auth, nation-state, espionage, china-nexus, patch-available]
   15  regions: [global]
   16  sectors: [public-sector, technology]
   17  entities: ["actor:verdantbamboo", "product:vmware-vcenter-server", "product:vmware-cloud-foundation", "product:vmware-esxi", "product:vmware-sddc-manager", "product:vmware-tools", "malware:bonesaw", "malware:sawsnake", "malware:bearbones", "malware:lazybones"]
   18  techniques: [T1210, T1606.002, T1136.001, T1552.001, T1021.004, T1098.004, T1505.003, T1548.001, T1003.003, T1102.002, T1046]
   19  affected_products: ["VMware vCenter Server", "VMware Cloud Foundation", "VMware vSphere Foundation", "VMware SDDC Manager", "VMware Tools"]
   20  cves:
   21    - id: CVE-2026-123890
   22      cvss: "9.8"
   23      epss: null
   24      type: auth-bypass
   25      vector: zero-click
   26      auth: pre-auth
   27      status: [exploited, cisa-kev, poc-public, patch-available]
   28      affected: "vCenter 7.0; 8.0 before 8.0 U3m; 9.0 before 9.0.2.0200; 9.1 before 9.1.1.0200; VMware Cloud Foundation 5.x before 5.2.5; Telco Cloud Platform 3.0, 4.x, 5.0.x, 5.1.x and 5.2 and Telco Cloud Infrastructure 3.0 (KB463116)"
   29      fixed: "8.0 U3m; 9.0.2.0200; 9.1.1.0200; VMware Cloud Foundation 5.2.5 (async patch KB88287); vCenter 7.0 has no public fix (extended-support customers contact Broadcom Support)"
   30    - id: CVE-2026-123891
   31      cvss: "8.1"
   32      epss: null
   33      type: sqli
   34      vector: zero-click
   35      auth: post-auth
   36      status: [patch-available]
   37      affected: "SDDC Manager in VMware Cloud Foundation 9.1, 9.0 and 5.x before the fixed builds"
   38      fixed: "9.1.1.0200; 9.0.2.0100; 5.2.5"
   39    - id: CVE-2026-123892
   40      cvss: "7.2"
   41      epss: null
   42      type: rce
   43      vector: zero-click
   44      auth: admin-required
   45      status: [patch-available]
   46      affected: "SDDC Manager in VMware Cloud Foundation 9.1, 9.0 and 5.x before the fixed builds"
   47      fixed: "9.1.1.0200; 9.0.2.0100; 5.2.5"
   48    - id: CVE-2026-123893
   49      cvss: "6.7"
   50      epss: null
   51      type: lpe
   52      vector: local
   53      auth: admin-required
   54      status: [patch-available]
   55      affected: "SDDC Manager and VCF Installer in VMware Cloud Foundation and VMware vSphere Foundation 9.1 and 9.0, and SDDC Manager in VMware Cloud Foundation 5.x, before the fixed builds"
   56      fixed: "9.1.1.0200; 9.0.2.0100; 5.2.5"
   57    - id: CVE-2026-123894
   58      cvss: "6.7"
   59      epss: null
   60      type: priv-esc
   61      vector: local
   62      auth: admin-required
   63      status: [patch-available]
   64      affected: "VMware Tools for Windows 13.x and 12.3 to 12.5 before the fixed builds"
   65      fixed: "13.1.5.0; 12.5.5 (12.4.10 for 32-bit Windows)"
   66  sources:
   67    - url: "https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39495"
   68      publisher: "Broadcom (VMSA-2026-0009)"
   69      date: "2026-11-19"
   70      role: primary
   71    - url: "https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0009/README.md"
   72      publisher: "Broadcom (VMSA-2026-0009 Q&A)"
   73      date: "2026-11-19"
   74      role: primary
   75    - url: "https://cloud.google.com/blog/topics/threat-intelligence/armory-castle-exploits-vsphere/"
   76      publisher: "Google Threat Intelligence Group / Mandiant"
   77      date: "2026-11-19"
   78      role: corroborating
   79    - url: "https://www.bleepingcomputer.com/news/security/vmware-patches-vcenter-zero-day-exploited-in-attacks-since-september/"
   80      publisher: "BleepingComputer"
   81      date: "2026-11-19"
   82      role: corroborating
   83    - url: "https://www.cisa.gov/news-events/alerts/2026/11/20/cisa-adds-four-known-exploited-vulnerabilities-catalog"
   84      publisher: "CISA"
   85      date: "2026-11-20"
   86      role: corroborating
   87    - url: "https://www.rapid7.com/blog/post/ra-rapid7-analysis-vmware-vcenter-srp-authentication-bypass-to-root-cve-2026-123890"
   88      publisher: "Rapid7"
   89      date: "2026-11-24"
   90      role: corroborating
   91    - url: "https://github.com/rapid7/metasploit-framework/pull/22173"
   92      publisher: "Metasploit (pull request)"
   93      date: "2026-11-20"
   94      role: corroborating
   95    - url: "https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0011/README.md"
   96      publisher: "Broadcom (VMSA-2026-0011 Q&A)"
   97      date: "2026-11-24"
   98      role: corroborating
   99    - url: "https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39626"
  100      publisher: "Broadcom (VMSA-2026-0011)"
  101      date: "2026-11-24"
  102      role: corroborating
  103  closed_sources: []
  104  evidence:
        … 2 evidence record(s) unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, lines 105-110
  111    - quote: "To remediate CVE-2026-123903 apply the patches listed in the 'Fixed Version' column of the 'Response Matrix' found below."
  112      publisher: "Broadcom (VMSA-2026-0011)"
  113      source_url: "https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39626"
        … 4 evidence record(s) unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, lines 114-125
  126  verification: multi-source
  127  sourcing_note: >
  128    Broadcom is the disclosing vendor for its own product and credits Mandiant; its advisory and Q&A do not state exploitation. The exploitation claim, its date and the intrusion chain rest on Google Threat Intelligence Group and Mandiant alone, and BleepingComputer relays them while noting that Broadcom has not confirmed exploitation. GTIG describes one intrusion and names no victim sector or country. Attribution to ARMORY CASTLE is GTIG's, made on tooling and technique overlap.
  129  confidence: high
  130  references: ["2026-10-16/cve-2026-102764-beyondtrust-remote-support-zero-day", "2026-07-30/vmware-vmsa-2026-0006-vcenter-auth-bypass-vmxnet3-escape"]
  131  deep_dive: false
  132  deep_dive_category: null
  133  org_triage: null
  134  classification:
  135    reliability: A
  136    credibility: 2
  137  watchlist_hit: false
  138  actions:
  139    - "Update every vCenter Server to 9.1.2, 9.0.2.0300 or 8.0 U3m (VMware Cloud Foundation 5.x to 5.2.5 through KB88287), which fix this flaw and, per Broadcom's response matrix, the second Directory Service bypass of 2026-11-24 (some release notes list different CVEs), now as an emergency change, and until it is in, drop inbound TCP 2012 to vCenter from every address that is not an allowlisted management host, as Google's hardening guidance lists, after testing because TCP 2012 is the vCenter SSO control-interface RPC, because GTIG reports exploitation since early September and Broadcom lists no workaround."
  140    - "On every vCenter that was reachable from an internal host before the update, list the SSO and local administrators on vsphere.local that nobody created, review the SSO signing material and ESXi authorized_keys files, because the actor extracted the SAML signing key and created accounts, which updating does not undo."
  141  updates:
  142  … 2026-11-21T05:11:01Z improvement internal: Added the CISA Known Exploited Vulnerabilities listing of 2026-11-20 to the CVE-2026-123890 status and tags and CISA's alert to the sources; the entry already said the flaw is exploited, so nothing the reader acts on changed.
  151  … 2026-11-22T14:57:35Z improvement: CISA listed CVE-2026-123890 as exploited on 2026-11-20. GTIG ties the SSH enablement to the appliance management API and the credential reads to SSH sessions without naming a log that records them, and Broadcom also lists VMware vSphere Foundation 9.x as affected.
  159  … 2026-11-25T04:46:36Z update: Rapid7 published a root-cause analysis of the exploited Directory Service bypass, and a Metasploit module for it is in an open public pull request. Broadcom's VMSA-2026-0011 fixes a second Directory Service bypass, CVE-2026-123903, in vCenter 9.1.2 and 9.0.2.0300, so a 9.x vCenter on 9.1.1.0200 or 9.0.2.0200 needs a further update.
  168  … 2026-11-29T14:35:42Z correction internal: Broadcom's revision VMSA-2026-0009.1 (2026-11-20) and its Q&A of 2026-11-24 list VMware Tools for Windows 13.x and 12.3.x to 12.5.x for CVE-2026-123894; the parenthetical naming 12.x and 11.x, which belongs to CVE-2026-123918 in VMSA-2026-0011, is removed from the affected range.
  177    - at: "2026-12-06T15:15:36Z"
  178      run_id: 2026-12-06T1406Z-audit
  179      type: improvement
  180      internal: true
  181      summary: >
  182        Broadcom's VMSA-2026-0011 advisory, whose response matrix names vCenter 9.0.2.0300 as the fixed
  183        build for the 9.0 line, is now among the sources behind the upgrade action.
  184      fields: [evidence, sources]
  185  migrated_from: null
  186  ---
  187  
  188  Broadcom's advisory VMSA-2026-0009 of 2026-11-19 fixes CVE-2026-123890, an authentication bypass in the VMware Directory Service of vCenter that needs only network access (CVSS 3.1 9.8), with no workaround; it does not state exploitation ([Broadcom, 2026-11-19](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39495); [Broadcom, 2026-11-19](https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0009/README.md)). Google Threat Intelligence Group and Mandiant say ARMORY CASTLE, a suspected PRC-nexus actor, exploited it from early September 2026 with its BONESAW utility, in one intrusion ([GTIG, 2026-11-19](https://cloud.google.com/blog/topics/threat-intelligence/armory-castle-exploits-vsphere/)); BleepingComputer notes Broadcom has not confirmed it ([BleepingComputer, 2026-11-19](https://www.bleepingcomputer.com/news/security/vmware-patches-vcenter-zero-day-exploited-in-attacks-since-september/)), and CISA listed the flaw as exploited on 2026-11-20 ([CISA, 2026-11-20](https://www.cisa.gov/news-events/alerts/2026/11/20/cisa-adds-four-known-exploited-vulnerabilities-catalog)).
  189  
  190  The cause is a session-key disclosure over DCE/RPC in the rpc_srp_verifier service on TCP 2012: the SRP key getter checks neither that the caller authenticated nor that it owns the verifier, and the RPC context handles are predictable UUIDv1 values, so an attacker needs only network access to TCP 2012 and an existing SSO principal name ([Rapid7, 2026-11-24](https://www.rapid7.com/blog/post/ra-rapid7-analysis-vmware-vcenter-srp-authentication-bypass-to-root-cve-2026-123890)). Rapid7 chained the administrator session to a root shell on vCenter 8.0.2.00400 and describes a Metasploit module for the whole chain that sits in an open public pull request ([Rapid7, 2026-11-24](https://www.rapid7.com/blog/post/ra-rapid7-analysis-vmware-vcenter-srp-authentication-bypass-to-root-cve-2026-123890); [Metasploit pull request, 2026-11-20](https://github.com/rapid7/metasploit-framework/pull/22173)). In GTIG's intrusion the actor forged administrator SAML assertions after extracting the SAML signing key, switched SSH on through the appliance management API and reached ESXi hosts, where it planted an authorized_keys entry and extracted domain data from Windows guest disks ([GTIG, 2026-11-19](https://cloud.google.com/blog/topics/threat-intelligence/armory-castle-exploits-vsphere/)).
  191  
  192  Fixes for this flaw: vCenter 9.1.1.0200, 9.0.2.0200 and 8.0 U3m and VMware Cloud Foundation 5.2.5; vCenter 7.0 has no public fix ([Broadcom, 2026-11-19](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39495)). VMSA-2026-0011 of 2026-11-24 fixes a second Directory Service bypass, CVE-2026-123903, in 9.1.2 and 9.0.2.0300, so 9.1.1.0200 and 9.0.2.0200 leave it open while 8.0 U3m and 5.2.5 cover both ([Broadcom, 2026-11-24](https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0011/README.md)).
  193  
  194  **Exposure:** vCenter 7.0, 8.0, 9.0 and 9.1 before the fixed builds; the prerequisites are network access to TCP 2012 and a valid SSO principal name, and GTIG's actor reached vCenter from an internal Linux appliance, so exposure does not require an internet-facing vCenter ([Rapid7, 2026-11-24](https://www.rapid7.com/blog/post/ra-rapid7-analysis-vmware-vcenter-srp-authentication-bypass-to-root-cve-2026-123890); [GTIG, 2026-11-19](https://cloud.google.com/blog/topics/threat-intelligence/armory-castle-exploits-vsphere/)).
  195  
  196  **Detection:** in network telemetry, repeated calls to operation 1 of the SRP helper interface on TCP 2012 with no RPC authentication verifier and context UUIDs that differ mainly in their timestamp fields ([Rapid7, 2026-11-24](https://www.rapid7.com/blog/post/ra-rapid7-analysis-vmware-vcenter-srp-authentication-bypass-to-root-cve-2026-123890)), and sweeps of ports 2012, 5480 and 9080 from a Linux appliance that is not a management host ([GTIG, 2026-11-19](https://cloud.google.com/blog/topics/threat-intelligence/armory-castle-exploits-vsphere/)); in appliance logs, a database-transfer grant in the vmdird log, the SSH-settings request and a new local administrator in the vAPI endpoint access log and the SSH enablement itself in the appliance management log, then an SSH login followed by sudo ([Rapid7, 2026-11-24](https://www.rapid7.com/blog/post/ra-rapid7-analysis-vmware-vcenter-srp-authentication-bypass-to-root-cve-2026-123890)); on ESXi, vpxuser or root logins, a new authorized_keys entry and a hidden directory on a VMFS volume ([GTIG, 2026-11-19](https://cloud.google.com/blog/topics/threat-intelligence/armory-castle-exploits-vsphere/)). A forged SAML session looks like an administrator session, and because BONESAW extracts the SAML signing key the compromise check covers SSO and local administrators, signing material and ESXi keys from early September on ([GTIG, 2026-11-19](https://cloud.google.com/blog/topics/threat-intelligence/armory-castle-exploits-vsphere/)).
  197  
  198  **Triage:** a connection to TCP 2012 or an administrator SRP login alone proves nothing; the signal is the call pattern and log sequence above ([Rapid7, 2026-11-24](https://www.rapid7.com/blog/post/ra-rapid7-analysis-vmware-vcenter-srp-authentication-bypass-to-root-cve-2026-123890)).
  199  
  200  **Defender takeaway:** treat the update as an emergency change and move 9.x vCenter straight to 9.1.2 or 9.0.2.0300, which cover this flaw and the second bypass; until then GTIG's hardening guidance drops inbound TCP 2012 from non-allowlisted addresses, tested first because the port carries SSO traffic ([GTIG, 2026-11-19](https://cloud.google.com/blog/topics/threat-intelligence/armory-castle-exploits-vsphere/); [Broadcom, 2026-11-24](https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0011/README.md)).
  201  
  202  ## Improvement — 2026-11-22T14:57:35Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 67 words, lines 202-205
  206  ## Update — 2026-11-25T04:46:36Z
  207  
  208  Rapid7 published its technical analysis of CVE-2026-123890 on 2026-11-24: the SRP key getter checks neither authentication nor verifier ownership and its RPC context handles are predictable, the chain reaches a root shell on vCenter 8.0.2.00400, and a Metasploit module that does the whole chain is described ([Rapid7, 2026-11-24](https://www.rapid7.com/blog/post/ra-rapid7-analysis-vmware-vcenter-srp-authentication-bypass-to-root-cve-2026-123890)). That module is in an open public pull request to Metasploit ([Metasploit pull request, 2026-11-20](https://github.com/rapid7/metasploit-framework/pull/22173)). Broadcom's VMSA-2026-0011 of 2026-11-24 fixes a second Directory Service authentication bypass, CVE-2026-123903, in vCenter 9.1.2 and 9.0.2.0300; 8.0 U3m and VMware Cloud Foundation 5.2.5 already carry that fix, but 9.1.1.0200 and 9.0.2.0200, the builds named above for this flaw, do not ([Broadcom, 2026-11-24](https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0011/README.md)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 08fbd88231e9971af78932bea5c00a5e5298f9f9: removed [-...-], added {+...+}, @@ gives the line numbers)

@@ -98,0 +99,4 @@ sources:
  {+- url: "https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39626"+}
{+    publisher: "Broadcom (VMSA-2026-0011)"+}
{+    date: "2026-11-24"+}
{+    role: corroborating+}
@@ -106,0 +111,3 @@ evidence:
  {+- quote: "To remediate CVE-2026-123903 apply the patches listed in the 'Fixed Version' column of the 'Response Matrix' found below."+}
{+    publisher: "Broadcom (VMSA-2026-0011)"+}
{+    source_url: "https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39626"+}
@@ -169,0 +177,8 @@ updates:
  {+- at: "2026-12-06T15:15:36Z"+}
{+    run_id: 2026-12-06T1406Z-audit+}
{+    type: improvement+}
{+    internal: true+}
{+    summary: >+}
{+      Broadcom's VMSA-2026-0011 advisory, whose response matrix names vCenter 9.0.2.0300 as the fixed+}
{+      build for the 9.0 line, is now among the sources behind the upgrade action.+}
{+    fields: [evidence, sources]+}
