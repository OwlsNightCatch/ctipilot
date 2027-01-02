---
schema: 1
kind: vulnerability
title: "PaperCut NG and MF: chained vulnerabilities used in targeted attacks on internet-facing servers"
headline: "PaperCut NG/MF: CISA lists four flaws as exploited; run 26.0.8 or 25.0.15 and check for compromise"
summary: >
  Since 30 December 2026 CISA lists four PaperCut NG and MF flaws as exploited. Fixes are 26.0.8 and 25.0.15,
  version 24 gets none, and upgrading does not remove an attacker.
discovered_at: "2026-12-25T04:22:00Z"
updated_at: "2026-12-31T04:33:35Z"
event_date: "2026-12-24"
run_id: 2026-12-25T0355Z-intel
priority: critical
immediate_action:
  title: "Upgrade PaperCut NG and MF to 26.0.8 or 25.0.15 and check for compromise"
  action: >
    PaperCut reports targeted attacks on internet-facing NG and MF servers: keep internet access blocked until upgraded and
    checked. Send a suspected server to incident response before changing it; otherwise install 26.0.8 or 25.0.15 (26.0.8
    on macOS and Linux) and check every server.
tags: [vulnerabilities, zero-day, actively-exploited, patch-available, ai-abuse]
regions: [global]
sectors: [public-sector, education]
entities: ["product:papercut-ng", "product:papercut-mf"]
techniques: [T1190, T1136.001, T1059.007, T1496]
affected_products: ["PaperCut NG", "PaperCut MF"]
cves:
  - id: CVE-2026-94182
    cvss: "9.3"
    cvss_version: "4.0"
    type: auth-bypass
    vector: zero-click
    auth: pre-auth
    status: [exploited, cisa-kev, patch-available]
    affected: "earlier than 26.0.7 (25.0.14 on the 25.x branch), with auth.release-station.allowed-addresses at its default; 24.x and earlier"
    fixed: "26.0.7; 25.0.14, plus the 10 December Release Station settings; no 24.x fix"
  - id: CVE-2026-160619
    cvss: "9.2"
    cvss_version: "4.0"
    type: deserialization
    vector: zero-click
    auth: pre-auth
    status: [exploited, cisa-kev, patch-available]
    affected: "PaperCut MF 26.x up to 26.0.7, 25.x up to 25.0.14, 24.x and earlier; needs the ability to write a crafted file to a sensitive location"
    fixed: "26.0.8; 25.0.15; no fix for 24.x or earlier"
  - id: CVE-2026-160620
    cvss: "9.2"
    cvss_version: "4.0"
    type: priv-esc
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "26.x up to 26.0.7, 25.x up to 25.0.14, 24.x and earlier"
    fixed: "26.0.8; 25.0.15; no fix for 24.x or earlier"
  - id: CVE-2026-160621
    cvss: "7.5"
    cvss_version: "4.0"
    type: rce
    vector: zero-click
    auth: admin-required
    status: [patch-available]
    affected: "PaperCut MF installations upgraded from before 22.1.1 that kept the legacy setting"
    fixed: "26.0.8; 25.0.15; no fix for 24.x or earlier"
  - id: CVE-2026-160616
    cvss: "7.1"
    cvss_version: "4.0"
    type: auth-bypass
    vector: zero-click
    auth: post-auth
    status: [exploited, cisa-kev, patch-available]
    affected: "26.x up to 26.0.7, 25.x up to 25.0.14, 24.x and earlier"
    fixed: "26.0.8; 25.0.15; no fix for 24.x or earlier"
  - id: CVE-2026-160617
    cvss: "7.1"
    cvss_version: "4.0"
    type: info-disclosure
    vector: zero-click
    auth: post-auth
    status: [patch-available]
    affected: "PaperCut MF 26.x up to 26.0.7, 25.x up to 25.0.14, 24.x and earlier"
    fixed: "26.0.8; 25.0.15; no fix for 24.x or earlier"
  - id: CVE-2026-150054
    cvss: "6.3"
    cvss_version: "4.0"
    type: auth-bypass
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "26.x up to 26.0.7, 25.x up to 25.0.14, 24.x and earlier"
    fixed: "26.0.8; 25.0.15; no fix for 24.x or earlier"
  - id: CVE-2026-160618
    cvss: "5.9"
    cvss_version: "4.0"
    type: path-traversal
    vector: zero-click
    auth: admin-required
    status: [exploited, cisa-kev, patch-available]
    affected: "PaperCut MF 26.x up to 26.0.7, 25.x up to 25.0.14, 24.x and earlier, with a scan-to-folder action configured"
    fixed: "26.0.8; 25.0.15; no fix for 24.x or earlier"
