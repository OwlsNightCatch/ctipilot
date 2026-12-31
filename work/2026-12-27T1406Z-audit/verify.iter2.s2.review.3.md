# review entries/2026-08-02/sp-page-builder-cve-2026-65766-preauth-sqli-mail-relay.md against 2fa6ea32897234577429083bac346b7f1c0f298b for 2026-12-27T1406Z-audit: current state and every change whole; collapsed: sources 1/3, evidence 2/2, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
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
   71    - id: CVE-2026-67285
   72      cvss: "9.2"
   73      cvss_version: "4.0"
   74      type: rce
   75      vector: zero-click
   76      auth: pre-auth
   77      status: [patch-available]
   78      affected: "SP Page Builder before 6.8.0, 6.7.1 included: an unauthenticated PHP file inclusion, remote code execution where an attacker-influenced PHP file is readable"
   79      fixed: "SP Page Builder 6.8.0, released 2026-08-12"
   80    - id: CVE-2026-67286
   81      cvss: null
   82      type: path-traversal
   83      vector: zero-click
   84      auth: pre-auth
   85      status: [patch-available]
   86      affected: "SP Page Builder before 6.8.0, 6.7.1 included: an anonymous request creates a directory and writes a file outside the cache folder"
   87      fixed: "SP Page Builder 6.8.0, released 2026-08-12"
   88    - id: CVE-2026-78375
   89      cvss: "8.6"
   90      cvss_version: "4.0"
   91      type: sqli
   92      vector: zero-click
   93      auth: post-auth
   94      status: [patch-available]
   95      affected: "SP Page Builder 5.2.1 to 6.9.0, for an account with Author rights"
   96      fixed: "SP Page Builder 6.9.1"
   97  sources:
        … 1 sources record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 98-101
  102    - url: "https://mysites.guru/blog/sp-page-builder-pre-auth-rce-file-inclusion-disclosure/"
  103      publisher: "mySites.guru"
  104      date: "2026-08-12"
  105      role: primary
  106    - url: "https://mysites.guru/blog/sp-page-builder-sql-injection-captcha-bypass-disclosure/"
  107      publisher: "mySites.guru"
  108      date: "2026-09-14"
  109      role: primary
  110  closed_sources: []
  111  evidence:
        … 2 evidence record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 112-115
  116  verification: single-source
  117  sourcing_note: "mySites.guru found every flaw here except CVE-2026-65876, which it tested; it relays the report of exploitation without naming its origin. CVE-2026-65879 carries only a CISA-ADP CVSS 3.1 score."
  118  confidence: medium
  119  references: []
  120  deep_dive: false
  121  deep_dive_category: null
  122  org_triage: null
  123  classification:
  124    reliability: B
  125    credibility: 2
  126  watchlist_hit: false
  127  actions:
  128    - "Update every SP Page Builder instance to 6.9.1; 6.7.1 leaves CVE-2026-65876 and CVE-2026-67285 open. On any site that ran a version before 6.8.0 while reachable from the internet, treat the Joomla user table as read: reset all account passwords, rotate the site secret, and check for unexpected files and administrator users."
  129  updates:
  130    - at: "2026-12-27T15:12:07Z"
  131      run_id: 2026-12-27T1406Z-audit
  132      type: update
  133      change:
  134        kind: exploited
  135        line: "SP Page Builder 6.7.1 leaves CVE-2026-65876 open, reported as exploited. Update to 6.9.1; the user table of exposed older sites may have been read."
  136      summary: >
  137        SP Page Builder 6.7.1 leaves CVE-2026-65876 open, an SQL injection reported to be exploited, and
  138        CVE-2026-67285, a file inclusion that can lead to remote code execution. 6.8.0 fixes both, and 6.9.1
  139        closes further flaws.
  140      fields: [actions, body, cves, headline, sources, sourcing_note, summary, title]
  141  migrated_from: null
  142  ---
  143  
  144  The reason CVE-2026-65766 matters is the shape of the control that was supposed to stop it. Two scores are in circulation and the discloser says which one to use: "The CNA scored the pre-authentication SQL injection 9.2 Critical. We scored it 8.7 High", and "Where the two differ, the CNA’s number is the one that travels with the CVE." ([mySites.guru, 2026-07-27](https://mysites.guru/blog/sp-page-builder-sql-injection-mail-relay-disclosure/)). The Dynamic Content endpoint's tag-sort feature concatenates the request's sort `direction` value directly into the query's `ORDER BY` clause — a position no prepared statement can parameterise — and the only thing in front of that endpoint is a Joomla CSRF token. Joomla issues a valid token to every visitor on page load, anonymous ones included, so an attacker's script fetches a page, lifts the token and replays it; mySites.guru states the flaw is "protected only by a CSRF token, which Joomla hands to every anonymous visitor, so it is effectively pre-auth. An attacker could read the entire database, password hashes included" ([mySites.guru, 2026-07-27](https://mysites.guru/blog/sp-page-builder-sql-injection-mail-relay-disclosure/)). The discloser confirmed it with a time-based blind proof on its own test install. A CSRF token is an anti-forgery control, not an authentication control, and any extension that treats one as an authorisation gate has the same defect class regardless of vendor.
  145  
  146  The second flaw, CVE-2026-65879, is a design decision rather than an oversight. The `ajax_contact` and `form_builder` contact-form addons protect the configured recipient address with a signature, but as the discloser puts it, "The contact-form addons protected the recipient address with a secret that was hardcoded identically into every copy of the extension" — so the secret is public to anyone who downloads the extension, the signature is forgeable, and an attacker sets an arbitrary recipient and a spoofed sender. The outbound mail then leaves the victim's own domain and mail server, which is what makes this a deliverability and reputation problem rather than a nuisance: the spam or phishing carries the site's authenticated sending identity. Two further issues need only a low-privilege `author` account — an unescaped SQL injection in the media manager's search and date filters (CVE-2026-65877, CVSS 4.0 8.2), and a media-delete action that removes a request-supplied path with no traversal guard (CVE-2026-65878, CVSS 4.0 8.3), letting an author delete `configuration.php` or a protective `.htaccess`. A fifth flaw, CVE-2026-65876, scored CVSS 4.0 9.2 by the CNA, needs no account and not even a token: it is an SQL injection through the `catid` parameter of the `loadMoreArticles` endpoint. The discloser first took it as fixed in 6.7.1, then tested it and found it still open there; 6.8.0 of 12 August closes it ([mySites.guru, 2026-07-27](https://mysites.guru/blog/sp-page-builder-sql-injection-mail-relay-disclosure/)).
  147  
  148  Two things put this above the routine extension-update cycle for a public-sector estate running Joomla. First, the mechanics: an anonymous, scriptable request that returns the full user table needs no exploitation signal to force a timeline. Second, the base rate for this specific extension — mySites.guru notes it reported "the June 2026 unauthenticated icon-upload zero-day that was being exploited in the wild and fixed in 6.6.2" in the same product, and describes SP Page Builder as "one of the most widely installed page builders in the ecosystem". A product whose last unauthenticated flaw was exploited before the fix shipped does not get the benefit of the doubt on the next one.
  149  
  150  **Triage:** the SQL injection leaves access-log entries that look legitimate — a valid CSRF token, an ordinary Dynamic Content endpoint path, HTTP 200. The discriminators are the parameter and the pattern: sort-direction values that are not `asc` or `desc`, long or syntactically complex query-string values on that endpoint, and above all a long run of near-identical requests from one source whose response time varies rather than the content, the signature of a time-based blind extraction. A single request is unremarkable; thousands against one endpoint from one address are the finding. For CVE-2026-65876 it is a request to `loadMoreArticles` whose `catid` is not a list of numbers ([mySites.guru, 2026-07-27](https://mysites.guru/blog/sp-page-builder-sql-injection-mail-relay-disclosure/)). For the mail-relay flaw, the artefact is in the mail logs rather than the web logs: messages leaving the site's mail server whose recipient domain has no relationship to the site's own audience.
  151  
  152  **Defender takeaway:** update to 6.9.1, then decide whether the database was already read. There is no reliable "was I exploited" artefact for a blind SQL injection that reuses a legitimate endpoint with a legitimate token, so the honest posture on a site that was internet-reachable on a version before 6.8.0 is to assume the user table left the building: reset every Joomla account password, rotate the site secret in `configuration.php`, and review administrator-group membership. For the mail relay, check outbound mail volume and bounce rates from the site's sending domain over the exposure period — an open relay shows up as delivery reputation damage before it shows up in the application.
  153  
  154  ## Update — 2026-12-27T15:12:07Z
  155  
  156  SP Page Builder 6.7.1 did not fix CVE-2026-65876, although its CVE record first said it did. The discloser tested the released package, found the flaw still there and says it is reported to be under active exploitation. An anonymous visitor can read the whole database, password hashes included ([mySites.guru, 2026-07-27](https://mysites.guru/blog/sp-page-builder-sql-injection-mail-relay-disclosure/)).
  157  
  158  6.7.1 also leaves CVE-2026-67285 open, an unauthenticated PHP file inclusion that can lead to remote code execution. 6.8.0 of 12 August fixes both ([mySites.guru, 2026-08-12](https://mysites.guru/blog/sp-page-builder-pre-auth-rce-file-inclusion-disclosure/)). Run 6.9.1, which closes a CAPTCHA bypass and a further SQL injection. Joomla 3 sites cannot install it ([mySites.guru, 2026-09-14](https://mysites.guru/blog/sp-page-builder-sql-injection-captcha-bypass-disclosure/)).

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
@@ -73,0 +68,17 @@ cves:
    {+status: [exploited, patch-available]+}
{+    affected: "SP Page Builder before 6.8.0, 6.7.1 included — an unauthenticated SQL injection through the `catid` parameter of the `loadMoreArticles` endpoint. "+}
{+    fixed: "SP Page Builder 6.8.0, released 2026-08-12"+}
{+  - id: CVE-2026-67285+}
{+    cvss: "9.2"+}
{+    cvss_version: "4.0"+}
{+    type: rce+}
{+    vector: zero-click+}
{+    auth: pre-auth+}
{+    status: [patch-available]+}
{+    affected: "SP Page Builder before 6.8.0, 6.7.1 included: an unauthenticated PHP file inclusion, remote code execution where an attacker-influenced PHP file is readable"+}
{+    fixed: "SP Page Builder 6.8.0, released 2026-08-12"+}
{+  - id: CVE-2026-67286+}
{+    cvss: null+}
{+    type: path-traversal+}
{+    vector: zero-click+}
{+    auth: pre-auth+}
@@ -75,2 +86,11 @@ cves:
    affected: "SP Page Builder [-6.7.0 and earlier —-]{+before 6.8.0, 6.7.1 included:+} an [-unauthenticated SQL injection through the `catid` parameter of the `loadMoreArticles` endpoint. The discloser states plainly that this one is not among the four it reported-]{+anonymous request creates a directory+} and [-that it did not test it, so-]{+writes a file outside+} the [-mechanism here is the CNA record's description as the discloser relays it, not the discloser's own analysis."-]{+cache folder"+}
    fixed: "SP Page Builder [-6.7.1 — the discloser states 6.7.1 fixes five issues in total, not four."-]{+6.8.0, released 2026-08-12"+}
{+  - id: CVE-2026-78375+}
{+    cvss: "8.6"+}
{+    cvss_version: "4.0"+}
{+    type: sqli+}
{+    vector: zero-click+}
{+    auth: post-auth+}
{+    status: [patch-available]+}
{+    affected: "SP Page Builder 5.2.1 to 6.9.0, for an account with Author rights"+}
{+    fixed: "SP Page Builder 6.9.1"+}
@@ -81,0 +102,8 @@ sources:
  {+- url: "https://mysites.guru/blog/sp-page-builder-pre-auth-rce-file-inclusion-disclosure/"+}
{+    publisher: "mySites.guru"+}
{+    date: "2026-08-12"+}
{+    role: primary+}
{+  - url: "https://mysites.guru/blog/sp-page-builder-sql-injection-captcha-bypass-disclosure/"+}
{+    publisher: "mySites.guru"+}
{+    date: "2026-09-14"+}
{+    role: primary+}
@@ -89 +117 @@ verification: single-source
sourcing_note: [-"Single-source by design for the mechanisms: mySites.guru is-]{+"mySites.guru found every flaw here except CVE-2026-65876, which it tested; it relays+} the [-discovering and reporting party for four-]{+report+} of [-the five flaws and-]{+exploitation without naming+} its [-own write-up is the authority for what each does. The SCORES, however, are read from each identifier's own CVE record (`cveawg.mitre.org/api/cve/<id>`), not from the discloser's table, because the two disagree about provenance. The Joomla CNA scored CVE-2026-65766, -65877, -65878 and -65876 with CVSS 4.0 (9.2 / 8.2 / 8.3 / 9.2).-]{+origin.+} CVE-2026-65879 carries [-NO CNA metrics at all: its 9.8 is-]{+only+} a CISA-ADP CVSS 3.1 [-score, so it is on a different scale from its four siblings and is not comparable with them — the discloser's table labels all four its 'CNA score' column, which is where that error entered. The discloser's own lower CVSS 4.0 self-assessments (8.7 / 6.9 / 7.1 / 7.2) are named in the body; it states that where its numbers and the CNA's differ, the CNA's is the one that travels with the CVE. CVE-2026-65876 is not one of the four mySites.guru reported and it says it did not test it. Credibility 2: one assessing party for the mechanisms, uncorroborated by an independent second."-]{+score."+}
@@ -91 +118,0 @@ confidence: medium
[-update_of: null-]
@@ -101 +128,13 @@ actions:
  - [-"Query your Joomla estate for-]{+"Update every+} SP Page Builder[-and update every-] instance [-below 6.7.1; on-]{+to 6.9.1; 6.7.1 leaves CVE-2026-65876 and CVE-2026-67285 open. On+} any site that ran [-6.7.0 or earlier-]{+a version before 6.8.0+} while [-internet-reachable,-]{+reachable from the internet,+} treat the Joomla user table as [-read — force a password-]{+read:+} reset[-for-] all [-accounts and-]{+account passwords,+} rotate the site secret, [-because-]{+and check for unexpected files and administrator users."+}
{+updates:+}
{+  - at: "2026-12-27T15:12:07Z"+}
{+    run_id: 2026-12-27T1406Z-audit+}
{+    type: update+}
{+    change:+}
{+      kind: exploited+}
{+      line: "SP Page Builder 6.7.1 leaves CVE-2026-65876 open, reported as exploited. Update to 6.9.1;+} the {+user table of exposed older sites may have been read."+}
{+    summary: >+}
{+      SP Page Builder 6.7.1 leaves CVE-2026-65876 open, an+} SQL injection [-needs no account-]{+reported to be exploited, and+}
{+      CVE-2026-67285, a file inclusion that can lead to remote code execution. 6.8.0 fixes both,+} and [-returns password hashes."-]{+6.9.1+}
{+      closes further flaws.+}
{+    fields: [actions, body, cves, headline, sources, sourcing_note, summary, title]+}
@@ -105 +144 @@ migrated_from: null
[-This-]{+The reason CVE-2026-65766 matters+} is[-a recovery published by-] the [-2026-08-02 weekly quality audit:-]{+shape of the control that was supposed to stop it. Two scores are in circulation and+} the [-disclosure landed inside-]{+discloser says which one to use: "The CNA scored+} the [-audit window-]{+pre-authentication SQL injection 9.2 Critical. We scored it 8.7 High",+} and {+"Where the two differ, the CNA’s number is the one that travels with the CVE." ([mySites.guru, 2026-07-27](https://mysites.guru/blog/sp-page-builder-sql-injection-mail-relay-disclosure/)). The Dynamic Content endpoint's tag-sort feature concatenates the request's sort `direction` value directly into the query's `ORDER BY` clause — a position+} no [-entry covered it.-]{+prepared statement can parameterise — and the only thing in front of … (124 words, whole in the current state above) … as an authorisation gate has the same defect class regardless of vendor.+}
@@ -107,3 +146 @@ This is a recovery published by the 2026-08-02 weekly quality audit: the disclos
The[-reason CVE-2026-65766 matters is the shape of the control that was supposed to stop it. Two scores are in circulation and the discloser says which one to use: "The CNA scored the pre-authentication SQL injection 9.2 Critical. We scored it 8.7 High", and "Where the two differ, the CNA’s number is the one that travels with the CVE." ([mySites.guru, 2026-07-27](https://mysites.guru/blog/sp-page-builder-sql-injection-mail-relay-disclosure/)) — so this entry carries the CNA figures. The Dynamic Content endpoint's tag-sort feature concatenates the request's sort `direction` value directly into the query's `ORDER BY` clause — a position no prepared statement can parameterise — and the only thing in front of that endpoint is a Joomla CSRF token. Joomla issues a valid token to every visitor on page load, anonymous ones included, so an attacker's script fetches a page, lifts the token and replays it; mySites.guru states the flaw is "protected only by a CSRF token, which Joomla hands to every anonymous visitor, so it is effectively pre-auth. An attacker could read the entire database, password hashes included" ([mySites.guru, 2026-07-27](https://mysites.guru/blog/sp-page-builder-sql-injection-mail-relay-disclosure/)). The discloser confirmed it with a time-based blind proof on its own test install. A CSRF token is an anti-forgery control, not an authentication control, and any extension that treats one as an authorisation gate has the same defect class regardless of vendor.-]

[-The-] second flaw, CVE-2026-65879, is a design decision rather than an … an author delete `configuration.php` or a protective `.htaccess`. A fifth [-identifier against the same versions,-]{+flaw,+} CVE-2026-65876, [-is-]{+scored CVSS 4.0 9.2 by the CNA, needs no account and not even+} a [-second unauthenticated-]{+token: it is an+} SQL injection[-—-] through the `catid` parameter of the `loadMoreArticles` [-endpoint, scored CVSS 4.0 9.2 by the CNA — which the-]{+endpoint. The+} discloser [-explicitly did not report-]{+first took it as fixed in 6.7.1, then tested it+} and [-did not test, but which 6.7.1 also fixes: "If you are working out what 6.7.1 actually fixed, the answer is five issues, not four."-]{+found it still open there; 6.8.0 of 12 August closes it ([mySites.guru, 2026-07-27](https://mysites.guru/blog/sp-page-builder-sql-injection-mail-relay-disclosure/)).+}
@@ -113 +150,7 @@ Two things put this above the routine extension-update cycle for a public-sector
{+**Triage:** the SQL injection leaves access-log entries that look legitimate — a … (141 words, whole in the current state above) … server whose recipient domain has no relationship to the site's own audience.+}

**Defender takeaway:** [-patch-]{+update+} to [-6.7.1,-]{+6.9.1,+} then decide whether the database was already read. There is … the honest posture on a site that was internet-reachable on [-6.7.0-]{+a version before 6.8.0+} is to assume the user table left the building: reset …

{+## Update — 2026-12-27T15:12:07Z+}

{+SP Page Builder 6.7.1 did not fix CVE-2026-65876, although its CVE record … (50 words, whole in the current state above) … anonymous visitor can read the whole database, password hashes included ([mySites.guru, 2026-07-27](https://mysites.guru/blog/sp-page-builder-sql-injection-mail-relay-disclosure/)).+}
@@ -115 +158 @@ Two things put this above the routine extension-update cycle for a public-sector
[-**Triage:** the SQL injection produces web-server access-log entries that look entirely legitimate — a valid CSRF token,-]{+6.7.1 also leaves CVE-2026-67285 open,+} an [-ordinary Dynamic Content endpoint path, HTTP 200. The discriminators are in the parameter and the pattern rather than the endpoint: sort-direction values-]{+unauthenticated PHP file inclusion+} that [-are not `asc` or `desc`, unusually long or syntactically complex query-string values on that endpoint, and above all a long run-]{+can lead to remote code execution. 6.8.0+} of [-near-identical requests from one source with response-time variation rather than response-content variation,-]{+12 August fixes both ([mySites.guru, 2026-08-12](https://mysites.guru/blog/sp-page-builder-pre-auth-rce-file-inclusion-disclosure/)). Run 6.9.1,+} which [-is the signature of-]{+closes+} a [-time-based blind extraction. A single request is unremarkable; a few thousand of them against one endpoint from one address, each differing by-]{+CAPTCHA bypass and+} a [-character, is the finding. For the mail-relay flaw, the artefact is in the mail logs rather than the web logs: messages leaving the site's mail server whose recipient domain has no relationship to the site's own audience.-]{+further SQL injection. Joomla 3 sites cannot install it ([mySites.guru, 2026-09-14](https://mysites.guru/blog/sp-page-builder-sql-injection-captcha-bypass-disclosure/)).+}
