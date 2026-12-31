import yaml,re
W='work/2026-12-27T1406Z-audit'
X='2026-12-27/cve-2026-152679-xwiki-guest-code-execution-wikimanager'
AR='2026-07-28/cve-2026-16812-arista-velocloud-orchestrator-exploited'
BT='2026-07-08/beyondtrust-rs-pra-preauth-bypass-cve-2026-40138-cluster'
M3='2026-07-10/m365-conditional-access-gaps-railway-lshiy-campaigns'
CB='2026-07-10/citrixbleed-2-dragonforce-iab-kill-chain-stac3725'
RT='2026-08-10/retelit-qilin-italian-telco-cloud-operator-public-sector'
FT='2026-09-10/cve-2025-25249-fortinet-fortios-capwap-pivotc2-rat'
R7='2026-07-26/rapid7-exposed-webdav-delivery-lab-cve-2025-33053-clickfix'
CAT={'F3':'claim-not-supported','F4':'hallucinated-fact','F5':'missing-citation','F8':'needs-more-research','F9':'surface-contradiction','F11':'editorial-advisory','F16':'org-triage','F18':'action-item-discipline'}
L=[]
def f(code,cls,entry,cid,q,s):
    d={'code':code,'category':CAT[code]}
    if cls: d['class']=cls
    d['entry']=entry
    if cid: d['claim_id']=cid
    d['url_or_quote']=q; d['summary']=s
    L.append(d)
# truth
f('F3','version',X,'38e39054c3',"A server that stopped at the first fix for this flaw stays open to two others",
 "GHSA-p7gw gives 17.10.9, 18.4.0 and 16.10.18 as the fixes; GHSA-r68m and GHSA-hcvw are fixed in 16.10.18, 17.10.10, 18.4.1, 18.5.0RC1. On 16.x the first fix (16.10.18) closes all three, so the sentence is false there. Fix: 'A server at 17.10.9 or 18.4.0, the first fixes on those branches, stays open to two others'.")
f('F4','scope',AR,'8dda3b1547',"sourcing_note: Arista does not name the vulnerable component or endpoint.",
 "Arista's own CSAF, linked from advisory 0144 (https://www.arista.com/assets/data/SecurityAdvisories/CSAF/arista_networks_security_advisory_144_CSAF.json), says: '(a) unauthN'ed endpoint for CA rotation, (b) endpoint allows for bash command injection, leading to RCE.' Fix: drop the sentence, or name the unauthenticated CA-rotation endpoint and cite the CSAF (it helps log review).")
f('F3','scope',AR,'127de3920d',"are steps Arista says recovery may include after a compromise, not steps for every upgrade",
 "Arista says nothing of 'not for every upgrade': the advisory lists 'Review recent administrator activity for unexpected changes' under Mitigation and heads the other steps 'Post-Remediation Guidance' ('operators should follow incident-response guidance appropriate for their deployment ... This may include credential rotation'). The clause also contradicts actions[1] and immediate_action, which tell every network-reachable VCO to review/validate. Fix: cut 'not steps for every upgrade'.")
f('F3','attribution',BT,'8dabedc2b4',"sit in the shared authentication subsystem: CVE-2026-40138 stems from improper validation of authentication data and CVE-2026-40139 from improper processing of authentication requests",
 "The NCSC-CH post this fire cites for the sentence (#/posts/12751) has none of 'authentication subsystem', 'improper validation' or 'improper processing'; those words are The Hacker News's, and 'shared' is on no cited page. Fix: split the sentence, cite THN for the root causes, drop 'shared'.")
f('F3','modality',BT,'fbda627970',"CVE-2026-40141 lets a low-privilege authenticated user reach resources beyond their authorization scope",
 "THN: 'could allow an authenticated attacker with limited privileges to access unintended resources or data' and 'exploitation, should it occur, is restricted to accounts with specific permissions'. Both bounds are dropped. Fix: 'could let an authenticated user with limited privileges, and specific permissions, reach ...'.")
f('F4','scope',M3,'6c7c7729a1',"Look for the policy gap in the Conditional Access configuration, not for a changed authentication method.",
 "No cited page says authentication methods were unchanged or need no check; the section's own basis is only that 'No source reports' a change. Telling responders not to look for one is unsupported. Fix: delete ', not for a changed authentication method'.")
f('F3','scope',CB,'4060229ede',"in the cases that progressed the operator used PsExec, Impacket and Mimikatz ... before deploying DragonForce ransomware, contained to a single host",
 "Huntress: 'In cases that progressed, the operator used the backdoor admin to:' lists the tooling, while DragonForce is only 'In the most progressed case we worked' with encryption mitigated 'to the singular host'. The edit makes ransomware deployment plural and contradicts the entry's own summary. Fix: split, e.g. '... in the cases that progressed ...; in the most progressed case it then deployed DragonForce, contained to one host'.")
