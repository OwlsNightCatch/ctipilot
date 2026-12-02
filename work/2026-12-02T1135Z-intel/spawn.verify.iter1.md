# Brief: verification iteration 1 (role: first)

- Run id: 2026-12-02T1135Z-intel
- Iteration: 1, role `first`: every claim in scope, fresh page reads.
- Today: 2026-12-02, about 12:15 UTC.
- Scope file: work/2026-12-02T1135Z-intel/scope.iter1.yaml (87 claims, one pass, no shards). Write your outputs to work/2026-12-02T1135Z-intel/verification.iter1.md, verification.iter1.findings.yaml and verification.iter1.claims.yaml (one verdict row per claim in scope).
- New entries:
  - entries/2026-12-02/shibboleth-sp-opensaml-c-critical-forged-session-flaw-in-the.md
  - entries/2026-12-02/pcloud-pass-intrusion-attackers-copied-encrypted-vault-data.md
- Updated entries (read each whole, check the new `## Update` section at the end, every field in the record's `fields`, and that the record's summary states what the section states):
  - entries/2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection.md (update record 2026-12-02T12:04:39Z)
  - entries/2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland.md (update record 2026-12-02T12:05:43Z)
  - entries/2026-11-24/babidighost-jailbroken-ai-agent-belgium-france-switzerland.md (update record 2026-12-02T12:06:27Z)
- Run record: runs/2026-12-02/2026-12-02T1135Z-intel.md
- Gate result: `python3 tools/check_run.py 2026-12-02T1135Z-intel --pre-verify` exits 0 with 0 FAIL. `quote-literal` found the entries' evidence quotes verbatim on their cited pages except the NCSC-NL CSAF JSON record (https://advisories.ncsc.nl/csaf/v2/2026/ncsc-2026-0514.json), whose Dutch quotes were not machine-checkable and need your hand check (the `url --direct` fetch caches it). `citation-cve` and `citation-tokens` pass, with clauses citing pages the cache does not hold left to you.
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-02T1135Z-intel <CVE|name|URL>` as in Phase 1.
- Points the composer wants checked hard: the Shibboleth advisory has no CVE id and gives no affected-version range (CERT-FR says versions before 3.6.1); the pCloud entry rests on a customer e-mail relayed by Clubic and heise; the three updates carry claims whose owner must stay visible (NCSC-NL's assessment on patched systems, SRF's paraphrase of BACS, the CCB list count of 143 against SOCRadar's 82).
