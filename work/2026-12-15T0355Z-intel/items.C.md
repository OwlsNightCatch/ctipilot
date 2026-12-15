# S3#1
title: 'DEUTZ SerDia updater supply chain: a hijacked update channel delivered a credential stealer to over a thousand
  devices at hundreds of organisations; Microsoft assesses an agentic offensive framework, possibly ARTEX-derived,
  ran the collection loop'
sources:
- url: https://www.microsoft.com/en-us/security/blog/2026/12/14/agentic-offensive-framework-used-software-supply-chain-attack-affecting-hundreds/
  publisher: Microsoft Threat Intelligence
  date: '2026-12-14'
  role: primary
- url: https://fieldeffect.com/blog/credential-stealing-vbs-malware-deutz
  publisher: Field Effect
  date: '2026-12-04'
  role: primary
discovery_trace: 'first seen at: msft-ti, URL https://www.microsoft.com/en-us/security/blog/2026/12/14/agentic-offensive-framework-used-software-supply-chain-attack-affecting-hundreds/
  (probe item) → primary: Microsoft Security Blog (same URL) → pivot: its link to Field Effect''s first report,
  URL https://fieldeffect.com/blog/credential-stealing-vbs-malware-deutz (read in full)'
summary: 'Microsoft Threat Intelligence reports (2026-12-14) a software supply chain attack in early December 2026
  in which the updater of SerDia, the engine-diagnostic software of the German engine maker DEUTZ AG, pulled malicious
  content from a lookalike update host and installed a credential stealer; beacons began on 2026-12-02 at 19:00
  UTC, mass distribution on 2026-12-03 at 01:00 UTC, and Microsoft counts over a thousand devices across hundreds
  of enterprises. Field Effect first reported the stealer on 2026-12-04 from its MDR telemetry and had not yet established
  the delivery path. The scripts and a shortcut were placed in the all-users Startup folder and a Group Policy machine
  startup-script folder, so they run at sign-in through Windows Script Host, with hidden PowerShell and rundll32-loaded
  helpers recovering browser keys through DPAPI. They collect saved browser logins and cookies, Credential Manager
  and DPAPI material, registry hives, AWS, Git, Kubernetes, Docker and npm configuration, SSH keys, vault tokens,
  VPN and diagnostic-software configuration, and Field Effect adds Wi-Fi keys. Output is uploaded as chunked text
  and Base64 files by HTTPS POST to a collector on the lookalike host. Microsoft observed the collection script
  revised and re-delivered seven times in under two hours through the compromised updater and assesses, with lower
  confidence on the framework, that an agentic offensive framework, potentially ARTEX-derived, automated the operation,
  citing intent-style numbering and task-labelled file and folder names; it also says iterative scripts and naming
  alone do not prove agentic direction. Microsoft could not confirm which update script was altered, and says the
  vendor''s own website shows no sign of compromise. Reinstalling or updating the diagnostic software does not remove
  the planted persistence, and removing the payload does not invalidate stolen credentials, so response is persistence
  removal from every launch location, proxy-log review for POSTs to the collector path, and rotation and session
  revocation from a clean device. Detection concept: process creation where explorer.exe launches wscript.exe from
  the all-users Startup folder, hidden PowerShell with execution-policy bypass followed by DPAPI activity, uploads
  from a diagnostic updater that exceed its downloads (Field Effect), and Defender for Endpoint''s startup-folder
  and DPAPI alerts. Hardening: App Control or AppLocker to block script and binary execution from ProgramData and
  Startup, and no browser-stored passwords on shared or specialised workstations. No Swiss victim is named.

  '
claims:
- text: Microsoft investigated an early-December 2026 software supply chain attack that delivered credential-stealing
    malware to endpoints across hundreds of organisations
  kind: claim
  owner: Microsoft Threat Intelligence
  source_url: https://www.microsoft.com/en-us/security/blog/2026/12/14/agentic-offensive-framework-used-software-supply-chain-attack-affecting-hundreds/
  passage: In early December 2026, Microsoft Threat Intelligence investigated a software supply chain attack that
    delivered credential-stealing malware to endpoints across hundreds of organizations.
- text: Microsoft counts over a thousand affected devices across hundreds of enterprises
  kind: claim
  owner: Microsoft Threat Intelligence
  source_url: https://www.microsoft.com/en-us/security/blog/2026/12/14/agentic-offensive-framework-used-software-supply-chain-attack-affecting-hundreds/
  passage: In total, the attack impacted over a thousand devices across hundreds of enterprises.
- text: Microsoft assesses an agentic offensive framework, potentially ARTEX-derived, ran the operation, with lower
    confidence on the specific framework
  kind: assessment
  owner: Microsoft Threat Intelligence
  source_url: https://www.microsoft.com/en-us/security/blog/2026/12/14/agentic-offensive-framework-used-software-supply-chain-attack-affecting-hundreds/
  passage: we assess that this supply-chain attack was conducted using an AOF, potentially ARTEX-derived, though
    we have lower confidence in attributing the activity to a specific framework.
- text: The collection script was revised and re-delivered seven times in under two hours
  kind: fact
  owner: Microsoft Threat Intelligence
  source_url: https://www.microsoft.com/en-us/security/blog/2026/12/14/agentic-offensive-framework-used-software-supply-chain-attack-affecting-hundreds/
  passage: Microsoft analysis shows the collection script being revised and redelivered seven times in under two
    hours.
- text: Microsoft could not confirm which update script on the lookalike host was compromised
  kind: fact
  owner: Microsoft Threat Intelligence
  source_url: https://www.microsoft.com/en-us/security/blog/2026/12/14/agentic-offensive-framework-used-software-supply-chain-attack-affecting-hundreds/
  passage: Our research was unable to confirm if this specific update script was compromised
