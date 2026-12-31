**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-29T05:09:04Z · ended_at=2026-12-29T05:17:10Z · duration_seconds=486

## Verification report: 2026-12-29T0355Z-intel (iter1.s3, role first)

### F3 Citation does not support the claim

#1 · 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated · claim 9baa565c9a · "IIS logs: anonymous `POST /api/kbarticle/vote`, the second flaw's endpoint."
  The Detection list's only citation is Halo's checking guide (usehalo.com/checking-for-a-halo2shell-exploit), which never mentions /api/kbarticle/vote (no hit in the extract or the raw page). The path is on VulnCheck's CVE-2026-160778 page; Huntress lists it as a "Possible alternative entry point" only "with extra_actions or sqllookup in the body". As written the sign also matches any normal feedback vote, and Halo says "IIS logs hold neither the request body nor the API key header". Fix: cite VulnCheck on the bullet and say that only votes carrying extra_actions or sqllookup are suspect (needs a proxy or WAF body log), or cut the bullet.
  class: uncited

#2 · 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated · claim 86ba1debe6 · "Halo2Shell is now exploited. Preserve logs, upgrade self-hosted HaloPSA to 2.250.115 (beta 2.264.9), then run Halo's compromise checks."
  The change line is wider than its section: the 2026-12-29T04:44:04Z section states exploitation, the fixed versions, that upgrading does not remove an attacker, and the two CVE ids, and says nothing about preserving logs or running compromise checks. Fix: add one sentence to the section, cited to Halo's guide ("copy the IIS logs and any SentItems folders, and back up the database" before upgrading, then "upgrade and run the checks").
  class: actions

#3 · 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated · claim 275ad0ff48 · "CVE-2026-160777 and CVE-2026-160778, HaloPSA (Halo2Shell): unauthenticated SQL execution and code execution as SYSTEM"
  (low confidence) The title gives CVE-2026-160778 the Halo2Shell effects. VulnCheck describes it as "a missing authorization vulnerability in the anonymous /api/kbarticle/vote endpoint" that lets attackers, on instances with the required feedback configuration, "perform privileged actions"; no cited page states SQL execution or SYSTEM code execution for it. Low confidence because Halo's status page calls the second endpoint one "with the same vulnerability". Fix: put the effects on CVE-2026-160777 and name 160778 by its class (missing authorization).
  class: modality

#4 · 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code · claim f2af7891d3 · "carries CVE-2026-161211 for the flaw, the one W3C says an attacker used to enter, and rates it critical ([validator project, 2026-12-22](https://github.com/validator/validator/security/advisories/GHSA-h42g-x9f9-rgvr))"
  "the one W3C says an attacker used to enter" is cited only to the validator advisory, which does not mention W3C anywhere (extract and raw page). W3C's post carries it ("The attacker got in through a vulnerability in one of our public web services, the Nu HTML Checker", and it links GHSA-h42g-x9f9-rgvr). Fix: cite the W3C post for that clause.
  class: attribution

#5 · 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code · claim 168669100f · "change: {kind: exploited, line: "The flaw used against W3C is now CVE-2026-161211. Match it in scanner and advisory feeds and upgrade checker services to 26.12.22."}"
  kind "exploited" makes the site label this record "Now exploited" (site/reader_view.py CHANGE_LABEL), but nothing became newly exploited: W3C published the intrusion on 21 December and the entry has said so since 23 December; the only delta is a CVE id. The line also adds "upgrade checker services to 26.12.22", which its section does not state. Fix: make the record internal with no change block (see the F11 on this entry), or, if the 26 December intrusion is added, give it a kind and line that match that delta.
  class: exploitation

#6 · 2026-12-29/cacti-behind-nginx-with-php-fpm-unauthenticated · claim b9931a5241 · "a request that appends a login-exempt page such as `logout.php` to an administrative page runs it without authentication and can create a permanent administrator account."
  The body's opening paragraph states the bypass for any Cacti and drops the condition. The advisory: "When Cacti 1.2.31 or develop runs behind nginx with PHP-FPM and nginx does not check that the PHP file exists, a stranger without a login can ...", and it lists a file check and cgi.fix_pathinfo=0 as "Closed". Fix: open the sentence with "Behind nginx with PHP-FPM and without a file check, ...".
  class: scope

### F5 Claims missing inline citation

