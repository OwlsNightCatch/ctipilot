**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-12T05:56:48Z · ended_at=2026-12-12T06:04:23Z · duration_seconds=455

## Verification report: 2026-12-12T0356Z-intel (iter7.s1, role post-fix)

### Deltas

- 1 (NetScaler first wave): confirmed fixed. actions[0] and the Defender takeaway now say appliances whose Gateway, AAA, load-balancing or content-switching virtual servers are reachable from the Internet go first; NCSC-CH post 13354 (read through ncsc-csh post) says 'starting with appliances whose Gateway, AAA, load balancing or content switching virtual servers are reachable from the Internet'.
- 2 (each precondition): confirmed fixed. Exposure now reads 'to test the configuration-dependent preconditions', which the bulletin supports (SVM, Console and CVE-2026-141120 rows carry access-only or no-configuration preconditions).
- 3 (entities): confirmed fixed for NetScaler (product:citrix-netscaler, -svm and -console resolve in the registry and the entry carries all three). The same defect class is open on the Magnolia entry (product:magnolia-dx-core), raised as an advisory F11.
- 4-9 (Jira, God Mode, Apache, Booba, Czech): not on this shard's entries; left to their shards.

### F4 Unsupported / hallucinated facts

#1 · runs/2026-12-12/2026-12-12T0356Z-intel · "the NetScaler CTX697390 bulletin (twelve CVEs, four critical, the per-CVE table is readable this fire, which meets the reopen condition of the 2026-12-11 drop"
  The 2026-12-11 run record (runs/2026-12-11/2026-12-11T0355Z-intel.md line 2220) states the drop as 'no exploitation or proof of concept stated, the per-CVE table unreadable. Reopen on a proof of concept, a KEV listing or exploitation reports.' None of those three occurred: the entry itself says the bulletin 'names no exploitation, proof of concept or workaround' and the four critical CVEs are 'not in KEV' (cisa-kev read this pass). Only the 'table unreadable' reason has lapsed. Fix: say the per-CVE table the earlier drop found unreadable is readable this fire, and that the reopen conditions listed in that drop (proof of concept, KEV, exploitation reports) were not met, high resting on exposure.
  class: scope

#2 · runs/2026-12-12/2026-12-12T0356Z-intel · "one combined record merging four findings"
  The run record's parenthesis names four items (Microsoft's ARTEX observation, IIS2Bleed public PoC, Hudson Rock, Huntress count 3,374), but the NemesIIS entry's 2026-12-12T04:32:43Z section and record summary also carry Previdian's honeypot counts, Citrix CTX697427 ('NetScaler ADC, Gateway and Console are not impacted') and the canton of Neuchatel's 2026-12-11 shutdown, so the record merges six findings. Fix: list all six or drop the number.
  class: count

### F11 Editorial / less-is-more flags

#3 · 2026-12-12/cve-2026-141170-magnolia-cms-unauthenticated-template · "entities: [product:magnolia-cms]"
  affected_products names 'Magnolia DX Core' and this run registered product:magnolia-dx-core (entities/registry.yaml, first_seen 2026-12-12), but no entry carries the key (coverage_lookup entity shows the registry row and no ENTRY line). Same class as the iteration-6 NetScaler entities fix: add product:magnolia-dx-core so later Magnolia coverage finds this entry.

#4 · 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical · claim c968c62e36 · "After patching, review appliance configuration and administrator accounts for changes made before the update."
  No cited page states exploitation or a compromise path for these flaws (the bulletin and NCSC-CH report none), so this post-patch compromise review is generic hardening advice that would hold for any appliance bulletin, placed in a Detection line that otherwise follows the bulletin's mechanics. Consider dropping the sentence.

### Verdict

NEEDS_FIXES (truth: 2, editorial: 0, advisory: 2)

Coverage: no missed angle found (Citrix CTX697414 and CTX697419 client privilege-escalation bulletins read: High, local, below the bar; EUVD exploited listing rows for TeamCity and PAN-OS are covered by existing entries)
Claims: 46 in scope, 46 with a verdict row (ok 46)

### Findings summary (machine-readable)

```yaml
- code: F4
  category: hallucinated-fact
  class: scope
  entry: runs/2026-12-12/2026-12-12T0356Z-intel
  url_or_quote: "the NetScaler CTX697390 bulletin (twelve CVEs, four critical, the per-CVE table is readable this fire, which meets the reopen condition of the 2026-12-11 drop"
  summary: "The 2026-12-11 run record (runs/2026-12-11/2026-12-11T0355Z-intel.md line 2220) states the drop as 'no exploitation or proof of concept stated, the per-CVE table unreadable. Reopen on a proof of concept, a KEV listing or exploitation reports.' None of those three occurred: the entry itself says the bulletin 'names no exploitation, proof of concept or workaround' and the four critical CVEs are 'not in KEV' (cisa-kev read this pass). Only the 'table unreadable' reason has lapsed. Fix: say the per-CVE table the earlier drop found unreadable is readable this fire, and that the reopen conditions listed in that drop (proof of concept, KEV, exploitation reports) were not met, high resting on exposure."
- code: F4
  category: hallucinated-fact
  class: count
  entry: runs/2026-12-12/2026-12-12T0356Z-intel
  url_or_quote: "one combined record merging four findings"
  summary: "The run record's parenthesis names four items (Microsoft's ARTEX observation, IIS2Bleed public PoC, Hudson Rock, Huntress count 3,374), but the NemesIIS entry's 2026-12-12T04:32:43Z section and record summary also carry Previdian's honeypot counts, Citrix CTX697427 ('NetScaler ADC, Gateway and Console are not impacted') and the canton of Neuchatel's 2026-12-11 shutdown, so the record merges six findings. Fix: list all six or drop the number."
- code: F11
  category: editorial-advisory
  entry: 2026-12-12/cve-2026-141170-magnolia-cms-unauthenticated-template
  url_or_quote: "entities: [product:magnolia-cms]"
  summary: "affected_products names 'Magnolia DX Core' and this run registered product:magnolia-dx-core (entities/registry.yaml, first_seen 2026-12-12), but no entry carries the key (coverage_lookup entity shows the registry row and no ENTRY line). Same class as the iteration-6 NetScaler entities fix: add product:magnolia-dx-core so later Magnolia coverage finds this entry."
- code: F11
  category: editorial-advisory
  entry: 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical
  claim_id: c968c62e36
  url_or_quote: "After patching, review appliance configuration and administrator accounts for changes made before the update."
  summary: "No cited page states exploitation or a compromise path for these flaws (the bulletin and NCSC-CH report none), so this post-patch compromise review is generic hardening advice that would hold for any appliance bulletin, placed in a Detection line that otherwise follows the bulletin's mechanics. Consider dropping the sentence."
```

## Retro

The scope walk was cheap: one Read of the scope, the cached bodies are small, one grep per page; the NCSC-CH hub post needed the ncsc-csh recipe and the brief note saved a probe.
The run record is the costly part of s1: its notes narrate dispositions and counts of other shards' entries, so each needs an entry or prior-run read; a generated list of 'drop reopened' pairs (drop line plus reopening entry) would let the verifier check them in one call.
