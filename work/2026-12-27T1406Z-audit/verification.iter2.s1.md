**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-31T07:50:49Z · ended_at=2026-12-31T08:11:18Z · duration_seconds=1229

## Verification report: 2026-12-27T1406Z-audit (iter2.s1, role post-fix)

### Deltas

- #1, #2, #4, #5, #6, #8 (audit report): confirmed fixed.
- #3: applied (three more audits), but the count '65 such entries' still lacks its high and critical scope (new F14).
- #7: applied, but the added 28.6 h figure is measured from event_date, not the CVE record (new F3).
- #9-#13 (SonicWall): confirmed fixed; the correction's /wsproxy cookie sign cannot be run from the log (new F8).
- #23: declined, reason holds. #24, #25 (JFrog): confirmed fixed.
- #33-#38 (YOOtheme): the audit record is withdrawn and the standing text is a later fire's, not re-judged.
- #46-#48 (Pexip): audit entry withdrawn, nothing of it left to judge.
- #49 (HUG): declined, reason holds. #50: confirmed fixed ('can affect every partner').
- #71 (1Password), #73, #74 (Temurin): confirmed fixed.
- #75-#78 (LemonLDAP): confirmed fixed in the entry of 2026-12-31.
- #79, #80 (Next.js): audit entry withdrawn; the withdrawal note says the 12-31 fire read the same post, which it did not (new F4, report and run record).
- #94-#96 (Evidian), #97-#100 (Webmin), #175 (F5 145717): audit records withdrawn, not re-judged.
- #121, #138, #139 (XWiki): audit entry withdrawn; the record now on the 2026-12-29 entry belongs to shard s2's scope.
- #124, #125, #150 (BeyondTrust): confirmed fixed. #143, #144: declined as pre-existing, stand on purpose.
- #127 (CitrixBleed 2): confirmed fixed.
- #151-#154 (HCL Domino): confirmed fixed in the entry of 2026-12-31.
- #200 (Lazarus): confirmed fixed.

### F3 Citation does not support the claim

#1 · 2026-08-22/cve-2026-19586-tp-link-omada-openvpn-preauth-injection · claim 5101c92b47 · "An attempt leaves a line "User does not exist" with a quote or script code in the username in the gateway's VPN log"
  Matt Graham's script writes that line only under `[ "${CORRECT_PASSWORD}" = "" ] && [ "$auth_type" != "radius" ] && [ "$auth_type" != "ldap" ]`; "When it is set to `radius` or `ldap` the local file is not used". A RADIUS or LDAP gateway writes no such line, so a reader would search and wrongly conclude there were no attempts. Fix: "With local account authentication, an attempt can leave a line ...; a RADIUS or LDAP gateway writes none, so its absence rules nothing out", and give the body's first-place-to-look sentence the same condition.
  class: scope

#2 · 2026-08-22/cve-2026-19586-tp-link-omada-openvpn-preauth-injection · claim 3367c5c82f · "and it leaves a trace in the gateway's VPN log."
  The record summary drops the same condition: the page's log line is written only for local account authentication (not radius or ldap). Fix: "with local account authentication it can leave a trace in the gateway's VPN log".
  class: scope

#4 · docs/audits/2026-12-27-quality-audit.md · "By whole days it is 28.6 h over all 19."
  The sentence follows "a median of 13.3 h from the first publication of the CVE record to the entry", but the fire's own fire-review.md gives 28.6 h as "from event_date to discovered_at over 19 of 19", a different start point (not the CVE record). Fix: "Measured from the event date in whole days it is 28.6 h over all 19."
  class: count

### F4 Unsupported / hallucinated facts

