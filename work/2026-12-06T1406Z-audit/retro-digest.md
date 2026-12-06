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

## Suggestions (open, 0 across 0 retro(s), since 2026-11-29)

## Measured cost per fire (`facts.usage`, estimated USD)

- 2026-12-02T2049Z-intel (intel, v4.48): $18.47 est, 514 calls, 75.0M cache reads, main 92 calls peaking at 411K, costliest sub-agent S1 active threats and vulns $3.07, verifier 3 iteration(s) after a first pass of 5 truth + 6 editorial finding(s) (3 advisory), main's heaviest read: Read: /home/user/ctipilot/prompts/cti-run.md
- 2026-12-02T2329Z-intel (intel, v4.55): $7.96 est, 218 calls, 24.9M cache reads, main 39 calls peaking at 272K, costliest sub-agent S1 $1.67, verifier 2 iteration(s) after a first pass of 3 truth + 1 editorial finding(s) (2 advisory), main's heaviest read: Read: /home/user/ctipilot/prompts/cti-run.md
- 2026-12-03T0356Z-intel (intel, v4.61): $11.04 est, 284 calls, 39.2M cache reads, main 61 calls peaking at 315K, costliest sub-agent S1 active threats research $2.01, verifier 2 iteration(s) after a first pass of 1 truth + 0 editorial finding(s) (5 advisory), main's heaviest read: Read: /home/user/ctipilot/prompts/cti-run.md
- 2026-12-04T0355Z-intel (intel, v4.64): $33.9 est, 709 calls, 128.2M cache reads, main 168 calls peaking at 556K, costliest sub-agent S1 $3.37, verifier 6 iteration(s) after a first pass of 10 truth + 4 editorial finding(s) (13 advisory), main's heaviest read: Read: /home/user/ctipilot/prompts/cti-run.md
- 2026-12-05T0355Z-intel (intel, v4.66): $34.77 est, 836 calls, 123.3M cache reads, main 206 calls peaking at 302K, costliest sub-agent S1 $6.99, verifier 4 iteration(s) after a first pass of 14 truth + 6 editorial finding(s) (11 advisory), 5 compaction(s), main's heaviest read: Read: /home/user/ctipilot/prompts/cti-run.md
- 2026-12-06T0355Z-intel (intel, v4.67): $12.55 est, 314 calls, 41.6M cache reads, main 51 calls peaking at 294K, costliest sub-agent S1 $2.11, verifier 3 iteration(s) after a first pass of 4 truth + 1 editorial finding(s) (3 advisory), main's heaviest read: Read: /home/user/ctipilot/prompts/cti-run.md

## Open questions the fires were unsure about

### 2026-12-02T1135Z-intel

- **Shibboleth at `high`.** The Swiss link is only the SWITCH AAI guide, whose date comes from page metadata. No Swiss victim is named, and it is a vulnerability entry without a CVE.
- **pCloud at all.** It rests on a thin mapping (T1555.005 only) and has no public-body tie.
- **The Movable Type drop.** The vendor reports observed attacks and the fire dropped it on relevance doubt. The complete-on-critical/high rule pulls the other way.
- **BabidiGhost as the home of the Belgian supplier breach.** The CCB list (143 municipalities) is not shown to be the same incident as SOCRadar's 82, so a separate incident entry may be more honest.
- **The early exit.** The last fixes (the pCloud rewrite and the Shibboleth Detection change) were never re-verified, and the three updated entries never got a cold editorial read of their whole text.
- **Mitel `actions[0]`.** It is still a long compound sentence, so an F18 flag is possible.

### 2026-12-02T1325Z-intel

