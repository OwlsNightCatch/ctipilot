import yaml
W="/home/user/ctipilot/work/2026-12-27T1406Z-audit/"
FSB="2026-07-13/fsb-centre-16-static-tundra-router-hijacking-advisory"
UBI="2026-08-28/ubiquiti-unifi-bulletin-067-22-cves-three-cvss10"
CAP="2026-08-01/captivecrunch-storm-2945-hospitality-captive-portal-rat"
FMC="2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix"
NAB="2026-09-07/cve-2026-86206-86207-86218-n-able-n-central-third-chain"
ART="2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse"
ACR="2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve"
HEL="2026-07-10/helix-data-extortion-devicecode-vishing-sharepoint-exfil"
WEB="2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root"
F=[]
def f(code,cat,entry,q,summ,cid=None,cls=None):
    d={"code":code,"category":cat}
    if cls: d["class"]=cls
    d["entry"]=entry
    if cid: d["claim_id"]=cid
    d["url_or_quote"]=q; d["summary"]=summ
    F.append(d)
# Webmin
f("F4","hallucinated-fact",WEB,"summary: \"the finder has announced its proof of concept for when a fixed release is out\"",
  "Planck announced the PoC but is not the finder. Its README (raw.githubusercontent.com/0x45dd/CVE-2026-156569/main/README.md): \"This vulnerability was discovered by Prismiq Security, not by Planck Defense and Aerospace.\" VulnCheck credits \"Prismiq Security, Ilia Ross, Jamie Cameron\". Fix: \"Planck, which built its own proof of concept, said it would publish it once a fixed release is out\". The brief's note calling it the finder's repository is wrong too.",
  cid="79b0207662",cls="attribution")
f("F4","hallucinated-fact",WEB,"change line: \"Install it now: the finder announced its proof of concept for when a fix exists.\"",
  "Same error on the most-read sentence: the announcing party is Planck, which states \"This vulnerability was discovered by Prismiq Security, not by Planck Defense and Aerospace.\" Fix: replace \"the finder\" with \"Planck\".",
  cid="6f72dd70b8",cls="attribution")
f("F3","claim-not-supported",WEB,"\"**Defender takeaway:** install 2.690 now, before the announced proof of concept appears, and keep Webmin off untrusted networks ([Webmin, 2026-12-25](.../webmin-2.690-and-usermin-2.590-released/))\"",
  "The 2.690 release notes are a list of fixes; they say nothing about a proof of concept or about keeping Webmin off untrusted networks. Both are on Planck's README (\"Limit access to the Webmin port (10000 by default) to a VPN or trusted addresses.\"; the proof-of-concept banner). Fix: cite the README on this line (beside or instead of the release notes).",
  cid="733691bed6",cls="exploitation")
f("F11","editorial-advisory",WEB,"\"The release also fixes a flaw where a logged-in user who opens a malicious link can have commands run as root ([Webmin, 2026-11-16](https://webmin.com/security/))\"",
  "A clause about the 2.690 release is labelled with a date a month before that release. The label is the page's publication date and may stay, but the prose should name the day the page was read (\"Webmin's security page, read 2026-12-27, lists ...\").")
# FSB
f("F3","claim-not-supported",FSB,"sourcing_note: \"CERT Polska, the UK and the EU attribute it to FSB Centre 16\"",
  "CERT Polska's report never names FSB, Centre 16 or Russia; it says the infrastructure \"shows a high degree of overlap with the infrastructure used by the activity cluster publicly known as 'Static Tundra' (Cisco), 'Berserk Bear' (CrowdStrike)...\". BleepingComputer's 'CERT-PL linked it to the Berserk Bear FSB hacking group' is a link, not an attribution, and the entry's own new section says \"found a high overlap\". Fix: \"CERT Polska found infrastructure overlap with the Static Tundra/Berserk Bear cluster; the UK and the EU attribute it to FSB Centre 16\".",
  cid="edd278cdd8",cls="attribution")
f("F3","claim-not-supported",FSB,"\"The advisory gives two example OIDs to watch: `1.3.6.1.4.1.9.9.96.1.1` ... and `1.3.6.1.4.1.9.9.96.1.1.1.1.5`\"",
  "The next citation after this sentence is Cisco Talos, so it carries the sentence; the Talos page has no 1.3.6.1.4.1.9.9.96 OID at all. Only the joint advisory PDF has them (\"Example OIDs include: 1.3.6.1.4.1.9.9.96.1.1 (Cisco Config Copy)\"). Fix: cite the joint advisory at the end of this sentence.",
  cid="393bb7c908",cls="uncited")
f("F3","claim-not-supported",FSB,"\"ANSSI documents French Turla victims including Ministry of Armed Forces webmail accounts compromised since 2017, ... and an advanced-technology company in 2025 ... ([CERT-FR, 2026-07-13](https://www.cert.ssi.gouv.fr/cti/CERTFR-2026-CTI-005/))\"",
  "The cited HTML page (read raw) has only the sector list \"ministries, entities in the diplomatic, defence, justice, and technology sectors\"; no 2017, Moscow Embassy, 2019 or 2025 case. Those are in the report it links, https://www.cert.ssi.gouv.fr/uploads/CERTFR-2026-CTI-005.pdf, which for 2025 speaks of activity potentially linked to Turla against an \"entity working on advanced technologies\" (not a confirmed victim company). Fix: cite the PDF and say activity against an entity, not a victim company.",
  cid="ccff9001f9",cls="scope")
