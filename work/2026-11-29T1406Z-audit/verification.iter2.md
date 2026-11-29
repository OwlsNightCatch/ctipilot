**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-11-29T15:27:38Z · ended_at=2026-11-29T15:44:32Z · duration_seconds=1014

## Verification report — 2026-11-29T1406Z-audit (iteration 2)

Scope covered: the recovered Events Booking entry (whole), this fire's diff against b198a5f8 on all 28 updated entries, the run record, `docs/audits/2026-11-29-quality-audit.md`, `tools/check_run.py`, `sources/sources.json` and `state/cves_seen.json`. Claim ledger: 127 of 192 claims have a verdict row in `verification.iter2.claims.yaml` (all 14 changed since iteration 1; every claim of the ten entries the fixes touched; a seeded random quarter, 21 of 86, of the rest). 126 ok, 1 F4. Pages were fetched this pass (extract/url/WebFetch; cisa.gov and drupal.org by WebFetch); about 60 URLs.

### Prior-iteration deltas (walked first)

- ARTEX, GT13, Xen Orchestra: `git diff b198a5f8` and `git status` show no change to the three files, and none is in `updated_entry_ids`. The audit's refutation of the ARTEX finding holds (transcript: "we can confirm that this was an AI generated cyber campaign").
- Cisco Expressway: the fetched advisory reads v1.1 (2026-NOV-23) "Updated to state that this vulnerability was added to the CISA KEV. Cisco does not have direct evidence of active exploitation." Summary, evidence quote (verbatim on the page) and the non-internal correction with its section are right; the analysis paragraph and sourcing note were left stale (finding #2).
- Danfoss: analysis now "up to and including 5.4.0" (Midnight Blue: "Affected versions: All up to and including 5.4.0"); the new section, CISA CSAF credit and Danfoss's web-server-privilege wording hold.
- Java4Shell: actions[0] no longer carries an Elastic date; Atlassian "since 2026-11-25" is on the page; Elastic, Tanzu, Splunk SVD-2026-1102 and Mitel MISA-2026-0014 rows hold.
- Events Booking: "a value submitted through its public registration form" matches the blog; the mid-November window is gone; `single-source` with an honest sourcing_note.
- PolinRider "funded by the same wallet that funded the first": SafeDep "that the same wallet funded"; 0x6e82 funded both dead drops. Holds.
- OptimJack: "consistent with" is stated as the entry's inference; the Optimizely account (01:20, 03:54, 07:51, 13:43, 22:24) and EUVD CVSS 4.0 7.1 (PR:L) hold.
- Cacti: "Attacker Eye platform", "out of cycle" and the GHSA, BleepingComputer and Hacker News claims hold, except the new attribution claim in finding #1.
- Drupal: the Correction now carries the 2026-11-27 KEV listing (CISA alert read by WebFetch; user 1 sentence on SA-CORE-2026-019 read by WebFetch).
- BabidiGhost: VRT "kan de cijfers niet bevestigen, maar het zou wel om die grootorde gaan" matches; SOCRadar's two reports and ZATAZ hold.
- Synology: `status: [patch-available]`; revisions 3 (2026-11-24) and 4 (2026-11-26) on the page.
- Counts on disk: 28 entries, 9 update, 13 correction (8 internal), 6 improvement (1 internal); in-scope high 19 of 51 at base, 21 after; new entries 7 of 32 high at base, 9 after; actions on the 32 new entries 18 empty / 14 one as filed, 16 / 15 / 1 now; G1 17 items, 4 recovered (13); G2 6 items, 1 recovered (5); G3 10 items, 1 recovered (9); verdict 27 / 20 / 4 follows because ARTEX and GT13 carried only the refuted findings; `check_run.py` comment now reads "2026-11-29 audit".

### Unsupported / hallucinated facts

#1 (F4) `2026-11-28/cacti-1-2-31-4http2root-guest-session-rce-zero-day`, Update 2026-11-29T14:42:02Z (ledger b72e3428b0): "the statement that no exploitation was reported as of 2026-11-27 was BleepingComputer's, not watchTowr's". The audit report repeats it ("The quote is not on watchTowr's page ... the no-exploitation sentence was BleepingComputer's"). The previous run's verifier read the watchTowr FAQ on 2026-11-28 and recorded, as the page's own text, "## Is 4HTTP2ROOT being exploited in the wild? As of November 27, 2026, no exploitation in the wild has been reported." (`work/2026-11-28T0355Z-intel/verification.iter2.claims.yaml`, claim 03416230f3; iter4 repeats it); both research sub-agents quoted it as watchTowr's and that run's quote-literal gate passed. The page now reads "4HTTP2ROOT is being exploited in the wild, as reported by watchTowr" and dates the capture 2026-11-27: watchTowr revised it, the old sentence was not BleepingComputer's. Fix: "watchTowr's FAQ first said no exploitation had been reported as of 2026-11-27 and now reports exploitation captured on that date", and the same in the report.

#2 (F4, low confidence) `2026-10-22/cve-2026-76466-...cisco-expressway...`, analysis paragraph 1: "Cisco's advisory was still at its initial version as of 2026-11-21 and says its PSIRT is not aware of malicious use", and sourcing_note "Cisco's advisory has not been revised to say so". The new Correction and the advisory (v1.1) disprove the present-tense clause; the record's `fields` do not name `body`. Reword in the past tense or point to the Correction.

#3 (F4, low confidence) `docs/audits/2026-11-29-quality-audit.md`, G3 list "four smaller items": `findings.G3.yaml` has 10 items, one recovered, 9 droppable; six are named, three remain (Socket, Kaspersky, GitGuardian), not four.

### Surface contradiction

#4 (F9, low confidence) `2026-11-24/babidighost-...`: the cited VRT article also reports the hacker's own count, "Hij zei dat de 30 gemeenten waarover hij data had, afkomstig waren van 1 computer", against SOCRadar and Secutec's 82; the entry carries the CCB hedge and the 82 only.

### Editorial / less-is-more flags (advisory)

#5 (F11) Drupal Correction repeats the KEV fact the 2026-11-28 Improvement carries; record summary omits the removed NCSC.ch source, the dropped opening sentence and the "is not" to "was not yet" edit.
#6 (F11) Danfoss supermarket record summary states the Reuters re-attribution that the 2026-11-29 section does not carry.
#7 (F11) Events Booking: Exposure omits the blog's third precondition (common custom-field configuration); actions[0] folds the log check and credential reset into the update task; `affected` parenthetical "(Joomla 4 to 6)" blurs the CNA range.
#8 (F11) Puppet source and citations dated 2026-11-03: the release-notes page says only "Released November 2026" (metadata 2026-11-26).
#9 (F11) MiCollab: "no source read named" became "no source named", a universal negative, under a record that says no statement changes.
#10 (F11) SoftwareOK summary and record summary say both 12.84 and 12.85 notes state "no virus was actually present"; only 12.84 does.
#11 (F11, low confidence) Java4Shell: Siemens "drops the shutdown option" is not visible on the cited page (V1.1 "Adjusted Mitigation section").
#12 (F11, low confidence) BabidiGhost Detection restates the first report's key revocation as fact beside the second report's "no key revocation".
#13 (F11, low confidence) Cisco Expressway record typed `correction` for a publisher revision (a new development).
#14 (F11) Report G1 narrative list omits the PHP 8.5.13 / SA-26:22 tail and names three rows not among the 17 items; the count 13 holds.

### Whole-run checks (no finding)

- Events Booking read whole against mySites.guru (blog and CVE record) and the JoomDonation changelog: mechanism, CNA score and `attacked` flag, 1.0.0 to 5.11.0, 4.9.7 for Joomla 3, 2026-11-24 exploitation, July fixes, CAPTCHA and Super User guidance, evidence quotes verbatim, `single-source`, `notable`, B/2. No IOCs, no em dash, no pipeline vocabulary in reader text.
- The other 18 diffs read against their sources: Rejetto (GreyNoise behaviours), Claroty Danfoss (CISA alert lists CVE-2023-25914, -25915 and CVE-2025-41450), PAN-OS (advisory states PA/VM-Series and Panorama; management web interface), Brotli (Cisco v1.15 table), Puppet, MiCollab, PHP (GHSA-g3vh: incomplete fix for CVE-2026-109619, PHP 8.3 and later), vCenter (VMSA-2026-0009 matrix), GL.iNet (notice revised 2026-11-23 and 2026-11-26, firmware minimums 4.3.31 to 4.11.2, RemoteToHome 51 routers), F5 (Hacker News: advisory "not vulnerable", CVE record "affected" for CNF), Symantec, Splunk (CVE-2026-131196, 7.5, no mitigation), VMSA-2026-0011 (Rapid7 validated public PoC, LDAP), Juniper, SEPPmail (all eleven EUVD scores match; CVE-2026-124839 authenticated plus reboot; CVE-2026-124843 token forgery), nfs2root (EUVD-2026-130020, 9.8, 2026-11-28), SoftwareOK, SAP (Handelsblatt names "Project Granite" from company circles; BleepingComputer: SAP did not say whether customers should act), NoMachine (CSIRT Italia: second hidden task, 7zr.exe).
- `state/cves_seen.json`: two added, 30 `last_seen` bumps. `sources.json`: eset, two promotions, two notes. Seven intel fires 1.4 to 4.9 h, residual counts 1, 2, 2, 5, 2, 5, 0; `check_run.py` comment and the new orphaned-source WARN with its test are as described.
- Priority changes: Cacti (exploited per watchTowr, GHSA path on the default Normal User set) and BabidiGhost (Swiss sweep 2026-11-21 to 25, municipal data) clear the high bar on the sources read.

Missed angles: coverage looks complete for critical and high signal; the re-sweep lists, the KEV window (18 additions, all covered) and a fresh KEV search surface nothing further.

### Verdict

NEEDS_FIXES (truth: 3, editorial: 1, advisory: 10)

### Findings summary (machine-readable)

See `work/2026-11-29T1406Z-audit/verification.iter2.findings.yaml` (14 records).
