# Quality audit, 2026-12-27

**Run record:** [runs/2026-12-27/2026-12-27T1406Z-audit.md](../../runs/2026-12-27/2026-12-27T1406Z-audit.md) · **Prompt:** v4.165 executed, v4.170 shipped · **Window:** 2026-12-20T14:06Z to 2026-12-27T14:06Z (168 h, the week since the last audit)

- Facts (generated): 3 new entries (vulnerability/notable, outage/notable, threat/notable) · 70 changelog records on 70 existing entries (correction 42, improvement 19, update 9; 12 internal) · 3 registry keys added · cves_seen +20 new, 2 bumped · KEV window 6 addition(s), 0 not covered, window ending 2026-12-27T14:06Z · 0 open backlog rows · probe of 350 sources: failed 7, new 52 (51 items), partial 1, quiet 285 (269 left out of the slices), stale-feed 5 · re-sweep items G1 9 (7 borderline), G2 4 (2 borderline), G3 4 (2 borderline) · truth passes 134 entries (clean 60, factual-error 30, imprecision 44) · fixes after a last verifier pass 123 (failed 3, held 118, new-defect 2).

## 1. Method

Scheduled weekly audit. It ran beside a platform review session that ships to `main` too, so `main` was merged into the branch several times (v4.166 to v4.169, the site redesign and three research fires). This audit's own version became v4.170.

**The run stood still from 2026-12-27 to 2026-12-31.** A usage limit ended all eight verifiers of the second pass at once. The findings are those of 27 December, and what the audit publishes carries the date of 31 December. The fires of 12-28, 12-29 and 12-31 had meanwhile published part of it, which is left out here:

- six records on entries that those fires had brought to the same state or a newer one: Danfoss AK-SM 800A, F5 BIG-IP APM (CVE-2026-145717), Evidian, Webmin, YOOtheme Pro and CleverReach
- two of six new entries: Pexip Infinity and XWiki

- **Fires in the window:** seven, 2026-12-21 to 2026-12-27, each at 03:55Z. The stretch from the last fire to the audit's start (10.2 h) was left to the fire of 12-28.
- **Truth passes:** TA to TH, 134 entries read whole, 4,336 claims. 105 entries come from the window, 29 are July to September entries that no audit had read claim by claim (step 6b). 122 claims could not be read, because their pages did not answer (TA 40, TB 25, TF 23, TC 17, TG 9, TD 8).
- **Fixes no verifier had read (step 6a):** 123 leads, 118 held, 3 failed, 2 had brought a new defect. All five are fixed.
- **Coverage re-sweeps:** G1 (vulnerabilities), G2 (incidents and policy), G3 (research), one spawn each.
- **Budget:** 11 of 20 research spawns, 2,319,010 sub-agent tokens before the closing loop (`budget.tsv`).
- **Closing loop:** three passes, ended by the claim budget on NEEDS_FIXES. The first read 851 claims and found 200 defects, the second 802 and 109, the third (a fix-check) 40 and 7. Together 2,628,227 tokens. Every finding was decided, and the five counted ones of the last pass were closed by narrowing the text. No pass read those five fixes.
- **Changed claims that no verifier read:** 64, after the fixes of the second pass. The main agent checked each fix against its cited page. `2026-07-14/sonicwall-sma1000-ssrf-cve-2026-15409-actively-exploited` (4), `2026-07-28/cve-2026-16812-arista-velocloud-orchestrator-exploited` (1), `2026-08-12/lazarus-operation-dream-job-cve-2026-68820-afd-fudmodule` (2), `2026-08-15/france-dgfip-tax-authority-credential-intrusion` (1), `2026-08-22/cve-2026-19586-tp-link-omada-openvpn-preauth-injection` (1), `2026-08-28/sourcerer-joomla-unauth-rce-patch-bypass-of-patch-bypass` (1), `2026-08-28/johnson-controls-ccure9000-victor-unauth-rce` (4), `2026-08-28/isolated-vm-toctou-type-confusion-sandbox-escape` (1), `2026-08-28/ubiquiti-unifi-bulletin-067-22-cves-three-cvss10` (3), `2026-08-31/ai-infrastructure-litellm-ragflow-kestra-intrusions` (1), `2026-09-01/jfrog-artifactory-cve-2026-82329-default-config-admin-bypass` (1), `2026-09-10/cve-2025-25249-fortinet-fortios-capwap-pivotc2-rat` (4), `2026-09-10/cve-2026-87491-chrome-v8-oob-write-seventh-2026-zero-day` (4), `2026-09-13/gtg-20006-anthropic-russia-ai-orchestrated-espionage` (5), `2026-09-23/cve-2026-94127-f5-big-ip-apm-oauth-heap-overflow-rce` (1), `2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse` (1), `2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo` (1), `2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws` (1), `2026-12-02/xen-orchestra-appliance-unauthenticated-api-updater` (1), `2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve` (1), `2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical` (4), `2026-12-20/servicenow-ai-platform-cve-2026-138442-unauthenticated` (6), `2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills` (2), `2026-12-25/eclipse-temurin-adoptium-build-project-compromise-exposed` (1), `2026-12-29/cve-2026-160819-and-cve-2026-160938-xwiki-guest-code` (5), `2026-12-31/cve-2026-156971-lemonldap-ng-missing-saml-signature-check` (5), `2026-12-31/geneva-university-hospitals-hug-storage-failure-takes` (2).
- **Refused reads:** the environment's safety check refused four groups of fetches, and they were not tried another way: archive copies of two Tages-Anzeiger articles behind a paywall, an archive copy of the ANSSI page on the DGFiP report, archive or mirror copies of the Upwind, SentinelLABS, Forgejo and floss.social pages, and an archive copy of Abacus's incident page, which is behind a login now. `gitlab.ow2.org` answers with a bot check. **Read after the audit, on 2026-12-31, with the operator's permission:** the public part of both Tages-Anzeiger articles, the ANSSI page, and two SentinelLABS articles (TraderTraitor and refrigeration, whole, from the publisher's own feed). Every statement that rests on them holds, and no entry needed a change. The text behind the Tages-Anzeiger paywall was not read, and no entry claims it. Upwind's Java4Shell article and the SentinelLABS article on Pakistani law enforcement stay unread: both sites answer with a bot check, and `web.archive.org` cannot be reached from this environment.
- **An older claim on `main`** (`work/2026-10-21T1147Z-audit`, a partial cleanup wave) was ignored, as in the last reports.

