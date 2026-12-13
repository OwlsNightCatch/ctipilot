# review entries/2026-07-13/rejetto-hfs-session-forgery-prng-rce-cve-2026-61500.md against bdc1ea148a9830f045f877004ffe840eeeb6ab50 for 2026-12-13T1406Z-audit: current state and every change whole; collapsed: sources 4/5, evidence 3/4, updates 2/3, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-61500, Rejetto HFS < 3.2.1: predictable session-signing PRNG lets an unauthenticated attacker forge admin sessions to RCE (CVSS 9.3)"
    5  headline: "Rejetto HFS pre-auth session forgery reaches code execution and is exploited since 2026-10-02; update to 3.2.1"
    6  summary: >
    7    Rejetto HFS (HTTP File Server) 3.0.0–3.2.0 derives its session-cookie signing key from JavaScript's
    8    Math.random() and leaks that generator's outputs to unauthenticated clients, letting an attacker forge an
    9    administrator session and reach RCE via the server_code feature (CVE-2026-61500, CVSS 9.3). Fixed in 3.2.1
   10    (2026-07-13). GreyNoise reports an actor exploited it from 2026-10-02 to take
   11    over an unpatched HFS server and keep it as a relay in an intrusion campaign, so any exposed instance on an
   12    older build needs the upgrade and a compromise check.
   13  discovered_at: "2026-07-13T20:33:00Z"
   14  updated_at: "2026-11-25T04:48:00Z"
   15  event_date: "2026-07-13"
   16  run_id: 2026-07-13T2009Z-intel
   17  priority: notable
   18  immediate_action: null
   19  tags: [vulnerabilities, actively-exploited, rce, pre-auth, auth-bypass, patch-available]
   20  regions: [global]
   21  sectors: [technology]
   22  entities: ["actor:gt13", "product:rejetto-hfs"]
   23  techniques: [T1190, T1059, T1098.004, T1090]
   24  affected_products: ["Rejetto HFS"]
   25  cves:
   26    - id: CVE-2026-61500
   27      cvss: "9.3"
   28      epss: null
   29      type: auth-bypass
   30      vector: zero-click
   31      auth: pre-auth
   32      status: [exploited, patch-available, cisa-kev]
   33      affected: "3.0.0 – 3.2.0"
   34      fixed: "3.2.1"
   35  sources:
        … 4 sources record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 36-51
   52    - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
   53      publisher: "CISA Known Exploited Vulnerabilities catalogue"
   54      date: "2026-11-30"
   55      role: corroborating
   56  closed_sources: []
   57  evidence:
        … 3 evidence record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 58-64
   65    - quote: "Rejetto HTTP File Server (HFS) Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG) Vulnerability"
   66      publisher: "CISA Known Exploited Vulnerabilities catalogue"
   67      source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
   68  verification: multi-source
   69  sourcing_note: "CVE-2026-61500 detail from VulnCheck's advisory (finder Zach Hanley, Horizon3.ai); the 3.2.1 fix is confirmed by Rejetto's own GitHub release. Exploitation is reported by GreyNoise (an actor's use of an unpatched HFS server from 2026-10-02, inferred from admin requests carrying a forged cookie) and, as reconnaissance against canaries, by SecurityWeek citing VulnCheck."
   70  confidence: high
   71  references: []
   72  deep_dive: false
   73  deep_dive_category: null
   74  org_triage: null
   75  classification:
   76    reliability: B
   77    credibility: 2
   78  watchlist_hit: false
   79  actions:
   80    - "Upgrade every internet-exposed Rejetto HFS to 3.2.1 and, on any instance that ran an older build while reachable, look for an SSH key in /root/.ssh/authorized_keys, HFS command hooks and server_code content nobody added, treating a hit as a compromised host, because an actor exploited CVE-2026-61500 from 2026-10-02 and kept a hijacked HFS server as a relay."
   81  updates:
   82  … 2026-11-25T04:48:00Z update: GreyNoise reports that an actor exploited CVE-2026-61500 on an unpatched Rejetto HFS server from 2026-10-02, forging the admin cookie and keeping the host as a relay for an intrusion campaign; VulnCheck had warned of reconnaissance against the flaw the same day. The entry now carries only CVE-2026-61500, the flaw its cited sources describe, and the earlier six-CVE chain wording is withdrawn.
   92  … 2026-11-29T14:39:23Z improvement internal: The technique mapping adds SSH authorized keys and proxy, the two GreyNoise-reported behaviours the analysis already describes: an SSH key appended to root's authorized_keys and the server kept as a relay.
  101    - at: "2026-12-13T14:33:24Z"
  102      run_id: 2026-12-13T1406Z-audit
  103      type: update
  104      internal: true
  105      summary: >
  106        CISA lists CVE-2026-61500 in its Known Exploited Vulnerabilities catalog, which the CVE status now
  107        records.
  108      fields: [cves, sources, evidence]
  109  migrated_from: null
  110  ---
  111  
  112  VulnCheck disclosed CVE-2026-61500 in Rejetto HFS (HTTP File Server) 3.0.0 through 3.2.0 ([VulnCheck, 2026-07-13](https://www.vulncheck.com/advisories/rejetto-hfs-session-forgery-via-predictable-signing-key)), fixed in 3.2.1 on 2026-07-13 ([Rejetto, 2026-07-13](https://github.com/rejetto/hfs/releases/tag/v3.2.1)). The headline flaw, CVE-2026-61500 (CVSS 4.0 9.3, CWE-338 weak PRNG), derives the session-cookie signing key from JavaScript's non-cryptographic `Math.random()` and leaks outputs of that same generator to unauthenticated clients on the login endpoint; an attacker who collects a small number of login responses can reconstruct the generator's internal state, recover the signing key and forge a valid administrator session cookie, reaching full admin access and code execution through HFS's built-in `server_code` configuration feature, with no authentication or user interaction ([VulnCheck, 2026-07-13](https://www.vulncheck.com/advisories/rejetto-hfs-session-forgery-via-predictable-signing-key)). Exploitation is reported: VulnCheck warned on 2026-10-02 of small-scale reconnaissance against CVE-2026-61500 that hit its canaries ([SecurityWeek, 2026-10-05](https://www.securityweek.com/exploitation-hits-rejetto-hfs-vulnerability-discovered-by-ai/)), and GreyNoise observed an actor forge the admin cookie on an unpatched HFS server from 2026-10-02 and keep it as a relay ([GreyNoise, 2026-11-23](https://www.greynoise.io/blog/check-point-security-management-servers-intrusion-campaign)).
  113  
  114  **Exposure:** any internet-reachable Rejetto HFS 3.0.0 through 3.2.0 ([VulnCheck, 2026-07-13](https://www.vulncheck.com/advisories/rejetto-hfs-session-forgery-via-predictable-signing-key)); GreyNoise saw an unpatched server taken over from 2026-10-02 ([GreyNoise, 2026-11-23](https://www.greynoise.io/blog/check-point-security-management-servers-intrusion-campaign)).
  115  
  116  **Detection:** in HFS request logs, the recovery-then-forge sequence shows as a short burst of repeated login requests immediately followed by an authenticated, admin-privileged session, then privileged actions such as `server_code` edits, command hooks or an SSH key appended to root's authorized_keys from that session, with a forged cookie carrying a flag that lets it work from any source address ([GreyNoise, 2026-11-23](https://www.greynoise.io/blog/check-point-security-management-servers-intrusion-campaign)).
  117  
  118  **Triage:** a genuine admin login issues a `Set-Cookie` from the server before any privileged action; a forged session presents a valid-looking admin cookie the server never issued and is typically preceded by a cluster of login probes used to recover the generator state, either signal alone is weak, the sequence is the tell.
  119  
  120  **Defender takeaway:** treat any internet-reachable HFS instance below 3.2.1 as possibly compromised now that exploitation is reported, and upgrade to 3.2.1; the primitive is a forged admin cookie, not a memory-corruption craft, so weaponisation is cheap.
  121  
  122  ## Update — 2026-11-25T04:48:00Z
  123  
  124  GreyNoise reports that an actor it tracks as GT13 exploited CVE-2026-61500 on an unpatched Rejetto HFS server from 2026-10-02: repeated login requests gave it the generator state, it forged an administrator cookie that carried a flag letting it work from any address, and it then used HFS command hooks to append an SSH key to root's authorized_keys and kept the server as a relay for an intrusion campaign against Check Point management servers ([GreyNoise, 2026-11-23](https://www.greynoise.io/blog/check-point-security-management-servers-intrusion-campaign)). VulnCheck had warned on 2026-10-02 of small-scale reconnaissance against the flaw that hit its canaries ([SecurityWeek, 2026-10-05](https://www.securityweek.com/exploitation-hits-rejetto-hfs-vulnerability-discovered-by-ai/)). Upgrade to 3.2.1 and check any instance that ran an older build while reachable. The earlier description of a six-CVE chain with five companion CVEs is withdrawn: the cited sources describe CVE-2026-61500 only.

## This fire's changes, word by word (git diff -U0 --word-diff=plain bdc1ea148a9830f045f877004ffe840eeeb6ab50: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -32 +32 @@ cves:
    status: [exploited, [-patch-available]-]{+patch-available, cisa-kev]+}
@@ -51,0 +52,4 @@ sources:
  {+- url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
{+    publisher: "CISA Known Exploited Vulnerabilities catalogue"+}
{+    date: "2026-11-30"+}
{+    role: corroborating+}
@@ -60,0 +65,3 @@ evidence:
  {+- quote: "Rejetto HTTP File Server (HFS) Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG) Vulnerability"+}
{+    publisher: "CISA Known Exploited Vulnerabilities catalogue"+}
{+    source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
@@ -64 +70,0 @@ confidence: high
[-update_of: null-]
@@ -94,0 +101,8 @@ updates:
  {+- at: "2026-12-13T14:33:24Z"+}
{+    run_id: 2026-12-13T1406Z-audit+}
{+    type: update+}
{+    internal: true+}
{+    summary: >+}
{+      CISA lists CVE-2026-61500 in its Known Exploited Vulnerabilities catalog, which the CVE status now+}
{+      records.+}
{+    fields: [cves, sources, evidence]+}
