**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-02T15:38:00Z · ended_at=2026-12-02T15:43:21Z · duration_seconds=321

## Verification report: 2026-12-02T1507Z-intel (iter1, role first)

### F3: Citation does not support the claim

**#1** 2026-12-02/xen-orchestra-appliance-unauthenticated-api-updater, actions[0] (claim ec2cf2634d): "Update every Xen Orchestra Appliance to 6.11.0 (Xen Orchestra source installs to 6.10.2)". No cited page says "source installs". VSA-2026-074: "Xen Orchestra version 6.11.0 and Xen Orchestra version 6.10.2 have been updated ... available on the `latest` channel and on `stable` channel"; VSA-2026-071 and -074 list the appliance as affected only "before 6.10.2". By the pages' own table an appliance on 6.10.2 is not affected, while the entry's Exposure line says "before 6.10.2" and the takeaway sends every appliance to 6.11.0. VSA-2026-062 (6.10.1 latest, 6.9.2 stable) and VSA-2026-070 ("Security fixes are delivered to the `latest` channel before the `stable` channel") use the same pairing, so 6.11.0 reads as the latest-channel fix and 6.10.2 as the stable-channel fix. Use the vendor's words for both versions and align Exposure, headline, summary and the action to one boundary.

**#2** same entry, body (claim 48a31407ca): "As of 2026-12-02 none of the three advisories states exploitation or a public proof of concept ([Vates VSA-2026-071, 2026-11-30]". The clause covers -071, -072 and -074 but cites -071 only. I searched all three pages fresh (no exploit, wild, proof or PoC match), so the fact holds on the Vates pages, but the 072 and 074 part is carried by no cited page. Cite all three, or rewrite after finding #4.

**#3** same entry, body (claim da58e80d8e): "Until then limit /api/updater to trusted networks, and where sign-in uses Active Directory or OpenLDAP, switch off unauthenticated binds on the directory ([Vates VSA-2026-074, 2026-11-30]". The 074 page carries only the directory mitigations and never mentions /api/updater. That clause is on VSA-2026-071 ("Restrict network access to the appliance so that only trusted networks can reach `/api/updater` endpoint"). Cite 071 for it and 074 for the directory clause.

### F8: Needs more research

**#4** same entry, sourcing_note and body: "none of the three advisories states exploitation or a public proof of concept" and "these advisories are the only source". The project's GitHub security advisories were not read or cited. https://github.com/vatesfr/xen-orchestra/security/advisories/GHSA-639q-f4mp-w69f (published Dec 1, 2026; High, CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:H/A:H = 8.1; "No known CVE"; xo-server-auth-ldap affected <= 0.10.12, patched 0.10.14) has a full "Steps to reproduce" section: an `rpc.mjs` JSON-RPC client, "`poc.mjs` (attacker)" and lab output "[signIn password=null] OK {... "permission":"admin" ...}", and its Impact says "Authentication bypass for every LDAP-backed XO account when the directory accepts unauthenticated simple binds, which is the default on Active Directory". https://github.com/vatesfr/xen-orchestra/security/advisories/GHSA-49m6-wr7w-2vch (Critical; npm xoa-updater affected < 0.53.0, patched 0.53.0; no CVE) is the discloser-side record for -071. A public PoC for the LDAP flaw has therefore existed since 2026-12-01. The "no public proof of concept" framing, the single-source flag and sourcing_note, the absent `poc-public` tag and the run record's reason for holding priority at notable all rest on the Vates pages alone. Add both GHSA pages as corroborating sources, state the PoC plainly for VSA-2026-074 (with the GHSA's CVSS 3.1 8.1 and no CVE), and re-check priority against it.

### F11: Editorial / less-is-more flags (advisory)

**#5** same entry, body (claim 7b4fbadd06): "names appliance 6.11.0 and Xen Orchestra 6.10.2 as the fix, on the latest and stable channels, through xoa-updater 0.53.0". "through" reads as a range boundary in a version sentence; the page says "List of packages fixing this issue: xoa-updater 0.53.0". Say "with xoa-updater 0.53.0 as the fixing package".

