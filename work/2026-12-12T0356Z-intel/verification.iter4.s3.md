**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-12T05:25:33Z · ended_at=2026-12-12T05:31:40Z · duration_seconds=367

## Verification report: 2026-12-12T0356Z-intel (iter4.s3, role post-fix)

### Deltas

- 5 (Secret Blizzard summary 'targets a wide array of verticals, most prominently'): confirmed fixed, matches Microsoft's 'known for targeting a wide array of verticals, but most prominently ministries of foreign affairs, embassies, government offices, defense departments, and defense-related companies worldwide'.
- 6 (Secret Blizzard Exposure 'most prominently targeted ... known to target a wide array of verticals'): confirmed fixed, same Microsoft sentence; no new defect from the rewording.

### F3 Citation does not support the claim

#3 · 2026-12-12/secret-blizzard-microsoft-reverse-engineers-shadowwraith · claim 8556bd8695 · "the ShadowWraith backdoor, operated by Storm-2453 (moderate confidence)"
  (low confidence) Microsoft's page reads 'ShadowWraith is used by Storm-2453, who Microsoft assesses with moderate confidence is a sub-cluster of Secret Blizzard'. The moderate-confidence hedge belongs to the Storm-2453-to-Secret-Blizzard link, not to who operates ShadowWraith, and the summary's 'three .NET tools of ... Secret Blizzard' carries no hedge on that link. Reword as 'operated by Storm-2453, which Microsoft assesses with moderate confidence to be a Secret Blizzard sub-cluster' as the body already does.
  class: attribution

### F4 Unsupported / hallucinated facts

#1 · 2026-12-12/secret-blizzard-microsoft-reverse-engineers-shadowwraith · claim afa6f15223 · "the sources give no initial access path to harden"
  The entry cites Google's STOCKSTAY report (https://cloud.google.com/blog/topics/threat-intelligence/stockstay-turla-intelligence-gathering), whose section 'Deployment via Malicious RDP Files' says 'GTIG observed STOCKSTAY being deployed following successful phishing attempts using malicious RDP configuration files', and Microsoft's own guidance on the cited ShadowWraith page lists 'Utilize Windows Firewall or an enterprise firewall solution to help prevent or restrict outbound RDP connection attempts to external or public networks' and Safe Links/Safe Attachments. A cited source does give an access path, so the takeaway asserts a falsehood. Narrow it to Microsoft's report ('Microsoft's report gives no access vector') and name the Google-reported phishing with malicious RDP files for STOCKSTAY.
  class: scope

### F8 Needs more research

#2 · 2026-12-12/secret-blizzard-microsoft-reverse-engineering-shadowwraith · "**Defender takeaway:** ... hunt for the hidden-window, in-memory-compilation and WebSocket-egress behaviours above; the sources give no initial access path to harden."
  Dropped field the cited sources support: Google reports STOCKSTAY deployment through phishing emails carrying malicious RDP files (an early-2025 defence-academy lure, later a compromised diplomatic education platform), and Microsoft's guidance advises restricting outbound RDP to external networks. A Tier 2 defender can act on both (outbound RDP and .rdp attachment controls, mail detection); the entry carries neither in Exposure, Detection or the takeaway.
  class: actions

#4 · 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw · "Microsoft's revision of 2026-12-11 adds Visual Studio 2017 version 15.9, 2019 version 16.11, 2022 version 17.14, and 2026 versions 18.11 and 18.13"
  (low confidence) cves[].affected now lists Visual Studio but cves[].fixed and the body name no Visual Studio fixed build, while MSRC's affectedProduct data for CVE-2026-105519 (https://api.msrc.microsoft.com/sug/v2.0/en-US/affectedProduct filter cveNumber eq CVE-2026-105519, read fresh) gives fixed builds 15.9.87, 16.11.65, 17.14.47, 18.11.6 and 18.13.1, status fixed. The cached MSRC extract drops the Security Updates table, so the main agent should confirm on the live page before adding them to fixed.
  class: version

### Verdict

