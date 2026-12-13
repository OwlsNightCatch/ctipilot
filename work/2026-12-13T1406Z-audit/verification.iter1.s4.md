**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-13T16:19:16Z · ended_at=2026-12-13T16:36:00Z · duration_seconds=1004

## Verification report: 2026-12-13T1406Z-audit (iter1.s4, role first)

### F3 Citation does not support the claim

#3 · 2026-08-15/france-dgfip-tax-authority-credential-intrusion · claim deb89816fa · "an authorised external party's credentials ..., which, by The Hacker News's reading of ANSSI's report, were probably taken by infostealer malware from computers DGFiP did not manage"
  The Hacker News (https://thehackernews.com/2026/09/french-tax-data-theft-using-stolen.html) applies the infostealer reading to route 1 only: 'The first route relied on several dozen passwords belonging to DGFIP staff, stolen over three months. They were probably taken by infostealers'. Route 2 (the APEX partner portal for notaries and land surveyors) is described as a possibly compromised surveyor computer that let the attacker bypass the one-time code, not as infostealer theft of the third party's credentials. The relative clause binds both the agent account and the authorised third party's credentials; restrict it to the DGFiP staff passwords.
  class: attribution

#4 · 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws · claim f47d3d5f14 · "says application logs alone cannot show success"
  AhnLab (https://asec.ahnlab.com/en/96989/) says it is 'difficult to determine whether an attack was successful based on application logs alone'; the entry hardens that hedge into 'cannot show success'. Restore 'is hard to judge from application logs alone'.
  class: modality

#5 · 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack · claim c222acce66 · "[Danfoss, 2026-11-30] (DSA-2026-12-02, the clause 'it now says it "is aware of reports indicating that this vulnerability has been actively exploited in the wild"')"
  The label 2026-11-30 is the page's revision date. The DSA-2026-12-02 update log reads '30 November 2026: Update / 20 November 2026: Publication', and the same URL is labelled [Danfoss, 2026-11-20] elsewhere in the entry. A page revised in place keeps its publication date as the label and names the revision in prose (the prose already says 2026-11-30). Use 2026-11-20 for the label here and in the new sources[] record for this URL.
  class: date

#13 · 2026-08-15/france-dgfip-tax-authority-credential-intrusion · claim 6722334091 · "(low confidence) No cited source compares the DGFiP access path with an Education Ministry account or a Żabka supplier account"
  (low confidence) The ANSSI page the clause cites says the exposed architecture opens 'un risque de latéralisation depuis des ressources d'organismes tiers (comme cela a été le cas depuis le ministère de l'Éducation nationale)', so it does tie the Education Ministry to lateral movement in this report's findings. 'Compares' is arguably literal, but 'no cited source' overstates; say ANSSI names the ministry as a lateral-movement origin without describing the account.
  class: scope

#14 · 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws · claim 3354154341 · "(low confidence) The release notes state no exploitation."
  (low confidence) nginx.org CHANGES and CHANGES-1.30 simply do not mention exploitation (no 'exploit' on either page); 'state no exploitation' reads as a statement that none occurred. Use 'do not mention exploitation'.
  class: exploitation

#15 · 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws · claim 4690bb0c28 · "(low confidence) ... (CVE-2026-141138) ([nginx.org, 2026-11-23](https://nginx.org/en/CHANGES); [nginx.org, 2026-11-23](https://nginx.org/en/CHANGES-1.30))"
  (low confidence) The clause is about releases 'both dated 2026-12-09' and the pages list them under '09 Dec 2026', but both citations carry the label 2026-11-23, the date of the earlier 1.31.10/1.30.8 entry on the same living pages. Label the clause with 2026-12-09.
  class: date

#17 · 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack · claim c38c2cc635 · "(low confidence) [CERT-FR, 2026-12-01] on 'CERT-FR closed its alert on 2026-12-01'"
  (low confidence) 2026-12-01 is the closing-version date in the CERT-FR alert's version table ('01 décembre 2026 — Clôture de l'alerte. Cela ne signifie pas la fin d'une menace'); the alert's first version, and so its publication date, is 12 October 2026. The prose already names the closure date, so the label should be the publication date.
  class: date

#18 · 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack · claim 763088cbe5 · "(low confidence) Danfoss revised DSA-2026-12-02 on 2026-11-30 to say it is aware of reports that CVE-2026-127057 ... has been actively exploited in the wild"
  (low confidence) The advisory's update log gives only '30 November 2026: Update / 20 November 2026: Publication' and does not say what the update changed; the page's Exploitation Status line is what it says now. The earlier sections describe DSA-2026-12-02 without any exploitation status, which makes the reading plausible, but 'revised ... to say' is an inference. Same wording in the summary (251f963a0c) and the 2026-12-13 section.
  class: revision

### F4 Unsupported / hallucinated facts

#1 · 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws · claim 8291cb643e · "update to 1.31.11, 1.30.9, Plus 37.3.1.1"
  Headline names NGINX Plus 37.3.1.1 as the update target, but the F5 release notes the entry cites (https://docs.nginx.com/nginx/releases/) list NGINX Plus PLS.37.0.10.1 LTS (December 09, 2026) as 'a security release' carrying the six new fixes (CVE-2026-137663, -141128, -141132, -141133, -141135, -141138) and name PLS.37.3.2.1 as the current CR; 37.3.1.1 does not carry them. The entry's own 2026-12-13 section says 1.31.11 and 1.30.9 fix six further flaws, so a reader who follows the headline's Plus target leaves them open. Name 37.3.2.1 and 37.0.10.1 (cite the F5 notes).
  class: fix

#2 · 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws · claim 3ac16de729 · "NGINX Plus to at least 37.3.1.1 or 37.0.9.1"
  actions[0] sets the Plus floor at 37.3.1.1 / 37.0.9.1 while giving as its reason that 'earlier builds leave later-fixed flaws open'. https://docs.nginx.com/nginx/releases/ shows the six worker-process fixes only in PLS.37.3.2.1 CR and PLS.37.0.10.1 LTS (both December 09, 2026); 37.3.1.1 and 37.0.9.1 carry only the CPU-exhaustion fix. The 'at least' form also hedges the target. State 37.3.2.1 or 37.0.10.1.
  class: fix

#6 · 2026-07-09/cve-2026-56291-balbooa-forms-joomla-unauth-file-upload-rce · "(pre-existing) Notably, the changelog lists these as ordinary "Fixed" items — one bullet mentions improving upload security — but nowhere flags that they close an actively-exploited remote code execution flaw or references the CVE"
  (pre-existing) The cited Balbooa changelog (https://www.balbooa.com/help/joomla-forms-documentation/basics/changelog) carries a dedicated entry '2.4.1 — 09.07.2026 / Security / This release addresses a security vulnerability affecting previous Forms versions / CVE : CVE-2026-56291 / Security Fixes: ... / Affected Versions: 2.4.0 and earlier / Action Required: Update to Forms 2.4.1 immediately / Review the images/baforms/uploads/ directory ... and remove any unexpected PHP files'. The sentence asserts the opposite (ordinary 'Fixed' items, no CVE reference). Remove or rewrite it, and fix the sourcing_note that says the fix was 'confirmed against Balbooa's 2.4.1 changelog' consistently; the changelog's own post-compromise directory review is also worth carrying into the Exposure or Detection line.
  class: uncited

#7 · 2026-07-26/rapid7-exposed-webdav-delivery-lab-cve-2025-33053-clickfix · claim c8de599929 · "(pre-existing) sourcing_note: "CVSS and patched-version data for CVE-2025-33053 are not stated in the cited research"; cves[].fixed: "not stated in the cited research""
  (pre-existing) The Hacker News page the entry cites as corroborating (https://thehackernews.com/2026/07/exposed-server-reveals-ai-assisted.html) states 'CVE-2025-33053 (CVSS 8.8, now in CISA's KEV catalog)' and 'Microsoft patched the flaw in June 2025.' So the cited sources do state a score and a patch date. cvss: null is acceptable (THN is not the owner), but the note and the fixed field assert an absence the cited page contradicts. Say that Rapid7 gives neither and The Hacker News reports CVSS 8.8 and a June 2025 patch (or cite Microsoft's advisory).
  class: cvss

### F5 Claims missing inline citation

#8 · 2026-11-22/monai-label-path-traversal-zero-day-found-by-cairn-ai-agents · claim a6ea986e7e · "(pre-existing) cves[CVE-2026-133968].cvss "9.8" (body: 'The CVSS 3.1 score of 9.8 is the CVE record's')"
  (pre-existing) No cited page carries the score: the 0.8.6 release notes say only 'critical', the GHSA page says 'Severity: Critical, CVE ID: No known CVE', and the AWS post prints no score. The CVE record (https://cveawg.mitre.org/api/cve/CVE-2026-133968, read this iteration) does carry cvssV3_1 baseScore 9.8, vector CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H, and 'as exploited in the wild starting in September 2026', so the value is right but uncited. Cite the CVE record in sources[] and inline, or set null.
  class: cvss

#9 · 2026-08-16/cve-2026-71362-adobe-commerce-customer-account-takeover · claim 8ef0fe006a · "hold exactly the customer records this flaw hands over, and the payment-adjacent data in those accounts is what makes a session takeover worth automating"
  Uncited, and no cited page (Adobe APSB26-92, Sansec, BleepingComputer) mentions payment-adjacent data; Sansec says 'private customer data'. Cite what the pages say about the data reachable through a hijacked customer account or drop the payment claim and the 'worth automating' motive.
  class: uncited

#10 · 2026-07-09/cve-2026-56291-balbooa-forms-joomla-unauth-file-upload-rce · claim 55bf0ef88e · "the third unrelated Joomla third-party extension disclosed with the identical unauthenticated file-upload-to-RCE class in roughly two weeks ... and all three were surfaced by the same research outfit"
  No citation on the sentence. The mySites.guru sibling posts are dated 2026-06-15 (SP Page Builder) and 2026-06-27 (Page Builder CK) against 2026-07-08 for this flaw, 23 days first to third, so 'roughly two weeks' is not what the dates give (it is 11 days between the last two); the common finder is supported by those posts but not cited. The KEV date 7 July for CVE-2026-48908 and CVE-2026-56290 is correct. Cite the two posts and state the span from their dates.
  class: uncited

#19 · 2026-08-16/cve-2026-71362-adobe-commerce-customer-account-takeover · claim fb556c9902 · "(low confidence) There is no file to find and no process to spot"
  (low confidence) Absolute detection statement with no citation; Adobe, Sansec and BleepingComputer describe the authentication bypass and attempts but none says what a successful takeover leaves on a host. Hedge it ('typically leaves no host artefact') or cite.
  class: uncited

#20 · 2026-08-31/ai-infrastructure-litellm-ragflow-kestra-intrusions · claim a7ef7e1a9b · "(low confidence) cves[CVE-2026-48710].cvss "6.5""
  (low confidence) The Starlette GHSA page (https://github.com/Kludex/starlette/security/advisories/GHSA-86qp-5c8j-p5mr) prints 'Severity: Medium' and the vector CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:L/A:N but no numeric score in its text (6.5 is the value that vector computes to). Cite a page that prints it or note that it is computed from the vector.
  class: cvss

#21 · 2026-08-31/ai-infrastructure-litellm-ragflow-kestra-intrusions · claim be5bcefe10 · "(low confidence) The LiteLLM chain itself was disclosed in June 2026"
  (low confidence) Uncited date. The LiteLLM advisory half (CVE-2026-42271) is dated 2026-06-09 but the Starlette half (CVE-2026-48710) was published 2026-05-21, so 'the chain ... was disclosed in June 2026' holds only for the LiteLLM part; cite the advisory and say which half.
  class: date

### F8 Needs more research

#11 · 2026-07-09/cve-2026-56291-balbooa-forms-joomla-unauth-file-upload-rce · "(pre-existing) summary: "Anyone running Joomla with Balbooa Forms should update to 2.4.1 now"; actions[0]: "update all installs to 2.4.1 or later"; takeaway: "patch Balbooa Forms to ≥2.4.1 now""
  (pre-existing) The cited mySites.guru page (date_modified 2026-11-08) now says '**Do not stop at 2.4.1.** ... minimum safe version is now 2.4.3.2' (updated 29 Sept 2026 to 2.4.3.4) and lists CVE-2026-65880 (RCE, 10.0, fixed in 2.4.3), CVE-2026-67364 (10.0) and CVE-2026-67363 (7.7); Balbooa's changelog is at 2.4.5.0 (01.12.2026). The page's affected boundary for CVE-2026-56291 itself is still right, but the update target in the summary, actions and takeaway leaves readers on a build the researcher calls unsafe. Name the current minimum from the page or say 2.4.1 fixes only this CVE.
  class: version

#12 · 2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo · claim cb61c0c5cb · "cves[CVE-2026-111497].fixed now ends '... SAP Commerce Cloud JavaScript Storefront (COM_CLOUD 2211-JDK21): SAP note 3854530'; cves[].affected ends at 'Apple tvOS before 27.2.1 on Apple TV 4K 2nd generation and later'"
  The fire added SAP Commerce Cloud to fixed, entities, affected_products and sources, but cves[].affected does not name it, so the row lists a fix for a product it never lists as affected (check 8: affected and fixed must match the prose). Add 'SAP Commerce Cloud JavaScript Storefront COM_CLOUD 2211-JDK21 (SAP note 3854530)' to affected; the sourcing_note also says only Mitel rates the flaw 8.1 while SAP's table (checked this iteration: 'High | 8.1') does too.
  class: version

### F11 Editorial / less-is-more flags

#22 · 2026-08-15/france-dgfip-tax-authority-credential-intrusion · claim bbefa77f9d · "already tracked here"
  Workflow language in reader-facing text of the 2026-09-06 section ('the DGFiP/Éducation nationale/Bloctel thread already tracked here'); also 'this entry tracks' elsewhere in older text. Say 'the DGFiP, Éducation nationale and Bloctel cases covered above'.

### F14 Quantifier without source

#16 · 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws · claim 9cf960dcbb · "(low confidence) AhnLab ASEC maps the access-log and error-log traces each nginx2root flaw leaves"
  (low confidence) AhnLab prints an access.log trace (HEAD requests with 206 responses) only for CVE-2026-123007; the other four flaws show error.log traces (worker crash, Figure captions) and the mail proxy flaw also shell-execution traces. 'each ... flaw' with both log types over-generalises; say error-log traces for all five and access-log traces for the HTTP/2 flaw.
  class: scope

### Verdict

NEEDS_FIXES (truth: 7, editorial: 3, advisory: 12)

Coverage: no missed angle found (VAPOR PANDA / ARTEX already has its own entry; Balbooa follow-on CVEs are covered by the F8 finding)
Claims: 63 in scope, 63 with a verdict row (F14 1, F3 8, F4 3, F5 6, ok 45)

### Findings summary (machine-readable)

```yaml
- code: F4
  category: hallucinated-fact
  class: fix
  entry: 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws
  claim_id: 8291cb643e
  url_or_quote: update to 1.31.11, 1.30.9, Plus 37.3.1.1
  summary: Headline names NGINX Plus 37.3.1.1 as the update target, but the F5 release notes the entry cites (https://docs.nginx.com/nginx/releases/) list NGINX Plus PLS.37.0.10.1 LTS (December 09, 2026) as 'a security release' carrying the six new fixes (CVE-2026-137663, -141128, -141132, -141133, -141135, -141138) and name PLS.37.3.2.1 as the current CR; 37.3.1.1 does not carry them. The entry's own 2026-12-13 section says 1.31.11 and 1.30.9 fix six further flaws, so a reader who follows the headline's Plus target leaves them open. Name 37.3.2.1 and 37.0.10.1 (cite the F5 notes).
- code: F4
  category: hallucinated-fact
  class: fix
  entry: 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws
  claim_id: 3ac16de729
  url_or_quote: NGINX Plus to at least 37.3.1.1 or 37.0.9.1
  summary: actions[0] sets the Plus floor at 37.3.1.1 / 37.0.9.1 while giving as its reason that 'earlier builds leave later-fixed flaws open'. https://docs.nginx.com/nginx/releases/ shows the six worker-process fixes only in PLS.37.3.2.1 CR and PLS.37.0.10.1 LTS (both December 09, 2026); 37.3.1.1 and 37.0.9.1 carry only the CPU-exhaustion fix. The 'at least' form also hedges the target. State 37.3.2.1 or 37.0.10.1.
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-08-15/france-dgfip-tax-authority-credential-intrusion
  claim_id: deb89816fa
  url_or_quote: an authorised external party's credentials ..., which, by The Hacker News's reading of ANSSI's report, were probably taken by infostealer malware from computers DGFiP did not manage
  summary: 'The Hacker News (https://thehackernews.com/2026/09/french-tax-data-theft-using-stolen.html) applies the infostealer reading to route 1 only: ''The first route relied on several dozen passwords belonging to DGFIP staff, stolen over three months. They were probably taken by infostealers''. Route 2 (the APEX partner portal for notaries and land surveyors) is described as a possibly compromised surveyor computer that let the attacker bypass the one-time code, not as infostealer theft of the third party''s credentials. The relative clause binds both the agent account and the authorised third party''s credentials; restrict it to the DGFiP staff passwords.'
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws
  claim_id: f47d3d5f14
  url_or_quote: says application logs alone cannot show success
  summary: AhnLab (https://asec.ahnlab.com/en/96989/) says it is 'difficult to determine whether an attack was successful based on application logs alone'; the entry hardens that hedge into 'cannot show success'. Restore 'is hard to judge from application logs alone'.
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack
  claim_id: c222acce66
  url_or_quote: '[Danfoss, 2026-11-30] (DSA-2026-12-02, the clause ''it now says it "is aware of reports indicating that this vulnerability has been actively exploited in the wild"'')'
  summary: 'The label 2026-11-30 is the page''s revision date. The DSA-2026-12-02 update log reads ''30 November 2026: Update / 20 November 2026: Publication'', and the same URL is labelled [Danfoss, 2026-11-20] elsewhere in the entry. A page revised in place keeps its publication date as the label and names the revision in prose (the prose already says 2026-11-30). Use 2026-11-20 for the label here and in the new sources[] record for this URL.'
- code: F4
  category: hallucinated-fact
  class: uncited
  entry: 2026-07-09/cve-2026-56291-balbooa-forms-joomla-unauth-file-upload-rce
  url_or_quote: (pre-existing) Notably, the changelog lists these as ordinary "Fixed" items — one bullet mentions improving upload security — but nowhere flags that they close an actively-exploited remote code execution flaw or references the CVE
  summary: '(pre-existing) The cited Balbooa changelog (https://www.balbooa.com/help/joomla-forms-documentation/basics/changelog) carries a dedicated entry ''2.4.1 — 09.07.2026 / Security / This release addresses a security vulnerability affecting previous Forms versions / CVE : CVE-2026-56291 / Security Fixes: ... / Affected Versions: 2.4.0 and earlier / Action Required: Update to Forms 2.4.1 immediately / Review the images/baforms/uploads/ directory ... and remove any unexpected PHP files''. The sentence asserts the opposite (ordinary ''Fixed'' items, no CVE reference). Remove or rewrite it, and fix the sourcing_note that says the fix was ''confirmed against Balbooa''s 2.4.1 changelog'' consistently; the changelog''s own post-compromise directory review is also worth carrying into the Exposure or Detection line.'
- code: F4
  category: hallucinated-fact
  class: cvss
  entry: 2026-07-26/rapid7-exposed-webdav-delivery-lab-cve-2025-33053-clickfix
  claim_id: c8de599929
  url_or_quote: '(pre-existing) sourcing_note: "CVSS and patched-version data for CVE-2025-33053 are not stated in the cited research"; cves[].fixed: "not stated in the cited research"'
  summary: '(pre-existing) The Hacker News page the entry cites as corroborating (https://thehackernews.com/2026/07/exposed-server-reveals-ai-assisted.html) states ''CVE-2025-33053 (CVSS 8.8, now in CISA''s KEV catalog)'' and ''Microsoft patched the flaw in June 2025.'' So the cited sources do state a score and a patch date. cvss: null is acceptable (THN is not the owner), but the note and the fixed field assert an absence the cited page contradicts. Say that Rapid7 gives neither and The Hacker News reports CVSS 8.8 and a June 2025 patch (or cite Microsoft''s advisory).'
- code: F5
  category: missing-citation
  class: cvss
  entry: 2026-11-22/monai-label-path-traversal-zero-day-found-by-cairn-ai-agents
  claim_id: a6ea986e7e
  url_or_quote: '(pre-existing) cves[CVE-2026-133968].cvss "9.8" (body: ''The CVSS 3.1 score of 9.8 is the CVE record''s'')'
  summary: '(pre-existing) No cited page carries the score: the 0.8.6 release notes say only ''critical'', the GHSA page says ''Severity: Critical, CVE ID: No known CVE'', and the AWS post prints no score. The CVE record (https://cveawg.mitre.org/api/cve/CVE-2026-133968, read this iteration) does carry cvssV3_1 baseScore 9.8, vector CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H, and ''as exploited in the wild starting in September 2026'', so the value is right but uncited. Cite the CVE record in sources[] and inline, or set null.'
- code: F5
  category: missing-citation
  class: uncited
  entry: 2026-08-16/cve-2026-71362-adobe-commerce-customer-account-takeover
  claim_id: 8ef0fe006a
  url_or_quote: hold exactly the customer records this flaw hands over, and the payment-adjacent data in those accounts is what makes a session takeover worth automating
  summary: Uncited, and no cited page (Adobe APSB26-92, Sansec, BleepingComputer) mentions payment-adjacent data; Sansec says 'private customer data'. Cite what the pages say about the data reachable through a hijacked customer account or drop the payment claim and the 'worth automating' motive.
- code: F5
  category: missing-citation
  class: uncited
  entry: 2026-07-09/cve-2026-56291-balbooa-forms-joomla-unauth-file-upload-rce
  claim_id: 55bf0ef88e
  url_or_quote: the third unrelated Joomla third-party extension disclosed with the identical unauthenticated file-upload-to-RCE class in roughly two weeks ... and all three were surfaced by the same research outfit
  summary: No citation on the sentence. The mySites.guru sibling posts are dated 2026-06-15 (SP Page Builder) and 2026-06-27 (Page Builder CK) against 2026-07-08 for this flaw, 23 days first to third, so 'roughly two weeks' is not what the dates give (it is 11 days between the last two); the common finder is supported by those posts but not cited. The KEV date 7 July for CVE-2026-48908 and CVE-2026-56290 is correct. Cite the two posts and state the span from their dates.
- code: F8
  category: needs-more-research
  class: version
  entry: 2026-07-09/cve-2026-56291-balbooa-forms-joomla-unauth-file-upload-rce
  url_or_quote: '(pre-existing) summary: "Anyone running Joomla with Balbooa Forms should update to 2.4.1 now"; actions[0]: "update all installs to 2.4.1 or later"; takeaway: "patch Balbooa Forms to ≥2.4.1 now"'
  summary: (pre-existing) The cited mySites.guru page (date_modified 2026-11-08) now says '**Do not stop at 2.4.1.** ... minimum safe version is now 2.4.3.2' (updated 29 Sept 2026 to 2.4.3.4) and lists CVE-2026-65880 (RCE, 10.0, fixed in 2.4.3), CVE-2026-67364 (10.0) and CVE-2026-67363 (7.7); Balbooa's changelog is at 2.4.5.0 (01.12.2026). The page's affected boundary for CVE-2026-56291 itself is still right, but the update target in the summary, actions and takeaway leaves readers on a build the researcher calls unsafe. Name the current minimum from the page or say 2.4.1 fixes only this CVE.
- code: F8
  category: needs-more-research
  class: version
  entry: 2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo
  claim_id: cb61c0c5cb
  url_or_quote: 'cves[CVE-2026-111497].fixed now ends ''... SAP Commerce Cloud JavaScript Storefront (COM_CLOUD 2211-JDK21): SAP note 3854530''; cves[].affected ends at ''Apple tvOS before 27.2.1 on Apple TV 4K 2nd generation and later'''
  summary: 'The fire added SAP Commerce Cloud to fixed, entities, affected_products and sources, but cves[].affected does not name it, so the row lists a fix for a product it never lists as affected (check 8: affected and fixed must match the prose). Add ''SAP Commerce Cloud JavaScript Storefront COM_CLOUD 2211-JDK21 (SAP note 3854530)'' to affected; the sourcing_note also says only Mitel rates the flaw 8.1 while SAP''s table (checked this iteration: ''High | 8.1'') does too.'
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-08-15/france-dgfip-tax-authority-credential-intrusion
  claim_id: '6722334091'
  url_or_quote: (low confidence) No cited source compares the DGFiP access path with an Education Ministry account or a Żabka supplier account
  summary: (low confidence) The ANSSI page the clause cites says the exposed architecture opens 'un risque de latéralisation depuis des ressources d'organismes tiers (comme cela a été le cas depuis le ministère de l'Éducation nationale)', so it does tie the Education Ministry to lateral movement in this report's findings. 'Compares' is arguably literal, but 'no cited source' overstates; say ANSSI names the ministry as a lateral-movement origin without describing the account.
- code: F3
  category: claim-not-supported
  class: exploitation
  entry: 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws
  claim_id: '3354154341'
  url_or_quote: (low confidence) The release notes state no exploitation.
  summary: (low confidence) nginx.org CHANGES and CHANGES-1.30 simply do not mention exploitation (no 'exploit' on either page); 'state no exploitation' reads as a statement that none occurred. Use 'do not mention exploitation'.
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws
  claim_id: 4690bb0c28
  url_or_quote: (low confidence) ... (CVE-2026-141138) ([nginx.org, 2026-11-23](https://nginx.org/en/CHANGES); [nginx.org, 2026-11-23](https://nginx.org/en/CHANGES-1.30))
  summary: (low confidence) The clause is about releases 'both dated 2026-12-09' and the pages list them under '09 Dec 2026', but both citations carry the label 2026-11-23, the date of the earlier 1.31.10/1.30.8 entry on the same living pages. Label the clause with 2026-12-09.
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws
  claim_id: 9cf960dcbb
  url_or_quote: (low confidence) AhnLab ASEC maps the access-log and error-log traces each nginx2root flaw leaves
  summary: (low confidence) AhnLab prints an access.log trace (HEAD requests with 206 responses) only for CVE-2026-123007; the other four flaws show error.log traces (worker crash, Figure captions) and the mail proxy flaw also shell-execution traces. 'each ... flaw' with both log types over-generalises; say error-log traces for all five and access-log traces for the HTTP/2 flaw.
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack
  claim_id: c38c2cc635
  url_or_quote: (low confidence) [CERT-FR, 2026-12-01] on 'CERT-FR closed its alert on 2026-12-01'
  summary: (low confidence) 2026-12-01 is the closing-version date in the CERT-FR alert's version table ('01 décembre 2026 — Clôture de l'alerte. Cela ne signifie pas la fin d'une menace'); the alert's first version, and so its publication date, is 12 October 2026. The prose already names the closure date, so the label should be the publication date.
- code: F3
  category: claim-not-supported
  class: revision
  entry: 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack
  claim_id: 763088cbe5
  url_or_quote: (low confidence) Danfoss revised DSA-2026-12-02 on 2026-11-30 to say it is aware of reports that CVE-2026-127057 ... has been actively exploited in the wild
  summary: '(low confidence) The advisory''s update log gives only ''30 November 2026: Update / 20 November 2026: Publication'' and does not say what the update changed; the page''s Exploitation Status line is what it says now. The earlier sections describe DSA-2026-12-02 without any exploitation status, which makes the reading plausible, but ''revised ... to say'' is an inference. Same wording in the summary (251f963a0c) and the 2026-12-13 section.'
- code: F5
  category: missing-citation
  class: uncited
  entry: 2026-08-16/cve-2026-71362-adobe-commerce-customer-account-takeover
  claim_id: fb556c9902
  url_or_quote: (low confidence) There is no file to find and no process to spot
  summary: (low confidence) Absolute detection statement with no citation; Adobe, Sansec and BleepingComputer describe the authentication bypass and attempts but none says what a successful takeover leaves on a host. Hedge it ('typically leaves no host artefact') or cite.
- code: F5
  category: missing-citation
  class: cvss
  entry: 2026-08-31/ai-infrastructure-litellm-ragflow-kestra-intrusions
  claim_id: a7ef7e1a9b
  url_or_quote: (low confidence) cves[CVE-2026-48710].cvss "6.5"
  summary: '(low confidence) The Starlette GHSA page (https://github.com/Kludex/starlette/security/advisories/GHSA-86qp-5c8j-p5mr) prints ''Severity: Medium'' and the vector CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:L/A:N but no numeric score in its text (6.5 is the value that vector computes to). Cite a page that prints it or note that it is computed from the vector.'
- code: F5
  category: missing-citation
  class: date
  entry: 2026-08-31/ai-infrastructure-litellm-ragflow-kestra-intrusions
  claim_id: be5bcefe10
  url_or_quote: (low confidence) The LiteLLM chain itself was disclosed in June 2026
  summary: (low confidence) Uncited date. The LiteLLM advisory half (CVE-2026-42271) is dated 2026-06-09 but the Starlette half (CVE-2026-48710) was published 2026-05-21, so 'the chain ... was disclosed in June 2026' holds only for the LiteLLM part; cite the advisory and say which half.
- code: F11
  category: editorial-advisory
  entry: 2026-08-15/france-dgfip-tax-authority-credential-intrusion
  claim_id: bbefa77f9d
  url_or_quote: already tracked here
  summary: Workflow language in reader-facing text of the 2026-09-06 section ('the DGFiP/Éducation nationale/Bloctel thread already tracked here'); also 'this entry tracks' elsewhere in older text. Say 'the DGFiP, Éducation nationale and Bloctel cases covered above'.
```

## Retro

Numeric-looking claim ids (3354154341, 6722334091) load as ints from the scope YAML, which broke id lookups; quote ids in the scope file.
cves[] rows carry multi-KB affected/fixed text and no passage on the changed substring; a row limited to the diffed substring would cut reading time.
CVE.org JSON records are not cached (JS shell), so a cves[].cvss check needed a manual cveawg.mitre.org fetch; caching it with the CVE id would settle the F5 class in one grep.