Raising the SAP Enterprise Portal entry from notable to high: the cited facts support it (exploited per CISA, Onapsis sightings, pre-auth code execution where the gadget classes are present) but no source states a Swiss or public-sector deployment, so the audit may re-judge it. Including the Accenture report as a new entry: it is single-source, US-only and its ARTEX link is a moderate-confidence assessment, kept for the new observables and the government sentence. Two wording fixes after the confirming CLEAN (Accenture API key wording, SAP sourcing note) were not re-read by a verifier, and the ENISA citation date on the SAP entry (2026-11-20, the record's exploitedSince value) was left for the audit.

### 2026-12-02T1507Z-intel

Whether notable was right for the Xen Orchestra entry: no source states exploitation and no Swiss deployment of Xen Orchestra is evidenced, but the exploited sibling flaw three weeks ago, the public PoC for the Active Directory default and the single-request root path were enough for PD-11(b). The audit should re-judge it. Also unsure about dropping the Czech DIA defacement, Ionos and Apiiro's GitDoor decode (each has a borderline-drop line with its reopen condition), and about three advisory wording fixes applied after the confirming CLEAN that no pass re-read.

### 2026-12-02T1611Z-intel

(1) The Greek ministries update was dropped as a borderline item because three relays contradict each other on the attribution, the audit may judge a record on the VAPOR PANDA entry the better call. (2) The Sophos report is a sibling entry at notable and not a record on the ARTEX umbrella entry, which is at its word bound. (3) The date convention for living status pages: I used the printed publication date (2026-11-19) for the Ubuntu and Red Hat pages, while iteration 1 suggested the revision date. (4) The final iteration was NEEDS_FIXES with two normal findings, and the fixes for them (the Red Hat page date label, the two Sophos additions on third-party access and the MessagePack hook, the scope rewording) were never re-read by a verifier, the audit should re-judge them. (5) I declined the advisory to cut the Zammad Exposure paragraph because the main analysis must read as today's truth on its own.

### 2026-12-02T1823Z-intel

Three calls the audit should re-judge. (1) vBulletin2Shell as a notable entry although no source states exploitation and no Swiss deployment is evidenced: I applied PD-11(b) on its own mechanics (anonymous single-request RCE, complete public PoC) and the July vBulletin entry as precedent, a stricter reading would have dropped it like Movable Type. (2) The Zimbra entry at notable with a one-line action: public PoCs for five unfixed flaws, but the XSS flaws need a click and no exploitation is reported. (3) The Mitel update: the delta (CERT-FR confirms several compromises and lists indicators) is real but small on a high entry that already held NCSC-NL and APEX, and I kept two generic file names (lsass.dmp, sec.hiv) in it against an F11 advisory. The final iteration's five fixes (an APEX citation moved, a sourcing-note clause cut, indicator wording softened) were not re-read by a verifier: the loop ended on the early-exit rule with truth 1 and editorial 1.

### 2026-12-02T2049Z-intel

Priority `notable` on the Veeam entry: a national authority says two flaws that Bishop Fox chains into unauthenticated console RCE are exploited, the verifier flagged `high` twice at low confidence, and I held notable because the claim has no first-hand source and no Swiss deployment of the console is evidenced. The Arctic Wolf update on the Unit 42 entry (a third lab on a thread with many entries) could be read as drip. Four drops are close calls: the NSA post-quantum action list, Fortra GoAnywhere CVE-2026-18543 (vendor Critical 9.3 but stored XSS needing an administrator), Semtech AirLink SEM-PSA-2026-003 and the scheduled-release heads-ups. The iteration 3 fixes were never re-read by a verifier.

### 2026-12-02T2329Z-intel

Three calls I would like re-judged: (1) Devolutions DEVO-2026-0048 dropped while TeamCity was published, both pre-auth critical with no exploitation. I separated them on mechanism (TeamCity gives a precise unauthenticated path plus a vendor log check, Devolutions gives one sentence and unstated attack requirements), but the store published comparable one-line advisories as notable before. (2) Microsoft Visio CVE-2026-112732 FAQ zero-click path dropped as a conditional path with a shipped fix, and (3) Huntress AD RMS Part 3 dropped as lab-only on a legacy product. The final fix (EUVD source, `cvss` 9.1 and one cited sentence) took the low-residual early exit, so no verifier re-read it.

### 2026-12-03T0356Z-intel

(1) The Swiss wastewater plant (20 Minuten, 2026-12-03) was dropped: no access vector, technique, actor or tool, so no honest `techniques[]`, and the incident floor says drop; a reader who expects every Swiss critical-infrastructure incident in the brief may disagree. (2) n0n was dropped as borderline: a prolific new brand whose credential-only access profile is one vendor's reading, with no Swiss public-sector victim. (3) The Joomla 58-fix core release was dropped on Joomla's own Moderate/Low ratings; its unauthenticated installer path is the item a reviewer might reopen. (4) SoftwareOK credibility is B2 after the verifier, not B1, because Microsoft cites ASEC and the vendor's notes still contradict ASEC on two versions. (5) The final iteration was a fix-check whose two small fixes (a Detection wording, a note) no verifier re-read.

### 2026-12-04T0355Z-intel

(1) Dropping the Roche extortion claim and the Ticino clinics' ransomware-type attack: both are Swiss victims with a victim acknowledgement, dropped under the incident floor (no vector, no technique) and the constituency scope (private companies); a Tier 2 reader may call the clinics in-nexus. (2) Dropping Netfilter conntrack CVE-2026-139281 (Red Hat 9.1, no exploitation or PoC, Debian and Ubuntu fixes pending) as regular-cycle. (3) Dropping the Veeam KB4948 set (24 CVEs, one unauthenticated Critical gated on a pending registration). (4) Dropping the Acquia platform incident despite a verifier prompt to reconsider. (5) Raising TeamCity to high on a single honeypot observation of attempts. (6) The Vaud entry took the Huntress rogue-device finding as an update although Huntress names no Swiss victim; a verifier called it advisory.

### 2026-12-05T0355Z-intel

Priorities: the AEM Forms entry is notable (KEV, CVSS 10.0, public module, no Swiss deployment evidence), the CODESYS entry stays notable although a national CSIRT flags a PoC (declined at iteration 1, finding 25), and the Confluence entry is high, not critical, because the observed exploitation of 2026-11-13 is outside the window. Inclusions: the Infomaniak incident is kept as routine under the incident floor because it names a Swiss host. Drops: ZKTeco BioTime, ManageEngine Applications Manager, Gironde Numérique, OpenEMR and the Chrome P-256 policy stay out; the 18 unfixed Zimbra tracker rows beyond the 32 are not covered. Declined fix: the Zimbra README date label and the fix-check's time-zone note, neither re-verified.

### 2026-12-06T0355Z-intel

The Planet IC call (third drop, regulator checklist is the only new material) and the IONOS call (the earlier reopen condition is met, but no Swiss customer is named): the audit should re-judge both. The Ghostscript Debian status table lists deb13u3 while its DSA row names deb13u2, which the entry cites; I left it as an audit item. Mixpanel's 2026-12-05 intrusion was never researched and has a one-line disposition only. The Infomaniak rating moved C to B on the strength of the victim's own status page; the audit may prefer to keep victim statements at C.
