# review entries/2026-08-08/cve-2026-65400-macos-screen-sharing-auth-state-bypass.md against bdc1ea148a9830f045f877004ffe840eeeb6ab50 for 2026-12-13T1406Z-audit: current state and every change whole; collapsed: sources 12/12, evidence 9/9, updates 4/5, sections 3/4 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: >
    5    CVE-2026-65400: macOS Screen Sharing lets a network attacker authenticate without valid
    6    credentials, the second severe defect in the same daemon in two releases
    7  headline: >
    8    Attackers exploit a macOS Screen Sharing flaw that lets a network attacker in as root without
    9    valid credentials, fixed in 26.6.1
   10  summary: >
   11    Apple's macOS 26.6.1, Sequoia 15.7.9 and Sonoma 14.8.9 updates of 2026-08-06 fix CVE-2026-65400 in
   12    Screen Sharing, where "an attacker on the network may be able to authenticate to Screen Sharing
   13    without valid credentials", addressed through improved state management. The flaw is exploited in
   14    the wild: NCSC-NL reported active abuse on 2026-08-12 and CISA added it to its Known Exploited
   15    Vulnerabilities catalog on 2026-08-18. It lands one week after macOS reverse-engineer fG!
   16    described a pre-authentication file-download bug in the same screensharingd daemon, which Calif
   17    counts as a separate flaw fixed in the preceding release and Huntress ties to CVE-2026-65400.
   18    Patching and disabling Screen Sharing where it is not needed do not depend on settling that.
   19  discovered_at: "2026-08-08T05:06:00Z"
   20  updated_at: "2026-08-16T04:50:00Z"
   21  event_date: 2026-08-06
   22  run_id: 2026-08-08T0409Z-intel
   23  priority: high
   24  immediate_action: null
   25  tags:
   26    - vulnerabilities
   27    - auth-bypass
   28    - patch-available
   29    - pre-auth
   30    - rce
   31    - poc-public
   32    - actively-exploited
   33    - cryptocrime
   34  regions:
   35    - global
   36    - europe
   37  sectors:
   38    - public-sector
   39    - technology
   40    - healthcare
   41    - finance
   42    - education
   43  entities: []
   44  techniques:
   45    - T1021.005
   46    - T1190
   47    - T1543.004
   48    - T1546.004
   49    - T1496
   50  affected_products:
   51    - Apple macOS Tahoe
   52    - Apple macOS Sequoia
   53    - Apple macOS Sonoma
   54  cves:
   55    - id: CVE-2026-65400
   56      cvss: "7.1 (NCSC-NL, CVSS 3.1); 9.8 on the CVE record (CVSS 3.1)"
   57      epss: null
   58      type: auth-bypass
   59      vector: zero-click
   60      auth: pre-auth
   61      status:
   62        - exploited
   63        - poc-public
   64        - patch-available
   65        - cisa-kev
   66      affected: "macOS Tahoe below 26.6.1, Sequoia below 15.7.9, Sonoma below 14.8.9"
   67      fixed: "macOS Tahoe 26.6.1, Sequoia 15.7.9, Sonoma 14.8.9"
   68  sources:
        … 12 sources record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 69-116
  117  closed_sources: []
  118  evidence:
        … 9 evidence record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 119-139
  140  verification: multi-source
  141  sourcing_note: >
  142    Apple publishes no severity score of its own. NCSC-NL scores the flaw 7.1 under CVSS 3.1 with low
  143    privileges required, while the CVE record, as ENISA's EUVD carries it, scores 9.8 for a network
  144    attack needing no privileges and no user interaction. fG!'s
  145    screensharingd defect and his claim that Apple listed its fix as a denial-of-service issue are his
  146    own assertions, which Apple has not endorsed, and Huntress and Calif disagree on whether that
  147    defect is CVE-2026-65400.
  148  confidence: medium
  149  references: []
  150  deep_dive: false
  151  deep_dive_category: null
  152  org_triage: null
  153  classification:
  154    reliability: A
  155    credibility: 2
  156  watchlist_hit: false
  157  actions:
  158    - "Patch every Mac to macOS 26.6.1 / 15.7.9 / 14.8.9 and turn Screen Sharing off wherever it is not actively needed; close port 5900 at the network edge and confirm no host still answers Screen Sharing from the internet. Re-check hosted or leased bare-metal Macs after provisioning, which Huntress reports being built from vulnerable images."
  159    - "Run a compromise assessment on every Mac that answered Screen Sharing from the internet before it was patched: look for an unexpected long-running high-CPU process, because the confirmed outcome on exploited hosts was root plus a planted cryptocurrency miner."
  160  updates:
  161  … 2026-08-11T04:45:00Z update: Update to this pipeline's 2026-08-08 entry, which carried only Apple's advisory line that an attacker on the network might authenticate to Screen Sharing without valid credentials. Three deltas change the urgency. The daemon that answers those connections runs as root, so this is a pre-authentication remote root primitive rather than a login as one user; researchers rebuilt working exploits from the 26.6.1 binary diff in about four hours, and did the same for a second, independent pre-auth bug in the same source file that Apple closed silently on 2026-07-27 with no CVE; and a researcher scan cited by Calif found roughly 40,000 Macs with Screen Sharing reachable from the internet, and Huntress separately counts tens of thousands of potentially vulnerable hosted bare-metal Macs, noting that some of those providers had not yet folded the fix into their base provisioning images. Calif and Huntress give incompatible root causes for CVE-2026-65400 itself and this entry reports both. Patch to macOS 26.6.1, 15.7.9 or 14.8.9; removing allowed accounts or the VNC password does not help.
  188  … 2026-08-16T04:50:00Z update: CVE-2026-65400, the pre-authentication flaw in the macOS Screen Sharing daemon this pipeline covered on 2026-08-08 and again on 2026-08-11 as having no confirmed in-the-wild exploitation, is now confirmed exploited. NCSC-NL revised advisory NCSC-2026-0280 on 2026-08-12 to record that it had been notified of active abuse observed on multiple systems with port 5900 reachable from the internet, and that in all of those cases root access was obtained and a Monero cryptocurrency miner was planted. Nothing about the remediation changes — macOS 26.6.1, Sequoia 15.7.9 and Sonoma 14.8.9 — but the exposed population the prior entry counted at roughly 40,000 hosts now has a confirmed outcome attached to it.
  210  … 2026-09-30T06:44:45Z correction: The summary still said no exploitation was reported, and the main text that Apple reported none, after NCSC-NL confirmed active abuse on 2026-08-12 and CISA listed the flaw on 2026-08-18. The main analysis also called it a straightforward patch item with no artifact to look for. It now gives the daemon's root context, the disagreement between Huntress and Calif over which flaw fG!'s proof-of-concept exploited, and Huntress's authentication-type and session-user discriminator, and it drops an unsourced mDNS claim and an unsourced link between the confirmed cases and that discriminator. The 2026-08-11 claim that such a session has no benign explanation is narrowed to Huntress's wording. NCSC-NL reports a planted miner and has not said whether the attacks went further, so the 2026-08-16 text no longer rules out data theft or ransomware.
  225  … 2026-10-21T08:25:45Z improvement: The CVE record scores CVE-2026-65400 9.8 under CVSS 3.1 (no privileges, no user interaction), above NCSC-NL's 7.1 with low privileges required. Apple credits the flaw to Alfredo Pesoli via Bynario Atlas rather than to fG!, who according to Calif never reported his own screensharingd bug to Apple.
  233    - at: "2026-12-13T14:33:23Z"
  234      run_id: 2026-12-13T1406Z-audit
  235      type: update
  236      internal: true
  237      summary: >
  238        CISA lists CVE-2026-65400 in its Known Exploited Vulnerabilities catalog, which the CVE status now
  239        records.
  240      fields: [cves]
  241  migrated_from: null
  242  ---
  243  
  244  Apple's 2026-08-06 updates for macOS Tahoe 26.6.1 ([Apple, 2026-08-06](https://support.apple.com/en-us/148170)), Sequoia 15.7.9 ([Apple, 2026-08-06](https://support.apple.com/en-us/148171)) and Sonoma 14.8.9 ([Apple, 2026-08-06](https://support.apple.com/en-us/148172)) fix CVE-2026-65400 in Screen Sharing, the VNC-based remote-desktop service built into macOS. Apple's description of the impact is unusually direct for a first-party bulletin: "An attacker on the network may be able to authenticate to Screen Sharing without valid credentials", with the cause given as "An authentication issue was addressed with improved state management" ([Apple, 2026-08-06](https://support.apple.com/en-us/148170)). NCSC-NL carried it to European constituents the following day, classing it CWE-287 ([NCSC-NL, 2026-08-07](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0280)). Apple published no severity score; NCSC-NL scores it 7.1 ([NCSC-NL, 2026-08-07](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0280)), under CVSS 3.1 with low privileges required ([NCSC-NL CSAF, 2026-08-07](https://advisories.ncsc.nl/csaf/v2/2026/ncsc-2026-0280-1.json)), and the CVE record scores it 9.8, with no privileges or user interaction required ([ENISA EUVD, EUVD-2026-54216](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-54216)). NCSC-NL reported on 2026-08-12 that active abuse had been observed on multiple systems whose port 5900 was reachable from the internet, with root access obtained and a Monero miner planted in every case ([NCSC-NL, 2026-08-12](https://advisories.ncsc.nl/2026/ncsc-2026-0280.html)), and CISA added the flaw to its Known Exploited Vulnerabilities catalog on 2026-08-18 ([CISA KEV catalog, 2026-08-18](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)).
  245  
  246  The daemon behind the service, `screensharingd`, runs as root, so an attacker who gets in through the flaw is not confined to one account ([Calif, 2026-08-10](https://blog.calif.io/p/no-country-for-old-passwords)). Calif says the flaw needs a valid account name, which macOS prints on the login window ([Calif, 2026-08-10](https://blog.calif.io/p/no-country-for-old-passwords)). In the bypass Huntress analysed, root file read and write reaches code execution through a launch daemon that runs a reverse shell at reboot or a modified shell startup file ([Huntress, 2026-08-07](https://www.huntress.com/blog/macos-screen-sharing-rce-patched)). One week before the fix, macOS reverse-engineer fG! described a pre-authentication defect in the same daemon that lets an unauthenticated caller "download any file from a vulnerable macOS machine", and said Apple had fixed it under a denial-of-service entry in the preceding bulletin ([fG!, 2026-07-29](https://reverse.put.as/2026/07/29/its-a-pre-auth-stupid/)), a characterisation Apple has not endorsed.
  247  
  248  **Contradiction:** Huntress says fG!'s proof-of-concept is tracked as CVE-2026-65400 and roots the bypass in a frame-length check in the Secure Remote Password code that returns a stale success status ([Huntress, 2026-08-07](https://www.huntress.com/blog/macos-screen-sharing-rce-patched)). Calif says that stale-return flaw is fG!'s earlier bug, fixed in macOS 26.6 without a CVE, and that CVE-2026-65400 is a separate state-machine desync that needs a valid account name ([Calif, 2026-08-10](https://blog.calif.io/p/no-country-for-old-passwords)). Apple credits CVE-2026-65400 to Alfredo Pesoli via Bynario Atlas, not to fG! ([Apple, 2026-08-06](https://support.apple.com/en-us/148170)), and Calif says fG! never reported his bug to Apple ([Calif, 2026-08-10](https://blog.calif.io/p/no-country-for-old-passwords)).
  249  
  250  **Exposure:** Macs below macOS Tahoe 26.6.1, Sequoia 15.7.9 or Sonoma 14.8.9 with Screen Sharing enabled and reachable, above all from the internet on port 5900, where NCSC-NL's confirmed cases were ([NCSC-NL, 2026-08-12](https://advisories.ncsc.nl/2026/ncsc-2026-0280.html)). Removing allowed accounts, disabling legacy VNC password authentication or rotating the VNC password does not help, and hosted bare-metal Macs commonly come provisioned with Screen Sharing enabled ([Huntress, 2026-08-07](https://www.huntress.com/blog/macos-screen-sharing-rce-patched)).
  251  
  252  **Detection:** in Apple's Endpoint Security screen-sharing attach events, Huntress reports that sessions established through the bypass it analysed carry the authentication type SRP rather than the RSA-SRP of a legitimate session, and that a session username of root, or null during account guessing, is a further signal ([Huntress, 2026-08-07](https://www.huntress.com/blog/macos-screen-sharing-rce-patched)). After patching, check hosts that were reachable for new launch daemons and modified shell startup files ([Huntress, 2026-08-07](https://www.huntress.com/blog/macos-screen-sharing-rce-patched)), and for sustained high-CPU processes, the miner outcome NCSC-NL reports ([NCSC-NL, 2026-08-12](https://advisories.ncsc.nl/2026/ncsc-2026-0280.html)).
  253  
  254  **Triage:** in the bypass Huntress analysed, a legitimate administrative session authenticates over the encrypted RSA-SRP path as a named account, while a session established through the bug carries the SRP type. Huntress calls a root session user a suspicious indicator, because that account is disabled by default and few administrators would enable it and use it for Screen Sharing, and a null user appears when an attacker guesses at account names ([Huntress, 2026-08-07](https://www.huntress.com/blog/macos-screen-sharing-rce-patched)). Calif withholds the details of the flaw it identifies as CVE-2026-65400, so whether that path leaves the same trace is not public ([Calif, 2026-08-10](https://blog.calif.io/p/no-country-for-old-passwords)).
  255  
  256  **Defender takeaway:** patch to macOS 26.6.1, 15.7.9 or 14.8.9 and turn Screen Sharing off wherever it is not needed ([BleepingComputer, 2026-08-14](https://www.bleepingcomputer.com/news/security/hackers-exploit-macos-screen-sharing-flaw-to-deploy-monero-miner/)). Treat any Mac that answered Screen Sharing from the internet before patching as possibly compromised and run the post-patch checks above.
  257  
  258  ## Update — 2026-08-11T04:45:00Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 876 words, lines 258-273
  274  ## Update — 2026-08-16T04:50:00Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 398 words, lines 274-285
  286  ## Correction — 2026-09-30T06:44:45Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 247 words, lines 286-289
  290  ## Improvement — 2026-10-21T08:25:45Z
  291  
  292  The CVE record scores CVE-2026-65400 9.8 under CVSS 3.1, for a network attack that needs no privileges and no user interaction ([ENISA EUVD, EUVD-2026-54216](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-54216)), above the 7.1 NCSC-NL gives ([NCSC-NL, 2026-08-07](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0280)) with low privileges required ([NCSC-NL CSAF, 2026-08-07](https://advisories.ncsc.nl/csaf/v2/2026/ncsc-2026-0280-1.json)). Apple credits the flaw to Alfredo Pesoli via Bynario Atlas, not to fG! ([Apple, 2026-08-06](https://support.apple.com/en-us/148170)), and Calif says fG! never reported his bug to Apple ([Calif, 2026-08-10](https://blog.calif.io/p/no-country-for-old-passwords)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain bdc1ea148a9830f045f877004ffe840eeeb6ab50: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -64,0 +65 @@ cves:
      {+- cisa-kev+}
@@ -231,0 +233,8 @@ updates:
  {+- at: "2026-12-13T14:33:23Z"+}
{+    run_id: 2026-12-13T1406Z-audit+}
{+    type: update+}
{+    internal: true+}
{+    summary: >+}
{+      CISA lists CVE-2026-65400 in its Known Exploited Vulnerabilities catalog, which the CVE status now+}
{+      records.+}
{+    fields: [cves]+}