## 2. Verdict

**60 of 134 entries clean, 44 with imprecisions, 30 with a factual error.** The two groups differ widely:

| Group | Entries | Clean | Imprecision | Factual error |
|---|---|---|---|---|
| Entries of the window | 105 | 60 | 38 | 7 |
| July to September entries, read for the first time | 29 | 0 | 6 | 23 |

- **Current entries are sound.** 7 of 105 carried a factual error, and no fabricated quote was found.
- **The July to September store is not.** None of the 29 entries was clean. Typical defects: a vendor's condition left out ("only where a non-default configuration is enabled"), one observed case told as the rule, an ability told as an observed use, and a fix that a later release replaced. 65 high and critical entries of July to September wait. At 30 a week that is three more audits.
- **Five findings that clear the gate had not been published** (section 4). One was lost by a defect in our own reader, two by drops that gave no reason of their own, one under a rule that has changed since, and one because the reason of the drop overlooked a default path that its own source stated. All 6 KEV additions of the week were covered.

## 3. Findings: false or erroneous published intelligence

Each row is one record in the entry's changelog, with the verdict of the truth pass that read the entry whole. Xen Orchestra and XWiki come from the review of a drop (section 4). Five more entries of the truth passes needed a record and have none, because a later fire settled the point first: F5 BIG-IP APM CVE-2026-145717 (factual error), Evidian, Webmin, YOOtheme Pro and CleverReach (imprecision).

