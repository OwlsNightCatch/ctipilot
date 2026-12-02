**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-02T05:37:06Z · ended_at=2026-12-02T05:50:19Z · duration_seconds=793

## Verification report — 2026-12-02T0355Z-intel (iteration 3)

Scope: 5 new entries, 6 updated entries (git diff HEAD read for each), run record, claim ledger claims.iter3.yaml (216 claims). Rows written in verification.iter3.claims.yaml: 160 (all 8 changed claims; every claim of the six entries remediated this iteration, i.e. Java4Shell 34, Datadog 16, CODESYS 24, Vaud 23, PXECUTE 20, Microsoft 13; every DeadTag and nginx2root claim; plus a seeded random sample of 22 of the 78 remaining WP Rocket, HPE and PPLhost claims; the other claims of those three entries were also read against their pages in the entry walk). Verdict rows: 160 ok, 0 F3, 0 F4 claim-level, 0 unreadable. Every cited page was fetched live this pass (`extract`; raw HTML via `url --direct` for CERT@VDE 116/169/170/171, Calif, SSA-272816, SSA-810379 and the GHSA score box; `ncsc-csh post` for 13198 and 13279; `WebFetch` with the outbound-links template for the cisa.gov alert, which returned the verbatim "CISA strongly urges organizations to immediately patch the recently disclosed Oracle Java vulnerability"). The gate (`check_run.py --pre-verify`) was re-run: 56 pass, 5 warn (placeholder plus four deliberate Microsoft entity-overlap prompts), 2 fail (the two mid-loop items named in the spawn message). The one machine-uncheckable quote (NCSC.ch 13279) is verbatim in the hub post's summary field.

### Prior-iteration deltas (all 8 walked)

