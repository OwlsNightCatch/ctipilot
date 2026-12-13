import yaml
R='2026-12-13T1406Z-audit'
CODESYS='2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol'
NAB='2026-09-07/cve-2026-86206-86207-86218-n-able-n-central-third-chain'
F=[]
F.append(dict(code='F3',category='claim-not-supported',cls='count',entry=CODESYS,claim_id='af44b68bfe',
 url_or_quote='against 1,094 controllers and 417 known versions in its first figures ([Limes Security, 2026-12-03](https://plc2shell.com/en/plc2shell-vulnerability/internet-exposure/))',
 summary="The cited exposure page now reads '1,287 confirmed CODESYS controllers - 44 countries - 0 of 591 with a known version are patched' and carries neither 1,094 nor 417. 1,094 (43 countries) is on the Limes changelog (https://plc2shell.com/en/plc2shell-vulnerability/changelog/: 'Internet exposure page published: 1,094 confirmed CODESYS controllers in 43 countries (scan of 3 December 2026)') and 417 only on Ostorlab (https://blog.ostorlab.co/codesys-control-runtime-pre-auth-rce-cve-2026-127148.html: 'Of the 417 devices that reported a runtime version, none was on a fixed release'). Re-cite the first figures to those pages or drop the comparison."))
F.append(dict(code='F3',category='claim-not-supported',cls='revision',entry=CODESYS,claim_id='917651ae5e',
 url_or_quote='Limes has revised its PLC2Shell pages.',
 summary="No revision date. Both cited Limes pages (https://plc2shell.com/en/plc2shell-vulnerability/ and .../internet-exposure/) print a modified date of 2026-12-10 (read 2026-12-13). Write 'Limes revised its PLC2Shell pages on 2026-12-10' (or name the day read)."))
F.append(dict(code='F8',category='needs-more-research',cls='revision',entry=CODESYS,claim_id='32f6970dbe',
 url_or_quote="where its page had named a Schneider Electric Modicon M241 ([Limes Security, 2026-12-02](https://plc2shell.com/en/plc2shell-vulnerability/))",
 summary="The clause rests on an earlier revision of the cited page. The cached current page (modified 2026-12-10) says 'OEM PLC built on the CODESYS runtime' and names no Modicon M241; no revision note or archived copy shows the earlier state. Only Ostorlab (https://blog.ostorlab.co/codesys-control-runtime-pre-auth-rce-cve-2026-127148.html: 'a physical Schneider Electric Modicon M241 controller') and The Hacker News (https://thehackernews.com/2026/12/critical-codesys-flaw-lets-hackers-take.html: 'a physical Schneider Electric Modicon M241 controller') carry the statement. Cite them for the earlier wording, or say the clause rests on their account of the earlier page."))
F.append(dict(code='F3',category='claim-not-supported',cls='revision',entry=NAB,claim_id='f58104f2f7',
 url_or_quote="OffSeq's record for CVE-2026-86206 lists GitHub proofs of concept ([OffSeq Threat Radar, 2026-09-05](https://radar.offseq.com/threat/cve-2026-86206-cwe-791-incomplete-filtering-of-special-elements-in-n-able-n-central-0d9778670482f7be))",
 summary="OffSeq's page is a living record (datePublished 2026-09-05, dateModified 2026-09-15, 'Data as of 12 Dec 2026, 22:03 UTC', 'GitHub proofs of concept, the Metasploit, Exploit-DB and nuclei-templates index as of 13 Dec 2026'). The clause states the page's current state under its publication-date label without naming the day read. Write \"OffSeq's record, read on 2026-12-13, lists ...\". The same wording sits in the 2026-12-13 Correction section (claim a73864ef01) and the record summary (claim 99c15f609b); fix all three."))