#6 · docs/audits/2026-12-27-quality-audit.md · "The 12-31 fire read the same post and dropped it: a rare way to host Next.js, and no confirmed success."
  The audit's entry cited Acronis' post of 2026-12-21 (".../cinnabar-starling-an-ai-augmented-intrusion-campaign-targeting-us-policy-organizations/"). The 12-31 fire's findings, fetch log and cache hold only the second post of 2026-12-29 (".../cinnabar-starling-part-2-inside-an-ai-assisted-vulnerability-exploitation-pipeline/"), which names the attempt; the first post's URL appears nowhere in that fire's work directory. Fix: "The 12-31 fire met the same attempt in Acronis' second post of 12-29 and dropped it: ...".

#7 · runs/2026-12-27/2026-12-27T1406Z-audit.md · "The 2026-12-31 fire dropped it on the same report."
  Same error as in the report: the 12-31 fire dropped it on Acronis' follow-up post of 2026-12-29, not on the 2026-12-21 post this audit's entry cited. Fix: "The 2026-12-31 fire dropped it on Acronis' follow-up post of 2026-12-29."

### F8 Needs more research

#8 · 2026-07-14/sonicwall-sma1000-ssrf-cve-2026-15409-actively-exploited · "The sign to look for is a `/wsproxy` upgrade without a valid session cookie."
  A reader cannot run this: the access-log lines Volexity prints ("GET /wsproxy?...&host=0.0.0.0&port=1050 HTTP/1.1" 101 - "-" -) carry no cookie or session field. SonicWall PSIRT's runnable indicator is "requests to /wsproxy with suspicious host parameters with 101 http status" in extraweb_access.log. The record summary and the correction section give only the cookie. Fix in both: "a /wsproxy request answered 101 whose host parameter points at the appliance itself (0.0.0.0, 127.0.0.1, localhost)".
  class: exploitation

#9 · 2026-07-08/beyondtrust-rs-pra-preauth-bypass-cve-2026-40138-cluster · "self-hosted customers not on auto-update must apply the April security rollup or upgrade to RS 25.3.3"
  The words "or upgrade to RS 25.3.3" were added by this fire and drop Privileged Remote Access, which the entry also covers. BleepingComputer: "upgrade to RS 25.3.3 & above or PRA 25.3.3 & above". Fix: "or upgrade to RS or PRA 25.3.3 or later".
  class: fix

#10 · 2026-07-28/cve-2026-16812-arista-velocloud-orchestrator-exploited · "so look for requests to it in the web logs."
  "It" is the CA-rotation endpoint, which neither the advisory text nor the entry names by any path (the CSAF note says only an unauthenticated endpoint for CA rotation), so there is nothing to search for. Fix: cut the clause, or say that Arista publishes no path.

### F11 Editorial / less-is-more flags

#11 · 2026-08-22/cve-2026-19586-tp-link-omada-openvpn-preauth-injection · "type: improvement / "which the first version denied""
  The record replaces a false statement of the first version, so its type is a correction, not an improvement.
  class: revision

#12 · 2026-08-12/lazarus-operation-dream-job-cve-2026-68820-afd-fudmodule · "The August update belongs on every supported Windows client and server: Microsoft lists fixes from Windows 10 and Server 2012 up to Windows 11 26H1 and Server 2025."
  The record summary states only the patch scope; the section also changes where to look (the victim's cloud audit logs do not show MISTPEN's OneDrive traffic) and adds Check Point's compromised organisation headquartered in France. One added sentence would cover it.

#13 · 2026-09-01/jfrog-artifactory-cve-2026-82329-default-config-admin-bypass · "NCSC Switzerland's "Actively Exploited" status and watchTowr's report are one observation, not two: the NCSC post rests on watchTowr's."
  The record summary omits the section's next sentence, "Wiz Research later observed exploitation on its own", so alone it reads as if exploitation rested on one observation. Add the Wiz sentence.

#14 · 2026-07-09/unc1151-ghostwriter-gmail-realtime-2fa-phishing · "CERT Polska published its report on 12 June 2026, not on 8 July."
  The record summary states only the date; the same section also changes where to hunt for the phishing domains. Name that change in the summary.