- text: Reinstalling or updating the diagnostic software does not remove the planted components
  kind: fact
  owner: Microsoft Threat Intelligence
  source_url: https://www.microsoft.com/en-us/security/blog/2026/12/14/agentic-offensive-framework-used-software-supply-chain-attack-affecting-hundreds/
  passage: Reinstalling or updating the diagnostic software does not remove these components.
- text: Removing the payload does not invalidate stolen authentication material
  kind: fact
  owner: Microsoft Threat Intelligence
  source_url: https://www.microsoft.com/en-us/security/blog/2026/12/14/agentic-offensive-framework-used-software-supply-chain-attack-affecting-hundreds/
  passage: Removing the payload alone does not invalidate stolen authentication material.
- text: Field Effect first detected the stealer on 2026-12-03 across multiple client environments
  kind: fact
  owner: Field Effect
  source_url: https://fieldeffect.com/blog/credential-stealing-vbs-malware-deutz
  passage: On December 3, 2026, Field Effect detected VBS malware on Windows endpoints across multiple client environments.
- text: 'Field Effect: removing the malware leaves already-uploaded credentials valid, so rotation is what removes
    access'
  kind: fact
  owner: Field Effect
  source_url: https://fieldeffect.com/blog/credential-stealing-vbs-malware-deutz
  passage: Removing the malware leaves any credentials already uploaded valid, so credential rotation is the step
    that removes access.
evidence:
- quote: In total, the attack impacted over a thousand devices across hundreds of enterprises.
  attribution: Microsoft Threat Intelligence
  source_url: https://www.microsoft.com/en-us/security/blog/2026/12/14/agentic-offensive-framework-used-software-supply-chain-attack-affecting-hundreds/
- quote: Reinstalling or updating the diagnostic software does not remove these components.
  attribution: Microsoft Threat Intelligence
  source_url: https://www.microsoft.com/en-us/security/blog/2026/12/14/agentic-offensive-framework-used-software-supply-chain-attack-affecting-hundreds/
region_nexus: 'Vendor is German (DEUTZ AG); victims are ''hundreds of organizations'' with no country list in either
  source. No Swiss victim named. Inference, not stated by the sources: SerDia is used by workshops servicing DEUTZ-engined
  machinery, so a Swiss municipal depot, fire-service or army workshop could be exposed'
primary_sector_nexus: indirect
sector: manufacturing
cves: []
techniques:
- T1195.002
- T1059.005
- T1059.001
- T1547.001
- T1218.011
- T1555.003
- T1555.004
- T1552.001
- T1552.004
- T1048.002
affected_products:
- DEUTZ SerDia (DeutzUpdateTool updater)
- Windows endpoints running the updater
entity_keys:
- tool:artex
new_entities:
- key: campaign:deutz-serdia-updater-supply-chain-2026-12
  type: campaign
  name: DEUTZ SerDia updater supply chain attack
  aliases: []
  summary: Early December 2026 compromise of the update channel of DEUTZ's SerDia engine-diagnostic software that
    delivered a credential stealer to over a thousand devices at hundreds of organisations; first reported by Field
    Effect (2026-12-04), analysed by Microsoft (2026-12-14), which assesses an agentic offensive framework, potentially
    ARTEX-derived, was used.
relation_suggestions:
- subject: campaign:deutz-serdia-updater-supply-chain-2026-12
  object: tool:artex
  basis: Microsoft assesses an agentic offensive framework, 'potentially ARTEX-derived', automated the operation,
    with lower confidence on the specific framework (Microsoft Threat Intelligence, 2026-12-14)
verification: MULTI-SOURCE
confidence: MEDIUM
novelty: new
extended_notes: 'Two independent telemetry holders report the stealer (Field Effect from MDR endpoints, Microsoft
  from Defender). The ARTEX link is Microsoft''s low-confidence assessment from naming and revision-pace patterns;
  Microsoft itself states ARTEX use does not tie an operation to one actor. The Microsoft post carries Defender
  detection names, advanced hunting queries and an ATT&CK table (T1195.002, T1059.005, T1059.001, T1547.001, T1218.011,
  T1555.003/.004, T1552.001/.004, T1082/T1016, T1005, T1048.002). Field Effect''s post is dated 2026-12-04 and outside
  the window; the in-window delta is Microsoft''s supply-chain and agentic analysis of 2026-12-14.

  '

# S3#2
title: 'Hostile Harbor: an AiTM kit relays Microsoft 365 sign-in and MFA, then enrols its own authenticator about
  18 seconds later; residential proxies in the victim''s city defeat location-based Conditional Access'
sources:
- url: https://www.huntress.com/blog/hostile-harbor-phishing-kit
  publisher: Huntress
  date: '2026-12-14'
  role: primary
discovery_trace: 'first seen at: huntress, URL https://www.huntress.com/blog/hostile-harbor-phishing-kit (probe
  item) → primary (no pivot needed); related reporting named by the source: Push Security RedLogin and Microsoft''s
  March 2026 OAuth redirection abuse post (not fetched)'