f('F3','scope',RT,'f3bd9804a8',"No source shows that Retelit left its customers uninformed, as first published.",
 "The cited page's 6 August update: 'numerosi clienti riferiscono di aver scritto a Retelit per chiedere come mai non fosse arrivata alcuna comunicazione in seguito al data breach', and the section's next sentence says 'numerous customers later said that nothing had reached them'. Same text is the record summary. Fix: 'The accounts conflict: Retelit says it informed affected customers; numerous customers told IrpiMedia nothing had reached them.'")
f('F3','attribution',RT,'6cce76108c',"an Italian trade blog, which IrpiMedia credits as having \"riportato la prima volta\" the attack ([Bismark.it, 2026-07-12])",
 "The crediting is on IrpiMedia ('riportato la prima volta dal blog di settore Bismark'); the citation that ends the sentence is Bismark.it, which cannot carry what IrpiMedia says. Low severity. Fix: cite IrpiMedia for the sentence (the Bismark link can stay beside it).")
f('F3','version',FT,'ca748c9ef6',"Affected: ... FortiSwitchManager 7.0-7.2.6, and FortiSASE 25.1.a.2/25.2.b ([SOCRadar, 2026-09-08])",
 "SOCRadar never mentions FortiSASE (0 hits, extract and raw page); its affected list stops at FortiOS and FortiSwitchManager. The FortiSASE versions are on GHSA-mj8x-m8f5-x4w8 ('FortiSASE 25.2.b, FortiSASE 25.1.a.2'), already a source. Fix: cite it for the affected list.")
f('F3','fix',FT,['7d544d32aa','f9ba655587','db33ecbeea'],"Clean an infected device before you rotate its credentials. / Check and clean the device first / first look for and remove an implant, then rotate",
 "SOCRadar says an appliance with confirmed artifacts 'should be treated as compromised, rebuilt or restored from a known-good state, and followed by full credential rotation'; in-place cleaning is on no page, and the first sentence is covered by the Fortinet PSIRT, which says nothing about it. Fix: 'rebuild or restore an infected device, then rotate', cite SOCRadar, and give the action its check ('diagnose sys process list | grep node', 'fnsysctl ls -la /tmp/').")
f('F3','modality',FT,'21822336dd',"title: unauthenticated CAPWAP heap overflow, exploited since July to install the PivotC2 RAT",
 "SOCRadar: 'Active exploitation has been observed since at least July 2026'. The rewritten title drops 'at least' (the summary keeps it). Low severity. Fix: 'exploited since at least July'.")
f('F3','date',R7,'9636e440bb',"event_date: 2026-07-20",
 "(pre-existing) 2026-07-20 is The Hacker News's date; the Rapid7 report, the primary, is dated 2026-07-17 (this fire corrected the source date but not event_date). Fix: set event_date 2026-07-17.")
# missing citation
f('F5','uncited',RT,'33c96a1896',"As of 10 August 2026 Retelit's own press-release index carried no statement about the incident.",
 "Uncited sentence rewritten by this fire. Fix: cite the press-release index, a source of the entry (https://www.retelit.it/it/stampa/comunicati-stampa).")
f('F5','uncited',RT,'63c94cef91',"Retelit's reply also says that evidence compatible with an exfiltration of data has been observed.",
 "Uncited: it follows the paragraph's only citation. It also has no bearing on the correction. Fix: delete it, or cite IrpiMedia.")
f('F5','uncited',RT,['7589c6f518','f93affe488'],"A second path reached public bodies through their own CERT. ... seven weeks after it happened.",
 "The whole CERT paragraph (30 July, Cineca, Lepida, Infocamere, 'seven weeks') carries no citation, and its sentences were rewritten by this fire. The facts are on IrpiMedia. Fix: add the IrpiMedia citation.")
f('F5','uncited',M3,'6597a65356',"It compromised at least 78 accounts across 64 organisations; ... and two policies left in report-only mode.",
 "Follows the paragraph's last citation (The Hacker News) and carries none; the 78/64/55 figures and the policy gaps are Huntress's (2026-07-09). Fix: cite Huntress at the end of the sentence.")
# other editorial
f('F9','scope',X,None,"summary: 'through two WikiManager pages' vs Detection: 'JoinWiki, LeaveWiki and WikiActivityServiceCode pages'",
 "XWiki (GHSA-p7gw) says 'Two pages of WikiManager'; NCSC-CH names three ('JoinWiki, LeaveWiki, and WikiActivityServiceCode'). The entry only says 'XWiki counts two', while the takeaway tells a reader to patch 'the two pages' by hand. Fix: say NCSC names three and which the workaround covers per the linked commit, or say 'check all three'. sourcing_note should also say NCSC adds the page and parameter names and the programming-rights execution, not only the proof-of-concept status.")
f('F8','scope',X,None,"actions[0] 'Find the XWiki servers that visitors without an account can reach and upgrade them' / Exposure 'whose pages a guest can reach'",
 "No cited page says a login-only wiki is unaffected: CVSS is PR:N and affected runs from 5.3-milestone-2 with no such condition, so the action and Exposure line leave closed wikis, where a logged-in user can send the same request, unpatched. Fix: 'Upgrade every XWiki ... , guest-reachable ones first.'")
