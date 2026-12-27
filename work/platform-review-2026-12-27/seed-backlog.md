# What the seed did not admit

> **Read this first (commander, 2026-12-27 afternoon).** This list was counted under the marks of the morning (a score of 9.0 and up as an entry). The operator replaced that rule the same day (D22, D23 in `decisions.md`). Under the rules that ship, no flaw of the last 30 days meets the entry rule without an entry in the store, so the backlog is empty. The list stays as the record of what the first design would have raised. Nothing reads it.

Computed on 2026-12-27 from the seeded rows in `state/cves/`, the entries, `state/cve_history.jsonl` and the run records. No state was changed.

**The operator decided on 2026-12-27: no entries for past vulnerabilities.** This list is a record of what the entry rule would have asked for and what stays without an entry. Nobody works it off. A flaw on it returns only through a new fact, for example exploitation that starts later.

- **102 CVEs in 38 findings** meet the entry rule today and stand in no entry's `cves[]`. A finding is one vendor, product family and day, as the stream groups them. The day is that of the first reported exploitation, else that of publication.
- **"Dropped before"** names the last `borderline-drop:` line of a fire. `python3 tools/vuln.py history` knows a drop only when the CVE stands before the dash of that line. Where the CVE stands in the reason alone, as for SharePoint and Exchange on 2026-12-10, the tool answers "no fire dropped it", and this list took the reason from the run record.
- **Mark** is that of `config/well-known-products.yaml`: `entry` (a score of 9.0 or higher or exploitation), `exploited` (exploitation only).
- The rows were seeded without Microsoft's word on customer action, so a Microsoft flaw here can turn out to need none.