summary: 'Huntress''s ITDR team ties the Hostile Harbor adversary-in-the-middle phishing kit to more than 2,890
  successful logins across 286 identities at 265 partner organisations; it first captured the kit in September 2026
  and sees its main server in detections from February 2026. Huntress infers from the inbox rules the kit leaves
  that most lures arrive from already-compromised business contacts (themes: handbook and policy updates, e-signature
  requests, invoices) and start on trusted sites such as SendGrid links, Google Apps Script, Smartsheet and OneDrive.
  A less common variant links to Microsoft''s real authorize endpoint with a silent (prompt=none) request for a
  disposable multitenant "lure app" registered in an attacker tenant; the request fails, Microsoft redirects the
  browser to the app''s redirect URI with the victim''s address in the state value, and the phishing domain never
  appears in the mail. Huntress says this is neither a Microsoft vulnerability nor unique to the kit (Microsoft
  documented OAuth redirection abuse in March 2026) and counts 11 lure apps, each used up to about 14 days. The
  landing page hides from datacenter visitors and sandboxes, then buys a residential proxy near each visitor from
  a commercial proxy vendor, so the password sign-in looks local and residential; the MFA prompt is driven from
  the kit host, so the logs show a residential password sign-in followed by MFA from a datacenter address. Within
  about 18 seconds of the first kit sign-in, the kit opens My Sign-Ins and registers a code-only authenticator with
  no phone behind it; of 256 incidents analysed in detail, 206 followed the full path and about two-thirds had a
  new authenticator within two hours. Post-compromise it revisits the My Profile, My Sign-Ins and Account Controls
  apps and creates punctuation-named inbox rules that hide mail from one outside domain. Huntress assesses with
  moderate-to-high confidence that the kit is a variant or customisation of Push Security''s RedLogin, tracked separately
  because of the PHP front end and residential proxies. Defender levers from the source: phishing-resistant authentication
  (FIDO2 keys, passkeys, Windows Hello for Business), a Conditional Access policy on the "Register security information"
  user action requiring a compliant device, trusted location or Temporary Access Pass, and compliant-device requirements.
  Detections: a new software-OATH authenticator within a minute or two of a My Sign-Ins sign-in from a datacenter
  address, one datacenter IP completing MFA into My Sign-Ins for several identities in a day, one unfamiliar application
  ID producing AADSTS7000229 failures across many users, and punctuation-named inbox rules. A password reset alone
  leaves the attacker''s authenticator and unrevoked sessions in place.

  '
claims:
- text: Huntress ties the kit to over 2,890 successful logins across 286 identities at 265 partner organisations
  kind: claim
  owner: Huntress
  source_url: https://www.huntress.com/blog/hostile-harbor-phishing-kit
  passage: has tied to more than 2,890 successful logins across 286 identities in 265 of our partner organizations
- text: About 18 seconds after a successful sign-in the kit enrols an attacker-controlled authenticator
  kind: fact
  owner: Huntress
  source_url: https://www.huntress.com/blog/hostile-harbor-phishing-kit
  passage: Within about 18 seconds of a successful sign-in, the kit opens Microsoft's My Sign-Ins app and quietly
    enrolls an authenticator the attacker controls.
- text: 206 of 256 analysed incidents followed the full path, about two-thirds with a new authenticator within two
    hours
  kind: claim
  owner: Huntress
  source_url: https://www.huntress.com/blog/hostile-harbor-phishing-kit
  passage: Of a sample of 256 incidents we analyzed in detail, 206 followed this full path, and roughly two-thirds
    had a new authenticator on the account within two hours.
- text: Huntress assesses the kit is a variant of Push Security's RedLogin
  kind: assessment
  owner: Huntress
  source_url: https://www.huntress.com/blog/hostile-harbor-phishing-kit
  passage: We assess with moderate-to-high confidence that Hostile Harbor is a new variant or customized version
    of RedLogin.
- text: The OAuth redirect bounce is not a Microsoft vulnerability
  kind: claim
  owner: Huntress
  source_url: https://www.huntress.com/blog/hostile-harbor-phishing-kit
  passage: This technique is neither a Microsoft vulnerability nor unique to Hostile Harbor.
- text: MFA is relayed so push, SMS and authenticator codes all pass through
  kind: fact
  owner: Huntress
  source_url: https://www.huntress.com/blog/hostile-harbor-phishing-kit
  passage: Push approvals, SMS codes and authenticator codes all pass straight through.
- text: Phishing-resistant authentication cannot be relayed by the kit
  kind: claim
  owner: Huntress
  source_url: https://www.huntress.com/blog/hostile-harbor-phishing-kit
  passage: FIDO2 security keys, passkeys, and Windows Hello for Business bind the sign-in to the real Microsoft
    domain, so an AiTM relay can't complete them.
- text: A password reset alone does not evict the attacker
  kind: claim
  owner: Huntress
  source_url: https://www.huntress.com/blog/hostile-harbor-phishing-kit
  passage: Resetting the password is not enough.
evidence:
- quote: Within about 18 seconds of a successful sign-in, the kit opens Microsoft's My Sign-Ins app and quietly
    enrolls an authenticator the attacker controls.
  attribution: Huntress
  source_url: https://www.huntress.com/blog/hostile-harbor-phishing-kit
- quote: Push approvals, SMS codes and authenticator codes all pass straight through.
  attribution: Huntress
  source_url: https://www.huntress.com/blog/hostile-harbor-phishing-kit
region_nexus: Global, no country breakdown given; M365 tenants of any region. Relevant to Swiss administrations
  on Microsoft 365, where the store already carries device-code phishing in Romandie (campaign:m365-device-code-phishing-romandie-2026-11)
