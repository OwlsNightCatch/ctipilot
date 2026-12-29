# review entries/2026-12-10/cve-2026-145717-f5-big-ip-apm-unauthenticated-code-execution.md against fb99efd39b7ee9df86dce8146a45b4ed06a10d97 for 2026-12-29T0355Z-intel: current state and every change whole; collapsed: sources 4/5, evidence 2/3, updates 2/3, sections 1/2 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-145717, F5 BIG-IP Access Policy Manager: unauthenticated code execution with a VDI profile configured, exploited (CVSS 9.8)"
    5  headline: "F5 BIG-IP APM CVE-2026-145717 exploited: unauthenticated code execution when a VDI profile is configured"
    6  summary: >
    7    CVE-2026-145717 (CVSS 3.1 9.8) lets an unauthenticated attacker run code on a BIG-IP Access Policy Manager that has a Virtual Desktop Infrastructure (VDI) profile configured; NCSC-NL and CERT-FR relay F5's statement that it is exploited, and CISA added it to KEV on 2026-12-09.
    8    Install F5's engineering hotfix or its mitigation on every APM with a VDI profile and check the systems against the indicators of compromise in F5's bulletin.
    9  discovered_at: "2026-12-10T04:45:20Z"
   10  updated_at: "2026-12-29T04:46:00Z"
   11  event_date: "2026-12-09"
   12  run_id: 2026-12-10T0355Z-intel
   13  priority: critical
   14  immediate_action:
   15    title: "Hotfix or mitigate every BIG-IP APM that has a VDI profile, then check it for compromise"
   16    action: >
   17      F5 states that CVE-2026-145717 is actively exploited: unauthenticated network traffic runs code on a BIG-IP Access Policy Manager that has a VDI profile configured.
   18      Install the engineering hotfix for the running branch (17.1, 17.5 or 21.1), or apply F5's mitigation where that cannot happen today, then check each such system against the indicators of compromise in F5's bulletin K000163963.
   19  tags: [vulnerabilities, rce, pre-auth, actively-exploited, cisa-kev, patch-available]
   20  regions: [global]
   21  sectors: [technology]
   22  entities: ["product:f5-big-ip-access-policy-manager-apm", "product:f5-big-ip"]
   23  techniques: [T1190, T1059.004, T1136.001, T1572]
   24  affected_products: ["F5 BIG-IP Access Policy Manager (APM)"]
   25  cves:
   26    - id: CVE-2026-145717
   27      cvss: "9.8"
   28      epss: null
   29      type: rce
   30      vector: zero-click
   31      auth: pre-auth
   32      status: [exploited, cisa-kev, patch-available]
   33      affected: "BIG-IP APM 17.1.0 to 17.1.3, 17.5.0 to 17.5.1 and 21.1.0 without the engineering hotfix, with a Virtual Desktop Infrastructure (VDI) profile configured"
   34      fixed: "Hotfix-BIGIP-17.1.3.7.0.57.4-ENG.iso or Hotfix-BIGIP-17.1.3.6.0.17.20-ENG.iso (17.1); Hotfix-BIGIP-17.5.1.11.0.177.12-ENG.iso or Hotfix-BIGIP-17.5.1.10.0.104.35-ENG.iso (17.5); Hotfix-BIGIP-21.1.0.4.0.48.3-ENG.iso (21.1)"
   35  sources:
        … 4 sources record(s) unchanged since fb99efd39b7ee9df86dce8146a45b4ed06a10d97, lines 36-51
   52    - url: "https://www.lupovis.io/blog/f5-bigip-cve-2026-145717-self-patching-intruders"
   53      publisher: "Lupovis"
   54      date: "2026-12-28"
   55      role: corroborating
   56  closed_sources: []
   57  evidence:
        … 2 evidence record(s) unchanged since fb99efd39b7ee9df86dce8146a45b4ed06a10d97, lines 58-65
   66    - quote: "a single HTTP request to one of our F5 BIG-IP APM sensors created a new administrator account, and three seconds later used it to open a reverse shell."
   67      publisher: "Lupovis"
   68      source_url: "https://www.lupovis.io/blog/f5-bigip-cve-2026-145717-self-patching-intruders"
   69  verification: multi-source
   70  sourcing_note: >
   71    F5's own bulletin (K000163963) could not be read, so the exploitation statement is relayed by two national CERTs that attribute it to F5, CISA's catalogue confirms the listing and F5's CNA record in EUVD gives the impact. CERT-FR is the source of the affected builds and hotfix names.
   72  confidence: high
   73  references: []
   74  deep_dive: false
   75  deep_dive_category: null
   76  org_triage: null
   77  classification:
   78    reliability: A
   79    credibility: 2
   80  watchlist_hit: false
   81  actions:
   82    - "Install the engineering hotfix for the running branch on every BIG-IP APM that has a VDI profile (17.1.0 to 17.1.3, 17.5.0 to 17.5.1, 21.1.0), or apply F5's mitigation where that cannot happen today, then check each such system against the indicators of compromise in F5's bulletin K000163963."
   83    - "On every BIG-IP APM with a VDI profile that was reachable and unpatched since 9 December, look for administrator accounts and iRules nobody deployed, a blocking iRule included, and unexpected executables in /tmp, and treat any as compromise."
   84  updates:
   85  … 2026-12-13T15:24:53Z correction: ENISA's EUVD record for CVE-2026-145717, updated after the entry was filed, dates exploitation from 2024-12-05, before the CVE was published, not from 2026-12-09; no other cited source gives a start date.
   93  … 2026-12-20T15:25:21Z improvement internal: The EUVD record's revision stamp has moved since (last updated 2026-12-16, same exploitation date), so the Detection line names the new stamp.
  101    - at: "2026-12-29T04:46:00Z"
  102      run_id: 2026-12-29T0355Z-intel
  103      type: update
  104      change:
  105        kind: action
  106        line: "Attackers install their own iRule to block the flaw. Check APM for accounts, iRules and files nobody deployed, even where mitigated."
  107      summary: >
  108        Lupovis reports that on 27 December one unauthenticated request to one of its BIG-IP APM sensors
  109        created an administrator account and opened a reverse shell, and that files it obtained from one
  110        operator include a script installing an iRule that blocks the same flaw, beside a tunnelling tool.
  111      fields: [actions, body, evidence, sources, techniques]
  112  migrated_from: null
  113  ---
  114  
  115  F5 released fixes on 2026-12-09 for CVE-2026-145717 in BIG-IP Access Policy Manager (APM). NCSC-NL writes that an unauthenticated attacker can run code by sending malicious network traffic to the vulnerable system, and that a Virtual Desktop Infrastructure (VDI) profile must be configured ([NCSC-NL, 2026-12-09](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0552)). NCSC-NL lists it as CVSS 3.1 9.8 and quotes the CVE description of undisclosed requests that may lead to remote code execution on an APM configured with a VDI profile ([NCSC-NL, 2026-12-09](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0552)); the EUVD copy of F5's CNA record scores it CVSS 4.0 9.3 ([ENISA EUVD, 2026-12-09](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151540)).
  116  
  117  Exploitation is relayed from F5: NCSC-NL writes that F5 states the flaw is actively exploited ([NCSC-NL, 2026-12-09](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0552)), CERT-FR writes that F5 indicates CVE-2026-145717 and a second flaw in the same CERT-FR advisory, CVE-2026-144435, are actively exploited ([CERT-FR, 2026-12-09](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1712/)), and CISA added CVE-2026-145717 to its catalogue on 2026-12-09 ([CISA, 2026-12-09](https://www.cisa.gov/news-events/alerts/2026/12/09/cisa-adds-six-known-exploited-vulnerabilities-catalog)). No cited source says how the exploitation was observed or by whom.
  118  
  119  CERT-FR lists BIG-IP APM 17.1.0 to 17.1.3, 17.5.0 to 17.5.1 and 21.1.0 as affected without an engineering hotfix: Hotfix-BIGIP-17.1.3.7.0.57.4-ENG.iso or Hotfix-BIGIP-17.1.3.6.0.17.20-ENG.iso for 17.1, Hotfix-BIGIP-17.5.1.11.0.177.12-ENG.iso or Hotfix-BIGIP-17.5.1.10.0.104.35-ENG.iso for 17.5 and Hotfix-BIGIP-21.1.0.4.0.48.3-ENG.iso for 21.1 ([CERT-FR, 2026-12-09](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1712/)). NCSC-NL adds that F5 has mitigating measures for organisations that cannot install the updates soon ([NCSC-NL, 2026-12-09](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0552)).
  120  
  121  **Exposure:** an APM with a VDI profile configured is in scope on the builds above; NCSC-NL names no other condition and no default state ([NCSC-NL, 2026-12-09](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0552)). F5's CNA record says an unauthenticated remote attacker can make the Traffic Management Microkernel run attacker-supplied code, that this is a data-plane issue with no control-plane exposure, and that releases past End of Technical Support are not evaluated ([ENISA EUVD, 2026-12-09](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151540)).
  122  
  123  **Detection:**
  124  
  125  - F5's bulletin K000163963 carries indicators of compromise to search for ([CERT-FR, 2026-12-09](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1712/)).
  126  - Accounts and iRules nobody deployed, service-like names included; a mitigation you did not install means the box was exploited. Unexpected executables in `/tmp`, outbound connections from the management or TMM context.
  127  - `restjavad` and iControl logs: `POST` to `/mgmt/tm/auth/user` and `/mgmt/shared/tmsh-shell`, especially with `X-Forwarded-Host: localhost` ([Lupovis, 2026-12-28](https://www.lupovis.io/blog/f5-bigip-cve-2026-145717-self-patching-intruders)).
  128  - The EUVD record, as updated on 2026-12-16, dates exploitation from 2024-12-05, two years before the CVE was published, and no other cited source gives a start date ([ENISA EUVD, 2026-12-09](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151540)), so check every APM with a VDI profile that was reachable before the hotfix, since a hotfix does not remove an attacker already in.
  129  
  130  **Defender takeaway:** install the engineering hotfix on every APM with a VDI profile today (F5's mitigation where that is not possible), then run F5's indicators of compromise over the system, because the fix closes the flaw and does not show whether it was used ([CERT-FR, 2026-12-09](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1712/)).
  131  
  132  ## Correction — 2026-12-13T15:24:53Z   … unchanged since fb99efd39b7ee9df86dce8146a45b4ed06a10d97, 58 words, lines 132-135
  136  ## Update — 2026-12-29T04:46:00Z
  137  
  138  Lupovis reports that on 27 December one unauthenticated request to one of its BIG-IP APM sensors created an administrator account and opened a reverse shell, and that files it obtained from one operator include a script installing an iRule that blocks the same flaw, beside a tunnelling tool ([Lupovis, 2026-12-28](https://www.lupovis.io/blog/f5-bigip-cve-2026-145717-self-patching-intruders)). A mitigation you did not deploy therefore means compromise.

## This fire's changes, word by word (git diff -U0 --word-diff=plain fb99efd39b7ee9df86dce8146a45b4ed06a10d97: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -10 +10 @@ discovered_at: "2026-12-10T04:45:20Z"
updated_at: [-null-]{+"2026-12-29T04:46:00Z"+}
@@ -23 +23 @@ entities: ["product:f5-big-ip-access-policy-manager-apm", "product:f5-big-ip"]
techniques: [-[T1190]-]{+[T1190, T1059.004, T1136.001, T1572]+}
@@ -51,0 +52,4 @@ sources:
  {+- url: "https://www.lupovis.io/blog/f5-bigip-cve-2026-145717-self-patching-intruders"+}
{+    publisher: "Lupovis"+}
{+    date: "2026-12-28"+}
{+    role: corroborating+}
@@ -61,0 +66,3 @@ evidence:
  {+- quote: "a single HTTP request to one of our F5 BIG-IP APM sensors created a new administrator account, and three seconds later used it to open a reverse shell."+}
{+    publisher: "Lupovis"+}
{+    source_url: "https://www.lupovis.io/blog/f5-bigip-cve-2026-145717-self-patching-intruders"+}
@@ -75,0 +83 @@ actions:
  {+- "On every BIG-IP APM with a VDI profile that was reachable and unpatched since 9 December, look for administrator accounts and iRules nobody deployed, a blocking iRule included, and unexpected executables in /tmp, and treat any as compromise."+}
@@ -92,0 +101,11 @@ updates:
  {+- at: "2026-12-29T04:46:00Z"+}
{+    run_id: 2026-12-29T0355Z-intel+}
{+    type: update+}
{+    change:+}
{+      kind: action+}
{+      line: "Attackers install their own iRule to block the flaw. Check APM for accounts, iRules and files nobody deployed, even where mitigated."+}
{+    summary: >+}
{+      Lupovis reports that on 27 December one unauthenticated request to one of its BIG-IP APM sensors+}
{+      created an administrator account and opened a reverse shell, and that files it obtained from one+}
{+      operator include a script installing an iRule that blocks the same flaw, beside a tunnelling tool.+}
{+    fields: [actions, body, evidence, sources, techniques]+}
@@ -104 +123,6 @@ CERT-FR lists BIG-IP APM 17.1.0 to 17.1.3, 17.5.0 to 17.5.1 and 21.1.0 as affect
**Detection:**

{+-+} F5's bulletin K000163963 carries indicators of compromise to search for …
{+- Accounts and iRules nobody deployed, service-like names included; a mitigation you did not install means the box was exploited. Unexpected executables in `/tmp`, outbound connections from the management or TMM context.+}
{+- `restjavad` and iControl logs: `POST` to `/mgmt/tm/auth/user` and `/mgmt/shared/tmsh-shell`, especially with `X-Forwarded-Host: localhost` ([Lupovis, 2026-12-28](https://www.lupovis.io/blog/f5-bigip-cve-2026-145717-self-patching-intruders)).+}
{+-+} The EUVD record, as updated on 2026-12-16, dates exploitation from …
@@ -110,0 +135,4 @@ ENISA's EUVD record for CVE-2026-145717, updated on 2026-12-10, reads "Exploited

{+## Update — 2026-12-29T04:46:00Z+}

{+Lupovis reports that on 27 December one unauthenticated request to one of … (59 words, whole in the current state above) … tool ([Lupovis, 2026-12-28](https://www.lupovis.io/blog/f5-bigip-cve-2026-145717-self-patching-intruders)). A mitigation you did not deploy therefore means compromise.+}
