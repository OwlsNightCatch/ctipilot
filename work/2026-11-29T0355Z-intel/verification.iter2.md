**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-11-29T05:07:02Z · ended_at=2026-11-29T05:21:27Z · duration_seconds=865

## Verification report — 2026-11-29T0355Z-intel (iteration 2)

Scope: post-fix pass. 4 new entries, 2 updated entries (whole file plus `git diff HEAD`), run record, registry diff. Claim ledger `claims.iter2.yaml`: 113/113 claims decided (103 ok, 3 unreadable, 7 flagged: 5 F3, 1 F4, 1 F14; `tools/claim_ledger.py --coverage 2` reports 113/113 answered). Rows in `verification.iter2.claims.yaml`. Every Siemens advisory was read as raw HTML (`url --direct`), the CSIRT Italia CVE table from raw HTML (81 ids, 51 PoC, 38 exploitation, 2011 to 2026), Siemens CSAF tracking read for status (interim), CNA records via cveawg. Not readable on any rung: the two lore.kernel.org pages (Anubis 403 on WebFetch, PoW challenge on extract/msgid.link); three claims rest on them (`6c2d56f937`, `9fec4842f7`, `cb45aff710`) and are marked `unreadable`; their content matches the CNA record, the Debian tracker description, OpenSec and watchTowr read this iteration.

