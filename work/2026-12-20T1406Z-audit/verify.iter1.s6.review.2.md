# review entries/2026-08-08/cve-2026-65400-macos-screen-sharing-auth-state-bypass.md against ccc202add47dabdf239dd37ccb8f46ecef5bba49 for 2026-12-20T1406Z-audit: current state and every change whole; collapsed: sources 12/12, evidence 9/9, updates 5/6, sections 3/5 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: >
    5    CVE-2026-65400: macOS Screen Sharing may let a network attacker authenticate without valid
    6    credentials, the second severe defect in the daemon in two releases
    7  headline: >
    8    macOS Screen Sharing flaw may let a network attacker in without credentials; exploited to root,
    9    fixed in 26.6.1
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
        … 12 sources record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 69-116
  117  closed_sources: []
  118  evidence:
        … 9 evidence record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 119-139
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
  233  … 2026-12-13T14:33:23Z update internal: CISA lists CVE-2026-65400 in its Known Exploited Vulnerabilities catalog, which the CVE status now records.
  241    - at: "2026-12-20T15:31:00Z"
  242      run_id: 2026-12-20T1406Z-audit
  243      type: correction
  244      summary: >
  245        Apple says a network attacker may be able to authenticate, so the title and headline keep that
  246        modality and give root as what the observed attacks reached; the exposed-population description is
  247        cut to what Calif states; the CVSS comparison stays in the 2026-10-21 improvement.
  248      fields: [body, headline, title]
  249  migrated_from: null
  250  ---
  251  
  252  Apple's 2026-08-06 updates for macOS Tahoe 26.6.1 ([Apple, 2026-08-06](https://support.apple.com/en-us/148170)), Sequoia 15.7.9 ([Apple, 2026-08-06](https://support.apple.com/en-us/148171)) and Sonoma 14.8.9 ([Apple, 2026-08-06](https://support.apple.com/en-us/148172)) fix CVE-2026-65400 in Screen Sharing, the VNC-based remote-desktop service built into macOS. Apple says "An attacker on the network may be able to authenticate to Screen Sharing without valid credentials" ([Apple, 2026-08-06](https://support.apple.com/en-us/148170)). NCSC-NL reported on 2026-08-12 that active abuse had been observed on multiple systems whose port 5900 was reachable from the internet, with root access obtained and a Monero miner planted in every case ([NCSC-NL, 2026-08-12](https://advisories.ncsc.nl/2026/ncsc-2026-0280.html)), and CISA added the flaw to its Known Exploited Vulnerabilities catalog on 2026-08-18 ([CISA KEV catalog, 2026-08-18](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)).
  253  
  254  The daemon behind the service, `screensharingd`, runs as root, so an attacker who gets in through the flaw is not confined to one account ([Calif, 2026-08-10](https://blog.calif.io/p/no-country-for-old-passwords)). In the bypass Huntress analysed, root file read and write reaches code execution through a launch daemon that runs a reverse shell at reboot or a modified shell startup file ([Huntress, 2026-08-07](https://www.huntress.com/blog/macos-screen-sharing-rce-patched)). One week before the fix, macOS reverse-engineer fG! described a pre-authentication defect in the same daemon that lets an unauthenticated caller "download any file from a vulnerable macOS machine", and said Apple had fixed it under a denial-of-service entry in the preceding bulletin ([fG!, 2026-07-29](https://reverse.put.as/2026/07/29/its-a-pre-auth-stupid/)).
  255  
  256  **Contradiction:** Huntress says fG!'s proof-of-concept is tracked as CVE-2026-65400 and roots the bypass in a frame-length check in the Secure Remote Password code that returns a stale success status ([Huntress, 2026-08-07](https://www.huntress.com/blog/macos-screen-sharing-rce-patched)). Calif says that stale-return flaw is fG!'s earlier bug, fixed in macOS 26.6 without a CVE, and that CVE-2026-65400 is a separate state-machine desync that needs a valid account name ([Calif, 2026-08-10](https://blog.calif.io/p/no-country-for-old-passwords)). Apple credits CVE-2026-65400 to Alfredo Pesoli via Bynario Atlas, not to fG! ([Apple, 2026-08-06](https://support.apple.com/en-us/148170)).
  257  
  258  **Exposure:** Macs below macOS Tahoe 26.6.1, Sequoia 15.7.9 or Sonoma 14.8.9 with Screen Sharing enabled and reachable, above all from the internet on port 5900, where NCSC-NL's confirmed cases were ([NCSC-NL, 2026-08-12](https://advisories.ncsc.nl/2026/ncsc-2026-0280.html)). Removing allowed accounts, disabling legacy VNC password authentication or rotating the VNC password does not help, and hosted bare-metal Macs commonly come provisioned with Screen Sharing enabled ([Huntress, 2026-08-07](https://www.huntress.com/blog/macos-screen-sharing-rce-patched)).
  259  
  260  **Detection:** in Apple's Endpoint Security screen-sharing attach events, Huntress reports that sessions established through the bypass it analysed carry the authentication type SRP rather than the RSA-SRP of a legitimate session, and that a session username of root, or null during account guessing, is a further signal ([Huntress, 2026-08-07](https://www.huntress.com/blog/macos-screen-sharing-rce-patched)). After patching, check hosts that were reachable for new launch daemons and modified shell startup files ([Huntress, 2026-08-07](https://www.huntress.com/blog/macos-screen-sharing-rce-patched)), and for sustained high-CPU processes, the miner outcome NCSC-NL reports ([NCSC-NL, 2026-08-12](https://advisories.ncsc.nl/2026/ncsc-2026-0280.html)).
  261  
  262  **Triage:** in the bypass Huntress analysed, a legitimate administrative session authenticates over the encrypted RSA-SRP path as a named account, while a session established through the bug carries the SRP type. Huntress calls a root session user a suspicious indicator, and a null user appears when an attacker guesses at account names ([Huntress, 2026-08-07](https://www.huntress.com/blog/macos-screen-sharing-rce-patched)). Calif withholds the details of the flaw it identifies as CVE-2026-65400, so whether that path leaves the same trace is not public ([Calif, 2026-08-10](https://blog.calif.io/p/no-country-for-old-passwords)).
  263  
  264  **Defender takeaway:** patch to macOS 26.6.1, 15.7.9 or 14.8.9 and turn Screen Sharing off wherever it is not needed ([BleepingComputer, 2026-08-14](https://www.bleepingcomputer.com/news/security/hackers-exploit-macos-screen-sharing-flaw-to-deploy-monero-miner/)). Treat any Mac that answered Screen Sharing from the internet before patching as possibly compromised and run the post-patch checks above.
  265  
  266  ## Update — 2026-08-11T04:45:00Z
  267  
  268  Apple's advisory says an attacker on the network may be able to authenticate to Screen Sharing without valid credentials. Three things published since change what a defender should do about it.
  269  
  270  **It is remote root, and the exploit is a weekend's work.** Calif pulled the 26.6 and 26.6.1 binaries, diffed them, and had a working exploit against a live 26.6 machine about four hours later ([Calif, 2026-08-10](https://blog.calif.io/p/no-country-for-old-passwords)). The severity is higher than the advisory line implies because `screensharingd`, the daemon answering those connections, runs as root, so an attacker does not land in the account they authenticated as, but can reach every account on the machine and install what they like. Huntress, analysing the same patch independently, describes the result as arbitrary file read and write as root, reached through the daemon's privileged file-copy helper processes, and lists code execution through a launch daemon that runs an on-disk reverse shell at reboot or a modified shell startup file that fires when a terminal is opened ([Huntress, 2026-08-07](https://www.huntress.com/blog/macos-screen-sharing-rce-patched)). Huntress also notes that an earlier public proof-of-concept's cron-based path did *not* work as implemented, because the cron location it wrote to is protected, and that its author later scoped that path to systems with System Integrity Protection disabled. The launch-daemon and shell-startup paths are not limited that way.
  271  
  272  **There were two pre-auth bugs, not one, and only one got a CVE.** Calif reports that `screensharingd` carried two independent critical flaws sitting in the same source file. The first was found by the researcher fG! (@osxreverser), never reported to Apple, and killed by Apple in the 26.6 release of 2026-07-27 alongside less severe reported bugs; it has no CVE to this day, and none of the three Screen Sharing entries in that July advisory was described as pre-authentication ([Calif, 2026-08-10](https://blog.calif.io/p/no-country-for-old-passwords)). Calif characterises that first bug as a single wrong return: a length check bailing out early on an oversized frame and handing back the success code from the preceding read, which the caller reads as an authentication step having passed. The second bug is CVE-2026-65400, fixed out of band on 2026-08-06, and Calif states it needs one thing the first did not: a valid account *name*, which is not a secret because macOS prints usernames on the login window. Both, in Calif's account, are pure logic errors: no heap grooming, no address-space defeat, no race to win, and no crash; one or two packets in the right order.
  273  
  274  **The two accounts of the root cause do not agree, and the difference is worth knowing.** Huntress roots CVE-2026-65400 in the Secure Remote Password implementation, stating that the daemon's frame-length validator erroneously returns a stale success status so the connection is treated as authenticated, and that the session then continues without cryptographic protection ([Huntress, 2026-08-07](https://www.huntress.com/blog/macos-screen-sharing-rce-patched)). Calif assigns that same stale-return mechanism to the *first*, uncredited bug, and says CVE-2026-65400 is instead a state-machine desync whose details it is withholding until more machines have updated ([Calif, 2026-08-10](https://blog.calif.io/p/no-country-for-old-passwords)). The practical consequence of the disagreement is a defensive one: a reader who has only seen the Huntress write-up may conclude the mechanism is fully public, when the more granular account says the mechanism behind the CVE that is actually patched this month has not been published.
  275  
  276  **Exposure.** Calif cites the scan by the researcher who started the affair, which found around 40,000 Macs with Screen Sharing reachable from the internet, a number Calif puts down to the service being switched on in offices, labs and rack-mounted Mac minis ([Calif, 2026-08-10](https://blog.calif.io/p/no-country-for-old-passwords)). Huntress reports a separate concern for managed estates: providers of hosted bare-metal Macs commonly provision these services enabled, a search of internet-wide scan data shows tens of thousands of potentially vulnerable hosts, and at the time of writing some providers had not folded the latest updates into their base images, so newly provisioned hosts were still coming up on the previous, vulnerable version ([Huntress, 2026-08-07](https://www.huntress.com/blog/macos-screen-sharing-rce-patched)).
  277  
  278  **Detection.** Huntress describes a telemetry-level discriminator drawn from Apple's Endpoint Security event stream. On a screen-sharing attach event, a legitimate authenticated session reports its authentication type as `RSA-SRP`, while a session established through this bug reports the weaker `SRP` value, because no cryptography is applied to it. The session username is the second signal: `root` is a suspicious indicator, since that account is disabled by default on macOS and few administrators would enable it and then use it for Screen Sharing, and an attacker guessing at account names produces attach events with a null session username, noisy enumeration that is itself worth alerting on. At the process layer, execution of the daemon's file-copy sender helper with a user and group identifier of 0 and 80 accompanies information-disclosure attempts, though Huntress notes those values do not stay static once the attacker enumerates another local account.
  279  
  280  **Triage:** Screen Sharing is a real administrative tool, so the session itself is not the signal; the authentication type is. Huntress ties the unencrypted variant to sessions established through the bug and calls a `root` session username a suspicious indicator that few administrators would produce, while an ordinary remote-support session by an administrator authenticates over the encrypted path as a named account ([Huntress, 2026-08-07](https://www.huntress.com/blog/macos-screen-sharing-rce-patched)). Where that telemetry is unavailable, the fallback discriminator is exposure rather than behaviour: a Screen Sharing listener answering from an untrusted network at all is the condition this bug needs.
  281  
  282  ## Update — 2026-08-16T04:50:00Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 398 words, lines 282-293
  294  ## Correction — 2026-09-30T06:44:45Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 247 words, lines 294-297
  298  ## Improvement — 2026-10-21T08:25:45Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 65 words, lines 298-301
  302  ## Correction — 2026-12-20T15:31:00Z
  303  
  304  Apple's advisory says a network attacker may be able to authenticate to Screen Sharing without valid credentials; root access is what NCSC-NL reports from the observed attacks, not a capability Apple states ([Apple, 2026-08-06](https://support.apple.com/en-us/148170); [NCSC-NL, 2026-08-12](https://advisories.ncsc.nl/2026/ncsc-2026-0280.html)). Calif gives the exposed population as around 40,000 Macs and explains the number by offices, labs and rack-mounted Mac minis, without the residential and university split stated earlier ([Calif, 2026-08-10](https://blog.calif.io/p/no-country-for-old-passwords)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain ccc202add47dabdf239dd37ccb8f46ecef5bba49: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -5,2 +5,2 @@ title: >
  CVE-2026-65400: macOS Screen Sharing [-lets-]{+may let+} a network attacker authenticate without valid
  credentials, the second severe defect in the[-same-] daemon in two releases
@@ -8,2 +8,2 @@ headline: >
[-Attackers exploit a-]  macOS Screen Sharing flaw [-that lets-]{+may let+} a network attacker in[-as root-] without [-valid credentials,-]{+credentials; exploited to root,+}
  fixed in 26.6.1
@@ -240,0 +241,8 @@ updates:
  {+- at: "2026-12-20T15:31:00Z"+}
{+    run_id: 2026-12-20T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      Apple says a network attacker may be able to authenticate, so the title and headline keep that+}
{+      modality and give root as what the observed attacks reached; the exposed-population description is+}
{+      cut to what Calif states; the CVSS comparison stays in the 2026-10-21 improvement.+}
{+    fields: [body, headline, title]+}
@@ -244 +252 @@ migrated_from: null
… in Screen Sharing, the VNC-based remote-desktop service built into macOS. [-Apple's description of the impact is unusually direct for a first-party bulletin:-]{+Apple says+} "An attacker on the network may be able to authenticate to Screen Sharing without valid [-credentials", with the cause given as "An authentication issue was addressed with improved state management"-]{+credentials"+} ([Apple, 2026-08-06](https://support.apple.com/en-us/148170)). NCSC-NL[-carried it to European constituents the following day, classing it CWE-287 ([NCSC-NL, 2026-08-07](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0280)). Apple published no severity score; NCSC-NL scores it 7.1 ([NCSC-NL, 2026-08-07](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0280)), under CVSS 3.1 with low privileges required ([NCSC-NL CSAF, 2026-08-07](https://advisories.ncsc.nl/csaf/v2/2026/ncsc-2026-0280-1.json)), and the CVE record scores it 9.8, with no privileges or user interaction required ([ENISA EUVD, EUVD-2026-54216](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-54216)). NCSC-NL-] reported on 2026-08-12 that active abuse had been observed on …
@@ -246 +254 @@ Apple's 2026-08-06 updates for macOS Tahoe 26.6.1 ([Apple, 2026-08-06](https://s
… the flaw is not confined to one account ([Calif, 2026-08-10](https://blog.calif.io/p/no-country-for-old-passwords)).[-Calif says the flaw needs a valid account name, which macOS prints on the login window ([Calif, 2026-08-10](https://blog.calif.io/p/no-country-for-old-passwords)).-] In the bypass Huntress analysed, root file read and write … it under a denial-of-service entry in the preceding bulletin ([fG!, [-2026-07-29](https://reverse.put.as/2026/07/29/its-a-pre-auth-stupid/)), a characterisation Apple has not endorsed.-]{+2026-07-29](https://reverse.put.as/2026/07/29/its-a-pre-auth-stupid/)).+}
@@ -248 +256 @@ The daemon behind the service, `screensharingd`, runs as root, so an attacker wh
… to Alfredo Pesoli via Bynario Atlas, not to fG! ([Apple, [-2026-08-06](https://support.apple.com/en-us/148170)), and Calif says fG! never reported his bug to Apple ([Calif, 2026-08-10](https://blog.calif.io/p/no-country-for-old-passwords)).-]{+2026-08-06](https://support.apple.com/en-us/148170)).+}
@@ -254 +262 @@ The daemon behind the service, `screensharingd`, runs as root, so an attacker wh
… type. Huntress calls a root session user a suspicious indicator,[-because that account is disabled by default and few administrators would enable it and use it for Screen Sharing,-] and a null user appears when an attacker guesses at …
@@ -268 +276 @@ Apple's advisory says an attacker on the network may be able to authenticate to
… around 40,000 Macs with Screen Sharing reachable from the internet, [-mostly residential addresses but including university-]{+a number Calif puts down to the service being switched on in offices, labs+} and [-company hosts-]{+rack-mounted Mac minis+} ([Calif, 2026-08-10](https://blog.calif.io/p/no-country-for-old-passwords)). Huntress reports a separate concern for managed estates: …
@@ -292,0 +301,4 @@ The CVE record scores CVE-2026-65400 9.8 under CVSS 3.1, for a network attack th

{+## Correction — 2026-12-20T15:31:00Z+}

{+Apple's advisory says a network attacker may be able to authenticate to … (66 words, whole in the current state above) … Mac minis, without the residential and university split stated earlier ([Calif, 2026-08-10](https://blog.calif.io/p/no-country-for-old-passwords)).+}