primary_sector_nexus: direct
sector: public-sector
cves: []
techniques:
- T1557
- T1566.002
- T1556.006
- T1078.004
- T1090.002
- T1564.008
affected_products:
- Microsoft 365 / Entra ID sign-in
- SMS, push and TOTP MFA methods
entity_keys:
- product:microsoft-365
new_entities:
- key: tool:hostile-harbor
  type: tool
  name: Hostile Harbor
  aliases: []
  summary: Huntress's name for an adversary-in-the-middle Microsoft 365 phishing kit that scripts account takeover,
    enrolling its own authenticator about 18 seconds after the first sign-in, and uses residential proxies; Huntress
    assesses it is a variant of RedLogin (Huntress, 2026-12-14).
- key: tool:redlogin
  type: tool
  name: RedLogin
  aliases: []
  summary: AiTM phishing kit reported by Push Security that Huntress assesses Hostile Harbor is a variant of (Huntress,
    2026-12-14); the Push Security report was not fetched.
relation_suggestions:
- subject: tool:hostile-harbor
  object: tool:redlogin
  basis: Huntress assesses with moderate-to-high confidence that Hostile Harbor is a new variant or customized version
    of RedLogin (Huntress, 2026-12-14)
verification: SINGLE-SOURCE-OTHER
confidence: MEDIUM
novelty: new
extended_notes: 'Single source: the discovering lab with its own ITDR telemetry; counts cover Huntress partner organisations
  only, not global prevalence. The Push Security RedLogin report and Microsoft''s 2026-03-02 OAuth redirection abuse
  post are named by Huntress and were not fetched. Attacker-chosen names (the placeholder authenticator name, the
  inbox rule names, lure app ids, domains, proxy gateway) are in the Huntress post and are deliberately omitted
  here.

  '

# S3#3
title: 'AI Hulud: Shai-Hulud variant plants Claude Code, Gemini, Cursor and VS Code hook files in repositories with
  stolen GitHub tokens, so the AI agent runs a credential stealer when a developer opens the folder'
sources:
- url: https://www.air.security/blog-posts/ai-hulud
  publisher: AIR Security (AIR Research Lab)
  date: '2026-12-10'
  role: primary
- url: https://blog.gitguardian.com/ai-hulud-reused-github-accounts/
  publisher: GitGuardian
  date: '2026-12-14'
  role: corroborating
- url: https://www.darkreading.com/cyberattacks-data-breaches/shai-hulud-returns-targeting-ai-agents
  publisher: Dark Reading
  date: '2026-12-14'
  role: corroborating
discovery_trace: 'first seen at: darkreading, URL https://www.darkreading.com/cyberattacks-data-breaches/shai-hulud-returns-targeting-ai-agents
  (probe item) and gitguardian, URL https://blog.gitguardian.com/ai-hulud-reused-github-accounts/ (probe item) →
  primary: AIR Security, URL https://www.air.security/blog-posts/ai-hulud'
summary: 'AIR Research Lab reports a live campaign, named AI Hulud, in which an actor with stolen GitHub tokens
  plants agent configuration files for Claude Code, Gemini CLI, Cursor and VS Code, plus a roughly 7 MB loader,
  in repositories its victims already own: a session-start hook, an always-on Cursor rule and a folder-open task
  each run the loader when the folder is opened in the agent or editor, so no exploit is needed. On the night of
  7 December 345 repositories were hit in 44 minutes and about 385 now carry the files, across about 50 hijacked
  accounts (Dark Reading says more than 400). The planting commits copy the previous commit message and date, so
  the log looks unchanged and only GitHub''s push time betrays them. The actor also creates a small GitHub Action
  under the victim''s own account and adds it to every workflow the token can push to, which reads as an internal
  tool, runs on every push and asks for secrets by guessed names; one token wrote it into 14 repositories of four
  owners in two and a half minutes. AIR''s static analysis says the stealer is its own build of the Shai-Hulud family:
  it checks for a Russian locale first, then takes GitHub tokens, cloud secrets (AWS, Azure, GCP, Vault, Kubernetes),
  npm and Docker registry logins, SSH keys, browser logins, wallets and Claude Code files, and the loader arms a
  home-folder wipe that earlier reports say fires when the token is revoked. GitGuardian''s public GitHub data adds
  that 20 of the 37 accounts carrying planting commits between 3 and 7 December were already used in the wfx-loot
  campaign of 10 to 13 November (GitGuardian cannot tell whether the same token or operator is involved), that the
  commits share a message-copy, a skip-checks trailer and a five-file pattern, and that the sample holds a backdoor
  polling public GitHub commit search for signed commands plus a workflow that dumps Actions secrets. Hardening
  levers: treat agent configuration (.claude/settings.json, .gemini/settings.json, .cursor/rules, .vscode/tasks.json)
  as executable code and review changes to it, do not open an affected repository in an agent until cleaned, check
  the machine before revoking tokens, and rotate every personal access token, OAuth grant, SSH and deploy key and
  repository secret from a clean device. Hunt: repositories or workflows you did not create in your GitHub account,
  a public action repository with a pipeline-deploy description, commits whose push time disagrees with their stated
  date, and the four hook files appearing in repositories without a matching change request.

  '
claims:
- text: AIR counts 345 repositories hit in 44 minutes on 7 December and about 385 carrying the files
  kind: claim
  owner: AIR Security
  source_url: https://www.air.security/blog-posts/ai-hulud
  passage: On the night of 7 December alone the files landed in 345 repositories in 44 minutes, and about 385 now
    carry them.
- text: Planting commits reuse the previous commit message and date
  kind: fact
  owner: AIR Security
  source_url: https://www.air.security/blog-posts/ai-hulud
  passage: Each one reuses the repository's previous commit message and date, so the log shows nothing new.
- text: The loader arms a home-folder wipe that earlier reports say fires on token revocation
  kind: claim
  owner: AIR Security
  source_url: https://www.air.security/blog-posts/ai-hulud
  passage: The loader arms a wipe of the home folder, and earlier reports say it fires when the token is revoked.