f("F3","claim-not-supported",FSB,"\"France links the 2025 technology-sector case to Turla only potentially ([CERT-FR, 2026-07-13](https://www.cert.ssi.gouv.fr/cti/CERTFR-2026-CTI-005/))\"",
  "The new correction cites the HTML page, which mentions neither 2025 nor 'potentially'. The statement is on page 4 of the linked PDF (/uploads/CERTFR-2026-CTI-005.pdf). Fix: cite the PDF.",
  cid="b74690f1ac",cls="scope")
f("F11","editorial-advisory",FSB,"record summary 2026-12-27T15:22:48Z vs section",
  "The record summary states only the SNMP, Cisco flaw and Smart Install points; the section also states the Poland attribution dispute and the French 'potentially' wording.")
# Ubiquiti
f("F3","claim-not-supported",UBI,"\"NCSC Switzerland's Cyber Security Hub relays Ubiquiti's Security Advisory Bulletin 067 ([Ubiquiti, 2026-08-27](https://community.ui.com/releases/Security-Advisory-Bulletin-067/...))\"",
  "This citation, added by the fire, is to a vendor page that serves a 'Loading Ubiquiti Community' script shell (the sourcing_note says the bulletin could not be read), and a vendor bulletin cannot carry that NCSC relays it. Fix: cite https://security-hub.ncsc.admin.ch/#/posts/12880, which names the bulletin URL as its source advisory.",
  cid="7e071ac8ba",cls="uncited")
f("F8","needs-more-research",UBI,"cves[CVE-2026-77550].affected \"Cloud Keys, NVRs, Dream Machines, Dream Routers, Cloud Gateways, Enterprise Fortress Gateway, Dream Wall and Express 7 before 5.1.31\"; section: \"Cloud Keys, network video recorders, Dream Machines, gateways, Dream Wall and Express 7\"",
  "Heise lists \"Enterprise Network Video Recorders, Enterprise Network Attached Storage, Dream Machines, Enterprise Firewall Core, Dream Routers, ...\" before 5.1.31. Enterprise Network Attached Storage (5.1.31, separate from Network Attached Storage 5.1.32) and Enterprise Firewall Core are missing from the record and section, and the section drops Dream Routers, while saying the first version left console versions out. Decides who is exposed and which build to check. Fix: name them.")
f("F8","needs-more-research",UBI,"actions[0] \"Patch every UniFi OS Server, Protect, Talk, Access, Network and Connect deployment to the fixed releases now: ...\"; body \"Vendor patches are available for the full set\"",
  "Connect gets no version, and no surface gives the fix for UniFi Enterprise Audio/Video Bridge although the entry names it affected. Heise: \"Audio/Video Bridge vor Version 1.0.11 (CVE-2026-77552, CVSS 9.8)\" (unauthenticated command injection), \"Protect AI Key vor Version 2.2.6\", \"UID Enterprise Agent vor Version 1.62.1\", \"Connect Display Cast Pro vor Version 1.0.111\", \"Connect Application vor Version 3.24.22\". A reader cannot tell the patched build for these. Fix: add them to the fixed-version sentence and Connect 3.24.22 to the action.")
f("F9","surface-contradiction",UBI,"\"A further ten CVEs score 9.9–9.8 (CVSS 3.1)\"",
  "(pre-existing) NCSC-CH scores CVE-2026-77539 9.1; Heise scores it 9.9, which would make eleven. The entry resolves the difference silently in favour of NCSC.")
f("F11","editorial-advisory",UBI,"record summary \"The hardware consoles have their own fixed versions, which the first version left out.\"",
  "The record declares classification, verification, sourcing_note and summary changes and the section also corrects the attribution of the earlier-attack remark to Heise; the summary states neither.")
# CaptiveCrunch
f("F3","claim-not-supported",CAP,"\"Microsoft calls the renewed activity consistent with reporting by Black Lotus Labs that several managed service providers for the hospitality sector are implicated\"",
  "The page keeps a hedge the entry drops: \"consistent with reporting from Black Lotus Labs suggesting that multiple hospitality managed service providers are implicated\". Fix: \"... Black Lotus Labs reporting suggesting that several ... are implicated\".",
  cid="46e46f83ee",cls="modality")
f("F11","editorial-advisory",CAP,"\"No cited page names government or diplomatic travellers as targets of this campaign, as first published.\"",
  "Record-keeping narration that reads garbled ('as first published' attaches to the wrong verb). Say it once in the past tense, naming the statement replaced (\"An earlier version said government and diplomatic staff were named targets; no source says so.\"). The record summary also omits this removal.")
