**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-02T04:57:37Z · ended_at=2026-12-02T05:14:04Z · duration_seconds=987

## Verification report — 2026-12-02T0355Z-intel (iteration 1)

Scope: 5 new entries, 5 updated entries (git diff read for each), run record, claim ledger claims.iter1.yaml (208 claims, all walked; rows in verification.iter1.claims.yaml: 201 ok, 3 F3, 3 F4, 1 F14, 0 unreadable). Every cited page was re-fetched live this pass (extract; raw HTML for Calif, whose trafilatura extract drops the sections that carry the evidence quotes; `ncsc-csh post` for 13198 and 13279; WebFetch for the cisa.gov alert). The NCSC.ch quote the gate could not check ("Active exploitation has been observed shortly after patches were released.") is in the hub post summary, verified by hand. Absence claims ("names no actor", "states no exploitation", "does not say which credentials") are marked as absence checks in the claims file.

### Citation does not support the claim

- #1 F3 (Datadog) `2026-12-02/datadog-entra-id-governance-access-package-escalation`: "a Connected Organization Administrator can add an attacker-controlled organization to a policy" (cited to Part 2). Part 2: "An attacker with this role *in addition to* a role allowing access package policy modification could add a connected organization they have control over to ID Governance. They could then add that organization to an access package policy." The role alone adds the organization to ID Governance; the policy step needs a second role. Restore the precondition.
- #2 F3 (low confidence) PXECUTE: "CVE-2026-97631 is a heap overflow in the PXE driver ... ([Anthropic, 2026-11-30])". The Anthropic page says "network-boot driver" and "corrupt firmware memory", never "heap"; the heap detail is in the Google post, the TianoCore advisory says "DXE-phase memory". Cite Google for it or drop the word.
- #3 F3 (low confidence) Microsoft entry: "application runtimes (PHP, Java, Node, Apache, nginx) ... for 20 or more distinct command lines per host within one minute under such a runtime". Microsoft's one-minute burst query covers PHP, Java and Node only (`InitiatingProcessFileName startswith "php" or ... in~ ("java", "node")`); Apache and nginx are in the labelled-batch query only.
- #4 F3 (low confidence) citation dates: WP Rocket entry cites Wordfence as 2026-12-01; the Wordfence page shows "Publicly Published November 23, 2026" and "Last Updated December 1, 2026". DeadTag entry cites the WhatsApp Help Center as 2026-11-30; the page is headed only "November 2026" (the date comes from The Hacker News).

### Unsupported / hallucinated facts

- #5 F4 Java4Shell `2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce` (summary rewritten this run; body Exposure line): "Cisco's advisory, at version 1.4, lists Catalyst Center, IOS XE and ISE as not affected" and "Cisco's advisory (version 1.4) lists Secure Network Analytics and Secure Workload as affected". The live advisory change log reads "1.5 Added a bug ID for Intersight Virtual Appliance and updated fixed release information for several products. Affected Products Interim 2026-NOV-30". The version is stale and the fixed-release column moved (Secure Workload "4.1 (Feb 2027)", Splunk AppDynamics On-Premises Virtual Appliance "27.1.0 (TBD)", Finesse "15.0(1)SU3 (Jan 2027)"), while `cves[].fixed` still says Cisco "has no fixed release yet for Secure Network Analytics or Secure Workload". The run updated this entry on 2026-12-02 for Atlassian and Siemens but did not re-read the Cisco advisory changed on 2026-11-30. Update to 1.5, re-read the table, declare it in the record.
- #6 F4 Datadog entry body (no inline citation): "or add themself as owner of a group that a policy names". Part 2, Group owners: "An attacker with the owner role over a group in an access package policy can add themselves into the group, and then request that access package based on their new group membership." The attacker is already the owner and adds themselves as a member; the entry reverses it.
- #7 F4 (low confidence) PXECUTE sourcing_note: "Supermicro, whose page carries no date". The Supermicro page title and URL read "PXE Network Boot Buffer Overflow in EDK II Vulnerability, October 2026" (security_BIOS_Oct_2026).

### Quantifier without source

- #8 F14 HPE `2026-12-02/hpe-central-on-premises-21-cves-hard-coded-ssh-credentials`: "Six more flaws need a low-privilege login, among them an API privilege escalation to administrative access (CVE-2026-137287, 9.9)". HPESBNW05189 describes seven low-privilege authenticated flaws (CVE-2026-137287, 137288, 137290, 137297 "remote low-privilege authenticated attacker", 137298, 137301, 137303) and the entry's own cves[] marks the same seven post-auth. Six counts only the CVSS PR:L vectors. Say seven or drop the number.

### Needs more research

