**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-12T05:25:33Z · ended_at=2026-12-12T05:29:37Z · duration_seconds=244

## Verification report: 2026-12-12T0356Z-intel (iter4.s4, role post-fix)

### Deltas

- 8 (God Mode Exposure, 'the applications Bayerischer Rundfunk saw parts of carry'): confirmed fixed. 20 Minuten says the BR 'hatte Einblick in Teile der Anträge' and that 'die Unterlagen' hold diplomatic and service passport numbers, entry and exit dates, mobile numbers and home addresses; no cached page ties them to one country; 'published' is gone and nothing new was introduced.
- 10 (NetScaler title, 154 chars, 'Gateway, AAA, load-balancing and datapath traffic'): confirmed fixed. CVE-2026-141111/141112/141113 map to Gateway and AAA, LB and CS, and feature datapaths in the bulletin; the title is accurate and within the 160 limit.

### F11 Editorial / less-is-more flags

#1 · 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical · "affected: "ADC and Gateway 13.1 before 13.1-64.43 and 14.1 before 14.1-73.64, configured as Gateway or AAA virtual server" / fixed: "14.1-73.64, 13.1-64.43; 14.1-73.64 FIPS, 13.1-37.296""
  cves[] CVE-2026-141111, -141112 and -141113 name the FIPS and NDcPP fixed builds (14.1-73.64 FIPS, 13.1-37.296) but their affected strings omit the FIPS builds the bulletin lists as affected ('Citrix NetScaler ADC FIPS BEFORE 14.1-73.64 FIPS', 'Citrix NetScaler ADC FIPS and NDcPP BEFORE 13.1-37.296'). Optional: add 'ADC 14.1-FIPS before 14.1-73.64 FIPS and 13.1-FIPS/NDcPP before 13.1-37.296' to each affected string so affected and fixed agree.

#2 · 2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap · "record 2026-12-12T04:35:54Z summary: "A Thurgau primary school confirmed a cyberattack to Keystone-SDA that the leak-site index ransomware.live attributes to Booba Project; the report states no entry vector, data or ransom demand.""
  The section also carries a second paragraph (the article dates the group's first activity to the end of June 2026, agreeing with Proven Data and not The Record, and lists two earlier Swiss company listings, Zynex AG on 24 July and The Dureco AG on 1 December) that the record summary does not state. Optional: add a clause naming the two earlier Swiss listings so the record states what the section states.

#3 · 2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap · "The group's profile rests on Proven Data and The Record, which differ on when it first posted victims and on the Frag link"
  (low confidence) This fire deleted the clause saying how the two differ on the Frag link. Proven Data writes 'Researchers at two security vendors have described Booba Project as a likely Frag rebrand' and rates it 'a low-confidence hypothesis'; The Record writes 'appears to be a rebrand of the Frag ransomware'. They differ in confidence, not in substance, and the note no longer says so. Optional: restore 'which Proven Data rates a low-confidence hypothesis' or drop 'and on the Frag link'.

### Verdict

CLEAN

Coverage: no missed angle found
Claims: 33 in scope, 33 with a verdict row (ok 33)

### Findings summary (machine-readable)

```yaml
- code: F11
  category: editorial-advisory
  entry: 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical
  url_or_quote: "affected: \"ADC and Gateway 13.1 before 13.1-64.43 and 14.1 before 14.1-73.64, configured as Gateway or AAA virtual server\" / fixed: \"14.1-73.64, 13.1-64.43; 14.1-73.64 FIPS, 13.1-37.296\""
  summary: "cves[] CVE-2026-141111, -141112 and -141113 name the FIPS and NDcPP fixed builds (14.1-73.64 FIPS, 13.1-37.296) but their affected strings omit the FIPS builds the bulletin lists as affected ('Citrix NetScaler ADC FIPS BEFORE 14.1-73.64 FIPS', 'Citrix NetScaler ADC FIPS and NDcPP BEFORE 13.1-37.296'). Optional: add 'ADC 14.1-FIPS before 14.1-73.64 FIPS and 13.1-FIPS/NDcPP before 13.1-37.296' to each affected string so affected and fixed agree."
- code: F11
  category: editorial-advisory
  entry: 2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap
  url_or_quote: "record 2026-12-12T04:35:54Z summary: \"A Thurgau primary school confirmed a cyberattack to Keystone-SDA that the leak-site index ransomware.live attributes to Booba Project; the report states no entry vector, data or ransom demand.\""
  summary: "The section also carries a second paragraph (the article dates the group's first activity to the end of June 2026, agreeing with Proven Data and not The Record, and lists two earlier Swiss company listings, Zynex AG on 24 July and The Dureco AG on 1 December) that the record summary does not state. Optional: add a clause naming the two earlier Swiss listings so the record states what the section states."
- code: F11
  category: editorial-advisory
  entry: 2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap
  url_or_quote: "The group's profile rests on Proven Data and The Record, which differ on when it first posted victims and on the Frag link"
  summary: "(low confidence) This fire deleted the clause saying how the two differ on the Frag link. Proven Data writes 'Researchers at two security vendors have described Booba Project as a likely Frag rebrand' and rates it 'a low-confidence hypothesis'; The Record writes 'appears to be a rebrand of the Frag ransomware'. They differ in confidence, not in substance, and the note no longer says so. Optional: restore 'which Proven Data rates a low-confidence hypothesis' or drop 'and on the Frag link'."
```

## Retro

NCSC-CH hub post 13354 had no cached body under the human URL; the ncsc-csh recipe in the brief note read it in one call.
Scope passages for the CTX697402 bulletin were attached to claims about CTX697390; reading each bulletin whole (two short pages) was cheaper than following the pointers.
None otherwise: per-page reads covered the 33 claims in a handful of calls.
