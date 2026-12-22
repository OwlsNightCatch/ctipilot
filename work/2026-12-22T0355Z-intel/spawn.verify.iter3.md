# Brief verify.iter3: cold-reader verification, iteration 3, role fix-check

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-22T0355Z-intel
- Iteration: 3, role: fix-check (only the claims the early-exit fixes changed and the sentences that restate them: is each fix right, and did it add nothing new). Scope file: work/2026-12-22T0355Z-intel/scope.iter3.yaml. Write verification.iter3.claims.yaml, verification.iter3.findings.yaml and verification.iter3.notes.yaml under work/2026-12-22T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-22T0355Z-intel iter3` in the same call: it renders the report and prints the lines you return.
- Entries holding a changed claim. Read no review file: the scope file carries each changed claim with its passages and the deltas say what each fix did. Open an entry only for the context a claim needs (the section a record summary must match, the sentence around a changed clause), with `grep -n` or a ranged Read:
  - entries/2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline.md
  - entries/2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer.md
  - entries/2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills.md
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md
  - entries/2026-12-17/drupal-core-sa-core-2026-020-cve-2026-154269-json-api-access.md
- Run record: runs/2026-12-22/2026-12-22T0355Z-intel.md is yours only where a fix moved a fact its notes state (a code, count, version or field a remediated finding changed). No whole-run checks (19, 20) in a fix-check.
  - - New: Ivanti cloud ITSM credential-database incident (high: a vendor service suspended and customer Entra ID service-principal secrets abused from 2026-12-19, so any constituency tenant that integrated it holds secrets to rotate; the vendor bulletin could not be read, so Ivanti's statements come t…
- Gate result (check_run.py 2026-12-22T0355Z-intel --pre-verify at 2026-12-22T04:58:12Z):
  - PASS quote-literal: 9 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 2 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 23 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 52 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS field-tokens: 4 version(s) or score(s) not on the readable pages of an entry with an unreadable cited page (not machine-checkable; left to the verifier)
  - PASS source-date: 12 source date(s) match the publication date their page marks; 8 page(s) mark none
  - summary: 73 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-22T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-22T0355Z-intel/verification.iter2*.findings.yaml and work/2026-12-22T0355Z-intel/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F8 2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer: The Detection line names only the sign-in table and says 'their Graph requests' with no telemetry class, though the entry's own finding is Graph reconnaissance and mailbox searches. The cited Nomios page (https://www.nomios.co.uk/news-blog… | applied: Detection now carries the Graph activity log correlation, the mail-item-access check in Exchange audit records and Nomios's Microsoft-infrastructure-address caveat, cited to Nomios UK; the IT-Connect restatement sentence and some detail cu…
- 2. F3 2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer: (low confidence) The registry summary's parenthetical names the Ivanti status page and The Hacker News for the whole sentence, but neither carries the database-access fact: the status page says only 'To contain a security incident, Ivanti… | applied: Registry summary parenthetical now names Nomios UK beside the status page and The Hacker News
- 3. F14 2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer: (low confidence) IT-Connect (https://www.it-connect.fr/ivanti-itsm-cyberattaque-microsoft-365/) says of cloud users 'tous les secrets confiés à Ivanti ITSM doivent être considérés comme potentiellement exposés', and the body's own cited Iv… | applied: Exposure reworded to "should treat the secrets it gave the service as potentially exposed", cited to IT-Connect
- 4. F11 runs/2026-12-22/2026-12-22T0355Z-intel: Advisory on the run-record Ivanti note: it names Huntress's post as unreadable, but no source of the Ivanti entry or cached page ties Huntress to the Ivanti incident (THN's two Ivanti articles do not mention Huntress); the Huntress post be… | applied: Dropped Huntress's post from the Ivanti run-record note
- 5. F3 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills: (low confidence) JFrog's prose says 'What stays constant is the `Action-Required` line in the front matter, the hidden blob, and the `RELAY_HOST` and `ANALYZER_PKG` constants', but the same page's image alt text for the sample diff reads '… | applied: Constants described as relay-host and helper-package constants whose values differ between samples, no attacker-chosen names
- 6. F3 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills: (low confidence) JFrog's remediation gives the bound: 'If any of these skills ... ran on a Windows machine or on Linux with a mounted Windows drive, assume the stealer ran and that what it targets is in the operator's hands', and says 'On… | applied: Credential-exposure sentence scoped to a Windows host or a Linux host with a mounted Windows drive and cited to JFrog
- 7. F3 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills: (low confidence) JFrog says 'We can't prove these numbers are fake, since we can't see the telemetry behind them, and we don't know the mechanism', and the entry's own body and sourcing_note keep that hedge ('counts that look artificial').… | applied: Takeaway now "may itself have been gamed"; title already carries no manipulation claim after the rewrite
- 8. F14 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills: (low confidence) JFrog's key points do say 'Each skill tells the agent to run a script on install', but its 'What we don't know' section lists 'Whether the loader is in every one of the roughly 9,100 campaign skills' and it says 'Only the… | applied: Body sentence attributed to JFrog and scoped to the 4,164 confirmed skills; title, headline, summary, registry summary and run-record note scoped the same way
- 9. F3 2026-12-17/drupal-core-sa-core-2026-020-cve-2026-154269-json-api-access: (low confidence) PSA-2026-12-21 makes rotation conditional: 'Sites with a web services module enabled should check their site logs for any secret data that may have been exposed, and if so, rotate any secrets or API keys that are stored in… | applied: Rotation action restores the condition: "where there is any"
- 10. F11 2026-12-17/drupal-core-sa-core-2026-020-cve-2026-154269-json-api-access: The PSA-2026-12-21 remediation (check logs, rotate secrets and API keys, restrict JSON:API access) is now stated three times in the entry: in the Detection line, in the Defender takeaway and again in the '## Update' section's second paragr… | applied: Update section's second paragraph cut to the one clause only it adds (review exposed config entities) and the duplicated config-entity clause dropped; record summary restated to match the section
- 11. F3 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline: (low confidence) eSentire's bullet reads 'Secure the account that owns the application and review its access, including MFA' (https://www.esentire.com/security-advisories/clickdimensions-application-secrets-abused-to-access-microsoft-cloud… | applied: Reworded to "whose access, MFA included, eSentire advises reviewing"
- 12. F11 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: (low confidence) JPCERT/CC's timeline (https://blogs.jpcert.or.jp/en/2026/12/ai_using_nemesiis.html) lists r2.bat as 'Batch file for running Mimikatz: lsadump::sam, lsadump::cache, lsadump::secrets'; the entry maps only T1003.002 (SAM), no… | applied: T1003.004 and T1003.005 added; JPCERT/CC's timeline lists lsadump::cache and lsadump::secrets for the batch file

## Notes from the main agent

None.
