---
schema: 1
kind: vulnerability
title: "Zabbix server and proxy: PSK and certificate checks skipped when a host's connection type changes"
headline: "Zabbix: an unencrypted client can read a PSK-only host's secret macros; unfixed as of 31 December"
summary: >
  When a host's connection type changes, Zabbix server and proxy skip its PSK and certificate check. Where the
  real agent has connected before (a server also needs autoregistration), an unencrypted client knowing the host
  name can read its secrets. Unresolved on 31 December 2026.
discovered_at: "2026-12-31T04:38:30Z"
updated_at: null
event_date: "2026-12-29"
run_id: 2026-12-31T0355Z-intel
priority: notable
immediate_action: null
tags: [vulnerabilities, auth-bypass, info-disclosure, no-patch, poc-public]
regions: [global]
sectors: [public-sector]
entities: ["product:zabbix"]
techniques: [T1190, T1552]
affected_products: ["Zabbix"]
cves: []
sources:
  - url: "https://support.zabbix.com/browse/ZBX-28543"
    publisher: "Ada Logics, on Zabbix's tracker"
    date: "2026-12-29"
    role: primary
  - url: "https://www.zabbix.com/documentation/7.4/en/manual/introduction/whatsnew"
    publisher: "Zabbix"
    date: "2026-12-31"
    role: corroborating
  - url: "https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5599"
    publisher: "BSI CERT-Bund"
    date: "2026-12-29"
    role: corroborating
closed_sources: []
evidence:
  - quote: "Zabbix server and Zabbix proxy skip the PSK and certificate checks for a host when its connection type is different from the last time it connected."
    publisher: "Ada Logics, on Zabbix's tracker"
    source_url: "https://support.zabbix.com/browse/ZBX-28543"
verification: single-source
sourcing_note: "A researcher's report on Zabbix's public tracker, which CERT-Bund relays. Zabbix has not answered or confirmed it."
confidence: high
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: B
  credibility: 2
watchlist_hit: false
actions:
  - "Restrict the Zabbix trapper port 10051 on every server and proxy to known agents, proxies and the web frontend, or, on 7.4 and later, set TLSListen=required where all clients use TLS, until a fixed release is out."
updates: []
migrated_from: null
---

Zabbix server and proxy skip the PSK and certificate checks for a host when its connection type differs from the last time it connected. An attacker who can reach the trapper port 10051 and knows a host name connects unencrypted and receives that host's active checks with its secret macro values, such as database passwords, in clear text ([Ada Logics, 2026-12-29](https://support.zabbix.com/browse/ZBX-28543)). This is a researcher's report on Zabbix's tracker, published with a reproducer, that Zabbix has not confirmed; the ticket was unresolved as of 31 December 2026 ([Ada Logics, 2026-12-29](https://support.zabbix.com/browse/ZBX-28543)), and CERT-Bund marks the flaw unpatched ([BSI CERT-Bund, 2026-12-29](https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5599)).

**Exposure:** 7.0.19 to 7.0.33, 7.4.3 to 7.4.17, 8.0.0 to 8.0.1 and master. On a server the attack needs an enabled autoregistration action and a real agent that has connected before ([Ada Logics, 2026-12-29](https://support.zabbix.com/browse/ZBX-28543)). `TLSListen=required`, a setting new in 7.4 ([Zabbix](https://www.zabbix.com/documentation/7.4/en/manual/introduction/whatsnew)), blocks unencrypted requests but is not the default ([Ada Logics, 2026-12-29](https://support.zabbix.com/browse/ZBX-28543)).

**Detection:** server and proxy logs and network records for unencrypted connections to port 10051 from addresses that are not the host's agent.

**Triage:** agents moving from no encryption to PSK are expected; a PSK-only host reappearing unencrypted is the signal.
