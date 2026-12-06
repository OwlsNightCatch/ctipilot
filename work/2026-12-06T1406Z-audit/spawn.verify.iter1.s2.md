# Brief verify.iter1.s2: cold-reader verification, iteration 1, role first

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-06T1406Z-audit
- Iteration: 1, role: first (every claim in scope). Scope file: work/2026-12-06T1406Z-audit/scope.iter1.s2.yaml. Write verification.iter1.s2.claims.yaml, verification.iter1.s2.findings.yaml and verification.iter1.s2.notes.yaml under work/2026-12-06T1406Z-audit/ and close with `python3 tools/verify_close.py 2026-12-06T1406Z-audit iter1.s2` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-06T1406Z-audit --diff --out work/2026-12-06T1406Z-audit/verify.iter1.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-10-02/cve-2026-76504-cisco-catalyst-sd-wan-manager-auth-bypass-kev.md (correction, fields sources, body)
  - entries/2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack.md (correction internal, fields sources, sourcing_note)
  - entries/2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo.md (update, fields cves, body)
  - entries/2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline.md (update, fields actions, body, cves, headline, sources, summary)
  - entries/2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce.md (update, fields affected_products, body, entities, summary)
  - entries/2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws.md (update, fields affected_products, body, entities, sources, summary, title, evidence)
  - entries/2026-11-20/php-8-5-13-release-fpm-request-smuggling-session-flaws.md (update, fields affected_products, body, entities, sources)
  - entries/2026-11-20/vmware-vcenter-cve-2026-123890-auth-bypass-exploited-gtig.md (improvement internal, fields evidence, sources)
  - entries/2026-11-24/f5-big-ip-six-unauth-tmm-stack-overflows-engineering-hotfix.md (improvement internal, fields cves)
  - entries/2026-11-28/cacti-1-2-31-4http2root-guest-session-rce-zero-day.md (update, fields body, evidence, sourcing_note, summary)
  - entries/2026-11-28/sap-github-environment-intrusion-project-granite.md (improvement internal, fields body, evidence, sources)
- Run record: runs/2026-12-06/2026-12-06T1406Z-audit.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Audit report: docs/audits/2026-12-06-quality-audit.md belongs to shard s1. Open it only for a fact one of your claims rests on.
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
