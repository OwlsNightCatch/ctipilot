import json, re, glob, html
W='work/2026-12-27T1406Z-audit'
U=dict(irp="https://irpimedia.irpi.eu/retelit-operatore-cloud-e-telecomunicazioni-attacco-informatico/",
 ret="https://www.retelit.it/it/stampa/comunicati-stampa",
 nx="https://security-hub.ncsc.admin.ch/#/posts/13402",
 p7="https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-p7gw-pf6q-2q8x",
 r6="https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-r68m-9j4f-xcvp",
 hc="https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-hcvw-m582-qfw5",
 m2="https://github.com/xwikisas/xwiki-pro-macros/security/advisories/GHSA-2m38-cvpc-75xg",
 cf="https://www.cisa.gov/news-events/alerts/2026/09/09/cisa-adds-four-known-exploited-vulnerabilities-catalog",
 sr="https://socradar.io/blog/cve-2025-25249-pivotc2-fortigate-rat",
 fg="https://fortiguard.fortinet.com/psirt/FG-IR-25-084",
 nb="https://security-hub.ncsc.admin.ch/#/posts/12751",
 thn="https://thehackernews.com/2026/07/beyondtrust-patches-critical-auth.html",
 bc="https://www.bleepingcomputer.com/news/security/beyondtrust-warns-of-critical-flaws-in-remote-access-software/",
 hd="https://www.huntress.com/blog/device-code-phishing-evolving-threats",
 ha="https://www.huntress.com/blog/conditional-access-misconfigurations",
 ar="https://www.arista.com/en/support/advisories-notices/security-advisory/24364-security-advisory-0144",
 cs="https://www.arista.com/assets/data/SecurityAdvisories/CSAF/arista_networks_security_advisory_144_CSAF.json",
 r7="https://www.rapid7.com/blog/post/tr-exposed-webdav-malware-delivery-lab-analysis/",
 te="https://thehackernews.com/2026/07/exposed-server-reveals-ai-assisted.html",
 zt="https://status.zerotier.com/api/posts/PEAUZTB",
 sw="https://www.securityweek.com/f5-patches-over-50-vulnerabilities/",
 hu="https://www.huntress.com/blog/citrixbleed-2-dragonforce-ransomware",
 jv="https://jvn.jp/en/jp/JVN87281170/")