sources:
  - url: "https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/"
    publisher: "PaperCut"
    date: "2026-12-24"
    role: primary
  - url: "https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-025/"
    publisher: "CERT-FR"
    date: "2026-12-24"
    role: corroborating
  - url: "https://www.esentire.com/security-advisories/papercut-ng-mf-zero-day-vulnerabilities-exploited-in-ai-assisted-attacks"
    publisher: "eSentire"
    date: "2026-12-24"
    role: corroborating
  - url: "https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/"
    publisher: "PaperCut"
    date: "2026-12-29"
    role: primary
  - url: "https://security-hub.ncsc.admin.ch/#/posts/13424"
    publisher: "NCSC-CH (Cyber Security Hub)"
    date: "2026-12-28"
    role: corroborating
  - url: "https://www.cisa.gov/news-events/alerts/2026/12/30/cisa-adds-eight-known-exploited-vulnerabilities-catalog"
    publisher: "CISA"
    date: "2026-12-30"
    role: corroborating
  - url: "https://www.papercut.com/kb/Main/security-bulletin-dec-2026/"
    publisher: "PaperCut"
    date: "2026-12-10"
    role: corroborating
  - url: "https://www.lupovis.io/blog/papercut-halo2shell-monero-crew-p2s"
    publisher: "Lupovis"
    date: "2026-12-29"
    role: corroborating
closed_sources: []
evidence:
  - quote: "We are aware of targeted exploitation of servers that can be reached from the internet."
    publisher: "PaperCut"
  - quote: "It is not technically feasible to backport the fixes to version 24 or earlier."
    publisher: "PaperCut"
  - quote: "We’ve confirmed that combining several vulnerabilities can let an attacker run code remotely on the Application Server."
    publisher: "PaperCut"
    source_url: "https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/"
  - quote: "PaperCut NG/MF Weak Authentication Vulnerability"
    publisher: "CISA"
    source_url: "https://www.cisa.gov/news-events/alerts/2026/12/30/cisa-adds-eight-known-exploited-vulnerabilities-catalog"
  - quote: "You are affected if you are running PaperCut NG/MF earlier than 26.0.7"
    publisher: "PaperCut"
    source_url: "https://www.papercut.com/kb/Main/security-bulletin-dec-2026/"
verification: multi-source
sourcing_note: "PaperCut's bulletins are the first-hand account. CISA listed four of the flaws as exploited on 30 December, and Lupovis saw a PaperCut exploit request on its own sensor."
confidence: high
references: ["2026-08-29/papercut-ng-mf-tapestry-request-confusion-preauth-rce"]
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: A
  credibility: 1
watchlist_hit: false
rule_admission:
  ids: ["due-8a36f7bd"]
  rule: "exploited-in-a-well-known-product"
  family: "office"
  computed_at: "2026-12-31T03:56:06Z"
actions:
  - "Upgrade every PaperCut NG and MF Application Server, Site Server and secondary print server to 26.0.8 or 25.0.15 (26.0.8 on macOS and Linux; from 24.x or earlier too, or 25.0.15 if version 26 is not possible), Application Server and Site Servers together on one release branch, a suspected server going to incident response first; keep inbound internet access, reverse proxies included, blocked until upgraded, version-confirmed and checked for compromise."
  - "Where Release Stations run on separate computers, complete the 10 December hardening before upgrading, or they stop connecting."
  - "Check every NG or MF installation, upgraded or not, for the 29 December bulletin's signs (unfamiliar or look-alike accounts, devices nobody added, changed administrator rights, unknown or changed scan actions, Site Servers or settings, unexpected .jar files in server/lib-ext/, a missing or edited server.log); if compromise is suspected, secure current backups, wipe and rebuild the Application Server, restore a clean backup from before the suspicious behaviour and rotate associated credentials."
updates:
  - at: "2026-12-29T04:43:10Z"
    run_id: 2026-12-29T0355Z-intel
    type: update
    change:
      kind: fix
      line: "PaperCut released 26.0.8 and 25.0.15. Suspect servers go to incident response first; upgrade the rest, reconnecting only once checked."
    summary: >
      PaperCut released NG and MF 26.0.8 and 25.0.15 and published seven CVEs, two rated 9.2, confirming
      that attacks on internet-facing servers chained up to four flaws.
    fields: [actions, body, cves, evidence, headline, immediate_action, sources, sourcing_note, summary, tags, techniques, title]
  - at: "2026-12-31T04:33:35Z"
    run_id: 2026-12-31T0355Z-intel
    type: update
    change:
      kind: exploited
      line: "CISA lists four PaperCut flaws as exploited. Check every server for devices nobody added, even servers already checked."
    summary: >
      CISA added four of the flaws to its exploited catalogue on 30 December; PaperCut's revisions add an
      unverified device sign and let version 24 sites that cannot move to 26 use 25.0.15, and Lupovis
      reports a mining crew using a PaperCut route from 25 December; after upgrading, review approved card-number scripts and unrecognised printers registered since 24 December.
    fields: [actions, body, classification, cves, evidence, headline, rule_admission, sources, sourcing_note, summary, techniques, verification]
