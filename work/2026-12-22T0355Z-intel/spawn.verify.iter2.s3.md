# Brief verify.iter2.s3: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-22T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-22T0355Z-intel/scope.iter2.s3.yaml. Write verification.iter2.s3.claims.yaml, verification.iter2.s3.findings.yaml and verification.iter2.s3.notes.yaml under work/2026-12-22T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-22T0355Z-intel iter2.s3` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-22T0355Z-intel --diff --out work/2026-12-22T0355Z-intel/verify.iter2.s3.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce.md (update, fields cves, summary, body)
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md (update, fields sources, techniques, body)
- Run record: runs/2026-12-22/2026-12-22T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-22T0355Z-intel --pre-verify at 2026-12-22T04:48:02Z):
  - PASS quote-literal: 9 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 2 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 24 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 52 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS field-tokens: 4 version(s) or score(s) not on the readable pages of an entry with an unreadable cited page (not machine-checkable; left to the verifier)
  - PASS source-date: 12 source date(s) match the publication date their page marks; 8 page(s) mark none
  - summary: 73 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-22T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-22T0355Z-intel/verification.iter1*.findings.yaml and work/2026-12-22T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 11. F3 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: JPCERT/CC: 'we identified 145 targeted servers, although the actual number may have been higher.' The clause drops the floor-count hedge. Also 'On several servers it investigated it found a prompt ... with a generated list of 10,000 target… | applied: at least 145 targets; prompts and lists on several servers, the 10,000-address prompt on one
- 12. F3 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: (low confidence) Seqrite's executive summary does say 'Event ID 3005 / 3007 on /?x match DeviceHealth_<ID> folder creation to the exact second', but its own detail contradicts 'each' and the 3007 half: the wave table shows second folders c… | applied: Attributed to Seqrite, 3005 tied to the folder creation of each wave, 3007 stated as separate compilation-failure records
- 13. F11 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: The new section's JPCERT case describes Mimikatz runs (sekurlsa::logonpasswords; lsadump::sam, cache, secrets) and Hashcat password cracking, which the entry's techniques[] does not map (no T1003.001/T1003.002, no T1110.002). Advisory: add… | applied: T1003.001, T1003.002 and T1110.002 added to techniques
- 14. F3 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline: The status page (cached body and a fresh WebFetch) carries the offline notice, the quoted words and the advice, but not 'formerly ClickDimensions' nor Dynamics 365 or marketing automation: the only Microsoft product it names is Entra ID. T… | applied: Identity clause cited to The Hacker News and eSentire, status page keeps the offline notice
- 15. F3 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline: eSentire hedges: 'Anyone who holds a valid copy of the secret could therefore sign in as that application with extensive access to Dynamics 365 data.' The entry drops 'could' and states it as what happens. Write 'could sign in'. | applied: could sign in
- 17. F3 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline: (low confidence) The 2026-12-18 start is eSentire's: 'According to public reporting, a threat actor has been abusing ClickDimensions customer application secrets across multiple organizations since December 18th. eSentire has observed matc… | applied: Title attributes the 2026-12-18 start to eSentire
- 18. F3 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline: (low confidence) Same clause as the title: only eSentire's page carries 'since December 18th', and it attributes that to unnamed 'public reporting'; The Hacker News's Huntress account has no date. Attribute the date to eSentire in the summ… | applied: Summary attributes the date to eSentire and Huntress separately
- 19. F3 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline: (low confidence) The registry summary repeats the title's clause; the 2026-12-18 date is eSentire's, and The Hacker News's Huntress account carries none. Align it with whatever the title and summary are changed to. | applied: Registry summary aligned
- 20. F8 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline: The cited eSentire advisory reports data being downloaded from Dynamics 365 in some environments, the impact a Tier 2 responder needs to decide whether to scope a data-access review. The body and Detection line state only token use and sec… | applied: eSentire's file-download clause added to the body; Detection unchanged, as the page gives no Dynamics 365 data-access review

## Notes from the main agent

None.