R = """
e2891d6190|ok|irp|Retelit ha inviato a IrpiMedia una richiesta di precisazioni che pubblichiamo integralmente
4977fe4912|ok|irp|con un primo post sul proprio sito l’**11 luglio 2026**. Solo il 14 dello stesso mese, con un secondo post, il gruppo ha pubblicato anche alcuni file
6cce76108c|F3|irp|A quasi due mesi dalla scoperta dell’attacco, riportato la prima volta dal [blog]
9faec61b95|ok|irp|Sono tuttora in corso approfondite analisi tecniche e forensi su quanto avvenuto.
7a3580bb82|ok|irp|numerosi clienti riferiscono di aver scritto a Retelit per chiedere come mai non fosse arrivata alcuna comunicazione
b66dd66057|ok|irp|il numero complessivo dei file: 270mila. Sebbene sia indicata una dimensione di 0 gigabyte, IrpiMedia stima si tratti di almeno 300
b84474faee|ok|irp|l’azienda non ha mai fatto un comunicato stampa né riconosciuto pubblicamente l’incidente informatico
17c56676c8|ok|irp|Non è noto il momento in cui è avvenuto l’attacco, rivendicato da Qilin con un primo post sul proprio sito
dc9d44f71b|ok|irp|Retelit ha confermato a IrpiMedia l’attacco
4a988d7fc0|ok|irp|L’attacco informatico attribuito al gruppo criminale Qilin è avvenuto lo scorso 8 giugno, come notificato alle autorità competenti
838f3a8f15|ok|irp|Retelit non ha nascosto quanto avvenuto.
bd1a49c777|ok|irp|Al contrario, ha prontamente informato i clienti impattati, l’Agenzia per la Cybersicurezza Nazionale (ACN)
5ce3ee0900|ok|irp|Retelit ha inoltre istituito una War Room coordinandosi con ACN e CSIRT
5c68655c84|ok|irp|localizzata in 3 dei 38 data center Retelit dislocati sul territorio nazionale e pari a circa il 7% dei sistemi distribuiti nei data center
33c96a1896|F5|ret|Comunicati stampa direttamente da retelit
f25156865d|ok|irp|numerosi clienti di Retelit hanno contattato la nostra redazione per lamentare la gestione dell’incidente da parte dell’azienda
56a4d7599d|ok|irp|periodo nel quale l’azienda ha verosimilmente scoperto e comunicato ai propri clienti la compromissione
7589c6f518|F5|irp|è invece venuta a conoscenza dell’incidente informatico solamente il 30 luglio
f93affe488|F5|irp|Tra questi anche **Cineca**, **Lepida** e **Infocamere**.
05a97faa6f|ok|irp|Un documento interno all’azienda, che *IrpiMedia* ha potuto consultare e nel quale è descritto l’incidente informatico, risale invece ai primi giorni di giugno
f3bd9804a8|F3|irp|In seguito alla comunicazione diramata dal Cert Agid alla fine di luglio, numerosi clienti riferiscono di aver scritto a Retelit
63c94cef91|F5|irp|In base alle informazioni attualmente disponibili, sono state osservate evidenze compatibili con una esfiltrazione di dati.
c8e9b9a342|ok|irp|Un’azienda del Nord Est avrebbe invece «perso irrimediabilmente» tutte le informazioni
5ed553d37d|ok|nx|fail to properly escape user-supplied input before it is reparsed as wiki syntax
ccb6230589|ok|nx|allowing unauthenticated guest users to execute arbitrary code on the server.
3be544eccc|ok|nx|**Current exploitation status**: Proof of Concept Available
5ba1461a2c|ok|p7|Two pages of WikiManager exposes vulnerabilities allowing to perform RCE by a guest user.
374ea42275|ok|hc|The vulnerability has been patched in XWiki 16.10.18, 17.10.10, 18.4.1 and 18.5.0RC1.
39080ffd0c|ok|p7|affected >= 5.3-milestone-2 · patched 17.10.9,18.4.0,16.10.18
ece0db7958|ok|r6|affected >= 3.5-milestone-1, < 16.10.18 · patched 16.10.18
59a36e5760|ok|hc|affected >= 1.1-rc-2 · patched 17.10.10,18.4.1,18.5.0-rc-1,16.10.18
d2942ec124|ok|m2|affected >= 1.23.2 · patched 1.31.3
f647dc878d|ok|p7|Published: 2026-12-15T14:09:39Z
731e6d6efe|ok|nx|the injected content executes under the page's admin content author with programming rights, yielding arbitrary Groovy execution
05de17c75b|ok|p7|Standard XWiki setup is required.
38e39054c3|F3|r6|The issue has been patched on XWiki 18.5.0RC1, 18.4.1, 17.10.10, and 16.10.18.
a53783d20e|ok|hc|The vulnerability can only be exploited if the wiki uses multilanguage and has the panel displayed.
ed772a8bb9|ok|m2|The macro id `confluence_float` interpolates `$wikimacro.parameters.width` directly into the `width` parameter
95c64afca0|ok|nx|**Prerequisites:** Network access to the WikiManager pages (JoinWiki, LeaveWiki, WikiActivityServiceCode)
ba5ca8f797|ok|p7|edit the two impacted pages by performing the same changes provided in the referenced commit.
c5f186079c|ok|nx|A guest can inject wiki macro syntax through the `wikiId`/`wikiName` request parameters
b190b17a69|ok|p7|An attack can be performed by a guest user.
7f44007c6f|ok|nx|Successful exploitation allows unauthenticated attackers to gain full system control over the XWiki server
21822336dd|F3|sr|Active exploitation has been observed since at least July 2026 and is still ongoing.
ea58c85e53|ok|sr|a Node.js Remote Access Trojan (RAT) designed specifically as a FortiGate post-exploitation
7f9fc56b73|ok|sr|CVE-2025-25249 (Critical – CVSSv3: 9.8 as per
25c829722c|ok|sr|The threat actors targeted more than **30,000 IP addresses**, leading to the exploitation and **infection of 178 devices with PivotC2**.
db33ecbeea|F3|sr|Any appliance with confirmed artifacts should be treated as compromised, rebuilt or restored from a known-good state
74d2e56100|ok|fg|| FortiSwitchManager 7.2 | 7.2.0 through 7.2.6 | Upgrade to 7.2.7 or above |
d5c639ba36|ok|cf|Fortinet Multiple Products Heap-based Buffer Overflow Vulnerability
6ddcb34a2b|ok|sr|The daemon listens on UDP port 5246 (CAPWAP Control) for incoming control traffic.
ca748c9ef6|F3|sr|7.0.0-7.0.17, 6.4 (all versions), and FortiSwitchManager 7.2.0-7.2.6 and 7.0.0-7.0.5.
a5046d7bb2|ok|fg|block CAPWAP-CONTROL access to port 5246 to 5249 through a local-in policy.
a80f8432d1|ok|sr|the client sends a ***HEARTBEAT*** frame every 30 seconds by default
e6be2acd0d|ok|sr|PivotC2 establishes a persistent outbound TLS connection to a remote command-and-control (C2) server.
24cebe27bc|ok|sr|Patching closes the exploitation path but does not remove an implant that is already running or the credentials that were already harvested.
f9ba655587|F3|sr|rebuilt or restored from a known-good state, and followed by full credential rotation.
48c940759c|ok|sr|a target list of over 30,000 FortiGate IP addresses, 178 of which were confirmed to be exploited and infected with PivotC2
40429fadfb|ok|fg|2026-02-23: removed FortiOS 6.4.17 from fixed version
7d544d32aa|F3|fg|For each interface, remove "fabric" access. For example change :
dde262454a|ok|nb|Exploitation of the critical authentication bypasses requires specific, non-default authentication configurations
258856a47e|ok|thn|Remote Support RS 25.3.2 or lower (Fixed in RS 25.3.3 and above)
548fd38e9d|ok|nb|configurations, which have not been made public, to be enabled on the target appliance.
621a3b9143|F16|thn|the successful exploitation of CVE-2026-40138 and CVE-2026-40139 hinges on a specific authentication configuration being enabled.
9e4b8e81db|ok|nb|Two critical pre-authentication vulnerabilities have been disclosed in BeyondTrust Remote Support (RS) and Privileged Remote Access (PRA).
8dabedc2b4|F3|nb|CVE-2026-40139 CVSS4.0: 9.2 (CRITICAL) - Critical Pre-Authentication Vulnerability in BeyondTrust Remote Support and Privileged Remote Access
fbda627970|F3|thn|In the case of CVE-2026-40141, exploitation, should it occur, is restricted to accounts with specific permissions.
5b1a5d807e|ok|bc|A patch has been applied to all RS/PRA cloud customers as of April 21, 2026.
98b8c54c45|ok|thn|BeyondTrust makes no mention of the vulnerabilities being exploited in the wild.
02fe916f35|ok|nb|requires specific, non-default authentication configurations, which have not been made public
09dee3bdf0|ok|bc|Self-hosted customers should apply the April security rollup patch for the affected version
36ddf89c0e|ok|bc|gain unauthorized access to the appliance under specific configurations.
3303448670|ok|ha|The strong authentication setting (`userStrongAuthClientAuthNRequired`) enforces authentication at the client level
e6db2d8f57|F18|ha|blocks ROPC flows from succeeding even when the credentials are correct.
1559139830|ok|ha|OAuth device code flow was designed for input-constrained devices like smart TVs and printers
6597a65356|F5|ha|of the 78 compromised accounts, 55 had active Conditional Access policies requiring MFA.
4b8544ffca|ok|hd|Assume MFA alone is not enough when the attacker is abusing a legitimate Microsoft flow
4ee6f08c75|ok|hd|Are those sign-ins clustered around device code flows?
64e267a317|ok|ha|Some had scoped MFA to specific apps like Microsoft Admin Portals, but not "All Cloud Apps,"
1c564a8f2c|ok|ha|Two had MFA in report-only mode, meaning it was configured but never actually enforced.
152b1ebf18|ok|hd|Revoke sessions and tokens quickly when suspicious device code abuse is identified.
6c7c7729a1|F4|ha|Some had MFA configured to require only from untrusted locations, and the attacker's IP had been mislabeled as US-based.
8dda3b1547|F4|cs|Two issues: (a) unauthN'ed endpoint for CA rotation, (b) endpoint allows for bash command injection, leading to RCE.
fee1545e99|ok|ar|VCO is exposed by default. There is no configuration that can prevent the exposure.
f10909b0f9|ok|ar|This may include credential rotation, review of administrator activity, validation of managed device state
b3084d0afa|ok|ar|VCO 7.0.x releases prior to 7.0.0.1
48a097de49|ok|ar|Hosted and Dedicated versions of VCO are being actively patched.
127de3920d|F3|ar|Review recent administrator activity for unexpected changes.
81294fc237|ok|ar|Updated Affected Platforms to include: VeloCloud Orchestrator Hosted
8b17bf6ca6|ok|r7|the technique abuses .url shortcut behavior to launch a legitimate signed Windows binary
9636e440bb|F3|r7|date_published: "2026-07-17"
df37ff2714|ok|r7|When invoked, that utility launches several child processes by name.
700594b506|ok|te|The operator's own README claims this runs with no SmartScreen or Mark-of-the-Web warning
ba01d537f5|ok|r7|These tests included Unicode spoofing, right-to-left override (RTLO) characters, double extensions
82d4e9ced3|ok|r7|8. NO SmartScreen, NO MoTW warnings!
4d2e066d87|ok|zt|Users should create new ZeroTier networks and migrate all devices.
3adec6ceeb|ok|zt|the threat actor could have accessed ZeroTier-hosted controller keys.
f03e651a9f|ok|zt|We cannot confirm if these keys were accessed and we have no evidence of this occurring.
8e276720d8|ok|zt|If you run your own controller, your controller keys were never held by ZeroTier, and your networks are unaffected.
6434b796af|ok|zt|All new networks created after this notice are built on new ZeroTier-hosted controller keys
4c42a9a3ca|ok|zt|**Self-hosted controllers**: If you run your own controller, your controller keys were never held by ZeroTier
dd3db36de6|ok|sw|None of these vulnerabilities appears to have been exploited in the wild.
352e586767|ok|sw|over 19 high-severity and 32 medium-severity vulnerabilities impacting BIG-IP, BIG-IQ, and NGINX.
4060229ede|F3|hu|In the most progressed case we worked, the operator reached the goal line.
e153cd5aef|ok|hu|In cases that progressed, the operator used the backdoor admin to:
ebf5c8462c|ok|jv|The developer states that attacks exploiting CVE-2026-139968 and CVE-2026-144980 have been observed.
"""
def norm(s):
    s=html.unescape(re.sub(r'<[^>]+>',' ',s))
    s=s.replace('\\','').replace('*','')
    return re.sub(r'\s+',' ',s).strip().lower()
blob=[norm(open(f,errors='replace').read()) for f in glob.glob(W+'/quote-bodies/*.txt')]
blob+=[norm(open(f,errors='replace').read()) for f in glob.glob(W+'/verify.iter1.s6.arista-csaf.txt')]
rows=[];miss=[]
for line in R.strip().splitlines():
    cid,v,u,p=line.split('|',3)
    if not any(norm(p) in b for b in blob): miss.append((cid,p))
    rows.append('- {claim_id: "%s", verdict: %s, source_url: %s, passage: %s}'%(cid,v,json.dumps(U[u]),json.dumps(p[:200],ensure_ascii=False)))
ids=re.findall(r'claim_id: "([0-9a-f]{10})"',open(W+'/scope.iter1.s6.yaml').read())
have=[r.split('"')[1] for r in rows]
print('scope',len(ids),'rows',len(rows),'missing',set(ids)-set(have),'extra',set(have)-set(ids))
for m in miss: print('NOTFOUND',m)
print('long',[r.split('"')[1] for r,l in zip(rows,R.strip().splitlines()) if len(l.split('|',3)[3])>200])
open(W+'/verification.iter1.s6.claims.yaml','w').write('claims:\n'+'\n'.join(rows)+'\n')