F.append(dict(code='F3',category='claim-not-supported',cls='revision',entry=NAB,claim_id='a73864ef01',
 url_or_quote="OffSeq's record for CVE-2026-86206 lists GitHub proofs of concept and a public Nuclei detection template ([OffSeq Threat Radar, 2026-09-05](...))",
 summary="Same defect as the body clause (claim f58104f2f7) in the 2026-12-13 Correction section: the OffSeq page's current state ('GitHub proofs of concept ... index as of 13 Dec 2026', 'Data as of 12 Dec 2026, 22:03 UTC') is stated under the 2026-09-05 publication label with no read day. Name 2026-12-13 in the clause."))
F.append(dict(code='F3',category='claim-not-supported',cls='revision',entry=NAB,claim_id='99c15f609b',
 url_or_quote="OffSeq's record for CVE-2026-86206 lists GitHub proofs of concept and a public Nuclei detection template",
 summary="The record summary restates the section's OffSeq clause (claim a73864ef01) without the day the living page was read (2026-12-13). Keep the record summary equal to the corrected section."))
F.append(dict(code='F4',category='hallucinated-fact',cls='count',entry='docs/audits/2026-12-13-quality-audit.md',
 url_or_quote="Gambit (analysis 1,077/1,100) ... Zimbra CVE-2026-73570 (857 to 539 of 550 words ... (analysis 541/550) ... LiteLLM 1,214/1,100 ... NemesIIS carries three updates in four days",
 summary="Stale after the iteration-1 fixes. The gate's own count (check_run._main_words, as facts.json report_counts.main_analysis_words) is now Gambit 1,084/1,100 (opening sentence added), Zimbra 547/550 (the record summary on the entry says 857 to 547), Publica 550/550, LiteLLM 1,220/1,100 (the June-2026 sentence). The NemesIIS entry carries four update records (2026-12-11, 2026-12-12, 2026-12-13T04:21Z and this fire's 2026-12-13T15:22Z), which the report's own section 3 row lists. Correct the table row, the length-only-trims paragraph and section 5 items 4 and 5."))
F.append(dict(code='F10',category='missed-angle',cls=None,entry='2026-12-12/bedag-informatik-the-canton-of-bern-s-it-provider-reports',
 url_or_quote="G2#1 [update-of:2026-12-12/bedag-informatik-the-canton-of-bern-s-it-provider-reports | SINGLE-SOURCE-VICTIM/HIGH] Bedag Informatik: no critical activity since 11 Dec 09:30, data outflow still neither confirmed nor excluded",
 summary="G2#1 is not borderline and its own notes say 'The 12 Dec 12:00 update lay in the window of the 2026-12-13T0356Z fire and is missing from the entry'. The audit report's section 4 dispositions G2#2 to G2#18 and names only 'the Bedag status of 13 December 14:00' as unswept; G2#1 has no disposition and the Bedag entry carries no record from this fire (its body ends on 11 December facts). Bedag's page (12 Dec 12:00: 'seit Freitag, 11. Dezember 2026, 9:30 Uhr keine kritischen Aktivitäten mehr verzeichnet') is in-window and a cantonal-IT-provider incident is the constituency's core. Either add an update record for the 12 Dec 12:00 status or list G2#1 under 'Correctly droppable' with its reason. Query: Bedag Cybervorfall Update 12. Dezember Kanton Bern."))
F.append(dict(code='F11',category='editorial-advisory',cls=None,entry='2026-11-18/typo3-core-security-releases-2026-11-17-installer-chain',
 url_or_quote='(SA-026, SA-027 Critical)',
 summary="(low confidence) The title's parenthesis can be read as both SA-026 and SA-027 being Critical; the SA-026 page says 'Severity: High' and only SA-027 is Critical (the summary says so). Place 'Critical' after SA-027 with the rating of SA-026 stated or drop the ids from the title."))
F.append(dict(code='F11',category='editorial-advisory',cls=None,entry='2026-12-13/cve-2026-126124-ivanti-it-service-management-unauthenticated',
 url_or_quote="Ivanti's per-product advisories on its support hub are client-rendered pages no reader here could read",
 summary="(low confidence) 'client-rendered' and 'no reader here' describe the pipeline's fetch route, not provenance. Two sentences of provenance suffice: the CVE list, scores and affected versions come from NCSC-CH and CERT-FR, Ivanti's own statements from its December blog post."))
