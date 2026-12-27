import json
S="/home/user/ctipilot/work/2026-12-27T1406Z-audit"
def lead(f,o,p): return {"finding":f,"outcome":o,"passage":p}
E=[]
def add(entry,verdict,defect=None,gt=None,url=None,passage="",note=None,leads=None):
    d={"entry":entry,"verdict":verdict,"defect":defect,"ground_truth":gt,"ground_truth_url":url,"passage":passage}
    if note: d["note"]=note
    if leads: d["leads_6a"]=leads
    E.append(d)
calif="https://blog.calif.io/p/no-country-for-old-passwords"
add("2026-08-08/cve-2026-65400-macos-screen-sharing-auth-state-bypass","imprecision",
 "F3 (claim 0247ab4c17), section 2026-08-11T04:45:00Z: the sentence 'screensharingd ... runs as root, so an attacker does not land in the account they authenticated as, but can reach every account on the machine and install what they like' is cited to Huntress only; that wording and reasoning are Calif's, Huntress says only that the flaw allows reading and writing arbitrary files as root. Fix: cite Calif for the sentence. F5 (low confidence, claim b674fee280), section 2026-08-16: 'Legitimate administrative screen sharing arrives from known internal ranges or a VPN concentrator and binds to a real operator identity' is on no cited page. Advisory (pre-existing): published record summaries of this entry carry pipeline wording ('Update to this pipeline's 2026-08-08 entry', 'this entry reports both', 'this pipeline covered').",
 "Calif, not Huntress, states that screensharingd runs as root and that the attacker is not confined to the account.",calif,
 "`screensharingd`, the program answering those connections, runs as `root`, the account that can do anything, so an attacker did not stop at your account.",
 leads=[
  lead("F3 (fix): the 40,000-Macs figure attributed to the researcher Calif relays (section)","held","The researcher who started all this found around [40,000 Macs](https://x.com/osxreverser/status/2086090322459730169) with Screen Sharing reachable from the Internet."),
  lead("F3 (fix): record summary aligned with the section","held","The researcher who started all this found around [40,000 Macs](https://x.com/osxreverser/status/2086090322459730169) with Screen Sharing reachable from the Internet."),
  lead("unread claim 14a6df669a (section 2026-12-20: Calif explains the number by offices, labs and rack-mounted Mac minis)","held","That number is high because Screen Sharing is the sort of thing that gets switched on in offices, labs, and rack-mounted Mac minis"),
  lead("unread claim 706dec0893 (record 2026-12-20: Apple's hedge, root access from NCSC-NL, Calif's figure)","held","In al deze gevallen was root toegang verkregen op het getroffen systeem en een Monero crypto miner geplaatst."),
 ])
add("2026-09-08/stylesmuggler-cve-2026-75650-magento-adobe-commerce-rce","imprecision",
 "(low confidence) F5 (claim cd252b5487): cves[].status carries `poc-public`, which no cited page of the entry states. Public PoC repositories do exist, so the status is true; the fix is a citation (or nothing if the status vocabulary needs none).",
 "A public Docker lab reproducing the unauthenticated RCE exists; the entry cites no page saying so.","https://github.com/dinosn/cve-2026-75650-magento-validation-lab",
 "Docker lab reproducing the complete CVE-2026-75650 StyleSmuggler unauthenticated HTTP RCE and validating Adobe VULN-39341.",
 leads=[
  lead("F3 (fix): 'the attack can also succeed when delivery fails' with Sansec's hedge","held","The attack can also succeed when email delivery fails."),
  lead("unread claim 398ea94f0a (body: template-engine abuse, two stages, no email open needed)","held","Nobody needs to open the email because the malicious code runs while Magento renders it. The attack can also succeed when email delivery fails."),
 ])
