# review entries/2026-07-28/cve-2026-16812-arista-velocloud-orchestrator-exploited.md against f218f53cb69b0c1cddd97e6c03f48dd232f86e91 for 2026-12-27T1406Z-audit: current state and every change whole; collapsed: sources 2/3, evidence 3/3, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-16812 — Arista VeloCloud Orchestrator on-prem: unauthenticated OS command injection on an interface exposed by default, confirmed exploited (CVSS 10.0)"
    5  headline: "Arista patches an actively exploited unauthenticated command-injection flaw in on-prem VeloCloud Orchestrator"
    6  summary: >
    7    Arista disclosed CVE-2026-16812 on 2026-07-27, an unauthenticated OS command-injection flaw (CVSS 10.0) in on-prem VeloCloud Orchestrator, the management plane for a VeloCloud SD-WAN fleet, and states
    8    it is already being exploited in the wild; CISA added it to the Known Exploited Vulnerabilities catalog
    9    the same day. The orchestrator web interface is exposed by default, no configuration can prevent the
   10    exposure, and no tenant or operator credentials are required. Fixed builds are 5.2.3.14, 6.1.3.4 and
   11    6.4.2.4; because a compromised orchestrator may reach the Edge devices it
   12    manages, Arista says recovery may include credential rotation and validation of managed device state.
   13  discovered_at: "2026-07-28T04:45:00Z"
   14  updated_at: null
   15  event_date: "2026-07-27"
   16  run_id: 2026-07-28T0409Z-intel
   17  priority: critical
   18  immediate_action:
   19    title: "Patch or network-isolate every on-prem VeloCloud Orchestrator today"
   20    action: >
   21      Arista states this unauthenticated command-injection flaw in on-prem VeloCloud Orchestrator is already
   22      being exploited in the wild, and that the vulnerable interface is exposed by default with no
   23      configuration that can turn the exposure off. Upgrade to 5.2.3.14, 6.1.3.4 or 6.4.2.4 on the matching
   24      release train immediately; where the train in use has no fixed build, restrict the orchestrator web
   25      interface to trusted administrative networks, which is the only exposure-reducing control Arista
   26      offers — its other three mitigations are monitoring measures, not preventive ones. Treat any
   27      orchestrator that was network-reachable before patching as a compromise-assessment target — Arista
   28      warns that compromise of the orchestrator may extend to the VeloCloud Edge devices it manages, so
   29      rotate credentials, certificates and key material and validate managed-device state.
   30  tags: [vulnerabilities, actively-exploited, rce, pre-auth, cisa-kev, patch-available, default-config]
   31  regions: [global]
   32  sectors: [technology, telco]
   33  entities: []
   34  techniques: [T1190, T1059, T1072]
   35  affected_products: ["Arista VeloCloud Orchestrator On-Prem"]
   36  cves:
   37    - id: CVE-2026-16812
   38      cvss: "10.0"
   39      epss: null
   40      type: rce
   41      vector: zero-click
   42      auth: pre-auth
   43      status: [exploited, cisa-kev, patch-available]
   44      affected: "On-prem VCO 5.2.x before 5.2.3.14, 6.1.x before 6.1.3.4, 6.4.x before 6.4.2.4, and 7.0.x before 7.0.0.1; Arista notes end-of-support versions were not assessed. VCO Hosted and Dedicated are affected and patched by Arista; VeloCloud Gateway, VeloCloud Edge and Arista EOS-based products are not affected."
   45      fixed: "5.2.3.14 and later in the 5.2 train, 6.1.3.4 and later in the 6.1 train, 6.4.2.4 and later in the 6.4 train — the three builds Arista's Resolution section enumerates. The advisory's affected-software list implies 7.0.0.1 for the 7.0 train, but the Resolution section names no 7.0 build; operators on 7.0.x should confirm the fixed release with Arista TAC."
   46  sources:
        … 2 sources record(s) unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, lines 47-54
   55    - url: "https://www.arista.com/assets/data/SecurityAdvisories/CSAF/arista_networks_security_advisory_144_CSAF.json"
   56      publisher: "Arista Networks (CSAF file of advisory 0144)"
   57      date: "2026-07-28"
   58      role: primary
   59  closed_sources: []
   60  evidence:
        … 3 evidence record(s) unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, lines 61-66
   67  verification: multi-source
   68  sourcing_note: "Arista assigned the CVE and the score for its own product, and CISA's exploited-vulnerabilities listing of the same day confirms the exploitation it reports."
   69  confidence: high
   70  references: []
   71  deep_dive: false
   72  deep_dive_category: null
   73  org_triage: null
   74  classification:
   75    reliability: A
   76    credibility: 1
   77  watchlist_hit: false
   78  actions:
   79    - "Upgrade every on-prem VeloCloud Orchestrator to 5.2.3.14, 6.1.3.4 or 6.4.2.4 on its matching release train; where the train in use has no fixed build listed, restrict the orchestrator web interface to trusted administrative networks and open a TAC case, because no configuration disables the exposed functionality."
   80    - "For any on-prem VCO that was network-reachable before it was patched, review administrator activity after the upgrade, rotate orchestrator credentials, certificates and key material where it may have been compromised, and validate the configuration state of the VeloCloud Edge devices that orchestrator manages."
   81  updates:
   82    - at: "2026-12-31T07:44:21Z"
   83      run_id: 2026-12-27T1406Z-audit
   84      type: correction
   85      summary: >
   86        Hosted orchestrators are affected too, and Arista patches the Hosted and Dedicated ones itself. The
   87        flaw sits in an endpoint for CA rotation that needs no login.
   88      fields: [actions, body, cves, sources, sourcing_note, summary]
   89  migrated_from: null
   90  ---
   91  
   92  Arista disclosed CVE-2026-16812 on 2026-07-27: an improper-neutralisation flaw (CWE-78, OS command injection) in on-prem VeloCloud Orchestrator (VCO) that lets a remote attacker reach "privileged internal functionality" and act on the orchestrator host, scored 10.0 on both CVSS 3.1 and CVSS 4.0 ([Arista, 2026-07-27](https://www.arista.com/en/support/advisories-notices/security-advisory/24364-security-advisory-0144)). Two properties make this worse than the score alone suggests. First, there is no exploitation precondition to remove: Arista states the interface "is exposed by default", that "[t]here is no configuration that can prevent the exposure", and that tenant or operator credentials are not required — the only reachability control is network placement ([Arista, 2026-07-27](https://www.arista.com/en/support/advisories-notices/security-advisory/24364-security-advisory-0144)). Second, VCO is a management plane, not an edge device: Arista's own post-remediation guidance warns that "[c]ompromises to the VCO platform may allow attackers access to the VeloCloud Edge devices as well", so the blast radius is the managed SD-WAN fleet rather than one appliance ([Arista, 2026-07-27](https://www.arista.com/en/support/advisories-notices/security-advisory/24364-security-advisory-0144)).
   93  
   94  Exploitation is not a projection. Arista states the issue "was discovered externally and is known to be actively exploited", and CISA added CVE-2026-16812 to the Known Exploited Vulnerabilities catalog on the day of disclosure ([CISA, 2026-07-27](https://www.cisa.gov/news-events/alerts/2026/07/27/cisa-adds-two-known-exploited-vulnerabilities-catalog)). Affected are on-prem VCO 5.2.x before 5.2.3.14, 6.1.x before 6.1.3.4, 6.4.x before 6.4.2.4 and 7.0.x before 7.0.0.1; Arista's Resolution section enumerates fixed builds for the 5.2, 6.1 and 6.4 trains only, so 7.0.x operators should confirm their target release with the vendor rather than assume one. Hosted and Dedicated orchestrators were still being patched when the advisory appeared, and VeloCloud Gateway, VeloCloud Edge and the Arista EOS-based product lines are not in scope ([Arista, 2026-07-27](https://www.arista.com/en/support/advisories-notices/security-advisory/24364-security-advisory-0144)).
   95  
   96  Detection, telemetry class first: the orchestrator's own web-access and reverse-proxy logs are the primary surface — Arista directs operators to requests carrying unusual URL-like path components, encoded characters or references to local or internal services, and to elevated request rates against the management interface. Pair that with backend application and system logs around the same timestamps for command execution, file creation, database export or archive artifacts that no administrator session accounts for, and with egress telemetry for outbound HTTP/HTTPS originating from the orchestrator host itself ([Arista, 2026-07-27](https://www.arista.com/en/support/advisories-notices/security-advisory/24364-security-advisory-0144)). The discriminator that carries the most weight here is directionality and provenance rather than payload shape: a management appliance legitimately receives administrative sessions and pushes configuration to its managed Edge devices, but it has little reason to originate arbitrary outbound web traffic, and configuration changes or privileged maintenance actions that correlate to no operator session are the anomaly Arista itself flags — the vendor states plainly that no single definitive indicator of compromise exists for this issue, so sequence and correlation carry the detection rather than any one artifact. Hardening is limited to what network placement can buy: Arista's interim control is restricting the web interface to trusted administrative networks, since the exposed functionality cannot be switched off in configuration.
   97  
   98  ## Correction — 2026-12-31T07:44:21Z
   99  
  100  Hosted orchestrators are affected too, as the advisory's revision of 3 August adds, and Arista patches the Hosted and Dedicated ones itself. After a compromise, Arista says, recovery may include credential rotation and a check of the managed devices ([Arista, 2026-07-27](https://www.arista.com/en/support/advisories-notices/security-advisory/24364-security-advisory-0144)). Its CSAF file places the flaw in an endpoint for CA rotation that needs no login ([Arista CSAF, 2026-07-28](https://www.arista.com/assets/data/SecurityAdvisories/CSAF/arista_networks_security_advisory_144_CSAF.json)), so look for requests to it in the web logs.

## This fire's changes, word by word (git diff -U0 --word-diff=plain f218f53cb69b0c1cddd97e6c03f48dd232f86e91: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -7,2 +7 @@ summary: >
… disclosed CVE-2026-16812 on 2026-07-27, an unauthenticated OS command-injection flaw (CVSS [-10.0,-]
[-  CWE-78)-]{+10.0)+} in on-prem VeloCloud Orchestrator, the management plane for a VeloCloud …
@@ -12,3 +11,2 @@ summary: >
  [-6.4.2.4 on their respective trains;-]{+6.4.2.4;+} because a compromised orchestrator may reach the Edge devices it
  manages, [-Arista's post-remediation steps call for-]{+Arista says recovery may include+} credential rotation and validation of managed device [-state, not just an upgrade.-]{+state.+}
@@ -15,0 +14 @@ discovered_at: "2026-07-28T04:45:00Z"
{+updated_at: null+}
@@ -45 +44 @@ cves:
… notes end-of-support versions were not assessed. VCO Hosted and Dedicated [-were patched before the advisory published,-]{+are affected+} and {+patched by Arista;+} VeloCloud Gateway, VeloCloud Edge and Arista EOS-based products are not …
@@ -55,0 +55,4 @@ sources:
  {+- url: "https://www.arista.com/assets/data/SecurityAdvisories/CSAF/arista_networks_security_advisory_144_CSAF.json"+}
{+    publisher: "Arista Networks (CSAF file of advisory 0144)"+}
{+    date: "2026-07-28"+}
{+    role: primary+}
@@ -65 +68 @@ verification: multi-source
sourcing_note: "Arista [-is-]{+assigned+} the[-CNA for this-] CVE and[-is-] the [-primary disclosing party-]{+score+} for its own [-product (reliability A); both CVSS strings quoted here are Arista's own, and the identifier-]{+product,+} and[-scoring were additionally verified against the NVD record during this run. Its exploitation statement is corroborated independently by-] CISA's [-addition-]{+exploited-vulnerabilities listing+} of the[-CVE to the Known Exploited Vulnerabilities catalog on the-] same [-day, which is why credibility is 1. Arista publishes attacker source addresses in its own advisory; those are deliberately not reproduced here — operators should take them from the vendor page directly. Arista's advisory describes-]{+day confirms+} the [-flaw only as reachable 'privileged internal functionality' and does not name the vulnerable component or endpoint, so no component-level detail is asserted below."-]{+exploitation it reports."+}
@@ -67 +69,0 @@ confidence: high
[-update_of: null-]
@@ -78 +80,9 @@ actions:
… any on-prem VCO that was network-reachable before it was patched, [-complete Arista's post-remediation steps rather than stopping at-]{+review administrator activity after+} the [-upgrade —-]{+upgrade,+} rotate orchestrator credentials, certificates and key [-material,-]{+material where it may have been compromised,+} and validate the configuration state of the VeloCloud Edge devices …
{+updates:+}
{+  - at: "2026-12-31T07:44:21Z"+}
{+    run_id: 2026-12-27T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      Hosted orchestrators are affected too, and Arista patches the Hosted and Dedicated ones itself. The+}
{+      flaw sits in an endpoint for CA rotation that needs no login.+}
{+    fields: [actions, body, cves, sources, sourcing_note, summary]+}
@@ -84 +94 @@ Arista disclosed CVE-2026-16812 on 2026-07-27: an improper-neutralisation flaw (
… vendor rather than assume one. Hosted and Dedicated orchestrators were {+still being+} patched [-ahead of-]{+when+} the [-advisory,-]{+advisory appeared,+} and VeloCloud Gateway, VeloCloud Edge and the Arista EOS-based product …
@@ -86,0 +97,4 @@ Detection, telemetry class first: the orchestrator's own web-access and reverse-

{+## Correction — 2026-12-31T07:44:21Z+}

{+Hosted orchestrators are affected too, as the advisory's revision of 3 August … (70 words, whole in the current state above) … CSAF, 2026-07-28](https://www.arista.com/assets/data/SecurityAdvisories/CSAF/arista_networks_security_advisory_144_CSAF.json)), so look for requests to it in the web logs.+}
