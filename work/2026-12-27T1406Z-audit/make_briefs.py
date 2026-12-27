import json,re,sys
rid=sys.argv[1]; W=f'work/{rid}/'
q=open('prompts/quality-audit.md').read()
lst=q[q.index("- every `cves[]` id and CVSS against the **per-CVE authority**"):q.index("**Truth-pass brief** (paste")].strip()
blk=q[q.index("> You are a retrospective truth pass"):q.index("`run_record.py facts` counts the entry verdicts")].strip()
blk='\n'.join(l[2:] if l.startswith('> ') else l.lstrip('>') for l in blk.splitlines())
plan=json.load(open(W+'audit-plan.json'))['batches']
# 6a findings
un=open(W+'unconfirmed.md').read()
fire=None; F={}; U={}; mode=None
for l in un.splitlines():
    m=re.match(r'## (\S+)',l)
    if m: fire=m[1]; continue
    if l.startswith('- final-iteration findings'): mode='f'; continue
    if l.startswith('- claims this fire changed'): mode='u'; continue
    if l.startswith('- '): mode=None
    m=re.match(r'  - (\d{4}-\d\d-\d\d/\S+) (.*)',l)
    if m and mode: (F if mode=='f' else U).setdefault(m[1],[]).append((fire,m[2]))
P={}
for l in open(W+'page-checks.txt'):
    m=re.match(r'\s*WARN ([\w-]+): (\d{4}-\d\d-\d\d/[^:]+): (.*)',l)
    if m: P.setdefault(m[2],[]).append((m[1],m[3].strip()))
