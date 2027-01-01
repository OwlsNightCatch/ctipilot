# Brief verify.iter3.s1: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py`. The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2027-01-01T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2027-01-01T0355Z-intel/scope.iter3.s1.yaml. Write verification.iter3.s1.claims.yaml, verification.iter3.s1.findings.yaml and verification.iter3.s1.notes.yaml under work/2027-01-01T0355Z-intel/ and close with `python3 tools/verify_close.py 2027-01-01T0355Z-intel iter3.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets.md
  - entries/2027-01-01/france-suspends-tax-applications-as-a-wave-of-attacks-hits.md
  - entries/2027-01-01/vis-workone-unpatched-flaw-exploited-as-zero-day-exposes.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2027-01-01T0355Z-intel --diff --out work/2027-01-01T0355Z-intel/verify.iter3.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root.md (update, fields actions, affected_products, body, cves, headline, sources, summary, techniques)
  - entries/2026-12-31/cve-2026-136270-glibc-setuid-programs-keep-output-charset.md (update, fields body, cves, sources, summary, tags)
- Run record: runs/2027-01-01/2027-01-01T0355Z-intel.md is yours only for the deltas on it and the note lines changed since iteration 2, listed below. No whole-run checks (19, 20) in a post-fix pass: the first and confirmation passes run them.
  - No note line changed since iteration 2.
- Gate result (check_run.py, last run in gate.log):
  - summary: 83 pass · 0 warn · 4 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2027-01-01T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2027-01-01T0355Z-intel/verification.iter2*.findings.yaml and work/2027-01-01T0355Z-intel/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. `now:` is the text that stands. CHECK marks a fix that may not have been made. Check every applied fix against its cited passage before you walk the scope.

- 6. F9 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root: The cited security page (https://webmin.com/security/, 2.690 list, credited to Prismiq Security) gives a wider precondition for this bypass: 'If the option to use full PAM conversations is active (which it is not by default), and Webmin al… | applied: sudo logins added to summary, affected field and Exposure, cited to the security page's 2.690 list; section states it; confirmed on the page | now: (no claim row held the quoted text: check the file)
- 7. F8 2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets: The cited eSentire advisory asks for more than the directory-sync secret: 'Delete the client secret for any Foxit application registration in Microsoft Entra ID', having seen secrets used for applications named 'such as "Foxit PDF Editor",… | applied: every Foxit application registration, with the synchronisation caveat, cited to eSentire; summary and headline aligned | now: (no claim row held the quoted text: check the file)
- 8. F3 2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets: (low confidence) Foxit writes 'to access certain customer integration settings and credentials'. The registry summary drops 'certain', the same bound the entry body restored after iteration 1. Fix: 'to access certain customer integration c… | applied: "certain" restored in the registry summary | now: "…authorisation flaw in Foxit Admin Console to access certain customer integration credentials, some Entra ID client secrets among them, detected 29 December 2026; eSentire saw an unknown party use valid client secrets on…"
- 10. F11 2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets: The sentence lost its antecedent: it follows 'review every customer you manage', while eSentire ties it to deletion ('Deleting a secret stops new tokens from being issued with it; tokens already issued keep working until they expire'). Fix… | applied: "Tokens issued before deletion keep working about an hour" | now: "Tokens issued before deletion keep working about an hour ("
- 17. F11 2027-01-01/france-suspends-tax-applications-as-a-wave-of-attacks-hits: The translated evidence quote ends mid-sentence at 'the recent'. The cached CNEWS page carries the whole sentence without a link break: 'Le parquet de Paris soupçonne un «même acteur malveillant» à l'origine des récentes cyberattaques ayan… | applied: whole CNEWS sentence in original and translation | now: (no claim row held the quoted text: check the file)
- 18. F11 2027-01-01/france-suspends-tax-applications-as-a-wave-of-attacks-hits: The prosecutor's 'notamment' (among others) is dropped, and the cited IT-Connect page says '0xRuby a revendiqué le vol de la base de données de parcoursup.gouv.fr', which the entry never says beside the Parcoursup file. Write 'The file 0xR… | applied: "0xRuby published" and "among others" | now: "…attacks on the National Assembly, the cadastre, ANTS (France Titres) and Parcoursup into one investigation and suspects a single actor; the suspect "0xRuby" had claimed, among others, the Assembly and cadastre attacks."

## Notes from the main agent

- The DGFiP page states no date of its own: 2026-12-31 comes from its address, and "30/12/2026" on it is a template stamp.
- verify_in_this_iteration: Webmin sudo-login precondition against webmin.com/security, the "prior to 2.690" list ("Authentication bypass via crafted PAM login requests").
- verify_in_this_iteration: Foxit application-registration wording in action, summary, headline and Exposure against eSentire.
- verify_in_this_iteration: Cinc Exposure sentences on Progress limits and the Ostorlab settings check.
