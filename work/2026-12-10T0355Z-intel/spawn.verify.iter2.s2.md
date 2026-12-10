# Brief verify.iter2.s2: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-10T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-10T0355Z-intel/scope.iter2.s2.yaml. Write verification.iter2.s2.claims.yaml, verification.iter2.s2.findings.yaml and verification.iter2.s2.notes.yaml under work/2026-12-10T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-10T0355Z-intel iter2.s2` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw.md
  - entries/2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-10T0355Z-intel --diff --out work/2026-12-10T0355Z-intel/verify.iter2.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-09-11/apereo-cas-embargoed-rce-7-3-8-3-patch-now.md (update, fields actions, body, entities, evidence, headline, immediate_action, priority, sectors, sources, sourcing_note, summary, tags, techniques, title)
  - entries/2026-11-25/greynoise-gt13-check-point-management-servers.md (improvement, fields body)
  - entries/2026-12-05/infomaniak-web-hosting-unauthorised-download-of-daily.md (update, fields actions, body, headline, sourcing_note, summary)
- Run record: runs/2026-12-10/2026-12-10T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-10T0355Z-intel --pre-verify at 2026-12-10T05:25:32Z):
  - PASS quote-literal: 22 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 17 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 144 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 123 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 15 source date(s) match the publication date their page marks; 21 page(s) mark none; 7 not in the cache
  - summary: 68 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-10T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-10T0355Z-intel/verification.iter1*.findings.yaml and work/2026-12-10T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F14 2026-09-11/apereo-cas-embargoed-rce-7-3-8-3-patch-now: CrowdStrike (https://www.crowdstrike.com/en-us/blog/crowdstrike-observed-llm-assisted-campaign-against-apereo-cas/) counts 'three successive compromises of Apereo Central Authentication Service (CAS)', i.e. three environments, not three se… | applied: Title and headline: "likely used in three SSO compromises" (CrowdStrike counts three compromises, not servers, and calls the vector likely).
- 2. F14 2026-09-11/apereo-cas-embargoed-rce-7-3-8-3-patch-now: Same count slip: CrowdStrike's number is three compromises (three victim environments); the servers involved are two hosts at the insurer and 'three load-balanced Apereo CAS servers' at the US insurer, so 'three SSO servers' names a popula… | applied: Headline reworded to three SSO compromises with "likely".
- 3. F14 2026-09-11/apereo-cas-embargoed-rce-7-3-8-3-patch-now: Count as above (CrowdStrike counts three compromises, not three servers) and 'saw it used' drops the hedge: CrowdStrike 'did not directly observe' the first exploit and calls the match to the September flaw the 'likely initial vector'. Rew… | applied: actions[0] now "CrowdStrike links three SSO compromises to it as the likely entry point".
- 4. F3 2026-09-11/apereo-cas-embargoed-rce-7-3-8-3-patch-now: CrowdStrike: 'While the initial exploit vector was not directly observed' and 'The likely initial vector was an unauthenticated Spring Expression Language (SpEL) injection vulnerability in Apereo CAS with no assigned CVE'; the tie to Apere… | applied: immediate_action: "whose likely entry point is" and "deployments".
- 5. F18 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed: HCSEC-2026-64 says 'Pin Terraform dependencies using Terraform dependency lock files', use official channels and temporarily avoid automated upgrades. It says nothing about Vault versions (lock files are a Terraform provider mechanism, so… | applied: HashiCorp action cut to the bulletin's three steps (lock files, official channels, avoid automated upgrades); the pre-2026-12-05 cutoff and the Vault pin removed. Passage re-read: HCSEC-2026-64 says only these.
- 6. F14 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed: StepSecurity (https://www.stepsecurity.io/blog/hashicorp-ci-bot-compromise-timeline) says 'Every attacker commit from the Vault bot used the author email ...'. The entry widens it to every attacker commit of both bot accounts. Restore 'fro… | applied: Detection clause restored to "from the Vault bot" (StepSecurity line re-read).
- 9. F3 2026-12-05/infomaniak-web-hosting-unauthorised-download-of-daily: (low confidence) Infomaniak's status page says the download covered 'une partie des copies de sauvegarde' and that 'quelques centaines de comptes clients' were concerned; Fuites Infos reports the e-mail says the copies were 'potentiellemen… | applied: Infomaniak headline: "a backup download concerning a few hundred customer accounts".
- 10. F3 2026-09-11/apereo-cas-embargoed-rce-7-3-8-3-patch-now: (low confidence) The CrowdStrike recommendation list reads 'Consider deploying CAS instances in minimal containers with only the runtime dependencies required for operation, and disable or restrict interpreters such as JShell and Python wh… | applied: Apereo recommendation sentence restores the hedge ("suggests considering ... disabling or restricting").
- 12. F11 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed: The title and body join the CI compromise and the HCP Terraform access, while Aikido (https://www.aikido.dev/blog/hcp-terraform-unauthorized-access) says 'HashiCorp reports both incidents in the same security bulletin but hasn't said wheth… | applied: HashiCorp Exposure now says HashiCorp reports the HCP Terraform access and the CI compromise in one bulletin without saying whether they are connected (Aikido sentence re-read).
- 27. F16 2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw: The advisory carries 'ATTACKED', AV:N/PR:N, 'Severity: HIGH, Suggested Urgency: HIGHEST' and 'Palo Alto Networks has become aware of exploit attempts on unpatched PAN-OS devices without mitigations applied', first published 2026-12-09, on… | applied: PAN-OS priority raised to critical under v4.95 (vendor reports exploit attempts, exploit maturity Attacked, unauthenticated network flaw on firewalls, mitigation not default on PA-Series, VM-Series or Panorama), with immediate_action namin…
- 28. F3 2026-11-25/greynoise-gt13-check-point-management-servers: (low confidence) The post's timeline puts CVE-2024-21893 among the exploit scripts the actor ran against Victim A: 'The actor uses exploit scripts against multiple target servers in the Victim A environment.' followed by CVE-2020-1472, CVE… | applied: GT13: "without saying which succeeded".
- 29. F3 2026-11-25/greynoise-gt13-check-point-management-servers: (low confidence) Same wording as the section: the post's Victim A timeline lists CVE-2024-21893 among exploit scripts run against target servers; change with the section. | applied: GT13 record summary reworded the same way.

## Notes from the main agent

- PAN-OS (CVE-2026-0342): priority moved high to critical under v4.95 (vendor reports exploit attempts, exploit maturity Attacked, unauthenticated, network, firewall and Panorama, no default mitigation on PA-Series, VM-Series or Panorama), with a new immediate_action: check that the action names the fixed hotfixes the advisory lists and nothing the page does not say.
- Linux (CVE-2026-52910): verification is now `single-source-national-cert` (CISA catalogue listing is the exploitation source, EUVD flag probably mirrors it); fixed list now matches the EUVD affected-products line. The EUVD cached body `9a6b12d3a2858ffc.extract.txt` holds the fixed releases and the CVE text.
- F5 APM: the F5 CNA record in EUVD (EUVD-2026-151540) is a new corroborating source; the iRule workaround text is on the CVE record API only and is deliberately not cited.
- Dragos: The Hacker News page (cached, `date_published` 2026-12-09) is a new corroborating source, cited for the Python-tool statement and CIP Security detail.
- TeamViewer: verification is now single-source; fixed list completed from the bulletin's version table.
- NemesIIS: body trimmed in place to the word bound while adding the legacy path handling prerequisite and interim measures; exposure window now "since 2026-12-08" throughout.
- Apereo (2026-09-11 entry): CrowdStrike passages are in the raw cached body `a7f7d3ce218ca63d.html.txt`, the extract is truncated.
- Run record: the notes now state four new entries plus one KEV-tag record for the KEV coverage.
- verify_in_this_iteration: findings 14, 15, 16, 18, 21, 27, 42 to 51 and 53 are the ones with the largest text changes.
