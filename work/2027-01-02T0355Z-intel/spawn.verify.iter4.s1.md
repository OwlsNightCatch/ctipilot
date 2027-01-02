# Brief verify.iter4.s1: cold-reader verification, iteration 4, role post-fix

Written by `tools/claim_ledger.py`. The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2027-01-02T0355Z-intel
- Iteration: 4, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2027-01-02T0355Z-intel/scope.iter4.s1.yaml. Write verification.iter4.s1.claims.yaml, verification.iter4.s1.findings.yaml and verification.iter4.s1.notes.yaml under work/2027-01-02T0355Z-intel/ and close with `python3 tools/verify_close.py 2027-01-02T0355Z-intel iter4.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2027-01-02/chatgpt-desktop-uploaded-uncommitted-git-diffs-and-untracked.md
  - entries/2027-01-02/cve-2026-162163-rocket-chat-and-meteor-unauthenticated.md
  - entries/2027-01-02/lupovis-ai-agent-working-files-show-belgian-insurer-data.md
  - entries/2027-01-02/lupovis-crew-server-files-show-a-domain-admin-to-rhysida.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2027-01-02T0355Z-intel --diff --out work/2027-01-02T0355Z-intel/verify.iter4.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering.md (update, fields actions, affected_products, body, cves, entities, evidence, headline, sources)
- Run record: runs/2027-01-02/2027-01-02T0355Z-intel.md is yours only for the deltas on it and the note lines changed since iteration 3, listed below. No whole-run checks (19, 20) in a post-fix pass: the first and confirmation passes run them.
  - No note line changed since iteration 3.
- Gate result (check_run.py, last run in gate.log):
  - summary: 89 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2027-01-02T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2027-01-02T0355Z-intel/verification.iter3*.findings.yaml and work/2027-01-02T0355Z-intel/remediation.iter3.txt (check each fix first).

## Deltas

Iteration 3 findings on this brief's entries, numbered as in remediation.iter3.txt, each with the decision recorded there. `now:` is the text that stands. CHECK marks a fix that may not have been made. Check every applied fix against its cited passage before you walk the scope.

- 1. F8 2027-01-02/lupovis-crew-server-files-show-a-domain-admin-to-rhysida: The entry now names no log for event 5013: the iteration 2 fix removed the 'Application logs: Defender Operational events 5001, 5007 and 5013' line, so a reader cannot tell which channel to watch (detection). Lupovis: 'Defender's own log (… | applied: Triage names Defender Operational event 5013 | now: "**Triage:** an outbound SSH client on a domain controller has no normal cause, and Defender Operational event 5013 (tamper protection blocked a change) on a server means someone is trying to change protected settings ("
- 2. F11 2027-01-02/lupovis-crew-server-files-show-a-domain-admin-to-rhysida: 'Its' follows a sentence whose subject is Defender, so it reads as Defender's driver; the page means the crew's second layer ('The crew expected that, which is why the second layer exists'). Fix: 'The crew's fallback is a vulnerable driver… | applied: names the crew as the subject in both sentences | now: (no claim row held the quoted text: check the file)
- 8. F11 2027-01-02/cve-2026-162163-rocket-chat-and-meteor-unauthenticated: 'later' has no referent since the other advisory's version list was removed: a reader cannot tell later than what. The claim itself holds (GHSA-275v-8m8g-q3wq patched from 8.5.6 to 9.1.0, all below the releases listed in Exposure). Fix: 't… | applied: "the releases listed below close it too" | now: "the releases listed below close it too."

## Notes from the main agent

None.
