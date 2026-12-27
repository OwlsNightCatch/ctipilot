import yaml
R='work/2026-12-27T0355Z-intel/verification.iter1.s2'
B='https://www.atos.ai/en/news-insights/blog/rhysidas-agentic-offensive-framework-opencode-ransomware-operations'
P='https://www.atos.ai/sites/default/files/2026-12/atos-tirc-rhysidas-agentic-offensive-framework.pdf'
C='https://www.cloudsek.com/blog/rhysida-ransomware-ai-assisted-cyberattacks'
K='https://www.papercut.com/kb/Main/security-bulletin-dec-2026/'
V='https://previdian.com/CVE-2026-94182'
rows=[
('e1acb95335','ok',B,"Instead, they transformed OpenCode, a general-purpose AI coding agent, into their own Agentic Offensive Framework (AOF)"),
('bf5322687f','ok',P,"Both models have had their saf ety alignment removed"),
('7986167707','ok',P,"investigated an exposed workstation backup linked to a Rhysida ransomware affiliate, uncovering a mature Agentic Offensive Framework (AOF)"),
('b7f42b62a6','ok',P,"Importantly, the investigation does not suggest that AI introduced fundamentally new attack techniques."),
('714d727f64','ok',P,"Recovered code and scripts included reflective .NET loading, early-bird asynchronous procedure call (APC) injection, payload encoding, 64-bit architecture checks"),
('32993d85f7','ok',B,"The Atos Threat Research Center (TRC) investigated an exposed workstation backup linked to a Rhysida ransomware affiliate"),
('646300ed8e','ok',P,"Human operators retained control over target selection, operational priorities, and consequential decisions, including ransomware deployment."),
('b70390a210','ok',C,"We assess with high confidence that the operator used OpenCode as part of the operational workflow."),
('58f0aa336b','ok',P,"documents code execution through backup software's pre-command functionality, potentially extending access to customer environments."),
('a5499a3cdc','ok',P,"The recovered implementation used notepad.exe as the carrier and allocated read-write-execute memory."),
('318a4d569a','ok',P,"The collection also contained C and C# code for enabling debug privileges and creating an LSASS minidump."),
('18ed4f58be','ok',P,"One script created and linked a Group Policy Object and placed a startup script in SYSVOL, providing a mechanism for domain-wide execution."),
('0b961f155a','ok',P,"Such execution can resemble routine administrati on, making process ancestry and management-platform telemetry relevant to detection."),
('5405cf6f22','ok',P,"WinRM became the default lateral movement channel after discovering it bypasses UAC filtering for domain accounts (Nov 5)."),
('7126296c90','ok',P,"File-signature mismatches, system-like filenames in writable directories, and unexpected service-level SSH tunnels are relevant ind icators for defenders."),
('51c8ef55a4','ok',P,"Scripts used scheduled tasks, Group Policy, remote management software, and backup-platform pre-command functionality."),
('2eec59d8bd','ok',P,"A Synology NAS nearly recovered encrypted data during the GMG lockdown (Nov 5), adding mandatory NAS inspection"),
('2802857d95','ok',P,"The threat actors configured OpenCode to use abliterated versions of Kimi K3 and DeepSeek V4.1"),
('c577cb08fb','ok',P,"The material records 711.72 GB of exfiltrated data and deployment plans targeting 252 hosts across four UK domains."),
('6e4bc4f1c7','ok',P,"DCSync / domain dominance – escalate from initial foothold to full domain control"),
('1acee7fa55','ok',P,"For defenders, the priority remains detecting the underlying malicious behaviors"),
('fccee214de','ok',K,"**Vulnerability Type:** CWE-1390 Weak Authentication **Impact:** Unauthorized access to user data and print jobs, and creation of internal users"),
('224a38da6a','ok',V,"Previdian sensors observed exploitation attempts targeting this vulnerability."),
('f268a68af3','ok',V,"Previdian sensors observed 56 exploitation attempts from 4 unique attacker IPs, first observed on 2026-12-18"),
('22299fcecf','ok',V,"First observed 18 Dec 2026 · Last observed 27 Dec 2026"),
('b313074ca1','ok',K,"to the IP addresses of your Release Stations. If you don’t use Release Stations, set it to `127.0.0.1`."),
('a5e9d43e0f','ok',K,"You are affected if you are running PaperCut NG/MF earlier than 26.0.7 (or 25.0.14 on the 25.x branch), the Application Server is reachable over the network"),
('cc2fcb0044','F16',V,"Prioritize patching and hunt for exploitation attempts against internet-facing systems."),
('b72bf55a5d','ok',K,"Fixes for all of them are available now, and we are not aware of any of them being actively exploited."),
('976b7ae4ad','ok',V,"They do not show that the target was vulnerable or that the attempt succeeded."),
('51f34e4744','ok',K,"is still set to its default (`*`). You don’t have to use Release Stations to be affected."),
('a0d62ab828','ok',K,"turning off legacy authentication stops existing Release Station connections until they're upgraded and configured with the new authentication settings."),
('980033b538','ok',K,"attacker with network access to the Application Server can obtain a valid token for the Release Station XML-RPC interface."),
('84ddc21e42','ok',K,"With it, they could enumerate users and read user details, reset card PINs, create internal users, control print jobs"),
('cdaef96ba3','ok',K,"and attempt credential-guessing attacks against connected directory services."),
('530562b251','ok',K,"We are not aware of any active exploitation of these vulnerabilities. We continue to monitor and will update this bulletin if that changes."),
]
with open(R+'.claims.yaml','w') as f:
    yaml.safe_dump({'claims':[{'claim_id':a,'verdict':b,'source_url':c,'passage':d} for a,b,c,d in rows]},f,allow_unicode=True,sort_keys=False,width=1000)

