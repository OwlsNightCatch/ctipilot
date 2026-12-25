# Proposed prompt text, applied to a copy under /tmp/U2 to prove the anchors and count bytes.
from pathlib import Path
T=Path('/tmp/U2'); import shutil
R=Path('/home/user/ctipilot')
for d in ('prompts','agents'): (T/d).mkdir(parents=True,exist_ok=True)
for f in ('cti-run.md','entry-template.md'): shutil.copy(R/'prompts'/f,T/'prompts'/f)
shutil.copy(R/'.claude/agents/cti-verification.md',T/'agents/cti-verification.md')
CR='prompts/cti-run.md';ET='prompts/entry-template.md';V='agents/cti-verification.md'
P=[]  # (id,file,start prefix,end prefix exclusive or None (=that line only),new)
P.append(('P1 shape',CR,'### The actionability contract: the labelled lines','### Updating an existing entry (the changelog)','''### The actionability contract: the budget and the labelled lines

A responder decides from an entry in under a minute: what to do, whether they are exposed, how it shows in telemetry. Write that and the mechanism that makes it understandable. The rest stays on the cited page.

| Part | At most |
|---|---|
| `summary` | 45 words: what happens, who is exposed, what to do |
| Main analysis (narrative plus labelled lines) | `routine` 100, `notable` 200, `high` and `critical` 250 |
| One labelled line | 80 |
| One changelog section | 60: the change, then its consequence |
| One action · `immediate_action` · `sourcing_note` | 60 · 45 · 35 |
| Any sentence | 40, a list item after a semicolon counts as one |

Citations do not count. A bound is a ceiling, never a target: a part with nothing to say is left out. The gate WARNs above a bound and FAILs a new entry above one and a half times it. `entry_record.py outline` prints every part against its bound.

**Every fact stands once.** Versions, scores, KEV and exploitation status live in `cves[]`, steps in `actions[]`, and what no source knows in `sourcing_note`, only where it changes the decision. Prose does not repeat them. Two exceptions: the summary stands alone, and the patch action names the fixed version.

**Leave out, however well sourced:** what no source says, disclosure and revision dates, credits, a second score, who relays whom, victim counts and losses, company profiles, actor history and aliases, sibling flaws without their own action, a CERT's restatement. Keep one only where it decides exposure, urgency or a detection.

The narrative is one or two short paragraphs: how the attack works and where it stands. Then the labelled lines, fixed strings that the site and triage agents read as fields, each its own paragraph, in this order:

1. **`**Exposure:**`** who is affected and how to tell: the reachable component and condition, how to read the running version or feature state, or the targeted technology and what in the estate shows it.
2. **`**Detection:**`** telemetry class first, the platform anchor as an example. For an exploited flaw also the compromise check, whenever patching does not evict an attacker. Where a cited source publishes detection guidance, name each telemetry class it lists once, in a few words. "Unexpected" or "unusual" names its baseline.
3. **`**Triage:**`** what benign activity looks the same and what separates the two, whenever the cited facts hold it (path, parent, signing state, account type, sequence, timing). Never invented.
4. **`**Defender takeaway:**`** the decision that changes and its condition. With `actions[]` present, only what the actions lack, or no line. On a `policy` entry the obligation, its date and whom it binds.

A line without source support is left out, never filled with its absence. A labelled line cites its own facts. Consecutive sentences of one paragraph that rest on one page carry one citation, after the last of them. A page that supports only a field or an action keeps one `evidence[]` quote with its `source_url`, or leaves `sources[]`.

**A deep dive** keeps this budget and adds a closing `## Depth` part of at most 600 words (kill chain, hunts, hardening, Background). The site folds it.

'''))
P.append(('P2 body bullet',CR,'- **Body:** a 3–6 sentence narrative',None,'- **Body:** § The actionability contract. No footer: metadata lives in frontmatter.\n'))
P.append(('P3 summary words',CR,'- **Frontmatter** (contract:',None,('`summary` (1–3 self-contained sentences, at most 100 words, naming products, regions, CVEs: the TL;DR bullet, feed description and notification text. The current state only: an absence such as "names no actor" appears there only where it drives the decision, as no fix, no CVE id or unknown exploitation do)','`summary` (the TL;DR bullet, feed description and notification text: the current state, naming product and CVE)')))
P.append(('P4 order',CR,'5. **Body first, then the labelled lines',None,'5. **Decision first.** Choose the action or takeaway, Exposure and Detection from the rows, then write only the narrative they need, then `summary`, `headline` and `title`, which claim no more than the body.\n'))
P.append(('P5 many CVEs',CR,'6. **A release of many CVEs is scoped per CVE',None,"6. **A release of many CVEs** is an entry on the flaws that force action. One clause says how many the release fixes and how many the entry covers. A universal (no workaround, pre-authentication, demonstrated impact) is given only to the CVEs whose own pages state it.\n"))
P.append(('P6 actions',CR,"### `actions[]`: the do-now bar (empty is normal)",'### `priority: critical` + `immediate_action`','''### `actions[]`: the do-now bar (empty is normal)

The brief's § Action Items is the union of every in-window entry's `actions[]`: the list an on-shift team works top to bottom, worth less with every marginal line. An action ships only when all three hold:

1. **Concrete and self-contained**: it names the product, version boundary, config surface, log source or account class from the cited facts and is executable without the entry ("Patch every internet-facing NetScaler ADC/Gateway to ≥ 14.1-47.46, then terminate all active ICA sessions"). "Consider", "where applicable" or "review whether" has not earned the list.
2. **Derived from this finding**: a sentence that would be true had the entry never been published ("enable MFA", "patch regularly") never appears, whoever recommends it.
3. **Do-now**: this shift or this week. Monitoring, hardening and open-ended hunts are body content.

Zero is correct for most awareness, research and out-of-nexus entries and most updates. An exploited flaw with constituency exposure typically yields two: the patch or mitigation, and one bounded compromise check naming the systems that were exposed, which stays an action although Detection describes its telemetry. The patch action carries each step the vendor or the reporting researcher requires beyond the patch (a credential to rotate, evidence to preserve before cleanup), or the entry says why not. More than three WARNs. Never repeat an action another in-window entry carries. Every record re-derives `actions[]` and declares it in `fields` when it changed.

'''))
P.append(('P7 supersession',CR,'3. **Move the entry to the current state (the supersession sweep).**',None,'''3. **Move the entry to the current state (the supersession sweep).** List every claim the delta touches (exploitation status, confirmation, counts, fix availability and versions, attribution, the framing of the risk) and rewrite each where it stands: title, headline, summary, main analysis, labelled lines, `actions[]` (the current do-now set, never accumulated), `immediate_action`, `priority` (either direction), `cves[]`, `affected_products`, `entities`, `techniques`, tags. Append new `sources[]` (the first stays the original primary) and `evidence[]`. A delta that changes exploitation, a fix or scope moves `cves[].status`, `priority` and every line and action it bears on in the same record. **Replace, never add:** an older entry whose analysis you rewrite comes down to its budget in the same record. A fact that supersedes nothing goes in the section alone, and the budget never decides whether a development ships. The rest must read as today's truth on its own, without a second "Defender takeaway (updated)". **An earlier dated section records its date:** what was true then stays as written, what was wrong when written is corrected where it stands. A record that cites a revised vendor or CERT page re-reads its fixed-release table and exploitation status for every CVE the entry carries.
'''))
P.append(('P8 section text',CR,'4. **Write the record with the tool.**',None,("(only the inline-cited delta, never a recap, never pipeline internals such as field names)","(at most 60 words: the change, then what it changes for the reader. Never a recap, what stayed the same, or pipeline internals such as field names)")))
P.append(('P9 outline',CR,'1. **`Read` the entry in full.**',None,("it prints the line-numbered paragraphs and the main analysis's word count against its bound (550, 1,100 for a deep dive, counted over the main analysis without the changelog sections, link targets stripped). The bound holds after every update, so a delta that would cross it replaces sentences instead of adding them.","it prints the line-numbered paragraphs and every part against its budget.")))
for n,a,b in (('a',' On 2026-12-02 a Veeam entry from August',' **A negative the entry'),('b',' On 2026-12-05 an update repeated',' **So is every statement'),('c',' On 2026-12-06 a GL.iNet update','\n')):
    l=next(x for x in (R/CR).read_text().splitlines(keepends=True) if x.startswith('1. **`Read` the entry in full.**'))
    i=l.index(a);P.append(('P14'+n+' anecdote',CR,'1. **`Read` the entry in full.**',None,(l[i:l.index(b,i)],'')))