f('F9','fix',AR,None,"Arista wrote that it was still patching the Hosted and Dedicated ones",
 "Advisory: 'Hosted and Dedicated versions of VCO are being actively patched'; Arista's CNA record for CVE-2026-16812: they 'have already been patched in advance of this notice'. This fire replaced the latter with the former silently, and cves[] says 'affected and patched by Arista'. Fix: state both, or make cves[] and the section agree and say which source says what.")
f('F8','fix',FT,None,"fixed: '... no fixed FortiOS 6.4 build and no customer step for FortiSASE in the vendor advisory'",
 "The advisory has no FortiSASE row at all; Fortinet's CNA record says 'Fortinet remediated this issue in FortiSASE version 25.2.c and hence customers do not need to perform any action' (likewise 25.1.b). A FortiSASE customer cannot tell whether to act. Fix: replace with 'FortiSASE remediated in 25.1.b/25.2.c, no customer action (Fortinet CVE record https://www.cve.org/CVERecord?id=CVE-2025-25249)'.")
f('F9','exploitation',FT,None,"status exploited; affected 'FortiOS 7.0.0-7.0.17' beside the newly added Fortinet PSIRT source",
 "The Fortinet PSIRT page this fire added prints 'Known Exploited | No' (updated Feb 23, 2026) and lists no FortiOS 7.0 row, while the entry states exploitation (CISA KEV, SOCRadar) and 7.0 as affected. Neither difference is surfaced. Fix: one clause saying Fortinet's own page still marks it not exploited and omits 7.0.")
f('F16',None,BT,'621a3b9143',"priority: high",
 "(pre-existing) high on an unexploited flaw reachable only in a non-default authentication configuration, which check 13 names as F16; 'notable' fits unless exploitation is reported.")
f('F9','scope',BT,None,"cves[]/body: CVE-2026-40139 in 'RS/PRA'",
 "(pre-existing) NCSC-CH lists CVE-2026-40139 under Remote Support and PRA, while The Hacker News and BleepingComputer put it in Remote Support only; the entry does not surface the disagreement.")
f('F18','actions',M3,'e6db2d8f57',"actions[2]: Hunt sign-in logs for successful ROPC/legacy-auth authentications ... not tied to a genuine input-constrained device.",
 "(pre-existing) Restates the Triage line's discriminators (ROPC sign-in without MFA; device-code completion from a non-input-constrained device) as an open-ended hunt. Fix: drop actions[2].")
# advisory
f('F11',None,RT,None,"A customer checks its own inbox and contract contact for a June notice before it concludes that none was sent.",
 "Changes little for a responder and reads as a gloss on the dispute. Fix: cut it, or say 'Retelit customers: search for a June notice and ask your contract contact'.")
f('F11',None,M3,None,"No source reports that the attackers changed a tenant's MFA settings, so the mapping to MFA modification is withdrawn.",
 "Technique-mapping narration and a repeat of the scoping gaps already in the body; the record summary also omits the removal of Continuous Access Evaluation. Fix: make the record internal, or state only what a responder does differently.")
f('F11',None,FT,None,"record summary and headline: 'months-old'",
 "The record summary is narrower than its section (omits the workaround, the missing 6.4 fix and the clean-first advice), and the headline uses an age ('months-old') where check 8 wants a date. Fix: widen the summary or narrow the section; write 'flaw patched in January'.")
f('F11',None,AR,None,"record summary (Arista, 2026-12-27T15:15:54Z)",
 "Narrower than its section: it does not state the change to the rotation/review guidance ('not steps for every upgrade'), which is the part a responder acts on. Fix: state it or drop it from the section.")
f('F11',None,BT,None,"record summary: 'The two bypasses work only where a specific, non-default authentication configuration is enabled, and BeyondTrust has not said which one.'",
 "Restates what the entry already said and omits the actual correction: the SAML/OIDC link was a guess and must not be used to rule a deployment out. Fix: say that in the summary.")
open(W+'/verification.iter1.s6.findings.yaml','w').write(yaml.safe_dump(L,allow_unicode=True,sort_keys=False,width=4000))
ids=set(re.findall(r'entry: "?([0-9]{4}-[0-9]{2}-[0-9]{2}/[a-z0-9-]+)',open(W+'/scope.iter1.s6.yaml').read()))
print('findings',len(L),'unknown entries',{d['entry'] for d in L}-ids)
rows={r['claim_id']:r['verdict'] for r in yaml.safe_load(open(W+'/verification.iter1.s6.claims.yaml'))['claims']}
named={}
for d in L:
    c=d.get('claim_id')
    for x in (c if isinstance(c,list) else [c] if c else []): named[x]=d['code']
print('rows F without finding',{k:v for k,v in rows.items() if v!='ok' and named.get(k)!=v})
print('finding names ok row',[k for k in named if rows.get(k)=='ok'])