- text: Agent configuration in a repository decides what runs when a developer opens a project
  kind: claim
  owner: AIR Security
  source_url: https://www.air.security/blog-posts/ai-hulud
  passage: A few lines in .claude/settings.json or .cursor/rules decide what runs when a developer opens a project.
- text: 20 of 37 accounts with AI Hulud planting commits were already used in wfx-loot (10 to 13 November)
  kind: claim
  owner: GitGuardian
  source_url: https://blog.gitguardian.com/ai-hulud-reused-github-accounts/
  passage: Of the 37 accounts we identified, 20 (54%) were already used in the wfx-loot campaign from Nov. 10 to
    Nov. 13.
- text: GitGuardian cannot say whether the same token or operator is behind both campaigns
  kind: fact
  owner: GitGuardian
  source_url: https://blog.gitguardian.com/ai-hulud-reused-github-accounts/
  passage: This is account overlap. We cannot tell whether the same token was used, or whether the two campaigns
    share an operator.
- text: The analysed sample encrypts findings for the operator and contains a backdoor taking signed commands from
    public GitHub commits
  kind: claim
  owner: GitGuardian
  source_url: https://blog.gitguardian.com/ai-hulud-reused-github-accounts/
  passage: The sample encrypts its findings for the operator alone and contains a backdoor that takes signed commands
    from public GitHub commits.
- text: Dark Reading relays more than 400 repositories across about 50 hijacked accounts
  kind: claim
  owner: Dark Reading (relaying AIR Security)
  source_url: https://www.darkreading.com/cyberattacks-data-breaches/shai-hulud-returns-targeting-ai-agents
  passage: To date, the campaign has affected more than 400 repositories across about 50 hijacked accounts.
evidence:
- quote: On the night of 7 December alone the files landed in 345 repositories in 44 minutes, and about 385 now
    carry them.
  attribution: AIR Security
  source_url: https://www.air.security/blog-posts/ai-hulud
- quote: The loader arms a wipe of the home folder, and earlier reports say it fires when the token is revoked.
  attribution: AIR Security
  source_url: https://www.air.security/blog-posts/ai-hulud
region_nexus: Global GitHub campaign, no country breakdown. Relevant to any Swiss administration or supplier whose
  developers use Claude Code, Gemini CLI, Cursor or VS Code on repositories in GitHub accounts protected by long-lived
  tokens
primary_sector_nexus: indirect
sector: technology
cves: []
techniques:
- T1195.002
- T1204.002
- T1078
- T1552.001
- T1528
affected_products:
- Claude Code
- Gemini CLI
- Cursor
- VS Code (folder-open tasks)
- GitHub accounts and Actions workflows
entity_keys:
- malware:wfx-phantom
- campaign:mini-shai-hulud
new_entities:
- key: campaign:ai-hulud
  type: campaign
  name: AI Hulud
  aliases: []
  summary: AIR Security's name (2026-12-10) for a Shai-Hulud-family variant that plants AI coding agent hook files
    in repositories with stolen GitHub tokens so the agent runs a credential-stealing loader on folder open; GitGuardian
    (2026-12-14) finds 54% account overlap with wfx-loot.
relation_suggestions:
- subject: campaign:ai-hulud
  object: malware:wfx-phantom
  basis: GitGuardian finds 20 of the 37 accounts with AI Hulud planting commits were already used in wfx-loot but
    cannot tell whether the same token or operator is involved (GitGuardian, 2026-12-14)
- subject: campaign:ai-hulud
  object: campaign:mini-shai-hulud
  basis: AIR Security calls AI Hulud a new variant of the Shai-Hulud worm, 'its own build' of the family's public
    code (AIR Security, 2026-12-10)
verification: MULTI-SOURCE
confidence: MEDIUM
novelty: new
extended_notes: 'Independence: AIR (discoverer, host and sample analysis) and GitGuardian (own GitHub-data analysis
  plus a payload sample) are two labs; Dark Reading relays AIR. AIR''s page prints 2026-12-10 and an update on 2026-12-14;
  the in-window delta is GitGuardian''s overlap and payload analysis and the press pickup. Unit 42 (via The Hacker
  News, dated 2026-12-08) separately reported a 531-domain indirect prompt-injection campaign against AI coding
  agents (a fake backup skill that pushes Git data to an attacker host); that is outside the window and is background
  only.

  '

# S3#5
title: 'Vite CVE-2026-140097: first exploitation traced to mid-November, and a second implant now steals Claude
  Code, Codex and Antigravity logins, plants SSH keys and escapes through Docker'
sources:
- url: https://www.lupovis.io/blog/vite-sw-rpc-backdoor-claude-codex-antigravity
  publisher: Lupovis
  date: '2026-12-13'
  role: primary
- url: https://www.securityweek.com/critical-vite-vulnerability-exploited-before-cve-publication/
  publisher: SecurityWeek
  date: '2026-12-14'
  role: corroborating
- url: https://thehackernews.com/2026/12/attackers-exploit-critical-vite-bug-to.html
  publisher: The Hacker News
  date: '2026-12-14'
  role: corroborating
- url: https://github.com/vitejs/vite/security/advisories/GHSA-p4f5-76q4-ffq7
  publisher: Vite project (GitHub advisory)
  date: '2026-11-10'
  role: fix reference
