import json
W = "work/2026-12-18T0355Z-intel/"
T = "https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93643.md"
T46 = "https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93646.md"
T45 = "https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93645.md"
IDX = "https://github.com/jburgess-r7/zimbra-vulnerability-tracker"
CM = "https://github.com/jburgess-r7/zimbra-vulnerability-tracker/commits/main"
R7 = "https://www.rapid7.com/blog/post/ve-zimbra-privilege-escalation-and-email-to-root-part-4"
ZW = "https://wiki.zimbra.com/wiki/Zimbra_Releases/10.1.23"
II = "https://www.inside-it.ch/ki-gestuetzter-angriff-trifft-tiandm-20261217"
rows = [
("53be9e0b7c","ok",T,"fixed_versions | No complete confirmed fix |"),
("992641ec5c","ok",T,"updated on December 10, lists 10.1.16 through 10.1.21 as affected. The `docservice` binaries packaged with 10.1.20 and 10.1.21 are byte-identical."),
("03f3b8d824","ok",T46,"OnlyOffice/Document Editing and the public `/zdocument` proxy must be enabled."),
("388fa77a51","ok",T46,"block `/zdocument/<server-id>/docbuilder` before the catch-all proxy and make the OnlyOffice program tree non-writable by `zimbra`."),
("c40a7445a4","ok",T,"affected_versions | ZCS 10.1.16 through 10.1.23; the demonstrated loader route on 10.1.21 through 10.1.23 requires writable converter files, which extended permission repair can restore |"),
("290af3eacb","ok",R7,"in multi-server deployments, this escalation requires compromising the host running the MTA."),
("9cce403c62","ok",R7,"We tested all four findings on ZCS 10.1.16, 10.1.21, 10.1.22 and 10.1.23 Network Edition running Ubuntu 22.04."),
("5af2cc100d","F5",T45,"affected_versions | ZCS 10.1.0 through 10.1.23; exact introduced release unknown (this page is not in the entry's sources[]; the cited index and Rapid7 post do not carry the qualifier)"),
("c4c4b7dac3","ok",ZW,"Fixed a local privilege escalation vulnerability by restricting sudo permissions for the zmunbound utility."),
("d8fb5c13c1","ok",CM,"### Commits on Dec 2, 2026"),
("93bbdb0ebd","ok",T,"After the official 10.1.23 upgrade, the converter directory was also writable and the current anonymous DownloadAs PoC executed `id` as `zimbra`"),
("95f573ac32","ok",R7,"the writable converter was also exploitable after our upgrades to 10.1.22 and 10.1.23."),
("05f6355924","ok",T,"affected_versions | ZCS 10.1.16 through 10.1.23"),
("c81dde2b07","ok",R7,"This final post continues from that account to root through four local privilege-escalation flaws."),
("ece5e787da","ok",R7,"the Postfix, mailbox-startup and statistics-log findings each provide arbitrary root command execution."),
("22b2dc2b2f","ok",R7,"blocks the -c option, but root still loads /opt/zimbra/conf/unbound.conf. Although the file was mode 0440, zimbra owned its parent directory and could replace it on our upgraded server."),
("92412b9697","ok",ZW,"Fixed a local privilege escalation vulnerability by restricting sudo permissions for the zmunbound utility."),
("7f41eaac00","ok",R7,"reaching root without a victim browser when the selected local flaw affects the converter host."),
("59ebe60c3d","F3",R7,"Fixing one of the flaws used in the demonstration breaks that combination. Other routes to root remain wherever an attacker can reach an unpatched RCE and an applicable local escalation."),
("8f8644ce7b","ok",R7,"blocked the tested log-path attacks on 10.1.22 while preserving normal startup and shutdown. Removing the other affected sudo grants can disrupt service administration"),
("7e390ed787","ok",R7,"Preserve sudo logs, including /var/log/auth.log and its rotations on Ubuntu, together with available process and file evidence."),
("5ee6812981","ok",R7,"The PoCs can remove payload files and restore configuration, so investigators should also check historical logs for activity no longer evident on disk."),
("73ce0e13e5","ok",R7,"ZCS 10.1.23 blocks the -c option, but root still loads /opt/zimbra/conf/unbound.conf. (Fix section links the 10.1.23 release notes; table row: Root file access through zmunbound | Incomplete fix in 10.1.23)"),
("1cb1ddebaf","ok",R7,"table row: CVE-2026-93645 | Shell injection in statistics-log rotation | 7.8 High | No public fix as of 10.1.23"),
("f1386ad082","ok",II,"Der Vorfall wurde rasch eingedämmt. ... Cyberangriff auf unsere Infrastruktur erkannt."),
("9b6edc00fc","ok",II,"Produktive Kundensysteme seien nicht angegriffen oder kompromittiert worden. Auch seien keine entsprechenden Daten abgeflossen."),
("c06eb1e3ec","F14",II,"Ein allfälliger Zusammenhang zwischen den Angriffen ist Teil der laufenden forensischen Untersuchungen (page names no other outlet; 'no second outlet reports the incident' is unbounded)"),
("c7a2ea1f3a","ok",II,"Die forensische Untersuchung führen wir gemeinsam mit einem externen Forensik-Team durch"),
("7384350805","ok",II,"Am 13. Dezember gab der IT-Dienstleister und Softwarehersteller Ti&m bekannt, dass das Unternehmen von einem Cyberangriff betroffen ist"),
("fb119feeb0","ok",II,"Wir haben umgehend unsere Cyber Task Force aktiviert und den Vorfall eingedämmt."),
("35007bd661","ok",II,"Ti&m hat im Jahr 2025 einen Zuschlag für das System für die elektronische Fischerei- und Jagdverwaltung (eFJ2) erhalten"),
("6cf7b49933","ok",II,"möglicherweise betroffene Kundinnen und Kunden proaktiv kontaktiert."),
("5208e449bf","ok",II,"Der genaue Ablauf sei Gegenstand der laufenden forensischen Analysen."),
("c80bda1237","ok",II,"Produktive Kundensysteme seien nicht angegriffen oder kompromittiert worden."),
]
assert len(rows)==34
with open(W+"verification.iter3.s2.claims.yaml","w") as f:
    f.write("claims:\n")
    for cid,v,u,p in rows:
        assert len(p)<=260, (cid,len(p))
        f.write("- {claim_id: %s, verdict: %s, source_url: %s, passage: %s}\n" % (json.dumps(cid),v,json.dumps(u),json.dumps(p,ensure_ascii=False)))
