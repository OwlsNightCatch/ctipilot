**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-06T16:44:11Z · ended_at=2026-12-06T17:02:38Z · duration_seconds=1107

## Verification report: 2026-12-06T1406Z-audit (iter4.s1, role confirmation)

### F11 Editorial / less-is-more flags

#1 · 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws · claim 74f1ab5fec · "(low confidence) update record 2026-12-06T14:51:52Z summary: "Unit 42's remark on connection pressure from HTTP/2 left on elsewhere is no longer repeated in the Defender takeaway, and the nginx 1.31.10 and 1.30.8 release date and the CERT.at translation note are left to their citations.""
  (low confidence) the second half of the record summary narrates what the edit dropped and why ("no longer repeated", "left to their citations") and states more than the "## Update" section states (the section covers only Cisco 1.9, the CSA alert and Veeam). It reads as composition rationale rather than reader-facing changelog. The Mitel record afdfc18309 ("the action points to ... and the sourcing note states ...") and the Java4Shell record d52cb75054 ("rests on the later update") narrate in the same way. Trim each to what its section states if record summaries are treated as reader-facing text.
  class: revision

#2 · 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline · claim 20a53efcd2 · "(low confidence) body Defender/Detection sentence: "because Hotfix 2 did not stop 4EverAble2Shell, 19 of the 21 compromised servers already ran it ... and N-able does not say a later hotfix fixes it"; actions[0] repeats "N-able does not say a later hotfix fixes it""
  (low confidence) literally true (N-able never names the chain) but it understates the pages the clause sits beside. N-able's own page lists "Legacy API abuse" as a category of the 2026-11-12 disclosures and says "HF3 also permanently removes access to the Legacy API", and Field Effect, cited in the same sentence, says "HF3 permanently removes the Legacy API, which closes the configuration that the 4EverAble2Shell chain relied on". Consider "N-able does not name the chain; it says Hotfix 3 permanently removes Legacy API access, which Field Effect reads as closing the configuration the chain relied on" so a reader does not take the fix as unconfirmed.
  class: fix

### Verdict

CLEAN

Coverage: no missed angle found (run record and audit report checked as shard s1: generated facts line, counts, KEV list, sub-agent figures and file claims hold on disk)
Claims: 72 in scope, 72 with a verdict row (ok 71, unreadable 1)

### Findings summary (machine-readable)

```yaml
- code: F11
  category: editorial-advisory
  class: revision
  entry: 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws
  claim_id: 74f1ab5fec
  url_or_quote: '(low confidence) update record 2026-12-06T14:51:52Z summary: "Unit 42''s remark on connection pressure from HTTP/2 left on elsewhere is no longer repeated in the Defender takeaway, and the nginx 1.31.10 and 1.30.8 release date and the CERT.at translation note are left to their citations."'
  summary: (low confidence) the second half of the record summary narrates what the edit dropped and why ("no longer repeated", "left to their citations") and states more than the "## Update" section states (the section covers only Cisco 1.9, the CSA alert and Veeam). It reads as composition rationale rather than reader-facing changelog. The Mitel record afdfc18309 ("the action points to ... and the sourcing note states ...") and the Java4Shell record d52cb75054 ("rests on the later update") narrate in the same way. Trim each to what its section states if record summaries are treated as reader-facing text.
- code: F11
  category: editorial-advisory
  class: fix
  entry: 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline
  claim_id: 20a53efcd2
  url_or_quote: '(low confidence) body Defender/Detection sentence: "because Hotfix 2 did not stop 4EverAble2Shell, 19 of the 21 compromised servers already ran it ... and N-able does not say a later hotfix fixes it"; actions[0] repeats "N-able does not say a later hotfix fixes it"'
  summary: (low confidence) literally true (N-able never names the chain) but it understates the pages the clause sits beside. N-able's own page lists "Legacy API abuse" as a category of the 2026-11-12 disclosures and says "HF3 also permanently removes access to the Legacy API", and Field Effect, cited in the same sentence, says "HF3 permanently removes the Legacy API, which closes the configuration that the 4EverAble2Shell chain relied on". Consider "N-able does not name the chain; it says Hotfix 3 permanently removes Legacy API access, which Field Effect reads as closing the configuration the chain relied on" so a reader does not take the fix as unconfirmed.
```

## Retro

The scope lists many summary claims that bundle ten or more facts across pages the scope does not cache (nginx and Java4Shell summaries); a per-fact split in the ledger would let the page grep cover them in one pass.
vBulletin forum patch note answers 403 on every rung, so claim 33275d5f17 stays unreadable on every pass; a cached copy from the fire that wrote the entry would settle it.
A page-level Last-Modified header check (APEX) is not in fetch_source; one curl -sI call replaced it.
