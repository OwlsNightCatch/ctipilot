**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-11-29T16:25:43Z · ended_at=2026-11-29T16:49:56Z · duration_seconds=1453

## Verification report — 2026-11-29T1406Z-audit (iteration 5)

Scope: confirmation pass after iteration 4 (CLEAN). Read cold: the recovered Events Booking entry (whole), this fire's diff against b198a5f8 on all 28 updated entries (each read whole), the run record, `docs/audits/2026-11-29-quality-audit.md`, the sub-agent and state files they cite. All 194 ledger claims walked (`verification.iter5.claims.yaml`: 188 ok, 4 F3, 1 F4, 1 F5); 63 cited URLs fetched fresh this pass (extract / url / cisa-kev bridge; cisa.gov alerts 2026-11-20, -24, -25, -27 by WebFetch with the links template), plus EUVD records, the Puppet release notes, the APEX Labs page, the NoMachine pages and the WiWo page.

### Claim-ledger walk (summary)
Rejetto, Claroty Danfoss, Danfoss supermarket, PAN-OS, Cisco Expressway, Brotli, PolinRider, OptimJack, Puppet, Java4Shell, Drupal, MiCollab, PHP, vCenter, Synology, GL.iNet, BabidiGhost, F5, Symantec, VMSA-2026-0011, Splunk, SEPPmail, Juniper, SoftwareOK, nfs2root, Cacti, SAP, NoMachine, Joomla: every cited clause matched the page it ends on except the items below. Internal records (Rejetto, PAN-OS, Puppet, MiCollab, PHP, vCenter, Symantec, Juniper, nfs2root) are source-supported with no reader-facing delta (Puppet's 2026-11-03 ship date confirmed by Neodyme, The Hacker News and SecurityWeek; vCenter's 12.x/11.x range confirmed to belong to CVE-2026-123918 in VMSA-2026-0011). Run-record counts verified on disk: 28 records (9 update, 13 correction of which 8 internal, 6 improvement of which 1 internal; 9 internal), 51 truth-pass entries and 1,637 claims, 19 re-sweep items G1 17 / G2 6 / G3 10, 18 KEV additions all covered, 30 cves_seen dates bumped plus 2 added, 30 non-product registry records, new-entry action and priority counts (18/14 to 16/15/1; 7 to 9 high), 21 of 52 high, technique densities, the seven fires' durations and residuals, tool test 10 of 10. Gate: `check_run.py` passes everything except the expected confirmation FAIL.

### Citation does not support the claim
- #1 F3 (low confidence), Java4Shell summary / actions[0] / record summary: "Atlassian released fixed Data Center versions on 2026-11-25". The cited page's text is "Wednesday November 25, 2026 update ... The following versions have been released": the update post is dated, the releases are not. The body section words it correctly; the other three surfaces should not.
- #2 F3 (low confidence), Synology 2026-11-29 record summary: "released fixes ... on 2026-11-24 ... 2026-11-26". Synology_SA_26_21 revisions 3 and 4 read "Update fix status for ..." (advisory revision dates, not build release dates).

### Unsupported / hallucinated facts
- #3 F4, run record line 620: "Backlog: no open row." `state/coverage_backlog.md` `## Open` has one row (AIM Consulting SA, surfaced 2026-11-28, held to 2026-12-12); `runs/2026-11-29/2026-11-29T0355Z-intel.md` line 237 says "one open row, AIM Consulting SA". The file is untouched by this fire.
- #4 F4, audit report line 94: "**Backlog:** no open row." Same claim, same disk contradiction; the audit's `resweep-envelope.md` repeats the false premise, so the Phase 0 backlog re-gate did not run on the row. My own search (Italian, Ticino) found no confirmation, so the row stays held, but the sentence must say it is open.
- #5 F4, run record line 618: "Cisco Expressway's evidence quote was superseded by advisory v1.1 (internal correction)". The record on disk (14:35:11Z) is a non-internal correction with a reader-facing section; only the PHP record in that sentence is internal.
- #6 F4 (low confidence), BabidiGhost title and summary: "run from mid-October to 2026-11-25 against targets mostly in Belgium, France and Switzerland took over 1,093 exposed Metabase instances". "Mostly in Belgium, France and Switzerland" is the first report's scope for its 50+ targets in nine days (the body sentence carrying it was deleted by this fire; title, summary and an evidence quote kept it). The second report, cited for the 1,093, says "mass exploitation of analytics servers worldwide and confirmed victims on four continents" (C1 "Global Metabase mass takeover"; a UN office in Kenya breached). No cited source puts the extended operation mostly in those three countries and the body never says it was global.

### Claims missing inline citation
- #7 F5 (low confidence), OptimJack `cves[CVE-2026-132224].cvss: "7.1"` and the sourcing-note sentence "The CVE record's CVSS 4.0 score is 7.1." The value is correct (EUVD-2026-129010 baseScore 7.1, CVSS 4.0), but no sources[] row or inline citation carries it. Add the EUVD record to sources[] or drop the sentence.

### Editorial / less-is-more flags (advisory)
- #8 F11 (low confidence), Joomla `event_date` 2026-11-24 (exploitation date) vs primary-source date 2026-11-26; pipeline.md allows either.
- #9 F11 (low confidence, pre-existing), Danfoss supermarket: "[Midnight Blue, 2026-11-11]" label; the page prints only "November, 2026", the extractor date is 2026-11-07 and the 2026-11-14 run recorded 2026-11-07.
- #10 F11 (low confidence), MiCollab 2026-11-26 section: "no cited source named an exploiting actor, a victim or the number of systems hit" now spans APEX Labs (2026-11-24), which reports exploitation at one victim plus a second compromised server.
- #11 F11 (low confidence), Cisco Expressway record type: a publisher revision after the statement was true fits `improvement` (as the SEPPmail record was declined for similar reasons); `correction` keeps it from floating.
- #12 F11, run record line 625 points to "the Phase 5.7 line below" which does not exist yet; write the closing line after this pass.

### Missed angles
None evidenced. G1 (46 sources), G2 (44) and G3 (46) swept the window, the KEV diff is fully covered, and two cold searches (Swiss municipal/cantonal incidents; exploited zero-days of 2026-11-22 to 29) found nothing the store lacks; the THN weekly recap I read is dated 2026-11-16, outside the window. Coverage looks complete for critical/high signal.

### Verdict
NEEDS_FIXES (truth: 6, editorial: 1, advisory: 5)

Findings #3 to #5 are plain state claims in the published notes and report that fail against disk (the first two are the load-bearing ones); #1, #2, #6 and #7 are low confidence and may be remediated or declined with a reason.

### Findings summary (machine-readable)
See `work/2026-11-29T1406Z-audit/verification.iter5.findings.yaml` (12 records: F4 x4, F3 x2, F5 x1, F11 x5).