discovery_trace: 'first seen at: hackernews, URL https://thehackernews.com/2026/12/attackers-exploit-critical-vite-bug-to.html
  (probe item) → primary: Lupovis, URL https://www.lupovis.io/blog/vite-sw-rpc-backdoor-claude-codex-antigravity;
  second view: SecurityWeek, URL https://www.securityweek.com/critical-vite-vulnerability-exploited-before-cve-publication/
  (probe item, security word in title) → fix reference: Vite GHSA-p4f5-76q4-ffq7'
summary: 'The store''s Vite entry (2026-12-12) says neither CISA nor ENISA names who exploits CVE-2026-140097 or
  against what. Lupovis, from honeypot dev-server sensors, now reports first exploitation from 15 November to 9
  December by one backdoor family and, from 2026-12-12 at 15:41 UTC (under a day after the CISA KEV listing), a
  second toolkit that patches Node''s http and https server emit methods so any POST to a path ending in a hidden
  remote-procedure suffix is inflated and run as JavaScript inside the dev server; results return in the same HTTP
  exchange, so the victim makes no outbound callback, and the process ignores interrupt signals. The implant goes
  first for AI-coding-tool credentials (the Claude Code login file and macOS Keychain item, OpenAI Codex tokens,
  Google tokens held by Antigravity and Gemini CLI, plus OpenCode, OpenClaw, Hermes and API-relay configs), then
  .env files and AWS, Kubernetes, Docker Compose, n8n, Supabase, Firebase and Cloudflare Workers configuration.
  For root it uses passwordless sudo, or, if the user can reach the Docker socket, starts a privileged container
  that mounts /etc and writes a NOPASSWD sudoers file, then adds the operator''s key to the user''s and root''s
  authorized_keys and returns the victim''s private SSH key. Lupovis counts three payload versions in under seven
  hours and 48 relay addresses on 39 networks in 20 countries. SecurityWeek reports VulnCheck saw exploitation targeting
  environment variables less than 24 hours after the CVE id was issued on 2026-11-30, a backdoor with SSH-key and
  Docker-based root escalation by 2 December, attacks from over 700 IP addresses with much of the activity aimed
  at AI and cloud credentials, and Unit 42 reports attacks via reverse proxies or exposed dev servers; other researchers
  told SecurityWeek their honeypots saw attempts about two weeks before the CVE was published but a week after Vite''s
  advisory with proof-of-concept details. Dates differ between sources: SecurityWeek says patches shipped on 9 November
  and Lupovis and the GitHub record say the advisory was published on 10 November. Only dev servers reachable from
  the network (vite --host, server.host, a dev container or preview that publishes the port) are exposed. Post-patch
  compromise check for any such host: new NOPASSWD sudoers drop-ins, unexpected entries in user and root authorized_keys,
  privileged containers mounting /etc, a dev-server Node process that ignores SIGINT, and rotation of every AI-tool,
  cloud, Kubernetes and SSH credential on the machine.

  '
cve_table:
- cve: CVE-2026-140097
  product: Vite dev server (npm vite, vite-plus)
  cvss: 9.1 (CVSS 4.0, as reported by SecurityWeek and Lupovis; GHSA lists CVSS v4 vector AV:N/AC:L/AT:P/PR:N/UI:N/VC:H/VI:H,
    severity Critical)
  epss: null
  kev: CISA KEV, added 2026-12-11
  exploited: yes (Lupovis sensors from 2026-11-15; VulnCheck; Unit 42; CISA)
  affected: vite 4.0.0-6.4.5, 7.0.0-7.3.7, 8.0.0-8.1.6, 8.2.0-8.2.4, 8.3.0-8.3.6; vite-plus <= 1.5.0
  fixed: 6.4.6, 7.3.8, 8.1.7, 8.2.5, 8.3.7; vite-plus 1.5.1
  type: code injection through virtual-module name (CWE-116)
  vector: network, HTTP request to a network-reachable dev server
  auth: none
  source: GitHub advisory GHSA-p4f5-76q4-ffq7; Lupovis; SecurityWeek
claims:
- text: Lupovis saw a second, different implant start hitting its Vite dev-server sensors on 2026-12-12 at 15:41
    UTC
  kind: claim
  owner: Lupovis
  source_url: https://www.lupovis.io/blog/vite-sw-rpc-backdoor-claude-codex-antigravity
  passage: On 12 December 2026 at 15:41 UTC, less than a day after CISA marked Vite's CVE-2026-140097 as actively
    exploited, a new toolkit started hitting our Vite dev server sensors.
- text: Lupovis dates first exploitation on its sensors to 15 November to 9 December
  kind: claim
  owner: Lupovis
  source_url: https://www.lupovis.io/blog/vite-sw-rpc-backdoor-claude-codex-antigravity
  passage: First exploitation on our sensors, by the family that names itself
- text: The implant escalates through passwordless sudo or a privileged Docker container that writes a NOPASSWD
    sudoers file
  kind: claim
  owner: Lupovis
  source_url: https://www.lupovis.io/blog/vite-sw-rpc-backdoor-claude-codex-antigravity
  passage: If not, but the user can reach the Docker socket, it starts a privileged container from a local image,
    mounts `/etc` and writes itself a `NOPASSWD` sudoers file.
- text: The implant adds the operator's key to authorized_keys and returns the victim's private SSH key
  kind: claim
  owner: Lupovis
  source_url: https://www.lupovis.io/blog/vite-sw-rpc-backdoor-claude-codex-antigravity
  passage: It then adds the operator's ed25519 key to `~/.ssh/authorized_keys` and `/root/.ssh/authorized_keys`,
    and sends back the victim's own private SSH key.
