# Brief verify.iter7: cold-reader verification, iteration 7, role fix-check

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-10T0355Z-intel
- Iteration: 7, role: fix-check (only the claims the early-exit fixes changed and the sentences that restate them: is each fix right, and did it add nothing new). Scope file: work/2026-12-10T0355Z-intel/scope.iter7.yaml. Write verification.iter7.claims.yaml, verification.iter7.findings.yaml and verification.iter7.notes.yaml under work/2026-12-10T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-10T0355Z-intel iter7` in the same call: it renders the report and prints the lines you return.
- Entries holding a changed claim. Read no review file: the scope file carries each changed claim with its passages and the deltas say what each fix did. Open an entry only for the context a claim needs (the section a record summary must match, the sentence around a changed clause), with `grep -n` or a ranged Read:
  - entries/2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution.md
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md
  - entries/2026-12-10/dragos-turntag-struvite-altered-values-on-about-300-internet.md
  - entries/2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed.md
  - entries/2026-11-22/synology-dsm-oauth-api-cve-2026-120382-unauth-file-write.md
  - entries/2026-11-25/greynoise-gt13-check-point-management-servers.md
  - entries/2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693.md
- Run record: runs/2026-12-10/2026-12-10T0355Z-intel.md is yours only where a fix moved a fact its notes state (a code, count, version or field a remediated finding changed). No whole-run checks (19, 20) in a fix-check.
- Gate result (check_run.py 2026-12-10T0355Z-intel --pre-verify at 2026-12-10T06:17:01Z):
  - PASS quote-literal: 22 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 19 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 150 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 122 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 15 source date(s) match the publication date their page marks; 22 page(s) mark none; 7 not in the cache
  - summary: 68 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-10T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-10T0355Z-intel/verification.iter6*.findings.yaml and work/2026-12-10T0355Z-intel/remediation.iter6.txt (check each fix first).

## Deltas

Iteration 6 findings on this brief's entries, numbered as in remediation.iter6.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F3 2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution: (low confidence) the title says the chain is 'fixed in 15.84.7' for 'TeamViewer clients' as a whole, but the bulletin (https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-2026-1017/) Fixed versions table gives 15.84.… | applied: TeamViewer title: "fixed in 15.84.7 on desktop" (bulletin table gives 15.84.7 for desktop clients only; cves[].fixed lists every build).
- 2. F3 2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution: (low confidence) same gap as the title: the bulletin's Fixed versions table gives 15.84.7 for the current desktop clients only, other client families carry different fixed builds (mobile 15.84.3xx/4xx, legacy 15.64.12, 14.7.48883, 13.2.x).… | applied: TeamViewer headline: "fixed (15.84.7 on desktop)", 116 chars.
- 3. F14 2026-12-10/dragos-turntag-struvite-altered-values-on-about-300-internet: (low confidence) Dragos (https://www.dragos.com/blog/turntag-ics-malware-struvite) says 'The controllers it affected were those that adversary could access from the internet' and names MicroLogix 1100/1400 and CompactLogix as hit; it does… | applied: Dragos Exposure: an internet-reachable Rockwell controller is the exposed set, with MicroLogix 1100 and 1400 and CompactLogix the families Dragos names as hit (page re-read).
- 4. F9 2026-12-10/dragos-turntag-struvite-altered-values-on-about-300-internet: (low confidence) Dragos says a first wave 'locked operators out of nearly 2,000 MicroLogix controllers'; the cited Hacker News piece says that July 26-27 wave 'targeted about 1,800 MicroLogix controllers'. The entry uses Dragos's figure wi… | applied: Dragos: one sentence gives The Hacker News's about 1,800 MicroLogix controllers targeted in the first wave, cited, next to Dragos's nearly 2,000 locked out.
- 5. F4 runs/2026-12-10/2026-12-10T0355Z-intel: (low confidence) the run record's 'Backlog rows' paragraph lists Primarschule Wilen as held, but state/coverage_backlog.md carries no Wilen row (grep count 0; the facts line says 2 open rows, Swiss wastewater and AIM Consulting SA). Either… | applied: Run record: Primarschule Wilen is a leak-site claim with no press or notice, not queued (the backlog holds verified in-scope items only); the bridge_uses outcome says the same.
- 6. F9 2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693: The Exchange Team blog (Updated Dec 08, Version 9.0) gives `.EOMT.ps1 -CVE 'CVE-2026-145693'`, but the MSRC guide the entry cites throughout and names as primary (fresh read this iteration, last revised 2026-12-06, Revisions lists only '1… | applied: Exchange Update section and record summary: MSRC's guide (last revised 2026-12-06, cached page re-read) still names CVE-2026-42897 for the tool while the revised blog gives -CVE CVE-2026-145693, and the blog tells readers to download the l…
- 7. F14 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: (low confidence) 'most' has the 2,261 hosts as antecedent, but Huntress's breakdown is Update #2 for the population at 21:00 UTC: 'As of December 9 at 21:00 UTC, we have seen more than 1,579 servers in about 1,437 organizations ... most of… | applied: NemesIIS: the breakdown clause is bound to "of over 1,579 servers" at 2026-12-09 21:00 UTC (Huntress Update #2); "to confirm code execution" cut to hold the word bound.
- 8. F11 2026-11-25/greynoise-gt13-check-point-management-servers: The record summary omits the section's second sentence (for CVE-2026-98432 the actor ran a script to check for the bug and then tried to drop IPv4 packets with IP options using nftables to protect its relay), so the summary states less tha… | applied: GreyNoise record summary now carries the CVE-2026-98432 relay-host sentence the section states.
- 9. F3 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed: (low confidence) HCSEC-2026-64 only says 'Our assessment of other potentially affected credentials, software releases, and distribution processes remains ongoing' and 'we have not identified evidence that published releases have been compr… | applied: HashiCorp Exposure: "may be exposed if the assessment HashiCorp has not finished finds further credentials, releases or distribution processes affected".
- 10. F11 2026-11-22/synology-dsm-oauth-api-cve-2026-120382-unauth-file-write: This fire edited the 2026-11-29 section in place (added 'except DSM 6.2', 'as of 2026-11-29'), but the immutable 2026-11-29 record summary still reads 'so every branch affected by CVE-2026-120382 now has a fixed build', and the 2026-12-10… | applied: Synology 2026-12-10 record summary states that the 2026-11-29 section now says every affected branch except DSM 6.2 had a fixed release that day; the 2026-11-29 record itself is immutable and stays as it was published.

## Notes from the main agent

- Fix-check after iteration 6 (three shards CLEAN, one editorial finding, nine low-confidence or advisory findings, all decided; the 2026-11-29 Synology record residual is declined as immutable). Check only what changed: TeamViewer title and headline (desktop build scope), Dragos Exposure and the new Hacker News count sentence, Exchange Update section and record summary (MSRC still names CVE-2026-42897), NemesIIS breakdown clause, GreyNoise and Synology record summaries, HashiCorp Exposure, run-record Primarschule Wilen line.
- verify_in_this_iteration: the Exchange Update section's MSRC sentence, the Dragos Exposure clause, the NemesIIS Huntress sentence.
