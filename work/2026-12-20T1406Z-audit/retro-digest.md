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

## Suggestions (open, 0 across 0 retro(s), since 2026-12-13T14:06Z)

## Measured cost per fire (`facts.usage`, estimated USD)

- 2026-12-14T0355Z-intel (intel, v4.142): $11.79 est, 322 calls, 44.1M cache reads, main 54 calls peaking at 285K, costliest sub-agent S2 $2.37, 0 new + 1 updated entries, $11.79 an entry, verifier 2 iteration(s) after a first pass of 1 truth + 0 editorial finding(s) (0 advisory), main's heaviest read: Read: /home/user/ctipilot/prompts/cti-run.md
- 2026-12-15T0355Z-intel (intel, v4.143): $40.46 est, 929 calls, 129.7M cache reads, main 235 calls peaking at 296K, costliest sub-agent S1 $3.64, 5 new + 8 updated entries, $3.11 an entry, verifier 5 iteration(s) after a first pass of 10 truth + 1 editorial finding(s) (23 advisory), 4 compaction(s), main's heaviest read: Read: /home/user/ctipilot/entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framew
- 2026-12-16T0355Z-intel (intel, v4.143): $74.41 est, 1673 calls, 233.1M cache reads, main 391 calls peaking at 303K, costliest sub-agent S1 $5.76, 8 new + 10 updated entries, $4.13 an entry, verifier 6 iteration(s) after a first pass of 34 truth + 10 editorial finding(s) (26 advisory), 7 compaction(s), main's heaviest read: Read: /root/.claude/projects/-home-user-ctipilot/b81abea6-8c60-5faa-989b-f0d410c8b358/tool
- 2026-12-17T0355Z-intel (intel, v4.144): $77.73 est, 1689 calls, 233.2M cache reads, main 399 calls peaking at 303K, costliest sub-agent S1 $5.01, 7 new + 13 updated entries, $3.89 an entry, verifier 7 iteration(s) after a first pass of 28 truth + 11 editorial finding(s) (34 advisory), 8 compaction(s), main's heaviest read: Read: /home/user/ctipilot/prompts/cti-run.md
- 2026-12-18T0355Z-intel (intel, v4.144): $54.47 est, 1253 calls, 166.5M cache reads, main 386 calls peaking at 303K, costliest sub-agent S1 $4.21, 6 new + 11 updated entries, $3.20 an entry, verifier 5 iteration(s) after a first pass of 17 truth + 8 editorial finding(s) (26 advisory), 6 compaction(s), main's heaviest read: Read: /home/user/ctipilot/prompts/cti-run.md
- 2026-12-19T0355Z-intel (intel, v4.145): $39.78 est, 942 calls, 135.9M cache reads, main 251 calls peaking at 303K, costliest sub-agent S1 $4.84, 2 new + 8 updated entries, $3.98 an entry, verifier 4 iteration(s) after a first pass of 14 truth + 6 editorial finding(s) (18 advisory), 6 compaction(s), main's heaviest read: Read: /home/user/ctipilot/prompts/cti-run.md
- 2026-12-20T0355Z-intel (intel, v4.146): $27.81 est, 664 calls, 90.8M cache reads, main 179 calls peaking at 303K, costliest sub-agent S1 $2.26, 1 new + 3 updated entries, $6.95 an entry, verifier 6 iteration(s) after a first pass of 3 truth + 4 editorial finding(s) (10 advisory), 2 compaction(s), main's heaviest read: Read: /home/user/ctipilot/prompts/cti-run.md

## Open questions the fires were unsure about

### 2026-12-14T0355Z-intel

Dropping Use-After-Rebirth (seven public Linux root exploits, Ubuntu and RHEL unfixed on 10 December, CVSS 7.8, no exploitation): I held it to the regular-cycle rule, the audit may judge a short notable entry warranted. The mt_wifi re-drop after its reopen condition (a public PoC) was met rests on radio range, one tested router and the indirect nexus. Ven0m is held on leak-site claims alone with a stated deadline of 2026-12-19.

### 2026-12-15T0355Z-intel

The PAN-OS `mitigation-only` status was dropped on the verifier's low-confidence finding and re-read advisory text (fixed builds on every supported branch). The Czech T1190 mapping stays on a single unconfirmed flaw claim (the verifier accepted the decline). Priorities (`notable` for four entries, `high` for Popup Maker) follow the entry bars; none was re-verified beyond the loop. The Migros-Pensionskasse sentence is in the PK Softech section but not the record summary (advisory, accepted).