**#6** same entry, frontmatter: `affected_products: ["Xen Orchestra Appliance"]`. VSA-2026-074 lists "Xen Orchestra before 6.10.2" and "Xen Orchestra Appliance before 6.10.2" separately and the prior VSA-2026-062 entry carries "Xen Orchestra". Add the official name. The LDAP sign-in as an existing directory user without its password has no Valid Accounts id (`techniques` is T1190 only; T1078 is active in the pin).

**#7** (low confidence) run record, borderline-drop note: "VSA-2026-070 (xoa SSH password readable by an unprivileged user) and VSA-2026-075 ... local or CSRF-only". VSA-2026-070 says "A remote privilege escalation is possible through the JSON-RPC API as an unprivileged user (Xen Orchestra Appliance before 6.10.0) can retrieve the password with `xo.getAllObjects` and take control of the appliance through the `xoa` SSH account". It needs an authenticated low-privilege account, not local access. The drop conclusion (fixed by the same 6.11.0 update) stands; fix the wording.

### Verified without findings

All other 21 claims in scope verified on fresh reads of VSA-2026-071, -072, -074 and -062 (cached and fresh bodies identical). Dates (published 2026-11-30 and 2026-11-10), severities (Critical, Moderate, Important), mechanisms, the SHA-1 and `npm i -g --unsafe-perm` detail, the X-Forwarded-For unlock, the AD/OpenLDAP behaviour, the web sign-in exemption, the fix package versions, the mitigations and the 062 "actively exploited" statement all match the pages. No CVE id on 071/072/074 and CVSS 4.0 "Not available yet" confirmed. Run record: six-advisory batch, 1.7 h gap, duration 1789 s, sources.json feed change, VSA-2026-073/075 dispositions all hold. Entry has no em dash, IOC or workflow language; classification A/2 matches the A-reliability source record and a single source; no Swiss-constituency exposure is claimed. Priority notable is defensible on the evidence the entry cites; finding #4 may move it.

### Verdict

NEEDS_FIXES (truth: 3, editorial: 1, advisory: 3)

Coverage: no missed angle found (the KEV diff shows zero additions in the window; VSA-2026-073/-070/-075 drops are reasoned in the run record).

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: version
  entry: 2026-12-02/xen-orchestra-appliance-unauthenticated-api-updater
  claim_id: ec2cf2634d
  url_or_quote: "Update every Xen Orchestra Appliance to 6.11.0 (Xen Orchestra source installs to 6.10.2)"
  summary: "No cited page says 'source installs' or ties 6.10.2 to them. VSA-2026-074 reads 'Xen Orchestra version 6.11.0 and Xen Orchestra version 6.10.2 have been updated ... available on the latest channel and on stable channel', and VSA-2026-071/-074 list the appliance as affected only 'before 6.10.2', so an appliance on 6.10.2 is not affected by the page's own table while the entry tells every appliance to go to 6.11.0 (VSA-2026-062 and VSA-2026-070 use the same pairing as latest versus stable channel). Use the vendor's words: 6.11.0 (latest channel) and 6.10.2 (stable channel), and align the Exposure line, headline, summary and action to one boundary."
- code: F3
  category: claim-not-supported
  class: exploitation
  entry: 2026-12-02/xen-orchestra-appliance-unauthenticated-api-updater
  claim_id: 48a31407ca
  url_or_quote: "As of 2026-12-02 none of the three advisories states exploitation or a public proof of concept ([Vates VSA-2026-071, 2026-11-30]"
  summary: "The clause covers VSA-2026-071, -072 and -074 but is cited to the 071 page only; that page says nothing about 072 or 074. I searched all three pages fresh (no exploit, wild, proof or PoC match) so the fact holds, but the absence on 072 and 074 is carried by no cited page. Cite all three, or rewrite after the F8 finding (the discloser's GHSA does carry a PoC)."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-02/xen-orchestra-appliance-unauthenticated-api-updater
  claim_id: da58e80d8e
  url_or_quote: "Until then limit /api/updater to trusted networks, and where sign-in uses Active Directory or OpenLDAP, switch off unauthenticated binds on the directory ([Vates VSA-2026-074, 2026-11-30]"
  summary: "VSA-2026-074 carries only the directory mitigations (DenyUnauthenticatedBind on AD, removing bind_anon_dn on OpenLDAP) and never mentions /api/updater. The 'limit /api/updater to trusted networks' clause is on VSA-2026-071 ('Restrict network access to the appliance so that only trusted networks can reach /api/updater endpoint'). Cite 071 for that clause and 074 for the directory clause."
