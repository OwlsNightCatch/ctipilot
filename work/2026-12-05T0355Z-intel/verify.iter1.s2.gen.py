import json
R7 = "https://www.rapid7.com/blog/post/pt-cisco-atlassian-and-zimbra-etr-coverage-in-a-15-module-release"
AD = "https://helpx.adobe.com/security/products/aem-forms/apsb25-82.html"
KEV = "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
CI = "https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-sdwan-webauth-xr8beuuU"
r7aem = "Adds an exploit module for CVE-2025-54253 (CVSS 10.0, CISA KEV, exploited in the wild). AEM Forms on JEE 6.5.23.0 and earlier ship the Apache Struts development-mode debug servlet exposed and unauthenticated at /adminui/debug"
rows = [
 ("4e5211ea61","ok",AD,"Incorrect Authorization (CWE-863) | Arbitrary code execution | Critical | 10.0 | CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:H | CVE-2025-54253; Rapid7: CVSS 10.0, CISA KEV, exploited in the wild"),
 ("b899512023","ok",AD,"Adobe Experience Manager(AEM) Forms on JEE | 6.5.0-0108 | All | 1 | Update Instructions; KEV row CVE-2025-54253 added 2025-10-15; Rapid7 module added 2026-12-04"),
 ("b46285d179","ok",AD,"Bulletin APSB25-82 | August 5, 2025 | 1; KEV dateAdded 2025-10-15 (about 10 weeks later); Rapid7 and KEV name no actor or victim"),
 ("9b14807623","F4",KEV,"Adobe bulletin dated August 5, 2025 (16 months before 2026-12-04); KEV dateAdded 2025-10-15 (13.6 months). Summary says 'fourteen-month-old exploited flaw', matching neither date cleanly"),
 ("50068ebd2c","ok",AD,"6.5.23.0 and earlier -> 6.5.0-0108; KEV dateAdded 2025-10-15; Rapid7 paths /adminui/debug and /lc/adminui/debug (action window issue raised as F18 finding)"),
 ("b09d9dd2cc","ok",AD,"CVE-2025-54253 10.0 PR:N; 6.5.23.0 and earlier; 6.5.0-0108 priority 1; customer care for 6.4, 6.3 and 6.2; Adobe: publicly available proof-of-concept; KEV added 2025-10-15"),
 ("b5b37c564a","ok",AD,"XXE (CWE-611) | Arbitrary file system read | Critical | 8.6 | CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:N/A:N | CVE-2025-54254; cisa-kev recipe: CVE-2025-54254 not in KEV"),
 ("f01e28347b","ok",R7,"Adds an exploit module for CVE-2025-54253 (CVSS 10.0, CISA KEV, exploited in the wild). ... debug servlet exposed and unauthenticated at /adminui/debug (and /lc/adminui/debug). datePublished 2026-12-04"),
 ("4c685e0a53","ok",KEV,"CVE-2025-54253 ... dateAdded 2025-10-15; shortDescription 'unspecified vulnerability that allows for arbitrary code execution'; no actor or victim named"),
 ("62787b9a27","ok",AD,"Incorrect Authorization (CWE-863) | Arbitrary code execution | Critical | 10.0 | CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:H | CVE-2025-54253; Date Published August 5, 2025"),
 ("2209a2ebf7","ok",AD,"6.5.23.0 and earlier | All; 6.5.0-0108 | Priority 1; Please contact Adobe customer care for assistance with AEM versions 6.4, 6.3 and 6.2."),
 ("fec51edeec","ok",AD,"Adobe is aware that CVE-2025-54253 and CVE-2025-54254 have a publicly available proof-of-concept. XXE | Arbitrary file system read | 8.6 | CVE-2025-54254"),
 ("cc8a9781fa","ok",KEV,"KEV catalogVersion 2026.12.04; CVE-2025-54253 dateAdded 2025-10-15; cisa-kev recipe: CVE-2025-54254 not in KEV; bulletin 2025-08-05"),
 ("e6031517cb","ok",AD,"Affected: AEM Forms on JEE 6.5.23.0 and earlier; fix 6.5.0-0108; Rapid7: debug servlet exposed and unauthenticated at /adminui/debug"),
 ("d9fcbe1a21","ok",AD,"recommends users update their installation to the newest version: ... AEM Forms on JEE | 6.5.0-0108 | All | 1; contact Adobe customer care for 6.4, 6.3 and 6.2"),
 ("b88a80de17","ok",AD,"Affected Product Versions table lists a single row: Adobe Experience Manager (AEM) Forms on JEE | 6.5.23.0 and earlier | All; no page gives exposure counts"),
 ("7831b0e3a9","ok",R7,"unauthenticated at /adminui/debug (and /lc/adminui/debug); post-exploitation hunt is labelled in the entry as inference from code-execution impact"),
 ("44bafee089","ok",KEV,"CVE-2025-54253 dateAdded 2025-10-15 (KEV); entry labels the reasoning as derived"),
 ("2dc51b58a3","ok",R7,"entry labels the interim control as following from the mechanism with no source; Rapid7: debug servlet exposed and unauthenticated"),
 ("125d473b39","ok",R7,"entry labels the credential-exposure advice as reasoning from code-execution impact, not a reported finding; Rapid7: exploited in the wild"),
 ("18b354b5d6","ok",CI,"Base 9.8 CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H; Cisco Catalyst SD-WAN Manager API Authentication Bypass Vulnerability"),
 ("d641cbe519","ok",R7,"Description: Adds a module for CVE-2026-76504 in Cisco Catalyst SD-WAN Manager. Cisco: There are no workarounds; first fixed release per train; In September 2026, the Cisco PSIRT became aware of active exploitation"),
 ("beec2961ba","F13",CI,"CISA alert says only: 'based on evidence of active exploitation' and names no source; NCSC post repeats 'the Cisco PSIRT became aware'; VulnCheck: 'reproduced the vulnerability' and 'The decompiled login() method'"),
 ("5270a5da32","ok",CI,"Cisco: regardless of system configuration; Version 1.1 2026-OCT-02 Live Protect; 'only temporary partial protection'; KEV 2026-09-30; NCSC post 13021 published 2026-09-30; Rapid7 module line"),
 ("920d0ca46c","ok",CI,"Base 9.8; 20.9 20.9.10.1 20.12 20.12.8.2 20.15 20.15.6.1 20.18 20.18.4.1 26.1 26.1.2.1 26.2 26.2.1; Cloud (Cisco Managed) Release 20.15.605; Rapid7 module for CVE-2026-76504"),
 ("8c378ee9a8","ok",R7,"Path: linux/http/cisco_sdwan_manager_auth_bypass_rce; Description: Adds a module for CVE-2026-76504; intro: an authentication bypass leading to remote code execution"),
 ("781ef2ca3d","ok",R7,"This release includes six Emergent Threat Response (ETR) modules covering actively exploited vulnerabilities across Cisco, Atlassian, and Zimbra products; third Cisco module targets SD-WAN Manager"),
 ("129bc6ba38","ok",R7,"Description: Adds a module for CVE-2026-76504 in Cisco Catalyst SD-WAN Manager. (single line; no versions or prerequisites on the page)"),
 ("78cc453924","ok",R7,"The third Cisco module targets Cisco Catalyst SD-WAN Manager via CVE-2026-76504, an authentication bypass leading to remote code execution. datePublished 2026-12-04"),
]
lines = ["claims:"]
for cid, v, url, p in rows:
    p = p[:200]
    lines.append("  - claim_id: " + cid)
    lines.append("    verdict: " + v)
    lines.append("    source_url: " + json.dumps(url))
    lines.append("    passage: " + json.dumps(p))
