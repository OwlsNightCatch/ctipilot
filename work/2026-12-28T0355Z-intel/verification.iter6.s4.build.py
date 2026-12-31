import yaml, pathlib
W = pathlib.Path('/home/user/ctipilot/work/2026-12-28T0355Z-intel')
Q = W/'quote-bodies'
H='https://www.huntress.com/blog/halo2shell-halopsa'
S='https://status.haloservicesolutions.com/pages/incident/63ef45da7ee94905308a1a4a/6b318584f2a4d403d2308306'
T='https://thehackernews.com/2026/12/halo-takes-its-entire-hosted-psa.html'
F='https://fieldeffect.com/blog/halo2shell-could-compromise-windows-servers'
D='https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-01/'
D8='https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2025-08-01/'
C='https://www.cisa.gov/news-events/alerts/2026/11/25/cisa-adds-10-known-exploited-vulnerabilities-catalog'
files={H:'4f55a5869a0faa39',S:'8b7042846a261dc7',T:'e0e651f89c24770b',F:'233b56f4427a7323',D:'97d5efbb5c62c556',D8:'7e19d1b40623230c',C:'b368c84bce94ed6c'}
rows=[
('1b0b5f4d45',H,"Halo2Shell moves from an anonymous web request to code execution as `NT AUTHORITY\\SYSTEM`, with no login, API key or admin session needed."),
('fd45f7ace3',H,"**Take HaloPSA offline.** Stop the Halo site and its services, and block access from both the internet and your internal network."),
('0cfe0a365c',H,"combine the researcher's description with Huntress's static analysis of the published code; we have not yet run the POC in a lab."),
('12492e0489',T,"No fixed build for self-hosted servers had been named in the vendor's public updates at the time of writing."),
('a59849efe6',F,"Verify that the rules actively block requests rather than only logging them, and that variations in URL capitalization cannot bypass enforcement."),
('b904847ed7',H,"From a clean machine, rotate every password, API key and secret stored in HaloPSA, including Microsoft 365, RMM, and other integrations."),
('1462595b23',H,"On December 27, 2026, an independent researcher publicly disclosed an exploit chain for HaloPSA"),
('d6353872fd',H,"6. **Escalation to** `SYSTEM`**.** The exploit abuses the IIS app pool's `SeImpersonatePrivilege` to escalate to `SYSTEM`, then opens a reverse shell."),
('f1193f95bc',S,"We are also in the process of making the web app files available for on-premise customers."),
('aa66fc912d',T,"Security firm Huntress puts the release at about 20:35 UTC yesterday, on GitHub, and says no CVE identifier has been assigned."),
('eae00a8454',H,"As of this writing, Huntress has not observed exploitation of Halo2Shell in our partners' environments."),
('d09d35f80c',F,"Halo has not published a complete list of affected versions"),
('61e166b49d',T,"Bales reported reaching SYSTEM privileges in testing against HaloPSA 2.250.112. That last step depends on the server's database permissions, writable attachment storage"),
('7f4ec3699a',H,"it holds their contact details, device inventory, support history and, often, the credentials used to manage their environment."),
('ea5b29b68a',H,"These indicators come from static analysis of the published exploit code. None have been observed in the wild."),
('96b5e07db0',H,"Treat unexpected password resets, payment changes or software installs that arrive through your provider's ticketing email with caution, and confirm them by phone"),
('5343d88773',H,"A caller-supplied `sqllookup` runs attacker-controlled SQL as the IIS app pool's database login, giving read and write access to the HaloPSA database."),
('e9733c8ee5',S,"We have reviewed our WAF logs multiple times and there is no evidence of breach."),
('7d0ac1c9eb',H,"or an anonymous `POST /api/Tickets` followed by `POST /api/EmailTemplate/preview`."),
('e10fe789d4',H,"Start with API applications you didn't create (especially `HALOPSA-OP-*`), administrator passwords that changed"),
('06a35fff71',H,"`w3wp.exe > wkhtmltoimage.exe > cmd.exe > powershell.exe` | Process tree on a compromised HaloPSA server"),
('eb1afaf0c1',H,"The earlier stages (database access, the admin API key and the password reset) do not start processes, so endpoint telemetry can't rule them out"),
('7afd08b0cb',H,"HaloPSA renders the preview with its bundled `wkhtmltoimage.exe`, and the payload gets the renderer to launch `cmd.exe` and a staged PowerShell script."),
('3c1ed830e0',H,"HaloPSA is a ticketing and professional services automation (PSA) platform that managed service providers (MSPs) and internal IT teams use"),
('b7a536f932',D8,"[CVE-2025-41451](https://www.cve.org/cverecord?id=CVE-2025-41451)\nBase Score: 8.7 (HIGH)"),
('e008886859',D,"This vulnerability bas been fixed in Danfoss AK-SM 8xxA Series software version 5.5.2."),
('0b4663e7ca',D,"Danfoss AK-SM 8xxA - version 5.4.0 and earlier"),
('06138b0b4e',D,"Authentication is not required to exploit this vulnerability."),
('31673fa139',D,"- This vulnerability bas been fixed in Danfoss AK-SM 8xxA Series software version 5.5.2."),
('57ccc6f8c7',C,"CISA has added 10 new vulnerabilities to its [<u>Known Exploited Vulnerabilities (KEV) Catalog</u>]"),
('3f0ebf39d9',D,"avoiding Internet exposure of all units on public IP"),
('de84cf4baf',D,"- 22 December,2026: Update"),
('8283bbd9e6',D,"Further, we will remove the option that customers can disable the product Strict mode."),
('fb9ec95319',D,"Follow the instructions provided in the product\u2019s manual, avoiding Internet exposure of all units on public IP"),
]
for cid,u,p in rows:
    body=(Q/(files[u]+'.extract.txt')).read_text()
    if p not in body: print('NOT VERBATIM',cid,p[:80])
    if len(p)>200: print('LONG',cid,len(p))
