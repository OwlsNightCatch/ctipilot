**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-02T05:51:00Z · ended_at=2026-12-02T06:04:25Z · duration_seconds=805

## Verification report — 2026-12-02T0355Z-intel (iteration 4)

Scope: the five iteration-3 deltas; every claim of the Java4Shell entry (34 ledger claims) and the PXECUTE entry (20); a seeded random quarter of the other 162 ledger claims (41, across DeadTag, Vaud, nginx2root, WP Rocket, CODESYS, HPE, Unit 42, Microsoft, Datadog); `git diff HEAD` for all six updated entries; run record. 95 verdict rows in `verification.iter4.claims.yaml`. The ledger tracks only the 2026-12-02 section of Java4Shell, so I also read every earlier Java4Shell section by hand against the pages (Calif raw HTML, Oracle, OpenJDK, Tenable, Talos, Upwind, Equixly, BACS, NCSC hub 13198, CISA via WebFetch, Cisco, Fortinet, Siemens x2, Elastic, Broadcom, PAN, Ubuntu, Debian tracker plus DSA and DLA via WebFetch, Citrix, Mitel, Keycloak, Atlassian advisory and community post, Splunk, HPE 05193). No time was spent from memory: every figure below was read on a page fetched in this iteration.

### Prior-iteration deltas (all 5 walked)

