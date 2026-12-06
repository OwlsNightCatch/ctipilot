# Spawn brief: G1 (vulnerabilities & exploitation), quality audit 2026-12-06T1406Z-audit

Read `work/2026-12-06T1406Z-audit/resweep-envelope.md` first (shared audit contract), then your definition's S1 domain mission.

- **Name:** `G1`. **Domain:** vulnerabilities & exploitation (S1 mission). **Slice:** `work/2026-12-06T1406Z-audit/slice.S1.md` (closes with the window's EUVD 9.0+ exploited records and the revision watch, which found 0 changed advisories among 137 cited).
- **Window:** `window_hours: 170` (2026-11-29T14:07Z → 2026-12-06T14:06Z). Today 2026-12-06.

## Audit duties this week

1. **Covered this week (skip unless a development is missing):** CODESYS CVE-2026-127148, HPE Central On-Premises (21 CVEs), PXECUTE CVE-2026-97631, Shibboleth SP / OpenSAML-C, JetBrains TeamCity CVE-2026-136858, Xen Orchestra appliance, vBulletin CVE-2026-137330, Zimbra (Rapid7 PoCs for nine flaws; OnlyOffice CVE-2026-93643), Acronis cPanel/Plesk plugin CVE-2026-87887, Mitel MISA-2026-0015, Adobe AEM Forms CVE-2025-54253, PingIDM CVE-2026-80325/80326, and updates on Veeam, Cisco SD-WAN CVE-2026-76504, Confluence CVE-2026-90436, SAP NetWeaver CVE-2025-42884, Java4Shell, nginx2root, nfs2root, N-able N-central, WP Rocket.
2. **Scheduled and multi-product releases in the window** (Android December bulletin, Chrome, Mozilla, Apple, Cisco, Fortinet, Ivanti, Citrix, SAP, Adobe, Atlassian, any CERT multi-product bundle): enumerate each CVE that is exploited, publicly disclosed, or pre-auth network-reachable at CVSS ≥ 9.0 and give each a disposition against the store (covered by entry id, or why it fails the gate).
3. **Re-judge the week's drops on today's facts** (exploitation or a public exploit since?): Movable Type CVE-2026-125615 (the vendor reported observed attacks; the fire dropped it because no source tied the product to the constituency: is it used by Swiss public bodies, is it on KEV?), ManageEngine Applications Manager CVE-2026-121827 (unauthenticated command execution), Jira Software Data Center CVE-2026-21606 (public PoC since 2026-11-25), Microsoft Visio CVE-2026-112732 (2026-12-02 FAQ revision, zero-click through Exchange attachment indexing), Fortra GoAnywhere CVE-2026-18543, Apache Tomcat CVE-2026-133325, SimpleSAMLphp CVE-2026-142239, Shibboleth IdP 5, Devolutions Server CVE-2026-138114, Exim, SaltStack, OpenSSL 4, Joomla core 5/6, Drupal SA-CONTRIB-2026-340 to -379, RabbitMQ GHSA-cfvg-5q96-8mhm. Test each with one `coverage_lookup.py check` and one read of the vendor page or KEV (`python3 tools/fetch_source.py --run 2026-12-06T1406Z-audit cisa-kev <CVE>`).
4. **Advisory revisions** in the window for advisories the store already covers (fixed versions changed, products added, exploitation newly stated): return each as `update-of`.
5. The audit ran the KEV diff itself (6 in-window additions, all covered: TYPO3 CVE-2026-125160, Rejetto HFS CVE-2026-61500, Acronis CVE-2026-87887, Azure APIM CVE-2026-139934, PingIDM CVE-2026-80325/80326). Read the KEV catalogue only for exploitation status and the `knownRansomwareCampaignUse` flag.

## Addendum (sent after spawn, from the fires' retrospectives)

6. Also re-judge: Veeam KB4948 (24 CVEs, one unauthenticated Critical gated on a pending registration, dropped 2026-12-04), ZKTeco BioTime and OpenEMR (dropped 2026-12-05), the Linux Netfilter conntrack CVE-2026-139281 (dropped 2026-12-04), and the Joomla 58-fix core release's unauthenticated installer path (dropped 2026-12-03). Same test: exploitation or a public exploit since, KEV, one vendor read.
