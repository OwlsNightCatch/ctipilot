import json, sys
SN="2026-12-20/servicenow-ai-platform-cve-2026-138442-unauthenticated"
BR="2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo"
CP="2026-07-23/check-point-smartconsole-auth-bypass-cve-2026-16232"
FT="2026-09-10/cve-2025-25249-fortinet-fortios-capwap-pivotc2-rat"
SL="2026-08-24/synkloader-teams-helpdesk-impersonation-six-module-loader"
def f(code,cat,entry,quote,summary,cid=None,cls=None):
    d={"code":code,"category":cat}
    if cls: d["class"]=cls
    d["entry"]=entry
    if cid: d["claim_id"]=cid
    d["url_or_quote"]=quote; d["summary"]=summary
    return d
rows=[
f("F4","hallucinated-fact",SN,"An instance on one of them is not exposed, although it is older than the first build in KB3241765.",
 "False for two of the entry's three CVEs. CCB's patch list ('a release that remediates all three CVEs listed in KB3241765') and KB3241765's table both omit Zurich P10 HF4b, Australia P5 and Brazil P1; the CVE records of CVE-2026-129922 and CVE-2026-133518 list every Zurich build below Patch 12, Australia below 5a and Brazil below Patch 2 as affected, and only CVE-2026-138442's record ends at those three builds. A reader on one of them would skip an update, against actions[0]. Fix: delete the sentence or say these builds fix CVE-2026-138442 only and CCB's all-three list omits them; narrow the record summary and Exposure line the same way; cves[] for CVE-2026-129922/133518 ('same releases/builds as CVE-2026-138442') must not inherit the three builds.",
 "46e6767923","scope"),
f("F4","hallucinated-fact",BR,"SSA-242944 products: Brotli disabled at the application or proxy layer, and on PCS neo an IIS request-filtering rule",
 "(pre-existing) cves[CVE-2026-111497].fixed still gives Brotli disabling for the no-fix SSA-242944 products, which takes in SINEC INS, SITOP Manager, SCALANCE LPE9413/LPE9433 and the SINEMA Remote Connect Edge Client. SSA-242944 gives those only 'Currently no fix is available', and this fire's own correction says Siemens gives neither a fix nor a workaround (check 10g; the iter1 #39/#40 fix did not reach this field). Fix: limit the parenthetical to the products Siemens gives the step for and say the five have none.",
 None,"fix"),
f("F3","claim-not-supported",CP,"Both span the same version range as the exploited CVE-2026-16232 (R77.30 through R81.20/R82/R82.10 prior to fix) and both close with the same Jumbo Hotfix Accumulator line (",
 "The citation this fire added here is sk185152, which is about CVE-2026-62144 only and never mentions CVE-2026-16232, so it cannot carry the comparison. Fix: add Check Point's sk185169 for CVE-2026-16232 (read this iteration, lists R77.30 to R82.10) or the blog table already cited.",
 "5f977305f7","attribution"),
f("F3","claim-not-supported",FT,"Affected: FortiOS 6.4 through 7.6.3, FortiSwitchManager 7.0-7.2.6, and FortiSASE 25.1.a.2/25.2.b (",
 "(pre-existing) 'FortiSwitchManager 7.0-7.2.6' merges the advisory's separate ranges 7.0.0-7.0.5 and 7.2.0-7.2.6 and so takes in the fixed 7.0.6. The fire added the GHSA citation here but left the range text. Fix: write the two ranges as cves[] does.",
 "649b4e5f04","version"),
f("F8","needs-more-research",FT,"and only then rotate VPN, LDAP and admin credentials.",
 "SOCRadar's rotation list is 'all administrative passwords, SSL-VPN user credentials, LDAP bind secrets, wireless PSKs, and IPSec pre-shared keys'. Wireless PSKs are missing from actions[0] and from the Defender takeaway, both rewritten by this fire, so a responder would leave them in place. Fix: add 'wireless PSKs'.",
 None,"actions"),
f("F9","surface-contradiction",FT,"FortiOS 6.4 (all), 7.0.0-7.0.17",
 "Delta #142 is half applied: the section adds that Fortinet still marks the flaw as not known to be exploited but nowhere says that Fortinet's own FG-IR-25-084 table has no FortiOS 7.0 row, while the entry states 7.0.0-7.0.17 affected and 7.0.18 fixed (from GHSA/SOCRadar). Fix: one clause saying Fortinet's page omits FortiOS 7.0.",
 None,"scope"),
f("F18","action-item-discipline",FT,"Where CAPWAP (UDP 5246) was reachable before, check for an implant, rebuild an infected device or restore it from a known-good state",
 "'Check for an implant' names no artifact, log or command and the entry gives none, so the task cannot be run; delta #131 records the check as added, but it is not in the text. SOCRadar gives 'diagnose sys process list | grep node' and 'fnsysctl ls -la /tmp/'. Fix: put those two commands into the action or the Detection line.",
 "9217c38b27","actions"),
f("F11","editorial-advisory",CP,"Check Point rates CVE-2026-16232 and CVE-2026-62144 at CVSS 9.3 each, not 9.1 and an unscored \"High\".",
 "The record summary states only the score correction; its section also reports the network-access condition and a new detection sign (look for the patched server's certificate rejection as well as a mismatched name). Widen the summary or move that content.",None,None),
f("F11","editorial-advisory",CP,"Rapid7 and Check Point do not contradict each other: both make network access to the Management Server a condition.",
 "The first half is a remark about the sources, and Check Point's own sk185169 words its condition as 'internet access'. Fix: state the condition only ('exploitation needs network access to the Management Server').",None,None),
f("F11","editorial-advisory",FT,"Rebuild or restore a compromised device before you rotate its credentials. Fortinet lists no fix for FortiOS 6.4.",
 "Record summary is still narrower than its section: it leaves out the workaround and that Fortinet still marks the flaw as not known to be exploited (check 10d).",None,None),
f("F11","editorial-advisory",SL,"Expel describes what the operators can do with a captured password and the tunnel, not a use it observed.",
 "Record summary leaves out the section's second sentence, the detection change (missing background blur, also on Windows 11) (check 10d).",None,None),
f("F11","editorial-advisory",BR,"The action now names all of them.",
 "Reader-facing narration of the entry's own edit (check 10d). Fix: delete the sentence.",None,None),
]
with open(sys.argv[1],"w",encoding="utf-8") as fh:
    for r in rows:
        fh.write("- "+json.dumps(r,ensure_ascii=False)+"\n")
print(len(rows))