open("/home/user/ctipilot/work/2026-12-05T0355Z-intel/verification.iter1.s2.claims.yaml","w").write("\n".join(lines)+"\n")

AEM="2026-12-05/cve-2025-54253-adobe-experience-manager-forms-on-jee"
CIS="2026-10-02/cve-2026-76504-cisco-catalyst-sd-wan-manager-auth-bypass-kev"
findings = [
 {"code":"F9","category":"surface-contradiction","class":"exploitation","entry":AEM,
  "url_or_quote":"The same bulletin says Adobe knew of a public proof of concept for CVE-2025-54253 and for CVE-2025-54254",
  "summary":"The Adobe page cited for the proof of concept (https://helpx.adobe.com/security/products/aem-forms/apsb25-82.html, 'Last updated on Oct 16, 2025', one day after CISA's listing) continues in the next sentence: 'Adobe is not aware of these issues being exploited in the wild.' The entry cites that bulletin for the PoC sentence, shows a headline and cves status of exploited, and never tells the reader that the vendor's bulletin still says no exploitation is known. Add one clause that Adobe's bulletin still says it is not aware of exploitation and that the exploited status rests on CISA's listing (Rapid7 repeats it)."},
 {"code":"F18","category":"action-item-discipline","class":"actions","entry":AEM,
  "url_or_quote":"search their web access logs back to 2025-10-15 for requests to /adminui/debug and /lc/adminui/debug from anything but administrator hosts, because CISA has listed the flaw as exploited since that date",
  "summary":"The hunt window starts at the KEV dateAdded (2025-10-15), which is when CISA listed the flaw, not when exploitation began. Adobe's bulletin of 2025-08-05 already states a publicly available proof-of-concept, and the entry's own Detection line says 'A server that was reachable before it was updated cannot be cleared by the update'. A window opening ten weeks after the bulletin leaves a gap. Set the window to the bulletin date 2025-08-05 or the log retention limit. The log-search half also restates the body's Detection line."},
 {"code":"F4","category":"hallucinated-fact","class":"date","entry":AEM,"claim_id":"9b14807623",
  "url_or_quote":"makes a fourteen-month-old exploited flaw trivially repeatable",
  "summary":"(low confidence) Derived age does not match either cited date cleanly: Adobe's bulletin is dated August 5, 2025 (about sixteen months before the 2026-12-04 wrap-up) and the KEV dateAdded is 2025-10-15 (about thirteen and a half months). State the date instead ('listed as exploited since 2025-10-15') or use 'sixteen-month-old' with the bulletin date."},
 {"code":"F11","category":"editorial-advisory","class":"scope","entry":AEM,
  "url_or_quote":"the module makes a fourteen-month-old exploited flaw trivially repeatable without showing who is using it",
  "summary":"'trivially repeatable' is the composer's characterisation: no cited page says the exploit is trivial (Rapid7 says only 'exposed and unauthenticated'). Drop 'trivially' or say 'automates' as the action line does."},
 {"code":"F13","category":"analytical-link-as-fact","class":"attribution","entry":CIS,"claim_id":"beec2961ba",
  "url_or_quote":"CISA's KEV listing and NCSC Switzerland's advisory act on it and are not independent observations",
  "summary":"(low confidence) NCSC's post does restate 'the Cisco PSIRT became aware of active exploitation', but CISA's alert (https://www.cisa.gov/news-events/alerts/2026/09/30/cisa-adds-one-known-exploited-vulnerability-catalog) says only 'based on evidence of active exploitation' and names no source, so that CISA acted on Cisco's statement is an inference. Reword to say CISA's listing names no source of its evidence and is not an independent observation the entry can show. The clause predates this fire except its closing Rapid7 sentence, which is right."},
]
out=[]
for f in findings:
    first=True
    for k,v in f.items():
        out.append(("- " if first else "  ") + k + ": " + json.dumps(v))
        first=False
