# review entries/2026-08-22/cve-2026-19586-tp-link-omada-openvpn-preauth-injection.md against 2fa6ea32897234577429083bac346b7f1c0f298b for 2026-12-27T1406Z-audit: current state and every change whole; collapsed: sources 2/2, evidence 3/3, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-19586 — TP-Link Omada gateways: attacker-supplied data during OpenVPN connection establishment reaches command execution before authentication completes (CVSS 4.0 9.3)"
    5  headline: "The fixed-firmware table runs to nineteen rows, and two units sharing a model name need different builds"
    6  summary: >
    7    TP-Link's advisory of 2026-08-20 discloses a pre-authentication OS command injection in Omada gateways
    8    configured as an OpenVPN server (CVE-2026-19586, CVSS 4.0 9.3), alongside a cleartext dynamic-DNS
    9    credential transmission (CVE-2026-19683, 6.3) and an unauthenticated captive-portal session termination
   10    (CVE-2026-9033, 6.0). Exploitation of the command injection requires the OpenVPN Server feature to be
   11    enabled and reachable, and no source states whether it is on by default. The vendor's own remediation
   12    table covers nineteen rows across eighteen model names — including two hardware revisions of the one
   13    repeated name that need different fixed builds — and its stated interim workaround is to disable the
   14    OpenVPN Server feature or restrict the service to trusted source addresses. No exploitation, scanning
   15    or public proof-of-concept is reported by any source.
   16  discovered_at: "2026-08-22T04:58:00Z"
   17  updated_at: null
   18  event_date: "2026-08-20"
   19  run_id: 2026-08-22T0410Z-intel
   20  priority: high
   21  immediate_action: null
   22  tags: [vulnerabilities, rce, pre-auth, info-disclosure, dos, patch-available]
   23  regions: [global]
   24  sectors: [public-sector, telco]
   25  entities: []
   26  techniques: [T1190, T1040, T1499]
   27  affected_products: ["TP-Link Omada Gateway ER605", "TP-Link Omada Gateway ER605W", "TP-Link Omada Gateway ER7206", "TP-Link Omada Gateway ER7212PC", "TP-Link Omada Gateway ER7406", "TP-Link Omada Gateway ER707-M2", "TP-Link Omada Gateway ER7412-M2", "TP-Link Omada Gateway ER8411", "TP-Link Omada Gateway ER706W", "TP-Link Omada Gateway ER706W-4G", "TP-Link Omada Gateway ER706WP-4G", "TP-Link Omada Gateway ER703WP-4G-Outdoor", "TP-Link Omada Gateway ER603WP-4G-Outdoor", "TP-Link Omada Gateway ER701-5G-Outdoor", "TP-Link Omada Gateway DR3150", "TP-Link Omada Gateway DR3220v-4G", "TP-Link Omada Gateway DR3650v", "TP-Link Omada Gateway DR3650v-4G"]
   28  cves:
   29    - id: CVE-2026-19586
   30      cvss: "9.3"
   31      epss: null
   32      type: rce
   33      vector: zero-click
   34      auth: pre-auth
   35      status: [patch-available]
   36      affected: "Omada gateways operating as an OpenVPN Server, on builds below the per-model fixed firmware in the vendor's remediation table"
   37      fixed: "per model and hardware version — e.g. ER605 v2 2.4.4 Build 20260630, ER7206 v2 2.3.5 Build 20260625, ER7212PC v2 2.4.3 Build 20260722, ER706W-4G v1 1.2.6 Build 20260723 Rel.41321 but ER706W-4G v2 2.1.11 Build 20260723 Rel.41624"
   38    - id: CVE-2026-19683
   39      cvss: "6.3"
   40      epss: null
   41      type: info-disclosure
   42      vector: zero-click
   43      auth: pre-auth
   44      status: [patch-available]
   45      affected: "Omada gateways using Dynamic DNS authentication, on builds below the per-model fixed firmware"
   46      fixed: "same per-model firmware table as CVE-2026-19586"
   47    - id: CVE-2026-9033
   48      cvss: "6.0"
   49      epss: null
   50      type: dos
   51      vector: zero-click
   52      auth: pre-auth
   53      status: [patch-available]
   54      affected: "Omada gateways running the captive-portal service, on builds below the per-model fixed firmware"
   55      fixed: "same per-model firmware table as CVE-2026-19586"
   56  sources:
        … 2 sources record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 57-64
   65  closed_sources: []
   66  evidence:
        … 3 evidence record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 67-72
   73  verification: single-source
   74  sourcing_note: >
   75    TP-Link's advisory is the one assessment of these flaws, and BSI CERT-Bund relays it. Neither states
   76    whether the OpenVPN Server feature is enabled by default on these gateways.
   77  confidence: high
   78  references: []
   79  deep_dive: false
   80  deep_dive_category: null
   81  org_triage: null
   82  classification:
   83    reliability: A
   84    credibility: 2
   85  watchlist_hit: false
   86  actions:
   87    - "Inventory Omada gateways against TP-Link's per-model, per-hardware-version remediation table and upgrade any unit below its own row — the table is keyed on hardware revision, not model name, so ER706W-4G v1 needs 1.2.6 Build 20260723 Rel.41321 while v2 needs 2.1.11 Build 20260723 Rel.41624. Where a unit cannot be upgraded this week and OpenVPN Server is enabled, apply the vendor's stated workaround: disable that feature, or restrict the OpenVPN service to trusted source addresses so it is not answering the public internet."
   88  updates:
   89    - at: "2026-12-27T14:57:31Z"
   90      run_id: 2026-12-27T1406Z-audit
   91      type: improvement
   92      summary: >
   93        The assessment rests on one source, TP-Link's own advisory, which BSI CERT-Bund relays without
   94        adding to it.
   95      fields: [body, sourcing_note, verification]
   96  migrated_from: null
   97  ---
   98  
   99  TP-Link's advisory of 2026-08-20 covers three flaws in the Omada gateway line, its small-business and branch-office routing and firewall platform, and the one that decides the patch sequence is CVE-2026-19586. The vendor states the flaw is a pre-authentication OS command injection in gateways configured to operate as an OpenVPN server, caused by insufficient validation of client-supplied data during OpenVPN connection establishment, letting an unauthenticated remote attacker supply crafted input that influences backend command execution logic *before authentication completes* ([TP-Link PSIRT, 2026-08-20](https://support.omadanetworks.com/us/document/132084/)). Its own score is CVSS 4.0 9.3 with the vector `CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:H/VI:H/VA:H/SC:L/SI:L/SA:L` — network-reachable, no attack requirements beyond reachability, no privileges, no user interaction ([TP-Link PSIRT, 2026-08-20](https://support.omadanetworks.com/us/document/132084/)). The two lesser flaws are worth knowing but do not drive the timeline: CVE-2026-19683 (6.3) has the gateway transmitting dynamic-DNS authentication credentials in the clear, and CVE-2026-9033 (6.0) lets an unauthenticated attacker with network access to the captive-portal service terminate active sessions or clear all of them, scored for adjacent-network access rather than open internet reach ([TP-Link PSIRT, 2026-08-20](https://support.omadanetworks.com/us/document/132084/)).
  100  
  101  Two properties of the disclosure matter more than the score. The first is the precondition, which the vendor states explicitly: exploitation requires the OpenVPN Server feature to be enabled, the VPN service to be reachable by the attacker, and the attacker to be able to initiate an OpenVPN connection attempt ([TP-Link PSIRT, 2026-08-20](https://support.omadanetworks.com/us/document/132084/)). That is a real narrowing — a gateway with no OpenVPN server configured is not exposed to this bug — but on a device class bought precisely to terminate branch and home-office VPN tunnels, it is not a narrowing anyone should assume applies to their estate without checking. Neither the vendor nor BSI states whether the feature ships on or off by default, so the size of the exposed population is not knowable from the disclosure. The second is the remediation table: the vendor names nineteen rows across eighteen model names, and on the one name that repeats the fixed build differs by hardware revision — ER706W-4G v1 is fixed at 1.2.6 Build 20260723 Rel.41321 while ER706W-4G v2 is fixed at 2.1.11 Build 20260723 Rel.41624 ([TP-Link PSIRT, 2026-08-20](https://support.omadanetworks.com/us/document/132084/)). An inventory keyed on model name alone will therefore mark some units patched that are not. Several fixed builds are dated late June and July 2026, weeks before the CVE identifiers were published, so parts of an estate on current firmware may already be closed.
  102  
  103  No source reported exploitation, scanning activity (as of 2026-08-22) or a public proof-of-concept for any of the three, and BSI's advisory adds no exploitation claim of its own. Detection here is thin by nature: the vulnerable code runs inside the gateway's own OpenVPN service, so the observable is on the device rather than on the wire — gateway system and VPN service logs showing OpenVPN connection attempts that fail or terminate abnormally without a subsequent authenticated session, unexpected configuration changes or administrative sessions on the gateway shortly after such an attempt, and outbound connections initiated *by the gateway itself* to destinations that are not its management platform, update service or configured tunnel peers. For CVE-2026-19683 the observable is different and simpler: dynamic-DNS credentials crossing a network segment in the clear are recoverable by anything with visibility on that path, so the question to answer is which segment the gateway's DDNS updates traverse and who else sits on it. **Triage:** failed OpenVPN handshakes are ordinary background noise on any internet-facing VPN concentrator — misconfigured clients, expired certificates and scanners all produce them — so volume alone discriminates nothing. What separates this from noise is sequence rather than count: a connection attempt in the pre-authentication phase followed by activity the gateway should not originate, whether that is a new administrative session, a configuration write, or an outbound connection to an unfamiliar destination from the device itself.
  104  
  105  ## Improvement — 2026-12-27T14:57:31Z
  106  
  107  The assessment rests on one source, TP-Link's own advisory, which BSI CERT-Bund relays without adding to it ([TP-Link PSIRT, 2026-08-20](https://support.omadanetworks.com/us/document/132084/)). The CVE record lists the affected builds per hardware revision as the vendor's table does, so an inventory can be matched against either.

## This fire's changes, word by word (git diff -U0 --word-diff=plain 2fa6ea32897234577429083bac346b7f1c0f298b: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -16,0 +17 @@ discovered_at: "2026-08-22T04:58:00Z"
{+updated_at: null+}
@@ -72 +73 @@ evidence:
verification: [-multi-source-]{+single-source+}
@@ -74,9 +75,2 @@ sourcing_note: >
  [-The vendor's own-]{+TP-Link's+} advisory is the [-primary and supplies every per-CVE score, vector, root cause,-]
[-  precondition-]{+one assessment of these flaws,+} and[-fixed build;-] BSI [-CERT-Bund's CSAF record-]{+CERT-Bund+} relays [-it to a European constituency and is-]
[-  what surfaced it, but it carries no independent assessment, so the credibility rating is 2 rather than 1 —-]
[-  one assessor with two publishers. The vendor page is reachable only at its specific document-ID path;-]
[-  the advisory landing and search pages are a JavaScript-only application that returns no content to a-]
[-  plain fetch, which is why an earlier pass this run reached only the NVD records. One question is-]
[-  genuinely unresolved rather than omitted: neither TP-Link's advisory nor BSI's record-]{+it. Neither+} states
  whether the OpenVPN Server feature is enabled[-or disabled-] by default on these [-gateways, so the size of the exposed-]
[-  population cannot be inferred from the disclosure and the entry does not guess at it.-]{+gateways.+}
@@ -84 +77,0 @@ confidence: high
[-update_of: null-]
@@ -94,0 +88,8 @@ actions:
{+updates:+}
{+  - at: "2026-12-27T14:57:31Z"+}
{+    run_id: 2026-12-27T1406Z-audit+}
{+    type: improvement+}
{+    summary: >+}
{+      The assessment rests on one source, TP-Link's own advisory, which BSI CERT-Bund relays without+}
{+      adding to it.+}
{+    fields: [body, sourcing_note, verification]+}
@@ -100 +101 @@ TP-Link's advisory of 2026-08-20 covers three flaws in the Omada gateway line, i
… not knowable from the disclosure. The second is the remediation [-table, which is more granular than the model list in the CVE records:-]{+table:+} the vendor names nineteen rows across eighteen model names, and …
@@ -102 +103,5 @@ Two properties of the disclosure matter more than the score. The first is the pr
No source [-reports-]{+reported+} exploitation, scanning activity {+(as of 2026-08-22)+} or a public proof-of-concept for any of the three, and … exploitation claim of its own. Detection here is thin by [-nature and the entry does not pretend otherwise:-]{+nature:+} the vulnerable code runs inside the gateway's own OpenVPN service, …

{+## Improvement — 2026-12-27T14:57:31Z+}

{+The assessment rests on one source, TP-Link's own advisory, which BSI CERT-Bund … (43 words, whole in the current state above) … the vendor's table does, so an inventory can be matched against either.+}
