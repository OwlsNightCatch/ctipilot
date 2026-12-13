# review entries/2026-07-09/unk-masstraction-roundcube-edge-exploitation.md against bdc1ea148a9830f045f877004ffe840eeeb6ab50 for 2026-12-13T1406Z-audit: current state and every change whole; collapsed: sources 1/2, evidence 3/5, updates 0/1, sections 0/0 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: threat
    4  title: "UNK_MassTraction: suspected China-aligned actor exploits Roundcube as an edge device, chaining CVE-2024-42009 XSS into CVE-2025-49113 deserialization"
    5  headline: "Proofpoint: China-aligned cluster turns a viewed email into a Roundcube foothold — XSS-delivered IceCube stealer chains into a deserialization webshell"
    6  summary: >
    7    Proofpoint named UNK_MassTraction, a suspected China-aligned cluster that since
    8    May 2026 has exploited Roundcube webmail as an edge device against physics/
    9    engineering departments at US and Canadian universities. A crafted email that
   10    is merely viewed triggers CVE-2024-42009 (XSS), executing the IceCube stealer
   11    in-session; IceCube then exploits CVE-2025-49113 (PHP deserialization) to plant
   12    the SquareShell webshell or load the VShell backdoor in memory. Both CVEs are
   13    patched — the actionable item is patch-verification and hunting the chain on
   14    any Roundcube instance, including EU research/education mail.
   15  discovered_at: "2026-07-09T20:42:00Z"
   16  updated_at: null
   17  event_date: "2026-07-07"
   18  run_id: 2026-07-09T2009Z-intel
   19  priority: notable
   20  immediate_action: null
   21  tags: [espionage, nation-state, phishing, vulnerabilities, china-nexus]
   22  regions: [us, europe]
   23  sectors: [education, public-sector, technology]
   24  entities: [actor:unk-masstraction, tool:icecube-stealer]
   25  techniques: [T1566, T1203, T1190, T1505.003, T1620]
   26  affected_products: ["Roundcube Webmail"]
   27  cves:
   28    - id: CVE-2024-42009
   29      cvss: null
   30      epss: null
   31      type: xss
   32      vector: user-interaction
   33      auth: pre-auth
   34      status: [exploited, patch-available, cisa-kev]
   35      affected: "Roundcube (versions vulnerable to CVE-2024-42009)"
   36      fixed: null
   37    - id: CVE-2025-49113
   38      cvss: null
   39      epss: null
   40      type: deserialization
   41      vector: zero-click
   42      auth: post-auth
   43      status: [exploited, patch-available, cisa-kev]
   44      affected: "Roundcube (versions vulnerable to CVE-2025-49113)"
   45      fixed: null
   46  sources:
        … 1 sources record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 47-50
   51    - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
   52      publisher: "CISA Known Exploited Vulnerabilities catalogue"
   53      date: "2026-02-20"
   54      role: corroborating
   55  closed_sources: []
   56  evidence:
        … 3 evidence record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 57-62
   63    - quote: "RoundCube Webmail Cross-Site Scripting Vulnerability"
   64      publisher: "CISA Known Exploited Vulnerabilities catalogue"
   65      source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
   66    - quote: "RoundCube Webmail Deserialization of Untrusted Data Vulnerability"
   67      publisher: "CISA Known Exploited Vulnerabilities catalogue"
   68      source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
   69  verification: single-source
   70  sourcing_note: "Single-sourced to Proofpoint's report of 2026-07-07, which reports the campaign ongoing since May 2026; no independent write-up corroborated it as of 2026-07-09."
   71  confidence: medium
   72  references: []
   73  deep_dive: false
   74  deep_dive_category: null
   75  org_triage: null
   76  classification:
   77    reliability: B
   78    credibility: 2
   79  watchlist_hit: false
   80  actions:
   81    - "Verify every Roundcube instance — especially research/education and public-sector webmail — is patched against CVE-2024-42009 and CVE-2025-49113, and treat unpatched webmail as an internet-facing edge device on par with a VPN concentrator."
   82    - "Hunt the post-exploitation chain on Roundcube servers: unexpected PHP-upload-handler deserialization activity, webshell files planted in plugin directories (timestomped to match legitimate plugins), and Roundcube session termination bursts that force user logout and clear forensic state."
   83  updates:
   84    - at: "2026-12-13T14:33:23Z"
   85      run_id: 2026-12-13T1406Z-audit
   86      type: update
   87      internal: true
   88      summary: >
   89        CISA lists CVE-2024-42009 and CVE-2025-49113 in its Known Exploited Vulnerabilities catalog, which
   90        the CVE statuses now record. The sourcing note was reworded to plain provenance (Proofpoint's single
   91        report of 2026-07-07, no corroboration as of 2026-07-09) without the house carve-out labels.
   92      fields: [cves, sourcing_note, sources, evidence]
   93  migrated_from: null
   94  ---
   95  
   96  Proofpoint Threat Research documented **UNK_MassTraction**, a suspected China-aligned espionage cluster that since May 2026 has targeted physics and engineering departments at US and Canadian universities by exploiting Roundcube webmail as an edge device rather than phishing end users for credentials ([Proofpoint, 2026-07-07](https://www.proofpoint.com/us/blog/threat-insight/one-email-closer-edge-unkmasstraction-physics-exploitation)). The initial vector is **CVE-2024-42009**, a Roundcube XSS that executes attacker JavaScript via the `onanimationstart` handler the moment a crafted email is opened in a vulnerable client — no attachment or link click required (`T1566` delivery, `T1203` client-side execution). That JavaScript loads **IceCube**, a Roundcube stealer that escapes the mail client's iframe by DOM traversal to reach the full DOM and the authenticated session, harvesting usernames, passwords, 2FA material and cookies; Proofpoint notes IceCube's verbose, well-commented code was likely produced with LLM assistance ([Proofpoint, 2026-07-07](https://www.proofpoint.com/us/blog/threat-insight/one-email-closer-edge-unkmasstraction-physics-exploitation)).
   97  
   98  IceCube then uses "helper" modules and the session's CSRF token to trigger **CVE-2025-49113**, a PHP object-deserialization flaw in Roundcube's handling of the embedded `Crypt_GPG_Engine`: a serialized gadget whose `__destruct()` passes `_gpgconf` into a shell-execution path lets the actor plant the **SquareShell** webshell into a plugin directory — timestomped to match a legitimate plugin — for remote code execution (`T1190` server-side exploitation, `T1505.003` web shell) ([Proofpoint, 2026-07-07](https://www.proofpoint.com/us/blog/threat-insight/one-email-closer-edge-unkmasstraction-physics-exploitation)). A fallback channel introduced in June 2026 downloads an architecture-specific ELF loader that reflectively loads the publicly available VShell Go backdoor into memory (`T1620`), spoofing a kernel-worker process name; VShell's interactive shell and port-forwarding are the likely pivot into the target network. IceCube also installs "deferred triggers" that re-attempt exploitation if the user changes tabs or clicks logout, then destroys Roundcube sessions to force logout and remove forensic evidence. Attribution to a China-aligned actor rests on covert-VPS infrastructure reuse across China-aligned actors, Chinese-language build artifacts, and VShell tradecraft precedent (cited as tooling overlap, not the same actor) ([Proofpoint, 2026-07-07](https://www.proofpoint.com/us/blog/threat-insight/one-email-closer-edge-unkmasstraction-physics-exploitation)).
   99  
  100  **Defender takeaway:** the confirmed targets are North American universities, but both exploited CVEs are patched upstream and Roundcube is one of the most widely deployed open-source webmail platforms across European academic, research and public-sector mail infrastructure — so the transferable lesson is to defend webmail as an edge device: patch-verify Roundcube and hunt the described chain. **Triage:** the XSS fires on message view, so a benign-looking, low-effort marketing/spam-styled email can be the trigger; the discriminators on the server side are PHP deserialization events from the upload/preferences handler, new files in Roundcube plugin directories whose modification time was copied from a sibling plugin, and abrupt session-destruction bursts — the last of these is the actor removing evidence, not normal user logout.

## This fire's changes, word by word (git diff -U0 --word-diff=plain bdc1ea148a9830f045f877004ffe840eeeb6ab50: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -15,0 +16 @@ discovered_at: "2026-07-09T20:42:00Z"
{+updated_at: null+}
@@ -33 +34 @@ cves:
    status: [exploited, [-patch-available]-]{+patch-available, cisa-kev]+}
@@ -35 +36 @@ cves:
    fixed: [-"vendor-patched (2024)"-]{+null+}
@@ -42 +43 @@ cves:
    status: [exploited, [-patch-available]-]{+patch-available, cisa-kev]+}
@@ -44 +45 @@ cves:
    fixed: [-"vendor-patched (2025)"-]{+null+}
@@ -49,0 +51,4 @@ sources:
  {+- url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
{+    publisher: "CISA Known Exploited Vulnerabilities catalogue"+}
{+    date: "2026-02-20"+}
{+    role: corroborating+}
@@ -57,0 +63,6 @@ evidence:
  {+- quote: "RoundCube Webmail Cross-Site Scripting Vulnerability"+}
{+    publisher: "CISA Known Exploited Vulnerabilities catalogue"+}
{+    source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
{+  - quote: "RoundCube Webmail Deserialization of Untrusted Data Vulnerability"+}
{+    publisher: "CISA Known Exploited Vulnerabilities catalogue"+}
{+    source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
@@ -59 +70 @@ verification: single-source
sourcing_note: "Single-sourced to [-Proofpoint at time-]{+Proofpoint's report+} of[-writing (SINGLE-SOURCE-OTHER; not a national-CERT carve-out); no independent corroborating write-up found this run. Carried within the developing-story window (published-] 2026-07-07, {+which reports the+} campaign ongoing since May [-2026)."-]{+2026; no independent write-up corroborated it as of 2026-07-09."+}
@@ -61 +71,0 @@ confidence: medium
[-update_of: null-]
@@ -72,0 +83,10 @@ actions:
{+updates:+}
{+  - at: "2026-12-13T14:33:23Z"+}
{+    run_id: 2026-12-13T1406Z-audit+}
{+    type: update+}
{+    internal: true+}
{+    summary: >+}
{+      CISA lists CVE-2024-42009 and CVE-2025-49113 in its Known Exploited Vulnerabilities catalog, which+}
{+      the CVE statuses now record. The sourcing note was reworded to plain provenance (Proofpoint's single+}
{+      report of 2026-07-07, no corroboration as of 2026-07-09) without the house carve-out labels.+}
{+    fields: [cves, sourcing_note, sources, evidence]+}
