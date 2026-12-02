**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-02T19:03:37Z · ended_at=2026-12-02T19:14:11Z · duration_seconds=634

## Verification report: 2026-12-02T1823Z-intel (iter1, role first)

All 72 claims in scope have a verdict row in `verification.iter1.claims.yaml` (67 ok, 4 F3 and 1 F14, all five low confidence; the F8, F9, F10, F6 findings are editorial and sit on rows marked ok because the cited page carries the clause). The Mitel update record, section, sources, evidence, summary and actions were walked against `git diff`: the changelog contract (check 10) holds (`updated_at` equals the record `at`, section `## Update — 2026-12-02T19:01:35Z` matches, summary matches section, no silent edit, translation of the CERT-FR quote is faithful, CERT-FR JSON record carries revision_date 2026-12-02 'Version initiale').

### F3 — Citation does not support the claim
#1 (low confidence) 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection, `sourcing_note`: "its 2026-11-24 date is the page's HTTP Last-Modified header". Read 2026-12-02 the APEX page answers `last-modified: Tue, 01 Dec 2026 21:17:29 GMT`. The page body still prints only "Published November 2026" and carries every cited claim, so this may be a deploy artefact; restate as what the header read on a stated day or drop the sentence.
#2 (low confidence) same entry, `summary`: "says restricting external access to the AWV component reduces the risk". Mitel: "the risk may be mitigated by restricting external access to the AWV component". Hedge dropped (pre-existing text).
#3 (low confidence) 2026-12-02/vbulletin2shell-cve-2026-137330-unauthenticated-one-request, `sourcing_note`: "2026-12-02 is the date of VulnCheck's advisory and of the ENISA EUVD record ..., which is when the disclosure became public". VulnCheck prints 2026-12-02 and EUVD gives `datePublished` "Dec 2, 2026, 4:29:40 PM", but the write-up answers `last-modified: Tue, 01 Dec 2026 15:02:57 GMT` and prints no date. The citation labels "[Duarte Santos, 2026-12-02]" and "when the disclosure became public" are inferred. Soften.
#4 (low confidence) 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws, `summary`: "four stored XSS flaws rated CVSS 9.3 that run when a recipient opens a crafted message". Rapid7: payloads "execute when the recipient selects a message or uses its calendar or sharing controls", with "click Accept Share" (CVE-2026-93641, -93642) and "Open the invitation and select Propose New Time" (CVE-2026-93648). Bounds dropped; the body is right.

### F6 — Strengthen primary source
#5 (low confidence) vbulletin2shell entry: `sources[0]` (role primary) is VulnCheck's short advisory, while 11 of the body's 12 citations and the sourcing note's "only source for the mechanism" rest on the Duarte Santos write-up. Make the write-up the primary. The vendor patch note (forum.vbulletin.com .../4513670-security-patch-released-...) returned HTTP 403 on direct, trafilatura and jina reads, so it stays unreadable.

### F8 — Needs more research
#6 zimbra entry, `cves[].affected` ("ZCS 10.1.16 tested; full ranges in Rapid7's tracker") and Exposure. The tracker the post names (https://github.com/jburgess-r7/zimbra-vulnerability-tracker) lists the ranges: CVE-2026-93627/-93628/-93629 "10.1.16 and 10.1.21–10.1.22", CVE-2026-93648 and CVE-2026-137843 "10.1.0–10.1.22", CVE-2026-50054 "ZCS 10.1.16 through 10.1.19", CVE-2026-93641/-93642/-93647 "Before 10.1.21", the five "No confirmed fix". Cite it and fill the fields; as written a 10.1.17–10.1.20 or 10.1.0 admin cannot tell if they are exposed.
#7 (low confidence) vbulletin2shell entry, **Detection:** "web access logs for unauthenticated POST requests ... with an [ATTACH=CONFIG] tag and a serialized object in the body, and JSON responses that carry an Undefined constant error". The payload is in the POST body and the base64 output in the response; ordinary access logs hold neither. Name WAF or reverse-proxy body logging for those markers. Related: the takeaway "Where logs show requests to the route before patching, treat the database credentials ... as exposed" makes any request to an ordinary render route a compromise trigger, against the Detection line's own discriminator.
#8 (low confidence) zimbra entry, summary and delegation sentence: Rapid7 says "The grant request must run with authority over the victim's account, and the attacker needs an existing local account to receive it. The XSS findings provide the victim's authenticated session"; tracker: it "does not independently obtain the victim session". No prerequisite is stated in the entry text.