| Entry | Verdict | What is right now | Record |
|---|---|---|---|
| 2026-07-03/cve-2026-57517-control-web-panel-pre-auth-sqli-to-rce | factual-error | Exploitation has a condition the first version left out: the attacker must know or correctly guess the username of a valid non-root account on the instance. | `correction` |
| 2026-07-08/beyondtrust-rs-pra-preauth-bypass-cve-2026-40138-cluster | factual-error | A SAML or OIDC link was a guess that no source supports, so do not use it to rule yourself out. | `correction` |
| 2026-07-08/cve-2026-55255-langflow-idor-kev-chained-with-rce | factual-error | The operator ran the two flaws as separate plays against one host and did not chain them. | `correction` |
| 2026-07-09/cve-2026-53359-januscape-kvm-x86-guest-to-host-vm-escape | factual-error | Among guests, only one with nested virtualization exposed can use Januscape. | `correction` |
| 2026-07-09/unc1151-ghostwriter-gmail-realtime-2fa-phishing | factual-error | CERT Polska published its report on 12 June 2026, not on 8 July. | `correction` |
| 2026-07-10/cve-2026-48939-icagenda-joomla-unauth-file-upload-rce-kev | factual-error | iCagenda 4.0.19 and PRO 3.9.18 (22 December 2026) fix CVE-2026-154499: the Autologin plugin accepted a stored password hash as a login. | `update` |
| 2026-07-10/m365-conditional-access-gaps-railway-lshiy-campaigns | factual-error | Look for the gap in your own Conditional Access policies: no source reports that the attackers changed a tenant's MFA settings. | `correction` |
| 2026-07-13/fsb-centre-16-static-tundra-router-hijacking-advisory | factual-error | The advisory names SNMP scanning as the main method and Cisco flaws as an occasional one, and it recommends disabling Smart Install on all devices. | `correction` |
| 2026-07-14/sonicwall-sma1000-ssrf-cve-2026-15409-actively-exploited | factual-error | SonicWall tells customers to re-image an appliance when signs of compromise are present, not in every case. | `correction` |
| 2026-07-23/check-point-smartconsole-auth-bypass-cve-2026-16232 | factual-error | Check Point rates CVE-2026-16232 and CVE-2026-62144 at CVSS 9.3 each, not 9.1 and an unscored "High". | `correction` |
| 2026-07-28/cve-2026-16812-arista-velocloud-orchestrator-exploited | factual-error | Hosted orchestrators are affected too, and Arista patches the Hosted and Dedicated ones itself. | `correction` |
| 2026-08-01/captivecrunch-storm-2945-hospitality-captive-portal-rat | factual-error | Microsoft saw Storm-2945 resume the CaptiveCrunch campaign on 29 September 2026, again through manipulated traffic and captive portals in the hospitality sector, with a Rust variant of CornFlake. | `update` |
| 2026-08-02/sp-page-builder-cve-2026-65766-preauth-sqli-mail-relay | factual-error | SP Page Builder 6.7.1 leaves CVE-2026-65876 open, an SQL injection reported to be exploited, and CVE-2026-67285, a file inclusion that can lead to remote code execution. | `update` |
| 2026-08-03/cve-2026-18577-n-able-n-central-auth-bypass-exploited | factual-error | Build 2026.3.1.7 does not close this flaw for good: N-able requires Hotfix 2, build 2026.3.1.10, and Hotfix 4 closes a later zero-day. | `correction` |
| 2026-08-08/dprk-contagious-interview-blast-radius-flemish-government | factual-error | The Flemish government does not say that a contractor's workstation was compromised, as the first version did. | `correction` |
| 2026-08-10/retelit-qilin-italian-telco-cloud-operator-public-sector | factual-error | The accounts of who was told conflict: Retelit says it informed the affected customers, and numerous customers told IrpiMedia that nothing had reached them. | `correction` |
| 2026-08-12/lazarus-operation-dream-job-cve-2026-68820-afd-fudmodule | factual-error | The August update belongs on every supported Windows client and server: Microsoft lists fixes from Windows 10 and Server 2012 up to Windows 11 26H1 and Server 2025. | `correction` |
| 2026-08-24/synkloader-teams-helpdesk-impersonation-six-module-loader | factual-error | Expel describes what the operators can do with a captured password and the tunnel, not a use it observed. | `correction` |
| 2026-08-28/isolated-vm-toctou-type-confusion-sandbox-escape | factual-error | Code inside the sandbox can reach the flaw, and so can a caller whose array the host code passes as `transferList`, without any guest. | `correction` |
| 2026-08-28/johnson-controls-ccure9000-victor-unauth-rce | factual-error | CISA's advisory lists no vendor fix for the two victor Web flaws, CVE-2026-21653 and CVE-2026-34496, only mitigations. | `correction` |
| 2026-08-28/sourcerer-joomla-unauth-rce-patch-bypass-of-patch-bypass | factual-error | Sourcerer 16.0.0 is no longer enough: two later flaws run PHP that companion extensions insert. | `update` |
| 2026-08-28/ubiquiti-unifi-bulletin-067-22-cves-three-cvss10 | factual-error | The hardware consoles, the Enterprise Audio/Video Bridge and other products have their own fixed versions, which the first version left out. | `correction` |
| 2026-08-31/ai-infrastructure-litellm-ragflow-kestra-intrusions | factual-error | Microsoft calls the first RAGFlow activity possible SSRF-style reconnaissance, which the first version stated as fact. | `correction` |
| 2026-09-10/cve-2026-87491-chrome-v8-oob-write-seventh-2026-zero-day | factual-error | The version 153.0.8010.36 is Chrome's own: for other Chromium browsers, look for CVE-2026-87491 in each vendor's update. | `correction` |
| 2026-09-23/cve-2026-94127-f5-big-ip-apm-oauth-heap-overflow-rce | factual-error | Only a BIG-IP APM system that has an access policy and acts as an OAuth Authorization Server is vulnerable, not every virtual server that pairs an access policy with an OAuth profile. | `correction` |
| 2026-10-09/publica-pk-softech-supplier-malware-intrusion-data-outflow | factual-error | The Bernische Pensionskasse's notice of 15 October itself passes on PK Softech's finding that personal data must be assumed to have left the supplier. | `correction` |
| 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws | factual-error | NGINX Plus 37.2.0.1 and 37.0.7.1 do not fix the mail proxy flaw CVE-2026-113425, whose fix came with 37.3.0.1 and 37.0.8.1. | `correction` |
| 2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol | factual-error | CODESYS released version 4.24.0.0 on 2026-12-17, so the Linux, ARM and PLC-vendor SL runtimes now have a fix for CVE-2026-127148 as well. | `update` |
| 2026-12-17/drupal-core-sa-core-2026-020-cve-2026-154269-json-api-access | factual-error | Drupal 10 has a fix: the advisory ships 10.6.24, and its sentence that "Drupal 11.3.x and below are end-of-life" stands under its Drupal 11 releases. | `correction` |
| 2026-05-17/cve-2026-41225-f5-big-ip-big-iq-icontrol-rest-manager-role-a | imprecision | Restores SecurityWeek's hedge on the exploitation status of the May 2026 batch. | `improvement` (internal) |
| 2026-07-10/citrixbleed-2-dragonforce-iab-kill-chain-stac3725 | imprecision | Huntress ties the lateral-movement tooling to the cases that progressed, and DragonForce to the most progressed one. | `improvement` (internal) |
| 2026-07-10/helix-data-extortion-devicecode-vishing-sharepoint-exfil | imprecision | Not every Helix case has a confirmed phone call, so start a hunt from the device-code sign-in and the new authenticator, not from a reported call by a supposed manager. | `correction` |
| 2026-07-26/rapid7-exposed-webdav-delivery-lab-cve-2025-33053-clickfix | imprecision | The claim that this delivery avoids Mark-of-the-Web warnings is the operator's own, from notes on the exposed server, not a Rapid7 finding. | `correction` |
| 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix | imprecision | CVE-2026-20324 is not reachable without an account: Cisco says the attacker must have valid user credentials on the affected device. | `correction` |
| 2026-08-08/cve-2026-65400-macos-screen-sharing-auth-state-bypass | imprecision | Cites Calif for the statement that the Screen Sharing daemon runs as root. | `improvement` (internal) |
| 2026-08-11/gunra-raas-fortios-mfa-backdoor-linux-prng-recoverable | imprecision | Gunra gets in primarily through known vulnerabilities in internet-facing devices, and the two Fortinet flaws are the ones the FBI observed. | `correction` |
| 2026-08-15/france-dgfip-tax-authority-credential-intrusion | imprecision | The CNIL's formal notice names the missing multi-factor authentication on two remote portals as one of the DGFiP's security failures. | `correction` |
| 2026-08-16/jewelbug-pdf-viewer-extension-native-messaging-webmail-hole | imprecision | The script tag was not the whole compromise: the group first hooked the hosting provider's administrators and stole the credentials that gave it write access to the shared template. | `correction` |
| 2026-08-19/cve-2026-15748-forminator-forms-unauth-file-upload-rce | imprecision | Cites the Wordfence post for its own publication date and the date of the fix. | `improvement` (internal) |
| 2026-08-22/cve-2026-19586-tp-link-omada-openvpn-preauth-injection | imprecision | A proof of concept for CVE-2026-19586 is public, which the first version did not know. | `improvement` |
| 2026-08-24/bacs-halbjahresbericht-2026-1-poland-sabotage-dream-job | imprecision | No source links the help-desk case BACS describes to Expel's SynkLoader case, which was first published as the same delivery chain. | `correction` |
| 2026-08-28/elementor-pro-unauth-file-upload-rce-validator-desync | imprecision | Cites Patchstack for the prerequisite and the fix, and says that current versions carry the second extension check. | `improvement` (internal) |
| 2026-09-01/jfrog-artifactory-cve-2026-82329-default-config-admin-bypass | imprecision | NCSC Switzerland's "Actively Exploited" status and watchTowr's report are one observation, not two: the NCSC post rested on watchTowr's when it was set. | `correction` |
| 2026-09-07/cve-2026-86206-86207-86218-n-able-n-central-third-chain | imprecision | The statement that the exploit chain gives full administrative control over user management belongs to the earlier chain, CVE-2026-86206 and CVE-2026-86207, not to CVE-2026-86218. | `correction` |
| 2026-09-10/cve-2025-25249-fortinet-fortios-capwap-pivotc2-rat | imprecision | SOCRadar counts more than 30,000 targeted addresses and 178 infected devices, not 30,000 exploited ones. | `correction` |
| 2026-09-13/gtg-20006-anthropic-russia-ai-orchestrated-espionage | imprecision | The hotel WiFi lures reached every guest of an affected hotel. | `correction` |
| 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack | imprecision | The two flaws of August 2025 could allow authenticated users to run commands, and CVE-2025-41450 could let an attacker generate a web report with internal data. | `correction` |
| 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse | imprecision | Self-registered Okta accounts are not suspect in themselves where an organisation offers self-registration. | `improvement` |
| 2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo | imprecision | Siemens gives neither a fix nor a workaround for SINEC INS, SITOP Manager, SCALANCE LPE9413 and LPE9433 and the SINEMA Remote Connect Edge Client. | `correction` |
| 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline | imprecision | N-central 2026.4.2 was not available to on-premises customers on 14 December. | `correction` |
| 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce | imprecision | Confluence Data Center 11.1.0 is among Atlassian's released fixed versions. | `improvement` (internal) |
| 2026-11-20/php-8-5-13-release-fpm-request-smuggling-session-flaws | imprecision | PHP 8.6.1, 8.5.14, 8.4.29, 8.3.38 and 8.2.37 of 17 December replace the November builds as the versions to run and fix the critical mod_php flaw CVE-2026-151113. | `update` |
| 2026-11-26/1password-employee-github-account-backend-compromise | imprecision | The copied contact details are names, email addresses and the language setting, not sign-in addresses. | `correction` |
| 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve | imprecision | The current build for the cPanel & WHM plugin is 1.9.3.1040. | `improvement` |
| 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net | imprecision | Servers on .NET Framework 4.6.2 to 4.7.2, such as Windows Server 2016 and 2019, are fixed at 4.7.4152.0. | `update` |
| 2026-12-15/operation-dystopia-akira-takedown-arrest-in-romania | imprecision | The Swiss release states the suspect's nationality, and Europol states the role. | `improvement` (internal) |
| 2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical | imprecision | Trellix does not ask customers to cut the console off from every untrusted network. | `correction` |
| 2026-12-17/cisco-asa-and-ftd-cve-2026-131524-vpn-web-server-heap | imprecision | Cites the Cisco advisory that says the September releases do not include the fixes for the four further flaws. | `improvement` (internal) |
| 2026-12-20/abacus-research-ag-erp-supplier-to-swiss-municipalities | imprecision | Abacus's incident page is behind a password login as of 27 December 2026. | `improvement` |
| 2026-12-20/servicenow-ai-platform-cve-2026-138442-unauthenticated | imprecision | The CCB's affected ranges also end at Zurich Patch 10 Hot Fix 4b, Australia Patch 5 and Brazil Patch 1. | `improvement` |
| 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills | imprecision | JFrog says the campaign seems to be over: it has seen no new malicious skills on skills.sh as of 24 December. | `update` |
| 2026-12-23/cve-2026-142621-grafana-sql-expressions-memory-corruption | imprecision | The exposure line names earlier affected versions instead of any earlier version. | `improvement` (internal) |
| 2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command | imprecision | Drops a quotation from an earlier revision of the JVN page, whose current sentence is already quoted. | `improvement` (internal) |
| 2026-12-25/eclipse-temurin-adoptium-build-project-compromise-exposed | imprecision | Adoptium says its investigation and integrity checks to date have found no evidence of tampering with Eclipse Temurin release binaries, that all affected secrets are rotated and that its download API is back online. | `update` |
| 2026-12-26/cve-2026-160086-and-cve-2026-160087-authentik-authentication | imprecision | An attacker who reaches an unpatched authentik server over the network could take over other users' active sessions. | `correction` |
| 2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be | imprecision | The task to create new networks applies to networks on ZeroTier-hosted controllers. | `correction` |
| 2026-12-27/konfipay-cisbox-payment-platform-intrusion-unauthorised | imprecision | The data named are the names and e-mail addresses of users, not login names. | `improvement` (internal) |
| 2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins | clean | The first detection line names the folders where the operator's files were found, because plugins and themes keep PHP files of their own elsewhere under /wp-content/. | `improvement` (internal) |
| 2026-12-02/xen-orchestra-appliance-unauthenticated-api-updater | drop reviewed | The flaws now have CVE ids: CVE-2026-91974 (updater), CVE-2026-91976 (LDAP sign-in) and CVE-2026-91975 (SSH password). | `improvement` |
| 2026-12-29/cve-2026-160819-and-cve-2026-160938-xwiki-guest-code | drop reviewed | A proof of concept exists for another flaw that lets guests run code in a standard setup, CVE-2026-152679 (CVSS 9.3). | `improvement` |