ZE="2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve"
TE="2026-12-18/swiss-it-supplier-ti-m-reports-a-contained-ai-based"
F=[
 dict(code="F5",category="missing-citation",cls="scope",entry=ZE,claim_id="5af2cc100d",
  q="cves[CVE-2026-93645].affected: \"ZCS 10.1.0 through 10.1.23, introduced release unknown; Rapid7 confirmed it on 10.1.16, 10.1.21, 10.1.22 and 10.1.23\"",
  s="The qualifier 'introduced release unknown' is on no page the entry cites: the tracker index row reads '10.1.0–10.1.23 | No confirmed fix' and the Rapid7 part 4 post says only 'We tested all four findings on ZCS 10.1.16, 10.1.21, 10.1.22 and 10.1.23'. It is carried by https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93645.md ('affected_versions | ZCS 10.1.0 through 10.1.23; exact introduced release unknown'; 'The exact introduced release is not established'), which is not in sources[] and not cited inline. Add that page to sources[] as corroborating (it is in the update's declared sources field) or drop the qualifier."),
 dict(code="F3",category="claim-not-supported",cls="modality",entry=ZE,claim_id="59ebe60c3d",
  q="Fixing one flaw in a demonstrated combination breaks that combination, while other routes to root remain",
  s="(low confidence) Rapid7's post bounds the second half: 'Other routes to root remain wherever an attacker can reach an unpatched RCE and an applicable local escalation.' The entry drops the condition and reads as an unconditional statement. Restore 'wherever an attacker can reach an unpatched RCE and an applicable local escalation'."),
 dict(code="F14",category="quantifier-without-source",cls="scope",entry=TE,claim_id="c06eb1e3ec",
  q="Ti&m's own announcement of 2026-12-13 could not be found and no second outlet reports the incident.",
  s="(low confidence) The first clause is bounded to the search ('could not be found'), the second is an absolute statement about all outlets that no cited page makes: Inside IT (https://www.inside-it.ch/ki-gestuetzter-angriff-trifft-tiandm-20261217) names no other outlet and nobody read the rest. My own search surfaced no second report, so the claim may be true; bound it ('no second outlet was found reporting it'), the same shape as the iteration-2 'No source names ...' fix."),
 dict(code="F11",category="editorial-advisory",cls="scope",entry=TE,claim_id=None,
  q="Ti&m calls it AI-based, says productive customer systems were not attacked or compromised and no such data left ... Inside IT reports no vector, actor or data",
  s="The summary says Ti&m states no such data left ('Auch seien keine entsprechenden Daten abgeflossen') and two sentences later that Inside IT 'reports no ... data' (the body repeats it: 'Inside IT names no vector, actor or data.'). Read together it looks contradictory: the article reports Ti&m's statement about data, and names no data category or volume. Say 'names no vector, actor or data category'."),
]
with open(W+"verification.iter3.s2.findings.yaml","w") as f:
    for d in F:
        f.write("- code: %s\n  category: %s\n  class: %s\n  entry: %s\n" % (d["code"],d["category"],d["cls"],d["entry"]))
        if d["claim_id"]: f.write("  claim_id: %s\n" % json.dumps(d["claim_id"]))
        f.write("  url_or_quote: %s\n  summary: %s\n" % (json.dumps(d["q"],ensure_ascii=False),json.dumps(d["s"],ensure_ascii=False)))
