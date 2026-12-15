# review entries/2026-12-12/cve-2026-140097-vite-dev-server-request-injection-reads.md against 4deca8cb30a3f11e30ef24249d8694d56786546f for 2026-12-15T0355Z-intel: current state and every change whole; collapsed: sources 4/6, evidence 2/4, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-140097, Vite: dev-server request injection reads files outside the allow list and can run code; on CISA KEV (CVSS 4.0 9.1)"
    5  headline: "CISA lists the Vite dev-server flaw CVE-2026-140097 as exploited; update and keep dev servers off routable addresses"
    6  summary: >
    7    CISA added CVE-2026-140097 in the Vite front-end build tool's development server to its KEV catalogue on 2026-12-11. Lupovis dates first exploitation on its Vite dev-server sensors to 15 November to 9 December and reports, from 2026-12-12, a second implant that steals AI coding-tool credentials, plants an SSH key and escalates through sudo or Docker. A remote unauthenticated request to a network-exposed dev server can read files outside the project and reach code execution in the dev-server process, fixed in Vite 6.4.6, 7.3.8, 8.1.7, 8.2.5 and 8.3.7 and vite-plus 1.5.1.
    8  discovered_at: "2026-12-12T04:22:30Z"
    9  updated_at: "2026-12-15T04:34:05Z"
   10  event_date: "2026-12-11"
   11  run_id: 2026-12-12T0356Z-intel
   12  priority: notable
   13  immediate_action: null
   14  tags: [vulnerabilities, actively-exploited, cisa-kev, rce, info-disclosure, pre-auth, patch-available]
   15  regions: [global]
   16  sectors: [technology, public-sector]
   17  entities: [product:vite]
   18  techniques: [T1190, T1059.007, T1005, T1552.001, T1548.003, T1611, T1098.004, T1552.004, T1555.001]
   19  affected_products: ["Vite", "vite-plus"]
   20  cves:
   21    - id: CVE-2026-140097
   22      cvss: "9.1"
   23      epss: null
   24      type: rce
   25      vector: zero-click
   26      auth: pre-auth
   27      status: [exploited, cisa-kev, patch-available]
   28      affected: "4.0.0 to before 6.4.6; 7.0.0 to before 7.3.8; 8.0.0 to before 8.1.7; 8.2.0 to before 8.2.5; 8.3.0 to before 8.3.7; vite-plus before 1.5.1"
   29      fixed: "6.4.6, 7.3.8, 8.1.7, 8.2.5, 8.3.7; vite-plus 1.5.1"
   30  sources:
        … 4 sources record(s) unchanged since 4deca8cb30a3f11e30ef24249d8694d56786546f, lines 31-46
   47    - url: "https://www.lupovis.io/blog/vite-sw-rpc-backdoor-claude-codex-antigravity"
   48      publisher: "Lupovis"
   49      date: "2026-12-13"
   50      role: corroborating
   51    - url: "https://www.securityweek.com/critical-vite-vulnerability-exploited-before-cve-publication/"
   52      publisher: "SecurityWeek"
   53      date: "2026-12-14"
   54      role: corroborating
   55  closed_sources: []
   56  evidence:
        … 2 evidence record(s) unchanged since 4deca8cb30a3f11e30ef24249d8694d56786546f, lines 57-60
   61    - quote: "a new toolkit started hitting our Vite dev server sensors"
   62      publisher: "Lupovis"
   63      source_url: "https://www.lupovis.io/blog/vite-sw-rpc-backdoor-claude-codex-antigravity"
   64    - quote: "In-the-wild exploitation targeting environment variables, VulnCheck says, started less than 24 hours after the CVE identifier was issued."
   65      publisher: "SecurityWeek"
   66      source_url: "https://www.securityweek.com/critical-vite-vulnerability-exploited-before-cve-publication/"
   67  verification: multi-source
   68  sourcing_note: "CISA's KEV listing and ENISA's EUVD record state exploitation without naming the actor or the targets; Lupovis reports its own sensor observations, and SecurityWeek relays VulnCheck's and Unit 42's statements. The Vite project's own advisory owns the technical facts."
   69  confidence: medium
   70  references: []
   71  deep_dive: false
   72  deep_dive_category: null
   73  org_triage: null
   74  classification:
   75    reliability: A
   76    credibility: 2
   77  watchlist_hit: false
   78  actions:
   79    - "Update every Vite dev-server install to 6.4.6, 7.3.8, 8.1.7, 8.2.5 or 8.3.7 (vite-plus 1.5.1) and bind any dev server started with --host or server.host back to localhost or behind an authenticated tunnel; on each host that served one beyond localhost, check for new NOPASSWD sudoers entries, unexpected authorized_keys entries and privileged containers mounting /etc, and rotate the AI-tool, cloud, Kubernetes and SSH credentials stored there."
   80  updates:
   81    - at: "2026-12-15T04:34:05Z"
   82      run_id: 2026-12-15T0355Z-intel
   83      type: update
   84      summary: >
   85        Lupovis reports that a second implant has hit its Vite dev-server sensors since 2026-12-12: it
   86        steals Claude Code, Codex and Antigravity logins, adds an SSH key and escalates through sudo or a
   87        privileged Docker container, and it dates first exploitation on its sensors to 15 November to 9
   88        December. SecurityWeek relays VulnCheck's report that exploitation began less than 24 hours after
   89        the CVE identifier was issued and targets AI and infrastructure credentials, Unit 42's report of
   90        file-read attacks on reverse proxies and exposed dev servers, and the attacks' later OS-command and
   91        Rust-compiled loader stage.
   92      fields: [actions, body, evidence, sources, sourcing_note, summary, techniques, verification]
   93  migrated_from: null
   94  ---
   95  
   96  CISA added CVE-2026-140097 to its Known Exploited Vulnerabilities catalogue on 2026-12-11 ([CISA, 2026-12-11](https://www.cisa.gov/news-events/alerts/2026/12/11/cisa-adds-one-known-exploited-vulnerability-catalog)), and ENISA's EUVD record lists it as exploited since 2026-12-11 ([ENISA EUVD, 2026-11-30](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-139792)). Lupovis, which runs dev-server sensors, lists 15 November to 9 December as the period of first exploitation on its sensors ([Lupovis, 2026-12-13](https://www.lupovis.io/blog/vite-sw-rpc-backdoor-claude-codex-antigravity)). The flaw is in the Vite dev server: a network-exposed dev server embeds request-derived module identifiers from the `__vite-browser-external:` and `__vite-optional-peer-dep:` virtual modules into generated JavaScript without escaping ([ENISA EUVD, 2026-11-30](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-139792)). An unauthenticated request can therefore inject an import that adds an outside file to the server.fs module allow list ([ENISA EUVD, 2026-11-30](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-139792)), and Vite's use of `eval` to extract the value in the module code for `new Worker` and `import.meta.glob` gives a path to code execution in the dev-server process ([Vite advisory, 2026-11-10](https://github.com/vitejs/vite/security/advisories/GHSA-p4f5-76q4-ffq7)). The advisory ties the affected setups to the `--host` or `server.host` option ([Vite advisory, 2026-11-10](https://github.com/vitejs/vite/security/advisories/GHSA-p4f5-76q4-ffq7)). The EUVD record scores it CVSS 4.0 9.1 and lists the fix in Vite 6.4.6, 7.3.8, 8.1.7, 8.2.5 and 8.3.7 and in vite-plus 1.5.1 ([ENISA EUVD, 2026-11-30](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-139792)). Mass scanning of Vite dev servers was reported in September 2026: Singapore's CSA relayed F5 Labs' report of a campaign exploiting a different flaw, CVE-2026-39364 ([CSA Singapore, 2026-09-17](https://www.csa.gov.sg/alerts-and-advisories/alerts/al-2026-124/)).
   97  
   98  **Exposure:** Vite 4.0.0 to before 6.4.6, 7.0.0 to before 7.3.8, 8.0.0 to before 8.1.7, 8.2.0 to before 8.2.5 and 8.3.0 to before 8.3.7, and vite-plus before 1.5.1 ([Vite advisory, 2026-11-10](https://github.com/vitejs/vite/security/advisories/GHSA-p4f5-76q4-ffq7)), when the dev server is reachable beyond the local machine through `--host` or `server.host`: developer workstations, CI preview jobs and staging hosts that run a dev server on a routable address. Lupovis says only dev servers reachable from the network are exposed, which means `vite --host`, `server.host` in the config, or a dev container or preview environment that publishes the port ([Lupovis, 2026-12-13](https://www.lupovis.io/blog/vite-sw-rpc-backdoor-claude-codex-antigravity)).
   99  
  100  **Detection:** Web or reverse-proxy logs and dev-server output for requests to the two virtual-module paths whose suffix carries encoded line breaks or an import statement, followed by reads of files outside the project root; an asset inventory of node processes serving a dev server on a non-loopback address. After exposure, treat files readable by the dev-server user, such as environment files, cloud credentials and AI coding-tool login files, as disclosed. On a host that ran an exposed dev server, the post-exploitation artifacts Lupovis describes are new NOPASSWD sudoers entries, unexpected keys in the dev-server user's and root's authorized_keys, privileged containers that mount /etc, and a dev-server Node process that ignores interrupt signals ([Lupovis, 2026-12-13](https://www.lupovis.io/blog/vite-sw-rpc-backdoor-claude-codex-antigravity)); SecurityWeek's account adds dev-server child processes that run OS commands and an unfamiliar Rust-built loader ([SecurityWeek, 2026-12-14](https://www.securityweek.com/critical-vite-vulnerability-exploited-before-cve-publication/)).
  101  
  102  **Defender takeaway:** Update to the fixed release for your branch and stop exposing dev servers beyond localhost; where one was reachable from other hosts since the flaw was published, rotate the secrets stored in the project tree it served and the AI-tool, cloud, Kubernetes and SSH credentials on the host, after checking it for the artifacts above, because Lupovis's second implant steals those logins and adds its own SSH key ([Lupovis, 2026-12-13](https://www.lupovis.io/blog/vite-sw-rpc-backdoor-claude-codex-antigravity)).
  103  
  104  ## Update — 2026-12-15T04:34:05Z
  105  
  106  Lupovis reports that on 2026-12-12 at 15:41 UTC, less than a day after CISA listed the flaw, a new toolkit started hitting its Vite dev-server sensors, and that it installs a different implant from the backdoor Lupovis had tracked on this bug since November ([Lupovis, 2026-12-13](https://www.lupovis.io/blog/vite-sw-rpc-backdoor-claude-codex-antigravity)). The implant patches the Node http and https server emit methods, so any POST to a path ending in a hidden suffix is inflated and run as JavaScript inside the dev server; results return in the same HTTP exchange, so the victim makes no outbound connection, and the process ignores interrupt and terminate signals ([Lupovis, 2026-12-13](https://www.lupovis.io/blog/vite-sw-rpc-backdoor-claude-codex-antigravity)). It goes first for AI coding-tool credentials: the Claude Code login files including the macOS Keychain item, OpenAI Codex tokens, and Google tokens held by Antigravity and Gemini CLI ([Lupovis, 2026-12-13](https://www.lupovis.io/blog/vite-sw-rpc-backdoor-claude-codex-antigravity)). For root it uses passwordless sudo or, where the user can reach the Docker socket, starts a privileged container that mounts /etc and writes a NOPASSWD sudoers file, then adds the operator's key to the user's and root's authorized_keys and returns the victim's private SSH key ([Lupovis, 2026-12-13](https://www.lupovis.io/blog/vite-sw-rpc-backdoor-claude-codex-antigravity)). Lupovis counts three payload versions shipped in under seven hours ([Lupovis, 2026-12-13](https://www.lupovis.io/blog/vite-sw-rpc-backdoor-claude-codex-antigravity)).
  107  
  108  SecurityWeek reports, citing VulnCheck, that exploitation targeting environment variables started less than 24 hours after the CVE identifier was issued, and adds that by 2 December attackers were seen deploying a backdoor that supports remote commands, drops an SSH key and attempts to gain root through Docker ([SecurityWeek, 2026-12-14](https://www.securityweek.com/critical-vite-vulnerability-exploited-before-cve-publication/)). VulnCheck's researcher adds that much of the activity targets credentials for AI and infrastructure access and that the attacks came from over 700 IP addresses ([SecurityWeek, 2026-12-14](https://www.securityweek.com/critical-vite-vulnerability-exploited-before-cve-publication/)). SecurityWeek also relays Palo Alto Networks' Unit 42 observing attacks that target reverse proxies or exposed Vite dev servers to read arbitrary files ([SecurityWeek, 2026-12-14](https://www.securityweek.com/critical-vite-vulnerability-exploited-before-cve-publication/)). SecurityWeek adds that the attacks continued with restriction bypass and OS command execution, followed by reconnaissance and the delivery of a Rust-compiled loader meant to unpack and inject a Havoc Demon implant ([SecurityWeek, 2026-12-14](https://www.securityweek.com/critical-vite-vulnerability-exploited-before-cve-publication/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 4deca8cb30a3f11e30ef24249d8694d56786546f: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -7 +7 @@ summary: >
… front-end build tool's development server to its KEV catalogue on [-2026-12-11,-]{+2026-12-11. Lupovis dates first exploitation on its Vite dev-server sensors to 15 November to 9 December+} and [-ENISA's EUVD lists it as exploited since the same day; neither says who exploits it-]{+reports, from 2026-12-12, a second implant that steals AI coding-tool credentials, plants an SSH key and escalates through sudo+} or [-against what.-]{+Docker.+} A remote unauthenticated request to a network-exposed dev server can …
@@ -9 +9 @@ discovered_at: "2026-12-12T04:22:30Z"
updated_at: [-null-]{+"2026-12-15T04:34:05Z"+}
@@ -18 +18 @@ entities: [product:vite]
techniques: [T1190, T1059.007, [-T1005]-]{+T1005, T1552.001, T1548.003, T1611, T1098.004, T1552.004, T1555.001]+}
@@ -46,0 +47,8 @@ sources:
  {+- url: "https://www.lupovis.io/blog/vite-sw-rpc-backdoor-claude-codex-antigravity"+}
{+    publisher: "Lupovis"+}
{+    date: "2026-12-13"+}
{+    role: corroborating+}
{+  - url: "https://www.securityweek.com/critical-vite-vulnerability-exploited-before-cve-publication/"+}
{+    publisher: "SecurityWeek"+}
{+    date: "2026-12-14"+}
{+    role: corroborating+}
@@ -53,2 +61,8 @@ evidence:
  {+- quote: "a new toolkit started hitting our Vite dev server sensors"+}
{+    publisher: "Lupovis"+}
{+    source_url: "https://www.lupovis.io/blog/vite-sw-rpc-backdoor-claude-codex-antigravity"+}
{+  - quote: "In-the-wild exploitation targeting environment variables, VulnCheck says, started less than 24 hours after the CVE identifier was issued."+}
{+    publisher: "SecurityWeek"+}
{+    source_url: "https://www.securityweek.com/critical-vite-vulnerability-exploited-before-cve-publication/"+}
verification: [-single-source-]{+multi-source+}
sourcing_note: "CISA's KEV listing and ENISA's EUVD record [-are the only statements of exploitation, and neither names-]{+state exploitation without naming+} the [-actor, the targets-]{+actor+} or the [-scale.-]{+targets; Lupovis reports its own sensor observations, and SecurityWeek relays VulnCheck's and Unit 42's statements.+} The Vite project's own advisory owns the technical facts."
@@ -65,2 +79,14 @@ actions:
… --host or server.host back to localhost or behind an authenticated [-tunnel."-]{+tunnel; on each host that served one beyond localhost, check for new NOPASSWD sudoers entries, unexpected authorized_keys entries and privileged containers mounting /etc, and rotate the AI-tool, cloud, Kubernetes and SSH credentials stored there."+}
updates:
  [-[]-]{+- at: "2026-12-15T04:34:05Z"+}
{+    run_id: 2026-12-15T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Lupovis reports that a second implant has hit its Vite dev-server sensors since 2026-12-12: it+}
{+      steals Claude Code, Codex and Antigravity logins, adds an SSH key and escalates through sudo or a+}
{+      privileged Docker container, and it dates first exploitation on its sensors to 15 November to 9+}
{+      December. SecurityWeek relays VulnCheck's report that exploitation began less than 24 hours after+}
{+      the CVE identifier was issued and targets AI and infrastructure credentials, Unit 42's report of+}
{+      file-read attacks on reverse proxies and exposed dev servers, and the attacks' later OS-command and+}
{+      Rust-compiled loader stage.+}
{+    fields: [actions, body, evidence, sources, sourcing_note, summary, techniques, verification]+}
@@ -70 +96,7 @@ migrated_from: null
… Exploited Vulnerabilities catalogue on 2026-12-11 ([CISA, 2026-12-11](https://www.cisa.gov/news-events/alerts/2026/12/11/cisa-adds-one-known-exploited-vulnerability-catalog)), and ENISA's EUVD [-record, updated on 2026-12-11,-]{+record+} lists it as exploited since [-the same day-]{+2026-12-11+} ([ENISA EUVD, 2026-11-30](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-139792)). [-Neither says who exploits it or against what.-]{+Lupovis, which runs dev-server sensors, lists 15 November to 9 December as the period of first exploitation on its sensors ([Lupovis, 2026-12-13](https://www.lupovis.io/blog/vite-sw-rpc-backdoor-claude-codex-antigravity)).+} The flaw is in the Vite dev server: a network-exposed …

{+**Exposure:** Vite 4.0.0 to before 6.4.6, 7.0.0 to before 7.3.8, 8.0.0 to … (93 words, whole in the current state above) … a dev container or preview environment that publishes the port ([Lupovis, 2026-12-13](https://www.lupovis.io/blog/vite-sw-rpc-backdoor-claude-codex-antigravity)).+}

{+**Detection:** Web or reverse-proxy logs and dev-server output for requests to the … (131 words, whole in the current state above) … processes that run OS commands and an unfamiliar Rust-built loader ([SecurityWeek, 2026-12-14](https://www.securityweek.com/critical-vite-vulnerability-exploited-before-cve-publication/)).+}

{+**Defender takeaway:** Update to the fixed release for your branch and stop … (72 words, whole in the current state above) … implant steals those logins and adds its own SSH key ([Lupovis, 2026-12-13](https://www.lupovis.io/blog/vite-sw-rpc-backdoor-claude-codex-antigravity)).+}
@@ -72 +104 @@ CISA added CVE-2026-140097 to its Known Exploited Vulnerabilities catalogue on 2
[-**Exposure:** Vite 4.0.0 to before 6.4.6, 7.0.0 to before 7.3.8, 8.0.0 to before 8.1.7, 8.2.0 to before 8.2.5 and 8.3.0 to before 8.3.7, and vite-plus before 1.5.1 ([Vite advisory, 2026-11-10](https://github.com/vitejs/vite/security/advisories/GHSA-p4f5-76q4-ffq7)), when the dev server is reachable beyond the local machine through `--host` or `server.host`: developer workstations, CI preview jobs and staging hosts that run a dev server on a routable address. The sources do not say which environments the observed exploitation reached.-]{+## Update — 2026-12-15T04:34:05Z+}
@@ -74 +106 @@ CISA added CVE-2026-140097 to its Known Exploited Vulnerabilities catalogue on 2
[-**Detection:** Web or reverse-proxy logs and-]{+Lupovis reports that on 2026-12-12 at 15:41 UTC, less than a day after CISA listed the flaw, a new toolkit started hitting its Vite+} dev-server [-output for requests to-]{+sensors, and that it installs a different implant from+} the [-two virtual-module paths whose suffix carries encoded line breaks or an import statement, followed by reads of files outside-]{+backdoor Lupovis had tracked on this bug since November ([Lupovis, 2026-12-13](https://www.lupovis.io/blog/vite-sw-rpc-backdoor-claude-codex-antigravity)). The implant patches+} the [-project root; an asset inventory of node processes serving a dev-]{+Node http and https+} server [-on-]{+emit methods, so any POST to+} a [-non-loopback address. After exposure, treat-]{+path ending in a hidden suffix is inflated and run as JavaScript … (51 words, whole in the current state above) … 2026-12-13](https://www.lupovis.io/blog/vite-sw-rpc-backdoor-claude-codex-antigravity)). It goes first for AI coding-tool credentials: the Claude Code login+} files [-readable-]{+including the macOS Keychain item, OpenAI Codex tokens, and Google tokens held+} by {+Antigravity and Gemini CLI ([Lupovis, 2026-12-13](https://www.lupovis.io/blog/vite-sw-rpc-backdoor-claude-codex-antigravity)). For root it uses passwordless sudo or, where+} the [-dev-server user, such as environment files-]{+user can reach the Docker socket, starts a privileged container that mounts /etc+} and [-cloud credentials, as disclosed.-]{+writes a NOPASSWD sudoers file, then adds the operator's key to the user's and root's authorized_keys and returns the victim's private SSH key ([Lupovis, 2026-12-13](https://www.lupovis.io/blog/vite-sw-rpc-backdoor-claude-codex-antigravity)). Lupovis counts three payload versions shipped in under seven hours ([Lupovis, 2026-12-13](https://www.lupovis.io/blog/vite-sw-rpc-backdoor-claude-codex-antigravity)).+}
@@ -76 +108 @@ CISA added CVE-2026-140097 to its Known Exploited Vulnerabilities catalogue on 2
[-**Defender takeaway:** Update-]{+SecurityWeek reports, citing VulnCheck, that exploitation targeting environment variables started less than … (42 words, whole in the current state above) … a backdoor that supports remote commands, drops an SSH key and attempts+} to {+gain root through Docker ([SecurityWeek, 2026-12-14](https://www.securityweek.com/critical-vite-vulnerability-exploited-before-cve-publication/)). VulnCheck's researcher adds that much of+} the [-fixed release-]{+activity targets credentials+} for [-your branch-]{+AI+} and [-stop exposing-]{+infrastructure access and that the attacks came from over 700 IP addresses ([SecurityWeek, 2026-12-14](https://www.securityweek.com/critical-vite-vulnerability-exploited-before-cve-publication/)). SecurityWeek also relays Palo Alto Networks' Unit 42 observing attacks that target reverse proxies or exposed Vite+} dev servers [-beyond localhost; where one was reachable from other hosts since the flaw was published, rotate-]{+to read arbitrary files ([SecurityWeek, 2026-12-14](https://www.securityweek.com/critical-vite-vulnerability-exploited-before-cve-publication/)). SecurityWeek adds that+} the [-secrets stored in-]{+attacks continued with restriction bypass and OS command execution, followed by reconnaissance and+} the [-project tree it served.-]{+delivery of a Rust-compiled loader meant to unpack and inject a Havoc Demon implant ([SecurityWeek, 2026-12-14](https://www.securityweek.com/critical-vite-vulnerability-exploited-before-cve-publication/)).+}