### F9 — Surface contradiction
#9 zimbra entry, `cves[CVE-2026-50054].cvss` "8.1" and sourcing note "every CVSS value in the entry is Rapid7's table, not a CNA score". Rapid7's per-CVE tracker page (.../vulnerabilities/CVE-2026-50054.md) lists `cvss_v3_1` 8.1 and `cna_cvss_v3_1` 7.1 (CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:L/A:N) for the CVE Rapid7 assigns as CNA. The blog table says 8.1. State both and which one is used.

### F10 — Missed angles
#10 `ZCS 10.1.22 ... lists a single security-fix row, for the bundled NGINX proxy`: the Zimbra release page reads "Fixed multiple NGINX2Root vulnerabilities in the bundled NGINX proxy component" with CVE-2026-123007, -123633, -113425, -118899, -97629. The store's high entry 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws carries four of those ids and names no Zimbra product; it needs a changelog record for Zimbra's fix release, and the Zimbra entry should say that upgrading also closes the unauthenticated nginx memory-corruption flaws. Query: `Zimbra 10.1.22 NGINX2Root CVE-2026-123007 bundled proxy`.

### F14 — Quantifier without source
#11 (low confidence) zimbra entry, Exposure "self-hosted ZCS 10.x". The post tested 10.1.16, 10.1.20, 10.1.21 and the tracker ranges are all 10.1.x; no page says other 10.x lines are affected. Say "10.1.x".

### Checked and clean
Every cited URL in scope resolved and is a specific article, advisory, alert or record. vBulletin: scores, affected builds, fixed builds, WAF rule, Cloud statement and one-request PoC all match the write-up and VulnCheck; EUVD record agrees (CVSS 4.0 9.3, assigner VulnCheck); no KEV listing for CVE-2026-137330 (catalogue 2026.11.30). Zimbra: all nine CVE ids, scores, fixed releases and the 10.1.22 contents match the Rapid7 table and Zimbra's release page; the post's own timeline gives "December 2, 2026: This disclosure blog" (JSON-LD says 2026-11-30, entry discloses it); no exploitation language anywhere in the post. Mitel: all five CVE ids and scores, affected range, patch route, BSI revision 2 (2026-11-25, kritisch, "Aktive ausnutzung gemeldet"), NCSC-NL 1.0.1 (2026-12-01, High/High, observed exploitation of CVE-2026-133323, signals on updated systems), KEV (all five, 2026-11-25), CERT-FR alert content (five CVEs, "plusieurs compromissions", KB000129195 via the authorised partner, indicator categories) verified. Run record: KEV catalogue version 2026.11.30 with no additions in the window, the vBulletin vendor note 403, entries and counts hold. No em dash, IOC, workflow language or action-discipline defect found in the three entries; priorities (`notable`, `notable`, `high`) are calibrated.

### Verdict
NEEDS_FIXES (truth: 0, editorial: 3, advisory: 8)