#7 · 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated · claim fe714ec926 · "**Triage:** HaloPSA itself runs the renderer for email-template previews, and each of the three requests is normal alone; a renderer starting a shell, or the three together from one client, is the signal."
  The Triage line has no citation, and "each of the three requests is normal alone" is not in the cited narrative. Halo's guide says it ("Each of these is also normal use ... The sign is the three together"). Fix: cite the guide on this line.
  class: uncited

### F8 Needs more research

#8 · 2026-12-29/cacti-behind-nginx-with-php-fpm-unauthenticated · "**Detection:** nginx access logs for requests with more than one PHP filename, such as an administrative script followed by `logout.php`, and a review of administrator accounts"
  Left open: data can be read with no account. The advisory: "Without creating an account, /cacti/host.php/logout.php/?action=edit&id=1 shows a device with its SNMP community in the same way"; Field Effect: the technique "can also expose ... SNMP community strings", and researchers report Cacti 1.2.31 "does not record account creation" in its application log. A clean account review therefore does not clear a server. Decision: treat SNMP community strings as exposed and rotate them where the access log shows the pattern. Can extend or replace the Defender takeaway sentence.
  class: scope

#9 · 2026-12-29/cacti-behind-nginx-with-php-fpm-unauthenticated · "which includes the packaged default server of Rocky 9; the Fedora, CentOS Stream and Alma PHP packages ship the same configuration text"
  Exposure omits who else is and is not exposed. The advisory also names "nginx's own published PHP example, and ... a server set up by your nginx guide for Rocky 9/10, because the packaged default server stays active on the same web root", and lists as closed "the EPEL package 1.2.30-2.el9 with its own nginx file". A team that built its own server block from Cacti's guide can read the current line as not its case. Fix: name the guide setup and the nginx example, and the EPEL exception (can replace the Fedora/CentOS/Alma clause). The title also names only "1.2.31" where the range is 1.2.0 to 1.2.31 and develop.
  class: scope

#10 · 2026-12-29/cacti-behind-nginx-with-php-fpm-unauthenticated · "(or set cgi.fix_pathinfo=0 for the pool)"
  A condition is dropped from the action: Field Effect says "Alternatively, configure cgi.fix_pathinfo=0 in PHP-FPM after testing compatibility with other applications using the same pool". Fix: add "after testing the other applications on that pool".
  class: actions

#11 · 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated · "on any hit isolate it, rebuild where code execution is confirmed, and rotate every password, API key and secret stored in HaloPSA from a clean machine."
  actions[1] drops the vendor's condition on what to do after a hit. Halo's status page: "isolate the affected server ... preserve all relevant logs and contact Halo Support before taking any further remedial action"; the guide: "contact Halo support before you delete or change anything else". As written it sends the team to rebuild and rotate without that step. Fix: "on any hit isolate it, keep the logs and contact Halo support before changing anything, then rebuild ...".
  class: actions

#12 · 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated · "**Exposure:** self-hosted HaloPSA below the fixed versions; Halo advises taking offline any still unpatched"
  Two steps for self-hosted servers beyond upgrading are missing. Halo's status page: "review the permissions of the SQL Server user account used by Halo, ensuring that it does not have the sysadmin role, and that xp_cmdshell is disabled". Huntress: "On-premise customers are advised to enable" the Self Service Portal settings that require a login for the portal, the knowledge base and approvals. Both change what a team does after patching. Can replace "An IT provider's HaloPSA holds its clients' contacts, device inventory, ticket history and often credentials".
  class: fix

#13 · 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code · "https://www.w3.org/blog/2026/security-incident-of-19-20-december-2026/"
  The entry's own primary now carries an update the run missed: "On 26 December 2026 we discovered a secondary intrusion of smaller scope and impact" and "have temporarily disabled more of our public services including publication tools" (spec generator, pubrules checker, labs.w3.org tools, htmldiff), reopening expected in early January. Read by WebFetch, twice with the same sentences (the container gets 403). No entry or run note mentions it. Decision: whether to treat the incident as contained. Fix: add it as this update's delta (summary, section, change line), dated 26 December and cited to the W3C post.
  class: revision

### F10 Missed angles

#14 · 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated · "The database, API-key and password-reset stages start no process, so a clean endpoint check does not rule them out."
  This fire cut a sentence that is still true and that nothing newer replaces. Huntress: "The earlier stages (database access, the admin API key and the password reset) do not start processes, so endpoint telemetry can't rule them out; only IIS logs and HaloPSA's API application list can." The new sentence about the tool deleting its records makes a different point. Fix: restore it with the Huntress citation. Search query: "Huntress Halo2Shell endpoint telemetry earlier stages API application list".
  class: exploitation