notes = {
 "model": "Sonnet 5.5 (`claude-sonnet-5-5`)",
 "deltas": [
  "2 (F3, CVE-2026-93645 affected): range and the four tested builds now match CVE-2026-93645.md ('ZCS 10.1.0 through 10.1.23'; 'ZCS 10.1.16, 10.1.21, 10.1.22 and 10.1.23'); the qualifier 'introduced release unknown' rests on that page, which is not in sources[] (new F5).",
  "3 (F8, Zimbra 10.1.23 release notes): confirmed fixed; the notes (Dec 17, 2026) list 'restricting sudo permissions for the zmunbound utility', the source is in sources[] and cited in the section, and cves[CVE-2026-93640].fixed names it beside Rapid7's incomplete-fix finding.",
  "4 (F3 low, root-escalation wording): confirmed fixed; 'three escalations ... root command execution and a fourth that reads and writes root-owned files' matches Rapid7's Overview.",
  "8 (F14 low, Ti&m): body and summary now read 'Inside IT names/reports no vector, actor or data' and match the page; the sourcing_note still says 'no second outlet reports the incident' (F14 low confidence) and the summary wording 'reports no ... data' sits against 'no such data left' (F11).",
 ],
 "coverage": "no missed angle found (shard s2 only; whole-run checks 19 and 20 belong to shard s1)",
 "retro": [
  "The scope file was one read and its pages: block mapped claims to cached bodies, so the walk took one grep per page.",
  "A cves[] row whose affected range rests on a per-CVE tracker page the entry does not list (CVE-2026-93645.md) is invisible to the ledger passages; a passage from the entry's own sources[] only would flag it earlier.",
  "none",
 ],
 "telemetry": "webfetch_calls=0 websearch_calls=1 bridge_fetches=0 urls_checked=10",
}
with open(W+"verification.iter3.s2.notes.yaml","w") as f:
    f.write("model: %s\n" % json.dumps(notes["model"]))
    f.write("deltas:\n")
    for x in notes["deltas"]: f.write("  - %s\n" % json.dumps(x,ensure_ascii=False))
    f.write("coverage: %s\n" % json.dumps(notes["coverage"]))
    f.write("retro:\n")
    for x in notes["retro"]: f.write("  - %s\n" % json.dumps(x))
    f.write("telemetry: %s\n" % json.dumps(notes["telemetry"]))
