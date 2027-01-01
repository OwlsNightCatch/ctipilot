# Brief verify.iter2.s4: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py`. The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2027-01-01T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2027-01-01T0355Z-intel/scope.iter2.s4.yaml. Write verification.iter2.s4.claims.yaml, verification.iter2.s4.findings.yaml and verification.iter2.s4.notes.yaml under work/2027-01-01T0355Z-intel/ and close with `python3 tools/verify_close.py 2027-01-01T0355Z-intel iter2.s4` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2027-01-01/vis-workone-unpatched-flaw-exploited-as-zero-day-exposes.md
  - entries/2027-01-01/zapier-employee-account-used-to-query-customer-zap.md
- Run record: runs/2027-01-01/2027-01-01T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py, last run in gate.log):
  - summary: 83 pass · 0 warn · 4 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2027-01-01T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2027-01-01T0355Z-intel/verification.iter1*.findings.yaml and work/2027-01-01T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. `now:` is the text that stands. CHECK marks a fix that may not have been made. Check every applied fix against its cited passage before you walk the scope.

- 34. F3 2027-01-01/vis-workone-unpatched-flaw-exploited-as-zero-day-exposes: The NCSC page does not say 'before changing anything': it says 'we urge you to immediatley disconnect it from the internet' and then, in step 1, 'Ensure that you preserve any Logs (Windows Event Logs, IIS-Logs)'. As written the sentence al… | applied: unsupported preservation sentence cut; actions[0] carries log preservation | now: (the sentence no longer stands)
- 35. F3 2027-01-01/vis-workone-unpatched-flaw-exploited-as-zero-day-exposes: Registry product:vis-workone attributes 'Swiss' to NCSC Switzerland, whose post says only 'a web application for time tracking and expense solution from VIS Consulting AG'. Fix: drop 'Swiss' from the registry summary. The fact itself is tr… | applied: "Swiss" removed from the registry summary | now: "Web application for time tracking and expense management from VIS Consulting AG (NCSC Switzerland, 2026-12-31)."
- 36. F5 2027-01-01/vis-workone-unpatched-flaw-exploited-as-zero-day-exposes: No cited page calls the application or VIS Consulting AG Swiss (the NCSC post names only the vendor). Either drop 'Swiss' from the summary, or add https://vis-ag.ch/ as a corroborating source and say in the body that the vendor is VIS Cons… | applied: "Swiss" removed from the entry summary | now: "An unpatched flaw in VIS WorkOne, a time and expense application, is being exploited and lets an unauthenticated attacker access Microsoft 365 credentials. NCSC Switzerland urges disconnecting internet-reachable instanc…"
- 37. F3 2027-01-01/zapier-employee-account-used-to-query-customer-zap: 2026-12-31 is the bulletin's publication date; the primary dates the incident itself: 'query customer records and Zap configuration data accessible through the tool between March 30 and July 27, 2026'. event_date takes the incident's date… | applied: event_date 2026-07-27, the end of the incident window | now: "{"classification": {"credibility": 2, "reliability": "B"}, "event_date": "2026-07-27", "priority": "notable", "techniques": ["T1078", "T1552", "T1213"], "verification": "single-source-victim"}"
- 38. F3 2027-01-01/zapier-employee-account-used-to-query-customer-zap: Dropped hedge (low severity): the page says 'We are directly notifying organizations where we have identified credentials that may have been entered directly into Zap steps.' Fix: 'where it identified credentials that may have been typed i… | applied: "identified credentials that may have been typed into steps" | now: "Configuration of paused and deleted Zaps was queried too, and Zapier is notifying organisations where it identified credentials that may have been typed into steps ("
- 39. F11 2027-01-01/vis-workone-unpatched-flaw-exploited-as-zero-day-exposes: 'that application' has no antecedent in the Triage line, and a server behind NAT signs in to Entra from its public egress IP, not its 'own addresses', so comparing against the server's address would flag every sign-in. Fix: 'WorkOne's Entr… | applied: Triage compares against the server's egress IP | now: "**Triage:** WorkOne's Entra sign-ins should come from the server's outbound (egress) IP, so one from elsewhere is the signal."
- 40. F11 2027-01-01/zapier-employee-account-used-to-query-customer-zap: actions[0] says 'that service' with no service named before it, and the clause restates the Detection line. Fix: 'then check the activity logs of each service it opens, from 30 March, ...', or end the action after 'paused and deleted Zaps… | applied: "the activity logs of each service it opens" | now: "Rotate and revoke every credential typed directly into a Zap step, paused and deleted Zaps included, then check the activity logs of each service it opens, from 30 March, for unexpected API calls."
- 41. F11 2027-01-01/zapier-employee-account-used-to-query-customer-zap: Triage leans on 'unfamiliar client' with no baseline, and the bulletin gives none (it says only 'unexpected API calls or unauthorized access'). Fix: cut ', or one from an unfamiliar client'. | applied: "unfamiliar client" clause cut | now: "**Triage:** your Zaps call these services too, so the signal is a call that no workflow or integration of yours makes."
- 42. F11 2027-01-01/zapier-employee-account-used-to-query-customer-zap: Vendor-side hardening changes nothing a responder does or checks. Fix: keep 'It disabled the access' and cut the SSO/MFA clause. | applied: vendor hardening clause cut | now: "It disabled the access."

## Notes from the main agent

- The DGFiP page states no date of its own: 2026-12-31 comes from its address ("du-31-decembre-2026-au-4"), and "30/12/2026" on it is a template stamp.
- verify_in_this_iteration: d0wnp0ur Detection item on the published hashes and detection rule, against the iVerify page (no hash or rule text may appear in the entry).
- verify_in_this_iteration: Foxit Triage and takeaway against eSentire and the Foxit release.
- verify_in_this_iteration: Brotli Exposure wording was compressed ("an Apple device below its November release"): check nothing it enumerated is lost, the takeaway lists the Apple device classes.
