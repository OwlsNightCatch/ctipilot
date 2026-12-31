# Threat model review: 2026-12-20 to 2026-12-27, 51 new entries against the landscape rebuilt as of 2026-12-20 (no snapshot that old)

## Hit rate, the last 4 weeks
Carried on the day each week began: 45/66 (68 %) of the critical and high entries and home incidents, 35/64 (55 %) of all other entries.
- by week: 2026-11-29 5/6, 2026-12-06 9/15, 2026-12-13 16/19, 2026-12-20 15/26
- by what: exposure 31, incident 12, sector technique 10, actor 2
- 6 of the rest name no vector, product or actor, so no row could carry them
- missed although they name one (15): 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities, 2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693, 2026-12-07/extendthemes-plugin-vendor-feeds-poisoned-kubio-and-seven, 2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution, 2026-12-10/nestle-investigates-an-incident-claimed-by-emperador, 2026-12-12/god-mode-at-the-border-authorisation-flaws-in-six-countries, 2026-12-15/popup-maker-core-1-17-1-to-1-24-0-notification-feed-served, 2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer, 2026-12-24/cve-2026-137688-qemu-vhost-net-use-after-free-lets-guest, 2026-12-24/starface-phone-systems-takeover-without-login-hotfixes-do, 2026-12-25/eclipse-temurin-adoptium-build-project-compromise-exposed, 2026-12-25/cve-2026-126983-windows-smb-signing-nonce-reuse-with-no, 2026-12-26/cve-2026-103052-rsa-authentication-manager-ct-kip, 2026-12-26/cve-2026-155101-mongodb-ops-manager-unauthenticated-password, 2026-12-26/adminer-unauthenticated-remote-code-execution-through
- the 4 weeks before: 24/36 (67 %), others 55/100 (55 %)

## Records to check
- EVT-2027-wef-davos: written by 2026-12-26T0355Z-intel, no audit has confirmed it

## Off the lists (new entries that name something and nothing of it in the top rows)
- Exposures (access vector at a product class), top 16: 10/26 (38 %), the period before 4/20 (20 %)
- Techniques in our sectors, top 8: 16/29 (55 %), the period before 2/4 (50 %)
- Incidents in the home region, top 5: 2/5 (40 %), the period before 1/7 (14 %)
- Actors, campaigns, malware and tools, top 15: 3/4 (75 %), the period before 4/5 (80 %)
- Techniques, top 20: 18/43 (42 %), the period before 4/15 (27 %)
- Access vectors, top 4: 1/12 (8 %), the period before 3/8 (38 %)
- Technology, top 8: 12/32 (38 %), the period before 4/22 (18 %)
An actor share near three quarters is normal: names do not repeat, exposures do. A share that falls two reviews in a row while KEV and home incidents do not means the model is steering research.