#15 · 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve · "The current build for the cPanel & WHM plugin is 1.9.3.1040."
  The record summary gives the build without why it matters: it fixes two local privilege escalations rated 8.8 and one low flaw that 1.9.3.1039 does not, with no exploitation seen. Say so in the summary.

#16 · 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws · "R33 is affected by both HTTP/2 flaws, and R33 to R36 have no update."
  The section also says "F5's CVE record lists R33 for CVE-2026-121810 too" (the HTTP/3 flaw), which the record summary leaves out. Fix: "R33 is affected by both HTTP/2 flaws and by the HTTP/3 flaw, and R33 to R36 have no update."

### F14 Quantifier without source

#3 · 2026-07-09/unc1151-ghostwriter-gmail-realtime-2fa-phishing · claim df8279dbe1 · "the phishing domains only host the fake login page, so a hunt for those domains among mail senders finds nothing"
  CERT Polska says neither "only" nor "finds nothing": messages are "usually sent from Gmail accounts created specifically for this purpose, though occasionally compromised email accounts are used", "Attackers design domain names to align with phishing message content and the email addresses used to distribute those messages", and fake panels are also hosted "on compromised websites". Fix: "CERT Polska describes the phishing domains as hosting the fake login page and names none of them as a mail sender, so hunt for them in web and DNS logs".
  class: scope

#5 · docs/audits/2026-12-27-quality-audit.md · "65 such entries wait. / The old store: 65 entries without a claim-by-claim read."
  65 is what `legacy_review.py --unaudited` counts, which takes only priority critical and high of 2026-07-01 to 09-30. July to September entries without a claim-by-claim read number 273 (206 notable, 65 high, 2 routine; imported ones excluded), so the unqualified count understates the backlog. Fix: "65 high and critical entries of July to September wait", and the same scope in the watch item.
  class: count

#17 · docs/audits/2026-12-27-quality-audit.md · "Eight of their entries carry a CVE of a lead (section 9)."
  (low confidence) My count over the three cve-stream.json files gives 9 new entries (12 with updated ones) carrying a lead's CVE; 8 only if limited to new entries with a lead of the severe rule. Name the scope of the count or correct it.
  class: count

### Verdict

NEEDS_FIXES (truth: 7, editorial: 3, advisory: 7)

Coverage: no missed angle found (whole-run coverage checks are not run on a post-fix pass)
Claims: 101 in scope, 101 with a verdict row (F14 1, F3 2, ok 98)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-08-22/cve-2026-19586-tp-link-omada-openvpn-preauth-injection
  claim_id: "5101c92b47"
  url_or_quote: >-
    An attempt leaves a line "User does not exist" with a quote or script code in the username in the gateway's VPN log
  summary: >-
    Matt Graham's script writes that line only under `[ "${CORRECT_PASSWORD}" = "" ] && [ "$auth_type" != "radius" ] && [ "$auth_type" != "ldap" ]`; "When it is set to `radius` or `ldap` the local file is not used". A RADIUS or LDAP gateway writes no such line, so a reader would search and wrongly conclude there were no attempts. Fix: "With local account authentication, an attempt can leave a line ...; a RADIUS or LDAP gateway writes none, so its absence rules nothing out", and give the body's first-place-to-look sentence the same condition.
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-08-22/cve-2026-19586-tp-link-omada-openvpn-preauth-injection
  claim_id: "3367c5c82f"
  url_or_quote: >-
    and it leaves a trace in the gateway's VPN log.
  summary: >-
    The record summary drops the same condition: the page's log line is written only for local account authentication (not radius or ldap). Fix: "with local account authentication it can leave a trace in the gateway's VPN log".
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-07-09/unc1151-ghostwriter-gmail-realtime-2fa-phishing
  claim_id: "df8279dbe1"
  url_or_quote: >-
    the phishing domains only host the fake login page, so a hunt for those domains among mail senders finds nothing
  summary: >-
    CERT Polska says neither "only" nor "finds nothing": messages are "usually sent from Gmail accounts created specifically for this purpose, though occasionally compromised email accounts are used", "Attackers design domain names to align with phishing message content and the email addresses used to distribute those messages", and fake panels are also hosted "on compromised websites". Fix: "CERT Polska describes the phishing domains as hosting the fake login page and names none of them as a mail sender, so hunt for them in web and DNS logs".