claims={'claims':[{'claim_id':c,'verdict':'ok','source_url':u,'passage':p} for c,u,p in rows]}
(W/'verification.iter6.s4.claims.yaml').write_text(yaml.safe_dump(claims,sort_keys=False,allow_unicode=True,width=1000))
E1='2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated'
E2='2026-08-28/claroty-danfoss-ak-sm-800a-code-of-the-day-rce'
findings=[
{'code':'F8','category':'needs-more-research','class':'actions','entry':E1,
 'url_or_quote':'IIS logs: an anonymous `POST /api/Tickets`, then `POST /api/EmailTemplate/preview`. / actions[1]: "anonymous POSTs to /api/Tickets, above all one followed by POST /api/EmailTemplate/preview"',
 'summary':'The hunt misses the second vulnerable endpoint. Halo\'s status page (10:19 PM UTC, 27 Dec) says "A second endpoint with the same vulnerability has been identified" and its WAF rules add "/api/kbarticle/vote"; Huntress lists "POST /api/kbarticle/vote with extra_actions or sqllookup in the body" as a possible alternative entry point. The entry blocks that path in actions[0] but neither the Detection bullet nor the actions[1] compromise check looks for it, so a server hit there passes the check. Fix: add anonymous POSTs to /api/kbarticle/vote to both, saying Halo names it as the second endpoint. If words allow, the compromise check can also name the persistence places Field Effect lists ("Windows services, scheduled tasks, and local accounts"), which survive an upgrade.'},
{'code':'F11','category':'editorial-advisory','entry':E1,
 'url_or_quote':'"snapshot it and copy the IIS logs before patching" (actions[1])',
 'summary':'Huntress says "Snapshot the server and copy the IIS logs before you reboot, patch or clean up. The exploit deletes its own files." The action keeps only "patching"; write "before rebooting, patching or cleaning up".'},
{'code':'F11','category':'editorial-advisory','entry':E1,
 'url_or_quote':'"confirm unexpected password or payment requests from its ticket email by phone"',
 'summary':'Huntress names "unexpected password resets, payment changes or software installs"; software installs, the riskiest of the three, is dropped. Add "software install" to the takeaway.'},
{'code':'F11','category':'editorial-advisory','entry':E2,
 'url_or_quote':'"The advisory also lists setting units to Strict mode as a mitigation, and Danfoss will remove the option to disable it"',
 'summary':'The sentence changes no task (upgrade and keep off the internet) and reads as if Strict mode protects an unpatched unit. Midnight Blue (https://www.midnightblue.nl/blog/multiple-rce-danfoss-aksm800a, read fresh; cited by the referenced 2026-10-13 entry) says "the session control mechanism itself also has at least one trivial pre-authentication memory corruption vulnerability" and that a working proof-of-concept was developed. Cut the sentence (the record summary then matches the section), or say Strict mode alone does not protect 5.4.0 and earlier.'},
{'code':'F11','category':'editorial-advisory','entry':E2,
 'url_or_quote':'"Upgrade to 5.5.2 or later; keep the management interface off the public internet." (section 2026-12-28)',
 'summary':'Third statement of the same advice, after actions[0] and the Defender takeaway. Cut the closing sentence of the section.'},
]
(W/'verification.iter6.s4.findings.yaml').write_text(yaml.safe_dump(findings,sort_keys=False,allow_unicode=True,width=1000))
notes={'model':'Sonnet 5.6 (`claude-sonnet-5-6`)',
'coverage':'no missed angle found in this shard (whole-run checks 19 and 20 belong to s1)',
'retro':['The sibling Danfoss entry (2026-10-13) is the only place the Strict-mode counter-evidence lives; the scope file does not point to it, so it took an extra store grep and a fresh Midnight Blue read.',
         'A scope row for the omitted second-endpoint fact could not exist; reading the Halo status page whole was cheaper than grepping it per claim.',
         'none further'],
'telemetry':'webfetch_calls=0 websearch_calls=1 bridge_fetches=5 urls_checked=9'}
(W/'verification.iter6.s4.notes.yaml').write_text(yaml.safe_dump(notes,sort_keys=False,allow_unicode=True,width=1000))
print('rows',len(rows))
