# DR2 deep read, run 2026-12-02T0355Z-intel (started 2026-12-02T04:33:13Z)

All bodies are in `work/2026-12-02T0355Z-intel/bodies/`. Quotes below are contiguous substrings of the named file (checked with a literal-substring script; 0 misses). Where `extract` dropped content, the raw HTML is saved next to it and the file to `grep -F` is named. No page in the five items was unreadable.

Files per item:
- wp-rocket: `wp-rocket.1.raw` (NCSC JSON as returned by `ncsc-csh post 13279`), `wp-rocket.1.txt` (same, decoded: title, created, history, summary, content), `wp-rocket.2.txt` (vendor, extract), `wp-rocket.2.raw.html` (vendor raw; only place the two feature names appear), `wp-rocket.3.txt` (Wordfence, extract served via jina), `wp-rocket.4.txt` (THN).
- java4shell: `java4shell.1.txt` (Atlassian advisory), `java4shell.2.txt` (Atlassian Community post), `java4shell.3.raw.html` + `java4shell.3.txt` (Siemens SSA-272816, `url --direct`, text rendered from the HTML), `java4shell.4.txt` (Palo Alto Networks), `java4shell.5.raw.html` + `java4shell.5.txt` (bonus: Siemens SSA-810379, because the entry also makes claims about it).
- codesys: `codesys.1.raw.html` + `codesys.1.rendered.txt` (VDE-2026-116, raw rendered; `codesys.1.txt` is the extract version, which lacks the CVE rows), `codesys.2.raw.html` + `codesys.2.rendered.txt` (VDE-2026-169; `codesys.2.txt` extract).
- whatsapp: `whatsapp.1.txt` (WhatsApp Help Center, extract; `whatsapp.1.raw.html` is a 1.4 MB SPA payload, contains "older versions of iOS" and "November 2026"), `whatsapp.2.txt` (THN).
- bacs-w48: `bacs-w48.1.txt` (extract), `bacs-w48.1.raw.html`, `bacs-w48.2.txt` (the linked "Aktuelle Zahlen" landing page; no weekly figures).

---

## 1. wp-rocket, CVE-2026-125812

### (a) Versions and products as stated
- WP Rocket (vendor, `wp-rocket.2.txt`): affected "3.15 through 3.24.1" where at least one of two features is on. The extract dropped the feature bullets; `wp-rocket.2.raw.html` carries them: "LazyLoad for CSS background images" and "Self-host Google Fonts". Fixed in 3.24.2, "released on November 19, 2026". Page JSON-LD in the raw HTML: datePublished 2026-11-27T20:46:43+00:00, dateModified 2026-11-27T20:47:08+00:00.
- Wordfence (`wp-rocket.3.txt`): table says Affected Version `* < 3.24.2`, Patched Version `* 3.24.2`; the description sentence says "all versions up to 3.24.2" (which would include 3.24.2 itself; internal inconsistency). No lower bound. Remediation "Update to version 3.24.2, or a newer patched version".
- NCSC.ch (`wp-rocket.1.txt`): "WP Rocket (WordPress plugin)", "For specific versions, please check the references." No versions.
- THN (`wp-rocket.4.txt`): "all versions of the plugin prior to version 3.24.2". No lower bound.
- Vendor workaround steps: update via Plugins > Update now and confirm 3.24.2 or later. For "If your license has expired or you can’t update it yet": open WP Rocket > Page Optimization > Image & Media (before 3.24: the Media tab), turn off both LazyLoad for CSS background images and Self-host Google Fonts, save, confirm both off on every site. Multi-site: a vendor "mitigation helper plugin" (zip on github.com/wp-media/wp-rocket-helpers, folder various/wp-rocket-mitigate-cve-2026-125812) that "disables the two features involved in the documented attack paths"; `wp plugin install ./wp-rocket-mitigate-cve-2026-125812.zip --activate`; on multisite install once and activate per subsite with `wp plugin activate wp-rocket-mitigate-cve-2026-125812 --url=<subsite>`.