### F11 Editorial / less-is-more flags

#16 · 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated · "Halo reports exploitation of some unpatched self-hosted HaloPSA servers ([Halo status page, 2026-12-27]"
  The section cites a living page labelled 27 December for a state the page added on 28 December (post of 3:58PM UTC; its 27 December posts reported no evidence of breach) and names no date in the sentence. Write "On 28 December Halo reported ...". The record summary also states only the exploitation, while the section states the fixed versions and the CVE ids too.
  class: date

#17 · 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code · "The checker project's advisory, updated 2026-12-28, carries CVE-2026-161211 for the flaw"
  A CVE id assignment alone changes nothing for a team that already upgraded to 26.12.22; the record should be internal with no change line. This falls away if the 26 December secondary intrusion (F8 on this entry) becomes the update's delta.
  class: revision

### F12 Single-source item without its flag

#15 · 2026-12-29/cacti-behind-nginx-with-php-fpm-unauthenticated · claim ae6fb449f4 · "verification: multi-source ... credibility: 1"
  One source looked: the Cacti project advisory with the reporter's research. Field Effect restates it ("The researcher reproduced the vulnerability ...", "The researcher demonstrated ...") and reports no test or observation of its own. Fix: verification single-source, credibility 2, and a sourcing_note saying the flaw rests on the project's advisory.
  class: attribution

### Verdict

NEEDS_FIXES (truth: 5, editorial: 9, advisory: 3)

Coverage: 1 F10 (a still-true sentence this fire cut from the HaloPSA entry); whole-run missed angles belong to shard s1
Claims: 44 in scope, 44 with a verdict row (F12 1, F3 6, F5 1, ok 36)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: uncited
  entry: 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated
  claim_id: "9baa565c9a"
  url_or_quote: "IIS logs: anonymous `POST /api/kbarticle/vote`, the second flaw's endpoint."
  summary: >-
    The Detection list's only citation is Halo's checking guide (usehalo.com/checking-for-a-halo2shell-exploit), which never mentions /api/kbarticle/vote (no hit in the extract or the raw page). The path is on VulnCheck's CVE-2026-160778 page; Huntress lists it as a "Possible alternative entry point" only "with extra_actions or sqllookup in the body". As written the sign also matches any normal feedback vote, and Halo says "IIS logs hold neither the request body nor the API key header". Fix: cite VulnCheck on the bullet and say that only votes carrying extra_actions or sqllookup are suspect (needs a proxy or WAF body log), or cut the bullet.
- code: F3
  category: claim-not-supported
  class: actions
  entry: 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated
  claim_id: "86ba1debe6"
  url_or_quote: "Halo2Shell is now exploited. Preserve logs, upgrade self-hosted HaloPSA to 2.250.115 (beta 2.264.9), then run Halo's compromise checks."
  summary: >-
    The change line is wider than its section: the 2026-12-29T04:44:04Z section states exploitation, the fixed versions, that upgrading does not remove an attacker, and the two CVE ids, and says nothing about preserving logs or running compromise checks. Fix: add one sentence to the section, cited to Halo's guide ("copy the IIS logs and any SentItems folders, and back up the database" before upgrading, then "upgrade and run the checks").
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated
  claim_id: "275ad0ff48"
  url_or_quote: "CVE-2026-160777 and CVE-2026-160778, HaloPSA (Halo2Shell): unauthenticated SQL execution and code execution as SYSTEM"
  summary: >-
    (low confidence) The title gives CVE-2026-160778 the Halo2Shell effects. VulnCheck describes it as "a missing authorization vulnerability in the anonymous /api/kbarticle/vote endpoint" that lets attackers, on instances with the required feedback configuration, "perform privileged actions"; no cited page states SQL execution or SYSTEM code execution for it. Low confidence because Halo's status page calls the second endpoint one "with the same vulnerability". Fix: put the effects on CVE-2026-160777 and name 160778 by its class (missing authorization).
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code
  claim_id: "f2af7891d3"
  url_or_quote: "carries CVE-2026-161211 for the flaw, the one W3C says an attacker used to enter, and rates it critical ([validator project, 2026-12-22](https://github.com/validator/validator/security/advisories/GHSA-h42g-x9f9-rgvr))"
  summary: >-
    "the one W3C says an attacker used to enter" is cited only to the validator advisory, which does not mention W3C anywhere (extract and raw page). W3C's post carries it ("The attacker got in through a vulnerability in one of our public web services, the Nu HTML Checker", and it links GHSA-h42g-x9f9-rgvr). Fix: cite the W3C post for that clause.