okta="https://www.okta.com/blog/threat-intelligence/agentic-attacks-target/"
add("2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse","imprecision",
 "(low confidence) F18 (claim 9bd6ee185f): actions[0] says to 'remove self-created accounts that nobody provisioned', which would hit every legitimate self-registered account in an org that offers self-registration; Expel asks only for a review of accounts and Okta Verify enrollments created since 2026-10-13.",
 "Expel advises review, not removal of unprovisioned self-registered accounts.","https://expel.com/blog/storm-0940-artex-attacks-connectwise-app-abuse-and-okta-sign-ups/",
 "If you use Okta self-service registration, review accounts created since October 13, 2026, and any Okta Verify enrollments on them.",
 leads=[
  lead("F3 (fix): Okta's 'very likely linked to pentest2browser' added with its hedge to the section's compromise sentence","held","Intelligence recently observed intrusion activity that was very likely linked to the use of an agentic framework marketed as \"pentest2browser.\""),
  lead("unread claim 8e9b86898d (section 2026-12-20: tenant compromise through misconfigurations)","held","In at least one tenant, multiple misconfigurations enabled the compromise:"),
 ])
add("2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november","imprecision",
 "(low confidence) F3 (claim e60a7a4b0c), section 2026-11-08: 'the bulletin newly lists AltaLink C8030/... as affected': the cited v6 PDF carries no 'new' marking and the earlier v5 returns 404, so the novelty cannot be read. Claim 9df1e5cce8 (record 2026-11-05 on v5) is unreadable for the same reason.",
 "The cited v6 bulletin lists the products and the XRX26-017/018 patches without saying they are newly listed.",
 "https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf",
 "Please see: Xerox Security Bulletin XRX26-017 for PHP2Shell Patch")
add("2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo","imprecision",
 "F3 (claim 6116fef2b9), body: 'on a management instance running Common Configurator uninstall all Management Applications' is cited to SSA-678870 and Mitel MISA-2026-0010; the instruction is SSA-443410's (https://cert-portal.siemens.com/productcert/html/ssa-443410.html). F3 (claim 30a4e07674), section 2026-11-22: 'MiVoice Business, OpenScape SESAP, Contact Center, Xpert and Endpoint Management still have planned updates only' is cited to Siemens SSA-045512, which says nothing about Mitel; cite Mitel MISA-2026-0010. F18 (claim 3a3be3bb5f): actions[1] gives a closed list of 'products Siemens lists with no fix or no planned fix' that omits SINEC INS and SITOP Manager (SSA-242944, no fix available) and SICAM PAS CC and SICAM SCC (SSA-045512, no fix planned), all of which the Exposure line or cves[] name, so a reader working the actions leaves Brotli on there. Unreadable earlier revisions: 083a8a2680, cdd45fc282.",
 "Uninstalling Management Applications is Siemens SSA-443410's instruction; SICAM PAS CC and SCC have no fix planned and SINEC INS and SITOP Manager have none available.",
 "https://cert-portal.siemens.com/productcert/html/ssa-443410.html",
 "Uninstall all Management Applications and protect your IEM instance with a Firewall/WAF until a fix is available",
 note="Further passages: SSA-045512 'SICAM PAS CC All versions >= V6.02 affected by CVE-2026-111497 | Currently no fix is planned'; SSA-242944 'SINEC INS All versions affected by CVE-2026-111497 | Currently no fix is available |'; Mitel MISA-2026-0010 '| MiVoice Business <sup>1</sup> | Affected | 10.6.0.7 and earlier | Planned update'.")
add("2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland","clean",
 passage="",note="51 claims read, no defect. The so.ch page (Solothurn quote) was unreachable from here; the watson page carries the facts.")
add("2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities","clean",
 passage="Revision: 3.0",url="https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015",
 note="Five claims of the revision-2.0 sections (d5edc8a432, 3b49ccda3c, 0306564caf, 8c88de8fcc, 9fff5225f4) are unreadable because the advisory now shows revision 3.0; current-state claims match revision 3.0.")
