# Brief verify.iter4.s3: cold-reader verification, iteration 4, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-15T0355Z-intel
- Iteration: 4, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-15T0355Z-intel/scope.iter4.s3.yaml. Write verification.iter4.s3.claims.yaml, verification.iter4.s3.findings.yaml and verification.iter4.s3.notes.yaml under work/2026-12-15T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-15T0355Z-intel iter4.s3` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-15/ai-hulud-plants-ai-coding-agent-hook-files-in-repositories.md
  - entries/2026-12-15/popup-maker-core-1-17-1-to-1-24-0-notification-feed-served.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-15T0355Z-intel --diff --out work/2026-12-15T0355Z-intel/verify.iter4.s3.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap.md (update, fields body, evidence, sources, sourcing_note, summary, techniques)
  - entries/2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw.md (update, fields body, headline, immediate_action, sources, summary, cves)
- Run record: runs/2026-12-15/2026-12-15T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-15T0355Z-intel --pre-verify at 2026-12-15T05:17:38Z):
  - PASS quote-literal: 14 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 1 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 87 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 27 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 17 source date(s) match the publication date their page marks; 6 page(s) mark none; 1 not in the cache
  - summary: 71 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-15T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-15T0355Z-intel/verification.iter3*.findings.yaml and work/2026-12-15T0355Z-intel/remediation.iter3.txt (check each fix first).

## Deltas

Iteration 3 findings on this brief's entries, numbered as in remediation.iter3.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 2. F13 2026-12-15/popup-maker-core-1-17-1-to-1-24-0-notification-feed-served: (low confidence) Wordfence says 'This delivery technique closely resembles the December 2026 ExtendThemes/Kubio notification-feed compromise, but we do not currently have evidence attributing both incidents to the same actor.' Listing the… | applied: Popup Maker entities keeps only its own incident key; references[] carries the ExtendThemes relation Wordfence states.
- 8. F3 2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap: The clause ends on the Inside IT citation only, but the Inside IT article (raw HTML article body, 0 hits for ransomware.live, Mittwoch) never mentions ransomware.live or a Wednesday listing. That date comes from Nau.ch (Keystone-SDA, 2026-… | applied: Booba: the 21 November discovery stays on Inside IT; the ransomware.live comparison is its own sentence cited to Nau.ch ("the Wednesday before Nau.ch's article of 2026-12-11").
- 9. F3 2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap: Unit 42: 'Researchers have found no public affiliate recruitment posts, dark web forum presence or Telegram channels tied to the group, suggesting a private, invite-only network.' The entry drops the bounds 'public' and 'dark web' and cred… | applied: Booba: "researchers found no public affiliate recruitment posts, dark web forum presence or Telegram channels tied to the group" (Unit 42's bounds and attribution).

## Notes from the main agent

- Booba: the Nau.ch article (2026-12-11, Keystone-SDA) says ransomware.live listed the school on the Thursday morning and gave the Wednesday as the attack day ("Die Schule sei am Mittwoch Ziel eines Hackerangriffs geworden"); the entry states "the Wednesday before Nau.ch's article of 2026-12-11".
- DEUTZ: Microsoft's page says the updater "would periodically pull updates from a different domain" than the official deutz.com, and its IOC table says that domain "also hosts the legitimate update service". The hardening sentence was removed.
- Hostile Harbor: T1098.005 is Huntress's own mapping for the authenticator enrolment.
- verify_in_this_iteration: the DEUTZ actions[0] wording now scopes credential rotation to hosts that received the payloads.
