# Brief verify.iter1.s6: cold-reader verification, iteration 1, role first

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-27T1406Z-audit
- Iteration: 1, role: first (every claim in scope). Scope file: work/2026-12-27T1406Z-audit/scope.iter1.s6.yaml. Write verification.iter1.s6.claims.yaml, verification.iter1.s6.findings.yaml and verification.iter1.s6.notes.yaml under work/2026-12-27T1406Z-audit/ and close with `python3 tools/verify_close.py 2026-12-27T1406Z-audit iter1.s6` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-27/cve-2026-152679-xwiki-guest-code-execution-wikimanager.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-27T1406Z-audit --diff --out work/2026-12-27T1406Z-audit/verify.iter1.s6.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-05-17/cve-2026-41225-f5-big-ip-big-iq-icontrol-rest-manager-role-a.md (improvement internal, fields body)
  - entries/2026-07-08/beyondtrust-rs-pra-preauth-bypass-cve-2026-40138-cluster.md (correction, fields actions, body, classification, headline, summary, techniques)
  - entries/2026-07-10/citrixbleed-2-dragonforce-iab-kill-chain-stac3725.md (improvement internal, fields body)
  - entries/2026-07-10/m365-conditional-access-gaps-railway-lshiy-campaigns.md (correction, fields actions, body, techniques)
  - entries/2026-07-26/rapid7-exposed-webdav-delivery-lab-cve-2025-33053-clickfix.md (correction, fields body, sources, techniques, title)
  - entries/2026-07-28/cve-2026-16812-arista-velocloud-orchestrator-exploited.md (correction, fields actions, body, cves, sourcing_note, summary)
  - entries/2026-08-10/retelit-qilin-italian-telco-cloud-operator-public-sector.md (correction, fields body, sourcing_note)
  - entries/2026-09-10/cve-2025-25249-fortinet-fortios-capwap-pivotc2-rat.md (correction, fields actions, body, cves, headline, sources, sourcing_note, summary, title)
  - entries/2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command.md (improvement internal, fields evidence)
  - entries/2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be.md (correction, fields actions, headline, summary, body)
- Run record: runs/2026-12-27/2026-12-27T1406Z-audit.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Audit report: docs/audits/2026-12-27-quality-audit.md belongs to shard s1. Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-27T1406Z-audit --pre-verify at 2026-12-27T16:02:06Z):
  - PASS quote-literal: 11 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 20 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 32 date/version/CVSS token(s) found on the page their clause cites
  - PASS citation-tokens: 3 clause(s) cite a page the cache does not hold (not machine-checkable; left to the verifier)
  - PASS field-tokens: 75 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 4 source date(s) match the publication date their page marks; 9 page(s) mark none; 2 not in the cache
  - summary: 82 pass · 4 warn · 2 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-27T1406Z-audit <CVE|name|URL>`.

## Notes from the main agent

- This is the weekly audit. On an updated entry only the claims this fire changed are in scope. Untouched text is context, and a defect in it is `(pre-existing)`.
- SP Page Builder (2026-08-02): the discloser writes that CVE-2026-65876 "is reported to be under active exploitation". CISA-ADP's SSVC of 2026-07-27 says "Exploitation: none" and the flaw is not in KEV. The entry says "reported to be exploited" on purpose.
- Webmin (2026-12-23): 2.690 is out since 2026-12-25 and the finder's repository still announced the proof of concept on 2026-12-27.
- Xen Orchestra (2026-12-02): Vates' pages carry no CVE ids. The ids come from NCSC-CH post 13401 alone.
- HUG outage (2026-12-27): the exposure and takeaway lines are the entry's own advice, not a source's.
- The audit report (`docs/audits/2026-12-27-quality-audit.md`) makes claims about files in this repository. Check them on disk, not on the web. Its line on the closing loop is still open and is written after the loop.