| # | Family | Vendor and product | CVEs | Highest score | Exploited, since (who says it) | Published | Dropped before | Mark |
|---|---|---|---|---|---|---|---|---|
| 1 | network-edge | Zyxel: usg | CVE-2022-0342 | 9.8 | yes, 2026-12-16 (cisa, kev) | 2022-03-28 | 2026-12-17 borderline: catalogue additions of old flaws with no report of who exploits them against European public bodies | entry |
| 2 | developer-platforms | Apache Software Foundation: tomcat, http server | CVE-2023-45648, CVE-2024-38474, CVE-2026-136824 | 9.8 | yes, 2026-12-16 (cisa, euvd, kev), 2 of 3 | 2023-10-10 to 2026-12-16 | 2026-12-17 borderline (CVE-2023-45648, CVE-2024-38474): catalogue additions of old flaws with no report of who exploits them against European public bodies | entry |
| 3 | operating-systems | Microsoft: windows 10 | CVE-2026-21510, CVE-2026-21513, CVE-2026-21519, CVE-2026-21525, CVE-2026-21533 | 8.8 | yes, 2026-02-10 (cisa, kev) | 2026-02-10 | no | entry |
| 4 | mail | Microsoft: exchange server | CVE-2020-17144 | 8.4 | yes, 2021-11-03 (cisa, kev) | 2020-12-09 | no | entry |
| 5 | browsers | Google: chrome | CVE-2024-3157 | 8.3 | yes, 2026-12-16 (cisa, euvd, kev) | 2024-04-10 | 2026-12-17 borderline: catalogue additions of old flaws with no report of who exploits them against European public bodies | exploited |
| 6 | developer-platforms | Grafana: grafana | CVE-2025-4123 | 7.6 | yes, 2026-12-16 (cisa, euvd, kev) | 2025-05-22 | 2026-12-17 borderline: catalogue additions of old flaws with no report of who exploits them against European public bodies | entry |
| 7 | operating-systems | Apple: macos | CVE-2022-32793 | 7.5 | yes, 2026-12-16 (cisa, euvd, kev) | 2022-08-24 | 2026-12-17 borderline: catalogue additions of old flaws with no report of who exploits them against European public bodies | exploited |
| 8 | management | Adobe: experience manager | CVE-2025-54249 | 6.5 | yes, 2026-12-16 (cisa, euvd, kev) | 2025-09-09 | 2026-12-17 borderline: catalogue additions of old flaws with no report of who exploits them against European public bodies | entry |
| 9 | developer-platforms | argoproj: argo cd | CVE-2024-37152 | 5.3 | yes, 2026-12-16 (cisa, euvd, kev) | 2024-06-06 | 2026-12-17 borderline: catalogue additions of old flaws with no report of who exploits them against European public bodies | entry |
| 10 | management | SAP_SE: web dispatcher, commerce cloud | CVE-2026-120161, CVE-2026-120171 | 10.0 | no | 2026-12-08 | no | entry |
| 11 | management | Adobe: coldfusion, experience manager | CVE-2026-130526, CVE-2026-136785, CVE-2026-136790, CVE-2026-138008, CVE-2026-141500, CVE-2026-141501 | 10.0 | no | 2026-12-08 | 2026-12-10 borderline (CVE-2026-130526): Adobe not aware of exploits, patched in 2025.15 and 2023.27 | entry |
| 12 | office | Mitel: micollab | CVE-2026-158912, CVE-2026-158921, CVE-2026-158923, CVE-2026-158924 | 10.0 | no | 2026-12-23 | 2026-12-24 borderline, id only in the reason of the line (CVE-2026-158924): identifier assignment only. For the audit: the MiCollab entry still says "CVE pending" although the id is CVE-2026-158924. | entry |
| 13 | management | Adobe: experience manager | CVE-2026-119015, CVE-2026-119016, CVE-2026-121278 | 9.9 | no | 2026-12-22 | no | entry |
| 14 | management | SolarWinds: web help desk | CVE-2026-28333, CVE-2026-28334, CVE-2026-127238 | 9.9 | no | 2026-12-10 | no | entry |
| 15 | mail | Microsoft: exchange server | CVE-2026-118158, CVE-2026-132573, CVE-2026-132575 | 9.8 | no | 2026-12-08 | 2026-12-10 borderline, id only in the reason of the line (CVE-2026-118158, CVE-2026-132575): the two exploited CVEs are covered, Exchange attachment-indexing CVE-2026-118158 and CVE-2026-132575 are Exploitation Less Likely, SharePoint CVE-2026-130196 and CVE-2026-136562 are More Likely with no exploitation | entry |
| 16 | operating-systems | OpenSSL: openssl | CVE-2026-120665 | 9.8 | no | 2026-12-01 | 2026-12-02 borderline: no reason noted | entry |
| 17 | management | Zohocorp: Applications Manager | CVE-2026-121827 | 9.8 | no | 2026-12-04 | 2026-12-05 borderline: unauthenticated command execution at 9.8 on a normally internal monitoring server, fixed 2026-11-03, no exploitation or public exploit | entry |
| 18 | operating-systems | Microsoft: windows 10, windows server | CVE-2026-122851, CVE-2026-125570, CVE-2026-132566, CVE-2026-135353, CVE-2026-144371 | 9.8 | no | 2026-12-08 | no | entry |
| 19 | office | Microsoft: office ltsc, sharepoint | CVE-2026-130095, CVE-2026-130098, CVE-2026-130196, CVE-2026-136562 | 9.8 | no | 2026-12-08 | 2026-12-10 borderline, id only in the reason of the line (CVE-2026-130196, CVE-2026-136562): the two exploited CVEs are covered, Exchange attachment-indexing CVE-2026-118158 and CVE-2026-132575 are Exploitation Less Likely, SharePoint CVE-2026-130196 and CVE-2026-136562 are More Likely with no exploitation | entry |
| 20 | developer-platforms | Apache Software Foundation: struts | CVE-2026-133642, CVE-2026-133644, CVE-2026-133649 | 9.8 | no | 2026-11-30 | no | entry |
| 21 | network-edge | Hewlett Packard Enterprise (HPE): networking management | CVE-2026-133971, CVE-2026-133972, CVE-2026-133973 | 9.8 | no | 2026-11-25 | no | entry |
| 22 | developer-platforms | Microsoft: visual studio 2022 | CVE-2026-135352 | 9.8 | no | 2026-12-08 | no | entry |
| 23 | developer-platforms | Apache Software Foundation: tomcat | CVE-2026-94232, CVE-2026-118580, CVE-2026-135281, CVE-2026-135329, CVE-2026-135902, CVE-2026-136767, CVE-2026-136989, CVE-2026-137115, CVE-2026-138046, CVE-2026-140028 | 9.8 | no | 2026-12-15 | no | entry |
| 24 | databases | MongoDB: ops manager | CVE-2026-155099 | 9.5 | no | 2026-12-22 | no | entry |
| 25 | backup | Veeam: backup and replication, one | CVE-2026-87904, CVE-2026-93025, CVE-2026-93027, CVE-2026-105479, CVE-2026-107668, CVE-2026-107670, CVE-2026-108144, CVE-2026-108145 | 9.5 | no | 2026-12-03 | 2026-12-04 borderline, id only in the reason of the line (CVE-2026-108144): the one unauthenticated Critical (CVE-2026-108144, 9.5) needs a pending Backup Enterprise Manager registration, the other Critical rows need a backup role, no exploitation, and the 13.1.2 upgrade the covered CDP entry already asks | entry |
| 26 | network-edge | WatchGuard: fireware os | CVE-2026-93887, CVE-2026-103596, CVE-2026-129183, CVE-2026-129184, CVE-2026-129189, CVE-2026-133164 | 9.5 | no | 2026-12-08 | 2026-12-10 borderline (CVE-2026-93887): WatchGuard states no exploitation, no proof of concept found, configuration-conditional (IKEv2 with EAP-MSCHAPv2) | entry |
| 27 | developer-platforms | Gitea: gitea | CVE-2026-152179, CVE-2026-154311 | 9.4 | no | 2026-12-18 | no | entry |
| 28 | developer-platforms | argoproj: argo cd | CVE-2026-159562, CVE-2026-159564, CVE-2026-159568, CVE-2026-159580 | 9.4 | no | 2026-12-24 | no | entry |
| 29 | developer-platforms | PHP Group: php | CVE-2026-128988, CVE-2026-150630, CVE-2026-150691, CVE-2026-151070, CVE-2026-151113 | 9.3 | no | 2026-12-17 | no | entry |
| 30 | virtualization | VMware: workstation, esx | CVE-2026-149556, CVE-2026-149557, CVE-2026-149558 | 9.3 | no | 2026-12-17 | no | entry |
| 31 | management | Hewlett Packard Enterprise (HPE): integrated lights out | CVE-2026-155706 | 9.2 | no | 2026-12-18 | no | entry |
| 32 | office | PaperCut: papercut ng mf | CVE-2026-85099 | 9.2 | no | 2026-12-10 | no | entry |
| 33 | databases | SAP_SE: hana | CVE-2026-120172 | 9.1 | no | 2026-12-08 | no | entry |
| 34 | identity | Red Hat: build of keycloak | CVE-2026-121840, CVE-2026-121844 | 9.1 | no | 2026-12-11 | no | entry |
| 35 | remote-access | Progress: sharefile storage zones controller | CVE-2026-133833 | 9.1 | no | 2026-12-14 | no | entry |
| 36 | identity | Fortinet: fortiauthenticator | CVE-2026-149138 | 9.1 | no | 2026-12-09 | no | entry |
| 37 | developer-platforms | Sonatype: nexus repository | CVE-2026-154392 | 9.1 | no | 2026-12-21 | no | entry |
| 38 | network-edge | Arista Networks: eos | CVE-2026-11705 | 9.0 | no | 2026-12-04 | no | entry |

## Counts

- **Exploited:** 9 findings with 14 exploited CVEs, 7 of the findings in products marked `entry` and 2 in products marked `exploited` (Chrome, macOS). None is a flaw of December: the newest of the 14 CVEs was published on 2026-02-10. Seven of the 9 findings come from CISA's additions of 2026-12-16, which the fire of 2026-12-17 dropped as old flaws.
- **9.0 and up in a product marked `entry`:** 89 CVEs in 31 findings. In 29 of them nobody reports exploitation.
- **What it would have cost to make them due:** 38 findings at 8 a fire are 5 fires, the 9 exploited ones 2 fires. The findings of each new day come on top.
