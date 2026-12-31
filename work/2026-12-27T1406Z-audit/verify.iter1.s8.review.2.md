# review entries/2026-08-02/sp-page-builder-cve-2026-65766-preauth-sqli-mail-relay.md against 2fa6ea32897234577429083bac346b7f1c0f298b for 2026-12-27T1406Z-audit: current state and every change whole; collapsed: sources 1/1, evidence 2/2, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-65876 and CVE-2026-65766 — SP Page Builder for Joomla: two unauthenticated SQL injections and an open mail relay, one of them fixed only in 6.8.0"
    5  headline: "SP Page Builder 6.7.1 left an unauthenticated SQL injection open, reported as exploited; update to 6.9.1"
    6  summary: >
    7    JoomShaper's SP Page Builder 6.7.1 fixes four flaws that mySites.guru disclosed on 2026-07-27, among them
    8    CVE-2026-65766 (CVSS 4.0 9.2), an SQL injection guarded only by a CSRF token Joomla gives every visitor,
    9    and CVE-2026-65879, a shared secret that turns contact forms into an open mail relay. A fifth flaw,
   10    CVE-2026-65876 (9.2), an unauthenticated SQL injection reported to be exploited, is still open in 6.7.1
   11    and fixed only in 6.8.0 of 12 August. The discloser now recommends 6.9.1.
   12  discovered_at: "2026-08-02T13:45:00Z"
   13  updated_at: "2026-12-27T15:12:07Z"
   14  event_date: "2026-07-27"
   15  run_id: 2026-08-02T1309Z-audit
   16  priority: high
   17  immediate_action: null
   18  tags: [vulnerabilities, sqli, pre-auth, info-disclosure, patch-available, phishing]
   19  regions: [global, europe]
   20  sectors: [public-sector, technology, education]
   21  entities: [trend:joomla-extension-file-upload-rce-wave]
   22  techniques: [T1190]
   23  affected_products: ["JoomShaper SP Page Builder"]
   24  cves:
   25    - id: CVE-2026-65766
   26      cvss: "9.2"
   27      epss: null
   28      type: sqli
   29      vector: zero-click
   30      auth: pre-auth
   31      status: [patch-available]
   32      affected: "SP Page Builder 6.7.0 and earlier, per the discloser's own advisory — the Dynamic Content endpoint's tag-sort feature concatenates the request's sort `direction` value raw into the query's ORDER BY clause, a position that cannot be safely parameterised."
   33      fixed: "SP Page Builder 6.7.1, released 2026-07-27 (JoomShaper closed all four reported flaws in that release, per the discloser)."
   34    - id: CVE-2026-65879
   35      cvss: "9.8"
   36      cvss_note: "CISA-ADP CVSS 3.1 — the Joomla CNA assigned this identifier no metrics, so this score is not on the CVSS 4.0 scale its four siblings use and must not be ranked against them."
   37      epss: null
   38      type: logic-flaw
   39      vector: zero-click
   40      auth: pre-auth
   41      status: [patch-available]
   42      affected: "SP Page Builder 6.7.0 and earlier — the `ajax_contact` / `form_builder` contact-form addons sign the configured recipient address with a secret hardcoded identically into every shipped copy of the extension (CWE-798), so the signature is forgeable by anyone holding the extension."
   43      fixed: "SP Page Builder 6.7.1."
   44    - id: CVE-2026-65877
   45      cvss: "8.2"
   46      epss: null
   47      type: sqli
   48      vector: zero-click
   49      auth: post-auth
   50      status: [patch-available]
   51      affected: "SP Page Builder 6.7.0 and earlier — the media manager's search and date filters place request input into the query unescaped; reachable by a low-privilege author account."
   52      fixed: "SP Page Builder 6.7.1."
   53    - id: CVE-2026-65878
   54      cvss: "8.3"
   55      epss: null
   56      type: path-traversal
   57      vector: zero-click
   58      auth: post-auth
   59      status: [patch-available]
   60      affected: "SP Page Builder 6.7.0 and earlier — the media-delete action removes a file at a request-supplied path with no traversal guard; reachable by a low-privilege author account."
   61      fixed: "SP Page Builder 6.7.1."
   62    - id: CVE-2026-65876
   63      cvss: "9.2"
   64      epss: null
   65      type: sqli
   66      vector: zero-click
   67      auth: pre-auth
   68      status: [exploited, patch-available]
   69      affected: "SP Page Builder before 6.8.0, 6.7.1 included — an unauthenticated SQL injection through the `catid` parameter of the `loadMoreArticles` endpoint. "
   70      fixed: "SP Page Builder 6.8.0, released 2026-08-12"
   71  sources:
        … 1 sources record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 72-75
   76  closed_sources: []
   77  evidence:
        … 2 evidence record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 78-81
   82  verification: single-source
   83  sourcing_note: "mySites.guru found four of the five flaws and tested the fifth; it relays the report of exploitation without naming its origin. The Joomla CNA scored four of them with CVSS 4.0, and CVE-2026-65879 carries only a CISA-ADP CVSS 3.1 score."
   84  confidence: medium
   85  references: []
   86  deep_dive: false
   87  deep_dive_category: null
   88  org_triage: null
   89  classification:
   90    reliability: B
   91    credibility: 2
   92  watchlist_hit: false
   93  actions:
   94    - "Update every SP Page Builder instance to 6.9.1; 6.7.1 leaves CVE-2026-65876 open. On any site that ran a version before 6.8.0 while reachable from the internet, treat the Joomla user table as read: reset all account passwords and rotate the site secret."
   95  updates:
   96    - at: "2026-12-27T15:12:07Z"
   97      run_id: 2026-12-27T1406Z-audit
   98      type: update
   99      change:
  100        kind: exploited
  101        line: "SP Page Builder 6.7.1 leaves CVE-2026-65876 open, reported as exploited. Update to 6.9.1; the user table of exposed older sites may have been read."
  102      summary: >
  103        SP Page Builder 6.7.1 did not fix CVE-2026-65876, as its CVE record first said.
  104      fields: [actions, body, cves, headline, sourcing_note, summary, title]
  105  migrated_from: null
  106  ---
  107  
  108  The reason CVE-2026-65766 matters is the shape of the control that was supposed to stop it. Two scores are in circulation and the discloser says which one to use: "The CNA scored the pre-authentication SQL injection 9.2 Critical. We scored it 8.7 High", and "Where the two differ, the CNA’s number is the one that travels with the CVE." ([mySites.guru, 2026-07-27](https://mysites.guru/blog/sp-page-builder-sql-injection-mail-relay-disclosure/)). The Dynamic Content endpoint's tag-sort feature concatenates the request's sort `direction` value directly into the query's `ORDER BY` clause — a position no prepared statement can parameterise — and the only thing in front of that endpoint is a Joomla CSRF token. Joomla issues a valid token to every visitor on page load, anonymous ones included, so an attacker's script fetches a page, lifts the token and replays it; mySites.guru states the flaw is "protected only by a CSRF token, which Joomla hands to every anonymous visitor, so it is effectively pre-auth. An attacker could read the entire database, password hashes included" ([mySites.guru, 2026-07-27](https://mysites.guru/blog/sp-page-builder-sql-injection-mail-relay-disclosure/)). The discloser confirmed it with a time-based blind proof on its own test install. A CSRF token is an anti-forgery control, not an authentication control, and any extension that treats one as an authorisation gate has the same defect class regardless of vendor.
  109  
  110  The second flaw, CVE-2026-65879, is a design decision rather than an oversight. The `ajax_contact` and `form_builder` contact-form addons protect the configured recipient address with a signature, but as the discloser puts it, "The contact-form addons protected the recipient address with a secret that was hardcoded identically into every copy of the extension" — so the secret is public to anyone who downloads the extension, the signature is forgeable, and an attacker sets an arbitrary recipient and a spoofed sender. The outbound mail then leaves the victim's own domain and mail server, which is what makes this a deliverability and reputation problem rather than a nuisance: the spam or phishing carries the site's authenticated sending identity. Two further issues need only a low-privilege `author` account — an unescaped SQL injection in the media manager's search and date filters (CVE-2026-65877, CVSS 4.0 8.2), and a media-delete action that removes a request-supplied path with no traversal guard (CVE-2026-65878, CVSS 4.0 8.3), letting an author delete `configuration.php` or a protective `.htaccess`. A fifth flaw, CVE-2026-65876, scored CVSS 4.0 9.2 by the CNA, needs no account and not even a token: it is an SQL injection through the `catid` parameter of the `loadMoreArticles` endpoint. The discloser first took it as fixed in 6.7.1, then tested it and found it still open there; 6.8.0 of 12 August closes it ([mySites.guru, 2026-07-27](https://mysites.guru/blog/sp-page-builder-sql-injection-mail-relay-disclosure/)).
  111  
  112  Two things put this above the routine extension-update cycle for a public-sector estate running Joomla. First, the mechanics: an anonymous, scriptable request that returns the full user table needs no exploitation signal to force a timeline. Second, the base rate for this specific extension — mySites.guru notes it reported "the June 2026 unauthenticated icon-upload zero-day that was being exploited in the wild and fixed in 6.6.2" in the same product, and describes SP Page Builder as "one of the most widely installed page builders in the ecosystem". A product whose last unauthenticated flaw was exploited before the fix shipped does not get the benefit of the doubt on the next one.
  113  
  114  **Triage:** the SQL injection produces web-server access-log entries that look entirely legitimate — a valid CSRF token, an ordinary Dynamic Content endpoint path, HTTP 200. The discriminators are in the parameter and the pattern rather than the endpoint: sort-direction values that are not `asc` or `desc`, unusually long or syntactically complex query-string values on that endpoint, and above all a long run of near-identical requests from one source with response-time variation rather than response-content variation, which is the signature of a time-based blind extraction. A single request is unremarkable; a few thousand of them against one endpoint from one address, each differing by a character, is the finding. For the mail-relay flaw, the artefact is in the mail logs rather than the web logs: messages leaving the site's mail server whose recipient domain has no relationship to the site's own audience.
  115  
  116  **Defender takeaway:** update to 6.9.1, then decide whether the database was already read. There is no reliable "was I exploited" artefact for a blind SQL injection that reuses a legitimate endpoint with a legitimate token, so the honest posture on a site that was internet-reachable on a version before 6.8.0 is to assume the user table left the building: reset every Joomla account password, rotate the site secret in `configuration.php`, and review administrator-group membership. For the mail relay, check outbound mail volume and bounce rates from the site's sending domain over the exposure period — an open relay shows up as delivery reputation damage before it shows up in the application.
  117  
  118  ## Update — 2026-12-27T15:12:07Z
  119  
  120  SP Page Builder 6.7.1 did not fix CVE-2026-65876, as its CVE record first said. The discloser tested the released package, found the flaw still there and says it is reported to be under active exploitation. An anonymous visitor can read the whole database, password hashes included. JoomShaper fixed it in 6.8.0 on 12 August ([mySites.guru, 2026-07-27](https://mysites.guru/blog/sp-page-builder-sql-injection-mail-relay-disclosure/)).
  121  
  122  A further hole in the opt-in form's mail recipient check is fixed in 6.9.1, so that is the version to run ([mySites.guru, 2026-07-27](https://mysites.guru/blog/sp-page-builder-sql-injection-mail-relay-disclosure/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 2fa6ea32897234577429083bac346b7f1c0f298b: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4,2 +4,2 @@ kind: vulnerability
title: [-"CVE-2026-65766-]{+"CVE-2026-65876+} and [-CVE-2026-65879-]{+CVE-2026-65766+} — SP Page Builder for Joomla: [-a CSRF token Joomla hands to anonymous visitors is the only guard on-]{+two unauthenticated SQL injections and+} an [-ORDER BY injection, plus a shipped-in-source shared secret that opens a-]{+open+} mail [-relay"-]
[-headline: "The Joomla page builder whose icon-upload zero-day was exploited in June ships four more flaws —-]{+relay,+} one [-reads the whole database without-]{+of them fixed only in 6.8.0"+}
{+headline: "SP Page Builder 6.7.1 left+} an [-account"-]{+unauthenticated SQL injection open, reported as exploited; update to 6.9.1"+}
@@ -7,12 +7,5 @@ summary: >
[-mySites.guru disclosed four vulnerabilities in-]  JoomShaper's SP Page Builder [-6.7.0-]{+6.7.1 fixes four flaws that mySites.guru disclosed+} on 2026-07-27, [-all fixed the same day in 6.7.1, with four CVEs assigned by the Joomla CNA and a fifth-]
[-  (CVE-2026-65876, 9.2,-]{+among them+}
{+  CVE-2026-65766 (CVSS 4.0 9.2),+} an[-unauthenticated-] SQL injection [-the discloser did not report or test)-]
[-  covering the same versions — so 6.7.1 fixes five issues, not four. CVE-2026-65766 (Joomla CNA, CVSS 4.0 9.2) places a request value straight into the ORDER BY clause of the-]
[-  Dynamic Content endpoint's query; the-]{+guarded+} only [-control in front of it is-]{+by+} a[-Joomla-] CSRF [-token, which-]{+token+} Joomla [-issues to-]{+gives+} every [-anonymous visitor on page load, so a scripted attacker fetches a token-]{+visitor,+}
  and [-replays it — effectively pre-authentication SQL injection that reads the entire Joomla database,-]
[-  password hashes included. CVE-2026-65879 is a design flaw rather than a slip: the contact-form-]
[-  addons sign the configured recipient address with-]{+CVE-2026-65879,+} a {+shared+} secret [-hardcoded identically-]{+that turns contact forms+} into [-every shipped-]
[-  copy of the extension, so anyone holding the extension can forge a signature and send mail to any-]
[-  recipient with a spoofed sender through the site's own-]{+an open+} mail [-server. The same extension's-]{+relay. A fifth flaw,+}
{+  CVE-2026-65876 (9.2), an+} unauthenticated [-icon-upload zero-day was being exploited-]{+SQL injection reported to be exploited, is still open+} in [-the wild-]{+6.7.1+}
{+  and fixed only+} in [-June 2026.-]{+6.8.0 of 12 August. The discloser now recommends 6.9.1.+}
@@ -19,0 +13 @@ discovered_at: "2026-08-02T13:45:00Z"
{+updated_at: "2026-12-27T15:12:07Z"+}
@@ -74,3 +68,3 @@ cves:
    status: [-[patch-available]-]{+[exploited, patch-available]+}
    affected: "SP Page Builder [-6.7.0 and earlier-]{+before 6.8.0, 6.7.1 included+} — an unauthenticated SQL injection through the `catid` parameter of the `loadMoreArticles` endpoint. [-The discloser states plainly that this one is not among the four it reported and that it did not test it, so the mechanism here is the CNA record's description as the discloser relays it, not the discloser's own analysis."-]{+"+}
    fixed: "SP Page Builder [-6.7.1 — the discloser states 6.7.1 fixes five issues in total, not four."-]{+6.8.0, released 2026-08-12"+}
@@ -89 +83 @@ verification: single-source
sourcing_note: [-"Single-source by design for the mechanisms: mySites.guru is the discovering and reporting party for-]{+"mySites.guru found+} four of the five flaws and [-its own write-up is the authority for what each does. The SCORES, however, are read from each identifier's own CVE record (`cveawg.mitre.org/api/cve/<id>`), not from-]{+tested+} the [-discloser's table, because-]{+fifth; it relays+} the [-two disagree about provenance.-]{+report of exploitation without naming its origin.+} The Joomla CNA scored [-CVE-2026-65766, -65877, -65878 and -65876-]{+four of them+} with CVSS [-4.0 (9.2 / 8.2 / 8.3 / 9.2).-]{+4.0, and+} CVE-2026-65879 carries [-NO CNA metrics at all: its 9.8 is-]{+only+} a CISA-ADP CVSS 3.1 [-score, so it is on a different scale from its four siblings and is not comparable with them — the discloser's table labels all four its 'CNA score' column, which is where that error entered. The discloser's own lower CVSS 4.0 self-assessments (8.7 / 6.9 / 7.1 / 7.2) are named in the body; it states that where its numbers and the CNA's differ, the CNA's is the one that travels with the CVE. CVE-2026-65876 is not one of the four mySites.guru reported and it says it did not test it. Credibility 2: one assessing party for the mechanisms, uncorroborated by an independent second."-]{+score."+}
@@ -91 +84,0 @@ confidence: medium
[-update_of: null-]
@@ -101 +94,11 @@ actions:
  - [-"Query your Joomla estate for-]{+"Update every+} SP Page Builder[-and update every-] instance [-below 6.7.1; on-]{+to 6.9.1; 6.7.1 leaves CVE-2026-65876 open. On+} any site that ran [-6.7.0 or earlier-]{+a version before 6.8.0+} while [-internet-reachable,-]{+reachable from the internet,+} treat the Joomla user table as [-read — force a password-]{+read:+} reset[-for-] all [-accounts-]{+account passwords+} and rotate the site [-secret, because-]{+secret."+}
{+updates:+}
{+  - at: "2026-12-27T15:12:07Z"+}
{+    run_id: 2026-12-27T1406Z-audit+}
{+    type: update+}
{+    change:+}
{+      kind: exploited+}
{+      line: "SP Page Builder 6.7.1 leaves CVE-2026-65876 open, reported as exploited. Update to 6.9.1;+} the [-SQL injection needs no account and returns password hashes."-]{+user table of exposed older sites may have been read."+}
{+    summary: >+}
{+      SP Page Builder 6.7.1 did not fix CVE-2026-65876, as its CVE record first said.+}
{+    fields: [actions, body, cves, headline, sourcing_note, summary, title]+}
@@ -105,3 +108 @@ migrated_from: null
[-This is a recovery published by the 2026-08-02 weekly quality audit: the disclosure landed inside the audit window and no entry covered it.-]The reason CVE-2026-65766 matters is the shape of the control … number is the one that travels with the CVE." ([mySites.guru, [-2026-07-27](https://mysites.guru/blog/sp-page-builder-sql-injection-mail-relay-disclosure/)) — so this entry carries the CNA figures.-]{+2026-07-27](https://mysites.guru/blog/sp-page-builder-sql-injection-mail-relay-disclosure/)).+} The Dynamic Content endpoint's tag-sort feature concatenates the request's sort …
@@ -109 +110 @@ The reason CVE-2026-65766 matters is the shape of the control that was supposed
… an author delete `configuration.php` or a protective `.htaccess`. A fifth [-identifier against the same versions,-]{+flaw,+} CVE-2026-65876, [-is-]{+scored CVSS 4.0 9.2 by the CNA, needs no account and not even+} a [-second unauthenticated-]{+token: it is an+} SQL injection[-—-] through the `catid` parameter of the `loadMoreArticles` [-endpoint, scored CVSS 4.0 9.2 by the CNA — which the-]{+endpoint. The+} discloser [-explicitly did not report-]{+first took it as fixed in 6.7.1, then tested it+} and [-did not test, but which 6.7.1 also fixes: "If you are working out what 6.7.1 actually fixed, the answer is five issues, not four."-]{+found it still open there; 6.8.0 of 12 August closes it ([mySites.guru, 2026-07-27](https://mysites.guru/blog/sp-page-builder-sql-injection-mail-relay-disclosure/)).+}
@@ -113,2 +113,0 @@ Two things put this above the routine extension-update cycle for a public-sector
[-**Defender takeaway:** patch to 6.7.1, then decide whether the database was already read. There is no reliable "was I exploited" artefact for a blind SQL injection that reuses a legitimate endpoint with a legitimate token, so the honest posture on a site that was internet-reachable on 6.7.0 is to assume the user table left the building: reset every Joomla account password, rotate the site secret in `configuration.php`, and review administrator-group membership. For the mail relay, check outbound mail volume and bounce rates from the site's sending domain over the exposure period — an open relay shows up as delivery reputation damage before it shows up in the application.-]

@@ -115,0 +115,8 @@ Two things put this above the routine extension-update cycle for a public-sector

{+**Defender takeaway:** update to 6.9.1, then decide whether the database was already … (111 words, whole in the current state above) … up as delivery reputation damage before it shows up in the application.+}

{+## Update — 2026-12-27T15:12:07Z+}

{+SP Page Builder 6.7.1 did not fix CVE-2026-65876, as its CVE record … (56 words, whole in the current state above) … hashes included. JoomShaper fixed it in 6.8.0 on 12 August ([mySites.guru, 2026-07-27](https://mysites.guru/blog/sp-page-builder-sql-injection-mail-relay-disclosure/)).+}

{+A further hole in the opt-in form's mail recipient check is fixed in 6.9.1, so that is the version to run ([mySites.guru, 2026-07-27](https://mysites.guru/blog/sp-page-builder-sql-injection-mail-relay-disclosure/)).+}
