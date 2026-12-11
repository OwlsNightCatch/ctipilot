**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-11T06:10:06Z · ended_at=2026-12-11T06:16:51Z · duration_seconds=405

## Verification report: 2026-12-11T0355Z-intel (iter5.s2, role post-fix)

### Deltas

- 2 (PLUME summary, GTIG dates the investigations): confirmed fixed, the summary now says GTIG and Mandiant investigated between July 2025 and July 2026 and restores 'alone'; a new defect remains in the same summary sentence (the page's 'standard' before firmware upgrades and configuration resets is dropped, see findings).
- 4 and 5 (Xerox cves affected per branch): applied, the 122.xxx.036.21800 boundary matches all 16 XRX26-022 rows and the 123.xxx boundaries match XRX26-016; residual: EC81xx is bound to the 122.xxx boundary but XRX26-022 never names EC81xx (finding on both cves records).
- 6 (Xerox relabel clause): confirmed fixed, the clause cites v7 (Mitigated) and v6 (Affected) and both pages show the relabel.
- 10 (Xerox section states unauthenticated remote exploitability): confirmed fixed, the section carries 'both can be exploited by an unauthenticated remote attacker' from XRX26-022.
- 11 (Fiery schedule anchored to 2026-11-13 revision): confirmed fixed, summary and Defender takeaway anchor the 9 to 23 November dates to the v7 revision and no cited page says the patches shipped.

### F3 Citation does not support the claim

#1 · 2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart · claim 772ae693c5 · "GTIG says the actor compromised perimeter NetScaler appliances through a suspected NetScaler vulnerability it does not name, replaced the flash boot loader with the FLASHHILL bootkit, and that neither firmware upgrades nor configuration resets remove it."
  GTIG (https://cloud.google.com/blog/topics/threat-intelligence/from-edge-appliances-to-fileless-windows-residency-plume-castle-deploys-flashhill-bootkit-and-coldstart-memory-only-framework/) writes 'neither standard NetScaler firmware upgrades nor standard configuration resets (`clear ns config full`) will remove FLASHHILL' and, two bullets later, 'Perform an SDX factory reset, which clears the bootkit'. The entry attributes the unqualified claim to GTIG and drops 'standard' (a dropped hedge); fix: say standard firmware upgrades and standard configuration resets (clear ns config full) do not remove it.
  class: modality

#2 · 2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart · claim d1cf7406ad · "Its FLASHHILL bootkit survives NetScaler firmware upgrades and configuration resets"
  Same page: 'neither standard NetScaler firmware upgrades nor standard configuration resets (`clear ns config full`) will remove FLASHHILL', while an SDX factory reset 'clears the bootkit'. The summary states the survival of configuration resets without the page's 'standard' bound; fix: 'standard firmware upgrades and configuration resets'.
  class: modality

#3 · 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november · claim fd59b1180d · "Xerox AltaLink 82xx and 81xx and EC81xx on 122.xxx builds up to 122.xxx.036.21800 and on 123.xxx builds before 123.xxx.006.29800"
  The only page carrying the 122.xxx.036.21800 boundary, XRX26-022 (https://security.business.xerox.com/wp-content/uploads/2026/12/Xerox-Security-Bulletin-XRX26-022-SPAR-Release-122.xxx_.056.31800-R26-08-Fixes-PHP2Shell-.pdf), has 16 model rows (AltaLink C8130/35 to C8170, B8145/55, B8170, C8230/35 to C8270, B8245/55, B8270 and VersaLink B/C415, B/C620, B/C625, each '122.xxx.036.21800 and previous') and never names EC81xx; XRX26-016 v6 and v7 list EC81xx only with release 123.xxx.006.29800. The 122.xxx boundary is bound to a product line no cited page puts on it; fix: apply the 122.xxx clause to AltaLink 82xx and 81xx only.
  class: version

#4 · 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november · claim 0a10fc9f4e · "Xerox AltaLink 82xx and 81xx and EC81xx on 122.xxx builds up to 122.xxx.036.21800 and on 123.xxx builds before 123.xxx.006.29800"
  Same defect on the CVE-2026-109619 record: XRX26-022's 16 rows (AltaLink 81xx/82xx and VersaLink) contain no EC81xx and the bulletin text says only 'AltaLink and VersaLink multifunction printers running 122.xxx'; fix: apply the 122.xxx clause to AltaLink 82xx and 81xx only.
  class: version

#5 · 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november · claim 648ec54da1 · "(low confidence) Earlier, Xerox's revision of XRX26-016 on 2026-11-13 marked the Worldwide Ticketing Tool and the Supplies Tracker remediated by Xerox"
  (low confidence) The v6 PDF the same sentence cites (2026-11-06) already prints 'Supplies Tracker Remediated' in its Apps table; v7 only adds 'Vulnerable PHP component removed by Xerox; no customer action required' and moves it to the Remediated block, so only the Worldwide Ticketing Tool changed status ('Affected, Fix in development' in v6, 'Remediated, Fix applied by Xerox' in v7). The clause reads as if Supplies Tracker changed on 2026-11-13; fix: attribute only the Ticketing Tool status change to that revision.
  class: revision

#6 · 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november · claim d9f7023865 · "(low confidence) Revision 7 of XRX26-016 (2026-11-13) marks the Worldwide Ticketing Tool and Supplies Tracker remediated by Xerox"
  (low confidence) The record summary repeats the same revision delta: v6 already listed 'Supplies Tracker Remediated', so only the Worldwide Ticketing Tool (Affected in v6) changed in revision 7; fix: name only the Ticketing Tool, or say the Supplies Tracker was moved into the Remediated block with a no-customer-action note.
  class: revision

### Verdict

NEEDS_FIXES (truth: 4, editorial: 0, advisory: 2)

Coverage: no missed angle found (shard s2 scope only)
Claims: 46 in scope, 46 with a verdict row (F3 6, ok 40)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart
  claim_id: 772ae693c5
  url_or_quote: "GTIG says the actor compromised perimeter NetScaler appliances through a suspected NetScaler vulnerability it does not name, replaced the flash boot loader with the FLASHHILL bootkit, and that neither firmware upgrades nor configuration resets remove it."
  summary: "GTIG (https://cloud.google.com/blog/topics/threat-intelligence/from-edge-appliances-to-fileless-windows-residency-plume-castle-deploys-flashhill-bootkit-and-coldstart-memory-only-framework/) writes 'neither standard NetScaler firmware upgrades nor standard configuration resets (`clear ns config full`) will remove FLASHHILL' and, two bullets later, 'Perform an SDX factory reset, which clears the bootkit'. The entry attributes the unqualified claim to GTIG and drops 'standard' (a dropped hedge); fix: say standard firmware upgrades and standard configuration resets (clear ns config full) do not remove it."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart
  claim_id: d1cf7406ad
  url_or_quote: "Its FLASHHILL bootkit survives NetScaler firmware upgrades and configuration resets"
  summary: "Same page: 'neither standard NetScaler firmware upgrades nor standard configuration resets (`clear ns config full`) will remove FLASHHILL', while an SDX factory reset 'clears the bootkit'. The summary states the survival of configuration resets without the page's 'standard' bound; fix: 'standard firmware upgrades and configuration resets'."
- code: F3
  category: claim-not-supported
  class: version
  entry: 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november
  claim_id: fd59b1180d
  url_or_quote: "Xerox AltaLink 82xx and 81xx and EC81xx on 122.xxx builds up to 122.xxx.036.21800 and on 123.xxx builds before 123.xxx.006.29800"
  summary: "The only page carrying the 122.xxx.036.21800 boundary, XRX26-022 (https://security.business.xerox.com/wp-content/uploads/2026/12/Xerox-Security-Bulletin-XRX26-022-SPAR-Release-122.xxx_.056.31800-R26-08-Fixes-PHP2Shell-.pdf), has 16 model rows (AltaLink C8130/35 to C8170, B8145/55, B8170, C8230/35 to C8270, B8245/55, B8270 and VersaLink B/C415, B/C620, B/C625, each '122.xxx.036.21800 and previous') and never names EC81xx; XRX26-016 v6 and v7 list EC81xx only with release 123.xxx.006.29800. The 122.xxx boundary is bound to a product line no cited page puts on it; fix: apply the 122.xxx clause to AltaLink 82xx and 81xx only."
- code: F3
  category: claim-not-supported
  class: version
  entry: 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november
  claim_id: 0a10fc9f4e
  url_or_quote: "Xerox AltaLink 82xx and 81xx and EC81xx on 122.xxx builds up to 122.xxx.036.21800 and on 123.xxx builds before 123.xxx.006.29800"
  summary: "Same defect on the CVE-2026-109619 record: XRX26-022's 16 rows (AltaLink 81xx/82xx and VersaLink) contain no EC81xx and the bulletin text says only 'AltaLink and VersaLink multifunction printers running 122.xxx'; fix: apply the 122.xxx clause to AltaLink 82xx and 81xx only."
- code: F3
  category: claim-not-supported
  class: revision
  entry: 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november
  claim_id: 648ec54da1
  url_or_quote: "(low confidence) Earlier, Xerox's revision of XRX26-016 on 2026-11-13 marked the Worldwide Ticketing Tool and the Supplies Tracker remediated by Xerox"
  summary: "(low confidence) The v6 PDF the same sentence cites (2026-11-06) already prints 'Supplies Tracker Remediated' in its Apps table; v7 only adds 'Vulnerable PHP component removed by Xerox; no customer action required' and moves it to the Remediated block, so only the Worldwide Ticketing Tool changed status ('Affected, Fix in development' in v6, 'Remediated, Fix applied by Xerox' in v7). The clause reads as if Supplies Tracker changed on 2026-11-13; fix: attribute only the Ticketing Tool status change to that revision."
- code: F3
  category: claim-not-supported
  class: revision
  entry: 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november
  claim_id: d9f7023865
  url_or_quote: "(low confidence) Revision 7 of XRX26-016 (2026-11-13) marks the Worldwide Ticketing Tool and Supplies Tracker remediated by Xerox"
  summary: "(low confidence) The record summary repeats the same revision delta: v6 already listed 'Supplies Tracker Remediated', so only the Worldwide Ticketing Tool (Affected in v6) changed in revision 7; fix: name only the Ticketing Tool, or say the Supplies Tracker was moved into the Remediated block with a no-customer-action note."
```

## Retro

The Xerox PDFs are cached as JSON with a one-line text field, so --grep returns windows around a one-line body; decoding the JSON text once to a scratch file made the table and the absence checks (EC81xx, CVSS, Supplies Tracker) cheap.
A scope row per claim with the pages block worked well; a pre-decoded plain-text copy of PDF cache bodies would save the decode step.