### (b) Exploitation statements, verbatim, with dates
- NCSC.ch post 13279: created 2026-12-01T15:11:43.974353Z, history one entry "Published" at the same instant, TLP Clear. Content: "- **Current exploitation status**: Actively Exploited" and summary "Active exploitation has been observed shortly after patches were released." Content ends "*Timestamp of the Information: 01.12.2026, 15:53*" (timezone not stated; if CET it is 14:53Z, i.e. just before the post's created time). NCSC's reference list: Primary = the vendor advisory; Supporting = THN "(includes IoCs and affected IPs)" and Patchstack "(detailed exploitation and detection guidance)". NCSC cites no telemetry of its own and does not name a basis; it is a relay of the references it lists.
- Vendor (page of 2026-11-27): "**Patchstack** has reported active automated exploitation attempts targeting vulnerable sites." The vendor attributes the claim to Patchstack and gives no telemetry of its own.
- Wordfence (page fetched via jina 2026-12-02T04:33Z; page says Publicly Published November 23, 2026, Last Updated December 1, 2026): "Wordfence blocked **23,117 attacks** targeting this vulnerability in the past 24 hours." Caution: S1 recorded the identical number at ~03:59Z, 34 minutes earlier, so the figure is probably a cached page value, not a live counter. THN (2026-12-01) says Wordfence "has blocked 135 attacks targeting this vulnerability in the past 24 hours". Two very different Wordfence figures, neither dated by Wordfence on the page.
- THN (relaying Patchstack): "the first exploitation attempt was recorded on November 25, 2026, at 3:27 p.m. UTC"; "tens of thousands of attempts blocked on November 26, 2026, alone". THN lists ten source IPs (not reproduced here, no IOCs in entries).

### (c) CVSS
- NCSC.ch: "CVSS3.1: 9.8 (CRITICAL)", no vector.
- Wordfence: 9.8, `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`, weakness label "Improper Control of Generation of Code" (no CWE number shown), researcher "Vorelito".
- THN: "rated 9.8 on the CVSS scoring system". Vendor page: no score.
- None of the four names the CNA or shows a CNA-assigned score, so a CNA-versus-discloser split cannot be established from these pages. NCSC's weakness label differs from Wordfence's: "Path traversal leading to unauthenticated RCE via crafted report" (NCSC) vs "Improper Control of Generation of Code" (Wordfence).

### (d) Load-bearing verbatim quotes
1. `wp-rocket.1.txt`: "- **Current exploitation status**: Actively Exploited"
2. `wp-rocket.1.txt`: "- **Prerequisites:** Network access to the vulnerable AJAX endpoint; LazyLoad for CSS background images or Self-host Google Fonts enabled."
3. `wp-rocket.2.txt`: "The CVE-2026-125812 vulnerability affects websites running WP Rocket versions **3.15 through 3.24.1** where at least one of the following features is enabled:"
4. `wp-rocket.2.txt`: "**Patchstack** has reported active automated exploitation attempts targeting vulnerable sites."
5. `wp-rocket.2.txt`: "Turning off both settings mitigates the documented attack paths immediately. Keep them off until you install WP Rocket 3.24.2 or later."
6. `wp-rocket.2.txt`: "An update or settings change can prevent new exploitation through the documented paths. Any files or accounts an attacker already created require separate investigation."
7. `wp-rocket.3.txt`: "Wordfence blocked **23,117 attacks** targeting this vulnerability in the past 24 hours."
8. `wp-rocket.3.txt`: "| Publicly Published | November 23, 2026 |" and "| Affected Version | * < 3.24.2 |"
9. `wp-rocket.4.txt`: "\"The update stops new attacks, but it does not remove files an attacker already planted,\" Patchstack said."

### (e) Behavior / telemetry described
- Mechanism (THN relaying Patchstack): a script the plugin runs in visitors' browsers measures the page and reports to a public AJAX endpoint; URLs in the report are not validated strictly enough; the site downloads attacker-hosted content and saves it as a PHP file that later runs. NCSC: "Crafted report causes the site to download attacker-controlled content and write it as an executable PHP file." The vendor page names neither the endpoint nor `rocket_beacon`; THN's Patchstack quote names `rocket_beacon`.
- Detection concepts (THN relaying Patchstack): "rocket\_beacon" requests from clients that never loaded the page they report on; outbound requests from the web server to unfamiliar hosts, "nip.io" domains, temporary "trycloudflare.com" tunnels or other possibly compromised WordPress sites; unexpected PHP files named "wp-media-\*.php" in wp-content/wp-rocket-config/, wp-content/uploads/, wp-content/ (`wp-rocket.4.txt`: `Unexpected PHP files ("wp-media-\*.php") in the below directories -`).
- Vendor post-compromise advice: ask the host or security team to check for signs of compromise; "files or accounts" already created need separate investigation; refers to Patchstack's detection section.

### (f) Existing entry (entries/2026-11-29/wp-rocket-cve-2026-125812-unauthenticated-php-file-write.md) versus these sources
Superseded or contradicted:
1. `cves[0].affected` says "(no lower bound stated)": the vendor now states 3.15 through 3.24.1. Wordfence and THN still state no lower bound, so the sources disagree (vendor 3.15 vs Wordfence `< 3.24.2`); the entry should carry the vendor's range as the vendor's and note the others.
2. Body: "Patchstack is the only source that states exploitation", `verification: single-source`, and sourcing_note "Exploitation rests on Patchstack's own telemetry with no second observer": Wordfence now states its own blocked-attack counts; NCSC.ch labels "Actively Exploited" (a relay of Patchstack/THN, not an independent observation); the vendor relays Patchstack. Wordfence counts "attacks", not successful compromises; no source gives a compromise count.
3. Body: the changelog "names neither the CVE nor any exploitation": still true of the changelog, but the vendor advisory (2026-11-27) names the CVE and relays Patchstack's exploitation report.
4. Feature name: the entry (title, action, body) uses Patchstack's "Host Fonts Locally"; the vendor's settings label (and NCSC's) is "Self-host Google Fonts", under Page Optimization > Image & Media (Media tab before 3.24). An admin searching the settings UI for "Host Fonts Locally" will not find it.
5. Not in the entry: Wordfence's "Publicly Published November 23, 2026" (two days before Patchstack's first observed attempt of 2026-11-25), Wordfence's researcher credit (Vorelito), the vendor advisory's own date (2026-11-27), the vendor's no-update workaround framing for expired licences, the helper plugin, and the Patchstack-relayed filename pattern `wp-media-*.php` (the entry says only "PHP files nobody deployed").
6. Body: "Patchstack, which is also the CNA for the CVE" (sourcing_note) cannot be confirmed or refuted from these four pages.
Still consistent: fixed 3.24.2 on 2026-11-19; CVSS 9.8; first attempt 2026-11-25 15:27 UTC; "the update does not remove files already planted"; turning both features off as the interim step.
Earlier S1 YAML: broadly accurate. Two points: (i) "Wordfence's 24-hour blocked-attack figure is a live counter and changes by the hour" is not supported; the identical 23,117 was read 34 minutes apart (see (b)); (ii) "exploitation no longer rests on Patchstack alone" holds only through Wordfence's attack counts, since NCSC's label and the vendor line both rest on Patchstack/THN. S1's EPSS 0.073 is not in any of these pages (unchecked).

### (g) What the sources do NOT say
- No source states a count of compromised sites, a named actor, or a public PoC. Wordfence says "attacks", not successful exploitation, and not how many distinct sites or sources.
- The vendor does not say versions before 3.15 are unaffected (it only states the 3.15 to 3.24.1 range), and says turning off the two features mitigates "the documented attack paths", which is not a claim that no other path exists.
- The vendor does not name the AJAX action; NCSC does not state its basis for "Actively Exploited"; NCSC gives no versions.
- WP Rocket "used by more than 5.5 million WordPress sites" is THN relaying WP Rocket's press page (a vanity metric; omit).

---

## 2. java4shell, CVE-2026-114938

### (a) Version tables as stated
**Atlassian advisory** (`java4shell.1.txt`; "Advisory Release Date | Tue, Dec 01 2026 10:00 PST"; the extract's metadata date is 2026-11-26):
- Products: Bamboo, Bitbucket, Confluence, Jira Service Management, Jira Software (all Data Center). Cloud: "This vulnerability has no impact on Atlassian Cloud sites, and no action is required."
- Affected (bundled OpenJDK, standard installation):

| Product | Affected | Fixed |
|---|---|---|
| Bamboo DC | 13.0.1; 12.1.0 to 12.1.13 (LTS); 10.2.0 to 10.2.26 (LTS) | 13.0.2; 12.1.14 (LTS); 10.2.27 (LTS) |
| Bitbucket DC | 10.5.0 to 10.5.2; 10.2.0 to 10.2.9 (LTS); 9.4.0 to 9.4.27 (LTS) | 10.5.3; 10.2.10 (LTS); 9.4.28 (LTS) |
| Confluence DC | 9.2.0 to 9.2.28 (LTS); 10.2.0 to 10.2.20 (LTS); 11.0.0 to 11.0.1 | 11.1.0 (coming December 1); 10.2.22 (LTS); 9.2.30 (LTS) |
| Jira Service Management DC | 11.3.0 to 11.3.13 (LTS); 10.3.0 to 10.3.27 (LTS) | 11.3.14 (LTS); 10.3.28 (LTS) |
| Jira Software DC | 11.3.0 to 11.3.13 (LTS); 10.3.0 to 10.3.27 (LTS) | 11.3.14 (LTS); 10.3.28 (LTS) |

- Gaps in Atlassian's own tables: Confluence 9.2.29 and 10.2.21 appear in neither the affected nor the fixed list; Crowd is not in the advisory's product list (only the Community post covers Crowd); "Jira Core Data Center" appears only as a release-notes link.
- JDK table (custom installs): affected 17.0.21.0.3, 21.0.13.0.3, 25.0.5.0.3, 27.0.1.0.3 (prose also lists 8u511b33-perf); fixed 17.0.21.1+2, 21.0.13.1+2, 25.0.5.1+2, 27.0.1.1+4 (prose: "JDK 1.8.0\_513-perf, 17.0.21.1, 21.0.13.1, 25.0.5.1, 27.0.1.1"). Atlassian "recommends upgrading any version of JDK equal to or older than these affected versions".
- Architecture condition (verbatim): "To be vulnerable, the Data Center instance must be running on the x86 CPU architecture and be running a vulnerable JDK version." AVX-512 VBMI is not mentioned.
- References section: "Binary patches are no longer released." (fixes ship as maintenance releases).

**Atlassian Community** (`java4shell.2.txt`; post dated 2026-11-18, header updates 2026-11-25 and 2026-12-01 by James Ponting): see (e) for the mitigation. Released list in the body: Bamboo 10.2.27, 12.1.14, 13.0.2; Bitbucket 9.4.28, 10.2.10, 10.5.3; Confluence 9.2.30, 10.2.22 ("Please note: Confluence 11.1.0 to follow next week."); "Crowd Docker Images. Please note: Crowd installers do not bundle OpenJDK."; Jira DC 10.3.28, 11.3.14; JSM DC 10.3.28, 11.3.14.

**Siemens SSA-272816** (`java4shell.3.txt`; published 2026-11-18; Last Update 2026-12-01; V1.2; CVSS v3.1 8.1; CWE-122: Heap-based Buffer Overflow). Only three products are in scope:

| Product | Affected | Remediation |
|---|---|---|
| Industrial Edge Management Pro V1 | all versions < V1.15.21 | Update to V1.15.21 or later |
| Industrial Edge Management Pro V2 | all versions < V2.3.3 | Update to V2.3.3 or later |
| Industrial Edge Management Virtual | all versions < V3.0.3 | Update to V3.0.3 or later |

Fix location given as https://iehub.eu1.edge.siemens.cloud/. Known not affected: Industrial Edge Device Kit ("Java not included in their delivery. (Component Not Present)"), Industrial Edge Management Cloud ("Running on different platform (Component Not Present)"). History: V1.0 2026-11-18 publication; V1.1 2026-11-23 "Adjusted Mitigation section"; V1.2 2026-12-01 "Added fix for Industrial Edge Management Pro V1, Industrial Edge Management Pro V2 and Industrial Edge Management Virtual". The summary paragraph still opens "Siemens is currently assessing the impact of Java4Shell (CVE-2026-114938) on Industrial Edge." and then says "Siemens has released new versions for the affected products and recommends to update to the latest versions." Exposure conditions listed: an affected JVM including bundled runtimes; Intel and AMD with x86-64 and AVX-512 VBMI; "Untrusted Base64 reaching Base64.getDecoded() or getUrlDecoded()" (sic); a JIT-compiled decoder. Mitigation: "Block direct internet access to IEM Pro / IEM Virtual" with inbound limited to authorized sources and outbound kept for IEM Pro.

**Siemens SSA-810379** (bonus, `java4shell.5.txt`; V1.1, last update 2026-11-23, unchanged when read 2026-12-02): Desigo CC Advanced Reporting V8 and V9, Siveillance Control, Siveillance Control Pro, all versions: "Currently no fix is available". Mitigation: add `-XX:-UseBASE64Intrinsics` to the client's JVM startup arguments. Desigo CC Advanced Reporting gets a product-specific CVSS 6.6 (`AV:N/AC:H/PR:H/...`) because of loopback isolation.

**Palo Alto Networks** (`java4shell.4.txt`; page metadata date 2026-11-20; the page cannot be dated more finely from its body, S1 took 2026-12-01 22:30Z from the RSS item): on-prem products only; all listed names carry the "Idira" prefix:

| Product | Affected | Unaffected |
|---|---|---|
| Idira - Privilege Threat Analytics 15.2 | < 15.2.3 | >= 15.2.3 |
| Idira - Privilege Threat Analytics 15.0 | All* | None* ("*recommend ... update to version 15.2.3 or later") |
| Idira - Privilege Threat Analytics 14.6 | < 14.6.4 | >= 14.6.4 |
| Idira - Remote Access Connector | < 1.1.1002202 | >= 1.1.1002202 |
| Idira - Remote Access Connector CLI | < 1.1.3701 | >= 1.1.3701 |
| Idira - Secure Access with an HTML5 Gateway (On-Prem) | < 15.0.3.21 and < 15.2.2.17 | >= 15.0.3.21 and >= 15.2.2.17 |

PAN-OS products (NGFW, VM-Series, AIRS, Panorama, WF-500-B, PAN-DB private cloud): "no impact". SaaS: "completed the backend rollout of fixes for all SaaS products". "Required Configuration for Exposure: No special configuration is required".

### (b) Exploitation / PoC / KEV
- Atlassian advisory: no exploitation statement either way; "Atlassian cannot confirm if your instances have been affected by this vulnerability. You should engage your local security team to check all affected instances for evidence of compromise." Community post: "Our investigation did not find evidence of exploitation" refers to Atlassian Cloud only.
- Palo Alto Networks: "Palo Alto Networks is not aware of any malicious exploitation of this issue."
- Siemens: no exploitation statement. No KEV statement on any of the pages.

### (c) CVSS per assessor
- Oracle (relayed by Atlassian and Siemens): CVSS 3.1 8.1 `AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:H/A:H`. Siemens uses the same vector (SSA-272816 and SSA-810379).
- Atlassian: CVSS 4.0 9.2 `CVSS:4.0/AV:N/AC:H/AT:N/PR:N/UI:N/VC:H/VI:H/VA:H/SC:N/SI:N/SA:N` "per our internal assessment". The Community post: "OpenJDK have classified this vulnerability as CVSS 8.1, which is high severity ... classified this as CVSS 9.2".
- Palo Alto Networks: CVSS-BT 9.2 / CVSS-B 9.2 (same 4.0 vector with supplemental metrics), "Severity: CRITICAL, Suggested Urgency: MODERATE", weakness CAPEC-92.

### (d) Load-bearing verbatim quotes
1. `java4shell.1.txt`: "Remove your instance from the internet until you can patch or apply mitigations, if possible. Instances accessible to the public internet, including those with user authentication, should be restricted from external network access until you can take action."
2. `java4shell.1.txt`: "To be vulnerable, the Data Center instance must be running on the x86 CPU architecture and be running a vulnerable JDK version."
3. `java4shell.1.txt`: "| Confluence Data Center | 11.1.0 (coming December 1) 10.2.22 (LTS) 9.2.30 (LTS) | "
4. `java4shell.1.txt`: "This vulnerability has no impact on Atlassian Cloud sites, and no action is required."
5. `java4shell.2.txt`: "We have now released all fixed versions of our products. These are listed in our [Critical Security Advisory]"
6. `java4shell.2.txt`: "`-XX:UseAVX=2 -XX:+IgnoreUnrecognizedVMOptions`"
7. `java4shell.2.txt`: "Atlassian has remediated our Cloud products affected by CVE-2026-114938. Our investigation did not find evidence of exploitation, and no Cloud customer action is required."
8. `java4shell.3.txt`: "Added fix for Industrial Edge Management Pro V1, Industrial Edge Management Pro V2 and Industrial Edge Management Virtual"; "Update to V1.15.21 or later version"; "Update to V2.3.3 or later version"; "Update to V3.0.3 or later version"
9. `java4shell.5.txt`: "Currently no fix is available"
10. `java4shell.4.txt`: "Palo Alto Networks is not aware of any malicious exploitation of this issue." and "*Palo Alto Networks has completed its assessment and remediation for this Java vulnerability."

### (e) Behavior / mitigation steps
- Atlassian interim mitigation, exactly: "To mitigate this issue, please add the following JVM arguments to your environment and restart services." then `-XX:UseAVX=2 -XX:+IgnoreUnrecognizedVMOptions` (applicable "to the latest versions" in "standard installation environments"; "Atlassian recommends removing the applied mitigation once fixed versions of the JDK have been deployed"). Per product: Bamboo agents via `<bamboo-agent-home>/conf/wrapper.conf` (`wrapper.java.additional.x=-XX:+IgnoreUnrecognizedVMOptions`, `x+1=-XX:UseAVX=2`), Docker `JAVA_TOOL_OPTIONS`, Helm `agent.additionalEnvironmentVariables`, Elastic Bamboo image startup scripts (Linux profile.d script and Windows batch), ephemeral-agent pod templates; Bitbucket via `JVM_SUPPORT_RECOMMENDED_ARGS="-XX:+IgnoreUnrecognizedVMOptions -XX:UseAVX=2"` or `bin/_start-webapp.sh`, the Mesh sidecar via `plugin.bitbucket-git.mesh.sidecar.jvm-args[0]/[1]` in `<BITBUCKET_HOME>/shared/bitbucket.properties`, remote Mesh nodes via `bin/_start-mesh.sh`, bundled OpenSearch (Bitbucket 9.x single-node only) via `bin/_start-search.sh` `OPENSEARCH_JAVA_OPTS`; Confluence via `CATALINA_OPTS` in `bin/setenv.sh` including `-Dconversion.sandbox.java.options="-XX:+IgnoreUnrecognizedVMOptions,-XX:UseAVX=2"`, plus `synchrony-args.properties` lines `synchrony.jvm.arg.jdk1` / `jdk2`, Helm values and Docker variants; Crowd and Jira link to Atlassian's startup-property docs.
- Atlassian's flag is `-XX:UseAVX=2` plus `IgnoreUnrecognizedVMOptions` (the latter so non-x86 JVMs still start); the Community thread's commenters (not Atlassian) suggest `-XX:-UseBASE64Intrinsics` and report that the Elastic Bamboo Linux profile.d workaround is not sourced by the agent start-up and that the Atlassian AMI ships an older /opt/jdk-21. These are unverified user comments.
- Siemens (SSA-810379) mitigation for Siveillance and Desigo CC Advanced Reporting is `-XX:-UseBASE64Intrinsics`.

### (f) Statements in entries/2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce.md that these primaries contradict or supersede
1. Frontmatter `summary` sentence "Siemens lists Siveillance Control, Siveillance Control Pro and Industrial Edge Management Pro and Virtual with no fix yet" and `cves[0].fixed` "Siemens has no fix yet for Siveillance Control, Siveillance Control Pro, Industrial Edge Management Pro and Virtual or Desigo CC Advanced Reporting V8 and V9": SSA-272816 V1.2 (2026-12-01) now has fixes for IEM Pro V1 (V1.15.21), V2 (V2.3.3) and IEM Virtual (V3.0.3). Siveillance Control, Siveillance Control Pro and Desigo CC Advanced Reporting V8/V9 still read "Currently no fix is available" (SSA-810379 V1.1, read today). So the "no fix" list shrinks to those four.
2. Body "Update — 2026-11-21": "Siemens has published two advisories ... and lists no fix for either": no longer true for SSA-272816.
3. Body "Update — 2026-11-29", last sentence: "Siemens' version 1.1 of 2026-11-23, which adjusted the mitigation section, gives a single mitigation for Industrial Edge Management Pro and Virtual": the advisory is at V1.2 (2026-12-01); the mitigation is unchanged but a fix is now listed.
4. Frontmatter `summary` / body "Update — 2026-11-29": "Atlassian's update of 2026-11-25 lists fixed Data Center versions ... with a critical security advisory announced for 2026-12-01": the advisory was published 2026-12-01 10:00 PST. It adds the affected ranges per product (table above, including Bamboo 13.0.1 and Confluence 11.0.0 to 11.0.1), JDK-level fixed builds for custom installs (17.0.21.1+2 etc.), the "remove your instance from the internet" instruction, "no impact on Atlassian Cloud sites", and "Atlassian cannot confirm if your instances have been affected". It still lists Confluence 11.1.0 as "(coming December 1)" when read on 2026-12-02, while the Community post header says "We have now released all fixed versions of our products", and the same post's body still says "Confluence 11.1.0 to follow next week". Atlassian's own pages disagree on whether 11.1.0 is out.
5. Entry text (Update 2026-11-22, `actions`) says Atlassian "gives an interim JVM mitigation" without flags; the Atlassian flags are `-XX:UseAVX=2 -XX:+IgnoreUnrecognizedVMOptions` (not `-XX:-UseBASE64Intrinsics`, which the entry's `actions` lists first as the generic option). The entry's `actions` line is Calif-based and generic; for Atlassian Data Center the vendor-documented lever is the UseAVX pair, to be removed after patching.
6. Entry carries no Atlassian Cloud statement. Two Atlassian wordings now exist: advisory "no impact on Atlassian Cloud sites" and Community "has remediated our Cloud products affected by CVE-2026-114938 ... did not find evidence of exploitation".
7. Entry's PAN statement (2026-11-20 update: fixed builds of Privilege Threat Analytics, Remote Access Connector, Secure Access HTML5 Gateway; PAN-OS not affected; no workaround; no known exploitation) still holds. Additions: the products are branded "Idira - ..."; Privilege Threat Analytics 15.0 is "All*" affected with no fixed build on that branch (upgrade to 15.2.3 or later); the page now says assessment and remediation are complete and SaaS fixes are rolled out. The entry's `affected_products` and `entities` do not list these PAN products.
8. The entry's Atlassian fixed releases (10.3.28, 11.3.14, 9.2.30, 10.2.22, 9.4.28, 10.2.10, 10.5.3, 10.2.27, 12.1.14, 13.0.2) match the advisory. Its Crowd Docker mention comes from the Community post and is absent from the advisory.
Not re-read by me (out of the item's primaries): Cisco v1.4/v1.5, HPE, Splunk, Mitel, Elastic, Broadcom. S1's claim "Cisco's advisory is at version 1.5 (2026-11-30)" is unchecked here. Earlier S1 YAML: accurate on the Atlassian, Siemens and PAN tables. One softening: its title says Atlassian "tells operators to take instances off the internet until patched"; the advisory hedges with "if possible" and restates it as restricting external access.

### (g) What the sources do NOT say
- The Atlassian advisory says nothing on AVX-512 VBMI (only "x86 CPU architecture"); the VBMI requirement comes from Oracle/Calif/Siemens/PAN and Community commenters. A reader could assume every x86 Data Center host is vulnerable.
- It states no exploitation status and no KEV/PoC status for Data Center, and does not say whether Confluence 9.2.29 or 10.2.21 are affected.
- It does not list Crowd or a Jira Core row; Atlassian's Cloud wording differs between the two pages.
- Siemens SSA-272816 gives no statement on exploitation, and does not date the IEM Pro/Virtual fix beyond V1.2's 2026-12-01 revision.
- PAN gives no fix dates and no statement of when the page was last revised.

---

## 3. codesys, VDE-2026-116 (and VDE-2026-169 as comparison)

### (a) VDE-2026-116 as stated (`codesys.1.rendered.txt`, from `url --direct` raw HTML)
- Title: "CODESYS Control - multiple vulnerabilities in CmpWebserver". External ID Advisory2026-16_VDE-2026-116. Vendor CODESYS GmbH. Published and last updated 11/30/2026 11:00 (revision 1.0.0 "Initial revision."; page gives no timezone). Credits: CERT@VDE (coordination), "Luca Borzacchiello from Nozomi Networks", "QuietHours.eu".
- Component statement: "The CmpWebServer component in the CODESYS Control Runtime allows users to access browser-based visualizations for monitoring and controlling industrial processes." Precondition: "The CODESYS Control runtime system is only affected if the web server is active, which by default requires a running application with an enabled Web Visualization."
- CVE rows (all three "Published 12/01/2026 09:00", i.e. after the advisory's 11/30 11:00; no timezone on the page):

| CVE | CVSS 3.1 | Vector | CWE | Summary |
|---|---|---|---|---|
| CVE-2026-127071 | 8.1 | CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:H/A:H | Use After Free (CWE-416) | WebSocket handling; crafted WebSocket frames access a released connection object; "may result in remote code execution if the attacker has previously obtained sufficient information about the memory layout of the runtime process on the targeted device" |
| CVE-2026-79626 | 7.5 | CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:H | Use After Free (CWE-416) | WebSocket frame hits an already released connection object; denial of service, potentially crashes the device |
| CVE-2026-127072 | 7.5 | CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N | Integer Underflow (CWE-191) | insufficient length validation in WebVisu HTTP or WebSocket requests; out-of-bounds read; discloses process memory contents |

- Affected products (16), ranges as written (machine-readable `vers:` strings):
  - Windows family, `vers:generic/>=3.5.22.0|<3.5.22.50, vers:generic/>=3.5.0.0|<3.5.22.50`: CODESYS Control RTE (SL); Control RTE (for Beckhoff CX) SL; Control Win (SL); HMI (SL); Runtime Toolkit.
  - Linux/PLC-vendor family, `vers:generic/>=4.21.0.0|<4.24.0.0, vers:generic/>=3.5.0.0|<4.24.0.0`: Control for BeagleBone SL; IOT2000 SL; Linux ARM SL; Linux SL; PFC100 SL; PFC200 SL; PLCnext SL; Raspberry Pi SL; WAGO Touch Panels 600 SL; emPC-A/iMX6 SL; Virtual Control SL.
- Remediation: "Update the following products to version 3.5.22.50." (RTE (SL), RTE (for Beckhoff CX) SL, Win (SL), HMI (SL), Runtime Toolkit). "Update the following products to version 4.24.0.0. The release of this version is planned for December 2026." (the 11 Linux-family products).
- Mitigation, exactly: "For CVE-2026-79626 and CVE-2026-127071:" then "Disable the WebSocket of the endpoint if it is not required, by adding the following setting in the configuration file of the CODESYS Control runtime system (CODESYSControl.cfg) in the section" `[CmpWebServer]` `WebSocketSupportDisabled=1`. No mitigation is given for CVE-2026-127072 (HTTP or WebSocket).

### (b) Exploitation
The advisory states no exploitation, PoC or KEV status. Nothing else was fetched for it.

### (c) CVSS
CVSS 3.1 only, shown per CVE (table above). No CVSS 4.0 on the CERT@VDE page (S1's EUVD CVSS 4.0 9.2 for CVE-2026-127071 and EPSS 0.006 are not on this page; unchecked). The page does not say whether CERT@VDE is the CNA that scored them.

### (d) Load-bearing verbatim quotes (file `codesys.1.rendered.txt` unless noted)
1. "Multiple vulnerabilities in the affected products could allow unauthenticated remote attackers to disclose process memory contents, cause denial-of-service conditions, crash the runtime, or potentially execute arbitrary code by sending specially crafted HTTP or WebSocket requests to the CmpWebServer component."
2. "The CODESYS Control runtime system is only affected if the web server is active, which by default requires a running application with an enabled Web Visualization."
3. "Successful exploitation may result in remote code execution if the attacker has previously obtained sufficient information about the memory layout of the runtime process on the targeted device."
4. "For CVE-2026-79626 and CVE-2026-127071:" and "WebSocketSupportDisabled=1"
5. "Update the following products to version 4.24.0.0. The release of this version is planned for December 2026."
6. "An unauthenticated remote attacker can exploit this flaw to trigger an out-of-bounds read to disclose process memory contents on the affected device."
7. `codesys.2.rendered.txt`: "Note: Within the CODESYS Development System V3, the simulation runtime is affected."

### (e) Behavior / telemetry
Unauthenticated network requests to the runtime's web server: crafted WebSocket frames (UAF; crash or, conditionally, code execution) and crafted WebVisu HTTP/WebSocket requests with bad length values (memory disclosure). The only visible effects the advisory names are a crashing/restarting runtime and process-memory disclosure; nothing on log or network signatures. Telemetry class that follows mechanically: industrial network monitoring of HTTP/WebSocket traffic to controllers' web-visualization port from non-HMI hosts, and runtime crash/restart events.

### (f) Comparison with the existing entry (entries/2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol.md) and VDE-2026-169 (`codesys.2.rendered.txt`)
- The entry cites VDE-2026-169, -170 and -171 and never mentions VDE-2026-116 or its three CVEs (different component CmpWebServer, different service: Web Visualization over HTTP/WebSocket, not the online protocol).
- Fixed versions are equal: 3.5.22.50 and 4.24.0.0 (planned December 2026) in both. Affected ranges are NOT equal:
  - VDE-2026-116 lists 16 products, a strict subset of VDE-2026-169's 26. Only in -169: CODESYS Development System 3 (simulation runtime), Edge Gateway for Linux, Edge Gateway for Windows, Embedded Target Visu Toolkit, Gateway, OPC DA Server SL, PLCHandler, Remote Target Visu, Safety SIL2, TargetVisu for Linux SL.
  - Windows-family lower bound: -116 `>=3.5.0.0` (plus a redundant `>=3.5.22.0` row) versus -169 `>=3.0.0.0`, which is what the entry carries ("3.0.0.0 up to below 3.5.22.50"). Linux-family lower bound `>=3.5.0.0` is the same (-116 adds a redundant `>=4.21.0.0` row).
  - So S1's "The affected set and fixes match VDE-2026-169" is true of the fixes and of the product naming, overstated for the affected set (subset, different Windows lower bound).
- Entry facts re-verified against -169: CVE-2026-127148, 9.8, `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`, CWE-787, components CmpChannelMgr and CmpChannelMgrEmbedded, CVE published 11/30/2026 09:28, mitigation text, fixes and "planned in December 2026". All match. The four other CVEs are CVE-2026-127149 (CmpRedundancy, 7.1), -127147 (CmpSettings DoS, 6.5), -127150 (CmpOpenSSL path traversal: file-existence disclosure plus DoS, 5.5, high-privileged) and -127146 (CmpAppBP, 4.3). The entry's list of the four omits -127150's file-existence disclosure, and omits the Development System 3 simulation-runtime note.
- The entry's mitigation and `actions` (restrict the online-protocol service) do not address VDE-2026-116's HTTP/WebSocket Web Visualization exposure; VDE-2026-116's own lever is `WebSocketSupportDisabled=1`, covering two of its three CVEs only (not the memory-disclosure CVE-2026-127072).
- Earlier S1 YAML otherwise accurate (CVE list, scores, WebSocket switch, credits). Unsupported there: "published on 2026-12-01 09:00 UTC" (the page gives no timezone).

### (g) What the source does NOT say
- It does not say CVE-2026-127072 is the information leak that feeds CVE-2026-127071's memory-layout prerequisite; it only states the prerequisite.
- No exploitation, PoC, KEV or CVSS 4.0; no port or default-exposure statement for the web server; no mitigation for CVE-2026-127072; no timezone for any timestamp.
- The advisory does not say the 5 Windows-family products exclude the web server by default; the precondition is "web server is active".

---

## 4. whatsapp

### (a)-(c) Wording, versions, timeline
WhatsApp Help Center, "How to protect your account from malware" (`whatsapp.1.txt`; iPhone variant; extract metadata date 2026-01-01 is a default, ignore). The only date on the page is the banner "**November 2026**" (no day). WhatsApp names no iOS version, no CVE, no exploit kit, no number of affected accounts, and no named signals of compromise. It refers to "older versions of iOS" and "a vulnerable iOS version" and links Apple's "latest iOS update" page (support.apple.com/en-gb/108905, not fetched).
- Detection and infection path: "Our security teams have detected malware being used to infect vulnerable iPhones running older versions of iOS." "This can happen simply by visiting an infected website, without downloading an app or clicking anything else. Once a phone is compromised, attackers can take over any app on that device."
- Actions: "Logging people out of WhatsApp when we detect signs that their account has been compromised, requiring them to update iOS before signing back in, and starting to show an in-app warning to people using vulnerable iOS versions."
- Timeline: "Over the coming weeks all users running a vulnerable iOS version will be required to update, even if we haven’t detected signs of an attack. New account registrations will also require an updated and secure iOS version." No dates.
- Attribution of fault: "This is not a WhatsApp vulnerability – the malware exploits a vulnerability in older versions of the iPhone operating software, so it creates risk for any app on your device."
- Other advice: update to latest iOS, do not use jailbroken phones, "As a last resort, reset your phone to factory settings."
- No CVSS or severity is applicable.

### (d) Load-bearing quotes
All five quotes above (`whatsapp.1.txt`), plus `whatsapp.2.txt` (THN, 2026-12-01): "Although neither WhatsApp nor Telegram detailed the precise nature of the threat, indications are that they are likely related to iOS exploit kits like" (then Coruna and DarkSword links) and "Specifically, Coruna targets iOS devices running iOS versions from 13.0 through 17.2.1, while DarkSword focuses on iOS versions between 18.4 and 18.7."

### (e) Behavior described
Drive-by compromise through a website visit with no click or download, followed by takeover of "any app on that device" (WhatsApp's wording; it does not say what the malware does). Platform-side response: forced sign-out of accounts showing signs of compromise, update-before-sign-in, in-app warning, then a universal forced update including new registrations.

### What THN adds on its own authority versus WhatsApp (`whatsapp.2.txt`)
- THN: "WhatsApp on Monday" (2026-11-30; THN article 2026-12-01 Tuesday) and attributes an X post to "Kunal Shah, head of WhatsApp"; the WhatsApp page names no person and no day. THN says it contacted WhatsApp for comment and had no reply.
- THN's own inference: the activity is "likely related" to Coruna and DarkSword; the iOS ranges 13.0 through 17.2.1 and 18.4 to 18.7 are THN's description of those kits (from earlier research), not WhatsApp's definition of "vulnerable".
- Telegram: THN relays Telegram CEO Pavel Durov's X post "days" earlier ("iPhone users are being hacked on a massive scale"; "just opening a website can be enough to get you hacked.") and that Telegram is warning users on older iOS. Trust Wallet: "In early November 2026, Trust Wallet noted that Coruna and DarkSword weaponize flaws in iOS" (a capability statement, not a forced-update warning). None of those X posts was fetched.
- Wider context THN adds: iVerify's 2026 Advanced Mobile Threat Report; DeadTag; OPTIMJACK (Optimizely abuse, CVE-2026-132224 CVSS 7.1, also Kissmetrics, StorifyMe, minute-ly; kit "Caishen iOS C2 V2"); a DarkSword fork "GhostWave" to which the kit routes "users on iOS 18.7.3 and later", enabled "as of November 16, 2026" but, per THN relaying Ohey, the GhostWave chain is not "production-ready,"; iVerify: "we haven't seen any successful attempts on devices running iOS past 18.7."; Citizen Lab AdFection / Discover-Tech / Candiru, Confiant, Amnesty quote.

### (f) Existing entry (entries/2026-10-28/deadtag-expired-tag-domains-coruna-darksword-iphone-kits.md) and S1 YAML
- Entry's iOS cutoffs: Coruna "iOS 13 to 17.2.1" and modified P7 DarkSword "iOS 18.4 to 18.7" (Report URI). No fixed iOS version, no CVE (`cves: []`), no Apple advisory, no WhatsApp/Telegram/Trust Wallet, no GhostWave or 18.7.3 boundary; `updates: []`. The OPTIMJACK entry (entries/2026-11-17/optimjack-poisoned-vendor-scripts-skimmer-iphone-router.md) carries Ohey's "DarkSword attacks iPhones running iOS 18.4 to 18.7.2".
- Version ambiguity across sources: THN "18.4 and 18.7"; Ohey via the OPTIMJACK entry "18.4 to 18.7.2"; THN on GhostWave "iOS 18.7.3 and later"; iVerify via THN "past 18.7". Nothing states which iOS build WhatsApp treats as no longer vulnerable.
- S1 YAML issues: (1) source date `2026-11-30` for the WhatsApp page is THN's "Monday"; the page itself says only "November 2026". (2) `update_delta` suggests an MDM compliance check for devices "on iOS 13 to 17.2.1 or 18.4 to 18.7": those are kit ranges from THN/Report URI, not WhatsApp's threshold; iOS 17.3 to 18.3 sits outside both ranges and WhatsApp does not say whether it counts as "vulnerable". (3) `affected_products` lists WhatsApp, while WhatsApp states "This is not a WhatsApp vulnerability" (it is an enforcing platform, not an affected product). (4) THN's heading "Telegram and Trust Wallet Issued Similar Warnings" overstates Trust Wallet's early-November capability note; S1's text relays it correctly as THN's. (5) techniques T1203 is not stated by WhatsApp; only the website-visit path (T1189) is.

### (g) What WhatsApp does NOT say
No iOS version or build, no exploit kit, no CVE, no count of accounts or devices, no signals used to detect compromise, no date for the forced update beyond "Over the coming weeks", no statement on Android, no actor. The Coruna/DarkSword link is THN's inference only.

---

## 5. bacs-w48, BACS Wochenrückblick Woche 48 (`bacs-w48.1.txt`)

Page title "Woche 48: Device-Code-Phishing: Wenn bekannte Absender zur Falle werden" ("Week 48: device-code phishing: when known senders become the trap"). Publication timestamp in the page JSON: 2026-12-01T14:05:34.693Z, updated 2026-12-01T14:33:43.258Z. The review is single-topic: no other exploited product, no CVE, no other warning. It ends with a link "Aktuelle Zahlen" (https://www.bacs.admin.ch/de/aktuelle-zahlen), a landing page for three statistics dashboards (voluntary reports, mandatory reports, reported vulnerabilities); no weekly figures there.

### Statements on device-code phishing (German verbatim, then English)
1. Cases: "Das BACS hat in der vergangenen Woche mehrere Fälle von sogenanntem «Device-Code-Phishing» beobachtet." (In the past week BACS observed several cases of so-called "device-code phishing".) Also: "Eine vom BACS derzeit vermehrt beobachtete Methode ist das sogenannte «Device-Code-Phishing»." (A method BACS is currently observing more often.)
2. Lure of the described case: "Die E-Mail enthielt die Aufforderung, eine PDF-Datei mit wichtigen Informationen über einen Link herunterzuladen." (The email asked to download a PDF with important information via a link.) The surrounding text: an employee of a company received a genuine-looking email from an external business contact; the link led first to an attacker-controlled web page that showed a code to be typed on an official Microsoft page.
3. Code mechanics: "Der angezeigte Code war jedoch zuvor von den Angreifern im Rahmen eines von ihnen gestarteten Geräte-Anmeldeprozesses erzeugt worden." (The displayed code had been generated beforehand by the attackers in a device sign-in process they started.) "Gibt das Opfer diesen Code ein, bestätigt es die Anmeldung und autorisiert damit unbemerkt das Gerät des Angreifers." (If the victim enters the code, they confirm the sign-in and unknowingly authorize the attacker's device.) The attackers obtain an access token and reach mail, calendar and files "ohne das Passwort des Kontos zu kennen".
4. Lifetime: "Dieser Code ist standardmässig 15 Minuten gültig." (This code is valid for 15 minutes by default.)
5. Already signed in: "Besonders gefährlich wird die Methode, wenn das Opfer bereits bei Microsoft angemeldet ist." (The method is especially dangerous if the victim is already signed in to Microsoft; the username/password entry drops out.)
6. Chain phishing: "Im beobachteten Fall wurde die Nachricht an über tausend Kontakte verschickt." (In the observed case the message was sent to more than a thousand contacts.) "Diese als «Chain Phishing» bezeichnete Methode ist besonders effizient." (This method, called chain phishing, is especially efficient.) Lead paragraph: "So können sich solche Angriffe innerhalb kurzer Zeit in Unternehmen und ganzen Partnernetzwerken verbreiten." (Such attacks can spread within a short time through companies and whole partner networks.)
7. Victims' duty: "Für betroffene Personen und Unternehmen ist es deshalb wichtig, nach einer festgestellten Kontoübernahme umgehend alle potenziellen Empfänger zu warnen." (After a takeover, promptly warn all potential recipients.)
8. Admin measures: "Deaktivieren Sie den «Device Code Flow» für Ihre Organisation, wenn Sie die Funktionalität nicht benötigen." (Disable the Device Code Flow for your organisation if you do not need it.) "Wenn Sie den «Device Code Flow» benötigen, schränken Sie die Nutzbarkeit auf bestimmte IP-Adressbereiche oder Regionen ein." (If you need it, restrict its use to specific IP address ranges or regions.) "Überprüfen Sie die Logs regelmässig auf verdächtige Logins." (Review the logs regularly for suspicious logins.)
9. User measures: "Geben Sie Device Codes nur ein, wenn Sie den Anmeldevorgang selbst gestartet haben." (Enter device codes only if you started the sign-in yourself.) "Sensibilisieren Sie Mitarbeitende dafür, dass auch legitime Microsoft-Webseiten für Betrugszwecke missbraucht werden können." (Make staff aware that even legitimate Microsoft sites can be abused for fraud.) "Reagieren Sie bei einer Kontoübernahme rasch, indem Sie aktive Sitzungen beenden, Zugriffstokens widerrufen und Passwörter zurücksetzen." (After a takeover react quickly: end active sessions, revoke access tokens, reset passwords.) Also: verify unusual requests over a second channel such as phone; be careful with emails or chat messages asking to open documents or enter authentication codes.

### Existing entry (entries/2026-11-05/vaud-m365-device-code-phishing-campaign-romandie.md): what BACS adds
- Entry is single-source (Vaud, 2026-11-04) and its sourcing_note says "no NCSC Switzerland post, other canton, Swiss outlet or Microsoft statement corroborates it". BACS now provides a federal authority's first-hand observation of device-code phishing in Switzerland ("mehrere Fälle", "vermehrt beobachtet"). It is technique-level corroboration only: BACS does not mention Vaud, Romandie, workers.dev or the 2026-11-04 campaign, so it is not campaign-level corroboration.
- Adds (not in the entry): the 15-minute default code lifetime; the pre-generated attacker code and token result; the already-signed-in case with no credential prompt; the propagation step (lure re-sent from the taken-over mailbox to over 1,000 contacts, "Chain Phishing"); the PDF-download lure from an external business contact; the admin lever to scope the flow to IP ranges or regions (the entry only has block via Conditional Access); post-compromise steps (end sessions, revoke tokens, reset passwords, warn all recipients); user guidance "only enter a code you started yourself".
- Overlap: Vaud's lure types (invoice, document, verify information) and "never enter a Microsoft login code at a third party's request" versus BACS's PDF lure and "only enter codes you started"; Vaud's "call IT support" versus BACS's token revocation.
- Earlier S2 YAML issues: (1) title says chain phishing "from taken-over mailboxes to 1,000+ contacts": the 1,000+ figure is for one observed case. (2) delta item "(1) ... not only in Romandie" is unsupported: BACS names no canton or region for any case. (3) "a partner or supplier mailbox is the likely source of a trusted-looking lure" is S2's inference from "externen Geschäftskontakts" (external business contact) in the one described case. (4) The Entra sign-in-log plus outbound-mail-volume detection concept is S2's own (labelled so in its extended_notes); BACS says only to review logs for suspicious logins. Everything else in S2's summary and quotes checks against the page.

### What BACS does NOT say
No link to the Vaud campaign or Romandie; no hosting service (workers.dev), kit, actor, number of cases or organisations, sector, or Swiss-public-sector victims ("Unternehmen" generically); no start date; no Microsoft product naming beyond "Microsoft" and "Device Code Flow" (no Entra ID, no Conditional Access policy named, no Authentication-flows condition); no explanation of how attackers meet the 15-minute window; no token or refresh-token lifetime; no IOCs. The page carries no other exploited product or warning.
