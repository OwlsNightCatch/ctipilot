# Brief verify.iter3.s1: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py`. The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-28T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-28T0355Z-intel/scope.iter3.s1.yaml. Write verification.iter3.s1.claims.yaml, verification.iter3.s1.findings.yaml and verification.iter3.s1.notes.yaml under work/2026-12-28T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-28T0355Z-intel iter3.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-28/adesso-se-intruders-reached-its-jira-confluence-and-in-house.md
  - entries/2026-12-28/cve-2026-110355-imperia-cms-unauthenticated-server-side.md
  - entries/2026-12-28/pexip-infinity-three-unauthenticated-input-validation-flaws.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-28T0355Z-intel --diff --out work/2026-12-28T0355Z-intel/verify.iter3.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md (update, fields sources, body)
- Run record: runs/2026-12-28/2026-12-28T0355Z-intel.md is yours only for the deltas on it and the note lines changed since iteration 2, listed below. No whole-run checks (19, 20) in a post-fix pass: the first and confirmation passes run them.
  - No note line changed since iteration 2.
- Gate result (check_run.py 2026-12-28T0355Z-intel --pre-verify at 2026-12-28T05:28:17Z):
  - PASS quote-literal: 16 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 7 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 22 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 12 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 13 source date(s) match the publication date their page marks; 9 page(s) mark none; 1 not in the cache
  - summary: 84 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-28T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-28T0355Z-intel/verification.iter2*.findings.yaml and work/2026-12-28T0355Z-intel/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. `now:` is the text that stands. CHECK marks a fix that may not have been made. Check every applied fix against its cited passage before you walk the scope.

- 1. F3 2026-12-28/adesso-se-intruders-reached-its-jira-confluence-and-in-house: adesso's statement hedges the date: "Vorläufige Auswertungen der Protokolle und Logs weisen auf erste Aktivitäten am 18. Dezember hin" (preliminary log analysis points to first activity on 18 December); heise repeats "weisen demnach ... hi… | applied: adesso date hedged: preliminary log analysis points to it | now: "…detected on 21 December 2026 an attack on its Mobile Solutions unit's Jira, Confluence and access-rights tool Aurum; preliminary log analysis points to first activity on 18 December, and the data taken is under review ("
- 7. F3 2026-12-28/pexip-infinity-three-unauthenticated-input-validation-flaws: Introduced by the fix for the iteration 1 count findings: the headline states code execution flatly, but Pexip says CVE-2026-156884 and CVE-2026-138585 'potentially execute code remotely'; only CVE-2026-138599 'allows' it (https://docs.pex… | applied: Pexip headline hedged with "could" | now: "Pexip: three flaws could let attackers without a login run code on Conferencing Nodes; upgrade to 42.2 or 41.3"
- 8. F3 2026-12-28/pexip-infinity-three-unauthenticated-input-validation-flaws: Same dropped hedge in the title: CVE-2026-156884, named in it, is 'allows a remote attacker to cause a software abort resulting in denial of service, and potentially execute code remotely'. Fix: name the class without the effect and withou… | applied: Pexip title names the class without the effect or a count | now: "Pexip Infinity: unauthenticated input validation flaws on Conferencing Nodes (CVE-2026-156884, CVE-2026-138599; CVSS 9.8)"
- 9. F3 2026-12-28/pexip-infinity-three-unauthenticated-input-validation-flaws: The opening body sentence is flat too; the hedge arrives only two sentences later. Fix: 'include three flaws in Pexip's own input validation on Conferencing Nodes that could let an unauthenticated attacker run code.' | applied: Pexip opening sentence hedged | now: "Pexip's November and December 2026 bulletins include three flaws in Pexip's own input validation on Conferencing Nodes that could let an unauthenticated attacker run code."
- 10. F3 2026-12-28/pexip-infinity-three-unauthenticated-input-validation-flaws: The KEV citation added by the fix ends a sentence that also states what Pexip's bulletin rows say, which the CISA feed does not carry (both facts themselves hold: no row reports exploitation, none of the three is in release 2026.12.23). Fi… | applied: exploitation clause cites the Pexip bulletins | now: "), and none of the three was in CISA's catalogue of exploited flaws (release 2026.12.23) ("
- 13. F11 2026-12-28/cve-2026-110355-imperia-cms-unauthenticated-server-side: A status that can change carries no "as of" date. The lookup at verification shows not in KEV (catalogue released 2026-12-23). Fix: "as of 28 December, the CVE is not in CISA's KEV catalogue". | applied: KEV status dated 25 December | now: "Previdian's sensors saw 15 attempts between 29 November and 20 December 2026, which do not show that any target was vulnerable or any attempt succeeded; as of 25 December, the CVE was not in CISA's KEV catalogue ("

## Notes from the main agent

- Halo status page, Pexip pages, Basware case study: no publication date in metadata (see the entries' source dates).
- verify_in_this_iteration: Basware title, headline and summary against Equans and Islington (taken is Islington's, exposed is Equans's).
- verify_in_this_iteration: Pexip headline, title and opening sentence against the bulletin rows.
