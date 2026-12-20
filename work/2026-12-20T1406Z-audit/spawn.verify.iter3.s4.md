# Brief verify.iter3.s4: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-20T1406Z-audit
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-20T1406Z-audit/scope.iter3.s4.yaml. Write verification.iter3.s4.claims.yaml, verification.iter3.s4.findings.yaml and verification.iter3.s4.notes.yaml under work/2026-12-20T1406Z-audit/ and close with `python3 tools/verify_close.py 2026-12-20T1406Z-audit iter3.s4` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-20T1406Z-audit --diff --out work/2026-12-20T1406Z-audit/verify.iter3.s4.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-08-11/gunra-raas-fortios-mfa-backdoor-linux-prng-recoverable.md (correction, fields actions, body, classification, cves, evidence, sources)
  - entries/2026-08-16/cve-2026-71362-adobe-commerce-customer-account-takeover.md (correction, fields body, headline, sourcing_note, summary, tags, techniques, title)
  - entries/2026-08-31/ai-infrastructure-litellm-ragflow-kestra-intrusions.md (correction, fields body, sources, summary)
  - entries/2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce.md (update, fields affected_products, body, cves, sources, summary)
  - entries/2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol.md (update, fields actions, affected_products, sources, body)
  - entries/2026-12-10/cve-2026-145717-f5-big-ip-apm-unauthenticated-code-execution.md (improvement internal, fields body)
- Run record: runs/2026-12-20/2026-12-20T1406Z-audit.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Audit report: docs/audits/2026-12-20-quality-audit.md belongs to shard s1. Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-20T1406Z-audit --pre-verify at 2026-12-20T17:40:28Z):
  - PASS quote-literal: 8 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-18/cve-2026-86934-claris-filemaker-server-web-publishing-engine: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-85431), so the verifier checks these by hand
  - PASS citation-cve: 27 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 261 date/version/CVSS token(s) found on the page their clause cites
  - PASS citation-tokens: 1 clause(s) cite a page the cache does not hold (not machine-checkable; left to the verifier)
  - PASS field-tokens: 145 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 10 source date(s) match the publication date their page marks; 26 page(s) mark none; 6 not in the cache
  - summary: 79 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-20T1406Z-audit <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-20T1406Z-audit/verification.iter2*.findings.yaml and work/2026-12-20T1406Z-audit/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 17. F5 2026-08-16/cve-2026-71362-adobe-commerce-customer-account-takeover: The correction section attributes a description to Sansec in a sentence with no inline citation; the paragraph's only links are the CISA KEV feed and Adobe's bulletin. Sansec's page (https://sansec.io/research/adobe-commerce-account-takeov… | applied: Sansec citation added to the sentence in the correction section
- 21. F11 2026-08-16/cve-2026-71362-adobe-commerce-customer-account-takeover: Title and summary now say CISA lists the flaw as exploited and cves[].status carries exploited and cisa-kev, but tags carry neither actively-exploited nor cisa-kev (the N-able entry's tags carry both). If tags drive the site's exploited fi… | applied: tags add actively-exploited and cisa-kev
- 33. F3 2026-12-10/cve-2026-145717-f5-big-ip-apm-unauthenticated-code-execution: (low confidence) This is a statement about the current state of a living database record, now with neither the revision nor a read day in the prose (the internal improvement dropped 'as updated on 2026-12-10'). The page prints 'Published D… | applied: Detection and the 2026-12-13 section name the EUVD record's 2026-12-16 update; internal record summary restated
- 39. F5 2026-08-11/gunra-raas-fortios-mfa-backdoor-linux-prng-recoverable: (low confidence) The sentence has no inline citation. CISA gives the system-directory filter's purpose as "To avoid dedicating encryption resources to non-critical files" (Windows paths); "keep the host bootable" is only the Breakglass ana… | applied: encryptor sentence now uses CISA's stated purpose (avoid encrypting non-critical files), cited to the joint advisory
- 42. F11 2026-08-11/gunra-raas-fortios-mfa-backdoor-linux-prng-recoverable: The correction removed the sentence naming 7-Zip, RClone and FileZilla, so "the remote-access and archiving tooling" has no antecedent in the entry. The advisory's Leveraged Tools table (AnyDesk, 7-Zip, RClone, FileZilla) supports the line… | applied: Triage names AnyDesk, 7-Zip, RClone and FileZilla, cited to the joint advisory
- 49. F3 2026-08-31/ai-infrastructure-litellm-ragflow-kestra-intrusions: Microsoft's post (https://www.microsoft.com/en-us/security/blog/2026/08/26/when-ai-infrastructure-becomes-target-securing-gateways-control-points/) says 'Microsoft assesses with high confidence that initial access likely occurred through e… | applied: RAGFlow sentence restores 'likely' and 'if any'

## Notes from the main agent

- N-able 33 (2026-11-10): the twelve N-able CNA records added this pass (https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-126961 to 126972, CVE-2026-129276 to 129287) are JSON API records cached in this fire's body cache; each carries `datePublished` Nov 17, 2026 and its `description`, which is the source for the cves[] affected and auth values of those ids.
- Barracuda (2026-12-17): the indicator table the Detection line points to sits on the advisory page under "Updated December 18, 2026 ... Indicators of compromise (IOCs) have been added"; the page's own date stays 2026-12-16.
- VMSA (2026-11-25): the VCF 5.x (KB344935) and Telco (KB467817) vCenter rows are in VMSA-2026-0012's response matrix on Broadcom 39937 (cached).
- Gunra (2026-08-11): the system-directory purpose ("To avoid dedicating encryption resources to non-critical files"), ChaCha20 + RSA-4096 and the Leveraged Tools table (AnyDesk, 7-Zip, RClone, FileZilla) are on the joint advisory AA26-222A (cached).
- F5 iControl (2026-05-17): the 2026-12-17 section was restored to its original wording on purpose; the 2026-12-20 correction states the current EUVD reading and supersedes it.