- code: F3
  category: claim-not-supported
  class: exploitation
  entry: 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code
  claim_id: "168669100f"
  url_or_quote: "change: {kind: exploited, line: \"The flaw used against W3C is now CVE-2026-161211. Match it in scanner and advisory feeds and upgrade checker services to 26.12.22.\"}"
  summary: >-
    kind "exploited" makes the site label this record "Now exploited" (site/reader_view.py CHANGE_LABEL), but nothing became newly exploited: W3C published the intrusion on 21 December and the entry has said so since 23 December; the only delta is a CVE id. The line also adds "upgrade checker services to 26.12.22", which its section does not state. Fix: make the record internal with no change block (see the F11 on this entry), or, if the 26 December intrusion is added, give it a kind and line that match that delta.
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-29/cacti-behind-nginx-with-php-fpm-unauthenticated
  claim_id: "b9931a5241"
  url_or_quote: "a request that appends a login-exempt page such as `logout.php` to an administrative page runs it without authentication and can create a permanent administrator account."
  summary: >-
    The body's opening paragraph states the bypass for any Cacti and drops the condition. The advisory: "When Cacti 1.2.31 or develop runs behind nginx with PHP-FPM and nginx does not check that the PHP file exists, a stranger without a login can ...", and it lists a file check and cgi.fix_pathinfo=0 as "Closed". Fix: open the sentence with "Behind nginx with PHP-FPM and without a file check, ...".
- code: F5
  category: missing-citation
  class: uncited
  entry: 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated
  claim_id: "fe714ec926"
  url_or_quote: "**Triage:** HaloPSA itself runs the renderer for email-template previews, and each of the three requests is normal alone; a renderer starting a shell, or the three together from one client, is the signal."
  summary: >-
    The Triage line has no citation, and "each of the three requests is normal alone" is not in the cited narrative. Halo's guide says it ("Each of these is also normal use ... The sign is the three together"). Fix: cite the guide on this line.
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-12-29/cacti-behind-nginx-with-php-fpm-unauthenticated
  url_or_quote: "**Detection:** nginx access logs for requests with more than one PHP filename, such as an administrative script followed by `logout.php`, and a review of administrator accounts"
  summary: >-
    Left open: data can be read with no account. The advisory: "Without creating an account, /cacti/host.php/logout.php/?action=edit&id=1 shows a device with its SNMP community in the same way"; Field Effect: the technique "can also expose ... SNMP community strings", and researchers report Cacti 1.2.31 "does not record account creation" in its application log. A clean account review therefore does not clear a server. Decision: treat SNMP community strings as exposed and rotate them where the access log shows the pattern. Can extend or replace the Defender takeaway sentence.
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-12-29/cacti-behind-nginx-with-php-fpm-unauthenticated
  url_or_quote: "which includes the packaged default server of Rocky 9; the Fedora, CentOS Stream and Alma PHP packages ship the same configuration text"
  summary: >-
    Exposure omits who else is and is not exposed. The advisory also names "nginx's own published PHP example, and ... a server set up by your nginx guide for Rocky 9/10, because the packaged default server stays active on the same web root", and lists as closed "the EPEL package 1.2.30-2.el9 with its own nginx file". A team that built its own server block from Cacti's guide can read the current line as not its case. Fix: name the guide setup and the nginx example, and the EPEL exception (can replace the Fedora/CentOS/Alma clause). The title also names only "1.2.31" where the range is 1.2.0 to 1.2.31 and develop.
- code: F8
  category: needs-more-research
  class: actions
  entry: 2026-12-29/cacti-behind-nginx-with-php-fpm-unauthenticated
  url_or_quote: "(or set cgi.fix_pathinfo=0 for the pool)"
  summary: >-
    A condition is dropped from the action: Field Effect says "Alternatively, configure cgi.fix_pathinfo=0 in PHP-FPM after testing compatibility with other applications using the same pool". Fix: add "after testing the other applications on that pool".