1. `entities_added` omission: the registry diff adds exactly five keys (`product:hpe-networking-central-on-premises`, `product:hpe-networking-private-5g-management-dashboard`, `product:microsoft-entra-id-governance`, `product:tianocore-edk-ii`, `tool:pplhost`) and the run record's `entities_added` lists the same five. Holds. All entity keys on the 11 entries resolve in the registry.
2. Java4Shell 2026-11-26 section: now reads "Cisco's advisory at version 1.4 (the page has since reached 1.5)". The live Cisco page is at 1.5 (Interim 2026-NOV-30) with 1.4 dated 2026-NOV-23 in its revision table, so the label is right. I cannot re-read the 1.4 state itself (the page shows only the current table; Wayback unreachable): the current page lists 26 affected products and Catalyst Center, ISE, IOS XE, IOS XR, NX-OS as not affected, which is consistent with the sentence; the 1.4 figure "about 26" and "release or date still to be determined" are as written in the 2026-11-26 run and were checked against 1.4 then. Holds.
3. Java4Shell 2026-11-21 Siemens sentence: SSA-810379 is V1.1 (2026-11-23) with "Currently no fix is available"; SSA-272816 is V1.2 with "V1.2 (2026-12-01): Added fix for Industrial Edge Management Pro V1, ... V2 and ... Virtual". The sentence names both versions and the 2026-12-01 revision and states no fix for the first and fixes for the second. Holds.
4. PXECUTE sourcing_note: the Supermicro clause is gone; what remains is provenance (score is TianoCore's; GHSA still says "Not patched currently"; PR 13302 merged 2026-10-15 per the API record and Anthropic). Holds, with one wording note (advisory finding below).
5. Run-record Single-source bullet: HPE, Unit 42, Microsoft, Datadog are `single-source`; PXECUTE is `multi-source` with three sources. Holds.

Run record: iteration 1 to 3 timestamps equal `verify.iterN.started_at/ended_at`; `entities_added`, "five new entries and six changelog records", the KEV statement (catalog 2026.11.30, newest dateAdded 2026-11-30, zero in the window) and the NCSC hub post 13279 as the only in-window hub post all hold. `check_run.py --pre-verify` re-run: 2 FAIL (residual count; run clock), both the declared mid-loop items; 5 WARN (placeholder plus four deliberate Microsoft entity overlaps); quote-literal 15 verbatim, 1 not machine-checkable (NCSC 13279, which I confirmed by hand: the hub summary reads "Active exploitation has been observed shortly after patches were released.").

Changelog contract (4c) for all six updated entries: last record carries this run's id; `updated_at` equals `at` for the four `update` records and is unchanged for the WP Rocket `improvement`; each record has a matching `## <Type> — <at>` heading; changed frontmatter lines in `git diff HEAD` are all named in `fields`; no `discovered_at`, `run_id` or path change.

### Claim-by-claim result
Java4Shell: all sections ok, including the 2026-12-02 section (Atlassian advisory version tables and the 9.2.29 / 10.2.21 gap, Siemens V1.2 fixes, Cisco 1.5, Splunk 2026-11-30 additions) and the three Calif evidence quotes (present in the raw page; the trafilatura extract drops them, the raw HTML carries them). Every `cves[]` field in `fixed` was matched to its per-vendor page. PXECUTE: all 20 ok (GHSA score box CVSS:4.0 9.5, "EDK II master as of 2026-09-14", PR 13302 merged; Google tiers, ACL types and 500-byte figure; Anthropic "take months"). Sample: 40 ok, 1 F3 (low confidence). HPE: all 21 `cves[]` scores, auth and vector values match the bulletin by script; twelve flaws at 9.0 or above and ten network no-privilege no-interaction flaws recount correctly.

### Claim does not support (F3)
#1 WP Rocket, Exposure line: "running WP Rocket 3.15 through 3.24.1 (the vendor's range; other sources say any version before 3.24.2) with either feature enabled; the endpoint is reachable without login ([Patchstack, 2026-11-27](...))". (low confidence) The Patchstack page says "versions before 3.24.2", "Authentication Required: No" and both features; it contains no "3.15". The vendor range is on https://wp-rocket.me/docs/wp-rocket-security-advisory-and-mitigation-steps-for-cve-2026-125812/ ("versions 3.15 through 3.24.1"), cited in the first paragraph. Add that citation to this clause.

### Needs more research (F8)
#2 Java4Shell, Siemens Desigo CC. (low confidence) "Siemens still lists Siveillance Control, Siveillance Control Pro and Desigo CC Advanced Reporting with no fix". SSA-810379 (fetched raw): Desigo CC Advanced Reporting V8 and V9 carry a different impact, "the attack surface is limited to authenticated users with the ability to proxy requests to the local Tomcat service", CVSS v3.1 6.6 (PR:H) against 8.1 for the Siveillance rows. The entry shows none of this, so Desigo reads as the same pre-auth exposure. One cited clause in the 2026-12-02 section fixes it.

### Editorial / less-is-more flags (advisory) (F11)
#3 PXECUTE Detection line is uncited and not marked as inferred (siblings say "From the mechanism"); the 500-byte and fragmentation figures are Google's, the hang is the GHSA impact, "no host telemetry exists" is inference. (low confidence)
#4 PXECUTE sourcing_note "so they confirm the mechanism rather than judge its reach": both writeups assess reach (Google's three tiers, Anthropic's reach section); neither assigns a score. (low confidence)
#5 Java4Shell 2026-11-19 section cites Tenable for "as of 2026-11-18 Red Hat and Ubuntu had released no fix and Debian had fixed only its unstable branch"; the live page now says Ubuntu released fixes on 2026-11-18 and Red Hat by 2026-11-19. The 2026-11-22 section supersedes it in-entry, so not wrong; "Tenable's first version said" would keep the citation true. (low confidence)

No finding on: IOCs, em dashes, workflow vocabulary, action-item discipline (no duplicate actions across the HPE, nginx2root, CODESYS and Java4Shell entries), classification codes, priority calibration (Java4Shell and WP Rocket high on exploitation attempts and a Swiss BACS/NCSC nexus; the four notable entries clear PD-11 on their own mechanics), update-versus-new decisions (no CVE or entity overlap beyond the declared Microsoft/ARTEX keys), or technique mapping.

### Missed angles (F10)
None I can name with an in-window source. The NCSC.ch hub's only in-window post (13279) is covered; the CISA KEV catalog has no addition inside the window (newest 2026-11-30, covered by prior coverage); two WebSearch sweeps for in-window KEV and BACS warnings returned nothing newer than 2026-11-17. Coverage looks complete.

### Verdict
NEEDS_FIXES (truth: 1, editorial: 1, advisory: 3)

Both non-advisory findings are low confidence and small: one clause needs a second citation and one clause needs a Siemens discriminator. Everything else in the iteration-3 remediation holds and no new defect was introduced by it.

### Findings summary (machine-readable)
See verification.iter4.findings.yaml.