tx="https://www.trellix.com/trust/security-update-for-trellix-hx-appliances/"
add("2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical","imprecision",
 "(low confidence) F3 (claim 09358990c5): the Defender takeaway says 'shut the console off from networks that untrusted hosts reach', stronger than the cited advisory ('Limit direct internet access to your controller'; DMZ appliances and agent VIPs off the internet or behind an inspecting proxy), the wording the 2026-12-20 fix already took out of actions[0]. (low confidence) F17 (claim 96b46fdf36): credibility 3 although Trellix itself now reports the exploitation, NCSC-NL corroborates and verification is multi-source; 2 expected. Open question answered: `high` holds, since the automatic update reaches HX appliances by default and only HX-DMZ and offline appliances need hand work.",
 "Trellix advises limiting direct internet access, not cutting the console off from every untrusted network.",tx,
 "Where agents must connect from the internet, take DMZ appliances and agent VIPs off the internet or filter traffic through a proxy that inspects requests",
 leads=[
  lead("F3 (fix): actions[0] 'limit direct internet access to the controller and restrict management port 3000'","held","**Limit direct internet access to your controller.** This is consistent with best practices."),
  lead("F16 (declined): kept `high`","held","Starting December 12, Trellix deployed an automatic update (5.3.x HF2 / 10.0.x HF3) to HX appliances to remediate the vulnerability."),
  lead("unread claim 2fa04bf0ab (actions[0]: content versions, HX-DMZ Hotfix 1, internet access)","held","| HX Primary - 5.3.3 | 999.108/999.208 or higher | 999.108/999.208 or higher |"),
  lead("unread claim 8f5953ab3e (Detection line; its endpoint facts restate the EUVD-cited narrative)","held","This bypass enables uploading arbitrary files to the security content update directory with no restrictions."),
 ])
bc="https://trust.barracuda.com/security/cve-2026-151754"
add("2026-12-17/cve-2026-151754-barracuda-email-security-gateway","clean",
 url=bc,passage="No patch will be released. Upgrade to firmware version 9.4.0.033.",
 note="Open question answered: `critical` holds. The automatic patch covers 9.2 to 9.4 only, 9.1.x and earlier get none, and a compromised appliance needs review now.",
 leads=[lead("F16 (declined): kept `critical`","held","Applying the patch prevents further exploitation of this vulnerability, but it does not remove files or configuration changes an attacker may already have made on an appliance.")])
add("2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure","clean",
 url="https://www.samba.org/samba/security/CVE-2026-125632.html",passage="No authentication is needed. With the default setting of",
 note="Open question answered: `high` holds (anonymous path to the domain controller's machine password in the default configuration, public proof of concept per CSIRT Italia, no exploitation reported); it is not `critical` while no exploitation is reported. Debian trixie now has DSA-6719-1; the entry's bookworm statement is dated 2026-12-20 and still true.")
jf="https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/"
add("2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills","imprecision",
 "The JFrog page was revised after publication (updates of 22, 23 and 24 December). Its figures are now about 10,000 skills, 6,247 in 488 GitHub repositories, 4,628 confirmed to carry the loader in 349 of them; the entry's 9,100 / 5,327 in 448 / 4,164 in 347 (title, headline, summary, body; claims aa6ac97031, 8ced285f5a, fcc380e84e, 25bd239fd8, f31e02669c, a9818b90ba) are no longer on the page. JFrog also withdrew 'does nothing on macOS and ordinary Linux' (claim 874c6202de): builds from 11:57 UTC on 21 Dec send machine details. The entry matched the page when published (the fire's own verification passages quote 9,100 and 4,164). Answer to the open question: the headline's 'confirmed to carry a loader' wording and the registry summary's counts are consistent with each other and with the publication-day page (3,778 + 5,327 = 9,105); both are now behind the page.",
 "Current counts are about 10,000 / 6,247 in 488 repositories / 4,628 confirmed; macOS and Linux builds now report machine details; JFrog's Update #3 also reports a new Windows backdoor payload and Update #4 says the campaign appears over.",jf,
 "So our earlier statement that the loader does nothing on macOS and Linux no longer holds for builds from that time on.",
 note="Count passage: 'About 10,000 malicious skills in total'. A changelog record would carry the new counts, the macOS/Linux change and the Update #3 backdoor.",
 leads=[lead("unread headline 8ced285f5a ('4,164 confirmed to carry a Windows infostealer loader'): 'carry ... loader' wording; counts re-read","held","Only the 4,628 skills in the 349 confirmed repositories are known to carry the loader.")])
