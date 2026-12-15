import yaml
L="https://www.lupovis.io/blog/vite-sw-rpc-backdoor-claude-codex-antigravity"
S="https://www.securityweek.com/critical-vite-vulnerability-exploited-before-cve-publication/"
E="https://www.eurojust.europa.eu/news/targeted-action-against-akira-global-ransomware-threat"
A="https://www.admin.ch/en/newnsb/vnIhx6VzSTtZ"
D="https://databreaches.net/2026/12/14/international-operation-dystopia-hits-moonservice-ransomware-group-akiras-hosting-provider/"
B="https://www.bleepingcomputer.com/news/security/akira-ransomware-disrupted-in-global-takedown-of-300-servers-domains/"
M="https://www.lemagit.fr/actualites/366655861/Ransomware-Akira-frappe-par-une-operation-judiciaire-internationale"
BD="https://www.bitdefender.com/en-us/blog/businessinsights/bitdefender-supports-europol-takedown-of-akira-ransomware-infrastructure"
rows=[
("8ecb120c7b","F3",S,"VulnCheck security researcher Patrick Garrity [says](https://www.linkedin.com/posts/patrickmgarrity_cybersecurity-infosecurity-aisecurity-share-7537270357024595968-msaU/)"),
("a33f1cd23b","ok",S,"CISA added CVE-2026-140097 to its Known Exploited Vulnerabilities (KEV) catalog on December 11"),
("2eb9a58eb9","ok",L,"Only dev servers reachable from the network are exposed, which means `vite --host`, `server.host` in the config"),
("ce27236564","ok",L,"**T1611 Escape to Host**: Privileged container mounting /etc through the Docker socket"),
("80dbaf824a","F4",L,"First exploitation on our sensors, by the family that names itself"),
("ab70da910a","ok",L,"Only dev servers reachable from the network are exposed, which means `vite --host`, `server.host` in the config, or a dev container or preview environment that publishes the port."),
("1c7205ed57","ok",L,"the process ignores SIGINT, SIGTERM and SIGHUP, so Ctrl+C in the terminal no longer stops it."),
("87546b8f98","ok",L,"It also reads Docker Compose files, `*config*.yaml` and `*config*.ini`, `~/.aws`, `~/.kube/config`"),
("c0012cd217","ok",S,"to rotate any long-lived API keys, cloud credentials, and source code held on systems running dev servers that might have been compromised."),
("71e072e0e5","ok",L,"It is not the backdoor we had been tracking on this bug since November. It installs a different implant"),
("e4cdb4ce11","ok",L,"From then on any POST to a path ending in `/_sw_rpc` is raw-inflated and run as JavaScript inside the dev server."),
("72b150d714","ok",L,"OpenAI Codex tokens, and Google OAuth tokens held by Antigravity and the Gemini CLI."),
("900bb42849","ok",L,"It then adds the operator's ed25519 key to `~/.ssh/authorized_keys` and `/root/.ssh/authorized_keys`, and sends back the victim's own private SSH key."),
("b740e98170","ok",L,"It covers the three payload versions the operator shipped in under seven hours"),
("c5410ff6ee","ok",S,"By December 2, the attackers were seen deploying a backdoor that supports remote commands, drops an SSH key, and attempts to gain root privileges through Docker."),
("e3af8c56e0","ok",S,"noting that the attacks originated from over 700 IP addresses."),
("e64056ff31","ok",S,"they observed attacks targeting reverse proxies or exposed Vite dev servers to read arbitrary files and then load files into the graph module."),
("a85fb97e02","F3",S,"they observed attacks targeting reverse proxies or exposed Vite dev servers to read arbitrary files and then load files into the graph module."),
("8bffbc06bd","ok",A,"Switzerland played a key role: an arrest warrant issued by the OAG had been issued against the arrested individual."),
("b0e4d65d70","ok",E,"Over 300 servers and domains used for Akira’s operations seized or disrupted"),
("e887ab0b94","ok",D,"The following is a machine translation of a press release by the Dutch Politie"),
("dbfc56ad3a","ok",E,"A coordinated action day took place across the world on 9 December."),
("226cd95689","ok",A,"During this operation, which began on December 9, 2026, the individual targeted by the OAG’s expanded criminal proceedings"),
("6e52ed96a8","ok",E,"Over 1650 victim notifications sent by Germany"),
("fce4ca92a7","ok",A,"In October 2026, having identified an individual suspected of making an extensive IT infrastructure available to the group, the OAG extended the criminal proceedings to this person."),
("db5c319525","ok",A,"More than 200 Swiss companies have already fallen victim to this group."),
("606db3f956","ok",D,"searches took place at six data center locations in the Netherlands, during which a total of 12 servers were taken down and seized."),
("2f663bab0a","ok",B,"The arrested suspect is a 25-year-old Ukrainian national who Europol describes as a bulletproof hosting provider for Akira and other cybercrime groups."),
("9b7329be6e","ok",E,"The criminals then demand ransom payments through emails, phone calls or by pressuring employees."),
("ade63af2f7","ok",M,"Son site vitrine répond toujours présent. Son infrastructure de négociation est en revanche indisponible, de même que celle de divulgation de données volées."),
("00d1847a34","ok",BD,"Akira can set up new servers, but investigators already have the evidence."),
("c361fddb74","ok",E,"Fewer than 20 percent of victims of ransomware attacks report the incident to authorities."),
("f7025b4327","F3",E,"the Akira group tries to gain access to computer networks by using stolen login credentials or exploiting vulnerabilities in the networks."),
("8f18c1bd8a","ok",BD,"Europol counts more than 12,000 businesses worldwide as victims and an estimated €355 million extorted since the group became active in March 2023"),
]
claims=[{"claim_id":c,"verdict":v,"source_url":u,"passage":p[:200]} for c,v,u,p in rows]
open("work/2026-12-15T0355Z-intel/verification.iter1.s3.claims.yaml","w").write(yaml.safe_dump({"claims":claims},allow_unicode=True,width=10000,sort_keys=False))
V="2026-12-12/cve-2026-140097-vite-dev-server-request-injection-reads"
Dy="2026-12-15/operation-dystopia-akira-takedown-arrest-in-romania"
findings=[
{"code":"F3","category":"claim-not-supported","class":"attribution","entry":V,"claim_id":"8ecb120c7b","url_or_quote":"SecurityWeek relays VulnCheck's and Unit 42's statements without their primary posts",
 "summary":"SecurityWeek's page links both primary posts: 'VulnCheck security researcher Patrick Garrity [says](https://www.linkedin.com/posts/patrickmgarrity_...)' and 'Palo Alto Networks’ Unit42 researchers [said](https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/blob/main/2026-12-10-in-the-wild-exploitation-of-CVE-2026-140097.txt)'. The Unit 42 post is readable (raw.githubusercontent.com/PaloAltoNetworks/Unit42-timely-threat-intel/main/2026-12-10-in-the-wild-exploitation-of-CVE-2026-140097.txt returned its full text). The sourcing_note misstates the provenance; say that the entry rests on SecurityWeek's relay, or read and cite the primary posts."},
{"code":"F8","category":"needs-more-research","class":"actions","entry":V,"url_or_quote":"SecurityWeek also relays Palo Alto Networks' Unit 42 observing attacks that target reverse proxies or exposed Vite dev servers to read arbitrary files",
 "summary":"The cited SecurityWeek page continues 'The attacks continued with restriction bypass and OS command execution, followed by reconnaissance and the delivery of a Rust-compiled loader meant to unpack and inject a Havoc Demon implant', and Unit 42's own post (raw.githubusercontent.com/PaloAltoNetworks/Unit42-timely-threat-intel/main/2026-12-10-in-the-wild-exploitation-of-CVE-2026-140097.txt) describes the Windows chain: execSync via import.meta.glob, whoami/hostname, curl.exe and certutil.exe staging of a Rust loader, an in-memory Havoc Demon, dllhost.exe process hollowing and GodPotato privilege escalation. The update keeps only the file-read half, and the Detection, Defender takeaway and actions[0] cover only the Lupovis Linux/macOS artifacts, so a responder with Windows dev hosts or reverse-proxied dev servers gets no host check. Add the OS-command and loader stage (behaviour, not IOCs) to the section and a Windows-host check to Detection."},
{"code":"F3","category":"claim-not-supported","class":"attribution","entry":V,"claim_id":"a85fb97e02","url_or_quote":"SecurityWeek relays VulnCheck's and Unit 42's reports of exploitation within a day of the CVE identifier and aimed at AI and cloud credentials.",
 "summary":"SecurityWeek gives the within-24-hours timing and the AI/infrastructure credential targeting to VulnCheck only ('started less than 24 hours after the CVE identifier was issued'; 'Lots of the activity targets credentials for AI and infrastructure access'). For Unit 42 it says only 'attacks targeting reverse proxies or exposed Vite dev servers to read arbitrary files'. The record summary spreads VulnCheck's timing and credential targeting over Unit 42's report, and the section does not say it. Reword so the timing and credential targeting stay with VulnCheck and Unit 42 is described as file-read attacks."},
{"code":"F4","category":"hallucinated-fact","class":"attribution","entry":V,"claim_id":"80dbaf824a","url_or_quote":"(low confidence) Lupovis, which runs honeypot dev-server sensors",
 "summary":"(low confidence) 'honeypot' (also in the summary 'Lupovis, from honeypot sensors', the section 'Lupovis, a honeypot vendor' and the sourcing_note 'honeypot-sensor observations') appears on no cited page: the Lupovis post says only 'our Vite dev server sensors' and 'our own scanners' (0 hits for honeypot on the post and on lupovis.io), and SecurityWeek's 'their honeypots' refers to other researchers. Use 'sensors' or cite a page that calls them honeypots."},
{"code":"F3","category":"claim-not-supported","class":"scope","entry":Dy,"claim_id":"f7025b4327","url_or_quote":"authentication logs of VPN and other remote-access services for valid accounts used from unfamiliar addresses, and the patch state of internet-facing devices, are the two access routes Eurojust names",
 "summary":"Eurojust says only 'the Akira group tries to gain access to computer networks by using stolen login credentials or exploiting vulnerabilities in the networks'; it names no VPN, remote-access service or internet-facing device. The two routes Eurojust names are stolen credentials and exploited vulnerabilities, so 'VPN and other remote-access services' and 'internet-facing devices' are the entry's own narrowing, put to Eurojust (the Defender takeaway's 'those two access routes' inherits it). Either drop the narrowing or cite a page that carries it (BleepingComputer's background says Akira is 'known for breaching enterprise VPN devices')."},
{"code":"F11","category":"editorial-advisory","entry":Dy,"claim_id":"9b7329be6e","url_or_quote":"counts more than 12,000 victims worldwide and losses above EUR 355 million",
 "summary":"A damage estimate (losses above EUR 355 million) that changes no defender decision; cut it and keep the attack method and the victim notification route."},
{"code":"F11","category":"editorial-advisory","entry":V,"claim_id":"ce27236564","url_or_quote":"techniques: [T1190, T1059.007, T1005, T1552.001, T1548.003, T1611, T1098.004]",
 "summary":"The section describes returning the victim's private SSH key and reading the macOS Keychain item, which Lupovis maps to T1552.004 (Private Keys) and T1555.001 (Keychain); neither id is in techniques[]."},
]
open("work/2026-12-15T0355Z-intel/verification.iter1.s3.findings.yaml","w").write(yaml.safe_dump(findings,allow_unicode=True,width=10000,sort_keys=False))
notes={"model":"Sonnet 5.5 (`claude-sonnet-5-5`)","deltas":[],"coverage":"no missed angle found in shard s3 entries","retro":["Scope file listed claims already covered by page reads; reading the 9 cached bodies whole was cheaper than per-claim greps.","Primary posts linked from relayed sources (Unit 42 GitHub) are only reachable through raw.githubusercontent.com; extract returns a code-viewer shell."],"telemetry":"webfetch_calls=0 websearch_calls=0 bridge_fetches=0 urls_checked=14"}
open("work/2026-12-15T0355Z-intel/verification.iter1.s3.notes.yaml","w").write(yaml.safe_dump(notes,allow_unicode=True,width=10000,sort_keys=False))