### 2026-12-16T0355Z-intel

(1) Trellix HX Console stays `high` although NCSC-NL says reliable sources report exploitation and no default mitigation exists: exploitation is single-source, CISA SSVC reads none and the exposure depends on the console architecture; the verifier raised the bar question at low confidence in iteration 5 and I declined. (2) The wastewater entry keeps the `public-sector` sector tag while its sourcing note says the operator type is not stated; the Exposure line was changed, the tag was not. (3) Fixes no verifier re-read: the iteration-5 registry edits (Ven0m summary, BTEE relation note) sit outside the ledger and the iteration-6 fix-check scope, and the TeamViewer record summary still lacks the Conditional Access clause (advisory at iteration 6, declined so the final pass stays a complete read of every fix). (4) Declined three times: the Java4shell 2026-11-26 record summary names a ClearPass fix date that the section no longer repeats (pre-existing), and the FMC `[Cisco PSIRT, 2026-09-16]` label (pre-existing convention, the page prints First Published 2026-03-04).

### 2026-12-17T0355Z-intel

Priority calls the verifier kept raising as low-confidence advisories and I declined on the v4.95 bar: SAP NetWeaver AS ABAP SAML2 bypass stays high (four times), Drupal core stays high, Oracle stays single-source. The VMware TCP 9080 and KB463535 clause is an earlier fire's text I could not evidence (KB is a login wall; a search summary and Broadcom's response matrix agree). The 2026-10-21 F5 record summary still says 16.1 is past end of technical support; it is append-only history and a logged residual. The tl entry keeps the ot-ics tag as the only supported theme.

### 2026-12-18T0355Z-intel

Priority and inclusion calls the audit should re-judge: (1) PingAM CVE-2026-133146 as `critical`: KEV-listed, unauthenticated, no default mitigation, but no fixed build readable and no exploitation detail beyond CISA's line; I notified on that basis. (2) Ti&m and SIG as routine constituency incidents: Ti&m rests on one outlet's report of the company's statement, SIG on the utility's own undated notice plus two relays; neither has a vector or actor. (3) The Joomla and FileMaker entries as `notable` on a single reporter's logs and on ENISA's repeated exploited-in-the-wild line with no stated basis. (4) PingAM and FileMaker cite the KEV feed JSON because their quotes come from its shortDescription row, while Barracuda and Drupal cite CISA's alert page; if the audit prefers one convention, the first two need a re-point. (5) The two Mitel revision-bound clauses ("no longer names the hardening script") were settled from an earlier verifier's rows, since no earlier copy of the page is cached.

### 2026-12-19T0355Z-intel

- 1Password `event_date` stays 2026-11-25 (the disclosure date) though the attack began 2026-11-17: the technical analysis dates the first use of the token, and the audit may prefer the attack start. Declined at iteration 1 as unchanged this fire.
- CVE-2026-114461 `auth` was `pre-auth` through iteration 2 on the strength of the release-note title ("Authentication Bypass to 0-click Account Takeover") and became `post-auth` at iteration 3 after I read the CNA record (PR:L, the attacker swaps their own identity for the victim's). The record is a lookup, not a cited source, so the audit may want the entry to cite Red Hat's CVE page for it.
- The Acronis 2026-12-17 section was restored to Help Net Security's read (build 1.9.3.1036) so it matches its own append-only record summary; whether the HF5 notice really carried 1.9.3.1036 at 2026-12-16 or Help Net Security mistyped it is not settled by any cited page.
- The final iteration-4 fix (the undated "service runs" clause cut from the tl headline) was applied after the last verifier pass read the entry.

### 2026-12-20T0355Z-intel

Samba `priority: high` with no stated exploitation: the reporters demonstrated the anonymous credential theft on default configurations and the LDAP overflow is pre-authentication with no workaround, but the advisories say nothing about exploitation in the wild and the Debian bookworm package is unfixed; the audit should re-judge `high` against `routine`. Four of the release's 15 CVEs (142145, 142146, 154252, 154254) are counted but not detailed. The SIG entry's length for a routine incident drew an advisory in iterations 2 and 3; I cut one sentence fragment and kept the rest because the takeaway rests on the online-service fact. Iteration 5's two fixes (credential-reset bounds, an LDAP-crash Detection clause and the cuts that paid for it) were read only by the fix-check, not by a second cold pass.