ch="https://webmin.com/changelog/webmin-2.690-and-usermin-2.590-released/"
add("2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root","imprecision",
 "Superseded since publication: Webmin 2.690 (2026-12-25) ships the fix, so 'no fixed release' in the title and summary, cves[].status `no-patch` and `fixed: no fixed release` (claims 44c91d7cc5, 71e2ee769f, fb10a042c5) no longer hold, and the takeaway's 'rather than waiting for a release' is stale. The action stays right (a release above 2.680 with the fixes). Planck's README still says its full proof of concept will be released once a patched release is published, which is now the case (the README read today still withholds it).",
 "Webmin 2.690 fixes the bypass under the same precondition.",ch,
 "Fix failed PAM logins being accepted as another user when PAM conversation mode and PAM-only users were both enabled",
 note="Advisory: https://webmin.com/security/ carries a section addressed to AI agents (reporting guidance); read as data, not followed.")
add("2026-12-24/ai-agent-attacks-on-us-state-unemployment-portals-kansas","clean",
 url="https://www.governor.ks.gov/Home/Components/News/News/1192/56",
 passage="Findings to date show no signs that claim records were changed, claimant accounts were taken over, or fraudulent unemployment claims were filed as part of the attack.",
 note="Advisory only: sourcing_note compares 'two counts', but the body shows one (more than 30 states); the 17-states figure appears nowhere in the reader-facing text except that note.")
add("2026-12-24/matrix42-cyberattack-university-of-vienna-account-data-read","clean",
 url="https://www.itreseller.ch/Artikel/87676/Jubilaeum_10_Jahre_Matrix42_Helvetia.html",
 passage="Die Matrix42 Kunden – u. a. SV Group, Komax, Belimo, Endress+Hauser, Bucherer, Tecan, Kanton Aargau, Kanton Zug, Gemeindeverband ICT",
 note="Open question answered: the 2018 article does name Kanton Aargau, Kanton Zug and Gemeindeverband ICT as customers; the body dates it 2018 and says no source says they are affected. Whether they are customers today is not verified; `notable` is proportionate for a supplier with Swiss public customers on record. The vendor's own notice (https://www.matrix42.com/matrix42-cyber-attack-updates, linked by BornCity) now 301-redirects to the homepage.")
add("2026-12-24/starface-phone-systems-takeover-without-login-hotfixes-do","clean",
 url="https://www.starface.de/support/de/versionhistory.php",
 passage="Eine bereits erfolgte Kompromittierung wird dadurch nicht automatisch behoben.",
 note="Fluxpunkt's page was updated on 25/26 December after publication with further persistence detail ('BeaconInstall-Persistenz (überlebt Modul-Löschung + Hotfix)'); nothing the entry says is contradicted, but it is an update candidate.")
add("2026-12-26/adminer-unauthenticated-remote-code-execution-through","clean",
 url="https://github.com/vrana/adminer/security/advisories/GHSA-ppcf-545x-q33p",
 passage="A visitor without an account can run code on the web server through the login page.")
def y(v): return "null" if v is None else json.dumps(v,ensure_ascii=False)
out=["entries:"]
for e in E:
    first=True
    for k,v in e.items():
        pre="  - " if first else "    "
        first=False
        if k=="leads_6a":
            out.append(pre+"leads_6a:")
            for l in v:
                out.append("      - finding: "+y(l["finding"]))
                out.append("        outcome: "+l["outcome"])
                out.append("        passage: "+y(l["passage"]))
        else:
            out.append(pre+k+": "+(v if k=="verdict" else y(v)))
open(S+"/truth-TD.yaml","w").write("\n".join(out)+"\n")
