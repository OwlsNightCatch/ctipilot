**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-20T16:40:09Z · ended_at=2026-12-20T16:50:53Z · duration_seconds=644

## Verification report: 2026-12-20T1406Z-audit (iter1.s4, role first)

### F3 Citation does not support the claim

#1 · 2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical · claim b6b53e2d41 · "title: "...three unauthenticated flaws, among them SSRF command execution (CVE-2026-13403, CVSS 4.0 10.0), exploited as a zero-day""
  (low confidence) The title attaches 'exploited as a zero-day' to the three flaws and the lead CVE, but Trellix (https://www.trellix.com/trust/security-update-for-trellix-hx-appliances/) says it is remediating 'a zero-day vulnerability for which we had received reports of exploitation' (singular) and names no CVE as the exploited one; the entry's own update section says it 'does not say which of CVE-2026-13403, CVE-2026-107105 and CVE-2026-107101 was exploited'. Word the title so the exploitation attaches to the advisory's zero-day, not to the CVE-2026-13403 clause.
  class: exploitation

#2 · 2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical · claim dd641c838d · "headline: "Trellix HX: vendor confirms an exploited zero-day against internet-facing appliances; check Security Content 999.108" (same wording in the update record summary and in actions[0], 'because Trellix confirms a zero-day exploited against internet-facing appliances')"
  (low confidence) Trellix says exploitation was reported 'from a small number of HX customers' and, in a separate sentence, that 'the zero-day vulnerability could allow an unauthenticated user to gain control of an HX appliance that is internet-facing'; the page never says the exploited appliances were internet-facing. The headline, the record summary and actions[0] merge the two sentences into a flat 'exploited ... against internet-facing appliances'. Keep the advisory's split: reports of exploitation, and a flaw that could let an unauthenticated user take control of an internet-facing appliance.
  class: scope

#3 · 2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical · claim 67eee4d370 · "summary: "...and the authentication bypasses CVE-2026-107105 and CVE-2026-107101 (9.2 each).""
  EUVD-2026-155651 (the CNA record) describes CVE-2026-107105 as data that 'bypasses all authorization controls across the application. This bypass enables uploading arbitrary files to the security content update directory'; NCSC-NL says 'bypass authorization controls and upload arbitrary files'. Only CVE-2026-107101 is an 'authentication bypass via host header injection' (EUVD-2026-155652). The previous summary said 'an authorization bypass that uploads files ... and a host-header authentication bypass'; the rewrite turned both into authentication bypasses. Restore the distinction.
  class: scope

#4 · 2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical · claim 57ca64eb40 · "actions[0]: "...the Security Content version Trellix lists for its release (999.108/999.208 or higher on 10.0.x and 5.3.3)...""
  Trellix's table gives 999.108/999.208 only for HX Primary 10.0.5, 10.0.4, 10.0.2, 10.0.1 and 5.3.3; 'HX-DMZ - 10.0.5 | 999.110/999.210 or higher | 10.0.x HX-DMZ Hotfix 1 (Required)' and the same for 10.0.4, and HX Primary 5.3.0 to 5.3.2 need 999.109/999.209. '999.108/999.208 or higher on 10.0.x' sends an HX-DMZ 10.0.x operator to a content version that is too low. Say 'HX Primary 10.0.x' or drop the parenthetical (cves[].fixed already carries the full set).
  class: version

#6 · 2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical · claim 7ab3753586 · "body (Detection): "A hotfix does not remove files already written, so review that directory after patching; Trellix says on-box checks may not be reliable on a compromised appliance...""
  The first clause is uncited analysis that the cited Trellix advisory contradicts in part: 'These have been complemented by additional security measures designed to fully remediate CVE-2026-13403, CVE-2026-107105, and CVE-2026-107101 and detect and remove any malicious code and associated artifacts from HX appliances.' The update leaves the flat statement standing beside it. Attribute or narrow it (Trellix says its security content measures remove malicious code and artifacts, and also that on-box checks may be unreliable, so the directory review stays) rather than asserting what the hotfix does not do.
  class: fix

#9 · 2026-08-20/cve-2026-73570-zimbra-snmp-command-injection-exploited · claim ff94f84a77 · "section 'Update — 2026-10-02T04:54:58Z': "Zimbra's advisory table now gives CVE-2026-137847 for the recovery-code fix and no CVE for the WebDAV fix, with the score for both still to be determined ([Zimbra, 2026-08-13](...))""
  The CVE Program record for CVE-2026-137847 reads 'published 2026-12-03' (fetch_source cve-record), and the NCSC.ch advisory of 2026-10-01 says its CVEs were 'not yet published at disclosure'. The 2026-10-02 section therefore now states a table state that did not exist on its date, and says 'now' with no as-of date (the Zimbra page prints none). The original 10-02 sentence ('table lists no CVE or score') was true then. Leave the 10-02 section as it was and put the new table state only in the 2026-12-20 section, dated 'as of 2026-12-20'.
  class: date

#10 · 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce · claim 5774128cc8 · "summary: "GreyNoise reports exploitation attempts without a confirmed success""
  Tenable relays 'GreyNoise has reported exploitation attempts against this flaw but has not confirmed any successful exploitation against its sensors'. The previous summary kept 'without a confirmed success against its sensors'; this fire's rewrite dropped the bound, so the sentence reads as no success anywhere. Restore 'against its sensors' (the title and sourcing_note still carry it).
  class: scope

#11 · 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse · claim 9310784596 · "section 2026-12-20T16:00:56Z: "it observed one or more threat actors using the agentic pentest2browser tool and testing frameworks such as ARTEX ([Okta, 2026-12-15](...))""
  (low confidence) Okta's page, two paragraphs on, says 'We assess that this activity was almost certainly conducted using pentest2browser', and cites ARTEX only as a pattern match to 'prior attacks using ARTEX and similar agentic frameworks'. The section, on an ARTEX entry, omits that assessment, so the Auth0 tenant compromise and the account-creation and deletion activity read as ARTEX activity. State Okta's pentest2browser assessment next to the ARTEX sentence.
  class: attribution

#12 · 2026-07-09/unk-masstraction-roundcube-edge-exploitation · claim 14d7fa7c28 · "body: "Attribution to a China-aligned actor rests on covert-VPS infrastructure reuse across China-aligned actors, Chinese-language artifacts in the phishing email, and VShell tradecraft precedent""
  (low confidence) Proofpoint's Attribution section lists four bases: access to the covert network, 'the low volume targeting of Canadian and US universities, VShell usage, and the presence of Chinese language artifacts within the phishing email'. 'Rests on' lists three and drops the targeting basis. Add it or say 'rests mainly on'.
  class: attribution

### F4 Unsupported / hallucinated facts

#7 · 2026-07-09/unk-masstraction-roundcube-edge-exploitation · claim b73bb4991e · "actions[1]: "Check the plugin directories of every exposed Roundcube server for PHP files whose modification time was copied from a sibling plugin.""
  Proofpoint says 'The webshell is timestomped by copying the last modified time of a legitimate plugin to blend into the environment'; 'sibling' appears nowhere on the page, and the entry's own 2026-12-20 section (corrected in this fire) says 'copying a legitimate plugin's modification time'. Use 'a legitimate plugin' in the action.
  class: scope

#8 · 2026-07-09/unk-masstraction-roundcube-edge-exploitation · claim f0c0d072b5 · "body (Triage): "...new files in Roundcube plugin directories whose modification time was copied from a sibling plugin...""
  Same word as actions[1]: Proofpoint's page says the time was copied from 'a legitimate plugin', not a sibling plugin, and the Correction section written in this fire says 'a legitimate plugin's modification time'. The Triage line was rewritten in this fire and still carries 'sibling'.
  class: scope

### F5 Claims missing inline citation

#5 · 2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical · claim 9d29a3ebb6 · "body: "...Trellix has since confirmed the exploitation of a zero-day among them, while CISA's ADP assessment on the CVE records reads exploitation none as of 2026-12-15 ([CISA ADP...]; [CISA ADP...]; [CISA ADP...])""
  The clause 'Trellix has since confirmed the exploitation of a zero-day among them' ends under three CISA ADP vulnrichment citations that say nothing about Trellix; no Trellix citation sits in that sentence or paragraph. Cite the Trellix advisory in the clause. 'Among them' is also the entry's inference: Trellix names a single 'zero-day vulnerability' and lists the three CVEs as what its measures 'fully remediate', without saying the zero-day is one of the three.
  class: uncited

### F9 Surface contradiction

#13 · 2026-07-09/unk-masstraction-roundcube-edge-exploitation · "summary: "...hunting the chain on any Roundcube instance, including EU research/education mail." and regions: [us, europe] vs section: "The claim about Roundcube's European deployment had no source and is removed.""
  The 2026-12-20 correction removes the unsourced premise that Roundcube is widely deployed in European academic and public-sector mail, but the summary still extends the action to 'EU research/education mail' and regions still lists europe, while Proofpoint names only 'physics and engineering departments of US and Canadian universities'. Drop the EU clause from the summary (or source it) so the entry is consistent with its correction.

#14 · 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce · "cves[CVE-2026-114938].fixed: "...Siemens fixes Industrial Edge Management Pro in V1.15.21 and V2.3.3 and Virtual in V3.0.3 and has no fix yet for Siveillance Control, Siveillance Control Pro or Desigo CC Advanced Reporting V8 and V9..." vs summary "Siemens still lists nine products with no fix""
  SSA-810379 (CSAF v3, 2026-12-17) lists nine products with 'none_available: Currently no fix is available (9 product(s)...': Desigo CC Advanced Reporting V8 and V9, SWING, Sinteso Works, SintesoView, Cerberus Remote, Cerberus Engineering tool, Siveillance Control and Siveillance Control Pro. This fire's record declares `cves` and edited the Splunk phrase but left the Siemens no-fix list at four, so the cves[] record contradicts the summary's nine and the new section. Add the five Sinteso/Cerberus/SWING tools to the no-fix clause.

### F11 Editorial / less-is-more flags

#15 · 2026-07-09/unk-masstraction-roundcube-edge-exploitation · "section: "The claim about Roundcube's European deployment had no source and is removed."; record summary: "the uncited Roundcube prevalence clause is removed, the triage line describes the deserialization step as Proofpoint does, and the action is the one bounded plugin-directory check.""
  Both narrate the edit instead of stating a current fact (check 10d). Drop the sentence from the reader-facing section and state what the record changes in neutral terms.

#16 · 2026-11-25/greynoise-gt13-check-point-management-servers · "record summary: "...so the headline speaks of access held, not held now, and the summary says named sectors.""
  The record summary describes the wording of the headline and summary instead of stating what Greynoise reports; it is reader-facing (type correction, not internal). Say 'GreyNoise's visibility ended around 2026-11-02, and it lists seven sectors as examples'.

#17 · 2026-08-20/cve-2026-73570-zimbra-snmp-command-injection-exploited · "record: type correction, summary "Zimbra's advisory table now assigns CVE-2026-137847 to the 10.1.21 password-recovery fix; the 2026-10-02 update said it listed no CVE."; section: "Zimbra's advisory table now assigns CVE-2026-137847...""
  The CVE was published 2026-12-03, so the 2026-10-02 statement was accurate when written and this is a status change, not a correction. It is also a CVE id for a different Zimbra flaw (password-recovery codes) on an entry about CVE-2026-73570, which changes nothing the reader does (check 10h: internal or nothing). The section says 'now' with no as-of date.

### Verdict

NEEDS_FIXES (truth: 7, editorial: 3, advisory: 7)

Coverage: no missed angle found (whole-run checks 19 and 20 belong to shard s1)
Claims: 57 in scope, 57 with a verdict row (F3 9, F4 2, F5 1, ok 44, unreadable 1)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: exploitation
  entry: 2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical
  claim_id: b6b53e2d41
  url_or_quote: 'title: "...three unauthenticated flaws, among them SSRF command execution (CVE-2026-13403, CVSS 4.0 10.0), exploited as a zero-day"'
  summary: (low confidence) The title attaches 'exploited as a zero-day' to the three flaws and the lead CVE, but Trellix (https://www.trellix.com/trust/security-update-for-trellix-hx-appliances/) says it is remediating 'a zero-day vulnerability for which we had received reports of exploitation' (singular) and names no CVE as the exploited one; the entry's own update section says it 'does not say which of CVE-2026-13403, CVE-2026-107105 and CVE-2026-107101 was exploited'. Word the title so the exploitation attaches to the advisory's zero-day, not to the CVE-2026-13403 clause.
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical
  claim_id: dd641c838d
  url_or_quote: 'headline: "Trellix HX: vendor confirms an exploited zero-day against internet-facing appliances; check Security Content 999.108" (same wording in the update record summary and in actions[0], ''because Trellix confirms a zero-day exploited against internet-facing appliances'')'
  summary: '(low confidence) Trellix says exploitation was reported ''from a small number of HX customers'' and, in a separate sentence, that ''the zero-day vulnerability could allow an unauthenticated user to gain control of an HX appliance that is internet-facing''; the page never says the exploited appliances were internet-facing. The headline, the record summary and actions[0] merge the two sentences into a flat ''exploited ... against internet-facing appliances''. Keep the advisory''s split: reports of exploitation, and a flaw that could let an unauthenticated user take control of an internet-facing appliance.'
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical
  claim_id: 67eee4d370
  url_or_quote: 'summary: "...and the authentication bypasses CVE-2026-107105 and CVE-2026-107101 (9.2 each)."'
  summary: EUVD-2026-155651 (the CNA record) describes CVE-2026-107105 as data that 'bypasses all authorization controls across the application. This bypass enables uploading arbitrary files to the security content update directory'; NCSC-NL says 'bypass authorization controls and upload arbitrary files'. Only CVE-2026-107101 is an 'authentication bypass via host header injection' (EUVD-2026-155652). The previous summary said 'an authorization bypass that uploads files ... and a host-header authentication bypass'; the rewrite turned both into authentication bypasses. Restore the distinction.
- code: F3
  category: claim-not-supported
  class: version
  entry: 2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical
  claim_id: 57ca64eb40
  url_or_quote: 'actions[0]: "...the Security Content version Trellix lists for its release (999.108/999.208 or higher on 10.0.x and 5.3.3)..."'
  summary: Trellix's table gives 999.108/999.208 only for HX Primary 10.0.5, 10.0.4, 10.0.2, 10.0.1 and 5.3.3; 'HX-DMZ - 10.0.5 | 999.110/999.210 or higher | 10.0.x HX-DMZ Hotfix 1 (Required)' and the same for 10.0.4, and HX Primary 5.3.0 to 5.3.2 need 999.109/999.209. '999.108/999.208 or higher on 10.0.x' sends an HX-DMZ 10.0.x operator to a content version that is too low. Say 'HX Primary 10.0.x' or drop the parenthetical (cves[].fixed already carries the full set).
- code: F5
  category: missing-citation
  class: uncited
  entry: 2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical
  claim_id: 9d29a3ebb6
  url_or_quote: 'body: "...Trellix has since confirmed the exploitation of a zero-day among them, while CISA''s ADP assessment on the CVE records reads exploitation none as of 2026-12-15 ([CISA ADP...]; [CISA ADP...]; [CISA ADP...])"'
  summary: 'The clause ''Trellix has since confirmed the exploitation of a zero-day among them'' ends under three CISA ADP vulnrichment citations that say nothing about Trellix; no Trellix citation sits in that sentence or paragraph. Cite the Trellix advisory in the clause. ''Among them'' is also the entry''s inference: Trellix names a single ''zero-day vulnerability'' and lists the three CVEs as what its measures ''fully remediate'', without saying the zero-day is one of the three.'
- code: F3
  category: claim-not-supported
  class: fix
  entry: 2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical
  claim_id: 7ab3753586
  url_or_quote: 'body (Detection): "A hotfix does not remove files already written, so review that directory after patching; Trellix says on-box checks may not be reliable on a compromised appliance..."'
  summary: 'The first clause is uncited analysis that the cited Trellix advisory contradicts in part: ''These have been complemented by additional security measures designed to fully remediate CVE-2026-13403, CVE-2026-107105, and CVE-2026-107101 and detect and remove any malicious code and associated artifacts from HX appliances.'' The update leaves the flat statement standing beside it. Attribute or narrow it (Trellix says its security content measures remove malicious code and artifacts, and also that on-box checks may be unreliable, so the directory review stays) rather than asserting what the hotfix does not do.'
- code: F4
  category: hallucinated-fact
  class: scope
  entry: 2026-07-09/unk-masstraction-roundcube-edge-exploitation
  claim_id: b73bb4991e
  url_or_quote: 'actions[1]: "Check the plugin directories of every exposed Roundcube server for PHP files whose modification time was copied from a sibling plugin."'
  summary: Proofpoint says 'The webshell is timestomped by copying the last modified time of a legitimate plugin to blend into the environment'; 'sibling' appears nowhere on the page, and the entry's own 2026-12-20 section (corrected in this fire) says 'copying a legitimate plugin's modification time'. Use 'a legitimate plugin' in the action.
- code: F4
  category: hallucinated-fact
  class: scope
  entry: 2026-07-09/unk-masstraction-roundcube-edge-exploitation
  claim_id: f0c0d072b5
  url_or_quote: 'body (Triage): "...new files in Roundcube plugin directories whose modification time was copied from a sibling plugin..."'
  summary: 'Same word as actions[1]: Proofpoint''s page says the time was copied from ''a legitimate plugin'', not a sibling plugin, and the Correction section written in this fire says ''a legitimate plugin''s modification time''. The Triage line was rewritten in this fire and still carries ''sibling''.'
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-08-20/cve-2026-73570-zimbra-snmp-command-injection-exploited
  claim_id: ff94f84a77
  url_or_quote: 'section ''Update — 2026-10-02T04:54:58Z'': "Zimbra''s advisory table now gives CVE-2026-137847 for the recovery-code fix and no CVE for the WebDAV fix, with the score for both still to be determined ([Zimbra, 2026-08-13](...))"'
  summary: The CVE Program record for CVE-2026-137847 reads 'published 2026-12-03' (fetch_source cve-record), and the NCSC.ch advisory of 2026-10-01 says its CVEs were 'not yet published at disclosure'. The 2026-10-02 section therefore now states a table state that did not exist on its date, and says 'now' with no as-of date (the Zimbra page prints none). The original 10-02 sentence ('table lists no CVE or score') was true then. Leave the 10-02 section as it was and put the new table state only in the 2026-12-20 section, dated 'as of 2026-12-20'.
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce
  claim_id: 5774128cc8
  url_or_quote: 'summary: "GreyNoise reports exploitation attempts without a confirmed success"'
  summary: Tenable relays 'GreyNoise has reported exploitation attempts against this flaw but has not confirmed any successful exploitation against its sensors'. The previous summary kept 'without a confirmed success against its sensors'; this fire's rewrite dropped the bound, so the sentence reads as no success anywhere. Restore 'against its sensors' (the title and sourcing_note still carry it).
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse
  claim_id: '9310784596'
  url_or_quote: 'section 2026-12-20T16:00:56Z: "it observed one or more threat actors using the agentic pentest2browser tool and testing frameworks such as ARTEX ([Okta, 2026-12-15](...))"'
  summary: (low confidence) Okta's page, two paragraphs on, says 'We assess that this activity was almost certainly conducted using pentest2browser', and cites ARTEX only as a pattern match to 'prior attacks using ARTEX and similar agentic frameworks'. The section, on an ARTEX entry, omits that assessment, so the Auth0 tenant compromise and the account-creation and deletion activity read as ARTEX activity. State Okta's pentest2browser assessment next to the ARTEX sentence.
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-07-09/unk-masstraction-roundcube-edge-exploitation
  claim_id: 14d7fa7c28
  url_or_quote: 'body: "Attribution to a China-aligned actor rests on covert-VPS infrastructure reuse across China-aligned actors, Chinese-language artifacts in the phishing email, and VShell tradecraft precedent"'
  summary: '(low confidence) Proofpoint''s Attribution section lists four bases: access to the covert network, ''the low volume targeting of Canadian and US universities, VShell usage, and the presence of Chinese language artifacts within the phishing email''. ''Rests on'' lists three and drops the targeting basis. Add it or say ''rests mainly on''.'
- code: F9
  category: surface-contradiction
  entry: 2026-07-09/unk-masstraction-roundcube-edge-exploitation
  url_or_quote: 'summary: "...hunting the chain on any Roundcube instance, including EU research/education mail." and regions: [us, europe] vs section: "The claim about Roundcube''s European deployment had no source and is removed."'
  summary: The 2026-12-20 correction removes the unsourced premise that Roundcube is widely deployed in European academic and public-sector mail, but the summary still extends the action to 'EU research/education mail' and regions still lists europe, while Proofpoint names only 'physics and engineering departments of US and Canadian universities'. Drop the EU clause from the summary (or source it) so the entry is consistent with its correction.
- code: F9
  category: surface-contradiction
  entry: 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce
  url_or_quote: 'cves[CVE-2026-114938].fixed: "...Siemens fixes Industrial Edge Management Pro in V1.15.21 and V2.3.3 and Virtual in V3.0.3 and has no fix yet for Siveillance Control, Siveillance Control Pro or Desigo CC Advanced Reporting V8 and V9..." vs summary "Siemens still lists nine products with no fix"'
  summary: 'SSA-810379 (CSAF v3, 2026-12-17) lists nine products with ''none_available: Currently no fix is available (9 product(s)...'': Desigo CC Advanced Reporting V8 and V9, SWING, Sinteso Works, SintesoView, Cerberus Remote, Cerberus Engineering tool, Siveillance Control and Siveillance Control Pro. This fire''s record declares `cves` and edited the Splunk phrase but left the Siemens no-fix list at four, so the cves[] record contradicts the summary''s nine and the new section. Add the five Sinteso/Cerberus/SWING tools to the no-fix clause.'
- code: F11
  category: editorial-advisory
  entry: 2026-07-09/unk-masstraction-roundcube-edge-exploitation
  url_or_quote: 'section: "The claim about Roundcube''s European deployment had no source and is removed."; record summary: "the uncited Roundcube prevalence clause is removed, the triage line describes the deserialization step as Proofpoint does, and the action is the one bounded plugin-directory check."'
  summary: Both narrate the edit instead of stating a current fact (check 10d). Drop the sentence from the reader-facing section and state what the record changes in neutral terms.
- code: F11
  category: editorial-advisory
  entry: 2026-11-25/greynoise-gt13-check-point-management-servers
  url_or_quote: 'record summary: "...so the headline speaks of access held, not held now, and the summary says named sectors."'
  summary: The record summary describes the wording of the headline and summary instead of stating what Greynoise reports; it is reader-facing (type correction, not internal). Say 'GreyNoise's visibility ended around 2026-11-02, and it lists seven sectors as examples'.
- code: F11
  category: editorial-advisory
  entry: 2026-08-20/cve-2026-73570-zimbra-snmp-command-injection-exploited
  url_or_quote: 'record: type correction, summary "Zimbra''s advisory table now assigns CVE-2026-137847 to the 10.1.21 password-recovery fix; the 2026-10-02 update said it listed no CVE."; section: "Zimbra''s advisory table now assigns CVE-2026-137847..."'
  summary: 'The CVE was published 2026-12-03, so the 2026-10-02 statement was accurate when written and this is a status change, not a correction. It is also a CVE id for a different Zimbra flaw (password-recovery codes) on an entry about CVE-2026-73570, which changes nothing the reader does (check 10h: internal or nothing). The section says ''now'' with no as-of date.'
```

## Retro

The Cisco advisory at version 1.4 (a claim about an earlier state of a living page) cannot be re-read from the cache and no archive rung works (jina credit exhausted, archive.org connection reset); an archived-copy lookup for revision-bound claims would save the unreadable row.
PDF cache bodies are JSON with escapes, so a substring check of a passage against the file fails; the ledger could print each PDF passage already decoded.
The cves[] fixed-field claim row shows passages for only two of the ten vendors in the field; a per-token presence list per vendor page would replace my loop of greps.
