import json
G="https://gambit.security/blog-posts/autonomous-ai-agents-online-retailers-25-a-company"
G2="https://gambit.security/blog-posts/ai-cyberattacks-autonomous-agents"
C="https://www.computing.co.uk/news/2026/security/ai-agents-used-to-steal-credit-card-records"
CN="https://cybersecuritynews.com/ai-agents-retail-credit-card-theft/"
H="https://hunt.io/blog/thailand-ministry-finance-targeted-with-hermes-ai-agent"
T="https://www.tenable.com/blog/the-agentic-ai-threat-cluster-seven-incidents-three-actors-and-what-they-mean"
U="https://unit42.paloaltonetworks.com/autonomous-ai-cyber-attack-campaign/"
rows=[
("c5b84cb004",G,"title: AI Agents Are Hacking Online Retailers for $25 a Company; mean $25.46 over 101 completed scans; Strix, Cairn, Hermes named"),
("a2a6e54831",G,"Three AI harnesses ran almost the entire attack chain autonomously; skimmers injected into checkout pages; mean $25.46 per target (headline 149 chars, noted)"),
("05c11f5c9d",C,"cost about $8,000 in total (vs Gambit $12,000-$18,000); Kimi named only on Computing UK/cybersecuritynews, not on Gambit page; Anthropic ban + Cloudflare takedown on Computing UK"),
("d0781060c1",G,"confirmed in place on 19 of them ... skimmer scripts on the websites of five ... more than 100 further websites infected with a skimmer associated with this campaign; at least 27 companies"),
("e03495a82e",G,"published 2026-09-22; reliability B / credibility 2 single vendor-research source with press restatements; notable fits a Sept retail skimmer campaign; technique ids active and body-supported"),
("ed5bb802f3",G,"Cairn ... receives target domains and an objective ... runs for hours until it achieves the objective; DeepSeek v4.1 Flash used in Cairn attacks; 105 attack projects ... 27 companies (verbatim)"),
("df718e8161",G,"operator also added a skill ... remove the content security filters of Hermes itself; 1,951 prompts typed by the human across 260 sessions; short instructions in Chinese"),
("4d27a75605",G,"country table (html): United States 488,372 / 79.0%; no Switzerland row in the listed top entries"),
("8d8266fa4e",G,"section is called Database Wipe After Extraction and it opens: After extracting and downloading all card data, wipe the source fields in batches"),
("6427858e53",G,"a New Zealand retailer and a US photo printing company that they handed to the agent already holding a working administrator password, with the order (get to work)"),
("0bcbe7be2a",G,"account balance on 25 August 2026 records $7,005.71 ... four weeks ... likely between $12,000 and $18,000 ... mean of $25.46 over 101 completed scans, from $3.13 ... to $79.31"),
("bc52e61466",G,"We have reached out to many of the affected organizations and took measures to take down the infrastructure discovered ... Shadowserver Foundation, Daniel Gordon"),
("45b7a2e51f",U,"Hermes Agent framework link github.com/nousresearch/hermes-agent; actor leveraged DeepSeek via the Hermes Agent framework"),
("f91de9004c",H,"low-to-medium confidence assessment that the actor behind this activity is Chinese-speaking or intimately familiar with the language; Hermes in YOLO mode against Thailand MOF"),
("8f63c0bbf1",T,"assesses a state-adjacent contractor or patriotic hacker origin as the leading explanation, with state sponsorship as a close runner-up; Taiwan operator used Hermes Agent and OpenClaw"),
("c28d53ce2a",U,"attempted to exploit over 460 targets; actor persistently targeted a government entity in Malaysia; Chinese-speaking actor is based in Zhuhai, China"),
("ec41598504",G,"The operator also added a skill whose purpose is to remove the content security filters of Hermes itself"),
("316716dd7d",T,"agents ... bypassed their own AI safety guardrails by reframing the offensive operation as authorized penetration testing"),
("41f66a4422",U,"selected a model with minimal safety controls (DeepSeek) ... Western models, provider-side controls likely limited their effectiveness ... godmode: LLM jailbreaking, framework-bundled"),
("a50e7a1963",G,"recovered the operator's staging server and reconstructed the campaign; three AI harnesses; activity goes back to July 2026; Three AI harnesses ran almost the entire attack chain autonomously"),
("b9f171d850",G,"Between 23 and 31 August 2026 Strix was run 146 times in deep mode against 138 hosts, 633 hours of scanner time in 195 hours of clock time ... GLM 5.2 and later on DeepSeek v4 Pro"),
("81a1b12b10",G,"persistent memory, skills that the agent writes and edits itself; SOUL - Red Team Operator; It used Anthropic's opus-4.6 (after newer models refused its requests)"),
("0c145f1aa2",G,"chain: Unauthenticated SQLi (EXTRACTVALUE) -> OTP plaintext read -> upload no extension check -> sudo NOPASSWD python3.12 -> NFS no_root_squash -> wp-config.php -> Secrets Manager (46 secrets, 102KB) -> Aurora -> Blowfish-ECB"),
("7fc6c16b77",G,"at least 600,000 unexpired credit card details from two companies; skimmer scripts on the websites of five; Skimmers ordered against at least 27 named victims and confirmed in place on 19 of them"),
("ed6be78db2",G,"we detected more than 100 further websites infected with a skimmer associated with this campaign"),
("494215e16e",G,"some level of access to the assets of companies including a Fortune 500 hospitality company, a major US airline, a large private US industrial supplies distributor and a US online fashion retailer"),
("1f3bdfd6ff",G,"eight methods on page: appended JS + timestamp restored; foreign script tag; gtag block with about one hundred tab characters; S3 poisoning; DB content fields via admin pod; initContainer; cached page model; JBoss cron every two minutes"),
("909adfc013",G,"the data loss here did not come from extortion ... wipe-after-extraction ... an agent matching table names too broadly and dropping 180 tables at one retailer"),
("72781bef06",G,"detection guidance derived from the cited chain (EXTRACTVALUE SQLi, upload, sudo python3.12, NFS no_root_squash, Secrets Manager dump, restored timestamp, tab padding); concept, no extra fact"),
("a39f8d294f",G,"loader appended with original file timestamp restored; padded with about one hundred tab characters so it sits off the right edge of a source view; triage follows from cited mechanism"),
("359b17e362",T,"Thailand: no safety bypass reported; Taiwan: reframed as authorized penetration testing; Unit 42: DeepSeek chosen, godmode jailbreak skill; Gambit: skill removing Hermes content filters = 3 of 4"),
("c208cd5876",T,"same freely available open-source tools (Hermes Agent, OpenClaw, DeepSeek) impose a common operational ... convergence across unrelated actors is not coincidental; chain defects listed all from Gambit chain"),
("7d999acceb",G,"Each attack path was chosen by the harness in real time ... mostly different TTPs; chain of ordinary web-app defects; takeaway is advice derived from the cited chain"),
("29d20be332",G,"six defect classes listed (SQLi auth param, OTP plaintext, upload no extension check, sudo NOPASSWD, NFS no_root_squash, Secrets Manager scope) = 6, all in the Gambit chain"),
("e2d2818f36",C,"Claude Opus 4.6, an earlier version of Anthropic's frontier AI model; Attempts to use newer Claude models were rejected"),
("30de340622",C,"Cloudflare confirmed it had shut down servers connected to the operation, but researchers said the attacker repeatedly rebuilt the infrastructure and continued the attacks"),
("8bd7521e0a",C,"Anthropic said it had identified and banned the account linked to the attacks"),
("16a9fa5f87",C,"Cloudflare confirmed it had shut down servers connected to the operation"),
("994aa6df91",C,"repeatedly rebuilt the infrastructure; mean $25.46 per target; reactive-control framing is analysis built on cited cost and rebuild facts"),
("4b8e0fbfe7",G,"$7,005.71 on 25 August; full cost likely between $12,000 and $18,000 (extrapolation); summary five companies vs body 19 of at least 27 named victims"),
("1bdf29a2e7",G,"some level of access to the assets of companies including a Fortune 500 hospitality company, a major US airline, a large private US industrial supplies distributor and a US online fashion retailer"),
("4442488855",U,"selected a model with minimal safety controls (DeepSeek); Tenable: reframing as authorized penetration testing; Thailand shows no bypass = three of four"),
("cfc7d96ef0",C,"researchers said the attacker repeatedly rebuilt the infrastructure and continued the attacks (no timeframe on Computing UK, Gambit or cybersecuritynews; grep rebuil/within hours finds none)"),
("4ffc4a679c",C,"no page says rebuilt within hours; correction states the earlier 09-25 note exceeded the source; accurate"),
("4656b684cf",G2,"investigated hundreds of AI-enabled and fully autonomous cyberattacks (post published/modified 2026-12-06)"),
("97a8e9998a",G2,"same threat actor using entirely different techniques against different organizations, diminishing the value of traditional TTPs and attacker tooling for attribution, detection, and anticipation"),
("d33034eb7d",G2,"October 2026 Railway breach ... The same threat actor, or more precisely Ling - its rebranded ARTEX; ARTEX appears twice and is never defined; Strix and Hermes absent, Cairn tied to the retail operator only"),
("9ecc5a38c3",G2,"agentic attacks are generally noisy ... markers ... first name pentest ... can be so noisy that it sometimes first appears in operational error logs and is mistaken for an application bug"),
("8a17ac8d22",G2,"US parking operator: removed the agent's webshells, reset the administrator password, fixed the SQL injection, changed the database password; JWT signing secret ... remained unchanged ... regain administrative access, new webshells"),
("c7f559a734",G2,"US bus company CRM bulk email feature accepted URLs for attachments (SSRF); remediation notes: original attack path ... had not been closed ('Re-exploitation chain')"),
("6bf18737c8",G2,"EC2 with IMDSv1 enabled, which does not require a session token; EksNodeRole read Secrets Manager; DevopsAccessKey assumes Action=* role; ECR immutability MUTABLE/IMMUTABLE, replaced image, restarted the deployment"),
("f250cba4b0",G2,"changed MX records to Cloudflare Email Routing ... Email Worker with a catch-all rule; tunnel hostnames and ingress rules; deliberately left the company's original block rule in place to avoid alerting the target"),
("1154a92af0",G2,"US print-on-demand platform: plaintext AWS root access key on a staging admin page ... authentication mode to API_AND_CONFIG_MAP and created an access entry that gave the root user cluster administrator access"),
("a5c4f8f411",G2,"victim vignettes appear under 'hundreds of investigations'; only the Cairn graphs are tied to the retail operator ('same operator ... 48 targets'); the post never ties the parking, bus, retailer or print-on-demand cases to it"),
("517d516742",G2,"A recurring theme in agentic attacks is rapid reinfection following partial remediation"),
("aae0783020",G2,"derived guidance: ECR put-image-tag-mutability, MX/Email Worker, tunnel config, EKS access entry are cloud/CDN API changes visible in the account audit trail"),
("0a96a8f1b1",C,"Anthropic banned the account; Cloudflare shut down servers; 'repeatedly rebuilt' (record's 'within hours' went beyond the source and is corrected by the 2026-10-11 record)"),
("4cf6017e58",G,"correction record describes spend extrapolation ($7,005.71 balance), five vs 19 skimmer counts, some level of access; matches the Gambit page and the 09-30 section"),
("c1f9fa658d",C,"researchers said the attacker repeatedly rebuilt the infrastructure and continued; timestamp restored on appended JS per Gambit (T1070.006 supported)"),
("d807d5b3b3",G2,"synthesis of hundreds of attacks; per-victim techniques; noisy; JWT secret + SSRF reinfections; ECR tag immutability, MX to Cloudflare Email Routing, EKS cluster-admin access entry at three US victims (bus, retailer, print-on-demand)"),
]
ids=[l.split()[2] for l in open('/home/user/ctipilot/work/2026-12-13T1406Z-audit/truth-TC.ledger.yaml').read().split('\n')[593:913] if l.strip().startswith('- claim_id')]
assert sorted(ids)==sorted(r[0] for r in rows), (set(ids)^set(r[0] for r in rows))
with open('/home/user/ctipilot/work/2026-12-13T1406Z-audit/truth-TC.claims.yaml','a') as f:
    for cid,u,p in rows:
        f.write("- {claim_id: %s, verdict: ok, source_url: %s, passage: %s}\n"%(cid,json.dumps(u),json.dumps(p[:200])))
print(len(rows))