- code: F8
  category: needs-more-research
  class: exploitation
  entry: 2026-12-02/xen-orchestra-appliance-unauthenticated-api-updater
  url_or_quote: "As of 2026-12-02 none of the three advisories states exploitation or a public proof of concept; sourcing_note: 'these advisories are the only source'"
  summary: "The project's own GitHub security advisories exist and were not read or cited. https://github.com/vatesfr/xen-orchestra/security/advisories/GHSA-639q-f4mp-w69f (published Dec 1, 2026, High, CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:H/A:H 8.1, 'No known CVE', xo-server-auth-ldap affected <= 0.10.12, patched 0.10.14) carries a full 'Steps to reproduce' section with an rpc.mjs JSON-RPC client, a 'poc.mjs (attacker)' script and lab output '[signIn password=null] OK {...permission:admin...}', and states 'Authentication bypass for every LDAP-backed XO account when the directory accepts unauthenticated simple binds, which is the default on Active Directory'. https://github.com/vatesfr/xen-orchestra/security/advisories/GHSA-49m6-wr7w-2vch (Critical, npm xoa-updater affected < 0.53.0, patched 0.53.0, no CVE) is the discloser-side record for VSA-2026-071. So a public PoC for the LDAP flaw has existed since 2026-12-01: the 'no public proof of concept' framing, the single-source flag and sourcing_note, the absent poc-public tag and the notable-priority rationale (the run record holds it at notable because no PoC is stated) all rest on reading the Vates pages only. Add the two GHSA pages as corroborating sources, say plainly that a public PoC exists for VSA-2026-074 (and that the GHSA gives CVSS 3.1 8.1 with no CVE), and re-check priority against it."
- code: F11
  category: editorial-advisory
  entry: 2026-12-02/xen-orchestra-appliance-unauthenticated-api-updater
  claim_id: 7b4fbadd06
  url_or_quote: "names appliance 6.11.0 and Xen Orchestra 6.10.2 as the fix, on the latest and stable channels, through xoa-updater 0.53.0"
  summary: "'through xoa-updater 0.53.0' reads like a range boundary (up to 0.53.0) in a sentence about affected and fixed versions; the page says 'List of packages fixing this issue: xoa-updater 0.53.0'. Say 'with xoa-updater 0.53.0 as the fixing package'."
- code: F11
  category: editorial-advisory
  entry: 2026-12-02/xen-orchestra-appliance-unauthenticated-api-updater
  url_or_quote: "affected_products: [\"Xen Orchestra Appliance\"]"
  summary: "VSA-2026-074 lists 'Xen Orchestra before 6.10.2' and 'Xen Orchestra Appliance before 6.10.2' as separate affected products and the body itself says source installs matter; the prior entry on VSA-2026-062 carries 'Xen Orchestra' in affected_products. Add the official name 'Xen Orchestra'. Also, the LDAP sign-in as an existing directory user without its password is a described behavior mapped to no Valid Accounts id (techniques carries T1190 only; T1078 is active in the pin)."
- code: F4
  category: hallucinated-fact
  entry: run:2026-12-02T1507Z-intel
  url_or_quote: "borderline-drop: Vates VSA-2026-070 (xoa SSH password readable by an unprivileged user) and VSA-2026-075 ... local or CSRF-only, no exploitation"
  summary: "(low confidence) Run-record note. VSA-2026-070 says 'A remote privilege escalation is possible through the JSON-RPC API as an unprivileged user (Xen Orchestra Appliance before 6.10.0) can retrieve the password with xo.getAllObjects and take control of the appliance through the xoa SSH account', so it is not local-only: it needs an authenticated low-privilege XO account, plus log-reader and screen-observation paths. The drop conclusion (patched by the same 6.11.0 update; VSA-2026-075 is CSRF-only) is unaffected, but the characterisation should read 'authenticated low-privilege user'."
```

## Retro

Scope file carried no passage that located the claim for derived detection lines, so I judged them against the mechanism by hand; marking derived claims as such with their source paragraph would save a read.
The raw GitHub advisory list was the only way to see the discloser's GHSA pages; a source-record hint for sibling advisory feeds (GHSA beside vendor pages) in the research brief would catch this earlier.