migrated_from: null
---

PaperCut released NG and MF 26.0.8 and 25.0.15 and confirms that combining several vulnerabilities can let an attacker run code on the Application Server. Attacks on internet-facing servers chained up to four of them, and PaperCut has not established that every listed flaw was used ([PaperCut, 2026-12-29](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/)).

The seven CVEs include CVE-2026-160619 (9.2), an unauthenticated deserialisation in an MF device integration that needs a crafted file written to a sensitive location, and CVE-2026-160620 (9.2), where a registered look-alike username gains an administrator's rights ([PaperCut, 2026-12-29](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/)). NCSC-CH marks the chain actively exploited ([NCSC-CH, 2026-12-28](https://security-hub.ncsc.admin.ch/#/posts/13424)). CERT-FR issued an alert on the attacks on 24 December ([CERT-FR, 2026-12-24](https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-025/)). PaperCut called it on 24 December the second significant AI-assisted attack on its products in a few months and does not know who the attackers are ([PaperCut, 2026-12-24](https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/)).

**Exposure:** all NG and MF versions on Windows, Linux and macOS; 24.x and earlier get no fix. Some flaws can be used from inside the network ([PaperCut, 2026-12-29](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/)), and PaperCut says to treat it as a priority where students, guests or unmanaged devices share it; not using a feature, hiding the address or changing the port does not protect a server ([PaperCut, 2026-12-24](https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/)). Hive, Pocket, Mobility Print and Print Deploy are not affected, and 25.0.15 lacks the 10 December Linux and macOS Print Provider fixes ([PaperCut, 2026-12-29](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/)).

**Detection:**

- In the product: unfamiliar or administrator-mimicking accounts, accounts created and quickly deleted, unexpected administrator-rights changes, and scan actions, Site Servers or settings your team did not add or change, devices you did not add with random-looking names shown as `Development/Beta Generic Device`, or a device-limit-exceeded message (an early, unverified sign).
- On the server: unexpected plug-ins under `[install dir]/server/lib-ext/`, which usually holds no `.jar` files, a missing, shortened or altered `server.log`, unexplained service restarts.
- Network: outbound connections from the Application Server to unfamiliar addresses, and security alerts involving it.
- Application logs: an internal account created through card self-registration, among other strings the bulletin lists ([PaperCut, 2026-12-29](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/)).
- Requests: an XML-RPC `print-provider.registerPrinter4` call to `/rpc/providers/xmlrpc` carrying a JavaScript `convert` function, `java.lang` or `ProcessBuilder` ([Lupovis, 2026-12-29](https://www.lupovis.io/blog/papercut-halo2shell-monero-crew-p2s)).

**Triage:** where card self-registration is enabled, new internal accounts are normal; weigh those that mimic an administrator's name or are deleted soon after creation.

**Defender takeaway:** upgrading does not remove an attacker: keep a server off the internet until its version is confirmed and the checks are done ([PaperCut, 2026-12-29](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/)), and if compromise is suspected treat associated credentials as exposed ([eSentire, 2026-12-24](https://www.esentire.com/security-advisories/papercut-ng-mf-zero-day-vulnerabilities-exploited-in-ai-assisted-attacks)).

## Update — 2026-12-29T04:43:10Z

PaperCut released NG and MF 26.0.8 and 25.0.15 and published seven CVEs, two rated 9.2, confirming that attacks on internet-facing servers chained up to four flaws. Installing the update does not remediate an existing compromise, and 24.x and earlier get no fix. A server suspected of compromise goes to incident response before it is changed, and no server goes back on the internet until it is upgraded, its version confirmed and checked for compromise ([PaperCut, 2026-12-29](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/)).

## Update — 2026-12-31T04:33:35Z

CISA added CVE-2026-94182, CVE-2026-160616, CVE-2026-160618 and CVE-2026-160619 to its exploited catalogue on 30 December ([CISA, 2026-12-30](https://www.cisa.gov/news-events/alerts/2026/12/30/cisa-adds-eight-known-exploited-vulnerabilities-catalog)). PaperCut's revisions of 30 and 31 December report no confirmed new wave, add an early and still unverified sign (devices nobody added) and let version 24 sites that cannot reach 26 use 25.0.15 ([PaperCut, 2026-12-29](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/)). Lupovis says a mining crew had a PaperCut route running from 25 December, before the fix; after upgrading, review every approved card-number script and any unrecognised printers registered since 24 December ([Lupovis, 2026-12-29](https://www.lupovis.io/blog/papercut-halo2shell-monero-crew-p2s)).
