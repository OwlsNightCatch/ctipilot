**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-11T05:46:55Z · ended_at=2026-12-11T05:53:44Z · duration_seconds=409

## Verification report: 2026-12-11T0355Z-intel (iter3.s2, role post-fix)

### Deltas

- 1. DGFiP 678,000 aside in the Register-cited clause: confirmed fixed (the clause now carries only the 2 million, MFA-bypass and retained-access claims; the 678,000 count stands only in the section clause cited to the ministry page, which carries it).
- 2. DGFiP (SPDC): confirmed fixed (CNIL-cited clause says 'professional cadastral-data server'; the abbreviation is introduced in the Silicon.fr clause, which uses it).
- 6. DGFiP F16 (declined): still open, re-reported as (low confidence) F16, single-victim event 119 days old and the delta adds no new technique.
- 12. Contracon Exposure absence claim: confirmed fixed (CVE-2024-55591 and CVE-2025-24472 appear once on the SOCRadar page, as Mora_001's 2025 exploits; no access-path CVE or fixed version named).
- 21. NemesIIS record summary ties of CISA's flag to Bitdefender/Huntress: confirmed fixed (summary says CISA does not say what the flag rests on; KEV record notes carry only advisory and BOD links). A new imprecision in the same summary is reported (Neuchâtel timing, F3).
- 22. NemesIIS 'behind the flag': confirmed fixed (section now says the public reports of ransomware attempts are vendor telemetry, each cited to its page).

### F3 Citation does not support the claim

#1 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · claim 44449be6a0 · "Neuchâtel found no compromise after restoring its sites."
  Record summary reverses the order the page gives. ICTjournal (https://www.ictjournal.ch/news/2026-12-10/faille-critique-chez-microsoft-neuchatel-a-suspendu-ses-services-en-ligne-par) says 'Les analyses de sécurité menées durant l'interruption n'ont mis en évidence ni exploitation des vulnérabilités ni compromission des systèmes ou des données', and the entry's own section says the analyses were 'run during the outage'. The summary says the finding came 'after restoring its sites'. Fix: 'Neuchâtel says its analyses during the outage found no compromise before it restored its sites'.
  class: date

### F5 Claims missing inline citation

#3 · 2026-12-11/contracon-ransomware-affiliate-server-holds-fortigate-admin · claim 9ad90c7cb2 · "SOCRadar reports what it found on the exposed server and no victim has confirmed it"
  (low confidence) No cited page states that no victim has confirmed the intrusions: the SOCRadar page (read whole for confirm|notif|disclos|acknowledg) is silent on victim confirmation, and Forescout's 2025 report concerns a different campaign. The clause is a world-negative the entry cannot source. Consider 'and the entry cites no victim confirmation'.
  class: scope

### F8 Needs more research

#2 · 2026-12-11/contracon-ransomware-affiliate-server-holds-fortigate-admin · "actions[0]: "remove any that nobody can account for ... then check the administrator list for super_admin accounts nobody created"; Defender takeaway: "check the configuration for the stitch itself""
  SOCRadar (https://socradar.io/blog/contracon-ransomware-the-gentlemen-krybit/) gives the remediation the entry drops: 'Treat impacted devices as compromised; perform full system rebuilds, rotate all administrator, VPN, and LDAP credentials, and reissue VPN certificates (simply removing the stitch is insufficient)', and says fg_decrypt_74.py recovers 'locally stored VPN user passwords and LDAP bind secrets' from the 60 configs, 17 of which were exported by the backdoor account; one variant restores two super_admin accounts and re-enables WAN HTTPS/SSH/SNMP/FortiManager within an hour of any configuration change. The entry's takeaway and action stop at finding and removing the stitch and account, which leaves harvested VPN/LDAP secrets valid. Add the treat-as-compromised, rotate admin/VPN/LDAP credentials step, cited to SOCRadar, to the Defender takeaway and the action.

### F9 Surface contradiction

#4 · 2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693 · claim dfbc243c92 · "Microsoft's record for the flaw, revised to 1.1 on 2026-12-10, adds an FAQ that sets the installation order, saying that if you install CU1 you must then install the December 2026 security update"
  (low confidence) MSRC's FAQ (https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145693) is 'If the Exchange Subscription Edition (SE) Cumulative Update 1 is installed, will the Exchange Server be protected from this vulnerability? No, if you install the Exchange SE CU1, you must then install the December 2026 security update', while the Exchange Team post (https://techcommunity.microsoft.com/blog/exchange/released-december-2026-exchange-server-security-updates/4579442) says the December update does not address the CVE: 'the permanent fix for CVE-2026-145693 is not yet available'. The entry recasts the FAQ as 'sets the installation order' without its protection question and does not say how the two statements fit. State the FAQ's question and say what Microsoft's pages do and do not say the December update does for this CVE.

### F11 Editorial / less-is-more flags

#6 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · "Bitdefender analysed 655 organizations in 62 countries through 07:38 UTC on 10 December and dates first exploitation to 08:44 UTC on 9 December, with hands-on activity 3 hours 16 minutes later"
  Vendor scale counts (655 organizations, 62 countries) and a first-exploitation-to-hands-on interval are the vanity-metric class of check 15 and change no action a defender takes; the Elastic 280-of-630 count carries the same weight. Consider keeping one exploitation-scale figure and cutting the rest.

### F16 Org-triage or priority miscalibration

#5 · 2026-08-15/france-dgfip-tax-authority-credential-intrusion · "priority: high"
  (low confidence) Priority stays high for a single-victim French event dated 2026-08-14 (119 days old), with no Swiss nexus and no exploited flaw, and this fire's delta is a regulator's list of control failures that the section itself calls 'failures of control, not a new technique'. Check 13 names 'a single-victim event older than 30 days' as F16 on a high; the thread-level reason recorded for declining (ZeroBytes campaign, regulator notice) does not add a decision within 7 days. Consider notable.

### Verdict

NEEDS_FIXES (truth: 1, editorial: 1, advisory: 4)

Coverage: no missed angle found (shard s2 only; whole-run checks 19 and 20 belong to shard s1)
Claims: 56 in scope, 56 with a verdict row (F3 1, F5 1, ok 54)

### Findings summary (machine-readable)

```yaml
- code: "F3"
  category: "claim-not-supported"
  class: "date"
  entry: "2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net"
  claim_id: "44449be6a0"
  url_or_quote: "Neuchâtel found no compromise after restoring its sites."
  summary: "Record summary reverses the order the page gives. ICTjournal (https://www.ictjournal.ch/news/2026-12-10/faille-critique-chez-microsoft-neuchatel-a-suspendu-ses-services-en-ligne-par) says 'Les analyses de sécurité menées durant l'interruption n'ont mis en évidence ni exploitation des vulnérabilités ni compromission des systèmes ou des données', and the entry's own section says the analyses were 'run during the outage'. The summary says the finding came 'after restoring its sites'. Fix: 'Neuchâtel says its analyses during the outage found no compromise before it restored its sites'."
- code: "F8"
  category: "needs-more-research"
  entry: "2026-12-11/contracon-ransomware-affiliate-server-holds-fortigate-admin"
  url_or_quote: "actions[0]: \"remove any that nobody can account for ... then check the administrator list for super_admin accounts nobody created\"; Defender takeaway: \"check the configuration for the stitch itself\""
  summary: "SOCRadar (https://socradar.io/blog/contracon-ransomware-the-gentlemen-krybit/) gives the remediation the entry drops: 'Treat impacted devices as compromised; perform full system rebuilds, rotate all administrator, VPN, and LDAP credentials, and reissue VPN certificates (simply removing the stitch is insufficient)', and says fg_decrypt_74.py recovers 'locally stored VPN user passwords and LDAP bind secrets' from the 60 configs, 17 of which were exported by the backdoor account; one variant restores two super_admin accounts and re-enables WAN HTTPS/SSH/SNMP/FortiManager within an hour of any configuration change. The entry's takeaway and action stop at finding and removing the stitch and account, which leaves harvested VPN/LDAP secrets valid. Add the treat-as-compromised, rotate admin/VPN/LDAP credentials step, cited to SOCRadar, to the Defender takeaway and the action."
- code: "F5"
  category: "missing-citation"
  class: "scope"
  entry: "2026-12-11/contracon-ransomware-affiliate-server-holds-fortigate-admin"
  claim_id: "9ad90c7cb2"
  url_or_quote: "SOCRadar reports what it found on the exposed server and no victim has confirmed it"
  summary: "(low confidence) No cited page states that no victim has confirmed the intrusions: the SOCRadar page (read whole for confirm|notif|disclos|acknowledg) is silent on victim confirmation, and Forescout's 2025 report concerns a different campaign. The clause is a world-negative the entry cannot source. Consider 'and the entry cites no victim confirmation'."
- code: "F9"
  category: "surface-contradiction"
  entry: "2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693"
  claim_id: "dfbc243c92"
  url_or_quote: "Microsoft's record for the flaw, revised to 1.1 on 2026-12-10, adds an FAQ that sets the installation order, saying that if you install CU1 you must then install the December 2026 security update"
  summary: "(low confidence) MSRC's FAQ (https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145693) is 'If the Exchange Subscription Edition (SE) Cumulative Update 1 is installed, will the Exchange Server be protected from this vulnerability? No, if you install the Exchange SE CU1, you must then install the December 2026 security update', while the Exchange Team post (https://techcommunity.microsoft.com/blog/exchange/released-december-2026-exchange-server-security-updates/4579442) says the December update does not address the CVE: 'the permanent fix for CVE-2026-145693 is not yet available'. The entry recasts the FAQ as 'sets the installation order' without its protection question and does not say how the two statements fit. State the FAQ's question and say what Microsoft's pages do and do not say the December update does for this CVE."
- code: "F16"
  category: "org-triage"
  entry: "2026-08-15/france-dgfip-tax-authority-credential-intrusion"
  url_or_quote: "priority: high"
  summary: "(low confidence) Priority stays high for a single-victim French event dated 2026-08-14 (119 days old), with no Swiss nexus and no exploited flaw, and this fire's delta is a regulator's list of control failures that the section itself calls 'failures of control, not a new technique'. Check 13 names 'a single-victim event older than 30 days' as F16 on a high; the thread-level reason recorded for declining (ZeroBytes campaign, regulator notice) does not add a decision within 7 days. Consider notable."
- code: "F11"
  category: "editorial-advisory"
  entry: "2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net"
  url_or_quote: "Bitdefender analysed 655 organizations in 62 countries through 07:38 UTC on 10 December and dates first exploitation to 08:44 UTC on 9 December, with hands-on activity 3 hours 16 minutes later"
  summary: "Vendor scale counts (655 organizations, 62 countries) and a first-exploitation-to-hands-on interval are the vanity-metric class of check 15 and change no action a defender takes; the Elastic 280-of-630 count carries the same weight. Consider keeping one exploitation-scale figure and cutting the rest."
```

## Retro

The scope header lists 241 claims but the Read cap cut the file at 426 lines, costing a second Read; a per-shard scope under the cap would save a call.
Pre-located passages were reliable for the cited-claim rows; the absence-claim mentions lists saved page greps. Rows with no passage (DGFiP section claims, 3 of 12) needed a grep each.
none beyond that