open("/home/user/ctipilot/work/2026-12-05T0355Z-intel/verification.iter1.s2.findings.yaml","w").write("\n".join(out)+"\n")

notes = {
 "model": "Sonnet 5.5 (`claude-sonnet-5-5`)",
 "deltas": [],
 "coverage": "no missed angle found in shard s2 scope; whole-run checks 19 and 20 belong to shard s1",
 "retro": ["The claim passages for derived and frontmatter claims often point at the wrong page (KEV feed for Detection lines), so every claim still needed a page-level read.",
           "The Cisco entry's other cited pages (Cisco advisory, VulnCheck, NCSC) were not in the scope pages block; adding them for rewritten frontmatter claims would save lookups.",
           "none further"],
 "telemetry": "webfetch_calls=0 websearch_calls=1 bridge_fetches=0 urls_checked=9",
}
nl=["model: "+json.dumps(notes["model"]),"deltas: []","coverage: "+json.dumps(notes["coverage"]),"retro:"]
nl+=["  - "+json.dumps(x) for x in notes["retro"]]
nl+=["telemetry: "+json.dumps(notes["telemetry"])]
open("/home/user/ctipilot/work/2026-12-05T0355Z-intel/verification.iter1.s2.notes.yaml","w").write("\n".join(nl)+"\n")
