**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-11-29T04:44:18Z · ended_at=2026-11-29T05:03:11Z · duration_seconds=1133

## Verification report — 2026-11-29T0355Z-intel (iteration 1)

Scope: 4 new entries, 2 updated entries (full text plus `git diff HEAD`), run record. Claim ledger `claims.iter1.yaml`: 111/111 claims decided (96 ok, 9 F3, 3 F4, 2 F5, 1 F14); `tools/claim_ledger.py --coverage 1` reports 111/111 answered. Rows in `verification.iter1.claims.yaml`. No deltas block (first pass). Transport notes: lore.kernel.org and git.kernel.org sit behind Anubis (extract, `url --direct`, WebFetch 403); the NFS2ROOT claims tied to the lore announce and the linux-nfs patch were decided on the kernel CNA record (cveawg, same text and version ranges), OpenSec's timeline and the GitHub mirror of the fix commit (dated 2026-08-17), and are marked ok on that basis. CISA KEV read with `cisa-kev` (CVE-2026-111497 added 2026-10-27; CVE-2026-125812 and CVE-2026-99362 not listed); the CISA alert page and the Debian LTS message were read with WebFetch (summariser; load-bearing facts matched the tracker and KEV JSON).

### Citation does not support the claim (F3)
- #1 `2026-11-07/cve-2026-111497-…` Defender takeaway: "install the 2026-11-09 Apple releases on managed iPhones, iPads, Macs, Apple Watches and Vision Pro ([Apple, 2026-11-09](…/149715))". 149715 is the iOS/iPadOS 27.2.1 note only; Mac, Watch and Vision Pro notes are 149718/149719/149720, 149722, 149724 (this run's diff removed the per-device citations).
- #2 `2026-11-27/cve-2026-99362-…` "ENISA's record, last updated on 2026-11-23" (and sources[] date 2026-11-23). EUVD-2026-130020 now reads dateUpdated "Nov 28, 2026, 10:04:33 PM"; kernel CNA record dateUpdated 2026-11-28T22:04:33Z. Stale before this update ran.
- #3 `2026-11-27/cve-2026-99362-…` Update section: "its tracker lists the 6.12 backport kernel for bookworm, trixie, forky and sid as fixed". Tracker: linux-6.12 bookworm 6.12.117-1~deb12u1; trixie 6.12.117-1; forky 7.3.5-1; sid 7.3.6-1. Forky and sid are 7.3 kernels.
- #4 (low confidence) Brotli summary: "in advisories of 2026-11-10 revised on 2026-11-24 … plus 28 software products". SSA-678870 is V1.0, last update 2026-11-10, never revised.
- #5 (low confidence) Booba title/summary: "encrypted a US East Coast water plant's network". ThreatDown: "Ransomware hit an East Coast water treatment plant"; plant side "went offline temporarily"; "no forensic access to the plant's systems". No statement that the plant network was encrypted.
- #6 (low confidence) Booba body: "ThreatDown, the managed-detection arm of Malwarebytes". Not on the cited page.
- #7 (low confidence) Brotli actions[0]: "V3.20 P17.1"; SSA-242944 V1.2 says "V3.20.17.1" (this run changed cves[] to V3.20.17.1 but not actions[0]).
- #8 (low confidence) CSIRT Italia body: "In the cases it observed directly … and agents writing malicious code in real time"; the real-time code sentence belongs to "Durante le campagne osservate", not "Nei casi osservati direttamente".
- #9 (low confidence) WP Rocket summary: "automated campaigns from several operators on 2026-11-26"; the multi-operator statement is undated in Patchstack.

### Unsupported / hallucinated facts (F4)
- #10 Brotli `cves[CVE-2026-111497].fixed`: "(SSA-242944 products: Brotli disabled at the application or proxy layer and an IIS request-filtering rule on UMC; …". SSA-242944 V1.2: UMC "Update to V2.15.4.1 or later version" only; the IIS rule exists only under SIMATIC PCS neo (the entry's own 2026-11-29 section and actions[1] say so). Supersession (4c-h) defect inside a field the record names.
- #11 Booba: "No source describes an entry route, so there is no earlier signal to hunt for." and "With no known entry route there is no patch or configuration change to make for this group." Proven Data: "A security researcher has reported exposed RDP and phishing as entry routes and, in at least one case, fileless execution through an interactive PowerShell session on a host with no EDR agent … not treated as established"; its checklist for this group recommends taking RDP off the internet and phishing-resistant MFA. Title "no entry route is public" needs the same hedge.

