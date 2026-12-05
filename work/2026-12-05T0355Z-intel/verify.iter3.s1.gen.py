import yaml
R="https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md"
D="https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/vulnerabilities/CVE-2026-137848.md"
E="https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-143284"
N="https://advisories.ncsc.nl/csaf/v2/2026/ncsc-2026-0531.json"
C="https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1675/"
B="https://wid.cert-bund.de/.well-known/csaf/white/2026/wid-sec-w-2026-4985.json"
rows=[
("f5a37d45e0","ok",R,"README index: 26 of the entry's 32 ids carry 'No confirmed fix' with affected through 10.1.22 (counted: 44 rows unfixed in all, 26 inside the 32 ids, 18 outside)"),
("54c5ae7af1","ok",R,"Same count: 26 of 32 'No confirmed fix' rows in the tracker index; 10.1.22 'updates NGINX and its proxy packages'"),
("47570f29fe","ok",E,"Published Dec 3, 2026 ... Affected products: ZCS 10.1.0 <=10.1.21; NCSC-NL: 'specifiek in versies 10.1.0 tot en met 10.1.21'; README prints no date"),
("1127a31b3f","ok",R,"26 of 32 unfixed, 44 unfixed in all, 18 outside; 'ZCS 10.1.22 updates NGINX and its proxy packages'; no exploitation wording on README or Rapid7 post"),
("f3266f6241","ok",R,"CVE-2026-137835 | 9.3 Critical | Stored XSS | 10.1.0-10.1.22 with the Attach Mail Zimlet enabled | No confirmed fix"),
("3222bf38f6","ok",R,"CVE-2026-137840 | 8.7 High (PR:L, UI:R) | Stored XSS | 10.1.0-10.1.22 | No confirmed fix"),
("1e4c4da21e","ok",R,"CVE-2026-137844 | 8.1 High (PR:L, UI:N) | 10.1.0-10.1.22 with the applicable two-factor and app-password features enabled | No confirmed fix"),
("498a45a96e","ok",R,"CVE-2026-137845 | 8.1 High (PR:L, UI:N) | Authentication-boundary bypass | 10.1.0-10.1.22 | No confirmed fix"),
("e3cf753c65","ok",D,"cvss_v3_1 8.8 AV:N/AC:L/PR:L/UI:N; affected_versions '10.1.0 through 10.1.22 with Archiving and Discovery enabled'; fixed_versions 'No confirmed fix'"),
("7f9516e46d","ok",R,"CVE-2026-137849 | 8.1 High | 10.1.0-10.1.22 with the applicable Network HSM and object-store licence features enabled | No confirmed fix"),
("f390220d3d","ok",R,"CVE-2026-137850 | 7.8 High (AV:L, PR:L) | Local privilege escalation | 10.1.0-10.1.22 on Ubuntu 22.04 | No confirmed fix"),
("775b835a86","ok",R,"CVE-2026-137853 | 7.3 High | 10.1.0-10.1.20; conditional on 10.1.21-10.1.22 | 10.1.21 normally restricts ownership; extended repair reopens it"),
("9c54b74075","ok",R,"CVE-2026-137855 | 4.3 Medium (PR:N, UI:R) | HTML sanitizer bypass | 10.1.0-10.1.22 | No confirmed fix"),
("6f3d52f13c","ok",R,"Index rows CVE-2026-137834 through CVE-2026-137857 (24 ids, all present) incl. CVE-2026-137843 which is one of the nine; 24 - 1 = 23"),
("ede7749b1e","ok",E,"Assigner: rapid7. Published Dec 3, 2026, 12:07:02 PM, updated Dec 3, 2026, 12:07:02 PM."),
("ef76029ed8","ok",R,"21 of the 23 'No confirmed fix'; CVE-2026-137847 7.5 High fixed 10.1.21; CVE-2026-137853 7.3 High '10.1.21 normally restricts ownership; extended repair reopens it'"),
("63338c3f6d","ok",R,"ZCS 10.1.22 updates NGINX and its proxy packages. The application packages and proxy configuration relevant to these findings are unchanged from 10.1.21."),
("5c08b09598","ok",R,"Of the 21 further unfixed ids only CVE-2026-137834, -137835, -137836, -137837 are 9.3 Critical; 137836/137837 'XML sanitization bypass'; others 8.8 or lower"),
("68986685de","ok",E,"unauthenticated email sender ... crafted iCalendar RESOURCE attendee address. When automatic invitation insertion and Calendar resource/GAL support are enabled ... payload executes when the signed-in recipient opens the event"),
("4ba6343e9d","ok",R,"CVE-2026-137848 8.8 'Create a chosen-password global administrator' ... with Archiving and Discovery enabled; CVE-2026-137844 8.1; CVE-2026-137845 8.1 'Upgrade a mail-protocol app password to a web session'"),
("8c464d6deb","ok",R,"137838-137841 8.7 stored XSS (Standard HTML print, REST preview, Classic shared contact); 137850/51/52/54 LPE Ubuntu 22.04 7.8/7.3; 137856/137857 7.5 pre-auth DoS"),
("b4beba9358","ok",E,"ZCS 10.1.0 through 10.1.21 are affected."),
("048a3b8946","ok",N,"Zimbra heeft meerdere kwetsbaarheden verholpen in Zimbra Collaboration Suite, specifiek in versies 10.1.0 tot en met 10.1.21. (current_release_date 2026-12-04)"),
("71bb101345","ok",R,"CVE-2026-137834 ... 10.1.0-10.1.22 in the Classic Web Client | No confirmed fix (and the other unfixed rows through 10.1.22)"),
("82e35fe83d","F3",C,"Systemes affectes: Zimbra Collaboration versions anterieures a 10.1.22; Documentation lists CVE-2026-93641, CVE-2026-93642 and CVE-2026-93647, three of the entry's 32 ids, and no CVE-2026-1378xx id"),
("e01b901fa5","ok",B,"aggregate_severity text 'kritisch'; 'Berechtigungen auf Root- oder globale Administratorebene zu erweitern'; initial_release_date 2026-12-03T23:00Z (one-day timezone artifact at most)"),
("d70357fe17","ok",R,"Counted on the index: 44 'No confirmed fix' rows, 26 among the entry's 32 ids, 18 outside; the 21 further unfixed ids are affected through 10.1.22"),
("3bae81c1b3","ok",D,"The attacker needs a delegated-administrator account with archive-management authority over one source account or calendar resource, and direct HTTPS/7071 access to admin SOAP. / Compare newly created global administrators with approved accounts and preceding archive operations."),
("cbda515c0d","ok",E,"Uncited lead sentence of the paragraph; the sources it summarises differ as the paragraph's cited clauses state (CNA and NCSC-NL 10.1.21, tracker 10.1.22)"),
("fffee9279c","ok",R,"Record summary figures recomputed: 23 further, 21 unfixed, 26 of 32, 44 in all, 18 outside; NCSC-NL and the CNA records (137834, 137848, 137856 read) say through 10.1.21"),
]
claims=[dict(claim_id=a,verdict=b,source_url=c,passage=d[:200]) for a,b,c,d in rows]
yaml.safe_dump({'claims':claims},open('verification.iter3.s1.claims.yaml','w'),sort_keys=False,allow_unicode=True,width=1000)
f=[
dict(code="F3",category="claim-not-supported",**{"class":"scope"},entry="2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws",claim_id="82e35fe83d",
 url_or_quote="\"CERT-FR's roll-up of the vendor bulletin lists versions before 10.1.22 as affected and references none of these ids (translated from French)\"",
 summary="(low confidence) The cited page https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1675/ lists under Documentation 'Reference CVE CVE-2026-93641', 'CVE-2026-93642' and 'CVE-2026-93647', which are three of the entry's own 32 ids (they are fixed in 10.1.21 and sit in cves[]). The clause is true only of the 23 further ids CVE-2026-137834 to CVE-2026-137857 (the page carries no CVE-2026-1378xx id), but 'these ids' can be read as the 32, which the entry names as 'these 32 ids' two paragraphs later. Fix: write 'references none of the 23 further ids' or 'none of CVE-2026-137834 to CVE-2026-137857'."),
dict(code="F3",category="claim-not-supported",**{"class":"date"},entry="2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws",
 url_or_quote="primary source `date: \"2026-12-02\"` and every '[Rapid7, 2026-12-02]' label, with the sourcing_note this fire rewrote",
 summary="(low confidence) The primary page https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2 carries JSON-LD datePublished 2026-11-30 and dateModified 2026-12-02; its disclosure timeline supports 2026-12-02 as the publication day ('confirmed the December 2, 9 and 16 publication schedule'). The base sourcing_note reconciled this ('Rapid7's page metadata marks 2026-11-30 as the publication date, while the post's own timeline and its feed item date the disclosure to 2026-12-02, which is the date used'); this fire's sourcing_note rewrite dropped that clause, so the two-day gap against the page's own date is now undisclosed. Fix: restore one clause saying the metadata reads 2026-11-30 and 2026-12-02 is the date the post's timeline gives."),
dict(code="F11",category="editorial-advisory",entry="2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws",
 url_or_quote="updates[0].summary: \"which brings the entry's unfixed count to 26 of 32 ... The section adds the delegated-admin flaw's prerequisites and the check for new global administrators.\"",
 summary="Reader-facing changelog summary uses composition language ('the entry's unfixed count', 'The section adds'), the check 18 pattern iteration 2 flagged for the title and headline and fixed there but not here. Restate in the reader's terms, for example 'which brings the unfixed count among the 32 Rapid7-disclosed flaws to 26' and drop the last sentence or say what the check is."),
dict(code="F11",category="editorial-advisory",entry="2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws",
 url_or_quote="summary: \"its tracker now lists 23 further findings ... The tracker lists 26 of the 32 with no confirmed fix in ZCS 10.1.22\"; sourcing_note \"Rapid7 reads 10.1.22\"",
 summary="The unfixed counts are a status of a living page (the tracker README prints no date and 'No confirmed fix' rows change as Rapid7 updates them). Canonical phrasing wants 'as of <date>' on a status that can change; 'now lists' and the bare present tense in the summary carry none. Add 'as of 2026-12-05' (the read date in the cache) to the summary sentence."),
dict(code="F11",category="editorial-advisory",entry="2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws",
 url_or_quote="techniques: [T1190, T1059.007, T1098.002, T1114.003, T1068, T1499.004]; body: \"a delegated-admin bypass that creates a chosen-password global administrator\"",
 summary="(low confidence) The tracker row for CVE-2026-137848 (https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md: 'Create a chosen-password global administrator') describes account creation, which has no technique id on the entry. T1136.001 (Create Account: Local Account, resolves in attack_data) would cover it. Advisory only."),
]
yaml.safe_dump(f,open('verification.iter3.s1.findings.yaml','w'),sort_keys=False,allow_unicode=True,width=1000)
notes={
'model':'Sonnet 5.5 (`claude-sonnet-5-5`)',
'deltas':[
 "6 (F14, count, 'Four of the 21 further unfixed flaws are rated 9.3'): confirmed fixed. README index: of the 21 further unfixed ids only CVE-2026-137834, -137835, -137836, -137837 are 9.3 Critical (the rest 8.8 or lower); CVE-2026-93648 (9.3, unfixed) is one of the original nine, outside the 21. No new defect.",
 "7 (F11, 'covered here' / 'the main analysis'): confirmed fixed in title, headline and section; title now '26 of 32 flaws in Rapid7's disclosure and CNA records'; '18 of them outside these 32 ids' recomputed from the README (44 unfixed rows - 26 inside the 32 = 18). Residual composition wording remains in updates[0].summary ('the entry's unfixed count', 'The section adds'), filed as advisory F11.",
],
'coverage':"no missed angle found (one KEV/news search turned up nothing dated in the window beyond the three KEV rows the run record already dispositions; Rapid7 Zimbra parts 3 and 4 are scheduled 2026-12-09 and 2026-12-16 by the post's own timeline, so out of window)",
'retro':[
 "The README the entry rests on is cached twice (extract with tables run together on one line, html.txt with one row per line); counting 44/26/18 and the per-row cvss/affected/fixed cross-check took one script on the html.txt copy, so pointing scope 'pages:' at the html.txt copy first for table sources would save a read.",
 "A CSAF page marked fetch: fresh came back truncated at 20000 characters through the url recipe, so json parsing failed; grep on the cached copy was enough but a note in the scope that csaf pages have a structured recipe would help.",
 "none beyond that",
],
'telemetry':"webfetch_calls=0 websearch_calls=1 bridge_fetches=7 urls_checked=14",
}
yaml.safe_dump(notes,open('verification.iter3.s1.notes.yaml','w'),sort_keys=False,allow_unicode=True,width=1000)
