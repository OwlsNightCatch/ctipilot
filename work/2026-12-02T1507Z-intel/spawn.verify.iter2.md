# Brief verify.iter2: post-fix pass

- Run id: 2026-12-02T1507Z-intel
- Iteration: 2, role: post-fix
- Today: 2026-12-02, now about 15:55 UTC
- Scope file: work/2026-12-02T1507Z-intel/scope.iter2.yaml
- New entry to verify: entries/2026-12-02/xen-orchestra-appliance-unauthenticated-api-updater.md (no updated entries this fire)
- Run record: runs/2026-12-02/2026-12-02T1507Z-intel.md
- Gate result: check_run.py --pre-verify exit 0 (0 fail). The only warnings are the generated facts line (added in Phase 6) and one transient HTTP 403 on the GitHub advisory page from the gate's direct check (the advisory was read through the bridge this run).
- Page reads: the fire's cached bodies under work/2026-12-02T1507Z-intel/quote-bodies/ (fetch_source.py --run 2026-12-02T1507Z-intel cached <URL> prints the path); read the Vates advisory pages fresh as living pages. The GitHub advisory GHSA-639q-f4mp-w69f extract does not carry its publication date or severity: the raw page (fetch_source.py --run 2026-12-02T1507Z-intel url <URL>) shows published 2026-12-01T10:19:27Z, severity High, "No known CVE".

## Deltas (remediation of iteration 1, work/2026-12-02T1507Z-intel/remediation.iter1.txt)

| code | entry | summary | remediation_applied | verify_in_this_iteration |
|---|---|---|---|---|
| F3 | xen-orchestra-appliance-unauthenticated-api-updater | version pairing "source installs" unsupported | replaced by Vates's own words: appliance before 6.10.2 affected, appliance 6.11.0 and Xen Orchestra 6.10.2 named as the releases that include the fix; action, headline and summary aligned | every version clause, the action and the headline against VSA-2026-071 and -074 |
| F3 | same | exploitation clause cited to one page | now cites VSA-2026-071, -072 and -074 and says "none of the three advisories" | the negative claim against all three pages and the GitHub advisory |
| F3 | same | /api/updater mitigation cited to VSA-2026-074 | split: updater clause cites VSA-2026-071, directory clause cites VSA-2026-074 | the Defender takeaway citations |
| F8 | same | public PoC for the LDAP flaw not read | GHSA-639q-f4mp-w69f added as a corroborating source, poc-public tag, summary, headline, body and sourcing note updated | every claim about the GitHub advisory (High, no CVE, PoC script, OpenLDAP lab with bind_anon_dn, admin session in the output) and that no exploitation is claimed anywhere |
| F11 | same | "through xoa-updater 0.53.0"; affected_products; no Valid Accounts mapping | "with xoa-updater 0.53.0 as the fixing package"; affected_products now Xen Orchestra and Xen Orchestra Appliance; T1078 added | techniques and affected_products against the body |
| F4 (low confidence) | run record | VSA-2026-070 called local-only | now "needs an authenticated low-privilege Xen Orchestra account" | the run-record drop lines |
