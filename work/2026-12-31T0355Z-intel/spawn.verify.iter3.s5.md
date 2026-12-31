# Brief verify.iter3.s5: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py`. The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-31T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-31T0355Z-intel/scope.iter3.s5.yaml. Write verification.iter3.s5.claims.yaml, verification.iter3.s5.findings.yaml and verification.iter3.s5.notes.yaml under work/2026-12-31T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-31T0355Z-intel iter3.s5` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-31/cve-2026-81735-ui-tars-mcp-servers-open-to-the-network.md
  - entries/2026-12-31/cve-2026-93584-otrs-external-survey-endpoint-unauthenticated.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-31T0355Z-intel --diff --out work/2026-12-31T0355Z-intel/verify.iter3.s5.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-08-24/synkloader-teams-helpdesk-impersonation-six-module-loader.md (update, fields body, evidence, sources, sourcing_note, techniques, verification)
  - entries/2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root.md (update, fields actions, body, cves, headline, sources, summary, tags, title)
  - entries/2026-12-28/blackboard-lms-unauthorised-access-to-some-customer.md (update, fields actions, body)
- Run record: runs/2026-12-31/2026-12-31T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-31T0355Z-intel at 2026-12-31T05:59:33Z):
  - PASS quote-literal: 35 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 34 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 160 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 186 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 29 source date(s) match the publication date their page marks; 58 page(s) mark none; 5 not in the cache
  - summary: 81 pass · 0 warn · 4 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-31T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-31T0355Z-intel/verification.iter2*.findings.yaml and work/2026-12-31T0355Z-intel/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. `now:` is the text that stands. CHECK marks a fix that may not have been made. Check every applied fix against its cited passage before you walk the scope.

- 17. F5 2026-08-24/synkloader-teams-helpdesk-impersonation-six-module-loader: The Watch sentence stands after the citation, which covers only what precedes it, and the narrative does not state the 9-character folders, the Downloads location or --include-after. The page carries them ("from 9-character folders under %… | applied: citation repeated after the Watch sentence | now: "Watch for python(w).exe in a random 9-character folder under %LOCALAPPDATA%, and azcopy.exe from Downloads with `--include-after` and a long extension list ("
- 18. F8 2026-08-24/synkloader-teams-helpdesk-impersonation-six-module-loader: The record summary now states much less than its section: the iter1 fix for finding 137 dropped the three confirmed intrusions and the 28-extension azcopy upload of about 43.8 GB, which is the substance of the delta (cited page: "The campa… | applied: record summary states intrusions and upload | now: (no claim row held the quoted text: check the file)
- 33. F3 2026-12-31/cve-2026-81735-ui-tars-mcp-servers-open-to-the-network: The only cited page (StepSecurity) conditions the rotation: 'If you find signs of access, rotate the SSH keys, cloud credentials and tokens that the user could read, from a different machine.' The entry drops the condition. Pluto carries t… | applied: takeaway now follows Pluto: investigate, then rotate | now: "**Defender takeaway:** where a server was ever reachable, investigate it for unexpected child processes, then rotate the SSH keys, cloud credentials and tokens its user could read ("
- 35. F3 2026-12-31/cve-2026-81735-ui-tars-mcp-servers-open-to-the-network: The summary drops the condition that decides exposure: Pluto says 'In HTTP mode, the MCP servers that ship with UI-TARS-desktop listen on every network interface', and over stdio nothing listens. Headline and body keep it. Write 'In HTTP m… | applied: summary opens In HTTP mode | now: "In HTTP mode, ByteDance's UI-TARS MCP servers listened on all interfaces without authentication (CVE-2026-81735), listed by VulnCheck as exploited. The filesystem server keeps unfixed path flaws."
- 48. F11 2026-12-28/blackboard-lms-unauthorised-access-to-some-customer: The record summary states less than its section: it omits that the platform is restored for the vast majority and that customers not on the new SAML configuration still have steps to take, which is why actions changed. Add that sentence. | applied: record summary amended | now: "…Bahrain, France, the Netherlands, the United Kingdom and Ireland, through behaviour that included single sign-on forgery, and that, on its investigation to date, technical integrations were not part of the vector." | CHECK: this claim is unchanged since the finding
- 65. F3 2026-12-31/cve-2026-93584-otrs-external-survey-endpoint-unauthenticated: Iteration 1 finding 149 is not fixed: the sentence still names neither the revision date nor the read date, so it is the undated 'later updated' form. A reader cannot tell when OTRS began reporting exploitation, and NCSC-NL reported none o… | applied: revised on 2026-12-30 | now: "OTRS's advisory, revised on 2026-12-30, states that CVE-2026-93584 is currently exploited."
- 71. F8 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root: (low confidence) The interim step was written for CVE-2026-156569 and does not close the CVE this fire added. Webmin's page gives CVE-2026-158983 as sudo login enabled with 'full PAM conversations or local authentication', so switching PAM… | applied: interim step does not cover CVE-2026-158983 | now: "…to 2.690 or later (Usermin 2.590); until then turn off 'Support full PAM conversations?' after confirming another login path, and limit the Webmin port to trusted addresses; that step does not cover CVE-2026-158983."
- 72. F16 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root: (low confidence) This fire set the flaw to exploited (pre-auth root on a management interface, fix released) and left the priority at notable. The calibration bar gives 'high' for such a flaw where a default setting already protects, and t… | declined: keep notable: both settings are non-default and doubt resolves to notable (priority bar)

## Notes from the main agent

None.