### Root causes

- **A condition is lost between the source and the entry.** It is the largest class in the old entries (BeyondTrust, Control Web Panel, Januscape, F5 APM, Cisco FMC). Since December the claim table and the restating sheet ask for conditions. Two of the seven window errors are of another kind: the source changed after publication (ENISA's date for CVE-2026-145717, CODESYS).
- **An observation is told as the rule, or an ability as a use** (Helix, SynkLoader, LiteLLM, GTG-20006, Langflow). The verifier's scope and modality classes find these today. No verifier had read these entries when they were written.
- **A fix is replaced later** (iCagenda, SP Page Builder, Sourcerer, PHP, N-able). The revision watch reads a cited page for 14 days. An older entry whose vendor ships a new fix is not watched unless it is `critical` or `high` and active.

### Declined and resolved false alarms

Findings of the truth passes that the main agent read again and did not follow:

- Helix: the lure wording (F18) matches the source. BeyondTrust (`high`), SonicWall SMA (`high`) and Evidian WAM (`high`) keep their priority: exploitation, or an unauthenticated path to the login system, is cited in each.
- Danfoss 2026-10-13: the action keeps CERT-FR's condition. The gate's `citation-cve` warning there was no defect.
- StyleSmuggler `poc-public`, Xerox "newly lists" and the macOS build ranges: low confidence, and the cited pages support the text.
- Wording inside earlier record summaries (Bloctel, Publica, SonicWall, Check Point, FSB): earlier records never change. The entry bodies are right.
- JFrog's workflow wording, NemesIIS "supersedes Previdian's page" and Adobe CVE-2026-71362: optional advice, not applied.

## 4. Findings: missing or incomplete coverage

### Missed by the fires of the window

| Finding | Why the fires missed it | Now |
|---|---|---|
| HCL Domino server intrusion (Unit 42) | **Reader defect.** Unit 42 published it as a GitHub commit, and the commit page reads without its changes. The 12-22 fire logged a gap | New entry |
| LemonLDAP::NG, CVE-2026-156971 | **A drop that overlooked its source.** Dropped on 12-24 for want of a default path. The CPAN Security Group's announcement of 12-23, which the fire had read, describes one | New entry |
| HUG storage failure, Geneva | Dropped on 12-22 under the old outage rule. `kind: outage` exists since v4.165. No miss | New entry |
| XWiki, CVE-2026-152679, guest code execution in a standard setup | **A drop without a reason of its own.** The 12-22 line says "CVE-2026-152679 and three siblings: same reasoning as Xen Orchestra". NCSC Switzerland had published an advisory and listed a proof of concept | Record on the XWiki entry of 12-29 |
| Pexip Infinity, CVE-2026-156884 | **A drop inside a group.** One ledger note of 12-24 covered a whole BSI list | Published by the 12-28 fire |

XWiki shows a limit of the audit as well: G1 was told to test the drop against its reopen condition, and let it stand. The drop's reason was not in question until the main agent read it.

**Next.js on Windows servers (CVE-2026-75604) showed the planner defect of section 5 and is no entry.** Acronis' feed did not list its post of 12-21 until after the 12-22 fire had read it. On 12-23 the post was older than the lookback, so the feed counted as quiet. This audit had written an entry. The 12-31 fire met the attempt in Acronis' second post, of 12-29, and dropped it: a rare way to host Next.js, and no confirmed success. That reason holds, so the entry was withdrawn.

**Xen Orchestra (CVE-2026-91974, -91975, -91976) was covered and dropped as unpublished.** The entry of 2026-12-02 had no CVE ids, because none existed. The 12-22 fire found the ids, saw no match and dropped the flaws. The entry now carries them, with the SSH password flaw it had left out.

### Correctly dropped

Each stands as a `borderline-drop:` line with its reopen condition in the run record: HPE iLO, OpenWrt uhttpd, Hitachi Replication Manager, Axigen, facileManager, Perforce HAS, ConnectWise R1Soft, Apinizer, Yotpo, Mistral Vibe sandboxes, and a ClickFix wave with two loaders.

- **ConnectWise R1Soft, CVE-2026-155756** (9.8) was judged again because its reason was "no exploitation". The drop holds: the attack needs access to the agent's port 1167, ConnectWise describes "specific circumstances", and it updates its hosted product itself.
- **Apinizer, CVE-2026-160189 to -160191:** the drop holds. Only the CVE records exist, without a mechanism or a vendor note.

### Not swept

From the last fire (2026-12-27T03:55Z) to the audit's start, two items surfaced in passing: Adminer's Docker tags (updated 11:48Z) and Orlando Health's notice on ARTEX (no step for a defender). The stretch lies in the window of the 12-28 fire.

One update candidate is left for the fires: STARFACE (persistence details of 25 and 26 December).

## 5. Findings: systemic and operational

1. **Posts that a feed lists late were invisible** (item 10). The planner compared an item's date with the lookback only. It now also compares it with the newest item the last read had, and marks such a post in the slice. This was the week's most serious defect, because a lost post left no trace.
2. **Drops.** Three of the five misses were drops that no check could judge: a group on one phrase, a reason borrowed from another line, flaws without ids. The gate and `check_run.py --drops` now ask about each. Replayed over November and December the two new questions name 6 lines, 3 of them justly.
3. **Triage lines** (item 7). The rule of 2026-12-25 did not work: 36% of the new entries of November carried the line, 12% of those of 12-01 to 12-19, and none of the 12 of 12-26 and 12-27. The rule is now a question that the gate asks.
4. **Verifier loops** (item 16): 8 fires, none with a confirmed CLEAN, 6 ended on a CLEAN fix-check, 2 on NEEDS_FIXES, 4.5 passes a fire. First-pass findings of the last four fires: 84, 61, 62, 28. The restating sheet's trial ended with the fire of 12-31, its fifth: 6.2% defects in the fields it shows against 11.0% in other claims. Before the sheet it was 13.5% against 8.5%. It stays.
5. **Latency:** a median of 13.3 h from the first publication of the CVE record to the entry, over the 7 of 19 new critical and high entries that have such a time. Measured from the event date in whole days it is 28.6 h over all 19. 5 of 19 important findings were dropped before they were published (Samba, ServiceNow, Mirth, MongoDB, PaperCut), all before the drop check of v4.163.
6. **Revision watch** (item 15): 10 changed pages, 12 unreadable. Evidian and Ivanti showed as changed on every read because of page tokens: fixed. Grafana's advisory was never compared, because its server sometimes sends Brotli unasked and the watch read noise: fixed. The 12-24 fire was handed ENISA's changed date for CVE-2026-145717 and did not record it.
7. **Webmin's fix release** of 25 December reached the store with the 12-31 fire. `webmin.com/security` is not a page the watch compares.
8. **What fires changed themselves** (item 20): two commits, both kept: `1329d084a` (reads Microsoft's ADV pages, a test added) and `b896c4219` (a memory note). 2 of the 22 commits made outside a fire carry no session trailer (v4.164, v4.165).
9. **Threat model** (item 17): the landscape already carried 45 of 66 critical and high entries and home incidents of the last four weeks, and 35 of 64 other entries. In the four weeks before it was 24 of 36 and 55 of 100. EVT-2027-wef-davos is confirmed until 2027-01-29 (the Forum's page gives 18 to 22 January 2027).
10. **Vulnerability stream** (item 19): a replay of 30 days gives 28.7 leads a day against a limit of 30 a fire, and 13 days exceed it. 805 of about 860 leads come from one rule. The first three fires on it agree: 12, 31 and 30 leads, 68 of 73 from that rule. Nine of their new entries carry a CVE of a lead, eight of them one from that rule (section 9).
11. **Error rate:** 30 of 134 entries (22.4%) had a factual error, against 33 of 435 (7.6%) in the eight audits before. The rise comes from the 29 old entries. In the window it is 6.7%.
12. **Settled claims:** a sample of 73 was read again, 3 had a defect (4.1%).
13. **None found:** duplicate entries, ambiguous registry labels, entries that say "exploited" without the KEV tag, a KEV listing CISA took back, open reader issues, clock skew.

**The numbers that drive no decision** (one verdict each):

| Number | Verdict |
|---|---|
| `bridge_uses[]` | Removed from what a fire writes |
| `entries_dropped_by_verification` | Written only when it is not 0 (3 of 71 records since November) |
| Run duration, `items_returned`, `sources_used`, `gate_runs`, `tool_uses` | Kept. The tools write them, and the cost and hang review reads them |
| `/ops/`: clean rate, sub-agent stalls, total fetch failures, the fetch-method heatmap | The site redesign of 12-27 removed the heatmap and the clean rate. The other two are one sentence now (section 9) |

**Cost per fire** (estimate): $16.83 to $60.75, median $36.70. The last audit cost $202.29.

## 6. Priority calibration

Not due: the monthly review ran on 2026-12-06. Item 12 of Phase 3 re-graded the window's 2 critical and 18 high entries. All hold. Two entries were raised to `high`: authentik by a correction of this audit, YOOtheme Pro by the 12-31 fire. `high` alone was 34% of the week's entries (16 of 47) before these two raises and is 38% now. With the two critical ones it is 43% (20 of 47). That is above the alarm line of a quarter, because of exploited flaws: no entry was graded up for its score alone.

## 7. Fixes shipped in this commit

**Entries:** 3 new, 70 with a record (section 3). **Registry:** 3 product keys. **Threat model:** one event confirmed, one snapshot.

**Prompts v4.170** (`prompts/CHANGELOG.md` has every replaced text): the Triage line as a question, one drop line for each flaw, a KEV listing that CISA takes back, the translation marker only on quotations, two typed keys less.

**Tools, each with a test:**

- `plan_sweep.py`: hands over posts that a feed lists late.
- `fetch_source.py extract`: renders an empty script page in the container's own browser before the paid reader, and reads a GitHub commit page as its patch and a text file's page as the file.
- `check_run.py`: questions group drops, borrowed reasons and unnamed flaws. Asks for the Triage line. Warns on a translation marker without a quotation. Reads dates without a year.
- `findings_digest.py`: names the entry that already cites the page of a "new" finding.
- `kev_window_diff.py`: lists covered flaws that left the KEV catalogue.
- `claim_ledger.py --sheet`: ends with the recent entries on the same product.
- `fetch_source.py`: decodes a Brotli body that a server sends unasked.
- `revision_watch.py`: ignores page tokens and issue timestamps.

**Warning sweep:** Phase 0 started at 0 warnings, 0 failures and 30 acknowledged. This audit added and removed no acknowledgment. The cleanup of v4.169 took 14 out. The push accepted two warnings. One is the run's duration, which is the pause of section 1. The other could have been fixed and was overlooked: the immediate action of `2026-08-03/cve-2026-18577-n-able-n-central-auth-bypass-exploited` has three sentences where two are allowed. A published record cannot be changed, so the next fire that touches the entry joins the first two.

**Pruned:** 289 folders of `work/` from before 16 December left the repository (577 MB, decision 0077). Git history keeps them, and `state/` keeps what later fires need of them.

## 8. Run retrospectives

11 suggestions of the 12-26 and 12-27 fires were open. All are decided (`retros/dispositions/2026-12-27T1406Z-audit.yaml`):

| Suggestion | Decision | Evidence |
|---|---|---|
| 12-26 R1, 12-27 R1, R3, R4, R6 | adopted, v4.170 | Script pages, KEV removals (two), related entries on the sheet, translation markers |
| 12-26 R2, R3 | adopted earlier, v4.161 | Backlog ids are checked, a release's whole advisory list is read first |
| 12-26 R4 | rejected | Since v4.166 every new or changed CVE has a row with its date |
| 12-26 R5 | rejected | G3 read the publisher: one relevant post, already carried by a swept source |
| 12-27 R2 | deferred | One page states its date as an epoch value only. Reopen when a second one does |
| 12-27 R5 | rejected | Reading titles costs little, and the coverage judgment rests on them |

Five older deferrals stay open, none is due.

## 9. Recommendations (operator decisions, items 1 and 3 decided on 2026-12-31)

1. **Decide on the rule `severe-over-the-network-without-a-login`** (new). It makes 805 of about 860 leads in the 30-day replay and 68 of 73 in the first three fires. On 13 of 30 days the leads exceed what one fire takes. Options: a well-known product as a second condition, a higher score, or a higher limit. It also found entries: Pexip Infinity, SOGo, Systancia, Hitachi Content Platform and XWiki came with a lead of this rule. **Decided: "Tighten it".** The bar is 9.3 without a user's click now, and the rule has a new name: 24.5 leads a day instead of 32.2 (record [0082](../adr/0082-a-lead-by-score-starts-at-full-control-without-a-login-or-a.md)).
2. **Remove two numbers from `/ops/`** (new): how many helpers did not come back, and how many pages could not be read in total. No decision has rested on them.
3. **Allow or read the refused pages** (new): the two Tages-Anzeiger articles, the ANSSI page on the DGFiP report, Upwind and SentinelLABS (section 1). **Decided: allowed, and read** where the sites let us. Three claims of the Java4Shell entry that rest on Upwind still count on what earlier fires read.
4. **Model generation** (item 9): keep Sonnet 5.6 for the fires and all sub-agents. Five fires on it published more (39 new, 34 updated) and drew more first-pass findings than Sonnet 5.5's. The windows differ too much to call that a regression.

Settled since the last report: non-adversarial items (operator, v4.165) and the July to September store (step 6b takes about 30 entries an audit).

## 10. Watch items

**Closed**

- *Verifier loops:* the second week with 6 of 8 loops ending on a CLEAN fix-check.
- *Over-length entries:* published entries are not shortened (decision 0066).
- *The sheet's trial:* five fires, 6.2% against 11.0%, so the sheet stays.
- *Fixes no verifier read:* all 123 leads re-read, 5 repaired.
- *Closing-loop carry-forward:* the Lazarus headline now says "successful targeting", Rapid7's two techniques are mapped, and the phrase on the third N-able chain is gone. Operation Dystopia's count stays 13: Europol's own list names 13 countries, its prose and Eurojust 12.

**Carried**

- *Pages that re-render on consecutive reads* (Danfoss before): this week TYPO3-CORE-SA-2026-040 (12-21, 12-22) and Grafana (cause fixed). Resolution: two weeks without a repeat.
- *Publisher revisions:* one listed revision went unrecorded this week (CVE-2026-145717). Resolution: a week with none.
- *`ico-uk`:* HTTP 403 to every reader. Resolution: a reader that returns the listing.
- *`ag-ch-medienmitteilungen`:* unreadable. Resolution: a read on the re-probe from 2027-01-05.
- *Okta's feed gap:* the late-item fix may cover it. Resolution: a month without a missed post.
- *Priority questions for the calibration of January:* Trellix HX, Barracuda ESG, Keycloak.

**New**

- *Late feed items:* Resolution: two weeks in which the re-sweeps find no post that a read feed had listed.
- *Triage lines:* 0 of 12 before v4.170. Resolution: over the next ten new entries with a Detection line, each has the line or a clear reason not to.
- *The old store:* 65 high and critical entries of July to September without a claim-by-claim read. Resolution: `legacy_review.py --unaudited` is empty.
- *Labelled lines on old entries* (one-time task): due after five fires from 12-26.
- *A header that breaks on `/threat-model/`:* `site/browser_check.js` reports that the word "Confidence" breaks at 720 and 1040 pixels. It fails the same way on `main` without this audit, so it is left to the platform review. Resolution: `site/test_build.py` passes with a browser.

**Defects in older text, for the next truth pass** (the verifiers found them outside this audit's changes, and they stand unfixed on purpose)

- `2026-07-10/helix-data-extortion-devicecode-vishing-sharepoint-exfil`: ReliaQuest's update of 10 July is missing (a second account posts the extortion message, so hunt across all accounts), and one sentence says "earlier today".
- `2026-07-08/beyondtrust-rs-pra-preauth-bypass-cve-2026-40138-cluster`: one origin, so `single-source`. `high` without exploitation and only in a non-default configuration. The sources disagree whether CVE-2026-40139 affects PRA. The cloud was patched "as of" 21 April, not on that day.
- `2026-08-28/johnson-controls-ccure9000-victor-unauth-rce`: the headline says "can" where CISA says "could", and "unexpected" connections have no baseline.
- `2026-08-31/ai-infrastructure-litellm-ragflow-kestra-intrusions`: two times "only" where Microsoft does not say so.
- `2026-08-15/france-dgfip-tax-authority-credential-intrusion`: "unions" where the page quotes one, and wording about the entry itself in two older sections.
- `2026-07-09/cve-2026-53359-januscape-kvm-x86-guest-to-host-vm-escape`: the researcher's "to the best of public knowledge" is missing, and one action repeats the Triage line.
- `2026-07-10/m365-conditional-access-gaps-railway-lshiy-campaigns`: the third action repeats the Triage line.
- `2026-07-09/unc1151-ghostwriter-gmail-realtime-2fa-phishing`: linked to a campaign record on Ukraine, while the entry is about Polish users.
- `2026-08-24/synkloader-teams-helpdesk-impersonation-six-module-loader`: T1059.006 is not mapped.
- `2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills`: two independent sources, but credibility 2.
- `2026-08-28/elementor-pro-unauth-file-upload-rce-validator-desync`: a quoted form name that no page carries.
- `2026-07-03/cve-2026-57517-control-web-panel-pre-auth-sqli-to-rce` ("today") and `2026-08-03/cve-2026-18577-n-able-n-central-auth-bypass-exploited` (wording about the workflow).
