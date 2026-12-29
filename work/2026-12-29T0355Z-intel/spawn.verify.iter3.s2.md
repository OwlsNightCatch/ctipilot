# Brief verify.iter3.s2: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py`. The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-29T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-29T0355Z-intel/scope.iter3.s2.yaml. Write verification.iter3.s2.claims.yaml, verification.iter3.s2.findings.yaml and verification.iter3.s2.notes.yaml under work/2026-12-29T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-29T0355Z-intel iter3.s2` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-29/ansible-galaxy-compromised-through-a-zero-day.md
  - entries/2026-12-29/city-of-lausanne-detected-a-cyberattack-website-and-velobox.md
  - entries/2026-12-29/cve-2026-160954-sogo-unauthenticated-sql-injection-through.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-29T0355Z-intel --diff --out work/2026-12-29T0355Z-intel/verify.iter3.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-18/cve-2026-152654-sonicwall-sma-1000-management-api.md (update, fields body, cves, evidence, headline, rule_admission, sources, sourcing_note, summary, tags, title)
  - entries/2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated.md (update, fields actions, body, cves, evidence, sources, sourcing_note, summary)
  - entries/2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication.md (update, fields actions, body, headline, sources, summary)
- Run record: runs/2026-12-29/2026-12-29T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-29T0355Z-intel --pre-verify at 2026-12-29T05:46:46Z):
  - PASS quote-literal: 30 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 6 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 2 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 107 date/version/CVSS token(s) found on the page their clause cites
  - PASS citation-tokens: 6 clause(s) cite a page the cache does not hold (not machine-checkable; left to the verifier)
  - PASS field-tokens: 112 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 15 source date(s) match the publication date their page marks; 30 page(s) mark none; 2 not in the cache
  - summary: 88 pass · 1 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-29T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-29T0355Z-intel/verification.iter2*.findings.yaml and work/2026-12-29T0355Z-intel/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. `now:` is the text that stands. CHECK marks a fix that may not have been made. Check every applied fix against its cited passage before you walk the scope.

- 12. F3 2026-12-18/cve-2026-152654-sonicwall-sma-1000-management-api: The restored summary clause drops the condition on operating-system takeover. SonicWall: 'On appliances where SSH is reachable, the attacker may be able to take control of the underlying operating system.' The body keeps it. Fix: 'maybe th… | applied: SonicWall summary limits operating-system takeover to appliances where SSH is reachable. | now: "…on 28 December 2026. It lets attackers read and change settings, maybe the OS too where SSH is reachable. SonicWall calls exploitation unconfirmed. Fixed in 12.4.3-04052; 12.5.0-03082 and earlier 12.5.x are unaffected."
- 20. F8 2026-12-29/ansible-galaxy-compromised-through-a-zero-day: No surface says to keep the evidence or to hold off re-downloading, and both change what a responder does. StepSecurity (cited): "Do not re-download from Galaxy when it returns until Red Hat publishes which versions, if any, were affected.… | applied: Ansible takeaway keeps synced caches unpurged and holds off re-downloading until Red Hat names affected versions. | now: "**Defender takeaway:** community content on Galaxy is unsigned, so signature checks do not help."
- 21. F18 2026-12-29/ansible-galaxy-compromised-through-a-zero-day: The action lists roles but its only integrity check (archive checksums) does not fit them. https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure: "Check roles. Roles download their code from GitH… | applied: Ansible actions[0] adds the role-repository check and was tightened. | now: "…and roles pulled from Galaxy since 7 December, mirrors and caches included. Check each role came from the repository you expect, and compare collection archive SHA-256 checksums with those recorded at approval or, faili…"
- 22. F18 2026-12-29/ansible-galaxy-compromised-through-a-zero-day: The sign to look for is dropped, so the review has no criterion. StepSecurity (cited): "review imports since 7 December for collections with doc fragments or filter plugins". Fix: "review imports since 7 December for collections with doc f… | applied: Self-hosted action names doc fragments and filter plugins as what to review imports for. | now: "…Automation Hub that accepts uploads: set run_ansible_doc = False in the importer configuration, review imports since 7 December for collections with doc fragments or filter plugins, and rotate import-worker credentials."
- 23. F8 2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated: The affected range is 9.0.7.5 to 9.0.9.10, but no surface says that such an install has no HotFix of its own and has to move to a 9.0.10 build. A team on 9.0.9.x has no "9.0.10 patch level". https://advisories.orangecyberdefense.com/api/ad… | applied: Evidian action, summary, change line and section say an older install has to move to a listed 9.0.10 build, since Orange lists HotFixes only there. | now: "…user. On-premise 9.0.7.5 to 9.0.9.10 and SaaS up to 2026-12-14 are affected. Install the 9.0.10 Evolution 10 HotFix for your patch level, moving older installs to 9.0.10, and revoke FIDO2 credentials no user enrolled."
- 26. F3 2026-12-29/ansible-galaxy-compromised-through-a-zero-day: (low confidence) StepSecurity states the process view for its own CI monitor ("select Network Events. Search for galaxy. Downloads from Galaxy show up as two connections from the ansible-galaxy process (shown as python3)"). A proxy log car… | applied: Ansible detection separates what a proxy log shows from the process view of a CI network monitor. | now: "**Detection:** proxy logs since 7 December show Galaxy downloads as connections to `galaxy.ansible.com` for the API and `ansible-galaxy-ng.s3.dualstack.us-east-1.amazonaws.com` for the archive; a CI network monitor show…"
- 29. F11 2026-12-29/ansible-galaxy-compromised-through-a-zero-day: A status that can change carries no date in the summary. Fix: "the registry is offline as of 28 December" (the date of the forum update). | applied: Ansible summary says the registry is offline as of 28 December. | now: "…compromised Ansible Galaxy's production infrastructure through a zero-day, and the registry is offline as of 28 December. Verify every collection downloaded since 7 December, including mirrored or cached copies."
- 32. F11 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication: This fire removed "reported" from the headline ("exploitation attempts reported on ..." before), although the attempts still rest on one vendor's sensors alone (sourcing_note; https://previdian.com/CVE-2026-94182: "Exploitation attempts ob… | applied: PaperCut 94182 headline restores "reported". | now: "PaperCut NG/MF: exploitation attempts reported on an unauthenticated token flaw; install 26.0.8 or 25.0.15"

## Notes from the main agent

- The W3C incident post (w3.org/blog/2026/security-incident-of-19-20-december-2026/) answers 403 to the container; it reads through WebFetch.
- The Citrix incident notice on community.citrix.com answers 403 from here; its full text is in the run's cached RSS feed (work/2026-12-29T0355Z-intel/quote-bodies/).
- A CVE-record page (cve.org) is not citable on an entry first published before ADR 0055; the gate refuses it.
