# Brief verify.iter7.s1: cold-reader verification, iteration 7, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-26T0355Z-intel
- Iteration: 7, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-26T0355Z-intel/scope.iter7.s1.yaml. Write verification.iter7.s1.claims.yaml, verification.iter7.s1.findings.yaml and verification.iter7.s1.notes.yaml under work/2026-12-26T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-26T0355Z-intel iter7.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-26/cve-2026-155261-rocket-terminal-emulator-web-edition.md
  - entries/2026-12-26/cve-2026-160086-and-cve-2026-160087-authentik-authentication.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-26T0355Z-intel --diff --out work/2026-12-26T0355Z-intel/verify.iter7.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-08-19/cve-2026-15748-forminator-forms-unauth-file-upload-rce.md (update, fields actions, body, cves, evidence, headline, sources, sourcing_note, summary, tags, title)
  - entries/2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw.md (update, fields actions, body, cves, headline, sources, sourcing_note, summary)
- Run record: runs/2026-12-26/2026-12-26T0355Z-intel.md is yours only for the deltas on it and the note lines changed since iteration 6, listed below. No whole-run checks (19, 20) in a post-fix pass: the first and confirmation passes run them.
  - No note line changed since iteration 6.
- Gate result (check_run.py 2026-12-26T0355Z-intel at 2026-12-26T06:04:05Z):
  - PASS quote-literal: 18 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 21 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 75 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 74 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 16 source date(s) match the publication date their page marks; 27 page(s) mark none; 12 not in the cache
  - summary: 76 pass · 0 warn · 4 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-26T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-26T0355Z-intel/verification.iter6*.findings.yaml and work/2026-12-26T0355Z-intel/remediation.iter6.txt (check each fix first).

## Deltas

Iteration 6 findings on this brief's entries, numbered as in remediation.iter6.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F8 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw: StepSecurity (https://www.stepsecurity.io/blog/proxmox-cve-2026-157312-spiceterm-console-root) tells VE 8 users to 'Apply steps 4 and 5', and step 5 says of blocking 3128: 'CVE-2026-157866 and CVE-2026-157310 are reached through port 8006… | applied: port 8006 restriction added to actions[1], section and record summary (StepSecurity steps 4 and 5 re-read)
- 2. F9 2026-08-19/cve-2026-15748-forminator-forms-unauth-file-upload-rce: (low confidence) Censys, newly cited, says the operator's Forminator script submits 'a public form with forged field settings that turn a text field into an upload field that accepts PHP'; the analysis, from Wordfence, requires a genuine F… | applied: inference about a smaller form-level triage cut
- 4. F11 2026-08-19/cve-2026-15748-forminator-forms-unauth-file-upload-rce: Reads as if the operator chose not to run the files; Censys says the host names 'stored an uploaded file without running it'. Fix: 'two sites stored its webshell files but did not execute them' (the change line's 'stored webshell files on… | applied: summary, change line and section now say the files were stored but not executed
- 7. F11 2026-08-19/cve-2026-15748-forminator-forms-unauth-file-upload-rce: Older text on an entry updated this fire: composition rationale in reader-facing prose (the next sentences already name the pattern class). Fix: cut the sentence. | applied: composition sentence cut
- 8. F14 2026-12-26/cve-2026-160086-and-cve-2026-160087-authentik-authentication: No page says two. authentik's advisory list (pages 1 and 2) shows eleven advisories dated 25 November, and the 2026.8.7 release notes list eleven security backports. Besides the two covered, at least three are authentication or session fla… | applied: "two authentication flaws" replaced: the releases fix several flaws
- 9. F8 2026-12-26/cve-2026-160086-and-cve-2026-160087-authentik-authentication: Decision: whether a deployment using neither integration must upgrade now. As written it reads as not exposed, but the same releases fix https://github.com/goauthentik/authentik/security/advisories/GHSA-hp5v-fgcf-jhrh ('All deployments are… | applied: session takeover, stage-skip and proxy-provider flaws added from their three advisories (re-read); exposure says the takeover reaches every deployment; priority stays notable (month-old releases, no exploitation reported)
- 10. F11 2026-12-26/cve-2026-155261-rocket-terminal-emulator-web-edition: The fragment is elliptical ('said all releases' of what, affected or not) and cites a notice the page marks as replaced ('the update above replaces this information') next to 'every 10.x release', leaving the reader unsure whether pre-10 r… | applied: replaced first notice no longer quoted

## Notes from the main agent

- https://www.mongodb.com/docs/ops-manager/current/tutorial/upgrade-ops-manager/ is an undated living page; the entry dates it with the day it was read (2026-12-26) and its sources[] publisher says "undated".
- verify_in_this_iteration: every sentence of the authentik entry against the five advisories; the three added ones carry no CVE id.
- verify_in_this_iteration: the MongoDB statement that the release notes list the reset-token fix under 8.0.27 and show none for 7.0.23.
- verify_in_this_iteration: the Proxmox port 8006 addition against StepSecurity.
