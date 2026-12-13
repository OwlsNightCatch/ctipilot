# Fires since 2026-12-06T14:06Z that published without a confirmed CLEAN: 3
Loop outcomes: 6 fire(s) with a verifier loop, 0 confirmed CLEAN, 3 early exit(s) with a CLEAN fix-check, 3 ended on NEEDS_FIXES, 0 on an unconfirmed CLEAN, 6.0 iterations per fire.

## 2026-12-07T0356Z-intel (intel): NEEDS_FIXES at iteration 3, residual 1 (early exit, the fix-check's own findings)
- published 2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693
- published 2026-12-07/extendthemes-plugin-vendor-feeds-poisoned-kubio-and-seven
- updated 2026-09-23/gambit-ai-agent-retail-skimmer-campaign-strix-cairn-hermes
- final-iteration findings (fix applied after the last pass, never re-read):
  - 2026-09-23/gambit-ai-agent-retail-skimmer-campaign-strix-cairn-hermes F5: The clause (cited only to https://gambit.security/blog-posts/ai-cyberattacks-autonomous-agents) states as fact that an open-source penetration-testing framework named ARTEX exists in other coverage. The Gambit page carr… | applied: Clause narrowed to "Gambit does not say what that ARTEX is", which the page supports; the uncited framework statement is removed, no new prose.

## 2026-12-11T0355Z-intel (intel): NEEDS_FIXES at iteration 8, residual 1 (early exit, the fix-check's own findings)
- published 2026-12-11/contracon-ransomware-affiliate-server-holds-fortigate-admin
- published 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw
- published 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path
- published 2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart
- updated 2026-08-15/france-dgfip-tax-authority-credential-intrusion
- updated 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack
- updated 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries
- updated 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november
- updated 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline
- updated 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root
- updated 2026-12-02/jetbrains-teamcity-on-premises-cve-2026-136858
- updated 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities
- updated 2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693
- updated 2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw
- updated 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
- updated 2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer
- updated 2026-12-10/nestle-investigates-an-incident-claimed-by-emperador
- final-iteration findings (fix applied after the last pass, never re-read):
  - 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw F3: Tenable (https://www.tenable.com/blog/cve-2026-105519-frequently-asked-questions-about-microsoft-iis-zero-day-vulnerability-patched) says 'Its update table marks the Windows Server 2025 and Windows 11 hotpatch packages… | applied: IIS immediate_action: the no-restart statement is narrowed to the Server 2025 and Windows 11 hotpatch packages, as Tenable's page says (a Server 2022 hotpatch…

## 2026-12-12T0356Z-intel (intel): NEEDS_FIXES at iteration 8, residual 1 (early exit or cap)
- published 2026-12-12/bedag-informatik-the-canton-of-bern-s-it-provider-reports
- published 2026-12-12/cve-2026-137827-apache-httpd-mod-http2-host-name-lookup-race
- published 2026-12-12/cve-2026-140097-vite-dev-server-request-injection-reads
- published 2026-12-12/cve-2026-141170-magnolia-cms-unauthenticated-template
- published 2026-12-12/cve-2026-21606-and-cve-2026-21607-jira-software-data-center
- published 2026-12-12/czech-interior-ministry-shuts-down-its-network-after
- published 2026-12-12/god-mode-at-the-border-authorisation-flaws-in-six-countries
- published 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical
- published 2026-12-12/secret-blizzard-microsoft-reverse-engineers-shadowwraith
- updated 2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap
- updated 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
- updated 2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer
- updated 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed
- updated 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw
- final-iteration findings (fix applied after the last pass, never re-read):
  - runs/2026-12-12/2026-12-12T0356Z-intel F14: Run-record NetScaler note: the CTX697390 bulletin table (https://support.citrix.com/external/article/CTX697390) scores CVE-2026-141110 as CVSS:4.0/AV:A with the pre-condition 'Access to Citrix NetScaler SVM Management I… | applied: Run-record NetScaler rationale now says three of the four critical flaws are scored network-reachable with no privileges when their configuration is present an…
  - 2026-12-12/god-mode-at-the-border-authorisation-flaws-in-six-countries F9: (low confidence) The cited page's Key Points say 'International Passport Backoffice: Full access to 830k passport applications across 54 countries/embassies', but its own section on that same back office says 'Globally… | applied: God Mode entry drops "across 54 countries and embassies" from the 830,000 figure (the page's detail section counts 370k on the 54-embassy dashboard); the claus…
  - runs/2026-12-12/2026-12-12T0356Z-intel F14: (low confidence) The parenthesis now names seven items (ARTEX, IIS2Bleed PoC, Hudson Rock, Huntress, Previdian counts, Citrix, Neuchâtel) against 'six findings'. The entry's 2026-12-12T04:32:43Z section shows IIS2Bleed'… | applied: Run-record NemesIIS list now names Previdian's IIS2Bleed honeypot counts and public PoC as one item, so six items match six findings.
  - 2026-12-12/cve-2026-141170-magnolia-cms-unauthenticated-template F4: (low confidence) None of the five cached pages the entry cites (Magnolia 6.4.11 and 6.4.12 release notes, both known-issues pages, EUVD-2026-153848) names a public-sector Magnolia user, a victim sector or any targeting;… | applied: Magnolia sectors set to technology: no cited page ties the flaw to a sector.
  - 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical F8: (low confidence) NCSC Switzerland's advisory (https://security-hub.ncsc.admin.ch/#/posts/13354, read via ncsc-csh post 13354) states 'Temporary: Citrix lists no workaround. Limiting the management interfaces (NSIP, SNIP… | applied: Declined: Optional interim-measure clause from NCSC-CH 13354: iteration 8 is the cap, no later pass would read new prose, and the entry already cites the advis…