- code: F8
  category: needs-more-research
  class: actions
  entry: 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated
  url_or_quote: "on any hit isolate it, rebuild where code execution is confirmed, and rotate every password, API key and secret stored in HaloPSA from a clean machine."
  summary: >-
    actions[1] drops the vendor's condition on what to do after a hit. Halo's status page: "isolate the affected server ... preserve all relevant logs and contact Halo Support before taking any further remedial action"; the guide: "contact Halo support before you delete or change anything else". As written it sends the team to rebuild and rotate without that step. Fix: "on any hit isolate it, keep the logs and contact Halo support before changing anything, then rebuild ...".
- code: F8
  category: needs-more-research
  class: fix
  entry: 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated
  url_or_quote: "**Exposure:** self-hosted HaloPSA below the fixed versions; Halo advises taking offline any still unpatched"
  summary: >-
    Two steps for self-hosted servers beyond upgrading are missing. Halo's status page: "review the permissions of the SQL Server user account used by Halo, ensuring that it does not have the sysadmin role, and that xp_cmdshell is disabled". Huntress: "On-premise customers are advised to enable" the Self Service Portal settings that require a login for the portal, the knowledge base and approvals. Both change what a team does after patching. Can replace "An IT provider's HaloPSA holds its clients' contacts, device inventory, ticket history and often credentials".
- code: F8
  category: needs-more-research
  class: revision
  entry: 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code
  url_or_quote: "https://www.w3.org/blog/2026/security-incident-of-19-20-december-2026/"
  summary: >-
    The entry's own primary now carries an update the run missed: "On 26 December 2026 we discovered a secondary intrusion of smaller scope and impact" and "have temporarily disabled more of our public services including publication tools" (spec generator, pubrules checker, labs.w3.org tools, htmldiff), reopening expected in early January. Read by WebFetch, twice with the same sentences (the container gets 403). No entry or run note mentions it. Decision: whether to treat the incident as contained. Fix: add it as this update's delta (summary, section, change line), dated 26 December and cited to the W3C post.
- code: F10
  category: missed-angle
  class: exploitation
  entry: 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated
  url_or_quote: "The database, API-key and password-reset stages start no process, so a clean endpoint check does not rule them out."
  summary: >-
    This fire cut a sentence that is still true and that nothing newer replaces. Huntress: "The earlier stages (database access, the admin API key and the password reset) do not start processes, so endpoint telemetry can't rule them out; only IIS logs and HaloPSA's API application list can." The new sentence about the tool deleting its records makes a different point. Fix: restore it with the Huntress citation. Search query: "Huntress Halo2Shell endpoint telemetry earlier stages API application list".
- code: F12
  category: single-source-flag-missing
  class: attribution
  entry: 2026-12-29/cacti-behind-nginx-with-php-fpm-unauthenticated
  claim_id: "ae6fb449f4"
  url_or_quote: "verification: multi-source ... credibility: 1"
  summary: >-
    One source looked: the Cacti project advisory with the reporter's research. Field Effect restates it ("The researcher reproduced the vulnerability ...", "The researcher demonstrated ...") and reports no test or observation of its own. Fix: verification single-source, credibility 2, and a sourcing_note saying the flaw rests on the project's advisory.
- code: F11
  category: editorial-advisory
  class: date
  entry: 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated
  url_or_quote: "Halo reports exploitation of some unpatched self-hosted HaloPSA servers ([Halo status page, 2026-12-27]"
  summary: >-
    The section cites a living page labelled 27 December for a state the page added on 28 December (post of 3:58PM UTC; its 27 December posts reported no evidence of breach) and names no date in the sentence. Write "On 28 December Halo reported ...". The record summary also states only the exploitation, while the section states the fixed versions and the CVE ids too.
- code: F11
  category: editorial-advisory
  class: revision
  entry: 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code
  url_or_quote: "The checker project's advisory, updated 2026-12-28, carries CVE-2026-161211 for the flaw"
  summary: >-
    A CVE id assignment alone changes nothing for a team that already upgraded to 26.12.22; the record should be internal with no change line. This falls away if the 26 December secondary intrusion (F8 on this entry) becomes the update's delta.
```

## Retro

The W3C post answers 403 to the container, is not in the body cache and the Jina credit is empty, so every W3C fact took a WebFetch; its 26 December update shows the fire never read the page on this update.
Change: when a run updates an entry, re-read that entry's living primary (victim post, vendor status page) at research time and cache it, so verifiers see its current revision.
