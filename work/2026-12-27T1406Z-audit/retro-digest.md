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

## Suggestions (open, 11 across 2 retro(s), since 2026-12-20)

### tools/check_run.py (named by 2 retros)
- [2026-12-26T0355Z-intel#R2] gate · tools/check_run.py (quality, tokens, high confidence)
  problem: A backlog row stayed struck as published after verification dropped its entry.
  evidence: iteration 4 finding 1: state/coverage_backlog.md named a 2026-12-26 entry id with no file.
  proposal: FAIL a struck row written by the run that names an entry id with no file under entries/.
- [2026-12-27T0355Z-intel#R4] gate · tools/check_run.py (quality, tokens, medium confidence)
  problem: "(translated from X)" stood on paraphrases in two entries, where the rule asks it for quotations.
  evidence: verify.iter1 finding 7 (SMB and konfipay entries).
  proposal: WARN on the marker in a sentence that holds no quotation mark.

### tools/fetch_source.py (named by 2 retros)
- [2026-12-26T0355Z-intel#R1] tooling · tools/fetch_source.py (tokens, reliability, high confidence)
  problem: A script-rendered vendor advisory has no cached text, so every verifier pass re-reads it through a summarising fetch with short quotes.
  evidence: community.rsa.com RSA-2026-21; retro lines of verify.iter1.s3, iter2.s5, iter3.s3, iter4.s5, iter5.s2 and iter6.s6; findings_close treats the shell as the page's text.
  proposal: Render such pages with the installed browser, or store the composer's fetched text under quote-bodies marked as summariser transport; make findings_close and check_run treat an empty shell as no text.
- [2026-12-27T0355Z-intel#R2] tooling · tools/fetch_source.py (quality, time, medium confidence)
  problem: Status-page update times exist only as epoch values, so neither the gate nor a verifier can read them, and a correct date in prose warns.
  evidence: verify.iter3 finding 1 and the citation-tokens WARN on "27 December" for status.zerotier.com.
  proposal: Decode reported_at-style epoch fields of JSON bodies into the extract's dates_in_text.

### tools/plan_sweep.py (named by 2 retros)
- [2026-12-26T0355Z-intel#R4] research · tools/plan_sweep.py (tokens, time, medium confidence)
  problem: Backlog rows for newly assigned CVE ids on old fixes cost several calls each to learn the fix predates the window.
  evidence: S1 retro line: RSA, Docusnap, imperia and authentik rows.
  proposal: Carry the EUVD ids and the advisory reference's publication date in the slice for each such row.
- [2026-12-27T0355Z-intel#R1] tooling · tools/plan_sweep.py (recall, quality, high confidence from S1)
  problem: A KEV removal is invisible to the mechanical checks; the PingIDM removal of 17 December stood unnoticed for nine days.
  evidence: work/2026-12-27T0355Z-intel/findings.S1.yaml; CISA alert "Updated December 17, 2026".
  proposal: Compare every CVE the store marks cisa-kev with the current catalog and print the ones no longer listed into the S1 slice.

### .claude/agents/cti-research.md
- [2026-12-26T0355Z-intel#R3] research · .claude/agents/cti-research.md (quality, recall, tokens, medium confidence)
  problem: An entry on a multi-flaw vendor release covered only the flaws with CVE ids and read as if other deployments were unaffected.
  evidence: iteration 6 findings 8 and 9: three further authentik advisories of 2026-11-25, one affecting all deployments.
  proposal: For a vendor release that fixes several flaws, read the release's whole advisory list and report the critical ones, with or without CVE ids.

### prompts/cti-run.md
- [2026-12-27T0355Z-intel#R6] prompt · prompts/cti-run.md (quality, low confidence)
  problem: A KEV removal is both a change in the world and a contradiction of the entry, and the gate NOTE and the prompt point to different record types.
  evidence: check_run NOTE change-line on the PingIDM correction of this fire.
  proposal: State in one line which record type a catalog withdrawal takes.

### sources/sources.json
- [2026-12-26T0355Z-intel#R5] sources · sources/sources.json (recall, low confidence)
  problem: The Lazarus BLINDINGCAN analysis came from a publisher with no source record.
  evidence: run notes borderline-drop line (gendigital.com); no gendigital record in sources/sources.json.
  proposal: Consider Gen Digital threat research as a candidate source.

### tools/claim_ledger.py
- [2026-12-27T0355Z-intel#R3] composition · tools/claim_ledger.py (quality, tokens, medium confidence)
  problem: A new PaperCut entry omitted the active-attack warning that a critical entry on the same product already carried.
  evidence: verify.iter1 findings 10 and 11, iteration 2 then re-worked the action.
  proposal: Let --sheet print, under each new entry, the summary and actions of every entry of the last 14 days that shares a product entity.

### tools/source_health.py
- [2026-12-27T0355Z-intel#R5] sources · tools/source_health.py (tokens, time, medium confidence from S4)
  problem: Probe slices carried how-to posts and leak-site claim titles that returned no item.
  evidence: Sub-agent retro lines of S3 (malware.news, 30 items, 0 returnable) and S4 (Linformatique, 65 unseen items, 0 returned).
  proposal: Collapse leak-site claim titles and known how-to series to a count line in the slice.

## Measured cost per fire (`facts.usage`, estimated USD)

- 2026-12-20T0355Z-intel (intel, v4.146): $27.81 est, operator's report $28.98 (estimate 4% lower), 664 calls, 90.8M cache reads, main 179 calls peaking at 303K, costliest sub-agent S1 $2.26, 1 new + 3 updated entries, $6.95 an entry, $0.40 a first-pass claim (70), verifier 6 iteration(s) after a first pass of 3 truth + 4 editorial finding(s) (10 advisory), 2 compaction(s), main's heaviest read: Read: /home/user/ctipilot/prompts/cti-run.md
- 2026-12-20T1406Z-audit (audit, v4.148): $202.29 est, operator's report $209.78 (estimate 4% lower), 4020 calls, 688.5M cache reads, main 1156 calls peaking at 303K, costliest sub-agent truth-TE $11.61, 2 new + 48 updated entries, $4.05 an entry, $0.45 a first-pass claim (448), verifier 3 iteration(s) after a first pass of 40 truth + 19 editorial finding(s) (56 advisory), 30 compaction(s), main's heaviest read: Read: /root/.claude/projects/-home-user-ctipilot/a950938a-3836-54e6-8ce9-d4e33048281e/tool
- 2026-12-21T0355Z-intel (intel, v4.149): $16.83 est, operator's report $17.48 (estimate 4% lower), 405 calls, 50.7M cache reads, main 108 calls peaking at 299K, costliest sub-agent S4 $1.81, 1 new + 3 updated entries, $4.21 an entry, $0.30 a first-pass claim (57), verifier 4 iteration(s) after a first pass of 2 truth + 3 editorial finding(s) (5 advisory), 1 compaction(s), main's heaviest read: Read: /home/user/ctipilot/prompts/cti-run.md
- 2026-12-22T0355Z-intel (intel, v4.150): $27.91 est, operator's report $29.51 (estimate 5% lower), 668 calls, 98.0M cache reads, main 149 calls peaking at 303K, costliest sub-agent S1 $3.89, 5 new + 4 updated entries, $3.10 an entry, $0.23 a first-pass claim (121), verifier 3 iteration(s) after a first pass of 11 truth + 6 editorial finding(s) (9 advisory), 3 compaction(s), main's heaviest read: Read: /home/user/ctipilot/prompts/cti-run.md
- 2026-12-23T0355Z-intel (intel, v4.151): $57.87 est, operator's report $59.01 (estimate 2% lower), 1202 calls, 237.0M cache reads, main 218 calls peaking at 755K, costliest sub-agent S1 $5.69, 8 new + 9 updated entries, $3.40 an entry, $0.27 a first-pass claim (213), verifier 6 iteration(s) after a first pass of 29 truth + 22 editorial finding(s) (17 advisory), main past 450K uncompacted: does `.claude/settings.json` modelSettings name the fire's model?, main's heaviest read: Read: /home/user/ctipilot/prompts/cti-run.md
- 2026-12-24T0355Z-intel (intel, v4.152): $50.84 est, operator's report $53.10 (estimate 4% lower), 1149 calls, 171.7M cache reads, main 259 calls peaking at 303K, costliest sub-agent S1 $5.66, 9 new + 9 updated entries, $2.82 an entry, $0.20 a first-pass claim (249), verifier 4 iteration(s) after a first pass of 43 truth + 18 editorial finding(s) (23 advisory), 8 compaction(s), main's heaviest read: Read: /home/user/ctipilot/prompts/cti-run.md
- 2026-12-25T0355Z-intel (intel, v4.153): $36.7 est, operator's report $38.83 (estimate 5% lower), 848 calls, 121.2M cache reads, main 211 calls peaking at 303K, costliest sub-agent S1 $3.58, 10 new + 5 updated entries, $2.45 an entry, $0.21 a first-pass claim (171), verifier 4 iteration(s) after a first pass of 23 truth + 20 editorial finding(s) (18 advisory), 6 compaction(s), main's heaviest read: Read: /home/user/ctipilot/prompts/cti-run.md
- 2026-12-26T0355Z-intel (intel, v4.160): $60.75 est, operator's report $62.77 (estimate 3% lower), 1427 calls, 188.9M cache reads, main 260 calls peaking at 303K, costliest sub-agent S3 $3.34, 8 new + 8 updated entries, $3.80 an entry, $0.26 a first-pass claim (235), verifier 8 iteration(s) after a first pass of 18 truth + 29 editorial finding(s) (15 advisory), 6 compaction(s), main's heaviest read: Read: /home/user/ctipilot/prompts/cti-run.md
- 2026-12-27T0355Z-intel (intel, v4.163): $24.1 est, operator's report $25.46 (estimate 5% lower), 555 calls, 79.8M cache reads, main 166 calls peaking at 300K, costliest sub-agent S4 $3.48, 4 new + 3 updated entries, $3.44 an entry, $0.21 a first-pass claim (115), verifier 4 iteration(s) after a first pass of 5 truth + 12 editorial finding(s) (11 advisory), 3 compaction(s), main's heaviest read: Read: /home/user/ctipilot/prompts/cti-run.md

## Open questions the fires were unsure about

### 2026-12-20T0355Z-intel

Samba `priority: high` with no stated exploitation: the reporters demonstrated the anonymous credential theft on default configurations and the LDAP overflow is pre-authentication with no workaround, but the advisories say nothing about exploitation in the wild and the Debian bookworm package is unfixed; the audit should re-judge `high` against `routine`. Four of the release's 15 CVEs (142145, 142146, 154252, 154254) are counted but not detailed. The SIG entry's length for a routine incident drew an advisory in iterations 2 and 3; I cut one sentence fragment and kept the rest because the takeaway rests on the online-service fact. Iteration 5's two fixes (credential-reset bounds, an LDAP-crash Detection clause and the cuts that paid for it) were read only by the fix-check, not by a second cold pass.

### 2026-12-20T1406Z-audit

The 33 iteration-3 fixes no verifier read (listed in the report's watch items). Three priority calls the third pass questioned and I kept: Trellix HX at `high` (Hotfix 25 is automatic for online appliances, but HX-DMZ needs a manual hotfix), Barracuda ESG at `critical` (the patch now deploys automatically, but 9.1.x and earlier get none), Keycloak CVE-2026-127227 at `high` (Red Hat rates it Critical and a PoC is public, but brokering is a non-default configuration). The Lazarus headline's "confirmed compromises in France and Germany", which the pass flagged as pre-existing and low confidence and which I carried forward unread.

### 2026-12-21T0355Z-intel

Quantum CatDV as `notable`: single vendor bulletin plus the CVE record, pre-auth administrator creation in a media asset manager, no Swiss deployment named; I kept it as the vendor says it was exploited in a confirmed incident, but a `drop` is arguable. Keycloak stays `high` although the exploitation report is unnamed responders via BleepingComputer: CERT-EU and KEV do not confirm, and a later fire should lift it to `critical` only on a KEV listing or a named victim. The Valais entry moved to `multi-source` and B/2 on the strength of the federation's notice and the Keystone-SDA wire (one wire, two outlets); an auditor may prefer C/3 while the access vector and the BTEE link stay claims of the actors. I declined the verifier's advisory to move `event_date` of the Valais entry to 2026-12-09: the entry's title is BTEE's press release of 2026-12-14. The Lupovis section on the NemesIIS entry is a single vendor's reading, kept as a section only. All final-iteration fixes were re-read by the fix-check pass, none is unverified.

### 2026-12-22T0355Z-intel

Apple CVE-2026-145459 carries `status: exploited` and the `actively-exploited` tag on Apple's hedged "may have been exploited" statement, with no KEV listing or second source; two verifier passes raised it as advisory and I declined both times because the vocabulary has no hedged value and every reader surface keeps the hedge. The audit should re-judge whether a hedged vendor statement belongs under `exploited`. Also the LeaderboardCoup inclusion (`notable`, no Swiss nexus, kept for the developer-workstation route), CAREL as `high` on a single national-CERT alert whose CVE record and EUVD were unreachable, and the final headline and registry-summary wording on LeaderboardCoup, which the iteration 3 advisory findings changed after the last verifier read it.

### 2026-12-23T0355Z-intel

Proxmox entry at priority high: nothing is exploited and Proxmox states no prerequisite for the PAM ticket flaw. Grafana and Webmin included without exploitation (default-on with anonymous viewers; login bypass with no fixed release, non-default option). Vaudoise at routine although a private insurer. The Evidian vendor page prints no date and is dated with the ENISA record's date. Declined without re-check: the ServiceNow CNA bound for Zurich Patch 10, a CCB persistence hedge on the Danfoss takeaway, and the post-auth label on the LibVNCServer row. The 2026-12-12 Czech entry's Detection line was rewritten from a CTK paraphrase to Lupa's direct quote.

### 2026-12-24T0355Z-intel

YOOtheme (CVE-2026-154967) stays notable although a verifier suggested high: a default-install flaw, but no source shows use in the constituency. Matrix42 is kept mainly on a 2018 trade article naming Swiss cantons as customers. The Kansas AI-agent entry is out of nexus and kept for the transfer ground. The final fix after the fix-check (deleting four words in the Movable Type action) was not re-read by a verifier.

### 2026-12-25T0355Z-intel

SEPPmail at critical rests on the vendor's account alone and the hotfix was still unreleased when last read (about 05:12 UTC). Eclipse Temurin at high is a judgement call. The last anacron Exposure fix (moving one clause back after pass 4's advisory) was not re-read by a verifier. Two older-entry references[] were kept although pass 1 called them weak (findings 47, 56), because the gate's shared-product dedup requires them.

### 2026-12-26T0355Z-intel

The amendes.gouv.fr drop after verification (it met the earlier reopen condition, but no vector, actor or constituency link is stated). authentik kept `notable` although the takeover affects every deployment (month-old releases, no exploitation reported). Docusnap kept `notable` despite unauthenticated code execution, a public proof of concept and a domain-admin path on the tested server. The ZeroTier entry cites the status API URL because the rendered page holds no text. Declined advisories: the Proxmox SDN subnet check, the Forminator Select-field wording and the RSA WSDL note.

### 2026-12-27T0355Z-intel

PaperCut CVE-2026-94182 at high (raised from notable in pass 1; attempts are honeypot-only). SMB CVE-2026-126983 at high, not critical (one CERT reports exploitation, Microsoft still marks it not exploited). CVE-2026-80326 status patch-available although its record names no fixed version. Rhysida at notable despite the Swiss tax office overlap. The ZeroTier 'two days after' rests on the page's epoch timestamps.
