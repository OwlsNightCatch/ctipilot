**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-02T05:18:37Z · ended_at=2026-12-02T05:35:09Z · duration_seconds=992

## Verification report — 2026-12-02T0355Z-intel (iteration 2)

Scope: 5 new entries, 6 updated entries (git diff HEAD read for each), run record, claim ledger claims.iter2.yaml (216 claims, every claim walked: all 22 changed claims, all other claims of every remediated entry, and the remaining DeadTag claims; rows in verification.iter2.claims.yaml: 214 ok, 2 F3 (both low confidence), 0 unreadable). Every cited page was re-fetched live this pass (`extract`; raw HTML via `url --direct` for CERT@VDE, Siemens and Calif; `ncsc-csh post` for 13198 and 13279; `WebFetch` with the outbound-links template for the cisa.gov alert). The NCSC.ch quote the gate could not check ("Active exploitation has been observed shortly after patches were released.") is in the hub post 13279 summary field, verified by hand. Absence claims ("names no", "does not say", "states no exploitation") are checked as absence in the claims file.

### Prior-iteration deltas (all 21 walked)

1. Java4Shell Cisco: live advisory is version 1.5 ("Added a bug ID for Intersight Virtual Appliance and updated fixed release information for several products ... Interim 2026-NOV-30"); Secure Workload "4.1 (Feb 2027)", Secure Network Analytics "Patches are planned for releases 7.6.1, 7.6.0, and 7.5.3. Patch release date TBD.", "There are no workarounds", PoC known, no malicious use. Summary, Exposure line, cves[].fixed and update section are correct. Residual: citation label date (finding #2).
2. Datadog group owner: Part 2 "An attacker with the owner role over a group in an access package policy can add themselves into the group". Correct.
3. Datadog Connected Organization Administrator: "An attacker with this role in addition to a role allowing access package policy modification". Correct.
4. HPE seven: HPESBNW05189 describes seven low-privilege authenticated flaws (137287, 137288, 137290, 137297, 137298, 137301, 137303). Correct; the other counts also verified (21 CVEs, twelve 9.0 to 10.0, ten AV:N/PR:N/UI:N).
5. PXECUTE: first clause "memory-corruption ... can corrupt firmware memory" matches Anthropic; "overflows a fixed 504-byte buffer into adjacent fields on the firmware heap" matches Google. Correct.
6. Microsoft: the 20-distinct-commands-per-minute query covers PHP, Java and Node only; Apache/nginx/httpd are in the labelled-batch query. Correct.
7. Wordfence ("Publicly Published November 23, 2026", "Last Updated December 1, 2026") and WhatsApp (headed "November 2026"; THN says Monday) label caveats: acceptable.
8. PXECUTE sourcing_note: Supermicro page title "PXE Network Boot Buffer Overflow in EDK II Vulnerability, October 2026", no other date. Correct; see finding #5 for its wording.
9. Supermicro not cited inline: rebuttal accepted for sources[] (no day-level date), wording flagged (#5).
10. HPE vs Java4Shell: HPESBNW05193 (Rev 1, 2026-Nov-25) lists "COP 2.5.8.13 (ETA: TBD)"; HPESBNW05189 does not mention Java. The cross-reference sentence, source and references[] link are accurate.
11. Splunk SVD-2026-1102: Last Updated 2026-11-30; EUM Server 26.7.3, Machine Agent 26.8.1, Python Agent 26.7.3, PHP Agent 26.9.1, Apache Web Server Agent 26.9.1, Splunk Attack Analyzer "Mitigated". Correct.
12. nginx2root update: every HPESBNW05199 row verified (Status Investigating, CVSS 3.1 8.1, COP 2.5.8.13 and below / 3.0.4.4 and below TBD, P5G Dashboard 1.25.2.2 and below fixed 1.25.2.3, AOS-CX 10.17/10.18 only with gNMI on port 9339 and not default, Orchestrator 9.7.0 and above with 9.6.0 and above IPv6 only, dnf security-repo nginx update and restart, unaffected list, no exploit code known). Genuine delta on a vendor-impact roll-up entry, relevant to Aruba/HPE estates: update, not drop. The run record notes were not updated (finding #1).
13. HPE kept at notable: judged defensible (unauthenticated SSH admin via hard-coded credentials, CVSS 10.0, management plane; no exploitation claimed; body is short and says so).
14. Java4Shell actions[0]: now two linked tasks (JDK build, vendor release for bundled Java) with the rationale; acceptable.
15. WP Rocket file-name pattern: removed from Detection and the improvement section; only the entity key product:wp-media-wp-rocket contains "wp-media".
16. WP Rocket record stays `improvement`: judged acceptable (exploitation status unchanged since 2026-11-29; the delta is the vendor's affected range and feature label plus corroborating third-party signals; updated_at stays null).
17. CODESYS record summary and EPSS: summary now matches the section; EPSS null matches the store convention (249 of the 253 epss fields across the November entries are null) and the EUVD 0.97 is not FIRST.org data. Accepted.
18. PPLhost Exposure: README says "Two driverless Admin -> PPL primitives for Windows 11", "vulnerable (22621.1702) tapisrv.dll", "a 22H2 svchost.exe". Correct.
19. Vaud `single-source`: consistent with the sourcing_note (Vaud only source for the campaign; BACS corroborates the technique, names no canton). Accepted.
20. Microsoft T1570: Microsoft lists "T1570 Lateral Tool Transfer | PHP uploads to peer servers". Accepted; advisory on the rest (#7).
21. Datadog takeaway: "approvals reduce the likelihood" is Datadog's sentence; the recommendation is explicitly derived from it. Accepted.

### Claims that do not hold

#### Unsupported / hallucinated facts (F4)

- #1 F4 run record notes (`runs/2026-12-02/2026-12-02T0355Z-intel.md`): "Published 5 new entries and 5 changelog records" and "borderline-drop: ... HPE HPESBNW05199 as a separate nginx2root update (vendor-impact churn on an entry past its length bound; the Central On-Premises fact is carried in the HPE entry)". The frontmatter has `entries_updated: 6`, `updated_entry_ids` includes 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws, and that entry carries the update record at 2026-12-02T05:17:38Z with its section. The notes omit that record from the "Changelog records" bullet and still list it as dropped. Fix: six records; add the nginx2root HPESBNW05199 update to the changelog bullet; delete it from the borderline-drop bullet.

#### Citation does not support the claim (F3)

- #2 F3 (low confidence) Java4Shell: "Cisco's advisory is at version 1.5 (interim, 2026-11-30) ... ([Cisco, 2026-11-23](...))" and sources[] Cisco PSIRT date "2026-11-23". The page's change log: 1.0 Initial public release 2026-NOV-18; 1.4 2026-NOV-23; 1.5 Interim 2026-NOV-30. The label is version 1.4's date. Use 2026-11-30 or add a revised-page caveat to the publisher label.
- #3 F3 (low confidence) Datadog Exposure: "ID Governance roles (Catalog Owner, Access Package Manager, Access Package Assignment Manager, Connected Organization Administrator, Lifecycle Workflow Administrator) ... ([Datadog, 2026-11-19](Part 1))". Part 1 does not name Lifecycle Workflow Administrator; Part 2 names it as an "Entra role". Cite Part 2 or move it to the Entra plane.

### Action-item discipline (F18)

- #4 F18 (low confidence) CODESYS and Vaud `actions[0]`: each bundles three or four separable tasks and restates the Defender takeaway (quotes in the findings file). Trim to one start-now task each.

### Editorial / less-is-more flags (advisory, F11)

- #5 PXECUTE sourcing_note and headline: composition-rationale clause "it is not cited here because the page carries no day-level date", garbled "no source lists fixed builds for any vendor other than Supermicro"; headline "firmware fixes take months" drops Anthropic's "we expect" while the note itself says Supermicro already lists fixed BIOS versions. Supermicro facts verified this pass (fixed versions for X13/X14 boards, "By request" for X11).
- #6 CODESYS: name CVE-2026-127072 in the body and section (present in cves[] and in VDE-2026-116).
- #7 Microsoft techniques[]: T1567.004 and T1552.004 are mapped by the page and match behaviors the Detection paragraph describes.
- #8 Java4Shell 2026-11-21 section (edited in place): "or shut the instances down" is V1.0 Siemens wording, absent from SSA-272816 V1.1/V1.2.

### Update-contract checks (4c)

All six records: section present with matching `at`; `updated_at` equals `at` for the five `update` records and stays null for the `improvement` (WP Rocket); `fields` cover every changed frontmatter line in `git diff HEAD` (nginx2root's fields omit `body` although a section was appended, which the gate and `entry_record.py diff` accept); discovered_at, run_id and path untouched; updates[] append-only (the 2026-11-21 Java4Shell section edited in place, declared under `body`, correction verified: SSA-810379 "Currently no fix is available" for Siveillance Control, Siveillance Control Pro, Desigo CC Advanced Reporting V8/V9; SSA-272816 V1.2 "Added fix for Industrial Edge Management Pro V1, ... Pro V2 and ... Virtual"). Record summaries match their sections. Supersession: no remaining analysis statement is contradicted by a newest section except the stale clause in #8. Evidence quotes: all verified verbatim (BACS originals are exact substrings and the English is faithful; the Unit 42 quote is a contiguous substring). Style: no IOCs, no em dash outside `## <Type> — <at>` headings, no workflow vocabulary in reader-facing fields other than #5. Classification present on every entry with letters consistent with sources.json tiers (HPE A; Unit 42, Microsoft, Datadog, Google/Anthropic B). Priorities: all five new entries `notable`, no `critical`; no F16.

### Missed angles

None evidenced. KEV catalog 2026.11.30 had no in-window additions; NCSC.ch hub's newest post is 13279 (WP Rocket, covered); two web searches for in-window items returned nothing dated after early 2026 in the index, so no plausible in-window source can be named. Coverage looks complete for the critical/high signal.

### Verdict

NEEDS_FIXES (truth: 3, editorial: 1, advisory: 4)

### Findings summary (machine-readable)

See work/2026-12-02T0355Z-intel/verification.iter2.findings.yaml (8 records).
