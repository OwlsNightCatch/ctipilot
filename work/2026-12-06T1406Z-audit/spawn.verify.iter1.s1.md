# Brief verify.iter1.s1: cold-reader verification, iteration 1, role first

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-06T1406Z-audit
- Iteration: 1, role: first (every claim in scope). Scope file: work/2026-12-06T1406Z-audit/scope.iter1.s1.yaml. Write verification.iter1.s1.claims.yaml, verification.iter1.s1.findings.yaml and verification.iter1.s1.notes.yaml under work/2026-12-06T1406Z-audit/ and close with `python3 tools/verify_close.py 2026-12-06T1406Z-audit iter1.s1` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-06T1406Z-audit --diff --out work/2026-12-06T1406Z-audit/verify.iter1.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-08-20/cve-2026-73570-zimbra-snmp-command-injection-exploited.md (update, fields body, sources, summary, techniques)
  - entries/2026-10-15/fake-watchguard-vpn-client-site-credential-capture.md (improvement internal, fields entities)
  - entries/2026-10-28/deadtag-expired-tag-domains-coruna-darksword-iphone-kits.md (update, fields body, summary)
  - entries/2026-11-17/optimjack-poisoned-vendor-scripts-skimmer-iphone-router.md (improvement internal, fields evidence)
  - entries/2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection.md (update, fields body, evidence, references, sourcing_note, actions)
  - entries/2026-11-24/azure-api-management-classic-secrets-exposed-nsm-advisory.md (improvement, fields body, cves)
  - entries/2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland.md (update, fields body, evidence, headline, sources, summary, title, sourcing_note)
  - entries/2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root.md (improvement internal, fields sources, body)
  - entries/2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol.md (update, fields body, cves, headline, sourcing_note, summary, tags)
  - entries/2026-12-01/unit42-cyberav3ngers-tgr-sta-1128-vps-staging-exposed-plcs.md (correction, fields body)
  - entries/2026-12-02/shibboleth-sp-opensaml-c-critical-forged-session-flaw-in-the.md (correction, fields body, sources, sourcing_note)
  - entries/2026-12-02/vbulletin2shell-cve-2026-137330-unauthenticated-one-request.md (update, fields body, sources, sourcing_note, summary)
- Run record: runs/2026-12-06/2026-12-06T1406Z-audit.md (yours: the truth of its notes and the whole-run checks 19 and 20)
- Audit report: docs/audits/2026-12-06-quality-audit.md (yours: every checkable claim it makes about entries, records, findings files and state holds on disk, its counts match the generated facts line, check 19)
- Gate result (check_run.py 2026-12-06T1406Z-audit --pre-verify at 2026-12-06T15:34:58Z):
  - PASS quote-literal: 5 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 8 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 2 clause(s) cite a page the cache does not hold (not machine-checkable; left to the verifier)
  - PASS field-tokens: 32 version(s) in fix fields found on the entry's cited pages
  - PASS source-date: 3 source date(s) match the publication date their page marks; 5 page(s) mark none; 1 not in the cache
  - summary: 66 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-06T1406Z-audit <CVE|name|URL>`.

## Notes from the main agent

- This is the quality audit's closing loop. The audit report `docs/audits/2026-12-06-quality-audit.md` makes checkable claims about files, records and state on disk: confirm each against the repository (entries' `updates[]`, `entities/registry.yaml`, `sources/sources.json`, `tools/*.py` and their tests, `work/2026-12-06T1406Z-audit/` truth-pass and re-sweep files).
- Pages without a metadata date: CERT-FR CERTFR-2026-ALE-018 prints "Date de la première version 02 décembre 2026" and "Date de la dernière version 03 décembre 2026" in its visible text; Midnight Blue's AK-SM 800A post prints only "November, 2026"; the SWITCH AAI Shibboleth guide prints no date.
- lore.kernel.org answers the container with an Anubis proof-of-work page on every transport (cached bodies included), so the nfs2root kernel-announcement versions are not machine-checkable here; the EUVD record and the distribution pages the entry cites carry the same fixed releases.
- The ChannelPartner page (dpa wire, 2026-11-27) replaces the tagesschau.de copy of the same dpa report on the SAP entry, which now serves a section landing page.
- Three legacy entries (2026-05-23 FIOD, 2026-05-28 FBI flash, 2026-06-06 Luna Moth) were deliberately left unchanged; the run record and report say why.
