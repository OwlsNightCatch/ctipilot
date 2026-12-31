# review entries/2026-08-22/cve-2026-19586-tp-link-omada-openvpn-preauth-injection.md against 2fa6ea32897234577429083bac346b7f1c0f298b for 2026-12-27T1406Z-audit: current state and every change whole; collapsed: sources 2/3, evidence 3/3, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-19586 — TP-Link Omada gateways: attacker-supplied data during OpenVPN connection establishment reaches command execution before authentication completes (CVSS 4.0 9.3)"
    5  headline: "The fixed-firmware table runs to nineteen rows, and two units sharing a model name need different builds"
    6  summary: >
    7    TP-Link's advisory of 2026-08-20 discloses a pre-authentication OS command injection in Omada gateways
    8    configured as an OpenVPN server (CVE-2026-19586, CVSS 4.0 9.3), alongside a cleartext dynamic-DNS
    9    credential transmission (CVE-2026-19683, 6.3) and an unauthenticated captive-portal session termination
   10    (CVE-2026-9033, 6.0). The command injection needs a reachable OpenVPN Server; its finder, who published a
   11    proof of concept, says the feature is off by default but commonly turned on. Fixed builds differ by model and
   12    hardware revision, and the interim workaround is to disable the feature or restrict it to trusted source
   13    addresses. No source reports exploitation as of 2026-12-27.
   14  discovered_at: "2026-08-22T04:58:00Z"
   15  updated_at: null
   16  event_date: "2026-08-20"
   17  run_id: 2026-08-22T0410Z-intel
   18  priority: high
   19  immediate_action: null
   20  tags: [vulnerabilities, rce, pre-auth, info-disclosure, dos, poc-public, patch-available]
   21  regions: [global]
   22  sectors: [public-sector, telco]
   23  entities: []
   24  techniques: [T1190, T1040, T1499]
   25  affected_products: ["TP-Link Omada Gateway ER605", "TP-Link Omada Gateway ER605W", "TP-Link Omada Gateway ER7206", "TP-Link Omada Gateway ER7212PC", "TP-Link Omada Gateway ER7406", "TP-Link Omada Gateway ER707-M2", "TP-Link Omada Gateway ER7412-M2", "TP-Link Omada Gateway ER8411", "TP-Link Omada Gateway ER706W", "TP-Link Omada Gateway ER706W-4G", "TP-Link Omada Gateway ER706WP-4G", "TP-Link Omada Gateway ER703WP-4G-Outdoor", "TP-Link Omada Gateway ER603WP-4G-Outdoor", "TP-Link Omada Gateway ER701-5G-Outdoor", "TP-Link Omada Gateway DR3150", "TP-Link Omada Gateway DR3220v-4G", "TP-Link Omada Gateway DR3650v", "TP-Link Omada Gateway DR3650v-4G"]
   26  cves:
   27    - id: CVE-2026-19586
   28      cvss: "9.3"
   29      epss: null
   30      type: rce
   31      vector: zero-click
   32      auth: pre-auth
   33      status: [poc-public, patch-available]
   34      affected: "Omada gateways operating as an OpenVPN Server, on builds below the per-model fixed firmware in the vendor's remediation table"
   35      fixed: "per model and hardware version — e.g. ER605 v2 2.4.4 Build 20260630, ER7206 v2 2.3.5 Build 20260625, ER7212PC v2 2.4.3 Build 20260722, ER706W-4G v1 1.2.6 Build 20260723 Rel.41321 but ER706W-4G v2 2.1.11 Build 20260723 Rel.41624"
   36    - id: CVE-2026-19683
   37      cvss: "6.3"
   38      epss: null
   39      type: info-disclosure
   40      vector: zero-click
   41      auth: pre-auth
   42      status: [patch-available]
   43      affected: "Omada gateways using Dynamic DNS authentication, on builds below the per-model fixed firmware"
   44      fixed: "same per-model firmware table as CVE-2026-19586"
   45    - id: CVE-2026-9033
   46      cvss: "6.0"
   47      epss: null
   48      type: dos
   49      vector: zero-click
   50      auth: pre-auth
   51      status: [patch-available]
   52      affected: "Omada gateways running the captive-portal service, on builds below the per-model fixed firmware"
   53      fixed: "same per-model firmware table as CVE-2026-19586"
   54  sources:
        … 2 sources record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 55-62
   63    - url: "https://mattg.systems/posts/cve-2026-19586/"
   64      publisher: "Matt Graham (finder)"
   65      date: "2026-08-21"
   66      role: primary
   67  closed_sources: []
   68  evidence:
        … 3 evidence record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 69-74
   75  verification: multi-source
   76  sourcing_note: >
   77    TP-Link's advisory covers all three flaws and BSI CERT-Bund relays it. The finder's own analysis covers CVE-2026-19586 only.
   78  confidence: high
   79  references: []
   80  deep_dive: false
   81  deep_dive_category: null
   82  org_triage: null
   83  classification:
   84    reliability: A
   85    credibility: 1
   86  watchlist_hit: false
   87  actions:
   88    - "Inventory Omada gateways against TP-Link's per-model, per-hardware-version remediation table and upgrade any unit below its own row — the table is keyed on hardware revision, not model name, so ER706W-4G v1 needs 1.2.6 Build 20260723 Rel.41321 while v2 needs 2.1.11 Build 20260723 Rel.41624. Where a unit cannot be upgraded this week and OpenVPN Server is enabled, apply the vendor's stated workaround: disable that feature, or restrict the OpenVPN service to trusted source addresses so it is not answering the public internet."
   89  updates:
   90    - at: "2026-12-27T14:57:31Z"
   91      run_id: 2026-12-27T1406Z-audit
   92      type: improvement
   93      summary: >
   94        A proof of concept for CVE-2026-19586 is public, which the first version denied. It needs only a
   95        switched-on OpenVPN server, which is off by default, and it leaves a trace in the gateway's VPN log.
   96      fields: [body, classification, cves, sources, sourcing_note, summary, tags]
   97  migrated_from: null
   98  ---
   99  
  100  TP-Link's advisory of 2026-08-20 covers three flaws in the Omada gateway line, its small-business and branch-office routing and firewall platform, and the one that decides the patch sequence is CVE-2026-19586. The vendor states the flaw is a pre-authentication OS command injection in gateways configured to operate as an OpenVPN server, caused by insufficient validation of client-supplied data during OpenVPN connection establishment, letting an unauthenticated remote attacker supply crafted input that influences backend command execution logic *before authentication completes* ([TP-Link PSIRT, 2026-08-20](https://support.omadanetworks.com/us/document/132084/)). Its own score is CVSS 4.0 9.3 with the vector `CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:H/VI:H/VA:H/SC:L/SI:L/SA:L` — network-reachable, no attack requirements beyond reachability, no privileges, no user interaction ([TP-Link PSIRT, 2026-08-20](https://support.omadanetworks.com/us/document/132084/)). The two lesser flaws are worth knowing but do not drive the timeline: CVE-2026-19683 (6.3) has the gateway transmitting dynamic-DNS authentication credentials in the clear, and CVE-2026-9033 (6.0) lets an unauthenticated attacker with network access to the captive-portal service terminate active sessions or clear all of them, scored for adjacent-network access rather than open internet reach ([TP-Link PSIRT, 2026-08-20](https://support.omadanetworks.com/us/document/132084/)).
  101  
  102  Two properties of the disclosure matter more than the score. The first is the precondition, which the vendor states explicitly: exploitation requires the OpenVPN Server feature to be enabled, the VPN service to be reachable by the attacker, and the attacker to be able to initiate an OpenVPN connection attempt ([TP-Link PSIRT, 2026-08-20](https://support.omadanetworks.com/us/document/132084/)). That is a real narrowing, since a gateway with no OpenVPN server configured is not exposed to this bug, but on a device class bought to terminate branch and home-office VPN tunnels it needs checking. Matt Graham, who found the flaw, says the feature "is off by default but commonly turned on to provide remote access to a business gateway" ([Matt Graham, 2026-08-21](https://mattg.systems/posts/cve-2026-19586/)). The second is the remediation table: the vendor names nineteen rows across eighteen model names, and on the one name that repeats the fixed build differs by hardware revision — ER706W-4G v1 is fixed at 1.2.6 Build 20260723 Rel.41321 while ER706W-4G v2 is fixed at 2.1.11 Build 20260723 Rel.41624 ([TP-Link PSIRT, 2026-08-20](https://support.omadanetworks.com/us/document/132084/)). An inventory keyed on model name alone will therefore mark some units patched that are not. Several fixed builds are dated late June and July 2026, weeks before the CVE identifiers were published, so parts of an estate on current firmware may already be closed.
  103  
  104  No source reports exploitation of any of the three as of 2026-12-27. The finder has published a proof of concept for CVE-2026-19586 that runs commands as root through a crafted username, before the password is checked ([Matt Graham, 2026-08-21](https://mattg.systems/posts/cve-2026-19586/)). The gateway's own VPN log is the first place to look: a line "User does not exist" whose username holds a double quote or script code is an attempt ([Matt Graham, 2026-08-21](https://mattg.systems/posts/cve-2026-19586/)). Also look for OpenVPN connection attempts that fail or terminate abnormally without a subsequent authenticated session, unexpected configuration changes or administrative sessions on the gateway shortly after such an attempt, and outbound connections initiated *by the gateway itself* to destinations that are not its management platform, update service or configured tunnel peers. For CVE-2026-19683 the observable is different and simpler: dynamic-DNS credentials crossing a network segment in the clear are recoverable by anything with visibility on that path, so the question to answer is which segment the gateway's DDNS updates traverse and who else sits on it. **Triage:** failed OpenVPN handshakes are ordinary background noise on any internet-facing VPN concentrator — misconfigured clients, expired certificates and scanners all produce them — so volume alone discriminates nothing. What separates this from noise is sequence rather than count: a connection attempt in the pre-authentication phase followed by activity the gateway should not originate, whether that is a new administrative session, a configuration write, or an outbound connection to an unfamiliar destination from the device itself.
  105  
  106  ## Improvement — 2026-12-27T14:57:31Z
  107  
  108  A proof of concept for CVE-2026-19586 is public, which the first version denied. Matt Graham, who found the flaw, runs commands as root through a crafted username, and the only condition is that the OpenVPN server is switched on. It is off by default, on UDP port 1194 ([Matt Graham, 2026-08-21](https://mattg.systems/posts/cve-2026-19586/)).
  109  
  110  An attempt leaves a line "User does not exist" with a quote or script code in the username in the gateway's VPN log ([Matt Graham, 2026-08-21](https://mattg.systems/posts/cve-2026-19586/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 2fa6ea32897234577429083bac346b7f1c0f298b: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -10,6 +10,4 @@ summary: >
  (CVE-2026-9033, 6.0). [-Exploitation of the-]{+The+} command injection [-requires the-]{+needs a reachable+} OpenVPN [-Server-]{+Server; its finder, who published a+}
{+  proof of concept, says the+} feature[-to be-]
[-  enabled and reachable, and no source states whether it-] is [-on-]{+off by default but commonly turned on. Fixed builds differ+} by[-default. The vendor's own remediation-]
[-  table covers nineteen rows across eighteen-] model [-names — including two-]{+and+}
  hardware [-revisions of the one-]
[-  repeated name that need different fixed builds —-]{+revision,+} and [-its stated-]{+the+} interim workaround is to disable the[-OpenVPN Server-] feature or restrict [-the service-]{+it+} to trusted source
  addresses. No [-exploitation, scanning-]
[-  or public proof-of-concept is reported by any source.-]{+source reports exploitation as of 2026-12-27.+}
@@ -16,0 +15 @@ discovered_at: "2026-08-22T04:58:00Z"
{+updated_at: null+}
@@ -21 +20 @@ immediate_action: null
tags: [vulnerabilities, rce, pre-auth, info-disclosure, dos, {+poc-public,+} patch-available]
@@ -34 +33 @@ cves:
    status: [-[patch-available]-]{+[poc-public, patch-available]+}
@@ -63,0 +63,4 @@ sources:
  {+- url: "https://mattg.systems/posts/cve-2026-19586/"+}
{+    publisher: "Matt Graham (finder)"+}
{+    date: "2026-08-21"+}
{+    role: primary+}
@@ -74,9 +77 @@ sourcing_note: >
  [-The vendor's own-]{+TP-Link's+} advisory [-is the primary and supplies every per-CVE score, vector, root cause,-]
[-  precondition-]{+covers all three flaws+} and[-fixed build;-] BSI [-CERT-Bund's CSAF record-]{+CERT-Bund+} relays[-it to a European constituency and is-]
[-  what surfaced it, but it carries no independent assessment, so the credibility rating is 2 rather than 1 —-]
[-  one assessor with two publishers. The vendor page is reachable only at its specific document-ID path;-]
[-  the advisory landing and search pages are a JavaScript-only application that returns no content to a-]
[-  plain fetch, which is why an earlier pass this run reached only the NVD records. One question is-]
[-  genuinely unresolved rather than omitted: neither TP-Link's advisory nor BSI's record states whether the-]
[-  OpenVPN Server feature is enabled or disabled by default on these gateways, so the size of the exposed-]
[-  population cannot be inferred from the disclosure and the entry does not guess at-] it. {+The finder's own analysis covers CVE-2026-19586 only.+}
@@ -84 +78,0 @@ confidence: high
[-update_of: null-]
@@ -91 +85 @@ classification:
  credibility: [-2-]{+1+}
@@ -94,0 +89,8 @@ actions:
{+updates:+}
{+  - at: "2026-12-27T14:57:31Z"+}
{+    run_id: 2026-12-27T1406Z-audit+}
{+    type: improvement+}
{+    summary: >+}
{+      A proof of concept for CVE-2026-19586 is public, which the first version denied. It needs only a+}
{+      switched-on OpenVPN server, which is off by default, and it leaves a trace in the gateway's VPN log.+}
{+    fields: [body, classification, cves, sources, sourcing_note, summary, tags]+}
@@ -100 +102,7 @@ TP-Link's advisory of 2026-08-20 covers three flaws in the Omada gateway line, i
… OpenVPN connection attempt ([TP-Link PSIRT, 2026-08-20](https://support.omadanetworks.com/us/document/132084/)). That is a real [-narrowing —-]{+narrowing, since+} a gateway with no OpenVPN server configured is not exposed to this [-bug —-]{+bug,+} but on a device class bought[-precisely-] to terminate branch and home-office VPN [-tunnels,-]{+tunnels+} it [-is not a narrowing anyone should assume applies to their estate without-]{+needs+} checking. [-Neither-]{+Matt Graham, who found+} the [-vendor nor BSI states whether-]{+flaw, says+} the feature [-ships on or-]{+"is+} off by [-default, so the size of the exposed population is not knowable from the disclosure.-]{+default but commonly turned on to provide remote access to a business gateway" ([Matt Graham, 2026-08-21](https://mattg.systems/posts/cve-2026-19586/)).+} The second is the remediation [-table, which is more granular than the model list in the CVE records:-]{+table:+} the vendor names nineteen rows across eighteen model names, and …

{+No source reports exploitation of any of the three as of 2026-12-27. … (244 words, whole in the current state above) … or an outbound connection to an unfamiliar destination from the device itself.+}

{+## Improvement — 2026-12-27T14:57:31Z+}

{+A proof of concept for CVE-2026-19586 is public, which the first version … (51 words, whole in the current state above) … It is off by default, on UDP port 1194 ([Matt Graham, 2026-08-21](https://mattg.systems/posts/cve-2026-19586/)).+}
@@ -102 +110 @@ Two properties of the disclosure matter more than the score. The first is the pr
[-No source reports exploitation, scanning activity or-]{+An attempt leaves+} a [-public proof-of-concept for any of the three, and BSI's advisory adds no exploitation claim of its own. Detection here is thin by nature and the entry-]{+line "User+} does not [-pretend otherwise: the vulnerable code runs inside the gateway's own OpenVPN service, so the observable is on the device rather than on the wire — gateway system and VPN service logs showing OpenVPN connection attempts that fail or terminate abnormally without-]{+exist" with+} a [-subsequent authenticated session, unexpected configuration changes or administrative sessions on the gateway shortly after such an attempt, and outbound connections initiated *by the gateway itself* to destinations that are not its management platform, update service-]{+quote+} or [-configured tunnel peers. For CVE-2026-19683 the observable is different and simpler: dynamic-DNS credentials crossing a network segment-]{+script code+} in the [-clear are recoverable by anything with visibility on that path, so the question to answer is which segment-]{+username in+} the gateway's[-DDNS updates traverse and who else sits on it. **Triage:** failed OpenVPN handshakes are ordinary background noise on any internet-facing-] VPN [-concentrator — misconfigured clients, expired certificates and scanners all produce them — so volume alone discriminates nothing. What separates this from noise is sequence rather than count: a connection attempt in the pre-authentication phase followed by activity the gateway should not originate, whether that is a new administrative session, a configuration write, or an outbound connection to an unfamiliar destination from the device itself.-]{+log ([Matt Graham, 2026-08-21](https://mattg.systems/posts/cve-2026-19586/)).+}
