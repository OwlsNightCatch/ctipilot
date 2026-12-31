# review entries/2026-12-29/cve-2026-145722-and-cve-2026-145723-systancia-cyberelements.md against 0a54ccab45c2fc1658d5dd68a29500d2a53afa97 for 2026-12-31T0355Z-intel: current state and every change whole; collapsed: sources 3/4, evidence 2/2, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-145722 and CVE-2026-145723, Systancia CyberElements Gate and Cleanroom: file inclusion and privilege flaw chained to root (CVSS 9.3)"
    5  headline: "Systancia CyberElements: unauthenticated command execution to root, reported exploited; patch now"
    6  summary: >
    7    Two flaws in Systancia's CyberElements Gate and Cleanroom remote-access products let an unauthenticated attacker run
    8    commands and reach root, and Orange Cyberdefense reports exploitation. Apply the customer-area patches now.
    9  discovered_at: "2026-12-29T04:34:00Z"
   10  updated_at: "2026-12-31T04:46:19Z"
   11  event_date: "2026-12-28"
   12  run_id: 2026-12-29T0355Z-intel
   13  priority: high
   14  immediate_action: null
   15  tags: [vulnerabilities, rce, lpe, pre-auth, actively-exploited, patch-available]
   16  regions: [europe]
   17  sectors: [public-sector, technology]
   18  entities:
   19    - product:systancia-cyberelements-gate
   20    - product:systancia-cyberelements-cleanroom
   21  techniques: [T1190, T1068]
   22  affected_products: ["Systancia CyberElements Gate", "Systancia CyberElements Cleanroom"]
   23  cves:
   24    - id: CVE-2026-145722
   25      cvss: "9.3"
   26      cvss_version: "4.0"
   27      type: rce
   28      vector: zero-click
   29      auth: pre-auth
   30      status: [exploited, patch-available]
   31      affected: "CyberElements Gate 8.9.1 and earlier; Cleanroom 4.6.1 and earlier"
   32      fixed: "patches for Gate 8.9.1 and Cleanroom 4.6.1 in the Systancia customer area"
   33    - id: CVE-2026-145723
   34      cvss: "8.5"
   35      cvss_version: "4.0"
   36      type: lpe
   37      vector: local
   38      auth: post-auth
   39      status: [exploited, patch-available]
   40      affected: "CyberElements Gate 8.9.1 and earlier; Cleanroom 4.6.1 and earlier"
   41      fixed: "patches for Gate 8.9.1 and Cleanroom 4.6.1 in the Systancia customer area"
   42  sources:
        … 3 sources record(s) unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, lines 43-54
   55    - url: "https://security-hub.ncsc.admin.ch/#/posts/13426"
   56      publisher: "NCSC Switzerland"
   57      date: "2026-12-29"
   58      role: corroborating
   59  closed_sources: []
   60  evidence:
        … 2 evidence record(s) unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, lines 61-67
   68  verification: multi-source
   69  sourcing_note: "Exploitation is stated by Orange Cyberdefense, the CVE numbering authority."
   70  confidence: high
   71  references: []
   72  deep_dive: false
   73  deep_dive_category: null
   74  org_triage: null
   75  classification:
   76    reliability: A
   77    credibility: 1
   78  surface_hit: false
   79  actions:
   80    - "Apply Systancia's patches from the customer area to CyberElements Gate 8.9.1 and Cleanroom 4.6.1 now; move older releases, which are unsupported, to a patched version."
   81    - "On every CyberElements mediation server that was reachable before patching, review gateway logs and changes since early December, including changed root-run scripts owned by zope and unexpected zope processes."
   82  updates:
   83    - at: "2026-12-31T04:46:19Z"
   84      run_id: 2026-12-31T0355Z-intel
   85      type: update
   86      change:
   87        kind: action
   88        line: "Review mediation-server gateway logs and changes back to early December, also on servers already patched."
   89      summary: >
   90        NCSC Switzerland advises reviewing gateway logs and changes since early December 2026, checking the
   91        zope-owned, root-run systemd script for unauthorised changes and, as a temporary measure,
   92        restricting network access to the mediation server to trusted networks.
   93      fields: [actions, body, sources]
   94  migrated_from: null
   95  ---
   96  
   97  A local file inclusion in the mediation server of CyberElements Gate (formerly IPdiva) and Cleanroom could let a remote attacker without credentials run commands as the zope user ([Orange Cyberdefense, 2026-12-28](https://advisories.orangecyberdefense.com/api/advisories/171/)). A systemd service runs a zope-owned script as root, so the chain ends in root access; Orange Cyberdefense states both flaws have been exploited in the wild ([Orange Cyberdefense, 2026-12-28](https://advisories.orangecyberdefense.com/api/advisories/171/), [Orange Cyberdefense, 2026-12-28](https://advisories.orangecyberdefense.com/api/advisories/172/)). Systancia asks customers to apply the patches in its customer area without delay ([Systancia, 2026-12-28](https://www.systancia.com/cstd-rce-pre-authentifiee-avec-elevation-de-privilege-pour-les-produits-cyberelements-gate-et-cyberelements-cleanroom/)).
   98  
   99  **Exposure:** CyberElements Gate 8.9.1 and earlier and Cleanroom 4.6.1 and earlier. Earlier releases are no longer supported ([Systancia, 2026-12-28](https://www.systancia.com/cstd-rce-pre-authentifiee-avec-elevation-de-privilege-pour-les-produits-cyberelements-gate-et-cyberelements-cleanroom/)).
  100  
  101  **Detection:**
  102  
  103  - Mediation server: process creation by the zope account and writes to scripts that systemd runs as root and zope owns (auditd or EDR file events). Neither advisory gives indicators.
  104  
  105  **Defender takeaway:** treat a mediation server that was reachable before patching as possibly compromised, because the chain ends in root and no indicators are published.
  106  
  107  ## Update — 2026-12-31T04:46:19Z
  108  
  109  NCSC Switzerland advises reviewing gateway logs and changes since early December 2026, checking the zope-owned, root-run systemd script for unauthorised changes and, as a temporary measure, restricting network access to the mediation server to trusted networks ([NCSC Switzerland, 2026-12-29](https://security-hub.ncsc.admin.ch/#/posts/13426)). It gives CVE-2026-145722 as 9.3 (CVSS 4.0) and notes that Orange rates it 9.8 (CVSS 3.1) and the CVE record lists 10.0 ([NCSC Switzerland, 2026-12-29](https://security-hub.ncsc.admin.ch/#/posts/13426)). A server reachable in that window needs the review whether or not it is patched now.

## This fire's changes, word by word (git diff -U0 --word-diff=plain 0a54ccab45c2fc1658d5dd68a29500d2a53afa97: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -10 +10 @@ discovered_at: "2026-12-29T04:34:00Z"
updated_at: [-null-]{+"2026-12-31T04:46:19Z"+}
@@ -54,0 +55,4 @@ sources:
  {+- url: "https://security-hub.ncsc.admin.ch/#/posts/13426"+}
{+    publisher: "NCSC Switzerland"+}
{+    date: "2026-12-29"+}
{+    role: corroborating+}
@@ -77,2 +81,13 @@ actions:
  - [-"Check-]{+"On+} every CyberElements mediation server that was reachable before [-patching for-]{+patching, review gateway logs and changes since early December, including+} changed root-run scripts owned by zope and unexpected[-processes of the-] zope [-account."-]{+processes."+}
updates:
  [-[]-]{+- at: "2026-12-31T04:46:19Z"+}
{+    run_id: 2026-12-31T0355Z-intel+}
{+    type: update+}
{+    change:+}
{+      kind: action+}
{+      line: "Review mediation-server gateway logs and changes back to early December, also on servers already patched."+}
{+    summary: >+}
{+      NCSC Switzerland advises reviewing gateway logs and changes since early December 2026, checking the+}
{+      zope-owned, root-run systemd script for unauthorised changes and, as a temporary measure,+}
{+      restricting network access to the mediation server to trusted networks.+}
{+    fields: [actions, body, sources]+}
@@ -86 +101,7 @@ A local file inclusion in the mediation server of CyberElements Gate (formerly I
**Detection:**

[-on the mediation server,-]{+- Mediation server:+} process creation by the zope account and writes to scripts …

{+**Defender takeaway:** treat a mediation server that was reachable before patching as possibly compromised, because the chain ends in root and no indicators are published.+}

{+## Update — 2026-12-31T04:46:19Z+}
@@ -88 +109 @@ A local file inclusion in the mediation server of CyberElements Gate (formerly I
[-**Defender takeaway:** treat-]{+NCSC Switzerland advises reviewing gateway logs and changes since early December 2026, checking the zope-owned, root-run systemd script for unauthorised changes and, as+} a {+temporary measure, restricting network access to the+} mediation server [-that was reachable before patching-]{+to trusted networks ([NCSC Switzerland, 2026-12-29](https://security-hub.ncsc.admin.ch/#/posts/13426)). It gives CVE-2026-145722+} as [-possibly compromised, because-]{+9.3 (CVSS 4.0) and notes that Orange rates it 9.8 (CVSS 3.1) and+} the [-chain ends-]{+CVE record lists 10.0 ([NCSC Switzerland, 2026-12-29](https://security-hub.ncsc.admin.ch/#/posts/13426)). A server reachable+} in [-root and no compromise check-]{+that window needs the review whether or not it+} is [-published.-]{+patched now.+}