- code: F3
  category: claim-not-supported
  class: count
  entry: docs/audits/2026-12-27-quality-audit.md
  url_or_quote: >-
    By whole days it is 28.6 h over all 19.
  summary: >-
    The sentence follows "a median of 13.3 h from the first publication of the CVE record to the entry", but the fire's own fire-review.md gives 28.6 h as "from event_date to discovered_at over 19 of 19", a different start point (not the CVE record). Fix: "Measured from the event date in whole days it is 28.6 h over all 19."
- code: F14
  category: quantifier-without-source
  class: count
  entry: docs/audits/2026-12-27-quality-audit.md
  url_or_quote: >-
    65 such entries wait. / The old store: 65 entries without a claim-by-claim read.
  summary: >-
    65 is what `legacy_review.py --unaudited` counts, which takes only priority critical and high of 2026-07-01 to 09-30. July to September entries without a claim-by-claim read number 273 (206 notable, 65 high, 2 routine; imported ones excluded), so the unqualified count understates the backlog. Fix: "65 high and critical entries of July to September wait", and the same scope in the watch item.
- code: F4
  category: hallucinated-fact
  entry: docs/audits/2026-12-27-quality-audit.md
  url_or_quote: >-
    The 12-31 fire read the same post and dropped it: a rare way to host Next.js, and no confirmed success.
  summary: >-
    The audit's entry cited Acronis' post of 2026-12-21 (".../cinnabar-starling-an-ai-augmented-intrusion-campaign-targeting-us-policy-organizations/"). The 12-31 fire's findings, fetch log and cache hold only the second post of 2026-12-29 (".../cinnabar-starling-part-2-inside-an-ai-assisted-vulnerability-exploitation-pipeline/"), which names the attempt; the first post's URL appears nowhere in that fire's work directory. Fix: "The 12-31 fire met the same attempt in Acronis' second post of 12-29 and dropped it: ...".
- code: F4
  category: hallucinated-fact
  entry: runs/2026-12-27/2026-12-27T1406Z-audit.md
  url_or_quote: >-
    The 2026-12-31 fire dropped it on the same report.
  summary: >-
    Same error as in the report: the 12-31 fire dropped it on Acronis' follow-up post of 2026-12-29, not on the 2026-12-21 post this audit's entry cited. Fix: "The 2026-12-31 fire dropped it on Acronis' follow-up post of 2026-12-29."
- code: F8
  category: needs-more-research
  class: exploitation
  entry: 2026-07-14/sonicwall-sma1000-ssrf-cve-2026-15409-actively-exploited
  url_or_quote: >-
    The sign to look for is a `/wsproxy` upgrade without a valid session cookie.
  summary: >-
    A reader cannot run this: the access-log lines Volexity prints ("GET /wsproxy?...&host=0.0.0.0&port=1050 HTTP/1.1" 101 - "-" -) carry no cookie or session field. SonicWall PSIRT's runnable indicator is "requests to /wsproxy with suspicious host parameters with 101 http status" in extraweb_access.log. The record summary and the correction section give only the cookie. Fix in both: "a /wsproxy request answered 101 whose host parameter points at the appliance itself (0.0.0.0, 127.0.0.1, localhost)".
- code: F8
  category: needs-more-research
  class: fix
  entry: 2026-07-08/beyondtrust-rs-pra-preauth-bypass-cve-2026-40138-cluster
  url_or_quote: >-
    self-hosted customers not on auto-update must apply the April security rollup or upgrade to RS 25.3.3
  summary: >-
    The words "or upgrade to RS 25.3.3" were added by this fire and drop Privileged Remote Access, which the entry also covers. BleepingComputer: "upgrade to RS 25.3.3 & above or PRA 25.3.3 & above". Fix: "or upgrade to RS or PRA 25.3.3 or later".