NEEDS_FIXES (truth: 1, editorial: 1, advisory: 2)

Coverage: no missed angle found (shard s3; run-record and whole-run checks belong to s1)
Claims: 37 in scope, 37 with a verdict row (F3 1, F4 1, ok 35)

### Findings summary (machine-readable)

```yaml
- code: F4
  category: hallucinated-fact
  class: scope
  entry: 2026-12-12/secret-blizzard-microsoft-reverse-engineers-shadowwraith
  claim_id: afa6f15223
  url_or_quote: "the sources give no initial access path to harden"
  summary: "The entry cites Google's STOCKSTAY report (https://cloud.google.com/blog/topics/threat-intelligence/stockstay-turla-intelligence-gathering), whose section 'Deployment via Malicious RDP Files' says 'GTIG observed STOCKSTAY being deployed following successful phishing attempts using malicious RDP configuration files', and Microsoft's own guidance on the cited ShadowWraith page lists 'Utilize Windows Firewall or an enterprise firewall solution to help prevent or restrict outbound RDP connection attempts to external or public networks' and Safe Links/Safe Attachments. A cited source does give an access path, so the takeaway asserts a falsehood. Narrow it to Microsoft's report ('Microsoft's report gives no access vector') and name the Google-reported phishing with malicious RDP files for STOCKSTAY."
- code: F8
  category: needs-more-research
  class: actions
  entry: 2026-12-12/secret-blizzard-microsoft-reverse-engineering-shadowwraith
  url_or_quote: "**Defender takeaway:** ... hunt for the hidden-window, in-memory-compilation and WebSocket-egress behaviours above; the sources give no initial access path to harden."
  summary: "Dropped field the cited sources support: Google reports STOCKSTAY deployment through phishing emails carrying malicious RDP files (an early-2025 defence-academy lure, later a compromised diplomatic education platform), and Microsoft's guidance advises restricting outbound RDP to external networks. A Tier 2 defender can act on both (outbound RDP and .rdp attachment controls, mail detection); the entry carries neither in Exposure, Detection or the takeaway."
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-12-12/secret-blizzard-microsoft-reverse-engineers-shadowwraith
  claim_id: 8556bd8695
  url_or_quote: "the ShadowWraith backdoor, operated by Storm-2453 (moderate confidence)"
  summary: "(low confidence) Microsoft's page reads 'ShadowWraith is used by Storm-2453, who Microsoft assesses with moderate confidence is a sub-cluster of Secret Blizzard'. The moderate-confidence hedge belongs to the Storm-2453-to-Secret-Blizzard link, not to who operates ShadowWraith, and the summary's 'three .NET tools of ... Secret Blizzard' carries no hedge on that link. Reword as 'operated by Storm-2453, which Microsoft assesses with moderate confidence to be a Secret Blizzard sub-cluster' as the body already does."
- code: F8
  category: needs-more-research
  class: version
  entry: 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw
  url_or_quote: "Microsoft's revision of 2026-12-11 adds Visual Studio 2017 version 15.9, 2019 version 16.11, 2022 version 17.14, and 2026 versions 18.11 and 18.13"
  summary: "(low confidence) cves[].affected now lists Visual Studio but cves[].fixed and the body name no Visual Studio fixed build, while MSRC's affectedProduct data for CVE-2026-105519 (https://api.msrc.microsoft.com/sug/v2.0/en-US/affectedProduct filter cveNumber eq CVE-2026-105519, read fresh) gives fixed builds 15.9.87, 16.11.65, 17.14.47, 18.11.6 and 18.13.1, status fixed. The cached MSRC extract drops the Security Updates table, so the main agent should confirm on the live page before adding them to fixed."
```

## Retro

The cached MSRC extract for CVE-2026-105519 drops the Security Updates table; the affectedProduct API (fetch_source.py --fresh --max-chars 400000 url ...) was needed to confirm what the advisory lists. A recipe or the table in the cached body would save two calls.
coverage_lookup.py check with an empty CVE argument prints the whole drop ledger twice; none of that was needed.