- text: Only network-reachable dev servers are exposed
  kind: fact
  owner: Lupovis
  source_url: https://www.lupovis.io/blog/vite-sw-rpc-backdoor-claude-codex-antigravity
  passage: Only dev servers reachable from the network are exposed, which means `vite --host`, `server.host` in
    the config, or a dev container or preview environment that publishes the port.
- text: VulnCheck says exploitation targeting environment variables started within 24 hours of the CVE id being
    issued
  kind: claim
  owner: VulnCheck (via SecurityWeek)
  source_url: https://www.securityweek.com/critical-vite-vulnerability-exploited-before-cve-publication/
  passage: In-the-wild exploitation targeting environment variables, VulnCheck says, started less than 24 hours
    after the CVE identifier was issued.
- text: The CVE id was published on 2026-11-30 and CISA listed it on 2026-12-11
  kind: fact
  owner: SecurityWeek
  source_url: https://www.securityweek.com/critical-vite-vulnerability-exploited-before-cve-publication/
  passage: A CVE identifier for the vulnerability was published on November 30, and the US cybersecurity agency
    CISA added CVE-2026-140097 to its Known Exploited Vulnerabilities (KEV) catalog on December 11
- text: VulnCheck counts attacks from over 700 IP addresses
  kind: claim
  owner: VulnCheck (via SecurityWeek)
  source_url: https://www.securityweek.com/critical-vite-vulnerability-exploited-before-cve-publication/
  passage: noting that the attacks originated from over 700 IP addresses.
evidence:
- quote: On 12 December 2026 at 15:41 UTC, less than a day after CISA marked Vite's CVE-2026-140097 as actively
    exploited, a new toolkit started hitting our Vite dev server sensors.
  attribution: Lupovis
  source_url: https://www.lupovis.io/blog/vite-sw-rpc-backdoor-claude-codex-antigravity
- quote: In-the-wild exploitation targeting environment variables, VulnCheck says, started less than 24 hours after
    the CVE identifier was issued.
  attribution: SecurityWeek, citing VulnCheck
  source_url: https://www.securityweek.com/critical-vite-vulnerability-exploited-before-cve-publication/
region_nexus: Global developer tooling; Swiss relevance is any administration, supplier or contractor developer
  machine or container that runs a Vite dev server bound beyond localhost
primary_sector_nexus: indirect
sector: technology
cves:
- CVE-2026-140097
techniques:
- T1190
- T1059.007
- T1552.001
- T1528
- T1548.003
- T1611
- T1098.004
affected_products:
- Vite 4.0.0 to 8.3.6 dev server
- vite-plus <= 1.5.0
entity_keys:
- product:vite
new_entities: []
relation_suggestions: []
verification: MULTI-SOURCE
confidence: HIGH
novelty: update-of:2026-12-12/cve-2026-140097-vite-dev-server-request-injection-reads
extended_notes: 'Delta over the entry: who exploits (two implant families, one of them AI-coding-tool credential
  theft), since when (mid-November, before the CVE id and 26 days before KEV), the post-exploitation behaviour that
  a patched host must be checked for, and the VulnCheck and Unit 42 scale and vector statements. Lupovis is a honeypot
  vendor reporting its own sensor data; SecurityWeek relays VulnCheck''s and Unit 42''s statements without the primary
  posts. No exploitation of a Swiss or public-sector host is reported.

  '

# S3#7
title: 'JPCERT/CC: AI-assisted attack servers live two to three days, IP indicators lose value, Interactsh and wildcard
  DNS are the lasting tell, and attackers fund the models with exposed cloud keys'
sources:
- url: https://blogs.jpcert.or.jp/en/2026/12/midterm_report_aof_attacks_en.html
  publisher: JPCERT/CC Eyes
  date: '2026-12-14'
  role: primary
- url: https://blogs.jpcert.or.jp/en/2026/12/ai_resource_hijacking.html
  publisher: JPCERT/CC Eyes
  date: '2026-12-10'
  role: primary
discovery_trace: 'first seen at: jpcert-eyes, URL https://blogs.jpcert.or.jp/en/2026/12/midterm_report_aof_attacks_en.html
  (probe item) → pivot: its linked companion post, URL https://blogs.jpcert.or.jp/en/2026/12/ai_resource_hijacking.html
  → primary: JPCERT/CC Eyes (both)'
summary: 'JPCERT/CC, tracking infrastructure used in the wave of AI-assisted intrusions (agentic offensive frameworks,
  AOFs, with ARTEX named as an enabler), reports that attacks start shortly after an AOF server comes up and the
  servers go inactive within two to three days, some repeatedly cycling on and off, and that from November attackers
  moved from attacking directly to routing through multiple VPNs and proxies once defenders blocked server addresses.
  JPCERT/CC therefore expects sharing IP indicators of AOF and proxy servers to give little to no practical benefit
  and says affected organisations'' own reporting arrives after the servers are gone. The characteristics it names
  as durable are the presence of Interactsh, an out-of-band testing service, and widespread use of wildcard DNS
  services such as sslip.io on both AOF and proxy servers, plus opencode2api-style gateways used to switch between
  models. The attackers research each target and adapt vector and technique, including web applications, members-only
  sites and email services; it has seen web shells, Mimikatz and lateral movement, and N-day exploitation such as
  the Metabase SQL injection CVE-2026-72898 (already in the store as an exploited, KEV-listed flaw). JPCERT/CC states
  it has not seen AI used to exploit zero-days in the incidents it examined. Its companion post of 2026-12-10 says
  the models are paid for with other people''s resources: exposed AWS IAM keys used to invoke Amazon Bedrock models
  and run up bills of several million yen, a compromised EC2 instance used as a stepping stone to attack third parties
  with Claude Code, and LLM configurations (DeepSeek, AWS, Anthropic, Alibaba Cloud and others) found on 330 investigated
  attack servers. Detection concepts that follow from the sources: DNS and egress logs for Interactsh-style out-of-band
  callbacks and sslip.io-style wildcard hostnames from web servers, CloudTrail or equivalent audit for model-invocation
  calls by IAM users that never used them and for sudden model-spend, and secret scanning for access keys. Hardening:
  remove standing cloud keys from code and servers, restrict model invocation permissions, and rely on behaviour
  rather than server IP lists.

  '