### Quantifier without source (F14)
- #12 Brotli body and summary: "28 software products … nearly all with no fix". SSA-678870: 28 of 28 rows read "Currently no fix is available"; the entry's own 2026-11-12 section says none has a fix.

### Claims missing inline citation (F5)
- #13 WP Rocket Exposure: "The plugin version and the state of the two features show on the site itself, so a quick inventory of hosted sites answers who is in scope." No source; feature state is a settings value.
- #14 (low confidence) WP Rocket "CVSS 3.1" and the CWE-22 note come from the CVE record only (cveawg: cvssV3_1 9.8, CWE-22); Patchstack article and database page say "CVSS 9.8" with no version.
- #15 (low confidence) NoMachine Detection first sentence (websocket egress to a CDN host) is uncited; only SU11X00294/AR11X01397 carry it.

### Needs more research (F8)
- #16 (low confidence) Brotli: the 533-word cut dropped the Teamcenter/Opcenter/Process Preparation X knowledge-base mitigations and the HyperLynx/PADS/Xpedition firewall block (SSA-678870 supports both) from the takeaway while the headline names Teamcenter and Opcenter as unfixed.
- #17 (low confidence) CSIRT Italia: `cves: []` although the table is the actionable core (81 ids verified on the raw table: 38 exploitation "Presente", 51 PoC, 2011 to 2026).
- #18 (low confidence) NoMachine: payload capability omitted (AR11X01397: remote-access tool, administrator command execution, file access, screen view, lateral use).

### Single-source items missing flag (F12)
- #19 (low confidence) Booba `verification: multi-source`: the incident rests on ThreatDown alone; Proven Data and The Record predate it and cover only the group profile.

### Drop (F7)
- #20 (low confidence) NoMachine Personal Edition: borderline relevance (free personal-use edition, window closed nine days ago, vendor says remediated, no actor or Swiss nexus); at `routine` it carries four labelled lines. Keep very short or drop.

### Editorial / less-is-more flags (advisory, F11)
- #21 Brotli title (~120 words) and summary (~330 words) are changelog dumps.
- #22 Brotli 2026-11-29 section: "which the 2026-11-12 section lists as having no fix" is self-referential narration.
- #23 (low confidence) Brotli `entities[]` not extended for seven product keys registered this run (PCS neo, SINEC INS, SITOP Manager, SCALANCE LPE9400, SINEMA Remote Connect, INTRALOG WMS Kronos, Mitel Interaction Recording).
- #24 WP Rocket `sourcing_note` is four sentences and carries the CWE-22 versus RCE note.
- #25 (low confidence) NoMachine body names the installer file name (file-name indicator).

### Considered, no finding
- WP Rocket priority `high` and single-source framing: Patchstack is the CNA and first-hand observer; unauthenticated RCE under reported mass exploitation in a plugin with a very large install base, fix is an update inside 7 days, post-patch compromise check is stated, and the entry says plainly that exploitation rests on Patchstack alone and the CVE is not on KEV. Not a `critical`, and no `high` disqualifier applies (the flaw is exploited, so the "unexploited non-default" disqualifier does not). Recency: article 2026-11-27T13:48 is ~12 h before the window start; CVE record published 2026-11-25T12:09Z; store and `cves_seen` carried nothing; first coverage of a live exploited flaw, flagged in the run record. Acceptable.
- Update-vs-new: no new entry duplicates store coverage (grep of entries and registry for Booba, NoMachine, WP Rocket, PentAGI, DeepSeek Harness, the ACN bulletin found only this run's files; PentAGI appears in the 2026-10-22 ARTEX entry as text only). CSIRT Italia entry declares seven references and is a distinct national-authority account.
- Quotes: all 11 evidence quotes (plus the NFS2ROOT and Brotli ones) are contiguous on their pages; the two CSIRT Italia originals match the Italian text and the translations are faithful.
- Style: no em dash outside headings, no IOC, no pipeline vocabulary in reader-facing text.
- Run record notes: 533-word figure, 81/51/38/2011-2026 table counts, 4 published / 2 updated, prior run publish status ok all hold.
- Missed angles: weekend window, KEV diff empty, BACS/hot-topics searches show nothing newer than 2026-11-10; the borderline drops (SonicWall nginx2root table, Inception, MIOU, coding-agent guardrails, Bulgaria, PolinRider, DIGIT) are defensible. Coverage looks complete.

### Verdict
NEEDS_FIXES (truth: 12, editorial: 8, advisory: 5)

### Findings summary (machine-readable)
See `work/2026-11-29T0355Z-intel/verification.iter1.findings.yaml` (25 records).
