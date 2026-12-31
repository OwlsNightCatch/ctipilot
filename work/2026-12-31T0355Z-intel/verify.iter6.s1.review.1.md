# review entries/2026-08-20/cve-2026-19490-netscaler-gateway-aaa-auth-bypass.md against 0a54ccab45c2fc1658d5dd68a29500d2a53afa97 for 2026-12-31T0355Z-intel: current state and every change whole; collapsed: sources 9/10, evidence 4/4, updates 4/5, sections 3/4 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-19490 — Citrix NetScaler: an authentication bypass on Gateway and AAA virtual servers (CVSS 9.3), and on older builds no SAML configuration is needed to be exposed"
    5  headline: "The precondition is wider than the headline version numbers suggest — on older builds a Gateway or AAA vserver alone is enough"
    6  summary: >
    7    CVE-2026-19490, a NetScaler ADC and Gateway authentication bypass (9.3), is exploited and CISA-listed. On
    8    14.1-43.56, 13.1-61.28 and later it needs a SAML action; earlier builds and 13.1 FIPS are exposed with any
    9    Gateway or AAA virtual server. Run at least 14.1-73.64 or 13.1-64.43 (13.1 FIPS/NDcPP 13.1-37.296) and terminate sessions.
   10  discovered_at: "2026-08-20T04:33:00Z"
   11  updated_at: "2026-12-31T04:47:44Z"
   12  event_date: "2026-08-19"
   13  run_id: 2026-08-20T0409Z-intel
   14  priority: high
   15  immediate_action: null
   16  tags: [vulnerabilities, auth-bypass, pre-auth, patch-available, dos, actively-exploited, poc-public, cisa-kev]
   17  regions: [global, europe]
   18  sectors: [public-sector, energy, finance, healthcare, telco]
   19  entities: []
   20  techniques: [T1190]
   21  affected_products: ["Citrix NetScaler ADC", "Citrix NetScaler Gateway"]
   22  cves:
   23    - id: CVE-2026-19490
   24      cvss: "9.3"
   25      epss: 0.0337
   26      type: auth-bypass
   27      vector: zero-click
   28      auth: pre-auth
   29      status: [exploited, cisa-kev, poc-public, patch-available]
   30      affected: "14.1 before 14.1-73.32; 13.1 before 13.1-63.21; NetScaler ADC FIPS before 14.1-73.32 FIPS; NetScaler ADC FIPS and NDcPP before 13.1-37.277"
   31      fixed: "14.1-73.32; 13.1-63.21; 14.1-73.32 FIPS; 13.1-37.277"
   32    - id: CVE-2026-19489
   33      cvss: "8.8"
   34      epss: 0.00388
   35      type: memory-corruption
   36      vector: zero-click
   37      auth: pre-auth
   38      status: [patch-available]
   39      affected: "14.1 before 14.1-73.32; 13.1 before 13.1-63.21; NetScaler ADC FIPS before 14.1-73.32 FIPS; NetScaler ADC FIPS and NDcPP before 13.1-37.277 — only where SIP ALG is enabled on a Large Scale NAT group"
   40      fixed: "14.1-73.32; 13.1-63.21; 14.1-73.32 FIPS; 13.1-37.277"
   41  sources:
        … 9 sources record(s) unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, lines 42-77
   78    - url: "https://socradar.io/blog/cve-2026-19490-netscaler-mass-exploitation/"
   79      publisher: "SOCRadar"
   80      date: "2026-12-29"
   81      role: corroborating
   82  closed_sources: []
   83  evidence:
        … 4 evidence record(s) unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, lines 84-94
   95  verification: multi-source
   96  sourcing_note: >
   97    Citrix's bulletin CTX696939 could not be read directly, so its determinations are cited through CERT-EU's advisory, which reproduces the scores, preconditions and affected builds, and through Rapid7's analysis. Neither source states an authentication requirement for CVE-2026-19489; pre-authentication is an assessment.
   98  confidence: high
   99  references: [2026-07-01/cve-2026-8451-citrix-netscaler-adc-gateway-pre-auth-saml-mem]
  100  deep_dive: false
  101  deep_dive_category: null
  102  org_triage: null
  103  classification:
  104    reliability: A
  105    credibility: 1
  106  watchlist_hit: false
  107  actions:
  108    - "Inspect every NetScaler running configuration for `add authentication samlAction`, `add authentication vserver` or `add vpn vserver`, and upgrade any appliance that matches to at least 14.1-73.64, 13.1-64.43, 14.1-73.64 FIPS or 13.1-37.296 (13.1 FIPS/NDcPP only) now (14.1-73.32 and 13.1-63.21 are only where this flaw was first fixed) — on builds older than 14.1-43.56 / 13.1-61.28 and on 13.1 FIPS, a Gateway or AAA virtual server alone is enough to be exposed, with no SAML action required. A public exploit is live and sensor telemetry confirms attempts against it; review authentication and session logs on every appliance that was internet-exposed and unpatched since 2026-09-03 for signs of a successful bypass before treating it as clean. After patching, terminate every active session, since the update does not end a stolen one."
  109  updates:
  110  … 2026-09-08T04:47:00Z update: A credible public proof-of-concept for CVE-2026-19490 went live around 2026-09-03, and vulnerability-intelligence firm Previdian recorded exploitation-attempt traffic matching it from multiple source IPs within 24 hours, with continued activity through 2026-09-07. NCSC-NL updated its advisory the same day to state PoC code is public and that it assesses imminent widespread exploitation as highly likely. Status moves from patch-available-only to poc-public and exploited; EPSS scores are now recorded for both CVEs. Credibility moves from 2 to 1 given independent confirmation from a national CERT and a vulnerability-intelligence firm's own sensor telemetry.
  123  … 2026-09-10T05:30:00Z correction: The 2026-09-08 update stated CVE-2026-19490 had not been added to CISA's KEV catalog; CISA added it on 2026-09-09 (due date 2026-09-12). This is a listing/bookkeeping addition — the CVE was already recorded as exploited before this listing — so no exploitation-status narrative changes; the stale sentence is corrected in place. Also added the missing FIRST.org EPSS citation for CVE-2026-19490 (score unchanged, 0.0337, verified against FIRST.org); the entry's only prior EPSS source was scoped to CVE-2026-19489.
  133  … 2026-09-13T14:50:00Z improvement internal: The Previdian sensor-telemetry evidence quote records a live running counter that has since moved (18 attempts when quoted on 2026-09-08; 56 on 2026-09-13), so it could not be re-verified as a substring of the cited page. The quote is unchanged and was correct when taken; it now carries an as_of date and a note saying the source publishes no dated snapshot. Same class as the 2026-09-06 audit's finding on citing a live EPSS API URL for a historical value: a moving figure needs its as-of date attached or it reads as a falsified quote later.
  145  … 2026-09-29T21:57:49Z correction: The summary still said Rapid7 reported no observed exploitation, which the 2026-09-08 and 2026-09-10 records had overtaken: a public proof of concept appeared around 2026-09-03, exploitation attempts followed the same day, and CISA added the CVE to its KEV catalog on 2026-09-09. The summary now says so. The evidence quotation of Previdian's live attempt counter is removed, since the page publishes a running total that can never be re-verified; the dated account of that telemetry in the analysis stays.
  156    - at: "2026-12-31T04:47:44Z"
  157      run_id: 2026-12-31T0355Z-intel
  158      type: update
  159      summary: >
  160        SOCRadar reports an automated campaign that on 24 December got sessions without login on 94
  161        NetScaler endpoints; terminate active sessions and run at least 14.1-73.64 or 13.1-64.43 (13.1 FIPS/NDcPP 13.1-37.296).
  162      fields: [actions, body, sources, sourcing_note, summary]
  163  migrated_from: null
  164  ---
  165  
  166  Citrix published a security bulletin on 2026-08-19 covering two vulnerabilities in NetScaler ADC and NetScaler Gateway, and CERT-EU issued its own advisory for its constituency the same day, recommending that affected devices be updated as soon as possible ([CERT-EU, 2026-08-19](https://cert.europa.eu/publications/security-advisories/2026-010/)). The more serious of the two, CVE-2026-19490, is described as an authentication bypass using an alternate path and scored 9.3 ([CERT-EU, 2026-08-19](https://cert.europa.eu/publications/security-advisories/2026-010/)) — a CVSS v4.0 base score, per Rapid7's analysis of the same advisory ([Rapid7, 2026-08-19](https://www.rapid7.com/blog/post/etr-cve-2026-19490-critical-vulnerability-affecting-citrix-netscaler-adc-and-netscaler-gateway/)). It applies where the appliance is configured as a Gateway — SSL VPN, ICA Proxy, CVPN or RDP Proxy — or as an AAA virtual server, which is the configuration that fronts remote access and authentication brokering for the network behind it.
  167  
  168  The part that decides how much of an estate is exposed is version-dependent, and it cuts the wrong way for anyone behind on builds: on 14.1-43.56 or later and 13.1-61.28 or later the flaw applies only when a SAML action is configured, but on earlier builds and on 13.1 FIPS, a Gateway or AAA virtual server configuration is sufficient on its own ([CERT-EU, 2026-08-19](https://cert.europa.eu/publications/security-advisories/2026-010/)). An operator who checks only for SAML and concludes they are unaffected will be wrong on exactly the appliances that are furthest behind. The second flaw, CVE-2026-19489, is a memory overflow that can lead to unpredictable behaviour or denial of service, and it is reachable only where SIP ALG is enabled inside a Large Scale NAT group configuration ([CERT-EU, 2026-08-19](https://cert.europa.eu/publications/security-advisories/2026-010/)).
  169  
  170  Detection here is thin by nature — an authentication bypass on an appliance leaves no failed-credential trail, because the point of it is that the credential step does not happen. The telemetry class that carries signal is the authentication and session record on the Gateway or AAA virtual server itself: a session established for a user identity with no preceding credential-validation or SAML assertion-processing event for that same session, and session establishment from addresses or client profiles that do not match the population that normally reaches the appliance. Because CVE-2026-19489 manifests as unpredictable behaviour or a service failure rather than as a login, an unexplained NetScaler restart or packet-engine fault on an appliance carrying an LSN group with SIP ALG belongs in the same review rather than in capacity triage. The builds that first fixed both flaws are 14.1-73.32, 13.1-63.21, 14.1-73.32 FIPS and 13.1-37.277 ([CERT-EU, 2026-08-19](https://cert.europa.eu/publications/security-advisories/2026-010/)); where CVE-2026-19489 cannot be patched immediately, SIP ALG on LSN groups that do not need it is a configuration that can simply be turned off.
  171  
  172  **Defender takeaway:** Rapid7's 2026-08-19 recommendation to patch on an emergency basis, reasoning that Citrix products are high-value targets that tend to see exploitation quickly after disclosure, is no longer a hedge — a public proof-of-concept has been live since 2026-09-03 and sensor telemetry confirms exploitation attempts against it (see the update below). NetScaler Gateway is a common internet-facing remote-access layer in European government and critical-infrastructure networks.
  173  
  174  ## Update — 2026-09-08T04:47:00Z   … unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, 188 words, lines 174-177
  178  ## Correction — 2026-09-10T05:30:00Z   … unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, 52 words, lines 178-181
  182  ## Correction — 2026-09-29T21:57:49Z   … unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, 55 words, lines 182-185
  186  ## Update — 2026-12-31T04:47:44Z
  187  
  188  SOCRadar reports that on 24 December an automated campaign scanned 9,337 NetScaler endpoints in 69 countries and that 94 issued a session without login within four minutes ([SOCRadar, 2026-12-29](https://socradar.io/blog/cve-2026-19490-netscaler-mass-exploitation/)). Upgrading does not end a stolen session: terminate every active session. Run at least 14.1-73.64 or 13.1-64.43 (13.1 FIPS/NDcPP 13.1-37.296), and review anonymous SSL VPN logins and POSTs to `/cgi/samlauth` whose decoded RelayState starts with `ctx=`, a lead to confirm against a matching identity-provider login ([SOCRadar, 2026-12-29](https://socradar.io/blog/cve-2026-19490-netscaler-mass-exploitation/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 0a54ccab45c2fc1658d5dd68a29500d2a53afa97: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -7,7 +7,3 @@ summary: >
  [-Citrix published-]{+CVE-2026-19490,+} a[-bulletin on 2026-08-19 covering two-] NetScaler ADC and[-NetScaler-] Gateway[-flaws, relayed the-]
[-  same day by CERT-EU as advisory 2026-010. CVE-2026-19490 is an-] authentication bypass [-using an alternate path,-]
[-  scored 9.3, against appliances configured as a Gateway (SSL VPN, ICA Proxy, CVPN, RDP Proxy) or as an AAA-]
[-  virtual server; CVE-2026-19489 is a memory overflow reachable only where SIP ALG-]{+(9.3),+} is [-enabled on a Large Scale-]
[-  NAT group. The exposure boundary is the operationally important part: on 14.1-43.56-]{+exploited+} and {+CISA-listed. On+}
{+  14.1-43.56,+} 13.1-61.28 and later [-the bypass applies only when-]{+it needs+} a SAML [-action is configured, but on-]{+action;+} earlier builds and[-on-] 13.1 FIPS {+are exposed with+} any
  Gateway or AAA virtual [-server configuration is enough. Fixed in 14.1-73.32, 13.1-63.21, 14.1-73.32 FIPS and 13.1-37.277. A public proof-of-concept appeared around 2026-09-03, exploitation attempts followed the same day,-]{+server. Run at least 14.1-73.64 or 13.1-64.43 (13.1 FIPS/NDcPP 13.1-37.296)+} and [-CISA added the CVE to its KEV catalog on 2026-09-09.-]{+terminate sessions.+}
@@ -15 +11 @@ discovered_at: "2026-08-20T04:33:00Z"
updated_at: [-"2026-09-08T04:47:00Z"-]{+"2026-12-31T04:47:44Z"+}
@@ -81,0 +78,4 @@ sources:
  {+- url: "https://socradar.io/blog/cve-2026-19490-netscaler-mass-exploitation/"+}
{+    publisher: "SOCRadar"+}
{+    date: "2026-12-29"+}
{+    role: corroborating+}
@@ -97,7 +97 @@ sourcing_note: >
  Citrix's[-own-] bulletin CTX696939[-is served from a support portal that renders client-side and-] could not be read [-directly as of 2026-08-20,-]{+directly,+} so [-the vendor's-]{+its+} determinations are cited through CERT-EU's advisory, which reproduces the scores, preconditions and affected builds, and through Rapid7's [-analysis, which independently supplies the-]
[-  CVSS v4.0 basis for the 9.3 score, the same affected and fixed build list, and its own exploitation-]
[-  observation.-]{+analysis.+} Neither source states an authentication requirement for CVE-2026-19489;[-this entry records it as-] pre-authentication[-because the SIP ALG path processes traffic traversing the NAT before any authentication-]
[-  step, which-] is [-this entry's assessment rather than a quoted claim.-]{+an assessment.+}
@@ -114 +108 @@ actions:
… authentication samlAction`, `add authentication vserver` or `add vpn vserver`, and [-patch-]{+upgrade+} any appliance that matches to [-14.1-73.32, 13.1-63.21, 14.1-73.32-]{+at least 14.1-73.64, 13.1-64.43, 14.1-73.64+} FIPS or [-13.1-37.277-]{+13.1-37.296 (13.1 FIPS/NDcPP only)+} now {+(14.1-73.32 and 13.1-63.21 are only where this flaw was first fixed)+} — on builds older than 14.1-43.56 / 13.1-61.28 and on … for signs of a successful bypass before treating it as [-clean."-]{+clean. After patching, terminate every active session, since the update does not end a stolen one."+}
@@ -161,0 +156,7 @@ updates:
  {+- at: "2026-12-31T04:47:44Z"+}
{+    run_id: 2026-12-31T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      SOCRadar reports an automated campaign that on 24 December got sessions without login on 94+}
{+      NetScaler endpoints; terminate active sessions and run at least 14.1-73.64 or 13.1-64.43 (13.1 FIPS/NDcPP 13.1-37.296).+}
{+    fields: [actions, body, sources, sourcing_note, summary]+}
@@ -169 +170 @@ The part that decides how much of an estate is exposed is version-dependent, and
… belongs in the same review rather than in capacity triage. [-Fixed-]{+The+} builds {+that first fixed both flaws+} are 14.1-73.32, 13.1-63.21, 14.1-73.32 FIPS and 13.1-37.277 [-([Rapid7, 2026-08-19](https://www.rapid7.com/blog/post/etr-cve-2026-19490-critical-vulnerability-affecting-citrix-netscaler-adc-and-netscaler-gateway/));-]{+([CERT-EU, 2026-08-19](https://cert.europa.eu/publications/security-advisories/2026-010/));+} where CVE-2026-19489 cannot be patched immediately, SIP ALG on LSN …
@@ -171 +172 @@ Detection here is thin by nature — an authentication bypass on an appliance le
… telemetry confirms exploitation attempts against it (see the update below).[-That reasoning was never abstract for this constituency: this is the second NetScaler pre-authentication bypass affecting this constituency in five days, after the root chain published against the earlier June/July bulletin on 2026-08-15, and-] NetScaler Gateway is a common internet-facing remote-access layer in European …
@@ -183,0 +185,4 @@ The summary of this entry still said Rapid7 had observed no exploitation, the st

{+## Update — 2026-12-31T04:47:44Z+}

{+SOCRadar reports that on 24 December an automated campaign scanned 9,337 NetScaler … (76 words, whole in the current state above) … `ctx=`, a lead to confirm against a matching identity-provider login ([SOCRadar, 2026-12-29](https://socradar.io/blog/cve-2026-19490-netscaler-mass-exploitation/)).+}
