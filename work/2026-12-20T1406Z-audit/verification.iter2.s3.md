**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-20T17:14:33Z · ended_at=2026-12-20T17:23:19Z · duration_seconds=526

## Verification report: 2026-12-20T1406Z-audit (iter2.s3, role post-fix)

### Deltas

- 10 (Keycloak, Red Hat Critical statement): confirmed fixed; the section quotes the page's Important header with CVSS 3.1 8.1 and the Statement assessing it as Critical because of a 0-click account takeover by a low-privileged attacker.
- 11 (Keycloak priority high): applied; read cold under check 13 and found defensible (public proof of concept, realm-administrator takeover, vendor Critical); no finding.
- 15 (Keycloak source date): confirmed; sources[].date 2026-12-15 matches the page's Public date 2026-12-15T14:30:00Z.
- 16-20 (ServiceNow modality): confirmed fixed on title, headline, summary, actions[0], takeaway and body; all carry could, limited exploitation, prior to remediation and in certain circumstances as KB3241765 and the CNA record state them.
- 21 (ServiceNow Yokohama): confirmed; EUVD-2026-160281 lists Yokohama below Patch 13 Hot Fix 5a and the CNA records of CVE-2026-129922 and CVE-2026-133518 list it too, so same releases holds.
- 22 (ServiceNow single-source): confirmed; EUVD references only KB3241765, CCB names it as its vendor source and BSI links it.
- 23 (ServiceNow priority high): declined in iteration 1, not re-raised.
- 76 (DGFiP): confirmed; the narration is gone and the Zero Logement Vacant entity is removed with no other mention in the body besides the correction.
- 77 (F5 action): fix introduced a new defect, finding on 5b6a430e54: the action credits CISA's listing with an exploitation start the CISA alert does not give.
- 102, 103, 104 (Cisco FMC): confirmed; citation labels read 2026-03-04, the title keeps likely and both VulnCheck arms, and the summary says its advisory lists no workaround. The new correction section and record summary paraphrase the second arm as appliances nobody logs into (new finding).
- 113 (Cisco FMC record summary): confirmed; it states the current facts and no upgrade-directory cut.

### F3 Citation does not support the claim

#1 · 2026-05-17/cve-2026-41225-f5-big-ip-big-iq-icontrol-rest-manager-role-a · claim 5b6a430e54 · "actions[1]: "review the control-plane audit log from 2026-12-16 onward, the exploitation start ENISA's EUVD record and CISA's listing give""
  The cited CISA alert (https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog) says only "CISA has added 22 new vulnerabilities to its Known Exploited Vulnerabilities (KEV) Catalog, based on evidence of active exploitation" and gives no exploitation start; only ENISA's record prints "Exploited since Dec 16, 2026, 12:00:00 AM". A catalogue date added is not an exploitation start. Write "from 2026-12-16 onward, the exploitation start in ENISA's EUVD record (the day CISA listed the flaw), and earlier where retention allows".
  class: exploitation

#2 · 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix · claim 9b4e638dd8 · ""VulnCheck says exploitation is likely possible only shortly after boot or on appliances nobody logs into""
  VulnCheck: "it's likely the only time the target will be exploitable is shortly after boot, *or* on systems that aren’t commonly interacted with or directly authenticated to the web UI." "Nobody logs into" drops the hedge "commonly" and states a harder bound than the page (rarely used, not never logged into); the title in this same fire already says "rarely used appliances". Use "on rarely used appliances" or VulnCheck's own words. The same unhedged phrase sits in the unchanged second paragraph of the main analysis ("or on appliances nobody logs into"), so the correction leaves the entry inconsistent with itself unless that sentence is aligned too.
  class: modality

#3 · 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix · claim d8ab417164 · "record summary: "VulnCheck says exploitation is likely possible only shortly after boot or on appliances nobody logs into""
  Same clause as the section: VulnCheck's second arm is "on systems that aren’t commonly interacted with or directly authenticated to the web UI", not appliances nobody logs into. Align the record summary with the corrected section wording.
  class: modality