X={
'2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure':"priority: `high` with no stated exploitation. Judge it against the high bar.",
'2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical':"priority: kept `high` because Hotfix 25 reaches online appliances automatically, while HX-DMZ needs a manual hotfix.",
'2026-12-17/cve-2026-151754-barracuda-email-security-gateway':"priority: kept `critical` although the patch deploys automatically, because 9.1.x and earlier get none.",
'2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering':"priority: `high` on Red Hat's Critical rating and a public PoC, in a non-default brokering configuration.",
'2026-08-12/lazarus-operation-dream-job-cve-2026-68820-afd-fudmodule':"headline: 'confirmed compromises in France and Germany' against Check Point's 'successful targeting observed'. Settle it.",
'2026-09-07/cve-2026-86206-86207-86218-n-able-n-central-third-chain':"reader text 'is covered separately' talks about another entry. Settle it.",
'2026-07-26/rapid7-exposed-webdav-delivery-lab-cve-2025-33053-clickfix':"techniques[]: Rapid7's table lists T1036.002 and T1036.007, which the entry omits. Settle it.",
'2026-12-15/operation-dystopia-akira-takedown-arrest-in-romania':"the 12-versus-13 participant count. Settle which count each authority prints.",
'2026-12-21/quantum-catdv-server-cve-2026-156441-zero-day-exploited':"inclusion and priority: single vendor bulletin, no named deployment here. Check the exploitation statement word for word.",
'2026-12-22/cve-2026-145459-apple-ios-and-ipados-27-3-1-mobilebackup':"cves[].status `exploited` rests on Apple's hedged 'may have been exploited'. Report Apple's words as they stand today and whether any second source or KEV listing exists.",
'2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills':"the final headline and the registry summary were changed after the last verifier read them. Re-read the counts.",
'2026-12-22/cve-2026-149358-carel-boss-hvac-r-supervisors-predictable':"priority: `high` on one national-CERT alert. CVE record and EUVD were unreachable then, read them now.",
'2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw':"priority: `high`, nothing exploited, no prerequisite stated for the PAM ticket flaw. Judge it.",
'2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated':"the vendor page prints no date, the source is dated with ENISA's record date. Check it.",
'2026-12-20/servicenow-ai-platform-cve-2026-138442-unauthenticated':"the CNA bound for Zurich Patch 10 was declined without a re-check. Check it.",
'2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack':"the CCB persistence hedge on the takeaway was declined without a re-check. Check it.",
'2026-12-12/czech-interior-ministry-shuts-down-its-network-after':"the Detection line was rewritten from a CTK paraphrase to Lupa's direct quote. Check it.",
'2026-12-24/cve-2026-154967-yootheme-pro-unauthenticated-php-function':"priority: `notable`, a verifier suggested high. Judge it.",
'2026-12-24/matrix42-cyberattack-university-of-vienna-account-data-read':"relevance rests on a 2018 trade article naming Swiss cantons as customers. Check it.",
'2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command':"four words were deleted from the action after the last read. Re-read the action.",
'2026-12-25/seppmail-gina-self-registration-flaw-exploited-disable-gina':"`critical` on the vendor's account alone. Read the vendor page's current release state fresh.",
'2026-12-25/eclipse-temurin-adoptium-build-project-compromise-exposed':"priority: `high` is a judgement call. Judge it.",
'2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december':"one Exposure clause was moved after the last pass. Re-read the Exposure line.",
'2026-12-26/cve-2026-160086-and-cve-2026-160087-authentik-authentication':"priority: kept `notable` although the takeover affects every deployment. Judge it.",
'2026-12-26/cve-2026-108172-docusnap-server-unauthenticated-command':"priority: kept `notable` despite unauthenticated code execution and a public proof of concept. Judge it.",
'2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be':"'two days after' rests on epoch timestamps of the status API (https://status.zerotier.com/api/posts/PEAUZTB). Decode and check.",
'2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication':"priority: `high`, attempts are honeypot-only. The Previdian page changed today, read it fresh.",
'2026-12-25/cve-2026-126983-windows-smb-signing-nonce-reuse-with-no':"priority: `high`, not critical: one CERT reports exploitation, Microsoft marks it not exploited. Read both fresh.",
'2026-12-05/cve-2026-80325-and-cve-2026-80326-ping-identity-pingidm':"CVE-2026-80326 is `patch-available` although its record names no fixed version. Check it.",
'2026-12-27/rhysida-affiliate-built-its-intrusion-framework':"priority: `notable` despite the overlap with a Swiss tax office case. Check the overlap's wording.",
'2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root':"Ubuntu's page changed on 2026-12-27, read it fresh.",
'2026-12-24/cve-2026-125351-ibm-verify-identity-access-unauthenticated':"priority raised to `high` on 12-26. Judge it.",
}
seen=set()
for b,ids in plan.items():
    L=[]
    for i in ids:
        r=[]
        for f,t in F.get(i,[]): r.append(f'  - step 6a, fix after the last pass of {f}: {t}')
        for f,t in U.get(i,[]): r.append(f'  - step 6a, claim no pass has read ({f}): {t}')
        for k,t in P.get(i,[]): r.append(f'  - step 5b, page check `{k}`: {t}')
        if i in X: r.append('  - open question: '+X[i]); seen.add(i)
        if r: L.append(f'- `{i}`\n'+'\n'.join(r))
    queue = b in('TG','TH')
    out=f"""# Truth pass truth-{b}

Run id: {rid}. Today is 2026-12-27 (UTC). Audit window: 2026-12-20T14:06Z to 2026-12-27T14:06Z.
Ledger: `work/{rid}/truth-{b}.ledger.yaml`. Settled claims left out: `work/{rid}/truth-{b}.settled.yaml`.
"""
    if queue: out+="\nThese entries are older than the window: no audit has read them claim by claim. Few cited pages are cached yet, so read each with `fetch_source.py --run` once and answer all its claims from the cached body. A statement that was true when written and that a later dated section supersedes is a defect only where the title, summary, main analysis or actions still assert it today.\n"
    out+="\n## Entries\n\n"+'\n'.join(f'- entries/{i}.md' for i in ids)+"\n\n## Your contract\n\n"+blk.replace('T<batch>',b).replace('<run-id>',rid)+"\n\n## What you check per entry\n\n"+lst+"\n\n## Leads\n\n"
    out+=("Report each step 6a lead as a `leads_6a` row. Decide each step 5b lead: a real non-verbatim quote or a mis-bound CVE is a defect, a page edited since publication is an imprecision with the page's present wording as `passage`. Answer each open question in the entry's `defect` field, or as a `note` on a clean row.\n\n"+'\n'.join(L)) if L else 'None.'
    out+=f"""

## House rules

- Scratch files go only under `work/{rid}/` with your own tag `truth-{b}` in the name.
- Seven other passes and three research agents run beside you. Write only your own files.
- Never edit an entry, state or a run record. You report, the main agent applies.
- `passage` is verbatim page text, so the main agent can find it with a literal search in the cached body.
- Mark a doubtful finding `(low confidence)` in `defect`.
"""
    open(W+f'spawn.truth-{b}.md','w').write(out); print(b,len(out),len(L))
print('unused X',set(X)-seen)