F.append(dict(code='F11',category='editorial-advisory',cls=None,entry='docs/audits/2026-12-13-quality-audit.md',
 url_or_quote='Still over: Zammad 1,021/550, eMudhra 878/550, AhsayCBS 599/550, and five older entries this fire touched only through KEV tags',
 summary="(low confidence) The list reads as the set of over-length entries, but on the gate's own count 19 entries of 2026-10 to 2026-12 exceed their bound, for example 2026-10-21 php-critical-release-pre-announced-cve-2026-109618-109619 at 1,917/550 and 2026-10-18 connectwise-cloud-backup-skykick-m365-ap... at 1,047/550. State the selection rule (carried from 2026-12-06 and touched by this fire) or list them."))
out=[]
for f in F:
    r={k:v for k,v in f.items() if k!='cls'}
    if f.get('cls'): r['class']=f['cls']
    out.append(r)
open(f'work/{R}/verification.iter2.s1.findings.yaml','w').write(yaml.safe_dump(out,sort_keys=False,width=10000,allow_unicode=True))
notes={
 'model':'Sonnet 5.5 (`claude-sonnet-5-5`)',
 'deltas':[
  '1 CODESYS summary count: confirmed fixed (1,287 controllers in 44 countries, none of 591 patched, matches the exposure page); the correction section itself carries three new findings (af44b68bfe, 917651ae5e, 32f6970dbe)',
  '2 report/run record ten records: confirmed fixed (ten entries enumerated, three became corrections); the report carries other stale counts (see finding on Gambit/Zimbra/Publica/LiteLLM/NemesIIS)',
  '3 techniques per entry: confirmed fixed (78 ids over 26 window entries = 3.0)',
  '4 Ivanti vTM 22.9R7: confirmed fixed (cited to CERT-FR AVI-1704; NCSC-CH stays on admin-panel and trusted-IP clause)',
  '6 Ivanti credibility 2 and report A/2: confirmed fixed',
  '7 CitrixBleed actions[1] dropped: confirmed fixed, record summary matches the diff',
  '8 N-able chain OffSeq sentence: replaced as stated, but the OffSeq clause lacks an as-of day (new F3)',
  '12 TYPO3 cvss null: confirmed fixed (advisories carry vectors only)',
  '14 TYPO3 note no longer cites the ADP record: confirmed fixed',
  '15/16 N-able-33 Rapid7 update wording: confirmed fixed (page updated for Hotfix 5 of 2026-12-07)',
  '19 N-able chain Huntress/N-able attribution split: confirmed fixed',
  '22/23 declined by the main agent: accepted (advisory only)',
  '36 Gambit opening sentence: confirmed fixed, within the internal-trim allowance; report word count now stale (1,084 not 1,077)',
  '44 MONAI cvss null and title: confirmed fixed',
  '45/55 Adobe: confirmed fixed (Sansec private customer data; hedged no-host-artefact sentence)'],
 'coverage':'1 F10 (Bedag G2#1 update undispositioned); no other missed angle found',
 'retro':[
  'The Ivanti NCSC-CH hub post is a JS shell: the ledger gave no passages for its four clauses; ncsc-csh post 13350 was the only readable route and a note in the scope row naming it would save a probe',
  'Passage pointers for living pages (OffSeq, Limes) did not flag the as-of text; a revision_bound-style flag for data-as-of pages would save re-greps',
  'The audit report restates numbers (word counts, update counts) that remediation edits change; a generated-facts line for them would stop the stale-count class'],
 'telemetry':'webfetch_calls=0 websearch_calls=0 bridge_fetches=3 urls_checked=75'}
open(f'work/{R}/verification.iter2.s1.notes.yaml','w').write(yaml.safe_dump(notes,sort_keys=False,width=10000,allow_unicode=True))
