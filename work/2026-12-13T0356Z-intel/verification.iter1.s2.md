**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-13T04:31:44Z · ended_at=2026-12-13T04:37:42Z · duration_seconds=358

## Verification report: 2026-12-13T0356Z-intel (iter1.s2, role first)

### F3 Citation does not support the claim

#1 · 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw · claim 9940fc0a03 · "an IIS application that uses ASP.NET Forms authentication with configuration-based access rules"
  Microsoft's page, as revised on 2026-12-12 (revision 2.1, Updated FAQ information), now reads 'Successful exploitation requires an affected application to use ASP.NET Forms authentication or URL based authorization', and the MSRC customer-guidance blog (12-12 revision) says 'applications that use ASP.NET Forms authentication or URL-based authorization' and lists 'IIS servers that rely on URL-based authorization, such as deny rules that protect sensitive paths' as a priority. Censys (12-10) quotes Microsoft's earlier FAQ as 'together with configuration-based access restrictions on a protected endpoint', which is the boundary the entry keeps. The summary keeps the pre-revision AND condition, so servers that only use URL-based authorization look out of scope. The same wording sits in immediate_action, body paragraph 2 ('together with'), the Exposure line and the Defender takeaway ('Forms-authentication applications with access rules'): restate the condition as Microsoft's current 'Forms authentication or URL-based authorization' and date the revision in the new section.
  class: revision

#2 · 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw · claim 9940fc0a03 · "Microsoft's advisory lists the out-of-band Windows updates and, since revision 2, Visual Studio updates, but not the 2026-12-08 .NET Framework update for NemesIIS"
  (low confidence) the only page cited for the 'not the .NET Framework update' half is Tenable's 2026-12-10 FAQ ('Microsoft's advisory ... lists only its out-of-band Windows updates, not the December 8 .NET Framework updates'), which the body itself dates 'before revision 2'. The fresh Security Update Guide extract carries no update table, so the present-tense state after revisions 2 and 2.1 is not shown; the MSRC blog (12-12) does say the December 10 update 'does not include' the December 8 .NET Framework update, so the conclusion holds. Date the listing statement to Tenable's 2026-12-10 read or cite the SUG table.
  class: revision

#3 · 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw · claim 9715f73b7d · "assesses that code execution needs WebForms authentication and a static machineKey in `web.config`"
  0patch writes 'The main condition for RCE exploitability is therefore WebForms authentication and a static `machineKey` in `web.config`'. The section turns 'the main condition' into 'needs', dropping the page's bound; the record summary's 'its condition for code execution' inherits it. Say 'the main condition'.
  class: modality

#5 · 2026-12-12/czech-interior-ministry-shuts-down-its-network-after · claim 45b350b185 · "It also says its network was never segmented to limit a shutdown's impact, register services were being restored by 2026-12-12, and the drug-control institute and the central bank took their own precautions."
  (low confidence) the record summary's subject is the ministry ('The ministry says ... It also says ...'), so the last item reads as the ministry reporting that SÚKL and the central bank took precautions. Those facts come from SÚKL's own page and the CNB's own statement quoted by Lupa, and Lupa reports the ministry saying 'útoky na další subjekty s atakem na systémy vnitra nesouvisí'. Reword so the update, not the ministry, reports them ('The update also reports that ...').
  class: attribution

### F4 Unsupported / hallucinated facts

#6 · 2026-12-13/french-treasury-directorate-breached-through-a-recent · claim fe826cdb28 · "puts any administration that operates Microsoft application servers in scope"
  The communiqué says only 'une récente faille critique liée à un applicatif Microsoft' (a Microsoft application) and Challenges adds 'qui ne précise pas de quel logiciel il s'agit'. No cited page says the application is a server or that it was exposed, so 'Microsoft application servers' narrows scope on an unsupported fact (a client-side or desktop Microsoft application would fall outside it). Write 'any administration that runs Microsoft applications' or drop the server claim.
  class: scope

#7 · 2026-12-13/french-treasury-directorate-breached-through-a-recent · claim 2c137c1cac · "confirm that the most recent critical Microsoft fixes are installed on the application servers you expose"
  Same unsupported narrowing: neither the communiqué ('applicatif Microsoft') nor the Challenges/AFP report says the affected application is a server or internet-exposed, so 'the application servers you expose' is not what the pages state. Reword to the Microsoft applications the reader operates, internet-facing first only if the entry says why.
  class: scope

