**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-11T05:59:43Z · ended_at=2026-12-11T06:07:14Z · duration_seconds=451

## Verification report: 2026-12-11T0355Z-intel (iter4.s1, role post-fix)

### Deltas

- 6 F9 Exchange: fixed in substance, the section states the FAQ question and answer against the Exchange Team post (both passages re-read); the rewrite adds a new adjacency defect (F3 a7cae8e554: the Exchange Team's statement is carried by an MSRC citation)
- 11 F3 IIS Detection: confirmed fixed, the machine-key advice now carries Microsoft's bound 'classic ASP.NET on .NET Framework' and its 'rotating keys alone neither removes the attacker nor replaces the update'
- 12 F3 IIS CWE id: confirmed fixed, no CWE id remains in the entry
- 13 F3 IIS hotpatch restart: declined, the cited MSRC page says restart unqualified; Tenable's hotpatch exception re-filed as a (low confidence) F3 on the summary and immediate_action only, which are not word-bound like the main analysis

### F3 Citation does not support the claim

#1 · 2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693 · claim a7cae8e554 · ""...answers no, saying you must then install the December 2026 security update, while the Exchange Team post says that update does not address this flaw ([Microsoft MSRC, 2026-12-06](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145693))""
  the clause ends on the MSRC citation, but that page only carries the FAQ ('No, if you install the Exchange SE CU1, you must then install the December 2026 security update') and says nothing about the December update not addressing the flaw; that fact is the Exchange Team post's ('Does December 2026 update address recently disclosed CVE-2026-145693 Exchange vulnerability? No, the permanent fix ... is not yet available', https://techcommunity.microsoft.com/blog/exchange/released-december-2026-exchange-server-security-updates/4579442). The fact is true; add that post as a second citation on the clause (it is already in sources[] and cited earlier in the section). Introduced by the iteration 3 F9 fix.
  class: fix

#2 · 2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart · claim d4f124ce25 · ""PLUME CASTLE, a suspected PRC-nexus espionage cluster that between July 2025 and July 2026 held months-long access to telecommunications, aerospace and other organisations in North America and Europe""
  GTIG dates the investigations, not the access: 'Between July 2025 and July 2026, Google Threat Intelligence Group (GTIG) and Mandiant Consulting investigated multiple months-long intrusions conducted by a suspected People's Republic of China (PRC)-nexus cyber espionage cluster PLUME CASTLE' (the entry's own body says 'investigated'). The summary moves the window onto the actor's access; write 'investigated months-long intrusions between July 2025 and July 2026'. The same sentence's 'so patching and rebooting do not evict it' also drops the page's 'alone' ('standard patching or rebooting alone will not evict the threat actor once access is established').
  class: date

#3 · 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw · claim e699faec10 · ""Microsoft reports it exploited and shipped out-of-band Windows updates on 2026-12-10, which need a restart.""
  (low confidence) Tenable, cited in the entry, says 'Microsoft released out-of-band Windows updates on December 10 and says a restart is needed. Its update table marks some hotpatch packages as not requiring one' (the Windows Server 2025 and Windows 11 hotpatch packages, KB5143588 and KB5143587). The summary and immediate_action ('complete the restart today') state the restart without that exception; I read Tenable's account of Microsoft's table, not the table (the MSRC API extract carries none), and the cited MSRC FAQ says restart without qualification. Iteration 3 declined the same point for the main analysis; the summary and immediate_action have no word budget problem, so 'except the hotpatch packages' fits there.
  class: scope

### Verdict

NEEDS_FIXES (truth: 2, editorial: 0, advisory: 1)

Coverage: no missed angle found (run record read: counts, durations, KEV window and 13 updated ids match; the 369-source sweep is the source-health sweep, not the 344-source intel probe; Citrix CTX697390 borderline-drop is defensible, no exploitation, PoC or KEV; Action1's Jira and Apache items are not in KEV and are stored or dropped earlier)
Claims: 49 in scope, 49 with a verdict row (F3 3, ok 46)

### Findings summary (machine-readable)

```yaml
- {"code": "F3", "category": "claim-not-supported", "class": "fix", "entry": "2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693", "claim_id": "a7cae8e554", "url_or_quote": "\"...answers no, saying you must then install the December 2026 security update, while the Exchange Team post says that update does not address this flaw ([Microsoft MSRC, 2026-12-06](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145693))\"", "summary": "the clause ends on the MSRC citation, but that page only carries the FAQ ('No, if you install the Exchange SE CU1, you must then install the December 2026 security update') and says nothing about the December update not addressing the flaw; that fact is the Exchange Team post's ('Does December 2026 update address recently disclosed CVE-2026-145693 Exchange vulnerability? No, the permanent fix ... is not yet available', https://techcommunity.microsoft.com/blog/exchange/released-december-2026-exchange-server-security-updates/4579442). The fact is true; add that post as a second citation on the clause (it is already in sources[] and cited earlier in the section). Introduced by the iteration 3 F9 fix."}
- {"code": "F3", "category": "claim-not-supported", "class": "date", "entry": "2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart", "claim_id": "d4f124ce25", "url_or_quote": "\"PLUME CASTLE, a suspected PRC-nexus espionage cluster that between July 2025 and July 2026 held months-long access to telecommunications, aerospace and other organisations in North America and Europe\"", "summary": "GTIG dates the investigations, not the access: 'Between July 2025 and July 2026, Google Threat Intelligence Group (GTIG) and Mandiant Consulting investigated multiple months-long intrusions conducted by a suspected People's Republic of China (PRC)-nexus cyber espionage cluster PLUME CASTLE' (the entry's own body says 'investigated'). The summary moves the window onto the actor's access; write 'investigated months-long intrusions between July 2025 and July 2026'. The same sentence's 'so patching and rebooting do not evict it' also drops the page's 'alone' ('standard patching or rebooting alone will not evict the threat actor once access is established')."}
- {"code": "F3", "category": "claim-not-supported", "class": "scope", "entry": "2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw", "claim_id": "e699faec10", "url_or_quote": "\"Microsoft reports it exploited and shipped out-of-band Windows updates on 2026-12-10, which need a restart.\"", "summary": "(low confidence) Tenable, cited in the entry, says 'Microsoft released out-of-band Windows updates on December 10 and says a restart is needed. Its update table marks some hotpatch packages as not requiring one' (the Windows Server 2025 and Windows 11 hotpatch packages, KB5143588 and KB5143587). The summary and immediate_action ('complete the restart today') state the restart without that exception; I read Tenable's account of Microsoft's table, not the table (the MSRC API extract carries none), and the cited MSRC FAQ says restart without qualification. Iteration 3 declined the same point for the main analysis; the summary and immediate_action have no word budget problem, so 'except the hotpatch packages' fits there."}
```

## Retro

The scope's irrelevant first passages (an MSRC SharePoint page offered for an uncited IIS-tier sentence) cost a manual page read; nothing else slowed the pass
BACS PDF cache is a JSON blob with hyphenated line breaks; a decoded-text grep helper for pdf bodies would save the python round trip
