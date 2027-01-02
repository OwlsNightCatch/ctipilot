# Brief verify.iter3.s1: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py`. The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2027-01-02T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2027-01-02T0355Z-intel/scope.iter3.s1.yaml. Write verification.iter3.s1.claims.yaml, verification.iter3.s1.findings.yaml and verification.iter3.s1.notes.yaml under work/2027-01-02T0355Z-intel/ and close with `python3 tools/verify_close.py 2027-01-02T0355Z-intel iter3.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2027-01-02/lupovis-ai-agent-working-files-show-belgian-insurer-data.md
  - entries/2027-01-02/lupovis-crew-server-files-show-a-domain-admin-to-rhysida.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2027-01-02T0355Z-intel --diff --out work/2027-01-02T0355Z-intel/verify.iter3.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering.md (update, fields actions, affected_products, body, cves, entities, evidence, headline, sources)
  - entries/2027-01-01/france-suspends-tax-applications-as-a-wave-of-attacks-hits.md (update, fields body, evidence, headline, sources, summary, techniques, title)
- Run record: runs/2027-01-02/2027-01-02T0355Z-intel.md is yours only for the deltas on it and the note lines changed since iteration 2, listed below. No whole-run checks (19, 20) in a post-fix pass: the first and confirmation passes run them.
  - No note line changed since iteration 2.
- Gate result (check_run.py, last run in gate.log):
  - summary: 89 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2027-01-02T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2027-01-02T0355Z-intel/verification.iter2*.findings.yaml and work/2027-01-02T0355Z-intel/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. `now:` is the text that stands. CHECK marks a fix that may not have been made. Check every applied fix against its cited passage before you walk the scope.

- 5. F11 2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering: The record summary states less than its section, which adds that Siemens advises disabling external identity providers, reviewing users created or linked through them and signing out all realm sessions (check 10d). The change line carries… | applied: record summary adds the advice to disable external identity providers | now: "…Industrial Edge Management embeds the vulnerable Keycloak component: Pro V1, Pro V2 and Virtual with an external identity provider are affected with no fix available, while the Cloud service is fixed from 1 January." | CHECK: this claim is unchanged since the finding
- 8. F8 2027-01-02/lupovis-crew-server-files-show-a-domain-admin-to-rhysida: The driver layer is left without a countermeasure or a sign, and the one mitigation named can read as enough. Lupovis: 'With tamper protection on, most of this bounces ... The crew expected that, which is why the second layer exists', 'Ena… | applied: driver block list on Exposure, driver load added to Detection | now: "With tamper protection on, Defender ignores most of the preference and policy changes the crew made." | CHECK: this claim is unchanged since the finding
- 9. F3 2027-01-02/lupovis-crew-server-files-show-a-domain-admin-to-rhysida: (low confidence) The page says 'Reset the domain account used by the crew first, then rotate krbtgt twice ..., then every privileged and service account'; the task removal follows in a separate sentence. The entry's 'then' puts the used-ac… | applied: takeaway follows the page's order, used account first | now: "**Defender takeaway:** where this chain is found, reset the used account first, rotate `krbtgt` twice (replicating between), then reset every privileged and service account; remove the proxy and tunnel tasks and any pla…"
- 10. F8 2027-01-02/lupovis-ai-agent-working-files-show-belgian-insurer-data: The one Power BI control the page gives is missing: 'Check the tenant setting that lets service principals use the Power BI APIs, and limit it to one security group.' Power BI was the largest source in the ledger. It changes a configuratio… | applied: takeaway adds the Power BI service-principal setting | now: "**Defender takeaway:** rotate tenant-wide Graph, SharePoint, Power BI and Dataverse app secrets and your APIs' client secrets, limit the Power BI service-principal API setting to one security group, restrict sign-ins by…"
- 11. F11 2027-01-02/lupovis-ai-agent-working-files-show-belgian-insurer-data: Reads as a property of the API, which no tenant can test. The page says the attacker's scripts held the hard-coded id and secret ('Finding them in an attacker's script means they leaked'). Say 'and own APIs that issue client-credentials to… | applied: Exposure names secrets kept in code, configuration or documents | now: "…Microsoft 365, Power BI and Dataverse tenants whose app registrations hold client secrets with tenant-wide read rights, and own APIs whose client-credentials secrets sit in code, configuration or documents ("

## Notes from the main agent

None.