### F8 Needs more research

#4 · 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw · claim 9715f73b7d · "assesses that code execution needs WebForms authentication and a static machineKey in `web.config`"
  The update section drops the mechanism 0patch gives for that condition: 'this issue only allows reading protected files on the server. This, however, can be elevated to code execution if the file is web application's `web.config` holding `machineKey` - which can be used for forging a malicious `ViewState` cookie that IIS will deserialize and run attacker's code within.' Without the read-protected-file primitive, web.config disclosure and ViewState forgery chain, a Tier 2 responder cannot see why machineKey matters or what to hunt (requests for web.config via the `/..?` pattern, then forged ViewState). Add the chain, attributed to 0patch.
  class: scope

### F11 Editorial / less-is-more flags

#8 · 2026-12-13/french-treasury-directorate-breached-through-a-recent · claim 71b358b01d · "It names no product, so it adds no product-specific action."
  Composition rationale in reader-facing text: the sentence narrates what the takeaway leaves out ('It' has no clear antecedent) and repeats the Exposure line's 'names neither product nor CVE'. Delete it.

### F13 Analytical link as fact

#9 · 2026-12-13/french-treasury-directorate-breached-through-a-recent · "references: 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net, 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw"
  (low confidence) references[] ties the Treasury intrusion to the two IIS CVE entries, but the communiqué and the Challenges/AFP report name no product or CVE, and the body says so; only timing (flaws published 2026-12-08 and 2026-12-10, intrusion in the night of 2026-12-09 to 10) suggests the link. If rendered as 'related', a reader reads it as a connection no cited page states. Drop the references or state in the body that the link is timing-only inference.

### Verdict

NEEDS_FIXES (truth: 4, editorial: 1, advisory: 4)

Coverage: no missed angle found
Claims: 31 in scope, 31 with a verdict row (F3 3, F4 2, ok 26)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: revision
  entry: 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw
  claim_id: 9940fc0a03
  url_or_quote: "an IIS application that uses ASP.NET Forms authentication with configuration-based access rules"
  summary: "Microsoft's page, as revised on 2026-12-12 (revision 2.1, Updated FAQ information), now reads 'Successful exploitation requires an affected application to use ASP.NET Forms authentication or URL based authorization', and the MSRC customer-guidance blog (12-12 revision) says 'applications that use ASP.NET Forms authentication or URL-based authorization' and lists 'IIS servers that rely on URL-based authorization, such as deny rules that protect sensitive paths' as a priority. Censys (12-10) quotes Microsoft's earlier FAQ as 'together with configuration-based access restrictions on a protected endpoint', which is the boundary the entry keeps. The summary keeps the pre-revision AND condition, so servers that only use URL-based authorization look out of scope. The same wording sits in immediate_action, body paragraph 2 ('together with'), the Exposure line and the Defender takeaway ('Forms-authentication applications with access rules'): restate the condition as Microsoft's current 'Forms authentication or URL-based authorization' and date the revision in the new section."
