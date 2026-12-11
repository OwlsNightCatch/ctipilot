# Brief verify.iter4.s4: cold-reader verification, iteration 4, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-11T0355Z-intel
- Iteration: 4, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-11T0355Z-intel/scope.iter4.s4.yaml. Write verification.iter4.s4.claims.yaml, verification.iter4.s4.findings.yaml and verification.iter4.s4.notes.yaml under work/2026-12-11T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-11T0355Z-intel iter4.s4` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-11/contracon-ransomware-affiliate-server-holds-fortigate-admin.md
  - entries/2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-11T0355Z-intel --diff --out work/2026-12-11T0355Z-intel/verify.iter4.s4.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw.md (update internal, fields cves, sources, sourcing_note, tags, evidence)
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md (update, fields body, evidence, sources, sourcing_note, summary, techniques)
- Run record: runs/2026-12-11/2026-12-11T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-11T0355Z-intel --pre-verify at 2026-12-11T05:58:41Z):
  - PASS quote-literal: 13 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path: https://security-hub.ncsc.admin.ch/#/posts/13337), so the verifier checks these by hand
  - PASS citation-cve: 9 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 3 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 70 date/version/CVSS token(s) found on the page their clause cites
  - PASS citation-tokens: 2 clause(s) cite a page the cache does not hold (not machine-checkable; left to the verifier)
  - PASS field-tokens: 76 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 15 source date(s) match the publication date their page marks; 16 page(s) mark none; 12 not in the cache
  - summary: 72 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-11T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-11T0355Z-intel/verification.iter3*.findings.yaml and work/2026-12-11T0355Z-intel/remediation.iter3.txt (check each fix first).

## Deltas

Iteration 3 findings on this brief's entries, numbered as in remediation.iter3.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 3. F3 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: Record summary reverses the order the page gives. ICTjournal (https://www.ictjournal.ch/news/2026-12-10/faille-critique-chez-microsoft-neuchatel-a-suspendu-ses-services-en-ligne-par) says 'Les analyses de sécurité menées durant l'interrupt… | applied: NemesIIS record summary: Neuchâtel's analyses during the outage found no compromise before it restored its sites
- 4. F8 2026-12-11/contracon-ransomware-affiliate-server-holds-fortigate-admin: SOCRadar (https://socradar.io/blog/contracon-ransomware-the-gentlemen-krybit/) gives the remediation the entry drops: 'Treat impacted devices as compromised; perform full system rebuilds, rotate all administrator, VPN, and LDAP credentials… | applied: Contracon actions[0] and Defender takeaway add SOCRadar's treat-as-compromised, rebuild, rotate administrator/VPN/LDAP credentials and reissue VPN certificates step (passage re-read in the cached page)
- 5. F5 2026-12-11/contracon-ransomware-affiliate-server-holds-fortigate-admin: (low confidence) No cited page states that no victim has confirmed the intrusions: the SOCRadar page (read whole for confirm|notif|disclos|acknowledg) is silent on victim confirmation, and Forescout's 2025 report concerns a different campa… | applied: Contracon sourcing_note: no cited page carries a victim's confirmation
- 8. F11 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: Vendor scale counts (655 organizations, 62 countries) and a first-exploitation-to-hands-on interval are the vanity-metric class of check 15 and change no action a defender takes; the Elastic 280-of-630 count carries the same weight. Consid… | declined: the Bitdefender first-exploitation time and window anchor the hunt period the immediate_action names (exposed since 2026-12-08), so they stay; the Elastic count is one exploitation-scale figure
- 16. F4 2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw: CERT-FR (ANSSI, a national CERT) published CERTFR-2026-AVI-1716 on 10 December 2026 (https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1716/; page 'Date de la première version: 10 décembre 2026', affected list 'PAN-OS versions 12.2.0 ant… | applied: PAN-OS sourcing_note: the absence clause about other national CERTs is dropped, CERT-FR's advisory of 2026-12-10 restates the vendor's report
- 17. F14 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path: The PSIRT table (https://fortiguard.fortinet.com/psirt/FG-IR-26-280) names only affected ranges: 8.0.2 through 8.0.5, 7.6.5 through 7.6.9, 7.4.10 through 7.4.12 and 7.2.12, each with its 'Upgrade to ... or above' build; NCSC-CH says 'The a… | applied: FortiWeb actions[0] names the affected ranges and their fixed builds

## Notes from the main agent

- CERT-FR advisory CERTFR-2026-AVI-1716 (2026-12-10) restates Palo Alto Networks' exploitation report for CVE-2026-0342; the PAN-OS sourcing_note no longer says anything about other national CERTs.
- The Xerox rows for WorkCentre 3655, EC7836, EC7856 and AltaLink C80xx and B80xx read Affected in v6 and Mitigated in v7; the entry's body cites v6 for its "stay affected" statement and the summary and the section cite v7.
- Iteration 3 declined three advisory points (DGFiP priority, the NemesIIS Bitdefender timing figures, the IIS hotpatch restart exception) with the reasons in remediation.iter3.txt.
- The IIS main analysis is at the 550-word bound after the fix; the Contracon action and takeaway gained SOCRadar's rebuild-and-rotate step.
