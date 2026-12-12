**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-12T06:05:55Z · ended_at=2026-12-12T06:13:29Z · duration_seconds=454

## Verification report: 2026-12-12T0356Z-intel (iter8.s1, role post-fix)

### Deltas

- 1 run-record NetScaler reopen note: confirmed fixed. The note now says the per-CVE table is readable this fire and that the drop's reopen conditions (PoC, KEV, exploitation reports) were not met; KEV catalogue 2026.12.11 read this pass shows none of CVE-2026-141110 to 141113 as added. A separate rationale clause in the same note ('four critical flaws are pre-authentication network-reachable on default-exposed edge appliances') still overstates scope: see the F14 finding.
- 2 run-record NemesIIS count: partly fixed. All six merged items are now named, but the parenthesis lists seven items against 'six findings' (IIS2Bleed PoC and Previdian counts are one Previdian paragraph): low-confidence F14.
- 5 Apache .htaccess wording: confirmed fixed. Striga: 'The first two are also valid in .htaccess' (Require host; Allow from and Deny from with a host name), and the entry now names those two groups. product:apache-mod-h2 is in entities.
- 6 Apache ASLR wording: confirmed fixed. Striga: '20 of 33 five-minute rounds, median 72 seconds ... That is with ASLR off' and '11 of 11 times from another machine, median 21 minutes' with ASLR on; the entry now says 'with ASLR switched off' for the 20 of 33.
- 3 Magnolia entities and 4 NetScaler Detection line, 7 Czech flaw label and 8 Czech DIA clause, 9 NemesIIS record summary: outside this shard's entries except 9, which I read: the record summary says the canton announced a second precautionary shutdown on 2026-12-11, and the section says the same (Neuchâtel release of 2026-12-11), confirmed fixed.

### F9 Surface contradiction

#2 · 2026-12-12/god-mode-at-the-border-authorisation-flaws-in-six-countries · claim b9d5589418 · "Zveare reports full access to 830,000 passport applications across 54 countries and embassies in Nigeria's passport back office, with the ability to approve or deny them"
  (low confidence) The cited page's Key Points say 'International Passport Backoffice: Full access to 830k passport applications across 54 countries/embassies', but its own section on that same back office says 'Globally across 54 embassies, there were 370k' (a count app he wrote, as of 30 Jan 2026). The entry states only 830,000 and does not note that the page's detail section gives 370k for the 54-embassy dashboard (the 830k may be a different or later population). Consider 'Zveare reports up to 830,000 ... (his detail section counts 370,000 on the 54-embassy dashboard)' or drop the figure.
  class: count

### F14 Quantifier without source

