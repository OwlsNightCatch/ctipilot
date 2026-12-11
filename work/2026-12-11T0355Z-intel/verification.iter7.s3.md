**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-11T06:35:45Z · ended_at=2026-12-11T06:42:34Z · duration_seconds=409

## Verification report: 2026-12-11T0355Z-intel (iter7.s3, role post-fix)

### Deltas

- 1. Xerox CVE-2026-109618 affected string: confirmed fixed. The parenthetical now credits the 122.xxx boundaries to XRX26-022 of 2026-12-10 (its table lists '122.0xx.036.21800 and previous' for the AltaLink 81xx/82xx and VersaLink C/B415, C/B625, C/B620 rows) and the rest to XRX26-016 of 2026-11-06; neither v6 nor v7 of XRX26-016 contains '122.'.
- 2. Xerox CVE-2026-109619 affected string: confirmed fixed, same text as 1.
- 3. Xerox record summary: confirmed fixed. 'Xerox's revision of XRX26-016 dated 2026-11-13' matches the v7 PDF header 'Updated: November 13, 2026' (no revision number printed).
- 4. Xerox Defender takeaway, actions[0] and summary on SPAR 122.xxx.056.31800: confirmed fixed. XRX26-022 says the SPAR is 'for customers who want to stay on their current 122.xxx.xxx.xxx firmware release rather than upgrade to the New General Release (123.xxx.006.29800)'; the record's fields now list actions; no new defect.
- 7. NemesIIS references[] link: declined, advisory and low confidence; the Update section names CVE-2026-105519 as a separate flaw with the MSRC blog (read: 'out-of-band security update ... we are aware of active exploitation'); not re-raised.

### F4 Unsupported / hallucinated facts

#1 · 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries · claim 8f2e03b4d4 · "no second source has reported the campaign yet"
  (low confidence) Read literally the clause is false: BleepingComputer published 'Chinese hackers use ARTEX AI in automated attacks against 200 orgs' on 2026-11-02 (https://www.bleepingcomputer.com/news/security/chinese-hackers-use-artex-ai-in-automated-attacks-against-200-orgs/), naming Vapor Panda and citing CrowdStrike, and other outlets restate it. What the note presumably means is that no source independent of CrowdStrike's telemetry has corroborated the campaign. Narrow to e.g. 'no independent source has corroborated it; press coverage restates CrowdStrike's reports'. Also in the same sentence, 'transcripts recovered from an exposed ARTEX controller' is carried by the 2026-10-29 post (controller 'intermittently exposed ... ARTEX agent transcripts') but the 2026-12-10 post only says 'transcripts recovered from one ARTEX host' and does not say the host was exposed; the 'Two reports ... built on' framing spreads the exposed-controller basis to both.
  class: attribution

### Verdict

CLEAN

Coverage: no missed angle found
Claims: 43 in scope, 43 with a verdict row (F4 1, ok 42)

### Findings summary (machine-readable)

```yaml
- code: F4
  category: hallucinated-fact
  class: attribution
  entry: 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries
  claim_id: 8f2e03b4d4
  url_or_quote: "no second source has reported the campaign yet"
  summary: "(low confidence) Read literally the clause is false: BleepingComputer published 'Chinese hackers use ARTEX AI in automated attacks against 200 orgs' on 2026-11-02 (https://www.bleepingcomputer.com/news/security/chinese-hackers-use-artex-ai-in-automated-attacks-against-200-orgs/), naming Vapor Panda and citing CrowdStrike, and other outlets restate it. What the note presumably means is that no source independent of CrowdStrike's telemetry has corroborated the campaign. Narrow to e.g. 'no independent source has corroborated it; press coverage restates CrowdStrike's reports'. Also in the same sentence, 'transcripts recovered from an exposed ARTEX controller' is carried by the 2026-10-29 post (controller 'intermittently exposed ... ARTEX agent transcripts') but the 2026-12-10 post only says 'transcripts recovered from one ARTEX host' and does not say the host was exposed; the 'Two reports ... built on' framing spreads the exposed-controller basis to both."
```

## Retro

The scope listed the NemesIIS summary/rating and the Xerox/NFS titles only through frontmatter rows, so checks on techniques, KEV and supplier claims needed extra page reads outside the scope's pages block (Xerox XRX26-023, Huntress, MSRC blog); adding the pages a record-summary clause names to the pages block would save those calls.
A clause that says what no source has done ('no second source has reported') has no passage in the scope; a web search was the only check available.
