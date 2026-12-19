# Brief verify.iter4: cold-reader verification, iteration 4, role fix-check

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-19T0355Z-intel
- Iteration: 4, role: fix-check (only the claims the early-exit fixes changed and the sentences that restate them: is each fix right, and did it add nothing new). Scope file: work/2026-12-19T0355Z-intel/scope.iter4.yaml. Write verification.iter4.claims.yaml, verification.iter4.findings.yaml and verification.iter4.notes.yaml under work/2026-12-19T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-19T0355Z-intel iter4` in the same call: it renders the report and prints the lines you return.
- Entries holding a changed claim. Read no review file: the scope file carries each changed claim with its passages and the deltas say what each fix did. Open an entry only for the context a claim needs (the section a record summary must match, the sentence around a changed clause), with `grep -n` or a ranged Read:
  - entries/2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering.md
  - entries/2026-12-19/university-of-basel-reports-theft-of-about-54-000-personal.md
  - entries/2026-11-26/1password-employee-github-account-backend-compromise.md
  - entries/2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve.md
  - entries/2026-12-17/lausanne-public-transport-operator-tl-confirms-a-cyberattack.md
- Run record: runs/2026-12-19/2026-12-19T0355Z-intel.md is yours only where a fix moved a fact its notes state (a code, count, version or field a remediated finding changed). No whole-run checks (19, 20) in a fix-check.
  - No note line changed since iteration 3.
- Gate result (check_run.py 2026-12-19T0355Z-intel --pre-verify at 2026-12-19T05:39:27Z):
  - PASS quote-literal: 20 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 6 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 51 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 50 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 16 source date(s) match the publication date their page marks; 6 page(s) mark none; 6 not in the cache
  - summary: 74 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-19T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-19T0355Z-intel/verification.iter3*.findings.yaml and work/2026-12-19T0355Z-intel/remediation.iter3.txt (check each fix first).

## Deltas

Iteration 3 findings on this brief's entries, numbered as in remediation.iter3.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F3 2026-11-26/1password-employee-github-account-backend-compromise: The root-cause report (https://1password.com/blog/security-incident-root-cause-remediation-nov-2026) limits this fix to Linux: 'Linux devices can sign into sensitive company resources only if they are running the full and mandated security… | applied: takeaway says "refuse access from Linux devices without the full security tooling", the root-cause report's own limit (re-read: "Linux devices can sign into sensitive company resources only if they are running the full and mandated securit…
- 2. F3 2026-11-26/1password-employee-github-account-backend-compromise: (low confidence) The Detection line says 'the attacker's path shows in audit logs as ... changes to rulesets, environments or repository secrets', cited to https://1password.com/blog/security-incident-technical-analysis-nov-2026. The page… | applied: the Detection line's attacker-path list drops "changes to rulesets, environments or repository secrets" (the technical analysis shows ruleset reads and secret-name listings, not changes)
- 3. F3 2026-11-26/1password-employee-github-account-backend-compromise: (low confidence) The root-cause report says 'We have also engaged CrowdStrike to validate our investigation, containment, and remediation. While their work is ongoing ...', and the update post's 2026-12-17 line says 'We have completed our… | applied: "CrowdStrike's work is ongoing" instead of "the investigation, which is ongoing"
- 4. F3 2026-12-19/university-of-basel-reports-theft-of-about-54-000-personal: Only OnlineReports carries the warning ('Sie ruft die betroffenen Personen zu erhöhter Wachsamkeit gegenüber betrügerischen E-Mails, SMS und Telefonanrufen auf'). The ATS/Blick text (https://www.blick.ch/fr/suisse/universite-de-bale-54000-… | applied: the fraud-warning clause is cited to OnlineReports alone, Blick stays on the "who is behind the attack and whether the data was published are unknown" clause
- 5. F3 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve: (low confidence) The 2026-12-17 section asserts a revision of the HF5 notice with no date and no citation. The cited notice (https://security-advisory.acronis.com/updates/UPD-2612-a721-d5bc) prints no revision label and only gives 1.9.3.10… | applied: the 2026-12-17 section drops the revised-build pointer; it stays at Help Net Security's 2026-12-16 read, and the 2026-12-19 section carries the move to 1.9.3.1039
- 6. F3 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve: (low confidence) The credential-replacement step is stated only in the cPanel & WHM plugin's HF5 notice (https://security-advisory.acronis.com/updates/UPD-2612-a721-d5bc: 'If you suspect that the system may have been compromised, replace t… | applied: actions[0] scopes the credential replacement to a cPanel & WHM server (the HF5 notice for the plugin states it; the Plesk notice does not)
- 7. F11 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve: (low confidence) 'now' is a relative status in a summary; the Plesk notice UPD-2612-2b75-effa is dated 2026-12-17, so 'and Acronis asks for build 1.8.13.666 in its 2026-12-17 notice' is absolute. | applied: summary says "a 2026-12-17 notice asks for build 1.8.13.666", and one word is cut elsewhere to hold the 100-word limit
- 8. F4 2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering: (low confidence) Neither cited page states an authentication requirement for CVE-2026-114461: the Keycloak 26.8.3 notes only title it 'Authentication Bypass to 0-click Account Takeover in Keycloak WebAuthn Passwordless Authenticator', and… | applied: CVE-2026-114461 auth set to post-auth: re-read the CNA record, whose vector is AV:N/AC:L/PR:L/UI:N and whose description has the attacker swap their own identity for the victim's during authentication, the same reading the entry applies to…
- 9. F11 2026-12-17/lausanne-public-transport-operator-tl-confirms-a-cyberattack: Both are statuses that change, written in the present tense with no 'as of' date, while the pages that carry them (blue News and Watson, 2026-12-18) state them for that day only ('ne sont pour l'heure pas en mesure de contacter directement… | applied: summary and Exposure of the tl entry say "as of 2026-12-18"

## Notes from the main agent

None.