#1 · runs/2026-12-12/2026-12-12T0356Z-intel · "high after the first verifier pass because the four critical flaws are pre-authentication network-reachable on default-exposed edge appliances"
  Run-record NetScaler note: the CTX697390 bulletin table (https://support.citrix.com/external/article/CTX697390) scores CVE-2026-141110 as CVSS:4.0/AV:A with the pre-condition 'Access to Citrix NetScaler SVM Management IP', and the other three critical rows carry configuration pre-conditions (Gateway or AAA virtual server; lb or cs virtual server, ADNS or ALG NAT; feature datapaths such as LSN, NAT64, tunnels, DHCP client OFF by default). The entry's own body says 'adjacent attack vector' and 'The SVM flaw needs access to the management IP'. Only the eight non-critical rows, via CVE-2026-141120, run by default. Fix: say three of the four critical flaws are scored network-reachable with no privileges when their configuration is present and the fourth needs adjacent access to the SVM management IP, or drop the clause.
  class: count

#3 · runs/2026-12-12/2026-12-12T0356Z-intel · "NemesIIS CVE-2026-142748 (Microsoft's observation of ARTEX exploitation, IIS2Bleed public PoC, Hudson Rock operator-workspace analysis, Huntress count 3,374, Previdian honeypot counts, Citrix CTX697427 and the canton of Neuchâtel's 2026-12-11 shutdown announcement; one combined record merging six findings)"
  (low confidence) The parenthesis now names seven items (ARTEX, IIS2Bleed PoC, Hudson Rock, Huntress, Previdian counts, Citrix, Neuchâtel) against 'six findings'. The entry's 2026-12-12T04:32:43Z section shows IIS2Bleed's public PoC and the honeypot counts are one Previdian paragraph, so six is defensible, but as written the list does not add up. Fix: merge 'IIS2Bleed public PoC' and 'Previdian honeypot counts' into one item ('Previdian's IIS2Bleed honeypot counts and public PoC') or say seven.
  class: count

### Verdict

NEEDS_FIXES (truth: 1, editorial: 0, advisory: 2)

Coverage: no missed angle found (two web searches for in-window exploited flaws and Swiss BACS notices returned nothing dated 2026-12-11 or 2026-12-12 beyond the entries the run holds; an Action1 digest of 2026-12-08 calls CVE-2026-21606 actively exploited, a low-reliability vendor digest the Jira entry already covers with CCCS and Shadowserver attempt reports)
Claims: 38 in scope, 38 with a verdict row (ok 38)

### Findings summary (machine-readable)

```yaml
- code: F14
  category: quantifier-without-source
  class: count
  entry: runs/2026-12-12/2026-12-12T0356Z-intel
  url_or_quote: "high after the first verifier pass because the four critical flaws are pre-authentication network-reachable on default-exposed edge appliances"
  summary: "Run-record NetScaler note: the CTX697390 bulletin table (https://support.citrix.com/external/article/CTX697390) scores CVE-2026-141110 as CVSS:4.0/AV:A with the pre-condition 'Access to Citrix NetScaler SVM Management IP', and the other three critical rows carry configuration pre-conditions (Gateway or AAA virtual server; lb or cs virtual server, ADNS or ALG NAT; feature datapaths such as LSN, NAT64, tunnels, DHCP client OFF by default). The entry's own body says 'adjacent attack vector' and 'The SVM flaw needs access to the management IP'. Only the eight non-critical rows, via CVE-2026-141120, run by default. Fix: say three of the four critical flaws are scored network-reachable with no privileges when their configuration is present and the fourth needs adjacent access to the SVM management IP, or drop the clause."
- code: F9
  category: surface-contradiction
  class: count
  entry: 2026-12-12/god-mode-at-the-border-authorisation-flaws-in-six-countries
  claim_id: b9d5589418
  url_or_quote: "Zveare reports full access to 830,000 passport applications across 54 countries and embassies in Nigeria's passport back office, with the ability to approve or deny them"
  summary: "(low confidence) The cited page's Key Points say 'International Passport Backoffice: Full access to 830k passport applications across 54 countries/embassies', but its own section on that same back office says 'Globally across 54 embassies, there were 370k' (a count app he wrote, as of 30 Jan 2026). The entry states only 830,000 and does not note that the page's detail section gives 370k for the 54-embassy dashboard (the 830k may be a different or later population). Consider 'Zveare reports up to 830,000 ... (his detail section counts 370,000 on the 54-embassy dashboard)' or drop the figure."
- code: F14
  category: quantifier-without-source
  class: count
  entry: runs/2026-12-12/2026-12-12T0356Z-intel
  url_or_quote: "NemesIIS CVE-2026-142748 (Microsoft's observation of ARTEX exploitation, IIS2Bleed public PoC, Hudson Rock operator-workspace analysis, Huntress count 3,374, Previdian honeypot counts, Citrix CTX697427 and the canton of Neuchâtel's 2026-12-11 shutdown announcement; one combined record merging six findings)"
  summary: "(low confidence) The parenthesis now names seven items (ARTEX, IIS2Bleed PoC, Hudson Rock, Huntress, Previdian counts, Citrix, Neuchâtel) against 'six findings'. The entry's 2026-12-12T04:32:43Z section shows IIS2Bleed's public PoC and the honeypot counts are one Previdian paragraph, so six is defensible, but as written the list does not add up. Fix: merge 'IIS2Bleed public PoC' and 'Previdian honeypot counts' into one item ('Previdian's IIS2Bleed honeypot counts and public PoC') or say seven."
```

## Retro

The NCSC-CH hub post passages in the scope pointed at the hub index (neighbouring advisories) and the human URL caches no body; ncsc-csh post <id> answered all three NCSC claims in one call. A scope that named that recipe for hub URLs would save the detour.
The shard scope held no run-record rows, so every run-record statement (counts, dispositions, rationale clauses) had to be cross-read by hand against entries and the bulletin; a ledger row per run-record sentence would make that pass auditable.