P.append(('P10 triage-ready',CR,'Each entry carries the specificity its sources support',None,"Within the budget each entry carries the specificity its sources support, in the vocabulary of the research definition's § Technical depth. Better less than plausible-sounding invention (PD-1). An entry on attacker activity lets a reader holding an alert answer *\"is this that?\"*, human or triage agent alike:\n"))
P.append(('P11 triage item',CR,'3. **`**Triage:**` discriminator**',None,"3. **`**Triage:**` discriminator**, e.g. *\"`uxtheme.dll` loading from System32 is normal. The same DLL loading from an application directory under a non-standard parent is the signal\"*. A timing, velocity or sequence figure the source reports is one too. A mitigation's side effects belong under Exposure.\n"))
P.append(('P12 say then stop',CR,'- **Say what the reader needs, then stop**',None,"- **The test for every sentence:** would a Tier 2 responder decide or do something differently without it? If not, it is cut, in entries, sections and notes. A quiet window's run-record notes are one paragraph.\n"))
P.append(('P13 deep dive',CR,'Content, defender-first: the bug class and affected component path',None,"Its `## Depth` part (§ The actionability contract) holds, defender-first: the affected component path, the ordered kill chain (ATT&CK ids inline are earned here), hunt and detection concepts (event ids, log sources, never rule code), hardening citing vendor guidance, and Background (PD-10) when predecessors are older than ~6 months.\n"))
P.append(('T1 fragment',ET,'> A supply-chain compromise injected','The example is purely illustrative','''> A malicious post-install script in the fictitious npm package `@org/x-cli` starts `osascript` on macOS or `powershell.exe -enc` on Windows, reads each browser's cookie store and sends the cookies out over DNS-over-HTTPS. The traffic blends with normal browser lookups and passes egress proxies that do not inspect it ([Vendor primary, YYYY-MM-DD](url)).
>
> **Exposure:** developer endpoints and CI runners that installed an affected version without `--ignore-scripts`. `npm ls @org/x-cli` or the lockfile shows the version ([Vendor primary, YYYY-MM-DD](url)).
>
> **Detection:** process-creation telemetry with parent lineage (Sysmon EID 1, auditd `execve`): `osascript` or `powershell.exe -enc` under `node`, `npm` or `npx`. Egress telemetry: DNS-over-HTTPS resolvers other than the corporate ones.
>
> **Triage:** builds start interpreters from `node` trees too. The signal is the interpreter and a non-corporate resolver in the same process tree.
>
> **Defender takeaway:** removing the package does not end stolen sessions. Revoke every browser session on an affected machine.

(124 words. The affected range and the fixed version stand in `cves[]` and the patch action, not in the prose.)

'''))
P.append(('T2 skeleton body',ET,'{3–6 sentence narrative: the mechanism','````',"{How the attack works and where it stands, one or two short paragraphs, cited.\nThen the labelled lines the sources support: **Exposure:**, **Detection:**,\n**Triage:**, **Defender takeaway:**. Budget and content:\n`prompts/cti-run.md` Phase 4 § The actionability contract.}\n"))
P.append(('V1 F8',V,'16. **Technical depth and triage-readiness (F8).**',None,'''16. **Actionable and within budget (F8, F11).** F8 is a fact a cited source supports and the entry lacks that changes who is exposed, what to do or how to detect: the reachable component and precondition, how a defender tells they are exposed, the affected and fixed versions, the exploitation status, a telemetry class of the source's own detection guidance, the post-patch compromise check of an exploited flaw, a benign lookalike the entry's own cited facts hold (quote it), a missing label its sources clearly support. Name the sentence it can replace when the entry stands at its budget (100 words of main analysis for `routine`, 200 for `notable`, 250 for `high` and `critical`, 80 a labelled line, 60 a changelog section, citations not counted). Every other missing detail is no finding: the entry is short on purpose and the page is one click away. F11, asking for the cut: a sentence that changes no decision (what no source says, disclosure dates, credits, a second score, victim counts, background, a relay chain), a fact stated twice, a labelled line that restates the headline, a takeaway that repeats an `actions[]` step, a bare list of ATT&CK ids. A label or a `**Triage:**` discriminator no cited fact supports is F4. A Detection line that leans on "unexpected", "unfamiliar" or "unusual" without its baseline is F8. An entry with actions needs no takeaway.
'''))
P.append(('V2 citation span',V,'4. **Unsourced facts.**',None,("A labelled line that restates a fact its own narrative cites needs no second citation.","A labelled line that restates a fact its own narrative cites needs no second citation, and in a paragraph a citation also covers the uncited sentences directly before it (the scope row names the page): each fact in them is checked on that page.")))
old_tot={};new_tot={}
if __name__=='__main__':
    for pid,f,a,b,new in P:
        p=T/f;t=p.read_text();L=t.splitlines(keepends=True)
        idx=[i for i,l in enumerate(L) if l.startswith(a)]
        assert idx and (len(idx)==1 or pid=='T2 skeleton body'),(pid,len(idx))
        i=idx[0]; j=i+1 if b is None else next(k for k in range(i+1,len(L)) if L[k].startswith(b))
        old=''.join(L[i:j])
        if isinstance(new,tuple): assert old.count(new[0])==1,(pid,old[:80]); n=old.replace(*new); shown=(len(new[0].encode()),len(new[1].encode()))
        else: n=new; shown=(len(old.encode()),len(n.encode()))
        p.write_text(''.join(L[:i])+n+''.join(L[j:]))
        old_tot[f]=old_tot.get(f,0)+shown[0];new_tot[f]=new_tot.get(f,0)+shown[1]
        print(f"{pid:20} {f:28} cut {shown[0]:5} add {shown[1]:5} net {shown[1]-shown[0]:+}")
    for f in old_tot: print(f,old_tot[f],new_tot[f],new_tot[f]-old_tot[f])
    print('total',sum(new_tot.values())-sum(old_tot.values()))