1. Run-record notes: now say six records, name the nginx2root update in the changelog bullet and no longer list it as a borderline drop. Holds (see finding #1 for a separate `entities_added` omission).
2. Java4Shell Cisco label: live advisory is version 1.5 (Interim 2026-NOV-30; 1.4 Interim 2026-NOV-23); sources[] date and every inline Cisco citation read 2026-11-30 and no "Cisco, 2026-11-23" remains. The relabel leaves the 2026-11-26 section describing version 1.4 under a 1.5 date (advisory, finding #2).
3. Datadog Exposure: Part 2 lists "Entra role: Lifecycle Workflow Administrator"; the entry now names it as an Entra role and cites Part 2; the four ID Governance roles are all in Part 2. Correct.
4. CODESYS and Vaud actions[0]: CODESYS action is two linked start-now tasks (restrict the two services, update Windows and RTE builds) with a one-clause rationale; Vaud action is unchanged from its published wording (git diff shows no change). Accepted.
5. PXECUTE: sourcing_note is now provenance only; headline "fixes expected to take months" matches Anthropic ("we expect this process to take months"). The Supermicro clause remains uncited (advisory, finding #4).
6. CODESYS: CVE-2026-127072 is named in the body, the section and cves[]; VDE-2026-116 shows it as CWE-191 integer underflow giving an out-of-bounds read that discloses process memory, CVSS 3.1 7.5; no mitigation listed for it. Correct.
7. Microsoft techniques[]: T1567.004 ("Posts to webhook and notification services") and T1552.004 ("Key-file targeting") are in the page's ATT&CK list and match the Detection paragraph. Correct.
8. Java4Shell 2026-11-21 section: "or shut the instances down" is gone; SSA-272816 V1.2 mitigation reads "Block direct internet access to IEM Pro / IEM Virtual". Correct (wording nit in finding #3).

### Claims that do not hold

#### Unsupported / hallucinated facts (F4)

- #1 F4 run record frontmatter `entities_added`: "['tool:pplhost', 'product:hpe-networking-central-on-premises', 'product:microsoft-entra-id-governance', 'product:tianocore-edk-ii']". `git diff HEAD -- entities/registry.yaml` adds five keys; the fifth, `product:hpe-networking-private-5g-management-dashboard`, came with the nginx2root update (it is in that entry's entities[] and affected_products[]). Fix: add it to `entities_added`.

### Editorial / less-is-more flags (advisory, F11)

- #2 (low confidence) Java4Shell 2026-11-26 section: "Cisco's advisory now reads version 1.4: ... about 26 other products are listed as affected with the release or date still to be determined ... ([Cisco, 2026-11-30])". 2026-11-30 is version 1.5's date; the live table now gives dates for several of those products (Smart PHY 27.1 Mar 2027, Finesse 15.0(1)SU3 Jan 2027, Cisco IQ v1.3.2 Dec 2027). Add "as of version 1.4; the page is now at 1.5" or drop the TBD clause.
- #3 (low confidence) Java4Shell 2026-11-21 section: "as of the revision of 2026-12-01, lists no fix for the first and fixes for the second": only SSA-272816 was revised on 2026-12-01; SSA-810379 is V1.1 of 2026-11-23. Name the two advisories and versions.
- #4 (low confidence) PXECUTE sourcing_note: "Supermicro's advisory, dated only by its title (October 2026), lists fixed BIOS versions for many of its boards." Verified true on https://www.supermicro.com/en/support/security_BIOS_Oct_2026 this pass, but no URL appears in the entry; add it as a corroborating source with a month-level caveat or drop the clause.
- #5 (low confidence) Run-record notes: "Single-source: all five new entries (... PXECUTE rests on TianoCore, Google and Anthropic and is multi-source ...)": PXECUTE carries `verification: multi-source`; the lead sentence contradicts its own parenthetical.

### Update-contract checks (4c)

All six records: section present with matching `at`; `updated_at` equals `at` for the five `update` records and stays null for the WP Rocket `improvement`; `fields` cover every changed frontmatter line in `git diff HEAD` (nginx2root's fields omit `body` although a section was appended, which the gate accepts); discovered_at, run_id and path untouched; updates[] append-only. The Java4Shell record declares `body` for the in-place edits of the 2026-11-21 section and the Cisco relabel across earlier sections; the corrected statement is right (SSA-810379 V1.1 "Currently no fix is available" for Siveillance Control, Control Pro, Desigo CC Advanced Reporting V8 and V9; SSA-272816 V1.2 fixes for IEM Pro V1 V1.15.21, Pro V2 V2.3.3, Virtual V3.0.3). Record summaries match their sections. Supersession: no analysis statement is contradicted by a newest section; the DeadTag update is the same finding because The Hacker News ties the WhatsApp notice to Coruna/DarkSword and names DeadTag in the same article. WP Rocket stays an `improvement` (accepted in iterations 1 and 2).

### Truth walk summary

Java4Shell: Atlassian advisory (affected/fixed tables, "Confluence 9.2.29 and 10.2.21 appear in neither list", Cloud not affected, "Remove your instance from the internet ... if possible"), Community post (UseAVX=2 plus IgnoreUnrecognizedVMOptions; "We have now released all fixed versions"; Confluence 11.1.0 still "coming December 1" on the advisory), Cisco 1.5 (Secure Workload 4.1 Feb 2027; SNA 7.6.1/7.6.0/7.5.3 TBD; no workarounds; PoC known, no malicious use), Splunk (last updated 2026-11-30; EUM 26.7.3, Machine 26.8.1, Python 26.7.3, PHP 26.9.1, Apache 26.9.1; Attack Analyzer Mitigated), Siemens, Elastic, Broadcom, Mitel, HPE 5193, Oracle, OpenJDK, Calif, Tenable, Talos, Upwind, Equixly, Fortinet, BACS, NCSC.ch 13198, CISA all hold. CODESYS: VDE-2026-116/169/170/171 and EUVD (CVSS 4.0 9.3) hold; CVSS vectors, 16 products, WebSocketSupportDisabled=1 scope hold. Datadog Parts 1 and 2 hold. Vaud, BACS week 48, Microsoft Learn, Cloudflare hold; originals in the BACS evidence quotes are exact substrings. PXECUTE: Anthropic, Google, GHSA (CVSS 9.5 in the score box; "Affected versions EDK II master as of 2026-09-14; Patched versions Not patched currently") hold. Microsoft blog (task-ID pattern, 7 minutes/13 minutes, relay, ARTEX "Hounded", hunting recipes, ATT&CK ids) holds; no IOCs in the entry. DeadTag WhatsApp/THN, Report URI (660+ domains, keychain, iOS ranges) hold. nginx2root HPESBNW05199 rows hold (CVSS 3.1 8.1, gNMI port 9339 not default, P5G 1.25.2.3, Orchestrator dnf update). WP Rocket vendor advisory range 3.15 through 3.24.1, Wordfence (24,036 blocked attacks; "< 3.24.2"), NCSC.ch 13279, THN hold. HPE 5189 (21 CVEs, twelve at 9.0 to 10.0, seven low-privilege) and Unit 42/PPLhost hold.

Style: no IOCs, no em dash outside `## <Type> — <at>` headings, no workflow vocabulary in reader-facing fields; classification present with letters consistent with source tiers; priorities calibrated (no critical; Java4Shell and Vaud and WP Rocket high; HPE kept notable and judged defensible on its own mechanics, unauthenticated SSH administration through hard-coded credentials at CVSS 10.0, no exploitation claimed).

### Missed angles

None evidenced. KEV catalog has no in-window additions (kev-window.txt); NCSC.ch hub's newest post is 13279 (WP Rocket, covered); a web search for December 2026 exploited-vulnerability items returned nothing dated in the window. Coverage looks complete for the critical/high signal.

### Verdict

NEEDS_FIXES (truth: 1, editorial: 0, advisory: 4)

### Findings summary (machine-readable)

See work/2026-12-02T0355Z-intel/verification.iter3.findings.yaml (5 records).