# ARTEX
f("F18","action-item-discipline",ART,"actions[0] \"... review the accounts created since 2026-10-13 and every Okta Verify enrollment on them, and disable those that no known user can confirm.\"",
  "(low confidence) Expel asks only to review (\"review accounts created since October 13, 2026, and any Okta Verify enrollments on them\") and names the sign as \"New self-registered accounts that quickly enroll Okta Verify and start SSO sign-ins match what we saw\". On a public self-registration org, 'no known user can confirm' would disable legitimate members, against the section's own \"not suspect in themselves\". Fix: disable those matching Expel's pattern.",
  cid="adbef3ab6c",cls="actions")
f("F11","editorial-advisory",ART,"\"and the action now asks for that review instead of removing every self-created account\"",
  "The section narrates the edit of the action (check 10d) and repeats the action. Fix: delete the clause.")
# Acronis
f("F11","editorial-advisory",ACR,"summary \"(1.9.4 has no fixed build, so Acronis says to downgrade)\"",
  "The fire removed \"as of 2026-12-15\" from this status, which can change. Restore a date (\"as of <date>\").")
# FMC
f("F11","editorial-advisory",FMC,"section 2026-12-27T15:05:03Z \"Talos attributes the Qilin deployment to the actor it tracks as UAT-11988, whose later actions matched those of Qilin affiliates\"",
  "Restates the 2026-09-13 section inside a correction about CVE-2026-20324 and the record summary does not state it. Cut it, or say what it corrects.")
# N-able
f("F11","editorial-advisory",NAB,"section 2026-12-27T15:05:03Z \"not to CVE-2026-86218, for which the urgent action first gave it ... before Hotfix 4\"",
  "\"for which the urgent action first gave it\" reads as broken wording, and the chain that justifies the audit (CVE-2026-86206/86207) was closed by Hotfix 3, not Hotfix 4. Suggest: \"... not to CVE-2026-86218, as the immediate-action text first said. Keep the account audit, since that chain was open until Hotfix 3.\"")
# Helix
f("F9","surface-contradiction",HEL,"summary \"Operators phone a target impersonating their named manager (spoofed caller-ID), walk them through an Entra ID device-code sign-in\"; title \"pairs manager-impersonation vishing with device-code phishing\"; Triage \"an unfamiliar manager-impersonation call, then a device-code sign-in\"",
  "The new section says \"The impersonation of the target's own manager is documented for one confirmed call, not for every case.\" The summary, title and Triage still give it as the method and as the first step of the detection sequence, so a hunt that requires that call misses other cases (ReliaQuest: \"Where vishing wasn't confirmed, social engineering remains the working hypothesis\"). Fix: word them as 'in one confirmed case' and drop the call from the required sequence.")
f("F3","claim-not-supported",HEL,"\"All details come from ReliaQuest, and other coverage relays them ([ReliaQuest, 2026-07-08](https://reliaquest.com/blog/threat-spotlight-helix-new-name-in-data-extortion-ecosystem))\"",
  "ReliaQuest's post carries no statement that other coverage relays its details; the relay is BleepingComputer's, not cited here. The sourcing_note already says it. Fix: delete the sentence (it is provenance narration) or cite BleepingComputer.",
  cid="270e8fcfa8",cls="attribution")
f("F3","claim-not-supported",HEL,"\"In one confirmed case the operator impersonated the target's actual manager by name on a spoofed caller-ID and talked them through entering a device code into Chrome\"",
  "(low confidence) The confirmed case reads \"the caller impersonated the target user's manager and walked them through entering a device code into Chrome\"; caller-ID spoofing by name is a separate general remark (\"we've even seen the group spoof a target's direct manager by name on caller ID\"), and BleepingComputer says \"In some cases\". The entry binds both to one call. Fix: say the group has been seen spoofing the manager on caller ID, separately from the confirmed case.")
open(W+"verification.iter1.s5.findings.yaml","w").write(yaml.safe_dump(F,sort_keys=False,width=10000,allow_unicode=True))
P=W+"verification.iter1.s5.claims.yaml"
s=yaml.safe_load(open(P))["claims"]
for r in s:
    if r["claim_id"]=="edd278cdd8": r["verdict"]="F3"
open(P,"w").write("claims:\n"+"".join("- "+yaml.safe_dump(r,default_flow_style=True,width=10000,allow_unicode=True,sort_keys=False).strip()+"\n" for r in s))
notes={"model":"Sonnet 5.6 (`claude-sonnet-5-6`)",
 "coverage":"No missed angle found in shard s5 (whole-run checks 19 and 20 belong to s1).",
 "retro":["The CERT-FR HTML page carries only a summary; finding that the details sit in the linked PDF cost several reads because the PDF cache decode was garbled.",
  "cves[] rows marked cve_uncached (CVE-2026-20324) carried the id in the raw advisory page, so the flag cost a fresh fetch for nothing.",
  "A scope row naming, per claim, the citation that covers it in the paragraph would settle 'covered' adjacency calls without opening the entry."],
 "telemetry":"webfetch_calls=5 websearch_calls=1 bridge_fetches=19 urls_checked=27"}
open(W+"verification.iter1.s5.notes.yaml","w").write(yaml.safe_dump(notes,sort_keys=False,width=10000,allow_unicode=True))
print(len(F))