Coverage: one missed angle (F10 #10, Zimbra 10.1.22 NGINX2Root backport not recorded on the nginx2root entry); no other gap found (a search for further Mitel MISA-2026-0012 coverage surfaced nothing newer than the CERT-FR alert).

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection
  claim_id: 0d5cd335e2
  url_or_quote: "its 2026-11-24 date is the page's HTTP Last-Modified header"
  summary: "(low confidence) Read 2026-12-02: the APEX page (https://accenture.github.io/cyber-intelligence/micollab-exploitation/) answers with last-modified: Tue, 01 Dec 2026 21:17:29 GMT, so the sourcing note's statement about the header no longer holds; the page body still prints only 'Published November 2026' and the cached text carries every cited claim. GitHub Pages sets the header at deploy time, so this may be an artefact; re-read the header and either restate the note as 'the header read on <date> gave <date>' or drop the sentence."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection
  claim_id: b30c84412c
  url_or_quote: "says restricting external access to the AWV component reduces the risk"
  summary: "(low confidence) Mitel's page says 'the risk may be mitigated by restricting external access to the AWV component'; the summary drops the hedge ('reduces the risk'). Text predates this run; use Mitel's 'may be mitigated' wording."
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-12-02/vbulletin2shell-cve-2026-137330-unauthenticated-one-request
  claim_id: 480400d64d
  url_or_quote: "2026-12-02 is the date of VulnCheck's advisory and of the ENISA EUVD record for the CVE, which is when the disclosure became public"
  summary: "(low confidence) VulnCheck's page prints 2026-12-02 and the EUVD record reads datePublished 'Dec 2, 2026, 4:29:40 PM', but the write-up page (https://duartecsantos.github.io/posts/vbulletin2shell/) answers with last-modified: Tue, 01 Dec 2026 15:02:57 GMT and prints no date, so 'when the disclosure became public' and the '[Duarte Santos, 2026-12-02]' citation labels are inferred, not read. Soften to 'the CVE records and VulnCheck date it 2026-12-02; the write-up itself prints no date' and drop the claim about when it became public."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws
  claim_id: f9decfadfc
  url_or_quote: "four stored XSS flaws rated CVSS 9.3 that run when a recipient opens a crafted message"
  summary: "(low confidence) Rapid7 says the XSS payloads 'execute when the recipient selects a message or uses its calendar or sharing controls'; its table needs 'click Accept Share' for CVE-2026-93641 and CVE-2026-93642 and 'Open the invitation and select Propose New Time' for CVE-2026-93648. 'Opens a crafted message' drops those bounds (the body states them correctly); align the summary with the body."
- code: F6
  category: strengthen-primary-source
  entry: 2026-12-02/vbulletin2shell-cve-2026-137330-unauthenticated-one-request
  url_or_quote: "sources[0] role primary: https://www.vulncheck.com/advisories/vbulletin-before-6.2.2-patch-level-1-..."
  summary: "(low confidence) The primary is VulnCheck's advisory, a three-sentence record the sourcing note itself says restates the discoverer, while 11 of the body's 12 cited clauses and the note's 'only source for the mechanism' rest on the Duarte Santos research write-up. The write-up is the research post and should be the first (primary) source, VulnCheck corroborating; the vendor patch note (forum.vbulletin.com, HTTP 403 on direct, trafilatura and jina reads this iteration) is the true vendor primary and stays unreadable."
- code: F8
  category: needs-more-research
  class: version
  entry: 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws
  url_or_quote: "affected: \"ZCS 10.1.16 tested; full ranges in Rapid7's tracker\""
  summary: "Rapid7's tracker (https://github.com/jburgess-r7/zimbra-vulnerability-tracker, the page the post names for 'the full affected-version details') carries the ranges the entry punts on: CVE-2026-93627, -93628 and -93629 '10.1.16 and 10.1.21-10.1.22', CVE-2026-93648 and CVE-2026-137843 '10.1.0-10.1.22', CVE-2026-50054 'ZCS 10.1.16 through 10.1.19', CVE-2026-93641/-93642/-93647 'Before 10.1.21', all with 'No confirmed fix' for the five. The entry is not decision-grade on who is exposed (a 10.1.17-10.1.20 or 10.1.0 admin cannot tell): cite the tracker as a corroborating primary and fill cves[].affected and the Exposure line from it."
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-12-02/vbulletin2shell-cve-2026-137330-unauthenticated-one-request
  claim_id: ba5d87f0e9
  url_or_quote: "web access logs for unauthenticated POST requests to /ajax/render/contententry_editor, or to a routestring parameter naming it, with an [ATTACH=CONFIG] tag and a serialized object in the body, and JSON responses that carry an Undefined constant error"
  summary: "(low confidence) The write-up's payload sits in the POST body (conversation[rawtext]=[ATTACH=CONFIG]..., attachments settings) and the base64 output in the JSON response; standard web access logs record neither, so the stated telemetry class cannot show the discriminators named. Name WAF, reverse-proxy or full-request logging for the body and response markers, and say access logs only show the unauthenticated POST to the route. Related: 'Where logs show requests to the route before patching, treat the database credentials ... as exposed' (claim 56294af2a5) treats any request to the route as compromise, while the route is an ordinary render endpoint and the Detection line's own discriminator is the unauthenticated POST carrying the payload."
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws
  url_or_quote: "two mailbox-delegation flaws that leave a persistent loginAs grant"
  summary: "(low confidence) Rapid7 says 'The grant request must run with authority over the victim's account, and the attacker needs an existing local account to receive it. The XSS findings provide the victim's authenticated session'; the tracker adds it 'does not independently obtain the victim session'. The summary and the CVE-2026-50054 and CVE-2026-137843 sentences state no prerequisite (only the cves[] auth: post-auth hints at one), so a reader may treat them as stand-alone persistence flaws. Add the dependency on a prior XSS or session-hijack step, which is also why the unfixed Scheduler XSS (CVE-2026-93648) keeps the delegation route open."
- code: F9
  category: surface-contradiction
  entry: 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws
  claim_id: 4dc5d54838
  url_or_quote: "CVE-2026-50054 ... cvss: \"8.1\"; sourcing_note: every CVSS value in the entry is Rapid7's table, not a CNA score"
  summary: "Rapid7's own per-CVE page (https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-50054.md) lists cvss_v3_1 8.1 (CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:N) and cna_cvss_v3_1 7.1 (.../C:H/I:L/A:N) for the CVE it assigns as CNA, while the blog table (the cited page) says 8.1. The entry ships 8.1 and the note only says it is not a CNA score, never that the CNA record carries 7.1. State both scores and which one the entry uses."
- code: F10
  category: missed-angle
  entry: 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws
  url_or_quote: "ZCS 10.1.22, released on 2026-12-02, lists a single security-fix row, for the bundled NGINX proxy"
  summary: "The Zimbra 10.1.22 release page reads 'Fixed multiple NGINX2Root vulnerabilities in the bundled NGINX proxy component' with CVE-2026-123007, -123633, -113425, -118899 and -97629. The store's high-priority entry 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws carries four of those ids and names no Zimbra product (coverage_lookup shows no Zimbra in it), so Zimbra's fix release is a changelog record on that entry and the Zimbra entry should tell its admins that the latest release also closes the unauthenticated nginx memory-corruption flaws. Search: 'Zimbra 10.1.22 NGINX2Root CVE-2026-123007 bundled proxy'."
- code: F14
  category: quantifier-without-source
  entry: 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws
  claim_id: 7e70ba3cd2
  url_or_quote: "**Exposure:** self-hosted ZCS 10.x with the Classic or Modern web client"
  summary: "(low confidence) The post tested 10.1.16, 10.1.20 and 10.1.21 and the tracker's ranges are all 10.1.x ('10.1.0-10.1.22', '10.1.16 and 10.1.21-10.1.22'); no page says the 10.0 series or other 10.x lines are affected. Say 'ZCS 10.1.x' (or the tracker's per-flaw ranges)."
```

## Retro
- The scope file left the Zimbra tracker and the per-CVE tracker pages out; the biggest finding (affected ranges, CNA score) came from reading outside the cited-page set. Adding the cited page's own outbound links to the scope's `bodies:` would surface them.
- The cached CERT-FR extract drops the version-history block the page says it carries, so the date check needed a separate JSON read; the extractor note could say which pages hide a revision table.
- A header probe (`curl -I`) for `last-modified` on undated pages cost one call each and exposed two stale-or-early date statements; a `fetch_source.py headers` recipe would make this routine.
