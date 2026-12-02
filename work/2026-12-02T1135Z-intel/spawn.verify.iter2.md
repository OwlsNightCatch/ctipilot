# Brief: verification iteration 2 (role: post-fix)

- Run id: 2026-12-02T1135Z-intel
- Iteration: 2, role `post-fix`: the claims the fixes changed, the other claims on each remediated surface, every claim in the defect classes iteration 1 found, and a seeded sample. Read the fetcher's cache; fetch fresh only for changed claims and living advisory pages.
- Today: 2026-12-02, about 12:35 UTC.
- Scope file: work/2026-12-02T1135Z-intel/scope.iter2.yaml (73 claims, one pass). Write outputs to work/2026-12-02T1135Z-intel/verification.iter2.md, verification.iter2.findings.yaml and verification.iter2.claims.yaml (one verdict row per claim in scope).
- New entries (the pCloud entry was renamed after a retitle; its path is the one below):
  - entries/2026-12-02/shibboleth-sp-opensaml-c-critical-forged-session-flaw-in-the.md
  - entries/2026-12-02/pcloud-pass-intrusion-attackers-gained-access-to-an-encrypte.md
- Updated entries (read each whole; the new `## Update` section is at the end):
  - entries/2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection.md (record 2026-12-02T12:04:39Z)
  - entries/2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland.md (record 2026-12-02T12:05:43Z)
  - entries/2026-11-24/babidighost-jailbroken-ai-agent-belgium-france-switzerland.md (record 2026-12-02T12:06:27Z)
- Run record: runs/2026-12-02/2026-12-02T1135Z-intel.md
- Gate result: `python3 tools/check_run.py 2026-12-02T1135Z-intel --pre-verify` exits 0 with 0 FAIL after the fixes below.

## Deltas block (previous iteration's findings with the remediation applied; check these first)

- code: F3
  entry: shibboleth-sp-opensaml-c-critical-forged-session-flaw-in-the
  summary: the Detection sentence on sessions surviving a patch and on rotating an Identity Provider's signing key had no support in the FAQ
  remediation_applied: the sentence is removed
  verify_in_this_iteration: that no remaining sentence in Detection or the takeaway asserts something about sessions or key rotation that the FAQ does not state
- code: F3
  entry: bacs-first-confirmed-ai-agent-attacks-switzerland
  summary: the summary attributed "four of five compromised" to BACS's director
  remediation_applied: summary now says the director told SRF of five confirmed cases and SRF reported four of five compromised
  verify_in_this_iteration: summary, headline, title and body for any remaining attribution of the four-of-five or the ten-institution counts to BACS itself rather than to SRF relaying BACS
- code: F4
  entry: babidighost-jailbroken-ai-agent-belgium-france-switzerland
  summary: the update called Secutec's account the only link between the recycling-centre supplier and the operation
  remediation_applied: sourcing_note and update section now say SOCRadar, Secutec and VRT place the 82-municipality theft on a recycling-centre service provider's central server, and that neither the CCB nor the VVSG confirms the link to this operation
  verify_in_this_iteration: the summary, main analysis, sourcing_note and section for any statement that the supplier breach is or is not the same operation, against SOCRadar's first report, VRT, Secutec, the CCB page and the VVSG page
- code: F5
  entry: babidighost-jailbroken-ai-agent-belgium-france-switzerland
  summary: the section sentence on the CCB's 2026-11-25 remark carried no citation
  remediation_applied: cited to VRT NWS
  verify_in_this_iteration: the cited VRT page carries the remark
- code: F3 (low confidence)
  entry: babidighost-jailbroken-ai-agent-belgium-france-switzerland
  summary: publication date of the CCB list
  remediation_applied: section says the list is current as of 2026-11-30 at 15:00 and no longer dates its publication
  verify_in_this_iteration: the main analysis sentence that says the CCB and Digitaal Vlaanderen published the list on 2026-11-30 is supported by the VVSG page it cites
- code: F3 (low confidence)
  entry: pcloud-pass-intrusion-attackers-gained-access-to-an-encrypte
  summary: title, headline and takeaway said attackers copied the vault
  remediation_applied: all say attackers gained access to an encrypted copy; the takeaway says a copy the attackers may hold
  verify_in_this_iteration: every claim against heise and Clubic
- code: F7
  entry: pcloud-pass-intrusion-attackers-gained-access-to-an-encrypte
  summary: a routine incident entry carried a full set of labelled paragraphs
  remediation_applied: reduced to a two-sentence narrative with a relevance ground and a Defender takeaway
  verify_in_this_iteration: that the entry still states its relevance ground and a specific decision, and nothing more than the incident floor allows
- code: F18 (low confidence)
  entry: mitel-micollab-misa-2026-0012-awv-unauth-command-injection
  summary: actions[0] ordered credential resets on every reachable MiCollab including patched ones
  remediation_applied: the action now orders a log comparison and makes the credential resets conditional on any sign of compromise
  verify_in_this_iteration: the action against APEX Labs and NCSC-NL
- code: F11
  entry: bacs-first-confirmed-ai-agent-attacks-switzerland
  summary: the steer for cantonal and communal estates was extrapolated from one case
  remediation_applied: the clause is removed from the Defender takeaway
  verify_in_this_iteration: that no other sentence extrapolates the one Lugano case to cantonal estates
- code: F11
  entry: mitel-micollab-misa-2026-0012-awv-unauth-command-injection
  summary: body deletions not stated in the record summary
  remediation_applied: the supported-versions caveat in Exposure is restored; the BSI attacker description and an ENISA CVE-record clause stay trimmed under the body field
  verify_in_this_iteration: that nothing the reader needs was lost from the main analysis