#4 · 2026-08-15/france-dgfip-tax-authority-credential-intrusion · claim 40728b6c2c · ""France Travail, the French Handball Federation, Intermarché, SFR, Bureau Vallée and Pulsy are named among the organizations the cluster claimed on dark-web forums""
  (low confidence) ZATAZ: "Le parquet cite également plusieurs autres organisations parmi les victimes des attaques attribuées au groupe. France Travail, la Fédération française de handball, Intermarché, SFR, Bureau Vallée et Pulsy apparaissent dans cette liste." The page names them as victims of attacks attributed to the group by the prosecutor; it separately says the group claimed "plusieurs opérations" on a dark-web space but does not say these six were claimed there (and adds "Une revendication ne constitue toutefois pas ... une preuve technique d’attribution"). Write "named by the prosecutor among the victims of attacks attributed to the group". Sentence was in the section before this fire's edit.
  class: attribution

### F8 Needs more research

#5 · 2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering · "cves[CVE-2026-114461]: affected "Keycloak builds without the 26.8.3 fix", fixed "Keycloak 26.8.3 (2026-12-15)"; Exposure and actions[0] scope only "realm ... that has an external identity provider configured for brokering""
  The Red Hat page this fire added for CVE-2026-114461 (https://access.redhat.com/security/cve/CVE-2026-114461) puts the flaw in "the WebAuthn Passwordless Authenticator component of Keycloak" (a different precondition from brokering), rates it Critical as a "0-click account takeover", and lists fixed builds "Red Hat build of Keycloak 26.4.19", "26.6.10" and "Red Hat Single Sign-On 7.6.15". The cves[] row names only upstream 26.8.3, and the Exposure line and the existing action name only brokering realms, so a realm that uses the WebAuthn passwordless authenticator without brokering, or a Red Hat build, is not told it is in scope for the same update. Carry the WebAuthn condition and the Red Hat fixed builds into the row and the Exposure line, and widen the existing action's scope rather than adding one.

### F11 Editorial / less-is-more flags

#6 · 2026-05-17/cve-2026-41225-f5-big-ip-big-iq-icontrol-rest-manager-role-a · "updates[] 2026-12-17T04:35:42Z summary: "ENISA's EUVD lists it as exploited since 2026-11-23" against its section "ENISA's EUVD record lists the flaw as exploited since 2026-12-16"; correction: "not since 2026-11-23 as it did when the previous update was written""
  This fire rewrote the body of the 2026-12-17 Update section to the new date but left that update's record summary at 2026-11-23, so one changelog entry states two dates, and the new correction then describes a statement the earlier section no longer carries. Either leave the 2026-12-17 section as written and let the correction supersede it, or keep the section and make the correction state only the current fact.

### Verdict

NEEDS_FIXES (truth: 3, editorial: 1, advisory: 2)

Coverage: no missed angle found (shard s3 runs no whole-run check; the BPK hub page now also links a Bedag Informatik subpage, already covered by the 2026-12-12 Bedag entry)
Claims: 60 in scope, 60 with a verdict row (F3 4, ok 56)

### Findings summary (machine-readable)

```yaml
- {code: F3, category: 'claim-not-supported', class: 'exploitation', entry: '2026-05-17/cve-2026-41225-f5-big-ip-big-iq-icontrol-rest-manager-role-a', claim_id: '5b6a430e54', url_or_quote: 'actions[1]: "review the control-plane audit log from 2026-12-16 onward, the exploitation start ENISA''s EUVD record and CISA''s listing give"', summary: 'The cited CISA alert (https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog) says only "CISA has added 22 new vulnerabilities to its Known Exploited Vulnerabilities (KEV) Catalog, based on evidence of active exploitation" and gives no exploitation start; only ENISA''s record prints "Exploited since Dec 16, 2026, 12:00:00 AM". A catalogue date added is not an exploitation start. Write "from 2026-12-16 onward, the exploitation start in ENISA''s EUVD record (the day CISA listed the flaw), and earlier where retention allows".'}
- {code: F3, category: 'claim-not-supported', class: 'modality', entry: '2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix', claim_id: '9b4e638dd8', url_or_quote: '"VulnCheck says exploitation is likely possible only shortly after boot or on appliances nobody logs into"', summary: 'VulnCheck: "it''s likely the only time the target will be exploitable is shortly after boot, *or* on systems that aren’t commonly interacted with or directly authenticated to the web UI." "Nobody logs into" drops the hedge "commonly" and states a harder bound than the page (rarely used, not never logged into); the title in this same fire already says "rarely used appliances". Use "on rarely used appliances" or VulnCheck''s own words. The same unhedged phrase sits in the unchanged second paragraph of the main analysis ("or on appliances nobody logs into"), so the correction leaves the entry inconsistent with itself unless that sentence is aligned too.'}
- {code: F3, category: 'claim-not-supported', class: 'modality', entry: '2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix', claim_id: 'd8ab417164', url_or_quote: 'record summary: "VulnCheck says exploitation is likely possible only shortly after boot or on appliances nobody logs into"', summary: 'Same clause as the section: VulnCheck''s second arm is "on systems that aren’t commonly interacted with or directly authenticated to the web UI", not appliances nobody logs into. Align the record summary with the corrected section wording.'}
- {code: F3, category: 'claim-not-supported', class: 'attribution', entry: '2026-08-15/france-dgfip-tax-authority-credential-intrusion', claim_id: '40728b6c2c', url_or_quote: '"France Travail, the French Handball Federation, Intermarché, SFR, Bureau Vallée and Pulsy are named among the organizations the cluster claimed on dark-web forums"', summary: '(low confidence) ZATAZ: "Le parquet cite également plusieurs autres organisations parmi les victimes des attaques attribuées au groupe. France Travail, la Fédération française de handball, Intermarché, SFR, Bureau Vallée et Pulsy apparaissent dans cette liste." The page names them as victims of attacks attributed to the group by the prosecutor; it separately says the group claimed "plusieurs opérations" on a dark-web space but does not say these six were claimed there (and adds "Une revendication ne constitue toutefois pas ... une preuve technique d’attribution"). Write "named by the prosecutor among the victims of attacks attributed to the group". Sentence was in the section before this fire''s edit.'}
- {code: F8, category: 'needs-more-research', entry: '2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering', url_or_quote: 'cves[CVE-2026-114461]: affected "Keycloak builds without the 26.8.3 fix", fixed "Keycloak 26.8.3 (2026-12-15)"; Exposure and actions[0] scope only "realm ... that has an external identity provider configured for brokering"', summary: 'The Red Hat page this fire added for CVE-2026-114461 (https://access.redhat.com/security/cve/CVE-2026-114461) puts the flaw in "the WebAuthn Passwordless Authenticator component of Keycloak" (a different precondition from brokering), rates it Critical as a "0-click account takeover", and lists fixed builds "Red Hat build of Keycloak 26.4.19", "26.6.10" and "Red Hat Single Sign-On 7.6.15". The cves[] row names only upstream 26.8.3, and the Exposure line and the existing action name only brokering realms, so a realm that uses the WebAuthn passwordless authenticator without brokering, or a Red Hat build, is not told it is in scope for the same update. Carry the WebAuthn condition and the Red Hat fixed builds into the row and the Exposure line, and widen the existing action''s scope rather than adding one.'}
- {code: F11, category: 'editorial-advisory', entry: '2026-05-17/cve-2026-41225-f5-big-ip-big-iq-icontrol-rest-manager-role-a', url_or_quote: 'updates[] 2026-12-17T04:35:42Z summary: "ENISA''s EUVD lists it as exploited since 2026-11-23" against its section "ENISA''s EUVD record lists the flaw as exploited since 2026-12-16"; correction: "not since 2026-11-23 as it did when the previous update was written"', summary: 'This fire rewrote the body of the 2026-12-17 Update section to the new date but left that update''s record summary at 2026-11-23, so one changelog entry states two dates, and the new correction then describes a statement the earlier section no longer carries. Either leave the 2026-12-17 section as written and let the correction supersede it, or keep the section and make the correction state only the current fact.'}
```

## Retro

The scope's passages for several record-summary and rating rows pointed at neighbouring pages (OCCRP, CCCS, NCSC-NL) rather than the page the claim rests on; I re-grepped the right page each time.
Absence-claim mentions were run with English terms against French pages (vulnerability, attributes, compromise x0), which says nothing; mentions in the page's language would have settled them without a read.
None otherwise: review files and the cached bodies were enough for the whole shard.
