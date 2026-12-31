# review entries/2026-07-23/check-point-smartconsole-auth-bypass-cve-2026-16232.md against 2fa6ea32897234577429083bac346b7f1c0f298b for 2026-12-27T1406Z-audit: current state and every change whole; collapsed: sources 8/8, evidence 8/8, updates 2/3, sections 0/3 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: >
    5    CVE-2026-16232 — Check Point SmartConsole: authentication bypass to full admin, exploited in the
    6    wild (CVSS 9.3)
    7  headline: >
    8    Check Point patches an actively-exploited SmartConsole authentication bypass granting full
    9    management-server admin
   10  summary: >
   11    CVE-2026-16232 (CVSS 9.3) is an authentication bypass in the Check Point SmartConsole login of Security Management
   12    and Multi-Domain Security Management (R81.10 to R82.10, older versions as well). An unauthenticated attacker who can
   13    reach a Management Server whose Trusted Clients list does not restrict GUI clients logs in as a full administrator.
   14    Check Point confirms exploitation against a handful of customers, CISA lists the flaw as exploited, and a Jumbo
   15    Hotfix is available.
   16  discovered_at: "2026-07-23T04:34:04Z"
   17  updated_at: "2026-07-29T05:15:00Z"
   18  event_date: 2026-07-22
   19  run_id: 2026-07-23T0409Z-intel
   20  priority: high
   21  immediate_action: null
   22  tags:
   23    - vulnerabilities
   24    - auth-bypass
   25    - actively-exploited
   26    - pre-auth
   27    - cisa-kev
   28    - patch-available
   29    - rce
   30    - priv-esc
   31    - default-config
   32    - poc-public
   33    - identity
   34  regions:
   35    - global
   36  sectors:
   37    - public-sector
   38    - energy
   39    - finance
   40    - telco
   41    - healthcare
   42    - transport
   43    - water
   44  entities: []
   45  techniques:
   46    - T1190
   47    - T1068
   48    - T1606
   49  affected_products:
   50    - Check Point SmartConsole
   51    - Check Point Security Management
   52    - Check Point Multi-Domain Security Management
   53    - Check Point Security Management Server
   54    - Check Point Multi-Domain Security Management Server
   55    - Check Point Gaia Portal
   56  cves:
   57    - id: CVE-2026-16232
   58      cvss: "9.3"
   59      epss: null
   60      type: auth-bypass
   61      vector: zero-click
   62      auth: pre-auth
   63      status:
   64        - exploited
   65        - cisa-kev
   66        - poc-public
   67        - patch-available
   68      affected: "Security Management and Multi-Domain Security Management R81.10, R81.20, R82, R82.10; older versions as well"
   69      fixed: "Jumbo Hotfix Accumulator: R82.10 Take 36+, R82 Take 118+, R81.20 Take 158+"
   70    - id: CVE-2026-62144
   71      cvss: "9.3"
   72      epss: null
   73      type: rce
   74      vector: zero-click
   75      auth: pre-auth
   76      status:
   77        - patch-available
   78      affected: >
   79        Security Management / Multi-Domain Security Management on R77.30, R80.x, R81/R81.10/R81.20,
   80        R82/R82.10 prior to fix
   81      fixed: "Jumbo Hotfix Accumulator: R82.10 Take 36+, R82 Take 118+, R81.20 Take 158+"
   82    - id: CVE-2026-62145
   83      cvss: "7.5"
   84      epss: null
   85      type: priv-esc
   86      vector: zero-click
   87      auth: post-auth
   88      status:
   89        - patch-available
   90      affected: Gaia Portal on Security Gateways and Security Management (Spark Gateways not affected)
   91      fixed: "Jumbo Hotfix Accumulator: R82.10 Take 36+, R82 Take 118+, R81.20 Take 158+"
   92  sources:
        … 8 sources record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 93-124
  125  closed_sources: []
  126  evidence:
        … 8 evidence record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 127-142
  143  verification: multi-source
  144  sourcing_note: "The CVSS scores are Check Point's own. NCSC-NL lists 10.0 for CVE-2026-16232 and CVE-2026-62144 and 9.4 for CVE-2026-62145 on the CVSS 4.0 scale."
  145  confidence: high
  146  references: []
  147  deep_dive: false
  148  deep_dive_category: null
  149  org_triage: null
  150  classification:
  151    reliability: A
  152    credibility: 1
  153  watchlist_hit: false
  154  actions:
  155    - "Restrict SmartConsole 'Trusted Clients' (the GUI-client IP allow-list) on every internet-reachable Check Point Security Management and Multi-Domain Management server to known administrator addresses now, and apply the 2026-07-22 Jumbo Hotfix. Check the setting on every server: in Rapid7's testing the unrestricted list was the default."
  156    - "On any Management Server that was internet-exposed without a Trusted-Clients restriction, review SmartConsole authentication logs for logins authenticated via application token from outside the admin IP range and audit the security-policy and object change history for unexpected administrative changes."
  157    - "If you deferred the Check Point Jumbo Hotfix (R82.10 Take 36+ / R82 Take 118+ / R81.20 Take 158+) because CVE-2026-16232 was mitigated by network restrictions, apply it now — the same bundle closes an unauthenticated command-execution flaw (CVE-2026-62144) on the identical management surface."
  158  
  159  updates:
  160  … 2026-07-25T04:38:26Z update: NCSC-NL (2026-07-24) and CERT-FR (2026-07-23) confirm two sibling CVEs shipped in the same Check Point patch bundle as the already-exploited SmartConsole auth bypass CVE-2026-16232: CVE-2026-62144, an unauthenticated command-execution flaw on Security Management / MDS servers (NCSC-NL CVSS v4 10.0; Check Point rates it High), and CVE-2026-62145, a Gaia Portal read-only-to-root escalation (Check Point CVSS 3.1 7.5; NCSC-NL CVSS v4 9.4). Both sit on the exact management surface already under active attack.
  180  … 2026-07-29T05:15:00Z update: Rapid7 Labs published the root cause of CVE-2026-16232 on 2026-07-28, the Check Point SmartConsole authentication bypass already confirmed exploited and CISA KEV-listed. The vulnerable method preferred a caller-supplied SIC distinguished name over the DN bound to the authenticated peer certificate, so a remote client that replayed the management server's own SIC DN was accepted as that identity with no client certificate — then used the forged application session to request an SSO token claiming system_admin with a full permission bitmap, and redeemed it for a full-administrator session. Rapid7 reproduced this against R81.20 and R82.10, and states the Trusted Clients configuration that permits it was the default in its testing.
  201    - at: "2026-12-27T15:22:48Z"
  202      run_id: 2026-12-27T1406Z-audit
  203      type: correction
  204      summary: >
  205        Check Point rates CVE-2026-16232 and CVE-2026-62144 at CVSS 9.3 each, not 9.1 and an unscored
  206        "High".
  207      fields: [actions, body, cves, sourcing_note, summary, title]
  208  migrated_from: null
  209  ---
  210  
  211  The flaw sits in the SmartConsole login process of Check Point Security Management and Multi-Domain Security Management: an unauthenticated remote attacker who can reach the Management Server obtains an application login token and uses it to authenticate to SmartConsole with full administrative privileges, from which they can rewrite firewall security policy and configuration ([Rapid7 Labs, 2026-07-28](https://www.rapid7.com/blog/post/ra-check-point-smartconsole-authentication-bypass-technical-analysis-cve-2026-16232)). The precondition is that the attacker can reach the Management Server over the network and that no Trusted-Clients (GUI-client IP allow-list) restriction applies ([Rapid7 Labs, 2026-07-28](https://www.rapid7.com/blog/post/ra-check-point-smartconsole-authentication-bypass-technical-analysis-cve-2026-16232)). Check Point describes a server reachable from the internet, states this "only affects a very specific configuration" and confirms active exploitation against "a handful of customers with specific configurations" ([Check Point Software, 2026-07-22](https://blog.checkpoint.com/security/security-advisory-action-required-active-exploitation-of-check-point-smartconsole-authentication-bypass-cve-2026-16232/)). CISA added the CVE to its Known Exploited Vulnerabilities catalogue the same day it was disclosed ([CISA, 2026-07-22](https://www.cisa.gov/news-events/alerts/2026/07/22/cisa-adds-two-known-exploited-vulnerabilities-catalog)). No exploiting cluster has been named.
  212  
  213  **Defender takeaway:** the network-layer control is decisive here — restricting Trusted Clients to known administrator IP ranges neutralises the token bypass even before the hotfix is applied, and a Management Server should never be reachable directly from the internet. In authentication and session telemetry on the Management Server, the observable is a SmartConsole login authenticated by an application token rather than an interactive credential exchange, particularly from a source IP outside the known administrator range; correlate any such login with the immediately-following security-policy or object-change audit records. **Triage:** legitimate administrators authenticate through the interactive credential flow from known management stations — a full-admin session established via login token from an unexpected source, followed by policy edits, is the signal that separates exploitation from routine administration.
  214  
  215  ## Update — 2026-07-25T04:38:26Z
  216  
  217  NCSC-NL advisory NCSC-2026-0264 (2026-07-24) and CERT-FR CERTFR-2026-AVI-0912 (2026-07-23) now confirm that the same Check Point patch release carried two further CVEs on the same attack surface that had not been surfaced individually ([NCSC-NL, 2026-07-24](https://advisories.ncsc.nl/2026/ncsc-2026-0264.html); [CERT-FR, 2026-07-23](https://www.cert.ssi.gouv.fr/avis/CERTFR-2026-AVI-0912/)).
  218  
  219  Check Point scores CVE-2026-62144 at 9.3 and CVE-2026-62145 at 7.5 ([Check Point Software, 2026-07-22](https://blog.checkpoint.com/security/security-advisory-action-required-active-exploitation-of-check-point-smartconsole-authentication-bypass-cve-2026-16232/)), and NCSC-NL gives 10.0 and 9.4 on the CVSS 4.0 scale ([NCSC-NL, 2026-07-24](https://advisories.ncsc.nl/2026/ncsc-2026-0264.html)). CVE-2026-62144 lets an unauthenticated network attacker "run any command on the Management including run-script and exec-command on Security Gateway" — i.e. arbitrary command execution against a Security Management or Multi-Domain Security Management server, and by extension against every gateway that server manages, whenever the Management is reachable without firewall protection or with an unrestricted Trusted Clients (GUI clients) list ([Check Point PSIRT sk185152, 2026-07-22](https://support.checkpoint.com/results/sk/sk185152)). CVE-2026-62145 is a Gaia Portal escalation in which "an authenticated attacker with read-only access [can] run commands as root," affecting Security Gateways and Security Management alike (Spark Gateways excepted) ([Check Point PSIRT sk185153, 2026-07-22](https://support.checkpoint.com/results/sk/sk185153)). Both span the same version range as the exploited CVE-2026-16232 (R77.30 through R81.20/R82/R82.10 prior to fix) and both close with the same Jumbo Hotfix Accumulator line ([Check Point PSIRT sk185152, 2026-07-22](https://support.checkpoint.com/results/sk/sk185152)).
  220  
  221  The material delta for defenders is exposure, not new exploitation: Check Point reports only CVE-2026-16232 seen abused, against a small number of customers who left the Management internet-exposed with a permissive Trusted Clients configuration ([NCSC-NL, 2026-07-24](https://advisories.ncsc.nl/2026/ncsc-2026-0264.html)). **Defender takeaway:** an organization that mitigated CVE-2026-16232 with network restrictions rather than the hotfix still carries an *unauthenticated* command-execution flaw (CVE-2026-62144) on the same management plane — the network control is the only thing standing between an attacker and the CA of the firewall estate. **Detection:** on the Management server, monitor authentication/session logs for administrative API or token-issuance events with no preceding interactive admin login, and for `run-script`/`exec-command` invocations against gateways sourced from the Management's own automation context rather than a known SmartConsole GUI session; for the Gaia Portal flaw, alert on any root-context command execution tied to a session that authenticated at read-only privilege — that pairing is definitionally the abuse condition. Restrict the Trusted Clients list to specific management IPs and block the Management server's internet reach entirely.
  222  
  223  ## Update — 2026-07-29T05:15:00Z
  224  
  225  Rapid7 Labs has now published the mechanics, reverse-engineered from decompiled Java across a vulnerable R81.20 Jumbo Hotfix Take 146 build and the patched Take 158 ([Rapid7 Labs, 2026-07-28](https://www.rapid7.com/blog/post/ra-check-point-smartconsole-authentication-bypass-technical-analysis-cve-2026-16232)).
  226  
  227  The root cause is a trust boundary drawn in the wrong place. A SmartConsole login crosses two generations of management-plane plumbing: the legacy FWM/CPMI service on TCP 18190, which uses Check Point's SIC certificate-based trust mechanism, and the newer CPM/DLE SOAP service on TCP 19009 under the `/cpmws/` path ([Rapid7 Labs, 2026-07-28](https://www.rapid7.com/blog/post/ra-check-point-smartconsole-authentication-bypass-technical-analysis-cve-2026-16232)). In the vulnerable build, the method that authenticates a remote application preferred whatever SIC distinguished name the *caller* supplied, falling back to the DN bound to the authenticated peer certificate only when the caller supplied none — so a remote client that simply copied the management server's own SIC DN into that field was accepted as that identity, with no client certificate ever presented ([Rapid7 Labs, 2026-07-28](https://www.rapid7.com/blog/post/ra-check-point-smartconsole-authentication-bypass-technical-analysis-cve-2026-16232)).
  228  
  229  What turns that identity confusion into full administrative control is a second, separate authorization shortcut. Holding the forged application identity, the attacker issues a `gen-sso-token` request to the legacy FWM service claiming `system_admin` with all bits set across the permission mask; Rapid7's decompilation shows FWM allows that command before the normal permission-mask check whenever the client is treated as a Check Point config administrator — which the forged identity guarantees ([Rapid7 Labs, 2026-07-28](https://www.rapid7.com/blog/post/ra-check-point-smartconsole-authentication-bypass-technical-analysis-cve-2026-16232)). The resulting SSO ticket is then redeemed through the ordinary SmartConsole login path for a full-administrator session able to modify security policy and configuration ([Rapid7 Labs, 2026-07-28](https://www.rapid7.com/blog/post/ra-check-point-smartconsole-authentication-bypass-technical-analysis-cve-2026-16232)). The Take 158 patch narrows the caller-supplied-DN path to loopback `CN=siclocal` traffic only, binds remote callers to their authenticated peer certificate DN regardless of what they supply, and rejects a mismatch with an explicit logged error ([Rapid7 Labs, 2026-07-28](https://www.rapid7.com/blog/post/ra-check-point-smartconsole-authentication-bypass-technical-analysis-cve-2026-16232)).
  230  
  231  The operationally consequential sentence is about configuration, not code: Rapid7 states exploitation needs network access to the Management Server plus a Trusted Clients configuration that does not restrict GUI clients, and that this was a default setting in its testing ([Rapid7 Labs, 2026-07-28](https://www.rapid7.com/blog/post/ra-check-point-smartconsole-authentication-bypass-technical-analysis-cve-2026-16232)). Check Point calls the exposed configuration very specific: a Management Server that is reachable from the internet without address restrictions ([Check Point Software, 2026-07-22](https://blog.checkpoint.com/security/security-advisory-action-required-active-exploitation-of-check-point-smartconsole-authentication-bypass-cve-2026-16232/)). The two statements fit together. Network reach is a condition in both, and Rapid7 adds that the missing restriction may be the default, so verify the Trusted Clients setting directly. Detection, for that retrospective question: the patched build rejects a login whose supplied DN does not match the certificate DN, and it rejects a login with no authenticated SIC identity, which is the path the published proof of concept takes ([Rapid7 Labs, 2026-07-28](https://www.rapid7.com/blog/post/ra-check-point-smartconsole-authentication-bypass-technical-analysis-cve-2026-16232)). Watch patched servers for both errors; on servers that were unpatched during the window, the telemetry to reconstruct from is the management server's own administrator audit trail — a full-administrator session, and any policy or configuration change it made, that cannot be tied to a known administrator authenticating from a known client. **Triage:** legitimate SmartConsole administrator sessions originate from your operator workstations and correspond to named accounts your directory can vouch for; the discriminator is an administrator-privileged session whose client address falls outside the Trusted Clients set you intended, or a policy change with no corresponding named-operator login.
  232  
  233  ## Correction — 2026-12-27T15:22:48Z
  234  
  235  Check Point rates CVE-2026-16232 and CVE-2026-62144 at CVSS 9.3 each, not 9.1 and an unscored "High" ([Check Point Software, 2026-07-22](https://blog.checkpoint.com/security/security-advisory-action-required-active-exploitation-of-check-point-smartconsole-authentication-bypass-cve-2026-16232/)). Rapid7 and Check Point do not contradict each other: both make network access to the Management Server a condition. On patched servers the published proof of concept fails for lack of a client certificate, so look for that rejection as well as for a mismatched name ([Rapid7 Labs, 2026-07-28](https://www.rapid7.com/blog/post/ra-check-point-smartconsole-authentication-bypass-technical-analysis-cve-2026-16232)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 2fa6ea32897234577429083bac346b7f1c0f298b: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -6 +6 @@ title: >
  wild (CVSS [-9.1)-]{+9.3)+}
@@ -11,6 +11,5 @@ summary: >
  CVE-2026-16232 (CVSS [-9.1)-]{+9.3)+} is an [-authentication-bypass flaw-]{+authentication bypass+} in the Check Point SmartConsole login[-process-] of Security Management
  and Multi-Domain Security Management [-(R81.10, R81.20, R82,-]
[-  R82.10+).-]{+(R81.10 to R82.10, older versions as well).+} An unauthenticated attacker who can
  reach [-an internet-exposed-]{+a+} Management Server [-with-]
[-  no Trusted-Clients restriction obtains an application login token and authenticates-]{+whose Trusted Clients list does not restrict GUI clients logs in+} as a full [-administrator;-]{+administrator.+}
  Check Point confirms[-active-] exploitation against a handful of [-customers with that-]
[-  specific exposure,-]{+customers,+} CISA [-added it to KEV on 2026-07-22,-]{+lists the flaw as exploited,+} and a[-same-day-] Jumbo
  Hotfix is available.
@@ -59 +58 @@ cves:
    cvss: [-"9.1"-]{+"9.3"+}
@@ -69,8 +68,2 @@ cves:
    affected: [->-]
[-      Rapid7 reproduced the flaw against R81.20-]{+"Security Management+} and [-R82.10, working from a vulnerable R81.20 Jumbo-]{+Multi-Domain Security Management R81.10, R81.20, R82, R82.10; older versions as well"+}
{+    fixed: "Jumbo+} Hotfix {+Accumulator: R82.10+} Take [-146 build. The full affected-version set is carried by the original 2026-07-23 entry-]
[-      and its vendor sourcing; this update adds only the builds Rapid7 tested.-]
[-    fixed: >-]{+36+, R82 Take 118+,+} R81.20[-Jumbo Hotfix-] Take [-158 is the patched build Rapid7 diffed against and confirmed stops its-]
[-      proof-of-concept. Vendor-authoritative fixed versions across the other trains remain as recorded-]
[-      in the original entry.-]{+158+"+}
@@ -78 +71 @@ cves:
    cvss: [-"10.0"-]{+"9.3"+}
@@ -151,8 +144 @@ verification: multi-source
sourcing_note: [->-]{+"The+} CVSS [-split: this entry uses 9.1 (the NVD-assigned score, vector-]
[-  CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:N, which the vector math confirms) while-]{+scores are+} Check Point's [-PSIRT advisory prints 9.3 — both are critical-]{+own. NCSC-NL lists 10.0 for CVE-2026-16232+} and [-priority is unaffected either way (the-]
[-  NVD per-CVE page is not cited as a source per link discipline). The ENISA EUVD record-]
[-  (EUVD-2026-47700) was fetched during research-]{+CVE-2026-62144+} and [-logged live, but EUVD returned an-]
[-  app-unavailable shell on re-check this run, so no EUVD-only quote is relied on — the-]
[-  exploitation-status evidence rests-]{+9.4 for CVE-2026-62145+} on[-Check Point's own advisory and-] the [-CISA KEV listing.-]{+CVSS 4.0 scale."+}
@@ -169 +155 @@ actions:
… Point Security Management and Multi-Domain Management server to known administrator [-IPs now — the network-layer restriction neutralises the token bypass independent of patch state —-]{+addresses now,+} and apply the 2026-07-22 Jumbo [-Hotfix."-]{+Hotfix. Check the setting on every server: in Rapid7's testing the unrestricted list was the default."+}
@@ -172 +158 @@ actions:
[-- "Check the Trusted Clients configuration on every Check Point Security Management and Multi-Domain Management server: Rapid7 found the GUI-client-unrestricted setting that makes this exploitable is the default, so restricting SmartConsole access to known administrative addresses removes the reachability the exploit depends on even where patching lags."-]
@@ -214,0 +201,7 @@ updates:
  {+- at: "2026-12-27T15:22:48Z"+}
{+    run_id: 2026-12-27T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      Check Point rates CVE-2026-16232 and CVE-2026-62144 at CVSS 9.3 each, not 9.1 and an unscored+}
{+      "High".+}
{+    fields: [actions, body, cves, sourcing_note, summary, title]+}
@@ -218 +211 @@ migrated_from: null
… login process of Check Point Security Management and Multi-Domain Security [-Management (CWE-287):-]{+Management:+} an unauthenticated remote attacker who can reach the Management Server … from which they can rewrite firewall security policy and configuration [-([Check Point Software, 2026-07-22](https://blog.checkpoint.com/security/security-advisory-action-required-active-exploitation-of-check-point-smartconsole-authentication-bypass-cve-2026-16232/)).-]{+([Rapid7 Labs, 2026-07-28](https://www.rapid7.com/blog/post/ra-check-point-smartconsole-authentication-bypass-technical-analysis-cve-2026-16232)).+} The precondition is [-narrow but severe:-]{+that the attacker can reach+} the Management Server [-must be exposed directly to-]{+over+} the [-internet with-]{+network and that+} no Trusted-Clients (GUI-client IP allow-list) restriction [-—-]{+applies ([Rapid7 Labs, 2026-07-28](https://www.rapid7.com/blog/post/ra-check-point-smartconsole-authentication-bypass-technical-analysis-cve-2026-16232)).+} Check Point {+describes a server reachable from the internet,+} states this "only affects a very specific configuration" and confirms … Vulnerabilities catalogue the same day it was disclosed ([CISA, 2026-07-22](https://www.cisa.gov/news-events/alerts/2026/07/22/cisa-adds-two-known-exploited-vulnerabilities-catalog)).[-The score is carried as 9.1 (NVD's assignment) though Check Point's advisory prints 9.3; both are critical.-] No exploiting cluster has been named.
@@ -224 +217 @@ The flaw sits in the SmartConsole login process of Check Point Security Manageme
[-The prior entry covered the actively-exploited Check Point SmartConsole authentication bypass CVE-2026-16232.-]NCSC-NL advisory NCSC-2026-0264 (2026-07-24) and CERT-FR CERTFR-2026-AVI-0912 (2026-07-23) now confirm …
@@ -226 +219 @@ The prior entry covered the actively-exploited Check Point SmartConsole authenti
[-CVE-2026-62144 (NCSC-NL CVSS v4 10.0;-]Check Point [-publishes only a qualitative "High" severity, no numeric-]{+scores CVE-2026-62144 at 9.3 and CVE-2026-62145 at 7.5 ([Check Point Software, 2026-07-22](https://blog.checkpoint.com/security/security-advisory-action-required-active-exploitation-of-check-point-smartconsole-authentication-bypass-cve-2026-16232/)), and NCSC-NL gives 10.0 and 9.4 on the+} CVSS [-3.1 score)-]{+4.0 scale ([NCSC-NL, 2026-07-24](https://advisories.ncsc.nl/2026/ncsc-2026-0264.html)). CVE-2026-62144+} lets an unauthenticated network attacker "run any command on the … Clients (GUI clients) list ([Check Point PSIRT sk185152, 2026-07-22](https://support.checkpoint.com/results/sk/sk185152)). CVE-2026-62145[-(Check Point CNA CVSS 3.1 7.5; NCSC-NL CVSS v4 9.4)-] is a Gaia Portal escalation in which "an authenticated attacker … fix) and both close with the same Jumbo Hotfix Accumulator [-line.-]{+line ([Check Point PSIRT sk185152, 2026-07-22](https://support.checkpoint.com/results/sk/sk185152)).+}
@@ -232 +225 @@ The material delta for defenders is exposure, not new exploitation: Check Point
[-The earlier entry recorded that this Check Point Security Management authentication bypass was being exploited in the wild and had been added to CISA's KEV catalog, but not how it worked.-]Rapid7 Labs has now published the mechanics, reverse-engineered from decompiled …
@@ -238 +231,5 @@ What turns that identity confusion into full administrative control is a second,
… was a default setting in its testing ([Rapid7 Labs, 2026-07-28](https://www.rapid7.com/blog/post/ra-check-point-smartconsole-authentication-bypass-technical-analysis-cve-2026-16232)).[-That sits in direct tension with the vendor's own framing recorded in the original entry, where-] Check Point [-describes-]{+calls+} the [-flaw as affecting only a-]{+exposed configuration+} very [-specific configuration. The two positions are not reconcilable-]{+specific: a Management Server that is reachable+} from the [-public record, and the difference decides how much of an estate-]{+internet without address restrictions ([Check Point Software, 2026-07-22](https://blog.checkpoint.com/security/security-advisory-action-required-active-exploitation-of-check-point-smartconsole-authentication-bypass-cve-2026-16232/)). The two statements fit together. Network reach+} is {+a condition+} in [-scope: on Rapid7's reading an unpatched management server is exploitable as shipped, on Check Point's it is exploitable only where the configuration departs from-]{+both, and Rapid7 adds that+} the [-norm. A defender sizing exposure should plan against-]{+missing restriction may be+} the [-former and-]{+default, so+} verify the Trusted Clients setting [-directly rather than assuming either.-]{+directly.+} Detection, for that retrospective question: the patched build [-logs a rejection when-]{+rejects+} a {+login whose+} supplied DN does not match the[-authenticated-] certificate DN, [-so on-]{+and it rejects a login with no authenticated SIC identity, which is the path the published proof of concept takes ([Rapid7 Labs, 2026-07-28](https://www.rapid7.com/blog/post/ra-check-point-smartconsole-authentication-bypass-technical-analysis-cve-2026-16232)). Watch+} patched servers [-that log line is a direct attempt indicator;-]{+for both errors;+} on servers that were unpatched during the window, the telemetry …

{+## Correction — 2026-12-27T15:22:48Z+}

{+Check Point rates CVE-2026-16232 and CVE-2026-62144 at CVSS 9.3 each, not 9.1 … (69 words, whole in the current state above) … that rejection as well as for a mismatched name ([Rapid7 Labs, 2026-07-28](https://www.rapid7.com/blog/post/ra-check-point-smartconsole-authentication-bypass-technical-analysis-cve-2026-16232)).+}