## Headline watch yield
8 fires, 80 names searched, 76 headlines. 76 headlines led to 5 findings item(s) and 2 entry record(s).
- 2026-12-21T0355Z-intel: 10 names, 8 headlines, 0 item(s), 0 entry record(s)
- 2026-12-22T0355Z-intel: 10 names, 9 headlines, 0 item(s), 0 entry record(s). Found first by another route: ARTEX defender guidance lands: Unit 42 behavioral AOF detections and a Proofpoint ET Open 
- 2026-12-23T0355Z-intel: 10 names, 14 headlines, 0 item(s), 0 entry record(s). Found first by another route: Storm-3429: Microsoft publishes the Entra ID attack chain against Ivanti integration apps;
- 2026-12-24T0355Z-intel: 10 names, 13 headlines, 1 item(s) (1 borderline), 0 entry record(s): Australia's cyber minister names ARTEX 'the principal vector' in a wave hitting 50 to 60 o
- 2026-12-25T0355Z-intel: 10 names, 10 headlines, 0 item(s), 0 entry record(s)
- 2026-12-26T0355Z-intel: 10 names, 8 headlines, 1 item(s) (1 borderline), 0 entry record(s): US hospital network Orlando Health takes systems offline and says it is defending against 
- 2026-12-27T0355Z-intel: 10 names, 5 headlines, 2 item(s) (1 borderline), 1 entry record(s): Atos: a Rhysida affiliate turned the OpenCode coding agent into its own intrusion framewor; Singapore police and CSA say recent data breaches used AI agentic offensive frameworks (AR → 2026-12-27/rhysida-affiliate-built-its-intrusion-framework
- 2026-12-27T1406Z-audit: 10 names, 9 headlines, 1 item(s), 1 entry record(s): Omaha and Douglas County confirm ransomware with data theft; INC Ransom claims the attack  → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
An item counts when its `discovery_trace` opens with the watch, so the number is the research agent's own statement. An item the watch and a source found together counts for the source when the trace names the source first. A headline that was drilled and dropped leaves no countable trace.

No access vector stated by 5 home incident(s): 2026-12-20/abacus-research-ag-erp-supplier-to-swiss-municipalities, 2026-12-23/vaudoise-personal-data-taken-through-a-connected-application, 2026-12-25/dbmilch-swiss-milk-database-intrusion-tsm-solutions, 2026-12-25/oberentfelden-utility-customer-data-copied-at-software, 2026-12-27/konfipay-cisbox-payment-platform-intrusion-unauthorised

## Moves since the landscape rebuilt as of 2026-12-20 (no snapshot that old)
- Exposures (access vector at a product class): rose: Telephony: Exploit Public-Facing Application 17→11 · fell: Mail servers and groupware: Exploit Public-Facing Application 13→16, Server operating systems: Exploit Public-Facing Application 15→18
- Techniques in our sectors: rose: Data from Information Repositories (public sector) 8→5 · fell: none
- Incidents in the home region: rose: none · fell: none
- Actors, campaigns, malware and tools: rose: Rhysida 10→4 · fell: none
- Techniques: rose: Valid Accounts: Default Accounts 23→17 · fell: Steal Application Access Token 19→21
- Access vectors: rose: none · fell: none
- Technology: rose: none · fell: none
- in a top list with no new fact in 28 days: ShinyHunters (last 2026-10-07), Nightmare Eclipse (last 2026-11-13), VerdantBamboo (last 2026-11-25), PHP2Shell and Fragnesia rooting of PAN-OS management interfaces (October 2026) (last 2026-11-27), SafePay (last 2026-10-28)

## CISA KEV against the product classes (vendor-product-days, a US-driven check and no target)
84 additions since 2026-10-28: network-edge 12 (rank 1), web-cms 10 (rank 2), web-app-server 7 (rank 5), collaboration-filetransfer 5 (rank 4), endpoint-os-browser 5 (rank 7), telephony 5 (rank 14), backup-storage 4 (rank 18), erp-business-app 4 (rank 8), ai-platform 3 (rank 19), developer-supply-chain 3 (rank 6), mail-gateway 3 (rank 11), virtualization 3 (rank 15), it-operations 2 (rank 21), server-os 2 (rank 10), software-library 2 (rank 25), cloud-saas 1 (rank 13), healthcare-lab 1 (rank 23), identity 1 (rank 3), mail-groupware 1 (rank 17), mobile-device 1 (rank 20), ot-building-automation 1 (rank 9), remote-access-rmm 1 (rank 12), security-management-tool 1 (rank 16)
- outside the top 8 with 3 or more: telephony 5, backup-storage 4, ai-platform 3, mail-gateway 3, virtualization 3
- no class matches: Apple Multiple Products, Barracuda Networks Multiple Products, Openwave Messaging Limited Webtop Media Transcoder, Quantum CatDV, UnrealIRCd UnrealIRCd

## Products without a class (add a term to site/product_classes.yaml, or leave a one-off alone)
- quantum-catdv-server (2026-12-21/quantum-catdv-server-cve-2026-156441-zero-day-exploited)
- nu-html-checker (2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code)
- adminer (2026-12-26/adminer-unauthenticated-remote-code-execution-through)
- rsa-authentication-manager (2026-12-26/cve-2026-103052-rsa-authentication-manager-ct-kip)
- docusnap (2026-12-26/cve-2026-108172-docusnap-server-unauthenticated-command)
- rocket-terminal-emulator-web-edition, rocket-web-deployment-manager (2026-12-26/cve-2026-155261-rocket-terminal-emulator-web-edition)
- drag-and-drop-multiple-file-upload-for-contact-form-7, podlove-podcast-publisher, locateandfilter (2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins)
- zerotier (2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be)
- pexip-infinity (2026-12-27/cve-2026-156884-pexip-infinity-improper-input-validation)
- lemonldap-ng (2026-12-27/cve-2026-156971-lemonldap-ng-missing-saml-signature-check)
- freshworks-freshdesk (2026-12-27/freshworks-intruder-reached-freshdesk-production-databases)
- hcl-domino (2026-12-27/hcl-domino-server-intrusion-a-java-remote-shell-run)
- cisbox-konfipay (2026-12-27/konfipay-cisbox-payment-platform-intrusion-unauthorised)

## Pins
none