### Prior-iteration deltas (all 24 iteration-1 findings checked against the source)
Correct and clean: Apple per-device citations (149715, 149718, 149722, 149724, 149721 each carry the Brotli entry and the stated version); ENISA record date 2026-11-28 (EUVD `dateUpdated` Nov 28, 2026) in body and sources[]; Debian wording (bookworm 6.12 backport `6.12.117-1~deb12u1`; trixie 6.12.117-1, forky 7.3.5-1, sid 7.3.6-1 fixed); UMC IIS rule dropped and attributed to PCS neo only (SSA-242944 V1.2); "none with a fix" (28 of 28 rows); SSA-242944 vs SSA-678870 revision wording separated; actions[0] reads V3.20.17.1; Brotli takeaway clause restored (see F3 #4 for its citation gap); title and summary shortened; the 2026-11-29 section no longer refers to the 2026-11-12 section; seven product keys in entities[] with `entities` in fields; Booba "hit" wording, Malwarebytes phrase removed, route statement and Proven Data checklist match the page ("Enforce phishing-resistant MFA on all remote access", "Take RDP off the internet"), `single-source` set; CSIRT Italia clause split and each half matches (`Nei casi osservati direttamente` / `Durante le campagne osservate`); NoMachine rewritten (payload sentence matches AR11X01397, file name removed, websocket sentence cited, `routine`); WP Rocket "CVSS 3.1" dropped, Exposure reworded, sourcing_note cut to two sentences.
Not fully remediated: WP Rocket finding #11 (several-operators binding) was fixed in the body only; the summary still ties it to 2026-11-26 (F3 #1). Declined with a stated reason and accepted: CSIRT Italia `cves[]` stays empty (the takeaway now says the table lives only on the bulletin page).
New defects introduced by the remediation: none beyond the items below (the LPE9400 name and the Apple TV date label predate it).

### Citation does not support the claim
- #1 `2026-11-29/wp-rocket-…` summary: "Patchstack saw the first attempt on 2026-11-25 and automated campaigns from several operators on 2026-11-26". Patchstack: "Within a day the activity had turned into automated campaigns, with tens of thousands of blocked attempts on November 26 alone"; "Several independent operators are active" is undated. Reword the summary as the body now does.
- #4 `2026-11-07/cve-2026-111497-…` takeaway: "Where Siemens has no fix, disable Brotli at the application or proxy layer (SICAM PAS CC and SICAM SCC, WinCC V7/V8, WinCC Unified, PCS neo …); for Teamcenter … ([Siemens, SSA-678870])". Only SSA-678870 is cited; it carries the Teamcenter/Opcenter knowledge-base mitigation and the HyperLynx/PADS/Xpedition firewall block, not the application or proxy-layer instruction for SICAM/WinCC/PCS neo (SSA-045512, SSA-242944). Add those citations.
- #5 (low confidence) same entry, body para 1: "neither it nor SSA-242944 addresses exploitation" is cited to SSA-678870 only. Fact verified on both pages; add the SSA-242944 citation.
- #6 (low confidence) same entry, takeaway: "install the 2026-11-09 Apple releases on … Apple TV ([Apple, 2026-11-13])"; tvOS 27.2.1 reads "Released November 13, 2026".
- #7 (low confidence) `2026-11-29/nomachine-…` Detection: "egress from that interpreter over a websocket to a CDN host". SU11X00294: "Network traffic analysis reports connections to/from <host> and websocket wss://<host>/api/git"; no process is named.
- #8 (low confidence) `2026-11-29/booba-…` summary: "the encryption came from a host on the plant side". ThreatDown: the attack "was staged and launched" on the plant side; encryption "was coming from another computer on the same network that had never had our agent installed". The body states it correctly.
- #9 (low confidence) Brotli entry 2026-11-12 section: "V3.20 P17.1"; SSA-242944 V1.2 reads "V3.20.17.1". V1.0 wording not readable now; normalise or leave as history.

### Unsupported / hallucinated facts
- #2 Brotli `affected_products`: "Siemens SCALANCE LPE9400" (also in the record summary and registry key `product:siemens-scalance-lpe9400`). SSA-242944 names LPE9403, LPE9413, LPE9423, LPE9433 and the family "SCALANCE LPE9000"; "LPE9400" is on no page.
- #3 Run record notes: "the entry's sourcing note states both" (WP Rocket CWE-22 vs RCE) is false after remediation; "main analysis cut to 533 words (limit 550)" is stale (about 508 words, 511 per the remediation log); `entities_added` lists 7 keys, the registry diff adds 15 (missing product:debian-gnu-linux, product:mitel-interaction-recording, product:siemens-intralog-wms-kronos, product:siemens-scalance-lpe9400, product:siemens-simatic-pcs-neo, product:siemens-sinec-ins, product:siemens-sinema-remote-connect, product:siemens-sitop-manager).

### Quantifier without source
- #10 (low confidence) Brotli "SSA-678870 lists 28 software products": 28 affected rows, four of them Teamcenter versions (25 distinct products); the page states no count.

### Editorial / less-is-more flags (advisory)
- #11 (low confidence) Booba body names the ".booba" extension (file-name indicator).
- #12 Brotli sourcing_note: two very long sentences with reading narration ("were not read"); two provenance sentences suffice.
- #13 (low confidence) Brotli headline no longer says CISA lists the flaw as exploited.
- #14 (low confidence) `state/cves_seen.json` title for CVE-2026-125812 still carries "CVSS 3.1".
- #15 (low confidence) NFS2ROOT: `product:debian-gnu-linux` registered, no entry links it (entities[] unchanged).

### Checked and clean (no finding)
Every `evidence[]` quote is a literal substring of the fetched page (Siemens history text, Cisco, Mitel, OpenSec, watchTowr, ThreatDown, Proven Data, Patchstack, WP Rocket changelog, NoMachine, both Italian originals verbatim). Cisco v1.15 final, Mitel rev 7.0 (rates 8.1), SSA-045512 V1.3, SSA-443410 V1.2, Red Hat RHSA ids and dates, Debian DLA-4942-1, Ubuntu 25 November update, ENISA versions, CVSS values (Siemens 9.8, Red Hat 9.4, CNA 9.8, Patchstack 9.8), changelog date 2026-11-19, WP Rocket CNA assigner Patchstack. Changelog contract (4c) holds for both updated entries: records last `at` equal `updated_at`, sections match, fields cover the diff, no silent edits. No em dash, no workflow vocabulary, no IOC beyond #11. Priorities (WP Rocket high, others notable/routine) and classification blocks are consistent with the sources. Coverage: a quiet weekend window; one search for in-window items found nothing newer than the run's coverage; no missed angle evidenced.

### Verdict
NEEDS_FIXES (truth: 10, editorial: 0, advisory: 5)

### Findings summary (machine-readable)
See `work/2026-11-29T0355Z-intel/verification.iter2.findings.yaml` (15 records).