- code: F8
  category: needs-more-research
  entry: 2026-07-28/cve-2026-16812-arista-velocloud-orchestrator-exploited
  url_or_quote: >-
    so look for requests to it in the web logs.
  summary: >-
    "It" is the CA-rotation endpoint, which neither the advisory text nor the entry names by any path (the CSAF note says only an unauthenticated endpoint for CA rotation), so there is nothing to search for. Fix: cut the clause, or say that Arista publishes no path.
- code: F11
  category: editorial-advisory
  class: revision
  entry: 2026-08-22/cve-2026-19586-tp-link-omada-openvpn-preauth-injection
  url_or_quote: >-
    type: improvement / "which the first version denied"
  summary: >-
    The record replaces a false statement of the first version, so its type is a correction, not an improvement.
- code: F11
  category: editorial-advisory
  entry: 2026-08-12/lazarus-operation-dream-job-cve-2026-68820-afd-fudmodule
  url_or_quote: >-
    The August update belongs on every supported Windows client and server: Microsoft lists fixes from Windows 10 and Server 2012 up to Windows 11 26H1 and Server 2025.
  summary: >-
    The record summary states only the patch scope; the section also changes where to look (the victim's cloud audit logs do not show MISTPEN's OneDrive traffic) and adds Check Point's compromised organisation headquartered in France. One added sentence would cover it.
- code: F11
  category: editorial-advisory
  entry: 2026-09-01/jfrog-artifactory-cve-2026-82329-default-config-admin-bypass
  url_or_quote: >-
    NCSC Switzerland's "Actively Exploited" status and watchTowr's report are one observation, not two: the NCSC post rests on watchTowr's.
  summary: >-
    The record summary omits the section's next sentence, "Wiz Research later observed exploitation on its own", so alone it reads as if exploitation rested on one observation. Add the Wiz sentence.
- code: F11
  category: editorial-advisory
  entry: 2026-07-09/unc1151-ghostwriter-gmail-realtime-2fa-phishing
  url_or_quote: >-
    CERT Polska published its report on 12 June 2026, not on 8 July.
  summary: >-
    The record summary states only the date; the same section also changes where to hunt for the phishing domains. Name that change in the summary.
- code: F11
  category: editorial-advisory
  entry: 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve
  url_or_quote: >-
    The current build for the cPanel & WHM plugin is 1.9.3.1040.
  summary: >-
    The record summary gives the build without why it matters: it fixes two local privilege escalations rated 8.8 and one low flaw that 1.9.3.1039 does not, with no exploitation seen. Say so in the summary.
- code: F11
  category: editorial-advisory
  entry: 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws
  url_or_quote: >-
    R33 is affected by both HTTP/2 flaws, and R33 to R36 have no update.
  summary: >-
    The section also says "F5's CVE record lists R33 for CVE-2026-121810 too" (the HTTP/3 flaw), which the record summary leaves out. Fix: "R33 is affected by both HTTP/2 flaws and by the HTTP/3 flaw, and R33 to R36 have no update."
- code: F14
  category: quantifier-without-source
  class: count
  entry: docs/audits/2026-12-27-quality-audit.md
  url_or_quote: >-
    Eight of their entries carry a CVE of a lead (section 9).
  summary: >-
    (low confidence) My count over the three cve-stream.json files gives 9 new entries (12 with updated ones) carrying a lead's CVE; 8 only if limited to new entries with a lead of the severe rule. Name the scope of the count or correct it.
```

## Retro

The audit report's claims about files and state have no claim rows, so each figure was re-derived by hand; rows that name the command behind each figure would cut that.
The deltas name entry paths that later fires renamed or withdrew; printing the current path beside each delta would save the lookups.