PC='2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication'
RH='2026-12-27/rhysida-affiliate-built-its-intrusion-framework'
AN='https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/'
F=[
{'code':'F8','category':'needs-more-research','class':'fix','entry':PC,
 'url_or_quote':'Upgrade PaperCut NG/MF to 26.0.7 (25.0.14 on 25.x)',
 'summary':'No sentence or action says the 26.0.7/25.0.14 upgrade does not protect against the current PaperCut attacks. PaperCut\'s 24 December advance notice ('+AN+', read fresh) says "We are aware of targeted exploitation of servers that can be reached from the internet", says to "Temporarily block all inbound connections from the internet to the server", and to be ready to update on 29 December (26.0.8/25.0.15) "even if you have upgraded after the December 10th bulletin". Only references[] points to the 25 December critical entry, so a reader takes 26.0.7 plus two settings as the whole fix, and the Detection line says the bulletin lists no indicators while that notice has a compromise-check list. Fix: add the advance notice as a source and one cited sentence (in place of the duplicate Defender takeaway), and state in the action that internet access stays blocked until 26.0.8/25.0.15.'},
{'code':'F9','category':'surface-contradiction','class':'exploitation','entry':PC,
 'url_or_quote':'said it was not aware of active exploitation',
 'summary':'The entry gives only the 17 December bulletin ("we are not aware of any of them being actively exploited"), but PaperCut\'s later notice of 24 December ('+AN+') says "We are aware of targeted exploitation of servers that can be reached from the internet", with the chain\'s CVE ids unpublished. Fix: qualify the sentence with the later notice and say it does not name which flaws are used.'},
{'code':'F16','category':'org-triage','entry':PC,'claim_id':'cc2fcb0044',
 'url_or_quote':'priority: notable',
 'summary':'Plainly clears the high bar: PaperCut NG/MF is widely deployed print management, the flaw is unauthenticated and affects the default allowed-addresses value (*), Previdian reports attempts since 18 December ("Prioritize patching and hunt for exploitation attempts against internet-facing systems"), and the fix needs an upgrade plus a configuration change outside the regular cycle. Fix: priority high.'},
{'code':'F8','category':'needs-more-research','class':'date','entry':PC,'claim_id':'cdaef96ba3',
 'url_or_quote':'since 18 December, check PaperCut for internal users nobody created',
 'summary':'18 December is only when Previdian\'s sensors first saw attempts; no source bounds compromise there (the flaw was disclosed on 10 December, the 26.0.7 fix shipped 23 November), so the date narrows the compromise check. Fix: drop "since 18 December" or say to search as far back as the logs go.'},
{'code':'F8','category':'needs-more-research','class':'fix','entry':PC,
 'url_or_quote':'upgrade and reconfigure Release Stations in the same maintenance task',
 'summary':'The bulletin\'s "If you can\'t upgrade straight away" table gives an interim step for CVE-2026-94182: "Restrict auth.release-station.allowed-addresses (reduces exposure; upgrade still required)". The action ties that setting to one maintenance task with the upgrade, so a team in a holiday change freeze delays it, though only the legacy-authentication setting disconnects stations. Fix: lead the action with "restrict allowed-addresses now", then upgrade and set the second property together.'},
{'code':'F11','category':'editorial-advisory','entry':PC,
 'url_or_quote':'plan the second setting with the Release Station upgrade',
 'summary':'The Defender takeaway repeats actions[0] ("as that setting disconnects them until then"), and "the second setting" is never introduced in the body (only auth.release-station.allowed-addresses is named there). Cut it.'},
{'code':'F8','category':'needs-more-research','entry':RH,'claim_id':'5405cf6f22',
 'url_or_quote':'uploads to cloud storage',
 'summary':'The egress detection names no sign. Atos records "AzCopy resume unreliability (Oct 24) produced a 6-part exfiltration protocol"; the CloudSEK page the entry cites says "Monitor for AzCopy execution on servers and for large outbound transfers to Azure Blob Storage accounts the organisation does not own." Fix: replace "uploads to cloud storage" with AzCopy on servers and large transfers to unowned Azure Blob accounts, cited.'},
{'code':'F8','category':'needs-more-research','entry':RH,'claim_id':'58f0aa336b',
 'url_or_quote':"code execution through backup software's pre-command feature",
 'summary':'The backup product is not named, so a reader cannot tell who is exposed. The Atos report names the skill "ahsay-precommand-pivot", i.e. Ahsay backup. Fix: "Ahsay backup\'s pre-command feature" (the product name, not the skill name).'},
{'code':'F8','category':'needs-more-research','entry':RH,
 'url_or_quote':'CloudSEK separately assessed with high confidence that a Rhysida affiliate used OpenCode',
 'summary':'The home-region fact on the cited CloudSEK page is missing: "Both collections also reference the same victims, including the US manufacturer and the Swiss tax office described in Hunt.io\'s report." It changes how soon a Swiss public body hunts for this actor, and only references[] carries the link. Fix: extend this sentence with that clause, attributed to CloudSEK\'s affiliate (no source says it is the one Atos examined).'},
{'code':'F11','category':'editorial-advisory','entry':RH,'claim_id':'51c8ef55a4',
 'url_or_quote':'**Triage:** remote-management and backup-platform execution can resemble routine administration',
 'summary':'The Triage line restates the "Management platforms" detection bullet (same telemetry, same source sentence) and gives no discriminator. Cut one of the two.'},
{'code':'F11','category':'editorial-advisory','entry':RH,'claim_id':'2eec59d8bd',
 'url_or_quote':'after one nearly recovered encrypted data',
 'summary':'"one nearly recovered encrypted data" is hard to parse; the source says "A Synology NAS nearly recovered encrypted data during the GMG lockdown". Fix: "after a Synology NAS nearly recovered encrypted data".'},
]
with open(R+'.findings.yaml','w') as f:
    yaml.safe_dump(F,f,allow_unicode=True,sort_keys=False,width=1000)
notes={'model':'Sonnet 5.6 (`claude-sonnet-5-6`)','deltas':[],
 'coverage':'no missed angle found (whole-run checks 19 and 20 belong to shard s1)',
 'retro':['The costliest read was the 42K-character Atos report text, read whole once because 18 claims rest on it.',
          'The PaperCut defect surfaced only through coverage_lookup on the product name; the scope file could print the summary of each entry named in references[].',
          'Cheaper next pass: add that referenced-entry summary to the scope header.'],
 'telemetry':'webfetch_calls=0 websearch_calls=0 bridge_fetches=0 urls_checked=6'}
with open(R+'.notes.yaml','w') as f:
    yaml.safe_dump(notes,f,allow_unicode=True,sort_keys=False,width=1000)
