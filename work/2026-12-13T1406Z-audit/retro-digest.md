You are working in the ctipilot repo, an autonomous CTI pipeline. Read CLAUDE.md first.
Work on a claude/<adjective>-<name>-<id> feature branch and never push to main. Any edit to
prompts/ or .claude/agents/ ships a banner bump and a prompts/CHANGELOG.md entry in the same
commit (.claude/rules/prompt-editing.md). Do not weaken any hard invariant in CLAUDE.md.

Below are the open suggestions from the pipeline's run retrospectives (retros/), each written by
the agent that ran a fire. Treat every one as a claim: check it against the artefacts it cites
(work/<run-id>/, runs/, entries/) before acting, because a retro can misremember its own run.
Decide each one and record the decision with
`python3 tools/retro.py dispose <run-id> <R-id> --status adopted|rejected|deferred|duplicate --by <your run or session id> --note "<why, with evidence>" [--ref <version or commit>]`.
Adopted means shipped in your commit. Rejected and deferred carry the evidence or the condition.
Suggestions that name the same target across several retros are the strongest signal.

## Suggestions (open, 26 across 4 retro(s), since 2026-12-06T14:06Z)

### prompts/cti-run.md (named by 4 retros)
- [2026-12-10T0355Z-intel#R1] verification · prompts/cti-run.md Phase 5.7 (remediation by finding) (tokens, time, high confidence)
  problem: A defect class a pass names (dropped vendor hedge, a padded actions[1]) is fixed on the flagged entry only, so the next pass finds the same class on the next entry; the loop ran seven iterations.
  evidence: work/2026-12-10T0355Z-intel/remediation.iter3.txt (Fortinet), remediation.iter4.txt (Cisco, Publica, ARTEX), remediation.iter5.txt (actions[1] on Apereo, Cisco, FortiManager); facts.verification_iterations 7, subagent_tokens_total 5655769.
  proposal: Add one rule: when a finding names a class, grep every new and updated entry of the fire for it (summary, headline, immediate_action, actions[]) and fix all instances in the same round, before the next ledger.
- [2026-12-10T0355Z-intel#R7] cost · prompts/cti-run.md and tools/ (section reader) (tokens, medium confidence)
  problem: The main agent re-read the 800-line prompt nine times after compactions, 7.1M estimated result tokens, to recover a single phase each time.
  evidence: facts.usage.compactions 9; the close output line "Read prompts 7.1M (9)".
  proposal: Ship a small `tools/prompt_section.py <phase heading>` that prints one phase from the master prompt, and have the compaction hook name it, so a restart reads one section.
- [2026-12-11T0355Z-intel#R3] verification · prompts/cti-run.md (tokens, time, quality, medium confidence)
  problem: The loop ran eight iterations; from iteration 3 on most findings were defects in the previous fix text or repeats of advisories already decided, and a final fix-check still found an over-broad clause.
  evidence: work/2026-12-11T0355Z-intel/remediation.iter3.txt to remediation.iter7.txt, facts.verification_iterations 8, facts.usage cost_usd_est 73.57.
  proposal: Add to the fix sweep two classes: which source a closing parenthetical credits after an edit, and every sentence elsewhere (run record counts, summary, immediate_action, actions[0]) that restates what the edit changed; carry declined advisories in the post-fix brief as a "decided" list the verifier does not re-raise.
- [2026-12-12T0356Z-intel#R1] verification · prompts/cti-run.md (tokens, time, quality, medium confidence)
  problem: The loop ran to the iteration cap: from iteration 4 on every pass found one or two defects in text the previous fix had added (a citation parked at the end of a mixed sentence, a label no cited page uses, a count in the run record that a later edit made stale) and the last pass still found a run-record rationale clause.
  evidence: work/2026-12-12T0356Z-intel/remediation.iter4.txt to remediation.iter8.txt, facts.verification_iterations 8, facts.verification_residual_count 1, subagent tokens 5.86M of 6.56M in the verifier passes.
  proposal: Add two classes to the fix sweep: every run-record sentence that restates a number, a list or a rationale an edit changed (the run-record notes are a claim surface of their own), and a flaw or product label in new prose (the label must occur on the page the clause cites, else name the source's own wording).
- [2026-12-12T0356Z-intel#R5] triage · prompts/cti-run.md (recall, low confidence from S3)
  problem: Three of the fire's strongest items (the Czech Interior Ministry shutdown, the Neuchâtel shutdown, Jira Data Center late coverage) surfaced from a hand-made search or a sitemap line, not from the slice.
  evidence: S3 and S2 retro notes; entries czech-interior-ministry-shuts-down-its-network-after and the NemesIIS update section.
  proposal: Run the home-country press query for the neighbouring countries' ministries (CZ, AT, DE, FR) in the S3 active-threat block as well as in S4, and add the CCB Belgium advisories listing to the S1 probe.
- [2026-12-13T0356Z-intel#R3] composition · prompts/cti-run.md (tokens, time, quality, medium confidence)
  problem: Three of the five verifier iterations were paid for clauses that report a living page's revised state without naming its update date (Sophos page 12-09 with the ransomware paragraph in a 12-11 update, SOCRadar's updated counts, Microsoft's revision 2.1 of the IIS condition), and a fix for one finding introduced two more.
  evidence: remediation.iter1.txt items 1 and 8, remediation.iter2.txt items 5 to 7, remediation.iter4.txt item 2; verification block iterations 2 to 5.
  proposal: In Phase 4 § Updating an existing entry, require that a clause reporting a revised figure or condition from a living page names the page's printed update date, read from its Updated label or revision log, and cites the page at its publication date.

### tools/claim_ledger.py (named by 4 retros)
- [2026-12-10T0355Z-intel#R2] tooling · tools/claim_ledger.py (quality, tokens, medium confidence from verify.iter3.s4)
  problem: Summary, headline and immediate_action rows carry no modality tag, so a dropped "may allow" or "could allow" is found only by a verifier reading the advisory sentence; the Exchange body clause was outside the scope although its cited blog was revised after the entry was written.
  evidence: work/2026-12-10T0355Z-intel/verification.iter3.s4.notes.yaml (modality tag on the Fortinet summary row), verification.iter5.s4.notes.yaml (Exchange EOMT surfaced only from the whole review view).
  proposal: Tag a claim row `modality` when the cited page's passage contains may, could or might, and flag every updated entry whose cited page's date_modified is after the entry's last record, listing its clauses in the scope.
- [2026-12-11T0355Z-intel#R2] verification · tools/claim_ledger.py (tokens, quality, medium confidence)
  problem: A verifier's pages block does not name the recipe that reads NCSC-CH security-hub posts (the cached body is the SPA dashboard) or the Fortinet PSIRT raw copy; the run record's count sentences are not claims, so a stale count survives until a verifier cross-reads.
  evidence: verify.iter2.s4, iter4.s4, iter5.s3, iter7.s4 retro notes (post 13337); iteration 6 finding 5 (Three internal KEV-tag records).
  proposal: For security-hub.ncsc.admin.ch URLs add "ncsc-csh post <id>" to the pages block, for fortiguard PSIRT URLs name the .url.txt raw copy, and emit one ledger row per run-record count or list sentence.
- [2026-12-12T0356Z-intel#R2] tooling · tools/claim_ledger.py (quality, tokens, medium confidence from verify.iter8.s1)
  problem: The ledger has no rows for the run record's notes, so each pass's s1 cross-read dispositions, counts and rationale clauses by hand, and four of the last five passes found a run-record defect there (reopen condition, finding count, rationale scope).
  evidence: verification.iter3, iter4, iter7 and iter8 s1 findings (run-record notes); verify.iter7.s1 and verify.iter8.s1 retro notes.
  proposal: Emit one ledger row per run-record sentence in Published, Single-source, Contradictions and the borderline-drop lines, with the entry or earlier run record it rests on as the passage.
- [2026-12-13T0356Z-intel#R4] tooling · tools/claim_ledger.py (tokens, quality, medium confidence from verify.iter1.s1)
  problem: The verifier needs the printed revision label and the JSON-LD dates of a cited page to judge a date clause; they sit only in the cached extract header, and a cross-page number overlap (SOCRadar and Hudson Rock) took whole-page reads to see.
  evidence: verification.iter1.s1 and verify.iter4.s2 sub-agent notes; iteration 1 finding 2, iteration 4 finding 2.
  proposal: List each cited page's datePublished, dateModified and printed Updated label on its row in the scope, and flag figures that appear identically on two cited pages.
- [2026-12-13T0356Z-intel#R7] verification · tools/claim_ledger.py (quality, low confidence from verify.iter4.s1)
  problem: A pre-existing body sentence of an updated entry (Booba, ThreatDown 'no evidence that water operations were disrupted') was outside every pass's claim ledger until the confirmation verifier read the entry whole.
  evidence: remediation.iter4.txt item 1; verify.iter4.s1 sub-agent note.
  proposal: For an updated entry, let the confirmation role carry every cited clause of the main analysis as a claim, not only the surfaces this fire changed.

### sources/sources.json (named by 2 retros)
- [2026-12-10T0355Z-intel#R5] sources · sources/sources.json parlament-ch-odata and tools/plan_sweep.py (recall, medium confidence from S2)
  problem: The Federal Council's written answers arrive without any press mention and carried the Publica facts this fire, but the record is probed only when S2 thinks of it.
  evidence: work/2026-12-10T0355Z-intel/findings.S2.yaml (Publica answer, PQC motion), S2 retro note.
  proposal: Make parlament-ch-odata an essential S2 record and have the planner list Business items of the current session whose titles name cyber, cloud, crypto, data or security with a SubmissionDate filter.
- [2026-12-11T0355Z-intel#R6] sources · sources/sources.json (tokens, time, medium confidence from S2)
  problem: With the jina pool dry, extract fails on dcod.ch and cyberattaque.org article pages, ne.ch and nestle.com reset every transport, and client-rendered shells (Ivanti, Apiiro, Broadcom 39958, binarly) have no working rung.
  evidence: work/2026-12-11T0355Z-intel/findings.S2.yaml and findings.S3.yaml gaps; S4 retro note.
  proposal: Mark dcod.ch and cyberattaque.org as webfetch, ne.ch and nestle.com as press-only, and add the Ivanti, Apiiro and Broadcom shells to the health list as UNSOLVED so slices stop spending calls on them.

### tools/fetch_source.py (named by 2 retros)
- [2026-12-11T0355Z-intel#R1] tooling · tools/fetch_source.py (tokens, time, high confidence from verify.iter7.s2)
  problem: Cached PDF bodies are one JSON string, so --grep prints one long line or one-word fragments; eight verifier passes and S2 each decoded the BACS and Xerox PDFs by hand.
  evidence: work/2026-12-11T0355Z-intel/verification.iter3.s1.md, verification.iter5.s2.md, verification.iter7.s2.md retro notes (Xerox XRX26-016 and XRX26-022, BACS report PDF).
  proposal: Write a decoded plain-text copy beside every cached PDF (pages joined into running text, hyphenated line breaks healed) and let --grep and the ledger passages read that copy.
- [2026-12-12T0356Z-intel#R3] tooling · tools/fetch_source.py (quality, tokens, high confidence from verify.iter4.s3)
  problem: The cached MSRC extract drops the Security Updates table and the record API is refused as a citation by the gate, so a revision that adds products (IIS, Visual Studio) can be stated as affected but never with a fixed build; three passes re-raised it.
  evidence: remediation.iter5.txt line 3 (declined), verify.iter2.s1, verify.iter4.s3, verify.iter5.s2 retro notes, the record-api-citation WARN.
  proposal: Have `extract` on msrc.microsoft.com/update-guide URLs append the Security Updates table (product, fixed build, KB) from the API into the cached body, so the page the entry cites carries the builds and the field-token check can find them.
- [2026-12-12T0356Z-intel#R4] tooling · tools/fetch_source.py (tokens, time, reliability, high confidence from S2)
  problem: NCSC-CH hub posts cache no body under their human URL, so the gate and every verifier pass check them by a separate ncsc-csh call; the close lists them by hand each fire.
  evidence: notes.iter3.md to notes.iter8.md (the same note in every brief), S1, S2 and verify.iter1 to iter8 retro notes.
  proposal: Let `ncsc-csh post <id>` also write the post text into the cache under the citation URL, and name the recipe in the ledger's pages block.

### tools/state_edit.py (named by 2 retros)
- [2026-12-10T0355Z-intel#R4] state · tools/state_edit.py / tools/publish_run.py close (quality, medium confidence from verify.iter5.s3)
  problem: A cves_seen title keeps the wording of an entry's earlier title after a fix round changes it; the verifier found the pre-fix "root code injection" label for CVE-2026-131530 and I replaced it by hand.
  evidence: verification.iter5.s3 hand-back; state/cves_seen.json CVE-2026-131530 and CVE-2026-52910.
  proposal: In `publish_run.py close`, refresh the cves_seen title of every CVE a fire's new entry carries from that entry's final title.
- [2026-12-13T0356Z-intel#R6] tooling · tools/state_edit.py (reliability, time, high confidence)
  problem: source-add accepted fetch_method 'extract' for two new candidates and the gate then FAILed sources-schema (the vocabulary is _ladder, api, blocked, bridge, jina, rss, webfetch); the shape example does not list it.
  evidence: gate output of 04:31Z: sources-schema FAIL on asd-acsc-alerts and lupa-cz.
  proposal: Validate fetch_method in source-add against the schema vocabulary and print the allowed values in --shape.

### prompts/research-missions.md
- [2026-12-10T0355Z-intel#R6] research · prompts/research-missions.md S4 and tools/fetch_source.py (recall, medium confidence from S4)
  problem: With Google News answering 503 or 429, S4 had no Swiss-press path beyond WebSearch, which lags on fresh stories; blick.ch, watson.ch, inside-it.ch and netzwoche.ch carried the in-window stories.
  evidence: work/2026-12-10T0355Z-intel/findings.S4.yaml coverage_gaps, record notes (Coverage gaps line).
  proposal: Add a sitemap or section-feed fallback over those four outlets to the S4 slice when news-search fails.

### tools/check_run.py
- [2026-12-11T0355Z-intel#R4] gate · tools/check_run.py (quality, tokens, medium confidence)
  problem: A high entry that is a single-victim event older than 30 days stayed high through an update fire and was flagged by four cold passes.
  evidence: entries/2026-08-15/france-dgfip-tax-authority-credential-intrusion.md (event_date 2026-08-14, priority high until iteration 7), findings of iterations 5, 6 and 7.
  proposal: WARN (priority-age) when an update record is appended to a priority high or critical entry whose event_date is over 30 days old and the record adds no exploitation or new technique, so the updating fire re-grades it.

### tools/kev_window_diff.py
- [2026-12-13T0356Z-intel#R8] tooling · tools/kev_window_diff.py (reliability, low confidence)
  problem: The call exited 2 after printing its 0-addition result and persisting kev-window.txt, which reads as a failure.
  evidence: this fire's Phase 2 kev_window_diff.py call; the run-record KEV paragraph.
  proposal: Exit 0 when the feed was read and no addition is in the window, and keep 2 for a feed that could not be read.

### tools/plan_sweep.py
- [2026-12-13T0356Z-intel#R1] research · tools/plan_sweep.py (tokens, recall, medium confidence from S3)
  problem: A probe line marked [covered? CVE -> entry] hides that the matching entry cites none of the item's own publisher, and that the item is newer than the entry's last activity; S1 and S3 had to grep the entry to see that SOCRadar, watchTowr and 0patch held deltas.
  evidence: findings.S3.yaml source_ledger socradar note; findings.S1.yaml (watchTowr and 0patch of 12-12 postdate the entries' last activity of 12-12T04:3x).
  proposal: Print on every covered? mark whether the entry cites the item's publisher host and whether the item is dated after the entry's updated_at.
- [2026-12-13T0356Z-intel#R2] sources · tools/plan_sweep.py (recall, low confidence from S3)
  problem: The Czech wave (SUKL eRecept, central bank geo-blocking, Dronetag) surfaced only through a Czech OR query run by S3; S4's slice has no Czech news-search although a Czech public body is already in the store.
  evidence: findings.S3.yaml items 3 and 4; slice.S4.md news-search languages.
  proposal: Add a cs, CZ news-search to the S4 slice whenever the store holds a Czech public-body incident from the last 7 days.

### tools/revision_watch.py
- [2026-12-11T0355Z-intel#R5] tooling · tools/revision_watch.py (quality, reliability, medium confidence)
  problem: A living advisory's earlier revision cannot be re-read when the first fire stored only a hash: the Mitel reading of revision 1.0 rests on CERT-FR's relay.
  evidence: verify.iter2.s1 and iter6.s2 retro notes (Mitel MISA-2026-0015, archive.org reset the connection).
  proposal: Snapshot the body text, not only its hash, of every advisory an entry cites on the first read, compressed, so a later revision claim can be diffed.

### tools/run_record.py
- [2026-12-10T0355Z-intel#R3] tooling · tools/run_record.py (kev_window) (reliability, high confidence from verify.iter3.s1)
  problem: The generated facts line counts only rows labelled NOT COVERED and overwrites the tool header's count, so it says "1 not covered" where kev_window_diff.py says "2 not covered by the store" (the MENTION-ONLY row is left out); two verifier passes raised it as a contradiction.
  evidence: work/2026-12-10T0355Z-intel/kev-window.txt header against the facts line in runs/2026-12-10/2026-12-10T0355Z-intel.md; verification.iter3.s1.notes.yaml.
  proposal: Keep the tool header's count and add the MENTION-ONLY count to the facts line ("2 not covered, 1 mention-only").

### tools/source_health.py
- [2026-12-13T0356Z-intel#R5] tooling · tools/source_health.py (reliability, high confidence)
  problem: The redhat-cve recipe over a 3-day span returned an empty items list and the content check classed it a shell (needs-content-fix), because content_empty_result_set stayed false for that JSON.
  evidence: state/source_health.json latest redhat-product-security-cve (content_verdict shell, content_alnum 59); fetch_source.py redhat-cve --days 14 returns items.
  proposal: Recognize an items:[] JSON result as an empty result set (quiet), not a shell.

## Measured cost per fire (`facts.usage`, estimated USD)

- 2026-12-07T0356Z-intel (intel, v4.88): $14.6 est, 362 calls, 44.3M cache reads, main 93 calls peaking at 302K, costliest sub-agent S2 $2.09, verifier 3 iteration(s) after a first pass of 7 truth + 3 editorial finding(s) (1 advisory), 1 compaction(s), main's heaviest read: Read: /home/user/ctipilot/prompts/cti-run.md
- 2026-12-10T0355Z-intel (intel, v4.120): $68.73 est, 1504 calls, 231.5M cache reads, main 393 calls peaking at 303K, costliest sub-agent S1 active threats research $6.83, verifier 7 iteration(s) after a first pass of 27 truth + 10 editorial finding(s) (20 advisory), 9 compaction(s), main's heaviest read: Read: /home/user/ctipilot/prompts/cti-run.md
- 2026-12-11T0355Z-intel (intel, v4.120): $73.57 est, 1697 calls, 256.5M cache reads, main 356 calls peaking at 303K, costliest sub-agent S1 $6.22, verifier 8 iteration(s) after a first pass of 15 truth + 11 editorial finding(s) (11 advisory), 7 compaction(s), main's heaviest read: Read: /home/user/ctipilot/prompts/cti-run.md
- 2026-12-12T0356Z-intel (intel, v4.120): $62.83 est, 1434 calls, 197.3M cache reads, main 298 calls peaking at 304K, costliest sub-agent S1 $3.27, verifier 8 iteration(s) after a first pass of 13 truth + 10 editorial finding(s) (20 advisory), 5 compaction(s), main's heaviest read: Read: /home/user/ctipilot/prompts/cti-run.md
- 2026-12-13T0356Z-intel (intel, v4.120): $23.06 est, 567 calls, 75.0M cache reads, main 133 calls peaking at 289K, costliest sub-agent S2 $2.37, verifier 5 iteration(s) after a first pass of 9 truth + 1 editorial finding(s) (6 advisory), 1 compaction(s), main's heaviest read: Read: /home/user/ctipilot/prompts/cti-run.md

## Open questions the fires were unsure about

### 2026-12-07T0356Z-intel

(1) Exchange priority: the verifier argued critical from the May precedent. I kept high because the mitigation has been published since May and applies automatically on June 2026 or newer builds, so the day-critical gap is only servers with the service off or on an older build. The audit should re-judge it. (2) ExtendThemes moved from notable to high after the first pass, on active compromise, 80,000-plus installs and the feed still serving the payload; plausible constituency exposure rests on WordPress being common, not on a named Swiss site. (3) The Gambit update's relevance to its entry is thin, since the post does not tie its victims to that campaign; it ships with that limit stated. (4) The last edit, narrowing the ARTEX clause to 'Gambit does not say what that ARTEX is', was applied after the fix-check and no verifier re-read it.

### 2026-12-10T0355Z-intel

Priorities: Apereo CAS `critical` under v4.95 although CrowdStrike calls the September flaw only the likely entry point; PAN-OS CVE-2026-0342 `critical` on the vendor's statement of exploit attempts (exploit maturity Attacked) with the status kept `exploited` because cve_status has no attempt-level value (iteration 2 finding 16, declined); Synology DSM `high` resting on one owner's account relayed by Tom's Hardware (the actively-exploited tag was dropped, the status stays exploited with a hedge in the body); TeamViewer kept `notable` (iteration 4 asked for `high` or no deadline, I took the deadline option); Infomaniak kept `routine` although its main analysis grew to about 210 words before the labelled lines (iteration 3 advisory, T1530 is mapped so the floor does not bind). Drops: F5 AI Guardrails CVE-2026-144435 and WhatsApp CVE-2026-23871 (KEV, borderline). Nestle T1657 (Financial Theft) maps the extortion demand only. The Exchange OWA record was an internal kev-tag until iteration 5 and became a reader-facing update when the revised EOMT instruction surfaced: the audit should confirm the update section and the CISA feed source. Two immutable records (Synology 2026-11-29, Shibboleth 2026-12-06) now disagree with sections this fire corrected in place; both were declined as residuals. The two UNSOLVED sources (cyberattaque-org, sophos-xops) were left unchanged because both still read through the jina fallback.

### 2026-12-11T0355Z-intel

DGFiP: priority lowered from high to notable at iteration 7 after declining the same low-confidence finding three times; the rubric (a single-victim event older than 30 days, doubt resolves to notable) supports it and the audit should re-judge it. PAN-OS CVE-2026-0342: the record first went in as a correction, then became a type update because the PSIRT clarification and the KEV listing postdate the entry, which floats a critical entry back to the top. IIS CVE-2026-105519 is critical on Microsoft's exploitation statement plus CISA KEV and Tenable, single primary; its immediate_action hotpatch clause was narrowed after the last fix-check and no verifier re-read it. FortiWeb CVE-2026-142383 is high and carried as unconfirmed exploitation because Fortinet's field says No and NCSC-CH says exploited according to Fortinet. The N-able sourcing_note clause "N-able's statements are as those sources relay them" is stale and left for the audit. Citrix CTX697390 stays a borderline drop (no stated exploitation); its per-CVE table reads now with `extract`, which the run record still calls unreadable.

### 2026-12-12T0356Z-intel

Priority calls: NetScaler CTX697390 is `high` on exposure alone (no exploitation, no PoC, not in KEV), and Magnolia stays `notable` although EUVD marks it exploited (one field, no constituency evidence). Both were questioned by the verifier. Four fixes of the last iteration are unread by any pass: the run-record NetScaler rationale, the NemesIIS list, the God Mode 830,000 clause (the page's key points and its detail section disagree on the 54-embassy count, so the clause now states only the Nigeria back-office figure) and the Magnolia sectors tag (set to technology because no cited page names a sector). The Visual Studio fixed builds are deliberately absent from the IIS entry.

### 2026-12-13T0356Z-intel

(1) The Treasury entry's T1190: the communiqué says only that a critical flaw in a Microsoft application was exploited, so internet-facing exposure is unstated (iteration 2 finding 3, declined, low confidence). (2) The RESE case rides as an update on the Booba entry, whose title is the US MDR gap (iteration 1 finding 7, declined). (3) The Treasury Exposure line, now only a limit statement (iteration 5 advisory, declined). (4) The Czech entry's primary is now a trade-press relay (Lupa.cz) of the ministry's press conference, since the DIA notice is a 404 and no ministry page surfaced. (5) The French Health and Labour hosting-platform attack and the Australian AI-attack wave stayed drops for lack of a vector. The last pass over the fixes of iteration 4 (ThreatDown sentence, SOCRadar update date, Exposure line) was a fix-check, so those three edits were read, but the Exposure advisory stays.