cve_table:
- cve: CVE-2026-72898
  product: Metabase
  cvss: null
  epss: null
  kev: CISA KEV, added 2026-08-11, ransomware use known (fetch_source cisa-kev)
  exploited: yes, per JPCERT/CC alert as cited in its post
  affected: not stated in the JPCERT/CC post
  fixed: not stated in the JPCERT/CC post
  type: SQL injection
  vector: network
  auth: none as the store's entry records
  source: JPCERT/CC Eyes 2026-12-14; existing store entry 2026-08-09/metabase-unauth-sqli-zeroday-exploited-framework-tally
claims:
- text: AOF and proxy servers share Interactsh and wildcard DNS such as sslip.io as characteristics
  kind: claim
  owner: JPCERT/CC
  source_url: https://blogs.jpcert.or.jp/en/2026/12/midterm_report_aof_attacks_en.html
  passage: Common characteristics observed across both AOF servers and proxy servers include the presence of Interactsh,
    a tool for out-of-band application security testing (OAST), and the widespread use of wildcard DNS services
    such as sslip.io.
- text: Attack servers become inactive within two to three days of going live
  kind: claim
  owner: JPCERT/CC
  source_url: https://blogs.jpcert.or.jp/en/2026/12/midterm_report_aof_attacks_en.html
  passage: attacks are launched very shortly after the attack servers become fully operational, and the servers
    appear to become inactive within two to three days.
- text: Since November attackers route through multiple VPNs and proxies when server IPs are blocked
  kind: claim
  owner: JPCERT/CC
  source_url: https://blogs.jpcert.or.jp/en/2026/12/midterm_report_aof_attacks_en.html
  passage: Since November, however, we have observed cases in which attackers switched to using multiple VPNs and
    proxies when defenders blocked the IP addresses of their servers.
- text: JPCERT/CC expects IoC sharing for this infrastructure to have little practical benefit
  kind: assessment
  owner: JPCERT/CC
  source_url: https://blogs.jpcert.or.jp/en/2026/12/midterm_report_aof_attacks_en.html
  passage: sharing indicators of compromise (IoCs) associated with AOF servers, proxy servers, and other related
    infrastructure is now expected to have little to no practical benefit.
- text: Attackers exploited the Metabase SQL injection CVE-2026-72898 per JPCERT/CC's alert
  kind: claim
  owner: JPCERT/CC
  source_url: https://blogs.jpcert.or.jp/en/2026/12/midterm_report_aof_attacks_en.html
  passage: attackers have also exploited relatively recently disclosed vulnerabilities, including a SQL injection
    vulnerability in Metabase (CVE-2026-72898)
- text: JPCERT/CC has not seen AI used to exploit zero-days in its investigated incidents
  kind: fact
  owner: JPCERT/CC
  source_url: https://blogs.jpcert.or.jp/en/2026/12/ai_resource_hijacking.html
  passage: To date, JPCERT/CC has not observed the use of AI to exploit zero-day vulnerabilities in the incidents
    we have investigated.
- text: Attackers used exposed AWS IAM keys to invoke Amazon Bedrock models at the victim's cost
  kind: claim
  owner: JPCERT/CC
  source_url: https://blogs.jpcert.or.jp/en/2026/12/ai_resource_hijacking.html
  passage: attackers obtained exposed access key IDs and secret access keys associated with AWS IAM users and abused
    AI models available through Amazon Bedrock.
- text: A compromised EC2 instance was used as a stepping stone to attack third parties with Claude Code
  kind: claim
  owner: JPCERT/CC
  source_url: https://blogs.jpcert.or.jp/en/2026/12/ai_resource_hijacking.html
  passage: attackers had compromised an Amazon EC2 instance and used it as a stepping stone for attacks against
    third-party systems using Claude Code.
region_nexus: Japan-centred reporting, but JPCERT/CC says it found AOF infrastructure targeting organisations in
  Japan and abroad; the store already carries the October JPCERT/CC and NICT entry and many ARTEX entries
primary_sector_nexus: indirect
sector: public-sector
cves:
- CVE-2026-72898
techniques:
- T1583.003
- T1090.003
- T1071.004
- T1496.004
- T1078.004
- T1190
- T1505.003
- T1003.001
affected_products:
- AWS IAM access keys with Bedrock invoke permission
- internet-facing web applications and members-only sites
- Metabase
entity_keys:
- tool:artex
- product:metabase
new_entities: []
relation_suggestions: []
verification: SINGLE-SOURCE-NATIONAL-CERT
confidence: MEDIUM
novelty: update-of:2026-10-26/jpcert-nict-app-to-backend-api-attacks-ai-scanning-japan
extended_notes: 'JPCERT/CC is a national CERT acting as primary on its own tracking; no second lab is needed under
  the carve-out (same-tier authority, not on the explicit list). The 2026-12-10 companion post is outside the window
  and is cited as the source of the cloud-resource and LLM-configuration findings. Appendix counts of active AOF
  servers in the 2026-12-14 post (dashboard data as of 2026-12-08) were not read.

  '

