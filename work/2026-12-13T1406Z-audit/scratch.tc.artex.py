import json
M1021="https://www.microsoft.com/en-us/security/blog/2026/10/21/storm-0940-uses-artex-agentic-ai-connectwise-supply-chain-compromise/"
EX="https://expel.com/blog/storm-0940-artex-attacks-connectwise-app-abuse-and-okta-sign-ups/"
CS="https://www.crowdstrike.com/en-us/blog/unknown-threat-actor-uses-artex-to-target-south-korean-finance/"
RF="https://www.recordedfuture.com/blog/tag-217-artex-south-korean-banks"
WZ="https://www.wiz.io/blog/artex-in-the-wild-storm-0940-expands-targeting-of-it-and-software-vendors"
WI="https://www.wiz.io/blog/agentic-offensive-frameworks-intent-ids-artex-cairn"
WH="https://www.wiz.io/blog/agentic-attacks-artex-offensive-ai-frameworks"
YN="https://www.yna.co.kr/view/AKR20261026075100004"
BC="https://www.bleepingcomputer.com/news/security/former-pentester-used-artex-ai-to-steal-82-million-data-records/"
GT="https://cloud.google.com/blog/topics/threat-intelligence/artex-and-friends-enter-agentic-offensive-frameworks"
MB="https://macaubusiness.com/threatbook-launches-ai-powered-pentest-aggregator-redagents/"
M1106="https://www.microsoft.com/en-us/security/blog/2026/11/06/artex-abuse-expands-as-cybercriminals-target-financial-sector/"
CP="https://research.checkpoint.com/2026/hacking-on-autopilot-inside-artex-cybercrime-campaigns/"
CE="https://cert.europa.eu/blog/from-penetration-testing-to-cyber-threat-beware-of-artex"
NW="https://www.netzwoche.ch/news/2026-11-02/wie-it-lieferketten-und-insider-zur-gefahr-werden-koennen"
FBI="https://www.ic3.gov/CSA/2026/261113.pdf"
EC="https://audiovisual.ec.europa.eu/en/media/video/I-298222"
PO="https://www.politico.eu/newsletter/brussels-playbook/cyberattack-hits-the-commission/"
CN="https://cybersecuritynews.com/european-commission-cyberattack/"
M1125="https://www.microsoft.com/en-us/security/blog/2026/11/25/what-defenders-need-to-know-artex-agentic-ai-framework-threat-actors-abuse/"
M1029="https://www.microsoft.com/en-us/security/blog/2026/10/29/tracking-ai-adoption-in-north-korean-threat-actor-tradecraft/"
TR="https://therecord.media/microsoft-china-salt-typhoon-using-artex-ai-tool"
NG="https://www.nextgov.com/cybersecurity/2026/11/cia-odni-unclassified-intelligence-system-hacked/417438/"
HB="https://huntback.io/blog/ai-pentest-console-south-korean-university-global-admin"
DV="https://csirt.divd.nl/downloads/DIVD-2026-00014/DIVD-2026-00014-forensics-report.pdf"
GN="https://gulfnews.com/world/americas/china-linked-hackers-used-ai-to-breach-us-government-agencies-reports-1.500771999"
TN="https://thenextweb.com/news/artex-hackers-china-cia-fbi-breaches-nyt"
SC="https://spycloud.com/blog/artex-analysis-ai-driven-intrusion-and-targeting/"
rows=[
("7f455b321f","ok",M1021,"As early as September 2026, Storm-0940, a China-state aligned actor, used ... ARTEX ... hundreds of organizations; multiple instances ... privileged access ... less than 3 hours; ARTEX open-source multi-agent LLM system"),
("fecf6508e8","ok",FBI,"FLASH 13 Nov 2026: a variety of malicious cyber actors have used ARTEX ... financial services, government ...; MS 11/25: Storm-0940, Storm-3358, Onyx Sleet, Pearl Sleet, Crystal Typhoon, Salt Typhoon (six); headline 102 chars"),
("f2c0dfa905","F4",WZ,"(low confidence) sourcing_note says Wiz 'states the overlap without naming how it was established', but Wiz's IOC table lists 144.172.64.60/.99/.128 each labelled 'Microsoft attributes to Storm-0940'; other clauses of the note hold (GTIG intro vs observations, Check Point, FBI table)"),
("15fb454f94","ok",M1021,"summary matches pages: MS 10/21, GTIG (page dated Oct 30 visible, first_published 2026-10-31T02:10Z: timezone), CrowdStrike/RF, BC, MS 11/06, CP, CERT-EU, FBI 13 Nov, MS 11/25 six actors, ThreatBook ARTEX Pro, Wiz intent IDs, Huntback"),
("9bd6ee185f","ok",EX,"Review accounts created since October 13, 2026, and any Okta Verify enrollments on them (Expel step 3); derived from Expel mechanics, concrete"),
("2a9dd924d7","ok",M1021,"event_date 2026-10-21 = MS primary publication; techniques all active, each supported by FBI/MS/Expel/Huntback/SpyCloud tables or body (T1219 WISP/vshell/AdaptixC2, T1213.003 Bitbucket); B/2 multi-source; notable fits"),
("2843aa42af","ok",M1021,"Storm-0940 is a China-state aligned actor ... active since 2021; ... government ... military ...; ARTEX ... autonomous penetration test from reconnaissance through data exfiltration with little needed human interaction"),
("6173e69dcc","ok",M1021,"Storm-0940's use of ARTEX accelerated the speed of compromised application abuse to authenticate to Microsoft 365 customer environments through applications that had already been granted access; the time ... less than 3 hours"),
("952b6bcd7c","ok",EX,"from October 13, 2026 ... no ConnectWise app involved ... five accounts ... Okta Verify on three of them, each within about a minute ... password spray ... which Okta ThreatInsight blocked"),
("de2abe4719","ok",EX,"The shared IP is our only link to Storm-0940, and this activity alone doesn't prove ARTEX was used."),
("34c0078340","ok",CS,"campaign active from late September to early October 2026 against South Korean financial organizations (CrowdStrike); RF: threat actor tracked as TAG-217; RF meta published-date 2026-10-16"),
("1e189c9a9a","ok",WZ,"Wiz Research is tracking an ARTEX-using actor, overlapping with Storm-0940 ... identity providers (Okta, Entra, Cognito) and abuse of Microsoft 365 integrations; Although most of these attempts failed; None of the individual techniques observed are novel"),
("d28d3dff91","ok",M1021,"ARTEX accelerated compromised application abuse ... through applications that had already been granted access"),
("6bc2bb6c95","ok",WZ,"Password-spray corporate Okta and Entra ID environments; hitting both Entra and Okta"),
("3e4cb8a63a","ok",EX,"Am I at risk if I never used ConnectWise? Possibly. The target set is wider than ConnectWise customers ... Okta self-service registration"),
("37d7bf18b2","ok",EX,"Flag secrets or certificates added to any app ... plus any app assigning itself Global Admin; New self-registered accounts that quickly enroll Okta Verify and start SSO sign-ins match what we saw"),
("297a697100","ok",EX,"Microsoft Graph directory reads leave no Entra audit record, and Graph activity logs only capture them if they were already turned on."),
("a8b75c9ffb","ok",WZ,"source maps/OpenAPI ... minutes after first contact; internal API routes called by name; unique user-agent per burst; median gap strictly one second"),
("f6f9309b2d","ok",WI,"ARTEX single BIGSERIAL, never resets by default; Cairn i%03d, resets per project; role session names, SSM command comments, tags, Azure resource names; pair i<N> with an anchor"),
("3d3eb8516a","ok",EX,"Python-urllib/3.12, python-requests, and curl match common legitimate tools ... ConnectWise Cloud Management apps call Graph with kiota-dotnet, so a Python user agent on one of those apps is the anomaly"),
("3bfeb9afda","ok",EX,"ARTEX isn't a vulnerability, so there's nothing to patch. It speeds up familiar techniques ... remove secrets; review self-registered Okta accounts since Oct 13; MS: restrict app permissions, alert on credential additions/role assignment"),
("be0ca9831d","ok",WZ,"Throughout October 2026 ... Okta, Entra, Cognito ... Microsoft 365 integrations; most of these attempts failed; chaining/adaptation/scrutinized Microsoft OAuth flows list"),
("a88f89c6d6","ok",WZ,"fabricated authorization codes; unsigned JWTs ... more than 60 variations of SSO routes ... in just two minutes; bursts 20 to 60 minutes; unique user agent per burst; median gap one second"),
("d81618e283","ok",WZ,"Steps were chained automatically; Adaptation was automatic (rate-limiting, IP blocked); a human attacker of this skill level is unlikely to ... test generic payloads on the heavily scrutinized Microsoft OAuth flows"),
("ff80356130","ok",YN,"총책 A씨(32)를 지난 23일 ... 구속 송치 ... 일당 6명 불구속; 820만건; 90여곳; 작년 9월부터; 협박 이메일; 학원·병원·골프장·대학교·대기업 계열사 (announced 26일)"),
("186bac2b43","ok",BC,"In 38 of the incidents, the threat actor demanded ransom payments of 360 million won ($270,000); same autonomous framework used against South Korean banks; adopted AI utilities in late August 2026"),
("a11db9ae2a","ok",YN,"피해 업체 중 AI를 활용해 해킹한 곳은 60곳으로 집계됐다; 'AI 자율 침투 테스트 시스템' used in recent financial-sector leaks (ARTEX not named by Yonhap)"),
("0f00324a5a","ok",BC,"police told local media that AI has lowered the barrier to entry; 'first case of arrest of a suspect in Korea ... exploited generative AI'; no encryption/ransomware mention in page"),
("ed530b6e90","ok",NW,"Bisher sei dem BACS kein Fall gemeldet worden, bei dem autonome KI-Agenten jemanden gehackt hätten; no cited page names a Swiss victim (grep Swiss/Schweiz on cited ARTEX pages: none)"),
("a9f4cfa2e0","ok",GT,"Since late August 2026, we have observed threat actors actively operating ... ARTEX, PentAGI, CAIRN and other potentially custom harnesses ... lateral movement, database exploitation, exfiltration preparation"),
("0723ddc06c","ok",GT,"ARTEX has been adopted ... financially motivated extortion groups and suspected cyber espionage ...; Wiz ... UNC7228 ... overlaps ... STORM-0940 ... back to at least August 2026; organizations across government, technology, chemicals and materials, and manufacturing sectors in the US"),
("e17b199b88","ok",GT,"original repository was taken down by its creator in October 2026 due to widespread threat actor abuse ... community forks, ... a commercial version dubbed ARTEX PRO"),
("d4b46ffeda","ok",MB,"Artex Pro (Enterprise Edition). An extension of Artex (Open-Source Edition) ... developed as a personal project, by the product lead of RedAgents"),
("3af75710e2","ok",GT,"bursts of roughly 2 to 25 seconds; rapid, iterative trial-and-error; MySQL general_log_file set to .jsp path then SELECT '<% ... %>'; somewhat-incremental file names; jsp webshells executed cleanly"),
("83ea767f1f","ok",GT,"In several cases, adversaries provided ARTEX with compromised credentials ... and instructed the framework to execute subsequent stages"),
("528136cc9b","ok",M1106,"Storm-3358 ... Cambodia-based intrusion cluster that primarily targets financial organizations in Southeast Asia, in addition to a smaller number of large financial organizations globally; In October 2026 began"),
("f1c1b0efa2","ok",M1106,"ARTEX in combination with conventional automated tools ... anonymous file upload and server-side request forgery (SSRF) ... WISP, vshell, and AdaptixC2 RATs; netcat and curl"),
("8bbcf1092e","ok",M1106,"wide variety of requests in a brief time ... Nmap, curl, wget, Python HTTP clients, Norma SDK WebFetch, headless Chromium through Playwright ... which will quickly change them"),
("706173540a","ok",M1106,"In Microsoft's testing, these controls helped reduce the attack traffic reaching real assets (honeypots, decoys, tarpits, fake wins; no figures)"),
("81eb769ae6","ok",CP,"2,557 systems hosting or having hosted ARTEX panels, 1,608 live and publicly available; 10 instances ... expose the full ARTEX database; Threat actors barely interacted with their agent fleets"),
("d7ff1b01b2","ok",CP,"Hardcoded administrator passwords in SPA JavaScript bundles; Missing authentication on Web APIs; command injection; IDOR; Weak administrative credentials; SSTI"),
("a16c027260","ok",CP,"exclusively ... opportunistic, financially motivated cybercrime; iOS code-signing certificates, cryptocurrency, gaming accounts (Honor of Kings)"),
("2feae7535e","ok",CP,"Storm-3358 appears nowhere on the Check Point page (grep Storm-3358/Cambodia: 0 hits)"),
("dc9983f446","ok",CE,"several threat actors around the world used ARTEX; AI-driven activities against its constituency ... highly likely involved ARTEX; will likely accelerate adoption; independent forks; T1595, T1588.002, T1190"),
("884abe9aca","ok",CE,"Retain all findings, including non-severe ones, in the remediation cycle to prevent AI-enabled tooling from chaining minor misconfigurations into higher-impact attack paths"),
("607bcd5af5","ok",NW,"Roman Hüssy, Co-Head GovCERT beim BACS ... Bisher sei dem BACS kein Fall gemeldet worden, bei dem autonome KI-Agenten jemanden gehackt hätten; KI mache das Angreifen einfacher und Angriffe überzeugender (Gohack26, Zürich, 29-30 Oct)"),
("f7c25c3f95","ok",FBI,"Since at least August 2026, a variety of malicious cyber actors ... financial services, government, technology, defense, semiconductor, energy, healthcare, manufacturing, telecommunications, and legal industries ... privileged access in under three hours"),
("74ddb38116","ok",FBI,"made the repository unavailable on October 8, 2026; forks, localized variations, archived copies, and a commercial version (ARTEX PRO); over 1,600 publicly exposed ARTEX console instances"),
("3d13ebb6d9","ok",FBI,"ARTEX excels at identifying and exploiting peripheral systems receiving less security attention ... partner and supplier portals, mobile backends, employee applications, sales-support systems, legacy services, third-party integrations"),
("26d050bc1f","ok",FBI,"Mass blob reads; Deployed custom boot scripts via EC2 instances; Created new 100GB volumes; command output to rotating webhook.site endpoints; residential proxy, Tor, Chisel, SoftEther"),
("e0d30807e0","ok",FBI,"Outbound connections to LLM API endpoints; sequential enumeration against login/search endpoints; ARM deployment validation dry-runs; DryRun flags; sub-second test blob write/delete; Entra audit credential additions; *.aspx or *.jsp in unexpected paths"),
("1c76ae2b77","ok",FBI,"Review activity starting from at least October 1, 2026, for ConnectWise-related activity; do not delete enterprise applications as first response (preserve configuration and evidence)"),
("a3da8004db","ok",FBI,"13 NOVEMBER 2026 FLASH Number FLASH-2026-1113-001; TLP:CLEAR; Threat Overview of ARTEX"),
("f48518ae5f","ok",FBI,"FBI table of observed activity by ATT&CK tactic (initial access ... exfiltration prep, C2)"),
("2038eb9be9","ok",FBI,"Exploited unsigned SAML assertions; XXE; SSRF; anonymous file upload; Hardcoded administrator passwords in SPA JavaScript bundles; Used stolen VPN configurations and leaked credentials; cross-account cloud trust; compromised third-party vendor credentials via B2B federation"),
("c96534d289","ok",FBI,"Deployed JSP and PHP web shells (including via MySQL log poisoning); Abused Kudu administrative APIs to execute arbitrary commands; Added credentials to existing OAuth applications"),
("bb30023d6e","ok",FBI,"Kerberoasting; DCSync to steal domain krbtgt key; resource-based constrained delegation; Queried cloud metadata service via XXE; PowerShell enumeration, over 110,000 AD objects; Read LAPS passwords; endpoint sensor coverage; Pass-the-Ticket, WinRM, Kerberos relay, Pass-the-Hash (blocked by endpoint protection)"),
("9a2addaa24","ok",FBI,"Inventory all internet-facing applications; restrict Kudu/SCM, cloud admin, hypervisors, backup platforms; Disable basic publishing authentication where not required; review by application ID; do not delete enterprise applications"),
("9f3783e95e","ok",EC,"incident was detected on the 22nd of October and confirmed ... on the 26th of October; temporarily took down several applications; most restored; no evidence of a data breach affecting Commission staff as a whole; not aware of any ransomware request; 'this was an AI generated cyber campaign'"),
("538bffd989","ok",PO,"CERT-EU, detected earlier this month that international hackers used ARTEX; Sysper ... and MyPMO ... Disruption has lasted over 10 days; Investigators are still trying to establish whether staff data was compromised"),
("d97e1561d5","ok",EC,"Commission declined attribution ('on the attribution, I will not go there') and names no tool; ARTEX named only in a journalist's question (line 67)"),
("a8252d37bd","ok",CN,"It also did not establish whether ARTEX helped them break in or was used only to look for weaknesses."),
("d1a7defcca","ok",EC,"Commission: detected 22 October; POLITICO official: CERT-EU 'detected earlier this month' (November) that hackers used ARTEX; no page reconciles them"),
("8c3d55485c","ok",M1021,"AI-accelerated ... compromised application abuse ... applications that had already been granted access"),
("498dc6e0e6","ok",WZ,"password spray ... hitting both Entra and Okta; targeted hundreds of users; primarily focused on accounts belonging to software engineers"),
("165414484a","ok",EX,"Expel saw Storm-0940 infrastructure hit a customer's Okta tenant ... self-registration; target set is wider than ConnectWise customers"),
("ffdd3690c1","ok",M1125,"As of November 2026, Microsoft Threat Intelligence has observed both state-sponsored and financially motivated threat actors such as Storm-0940, Storm-3358, Onyx Sleet, Pearl Sleet, Crystal Typhoon, and Salt Typhoon integrating ARTEX into their tooling"),
("9b8944fa3b","ok",M1029,"Since late October 2026, Microsoft Threat Intelligence has identified Onyx Sleet and Pearl Sleet leveraging open-source agentic AI penetration testing ARTEX ... human operators likely continue to direct intent and objectives"),
("f306e142c9","ok",TR,"Chinese state-backed groups Crystal Typhoon and Salt Typhoon have integrated Artex; MS 11/25 page names them only in the list and description (grep: 2 mentions each, no campaign detail)"),
("48b0bd25e1","ok",TR,"The New York Times and NextGov reported that Artex was allegedly used in attacks on the CIA, the National Geospatial-Intelligence Agency and the Office of the Director of National Intelligence"),
("cb3e06c42a","ok",NG,"ARTEX ... is believed to have been used in the breach; DCDC ... low-impact; It's unclear who carried it out or if any information was pilfered"),
("2b793daf61","ok",M1125,"In November 2026, the China-based cybersecurity company ThreatBook claimed ownership of ARTEX and began offering commercial access to 'ARTEX Pro'"),
("70c8fa2728","ok",MB,"Artex (Open-Source Edition) was officially converted to closed source on 8 October 2026 after being misused by attackers; Artex Pro an extension, personal project of the RedAgents product lead; PRNewswire Oct. 16, 2026; GTIG 'community forks, ... ARTEX PRO'"),
("0cfea0d594","ok",M1125,"virtually any large language model ... open-weight models ... abliterated; not necessarily constrained by any single provider's safety controls; pool function to switch models; does not introduce new attack techniques; no obfuscation by default"),
("d523458f7c","ok",M1125,"w3wp.exe, php-fpm, httpd/apache2, Java app servers starting shells; script files in web-accessible dirs incl. DB log file pointed at web dir; incrementing web shells; /etc/shadow, .env; 100 distinct paths/50 client errors per minute; 3+ apps in an hour, 7000215/7000222; app self-assigned Global Administrator; webhook/file-sharing egress; restrict outbound"),
("dd9afdc7b0","ok",M1125,"exclude build or automation servers that run shells under Java or Node.js; CMS updates also write script files; don't alert on default curl, Wget, Python HTTP clients, headless Chromium user agents alone"),
("fd2d580112","ok",M1125,"Service principal sign-ins are recorded separately from interactive user sign-ins; An empty result from a hunting query isn't proof that no access occurred if the underlying logs aren't collected"),
("f29ee6fe38","ok",WI,"ARTEX stores intents, facts, findings, hints, and digests ... single BIGSERIAL sequence ... never resets it by default; working directory, session name, prompt; Cairn zero-padded per type, resets per project"),
("592fddeba7","ok",WI,"AWS role session names, SSM command comments, KMS key descriptions and aliases, security-group names and rule descriptions; Azure run-command names, VM computer names, app registration names; denied calls: names survive in error messages"),
("91a0ba3ca7","ok",WI,"residential proxy rotation: Intent IDs cut across that noise; separates installations; a jump dwarfs the activity in your logs; Hits are useful tool markers and pacing clues, but not operator fingerprints; unrelated installations collide"),
("374eb5924e","ok",GT,"similar incremental numeric markers within dropped file names, created account names, their passwords and within email subjects; 'difficult to comment on the exact significance of these numbers'"),
("c61b7d901a","ok",WH,"ARTEX-Harvester ... distinctive boto3 build, incrementing Intent ID correlation cross-victim, proxy pool usage overlap; late October and mid-November 2026 ... more than a dozen organizations; multiple unrelated operators; Storm-0940: 0 hits on both Wiz posts"),
("43ecc19219","ok",HB,"single sign-on accepted a stored password hash; reset form that does not ask for the old password; resource owner password credentials grant ... involves no browser and no second factor; valid from 18:47:53 UTC on 16 November; 20 licensed student-style accounts; new Global Administrator"),
("071c99a0ee","ok",HB,"A Conditional Access policy that requires MFA for every user and blocks legacy and non-interactive password sign-ins would have stopped the token request; queries ... have not been run against a live workspace; page names no actor"),
("e35cc6275b","ok",DV,"attacker likely using the open-source agentic attack framework ARTEX; ARTEX makes use of 'intents', which are numeric job-IDs that are included in all input/output (report v1.5, 2026-11-24; breach 21-23 Sept 2026)"),
("90f18a6c7c","ok",WI,"Intent IDs (iNNNN) from agentic offensive frameworks like ARTEX and Cairn are leaking into victim logs"),
("58a71501a9","ok",HB,"A local administrator account the workers created is named after intent 1027; scheduled task nc673; C:\\i3811; South Korean university workspace"),
("cd504601a8","ok",GN,"Hackers linked to China are suspected of using an AI tool ... NYT reported, citing US officials; report linked suspected intrusions involving the FBI's National Crime Information Center and Agriculture Department systems to the use of ARTEX"),
("fe3a79f86d","ok",TN,"China-linked hackers using Artex also look likely to have hit the FBI's NCIC and the Agriculture Department, some officials and experts said; not clear how significant; AI most likely let the hackers carry out several intrusions in quick succession; embassy rejected"),
("22c5620813","ok",GN,"Investigators have yet to establish whether hackers obtained particularly sensitive information."),
("bc8af07de2","ok",SC,"victims we can confirm with high confidence include the US Department of Agriculture (USDA) (page revised 2026-12-09, content matches)"),
("58e0d626a2","ok",SC,"On October 29, 2026, a host egressing from the USDA address space ran a chisel tunnel client back to an ARTEX server ... six domain controllers ... 239 Kerberoast hashes for 89 accounts, plus two NetNTLMv2 responses and crackers ... Kubernetes client certificate ... agency BitBucket server"),
("06f22e1da3","ok",SC,"We do not attribute this activity to a named actor or country, although several observations fit ... China-nexus; the same activity runs from roughly 04:00 to 13:00 in Moscow, the logs cover only two days, and an agent can run unattended"),
("fbdc32d234","ok",WZ,"record 10-24 matches Wiz page: overlapping with Storm-0940; source maps then routes; unsigned JWT SSO probes; one-second median gap, unique user agent per burst"),
("9124a6b50f","ok",YN,"record 10-27 matches Yonhap/BC: leader referred 2026-10-23; 8.2 million records; 90+ organizations; 38 extorted; BC says ARTEX"),
("50bb26b709","ok",GT,"record 11-01 matches GTIG: ARTEX, PentAGI, CAIRN; extortion groups, PRC-nexus; UNC7228 overlapping Storm-0940; repo taken down; bursts 2-25 s; MySQL general-log"),
("84278d23a9","ok",M1106,"record 11-07 matches MS 11/06 and Check Point: Storm-3358 since October 2026; WISP, vshell, AdaptixC2; ten consoles; honeypots/decoys/tarpits/fake wins"),
("53248f22b2","ok",CE,"record 11-08 matches CERT-EU: highly likely involved ARTEX; public forks accelerate adoption; Netzwoche: no case reported to BACS"),
("bbe4ade941","ok",FBI,"record 11-16: a variety of actors since at least August; sectors incl. government; over 1,600 exposed consoles in early November; cloud-trust, vendor-credential pivots, Kudu, AD credential theft; telemetry; hardening"),
("3696dead6f","ok",EC,"record 11-20: AI-generated campaign confirmed; detected 22 Oct; HR/medical reimbursement disrupted more than 10 days per POLITICO; only anonymous official names ARTEX; no access vector"),
("0bd305ccdd","ok",WZ,"record 11-22: MS ties speed-up to M365 tenants with granted apps; Wiz sprays hit Entra and Okta; Expel needed only Okta self-service registration"),
("da0aa685d4","ok",M1125,"record 11-26: six users incl. Onyx Sleet, Pearl Sleet, Crystal Typhoon, Salt Typhoon; ThreatBook ARTEX Pro; ThreatBook release (Macau Business) presents Artex Pro as its extension, GTIG says fork"),
("cee306297c","ok",WI,"record 11-27: ARTEX per-installation counter not reset by default; Cairn per-project; Wiz Harvester >dozen orgs; Huntback Global Admin at SK university; DIVD numbering"),
("f054907f11","ok",SC,"record 12-10: NYT via Gulf News/TNW; SpyCloud high-confidence USDA; chisel tunnel, Kerberoasting, Kubernetes client certificate, Bitbucket theft"),
]
ids=[l.split()[2] for l in open('/home/user/ctipilot/work/2026-12-13T1406Z-audit/truth-TC.ledger.yaml').read().split('\n')[7:593] if l.strip().startswith('- claim_id')]
assert len(ids)==104 and sorted(ids)==sorted(r[0] for r in rows), (set(ids)^set(r[0] for r in rows), len(rows))
with open('/home/user/ctipilot/work/2026-12-13T1406Z-audit/truth-TC.claims.yaml','a') as f:
    for cid,v,u,p in rows:
        f.write("- {claim_id: %s, verdict: %s, source_url: %s, passage: %s}\n"%(cid,v,json.dumps(u),json.dumps(p[:200])))
print(len(rows))