- code: F3
  category: claim-not-supported
  class: revision
  entry: 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw
  claim_id: 9940fc0a03
  url_or_quote: "Microsoft's advisory lists the out-of-band Windows updates and, since revision 2, Visual Studio updates, but not the 2026-12-08 .NET Framework update for NemesIIS"
  summary: "(low confidence) the only page cited for the 'not the .NET Framework update' half is Tenable's 2026-12-10 FAQ ('Microsoft's advisory ... lists only its out-of-band Windows updates, not the December 8 .NET Framework updates'), which the body itself dates 'before revision 2'. The fresh Security Update Guide extract carries no update table, so the present-tense state after revisions 2 and 2.1 is not shown; the MSRC blog (12-12) does say the December 10 update 'does not include' the December 8 .NET Framework update, so the conclusion holds. Date the listing statement to Tenable's 2026-12-10 read or cite the SUG table."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw
  claim_id: 9715f73b7d
  url_or_quote: "assesses that code execution needs WebForms authentication and a static machineKey in `web.config`"
  summary: "0patch writes 'The main condition for RCE exploitability is therefore WebForms authentication and a static `machineKey` in `web.config`'. The section turns 'the main condition' into 'needs', dropping the page's bound; the record summary's 'its condition for code execution' inherits it. Say 'the main condition'."
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw
  claim_id: 9715f73b7d
  url_or_quote: "assesses that code execution needs WebForms authentication and a static machineKey in `web.config`"
  summary: "The update section drops the mechanism 0patch gives for that condition: 'this issue only allows reading protected files on the server. This, however, can be elevated to code execution if the file is web application's `web.config` holding `machineKey` - which can be used for forging a malicious `ViewState` cookie that IIS will deserialize and run attacker's code within.' Without the read-protected-file primitive, web.config disclosure and ViewState forgery chain, a Tier 2 responder cannot see why machineKey matters or what to hunt (requests for web.config via the `/..?` pattern, then forged ViewState). Add the chain, attributed to 0patch."
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-12-12/czech-interior-ministry-shuts-down-its-network-after
  claim_id: 45b350b185
  url_or_quote: "It also says its network was never segmented to limit a shutdown's impact, register services were being restored by 2026-12-12, and the drug-control institute and the central bank took their own precautions."
  summary: "(low confidence) the record summary's subject is the ministry ('The ministry says ... It also says ...'), so the last item reads as the ministry reporting that SÚKL and the central bank took precautions. Those facts come from SÚKL's own page and the CNB's own statement quoted by Lupa, and Lupa reports the ministry saying 'útoky na další subjekty s atakem na systémy vnitra nesouvisí'. Reword so the update, not the ministry, reports them ('The update also reports that ...')."
- code: F4
  category: hallucinated-fact
  class: scope
  entry: 2026-12-13/french-treasury-directorate-breached-through-a-recent
  claim_id: fe826cdb28
  url_or_quote: "puts any administration that operates Microsoft application servers in scope"
  summary: "The communiqué says only 'une récente faille critique liée à un applicatif Microsoft' (a Microsoft application) and Challenges adds 'qui ne précise pas de quel logiciel il s'agit'. No cited page says the application is a server or that it was exposed, so 'Microsoft application servers' narrows scope on an unsupported fact (a client-side or desktop Microsoft application would fall outside it). Write 'any administration that runs Microsoft applications' or drop the server claim."
- code: F4
  category: hallucinated-fact
  class: scope
  entry: 2026-12-13/french-treasury-directorate-breached-through-a-recent
  claim_id: 2c137c1cac
  url_or_quote: "confirm that the most recent critical Microsoft fixes are installed on the application servers you expose"
  summary: "Same unsupported narrowing: neither the communiqué ('applicatif Microsoft') nor the Challenges/AFP report says the affected application is a server or internet-exposed, so 'the application servers you expose' is not what the pages state. Reword to the Microsoft applications the reader operates, internet-facing first only if the entry says why."
- code: F11
  category: editorial-advisory
  entry: 2026-12-13/french-treasury-directorate-breached-through-a-recent
  claim_id: 71b358b01d
  url_or_quote: "It names no product, so it adds no product-specific action."
  summary: "Composition rationale in reader-facing text: the sentence narrates what the takeaway leaves out ('It' has no clear antecedent) and repeats the Exposure line's 'names neither product nor CVE'. Delete it."
- code: F13
  category: analytical-link-as-fact
  entry: 2026-12-13/french-treasury-directorate-breached-through-a-recent
  url_or_quote: "references: 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net, 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw"
  summary: "(low confidence) references[] ties the Treasury intrusion to the two IIS CVE entries, but the communiqué and the Challenges/AFP report name no product or CVE, and the body says so; only timing (flaws published 2026-12-08 and 2026-12-10, intrusion in the night of 2026-12-09 to 10) suggests the link. If rendered as 'related', a reader reads it as a connection no cited page states. Drop the references or state in the body that the link is timing-only inference."
```

## Retro

The scope omits unchanged body claims of the two updated entries, so the stale-condition defect (Forms authentication AND access rules vs Microsoft's revised OR URL-based authorization) only surfaced through the summary claim; a 'sibling statement' flag in the scope would help.
One Czech cited page (Deník N) was not cached, so a sourcing_note claim naming it needed a fresh read outside the pages block.
none
