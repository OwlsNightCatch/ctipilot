import yaml
SS="2026-09-08/stylesmuggler-cve-2026-75650-magento-adobe-commerce-rce"
WP="2026-09-24/wordpress-cve-2026-87902-page-template-traversal-rce"
NG="2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws"
NM="2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net"
KC="2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering"
RPT="docs/audits/2026-12-20-quality-audit.md"
F=[
dict(code="F3",category="claim-not-supported",**{"class":"revision"},entry=SS,claim_id="dd06a1a20c",
 url_or_quote="section 2026-12-20T15:35:30Z: \"so it no longer supports the statement that the backdoor was not used beyond installation and beaconing\"",
 summary="Sansec's page (https://sansec.io/research/stylesmuggler-0day, printed 'Last updated: September 14, 2026, 17:00 UTC') still says 'So far, we have no indication that the backdoor has been weaponized.' and 'While we have no indication that the backdoor was actually used'. The Sep-9 store with gs-netcat and WraithC2 is introduced as 'a different approach', not tied to the implant. The page therefore has not withdrawn the statement. Rewrite: the page still reports no indication of weaponisation of the implant and separately documents a Sep-9 post-exploitation chain and log-file variants."),
dict(code="F3",category="claim-not-supported",**{"class":"revision"},entry=SS,claim_id="1f06f7ab60",
 url_or_quote="record 2026-12-20T15:35:30Z summary: \"the statement that no use beyond beaconing was seen is withdrawn\"",
 summary="Same defect restated in the record summary: Sansec's page still reads 'we have no indication that the backdoor was actually used' and 'no indication that the backdoor has been weaponized', so nothing on it withdraws the statement. Narrow the summary to what the page adds (log-file variants, a Sep-9 chain with gs-netcat and WraithC2, a View.php edit)."),
dict(code="F8",category="needs-more-research",entry=SS,
 url_or_quote="immediate_action: \"Apply Adobe's VULN-39341 hotfix (APSB26-146) to every Adobe Commerce, Adobe Commerce B2B and Magento Open Source instance today, regardless of patch level\"; takeaway: \"patch to the VULN-39341 hotfix regardless of patch level\"",
 summary="The entry's own primary (Sansec, JSON-LD dateModified 2026-10-15, though the printed label stays 'Last updated: September 14, 2026') now ends with: 'Blockstrap (CVE-2026-103849) is a CVSS 10.0 bypass of this patch, fixed in Adobe bulletin APSB26-153 on October 13, 2026. Applying the StyleSmuggler hotfix alone does not stop it.' The entry keeps references: [] and tells a critical-priority reader that the VULN-39341 hotfix is the fix, with no word of the bypass. coverage_lookup shows Blockstrap is on 2026-10-14/adobe-october-2026-coldfusion-aem-commerce-unauth-critical. Declare that entry in references[] and name the follow-up fix (APSB26-153) in immediate_action and the Defender takeaway."),
dict(code="F3",category="claim-not-supported",**{"class":"cvss"},entry=WP,claim_id="e3e7031436",
 url_or_quote="sourcing_note: \"Wordfence rates the flaw CVSS 3.1 8.1 (High)\"",
 summary="The Wordfence post (read fresh and cached) prints 'CVSS Rating 8.1 (High)' with no CVSS version label anywhere, and gives 'a CVSS v4.0 score of 9.2 (Critical)' for the advisory. The '3.1' is on no cited page. Drop '3.1' ('Wordfence rates the flaw 8.1 (High)')."),
dict(code="F3",category="claim-not-supported",**{"class":"cvss"},entry=WP,claim_id="b7584363ee",
 url_or_quote="section 2026-12-20T15:36:31Z: \"Wordfence rates the flaw CVSS 3.1 8.1 (High), beside the CVSS 4.0 9.2 in WordPress's own advisory\"",
 summary="Same page, same gap: https://www.wordfence.com/blog/2026/09/psa-critical-unauthenticated-path-traversal-vulnerability-patched-in-wordpress-core/ prints only 'CVSS Rating 8.1 (High)'; no version label. Remove '3.1' in the section as in the sourcing_note."),
dict(code="F3",category="claim-not-supported",**{"class":"date"},entry=NM,claim_id="d0194cae36",
 url_or_quote="section 2026-12-20T15:28:34Z: \"that it has found no sign of further activity since 14 December and the servers are secured\"",
 summary="Etherscan's update says 'As of 14 December, we have found no further sign of ongoing activity, and the affected servers have been secured.' That is a status as of 14 December, not a finding that no activity occurred 'since' it. Write 'as of 14 December'."),
dict(code="F3",category="claim-not-supported",**{"class":"count"},entry=NM,claim_id="302487edb0",
 url_or_quote="section 2026-12-20T15:28:34Z: \"when the physical path exceeds 259 characters or holds a colon after the drive letter\"",
 summary="(low confidence) ASEC's condition is 'contains a colon (:) in a location other than immediately after a drive letter'. 'holds a colon after the drive letter' reads as the ordinary drive colon, which every absolute path has, and inverts the trigger. Write 'a colon anywhere other than directly after the drive letter'."),
dict(code="F9",category="surface-contradiction",entry=NM,claim_id="83f0f36f14",
 url_or_quote="section 2026-12-20T15:28:34Z: \"ASEC says legacy path handling applies when `httpRuntime targetFramework` in web.config is 4.6.2 or lower or not set\" vs main analysis \"applications targeting a framework older than 4.6.2\" and the Defender takeaway's stopgap \"targeting .NET Framework 4.6.2 or later\"",
 summary="ASEC (https://asec.ahnlab.com/en/97175/): 'less than or equal to 4.6.2 or is not specified'. Bitdefender (citing Searchlight): 'older than 4.6.2, or not declared'. Huntress: 'target .NET Framework 4.6.2 or later'. Under ASEC's boundary a site that targets 4.6.2 still has legacy handling on, so the takeaway's stopgap would not help it. The entry states both boundaries and resolves neither. State the conflict and give the safe reading (target above 4.6.2)."),
dict(code="F8",category="needs-more-research",entry=NM,
 url_or_quote="Detection and Defender takeaway lines (no post-patch cleanup of the compilation cache); the Temporary ASP.NET Files folder appears only as ReversingLabs' hunt and a miner's persistence",
 summary="The entry's new section cites ASEC, which says 'Malware persists even after restarting the web service: ... the same request is executed again using the malicious DLL remaining in the compilation cache' and 'you must delete the malicious compilation cache after applying the patch'. Neither the Detection line nor the takeaway tells a responder that patching does not evict an injected compiled DLL and that the cache must be cleaned on a compromised host. Add that as the post-patch compromise check."),
dict(code="F9",category="surface-contradiction",entry=KC,claim_id="57c6f1a021",
 url_or_quote="section 2026-12-20T15:50:14Z: \"Red Hat rates CVE-2026-114461 Important with CVSS 3.1 8.1\"",
 summary="The same Red Hat page (https://access.redhat.com/security/cve/CVE-2026-114461) carries a Statement: 'The Red Hat Product Security team has assessed the severity of this vulnerability as Critical, given that it allows for a 0-click account takeover by a low-privileged attacker.' against the header 'Red Hat severity: Important'. The entry states only Important. Name the discrepancy or cite the header and the statement together."),
dict(code="F16",category="org-triage",entry=KC,
 url_or_quote="priority: notable, against the Defender takeaway \"update every realm ... outside the regular cycle, because a public proof of concept exists\"",
 summary="(low confidence) The entry's own takeaway sets an out-of-cycle update decision with a public proof of concept on an identity-brokering account takeover (Red Hat CVSS 9.6 for CVE-2026-127227, plus 114461 closed in the same 26.8.3 release), which reads as the high bar (exposure plus a decision within 7 days). Check whether notable still fits; no exploitation is reported, so high rather than critical."),
dict(code="F4",category="hallucinated-fact",**{"class":"count"},entry=RPT,
 url_or_quote="line 86: \"Lazarus 1,094/1,100\"",
 summary="The generated facts command (tools/run_record.py facts 2026-12-20T1406Z-audit, the report's stated source for these bounds) prints 'lazarus-operation-dream-job-cve-2026-68820-afd-f 1098/1100'. The other four bounds on that line match (macOS 542/550, Gunra 1,098/1,100, LiteLLM 1,090/1,100, StyleSmuggler 1,048/1,100). Change 1,094 to 1,098."),
dict(code="F4",category="hallucinated-fact",**{"class":"count"},entry=RPT,
 url_or_quote="line 25: \"The 16 older entries read whole for the first time since the 2026-12-13 audit tagged them: all 16 were non-clean\"; line 194 and the run record line 671 repeat it",
 summary="(low confidence) 17 entries dated 2026-07 to 2026-09 carry a record of run 2026-12-13T1406Z-audit; the 16 non-clean ones match the count, and the 17th (2026-07-13/rejetto-hfs-session-forgery-prng-rce-cve-2026-61500, an internal KEV-status update) was read whole by TD and rated clean (truth-TD.yaml). If the rule excluded it, say so; otherwise it is 17 entries with 16 non-clean."),
dict(code="F11",category="editorial-advisory",entry="record summaries of the five updated entries",
 url_or_quote="StyleSmuggler: \"the compromise check now covers Magento's View.php and the log files ... the analysis is cut back within its bound\"; nginx2root: \"the action now names those builds\"; WordPress: \"so the analysis keeps what that page says\"; NemesIIS: \"Trend Micro's notice now names partner-portal registrants\"",
 summary="Record summaries narrate the edit ('now covers', 'now names', 'keeps', 'cut back within its bound') where a neutral current fact is wanted. The StyleSmuggler summary also names a disable-GraphQL removal and a compromise-check change that its section does not state. The NemesIIS summary reports the Trend revision of 2026-12-17, but that text sits in the older 2026-12-16T04:48:28Z section (it dates a 12-17 revision inside a 12-16 section) and the 2026-12-20 section has no Trend text."),
dict(code="F11",category="editorial-advisory",entry=KC,
 url_or_quote="new sources[] record and the section citation \"([Red Hat](https://access.redhat.com/security/cve/CVE-2026-114461))\" carry no date; section content is the CVSS the cves[] row now carries",
 summary="The Red Hat page prints Public date 2026-12-15T14:30:00Z, so the source date and the citation label can be dated. The improvement section only restates the score and privileges already in the cves[] row; an internal record would have served."),
]
yaml.safe_dump(F,open('work/2026-12-20T1406Z-audit/verification.iter1.s1.findings.yaml','w'),default_flow_style=False,width=10**6,sort_keys=False,allow_unicode=True)
notes={
 'model':'Sonnet 5.5 (`claude-sonnet-5-5`)',
 'deltas':[],
 'coverage':'no missed angle found',
 'retro':[
  'A pass that spans five entries, a run record and a 200-line audit report cost most in re-deriving facts the generated facts line already holds; a verifier-side command printing the report claims next to their generated source would cut the cross-check.',
  'The scope header says 56 claims but carries no row for the report and run-record claims; naming those checks in the ledger would make the shard pass resumable after a compaction.',
  'none beyond that'],
 'telemetry':'webfetch_calls=0 websearch_calls=0 bridge_fetches=4 urls_checked=18',
}
yaml.safe_dump(notes,open('work/2026-12-20T1406Z-audit/verification.iter1.s1.notes.yaml','w'),default_flow_style=False,width=10**6,sort_keys=False,allow_unicode=True)