- #9 F8 PXECUTE: the sourcing_note concedes Supermicro lists fixed builds ("no source lists fixed builds for any vendor other than Supermicro"), but the page is not in sources[] and the body and headline say only that vendor fixes take months. The page lists fixed BIOS versions per board (for example X13SAE v 5.3a, X14SBH v 2.0). Cite https://www.supermicro.com/en/support/security_BIOS_Oct_2026 as a vendor corroboration and state that fixed builds already exist for some vendors.
- #10 F8 (low confidence) Java4Shell: Splunk SVD-2026-1102 shows "Last Updated: 2026-11-30" with new fixed AppDynamics EUM Server 26.7.3, Machine Agent 26.8.1, Python Agent 26.7.3, PHP Agent 26.9.1, Apache Web Server Agent 26.9.1 and "Splunk Attack Analyzer: Mitigated"; the entry cites Splunk as of 2026-11-18 and lists only the on-premises server components. Incomplete, not false.

### Surface contradiction

- #11 F9 HPE entry and Java4Shell entry: HPESBNW05193 (Revision 1, 2026-Nov-25, unrevised) lists "COP 2.5.8.13 (ETA: TBD)" as the Java4Shell fix; the Java4Shell 2026-11-26 section says "Central On-Premises 2.5.8 build 13 ... have no date yet"; HPESBNW05189 (2026-12-01) releases "Central On-Premises (COP) 2.5.8.13 and above". HPE does not say whether 2.5.8.13 carries the Java fix, and neither entry mentions the other. Add a `Contradiction:` or cross-reference line and a references[] link.

### Missed angles

- #12 F10 (low confidence) HPESBNW05199 downstream rows (SD-WAN Orchestrator 9.7.0 and above, ArubaOS-CX 10.17/10.18 with gNMI on port 9339, Private 5G Management Dashboard 1.25.2.2 and below) are carried nowhere; the high-priority nginx2root entry lists no HPE product and the run dropped the bulletin as "churn". Query: "HPESBNW05199 nginx2root HPE Networking SD-WAN Orchestrator AOS-CX gNMI". Otherwise coverage looks complete: KEV diff confirmed (catalog 2026.11.30, newest dateAdded 2026-11-30, no additions in window), the borderline drops read as defensible, and web searches for in-window items surfaced nothing the sources missed.

### Drop (low relevance / off-audience / duplicate)

- #13 F7 (low confidence) HPE entry: no exploitation, no PoC, management-plane interfaces; the case rests on CVSS 10.0 hard-coded SSH credentials and HPE's "Customers are strongly urged to patch". Defensible as notable under the out-of-band limb; flagged for the main agent to weigh.

### Action-item discipline

- #14 F18 (low confidence) Java4Shell actions[0]: one 170-word item with four separable tasks (JDK update, bundled-product vendor update, Atlassian internet removal, JVM-flag fallback) that restates the Defender takeaway and the update section.

### Editorial / less-is-more flags (advisory)

- #15 F11 WP Rocket: "PHP files nobody deployed, such as wp-media-*.php" and the Improvement sentence "The Hacker News relays Patchstack's filename pattern for planted files, wp-media-*.php" are a file-name indicator in reader-facing text; the directory list suffices.
- #16 F11 (low confidence) WP Rocket record typed `improvement` although it adds NCSC.ch's Actively Exploited listing and Wordfence blocking; as an improvement the entry does not re-float.
- #17 F11 CODESYS: the new section names two CVE ids and "a third flaw (7.5)" while frontmatter and the record summary name CVE-2026-127072; name it in the section. The cited EUVD record for CVE-2026-127148 carries `"epss":0.97` while the entry sets `epss: null`.
- #18 F11 PPLhost Exposure line says the source does not establish which Windows builds; the cited repository README says "Two driverless Admin -> PPL primitives for Windows 11", "vulnerable (22621.1702) tapisrv.dll" and "a 22H2 svchost.exe".
- #19 F11 Vaud: `verification: multi-source` while the sourcing_note says Vaud "is the only source for the campaign" and BACS "corroborates the technique and not the campaign".
- #20 F11 Microsoft: techniques[] omits T1570 (PHP shell uploads to peer servers, mapped by Microsoft), T1098.004, T1053.003; the page does not tie its list to individual cases, so advisory only.
- #21 F11 Datadog Defender takeaway: "and require approval on any package that delivers privileged access" is the entry's own advice, uncited; Datadog says approvals reduce likelihood and defers guidance to its next post.

### Prior-iteration deltas
None (first pass).

### Update-contract checks (4c)
All five records: section present with matching `at`, `updated_at` equals `at` for the four `update` records and stays null for the `improvement` (WP Rocket), `fields` cover every changed frontmatter line in `git diff HEAD`, discovered_at/run_id/path untouched, updates[] append-only (the 2026-11-21 Java4Shell section edited in place under `body`, correction verified: SSA-810379 "Currently no fix is available", SSA-272816 V1.2 "Added fix for Industrial Edge Management Pro V1, ..."). Record summaries match their sections except CODESYS (names CVE-2026-127072, section does not; see #17). Supersession: no remaining analysis statement contradicted by a newest section apart from #5 and #11. Evidence quotes: all new quotes verified verbatim (BACS originals are exact substrings and the English is faithful). Classification, priority, IOC and workflow-vocabulary checks: no further findings.

### Verdict

NEEDS_FIXES (truth: 8, editorial: 6, advisory: 7)

### Findings summary (machine-readable)

See work/2026-12-02T0355Z-intel/verification.iter1.findings.yaml (21 records).
