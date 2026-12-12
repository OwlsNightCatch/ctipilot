**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-12T05:48:23Z · ended_at=2026-12-12T05:55:19Z · duration_seconds=416

## Verification report: 2026-12-12T0356Z-intel (iter6.s1, role post-fix)

### Deltas

- iter5 #3 (IIS Visual Studio fixed build, declined, low confidence): decline accepted. The cited MSRC page extract and the `msrc cve` record carry only the revision-2 note (VS 2017 15.9, 2019 16.11, 2022 17.14, 2026 18.11 and 18.13 added as also affected) and no product or build table, so no cited page supports a fixed build; the entry states exactly what the page says. No new defect.
- iter5 #7 (NetScaler KEV sentence uncited, applied): confirmed fixed. The body sentence now cites the CISA KEV feed (catalogVersion 2026.12.11, dateReleased 2026-12-11T20:18Z); `fetch_source.py cisa-kev` prints 'not in KEV' for CVE-2026-141110, 141111, 141112, 141113, 141122 and 141123; the feed is in sources[] and the summary clause reads 'as of its 2026-12-11 release'. Nothing new introduced by the fix.

### F11 Editorial / less-is-more flags

#3 · 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical · "entities: [product:citrix-netscaler]"
  entities lists only product:citrix-netscaler, while the entry's affected_products, CVE-2026-141110 (SVM only) and CVE-2026-141122/141123 (Console) rest on two other products. This run registered product:citrix-netscaler-svm (entities/registry.yaml diff, first_seen 2026-12-12) and product:citrix-netscaler-console exists since 2026-11-13, but no entry references the new SVM key. Add both keys so later SVM or Console coverage finds this entry.

#4 · 2026-12-12/cve-2026-21606-and-cve-2026-21607-jira-software-data-center · "(Atlassian's tickets are dated 2026-11-12)"
  JSWSERVER-27106 and 27107 print Created 12/Nov/2026 and Resolved 17/Nov/2026, and the CCB's vendor source is Atlassian's 17 November bulletin, so the parenthetical placed beside 'fixes in 10.3.27 and 11.3.13' can read as the fix date. The wording is literal (the pages print 2026-11-12 as their date), so this is advisory: consider 'tickets opened 2026-11-12, resolved 2026-11-17'.

### F14 Quantifier without source

#2 · 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical · claim 2da44b9967 · "the vendor's bulletin gives grep patterns for the configuration to test each precondition"
  (low confidence) 'each precondition' overstates the bulletin: CVE-2026-141110 (SVM) and the Console and management-interface rows carry access-only preconditions with no configuration check ('Precondition: Access to the NetScaler SVM management interface'), and CVE-2026-141120 reads 'Precondition: No specific configuration is required'. The bulletin gives patterns for the configuration-dependent preconditions only. Fix: 'for the configuration-dependent preconditions' or drop 'each'.
  class: scope

### F18 Action-item discipline

#1 · 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical · claim 75a5c4cf36 · "internet-facing Gateway and AAA virtual servers first."
  actions[0] (and the body's Defender takeaway, 'Update the Gateway and AAA appliances first and the rest in the same window') puts only Gateway and AAA virtual servers in the first wave, but the entry's own Exposure line names 'any appliance with lb or cs virtual servers' and CVE-2026-141112 (load balancing and content switching, CVSS 4.0 9.3, potential RCE, no privileges) scores the same as the Gateway and AAA flaw. The cited NCSC-CH advisory (https://security-hub.ncsc.admin.ch/#/posts/13354, read through ncsc-csh post) says 'Upgrade immediately, starting with appliances whose Gateway, AAA, load balancing or content switching virtual servers are reachable from the Internet.' The ordering is not derived from the cited mechanics and would defer internet-facing lb/cs appliances. Fix: name Gateway, AAA, load-balancing and content-switching virtual servers reachable from the Internet as the first wave in actions[0] and in the Defender takeaway.
  class: actions

### Verdict

NEEDS_FIXES (truth: 0, editorial: 1, advisory: 3)

Coverage: no missed angle found (the Citrix SecurAccess Client and EPA client bulletins CTX697414 and CTX697419 listed by CERT-FR are High-rated local flaws, below the bar)
Claims: 39 in scope, 39 with a verdict row (F14 1, F18 1, ok 37)

### Findings summary (machine-readable)

```yaml
- code: F18
  category: action-item-discipline
  class: actions
  entry: 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical
  claim_id: 75a5c4cf36
  url_or_quote: "internet-facing Gateway and AAA virtual servers first."
  summary: "actions[0] (and the body's Defender takeaway, 'Update the Gateway and AAA appliances first and the rest in the same window') puts only Gateway and AAA virtual servers in the first wave, but the entry's own Exposure line names 'any appliance with lb or cs virtual servers' and CVE-2026-141112 (load balancing and content switching, CVSS 4.0 9.3, potential RCE, no privileges) scores the same as the Gateway and AAA flaw. The cited NCSC-CH advisory (https://security-hub.ncsc.admin.ch/#/posts/13354, read through ncsc-csh post) says 'Upgrade immediately, starting with appliances whose Gateway, AAA, load balancing or content switching virtual servers are reachable from the Internet.' The ordering is not derived from the cited mechanics and would defer internet-facing lb/cs appliances. Fix: name Gateway, AAA, load-balancing and content-switching virtual servers reachable from the Internet as the first wave in actions[0] and in the Defender takeaway."
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical
  claim_id: 2da44b9967
  url_or_quote: "the vendor's bulletin gives grep patterns for the configuration to test each precondition"
  summary: "(low confidence) 'each precondition' overstates the bulletin: CVE-2026-141110 (SVM) and the Console and management-interface rows carry access-only preconditions with no configuration check ('Precondition: Access to the NetScaler SVM management interface'), and CVE-2026-141120 reads 'Precondition: No specific configuration is required'. The bulletin gives patterns for the configuration-dependent preconditions only. Fix: 'for the configuration-dependent preconditions' or drop 'each'."
- code: F11
  category: editorial-advisory
  entry: 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical
  url_or_quote: "entities: [product:citrix-netscaler]"
  summary: "entities lists only product:citrix-netscaler, while the entry's affected_products, CVE-2026-141110 (SVM only) and CVE-2026-141122/141123 (Console) rest on two other products. This run registered product:citrix-netscaler-svm (entities/registry.yaml diff, first_seen 2026-12-12) and product:citrix-netscaler-console exists since 2026-11-13, but no entry references the new SVM key. Add both keys so later SVM or Console coverage finds this entry."
- code: F11
  category: editorial-advisory
  entry: 2026-12-12/cve-2026-21606-and-cve-2026-21607-jira-software-data-center
  url_or_quote: "(Atlassian's tickets are dated 2026-11-12)"
  summary: "JSWSERVER-27106 and 27107 print Created 12/Nov/2026 and Resolved 17/Nov/2026, and the CCB's vendor source is Atlassian's 17 November bulletin, so the parenthetical placed beside 'fixes in 10.3.27 and 11.3.13' can read as the fix date. The wording is literal (the pages print 2026-11-12 as their date), so this is advisory: consider 'tickets opened 2026-11-12, resolved 2026-11-17'."
```

## Retro

The scope file's 39 claims and 16 pages were cheap to walk; the cost was the whole-entry cold reads, which the scope rows do not replace.
NCSC-CH hub posts have no cached body, so the ncsc-csh post recipe (named in the brief) was needed; a scope row for them could carry the recipe command.
none further
