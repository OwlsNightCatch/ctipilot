**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-02T21:27:49Z · ended_at=2026-12-02T21:31:41Z · duration_seconds=232

## Verification report: 2026-12-02T2049Z-intel (iter2.s2, role post-fix)

### Deltas

- #5 (F3, Cisco date label): confirmed fixed. The raw page header reads "First Published: 2026 November 18 16:00 GMT". All eight Cisco citations and the sources[] row are labelled 2026-11-18, and the 1.6 revision of 2026-12-02 stays in the prose.
- #6 (F9, version 1.5 vs 1.6): confirmed fixed. The summary, the Exposure line and the 2026-11-26 section now say 1.6, and the 1.6 page carries each stated fact. The 2026-12-02T04:52 section still says "is at version 1.5 (interim, 2026-11-30)", which is accurate as of its own date and is followed by the newest section.
- #10 (F8, Arista no fixed release): confirmed fixed. The section now says Arista lists no fixed release as of 2026-12-02, that each resolution section "will be updated once fixed releases are available", that no DMF versions are given, and that the script is a mitigation. All of it matches the page.
- The removal of the three "Cisco offers no workaround" clauses (2026-11-19, 2026-11-26 and 2026-12-02T04:52 sections) is consistent with Cisco 1.6 ("Workarounds exist for a number of products ...") and with the run record's account. No statement against 1.6 remains in the entry.
- Veeam findings (#1 to #4, #7 to #9, #11 to #14) belong to the other shard.

### F3. Citation does not support the claim

#1 `2026-11-25/unit42-agentic-ai-attackers-web-shell-footholds` (low confidence, advisory), claim 29dc2de5de: "its detections surfaced web shells, malicious web-server commands and malicious outbound communications regardless of the agent behind them". The page says "These behaviors were surfaced in an LLM-agnostic manner", which concerns the model, while "the agent" can read as the framework. Say "regardless of the model behind them".

### F9. Surface contradiction

#2 `2026-11-25/unit42-agentic-ai-attackers-web-shell-footholds` (low confidence, advisory): the headline says "hunt 1.4 s command gaps". The new section gives Arctic Wolf's "median interval of 27 seconds" for one intrusion and the page says intervals were "frequently measured in seconds". Neither the section nor the Detection line says the cadence is not a fixed threshold. Add one sentence.

### F11. Editorial / less-is-more flags

#3 `2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce` (low confidence): the newest section's Arista paragraph has "...is a mitigation ([Arista, 2026-11-19](...)).. Arista knows of no malicious exploitation". The full stop is doubled, and the page's "not currently aware" has become an undated "knows of no" for a status that can change. Write "as of 2026-12-02, Arista says it is not aware of any malicious exploitation".

#4 `2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce`, claim 1a0489797b (low confidence): the record summary says "with a vendor script procedure for the appliances and no mitigation for CV-CUE" but omits the section's central point, that Arista lists no fixed release as of 2026-12-02 and the script is a mitigation. Add "and no fixed release yet".

#5 `2026-11-25/unit42-agentic-ai-attackers-web-shell-footholds` (low confidence): `entities` gained `tool:pentagi` and `tool:cairn-exploitation-engine`. The Arctic Wolf page names both, but neither the main analysis nor the new section does (a grep of the entry finds neither name). Name the frameworks Arctic Wolf observed in one clause or drop the two keys.

### Verdict

CLEAN (truth: 0, editorial: 0, advisory: 5; every finding is low confidence). All 19 claims in the shard are answered: the Cisco, Arista and Arctic Wolf pages were read fresh, and the ReliaQuest and Unit 42 bodies from the cache for the sourcing-note sentence. Every checked fact holds against its page (Cisco 1.6 table and revision log, Arista Resolution and Mitigation sections, Arctic Wolf's 90 commands, 27 s, six IAM users in four seconds, 16 secret modifications and the two verbatim evidence quotes).

Other checks:
- Both changelog records: `updated_at` equals the `at` of the last update record, each record has its `## Update — <at>` section, and `fields` covers every changed line.
- The Cisco label 2026-11-18 and the Arctic Wolf label 2026-12-02 match their pages. The Arista label 2026-11-19 follows the page's printed "Date: November 19, 2026" and revision 1.0 row, while the page's JSON-LD datePublished reads 2026-12-02, which I took as a CMS artifact, as the main agent's note decided.
- The run record's notes about both entries hold: three removed workaround clauses, three Arista registry keys, the multi-source change.
- No missed angle found in this shard. The Arctic Wolf post is in the store only as this update, and a dedup lookup shows no competing entry for the Arista advisory or CVE-2026-114938.

### Findings summary (machine-readable)

```yaml
- code: F11
  category: editorial-advisory
  entry: 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce
  url_or_quote: "is a mitigation ([Arista, 2026-11-19](https://www.arista.com/en/support/advisories-notices/security-advisory/25219-security-advisory-0228)).. Arista knows of no malicious exploitation"
  summary: "(low confidence) The newest section's Arista paragraph carries a doubled full stop after the third citation. 'Arista knows of no malicious exploitation' also drops the page's 'not currently aware' and carries no 'as of 2026-12-02' although the status can change. Fix the punctuation and write 'as of 2026-12-02, Arista says it is not aware of any malicious exploitation'."
- code: F11
  category: editorial-advisory
  entry: 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce
  claim_id: 1a0489797b
  url_or_quote: "Arista's Security Advisory 0228 now lists CloudVision CUE, CloudVision Appliance software, the DANZ Monitoring Fabric appliances and Multi Cloud Director as affected, with a vendor script procedure for the appliances and no mitigation for CV-CUE."
  summary: "(low confidence) The section's main Arista point is that no fixed release exists as of 2026-12-02 and the script is a mitigation (page Resolution: 'This section will be updated once fixed releases are available'). The record summary omits it, so 'a vendor script procedure for the appliances' reads as the remedy. Add 'and no fixed release yet' so the summary states what the section states."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-11-25/unit42-agentic-ai-attackers-web-shell-footholds
  claim_id: 29dc2de5de
  url_or_quote: "its detections surfaced web shells, malicious web-server commands and malicious outbound communications regardless of the agent behind them"
  summary: "(low confidence) Arctic Wolf's page says 'Arctic Wolf detections surfaced underlying malicious behaviors, including web shells, malicious web-server commands, and malicious outbound communications. These behaviors were surfaced in an LLM-agnostic manner.' The claim is about the model behind the intrusion, while 'the agent' can read as the framework (ARTEX, CyberStrikeAI, PentAGI), which the same page says its detections also tied to ARTEX-linked files. Say 'regardless of the model behind them'."
- code: F11
  category: editorial-advisory
  entry: 2026-11-25/unit42-agentic-ai-attackers-web-shell-footholds
  url_or_quote: "entities: [tool:cyberstrikeai, tool:artex, tool:pentagi, tool:cairn-exploitation-engine]"
  summary: "(low confidence) Arctic Wolf's page names ARTEX, PentAGI, CyberStrikeAI, CAIRN and Redamon as frameworks it observed, so the keys are supportable, but neither the main analysis nor the new section names PentAGI or CAIRN (a grep of the entry finds neither name). An entity page for them would list an entry that never mentions them. Add one clause naming the frameworks Arctic Wolf observed or drop the two keys."
- code: F9
  category: surface-contradiction
  entry: 2026-11-25/unit42-agentic-ai-attackers-web-shell-footholds
  url_or_quote: "headline: \"... hunt 1.4 s command gaps and ===[Title]=== headers\" versus the new section: \"In one Linux intrusion 90 distinct commands ran over two hours with a median interval of 27 seconds\""
  summary: "(low confidence) Unit 42's 1.4 s median is the entry's hunting hook (headline, title, Triage line 'the command cadence'), while Arctic Wolf's own telemetry gives a 27 s median in one intrusion and says intervals were 'frequently measured in seconds'. The section reports both figures without saying the cadence is not a fixed threshold, so a responder who hunts only 1.4 s gaps would miss it. One sentence on that (or a hedge in the Detection line) resolves it."
```

## Retro

- The Cisco and Arista extracts are long single-line tables, so claim checks needed a regex pass to strip links and print neighbouring text. A scope passage pointing at the first mention of a product (the Arista exploitation sentence pointed at the unaffected-platform list) cost a re-read.
- Change that would help: have the ledger's `passages` prefer the sentence with the clause's distinctive tokens over the first word-overlap hit. Otherwise none.
