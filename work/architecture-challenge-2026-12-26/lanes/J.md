# Lane J: standards crosswalk

Date 2026-12-26. Read-only. Reconciled with lanes A to I and K. Lane I measures against OpenSSF Scorecard, SLSA and the GitHub limits. Those rows stand in `lanes/I.md` and are not repeated here.

**Verdict: holds with changes.** The platform follows the standards in its rules. It falls short in three handovers: the first signal reaches readers late, guidance does not arrive in other tools, and nothing comes back from readers.

**M** is measured (by the lane in brackets, or here when none is named). **J** is judged. "Box" means that closing the gap only satisfies the standard. Own samples cover entries discovered from 2026-09-01 on: 509 entries, 877 CVE rows, 222 entries with a CVSS score.

## The table

| Standard and what it asks | What the platform does | State | Evidence | Helps a reader? |
|---|---|---|---|---|
| **[FIRST CTI SIG](https://www.first.org/global/sigs/cti/curriculum/pir)**: a cycle led by few, reviewed priority requirements, closed by feedback | Requirements can direct a fire (0034). None is on file | **partly**: direction, feedback | M (A): 0 requirements, 0 scenarios, 1 event. Agents edited the working questions 5 times in 8 days, although 0034 says they never write requirements | Yes |
| **[CTI-CMM 1.3](https://cti-cmm.org/)**: documented requirements, metrics, output improved by stakeholder feedback | Serves hunting, detection and patch priority. Indicators set aside (0001) | **partly**: requirements, feedback, outcome metrics | M (H): no fire or audit reads anything from a reader. `/ops/` shows activity, not latency or errors. A and H read the original, so their view replaces my "box" | Yes for these three. The rest rates a team: box |
| **[Admiralty](https://www.first.org/global/sigs/cti/curriculum/source-evaluation)**: source A to F and information 1 to 6, judged apart | One rating per entry, two axes (0010) | **partly** (was aligned): the values do not separate | M (D): B2 and A2 are 86% of 264 entries. 85 of 108 `multi-source` entries carry credibility 2, "not independently confirmed". 0 of 50 corrections moved a rating | Yes, small |
| **[ICD 203](https://www.dni.gov/files/documents/ICD/ICD-203.pdf)**: judgment apart from fact, set likelihood terms, stated confidence | Own inference is marked in the narrative | **partly**: labelled lines, terms, `confidence` | M (D): 32 of 87 labelled sentences (37%) cannot be told apart as source or inference, against 3 of 203 in the narrative. `confidence` has no definition | Yes |
| **[ICD 206](https://www.dni.gov/files/documents/ICD/ICD-206.pdf)**: cite at the claim, summarize the sources, keep a web source for a year | Inline links, `sourcing_note`, `evidence[]` | **partly** (was aligned): page record, advice lines | M (D): 4 of 10 pages cited by takeaway or triage lines lack all or part of the advice. Page text stays out of git (0022) | Yes for the advice lines. Keeping pages: box |
| **[PHIA yardstick](https://www.gov.uk/government/publications/explaining-uncertainty-in-uk-intelligence-assessment/explaining-uncertainty-in-uk-intelligence-assessment)**: seven bands, one term each | Nothing defines the words | **not**, remedy **disputed** | M (D): 9 of 42 likelihood words have no owner. J wants fixed bands for the platform's own judgments. D wants the owner beside each word and own terms only after "Derived:". Why: we differ on whether a relay needs its own scale | Yes, small |
| **[ENISA](https://www.enisa.europa.eu/sites/default/files/publications/Actionable%20Information%20for%20Security%20Incident%20Response.pdf)**: relevant, timely, accurate, complete, ingestible | Relevance gate, verifier, labelled lines, exports | **partly**: timely, and complete and ingestible in OpenCTI | M (B): first signal to entry, median 22.2 h, worst 120.2 h, 18 core items. M (H): 12.8 h from CVE record, 26 items. Both replace my 28.6 h, which is an artefact | Yes, most of all |
| **[CVSS 4.0](https://www.first.org/cvss/v4-0/user-guide)**: name version and metrics. The base score is only one part | Bare number (`tools/check_run.py:2266`). A score never admits an item (0028) | **partly**: version, vector, scorer | M: 78 of 222 scored entries name no version anywhere. No field holds it | Yes. 9.3 under 4.0 and 9.8 under 3.1 do not compare |
| **[EPSS](https://www.first.org/epss/faq)**: a daily 30-day probability, not a full risk score | Probability only. No lead needs it | **partly**: no date | M: 52 of 877 CVE rows carry one, shown bare (`site/build.py:4846`) | Small. Removing it is as good |
| **[CISA KEV](https://www.cisa.gov/known-exploited-vulnerabilities)**: evidence of exploitation, input to priority | A listing confirms exploitation. US deadlines ignored. A diff runs each fire | **aligned** in the rule, with lapses | M (D, C): FileMaker dropped as "KEV listing only", published a day later. M (B): 14 KEV rows with old CVE ids dropped in one line | Yes: apply the rule as written |
| **[CISA SSVC](https://www.cisa.gov/sites/default/files/publications/cisa-ssvc-guide%20508c.pdf)**: five decision points, four outcomes | Three points drive leads. Priority has its own bar (0027) | **partly**: mission prevalence, well-being. **Disputed** | M (C): 6 of 10 entries agree, SSVC asks for more in the other 4, all exploited. C: mission prevalence forces an answer where the gate resolves doubt to a drop. J: an SSVC outcome is a second scale beside priority. Why: C wants its question, I reject its label | Yes for the question (C), box for the label (J) |
| **[CVE record format](https://github.com/CVEProject/cve-schema/blob/main/schema/docs/versions.md)**: versions, ranges, status, solutions | Reads versions and ranges. Thin records give "cannot tell" (0045) | **partly** (was aligned): open ranges, dropped fields | M (E): 41 of 103 BIG-IP "affected" rows are false. `solutions`, `workarounds` and `configurations` are dropped (14.5% of 90,720 records hold one) | Yes, in an instance with products |
| **[CPE 2.3](https://nvlpubs.nist.gov/nistpubs/Legacy/IR/nistir7695.pdf)**: well-formed product names | A translation, never used to match (0048, 0051) | **partly** by choice | M (E): 44 of 44 exact name matches right, so matching needs no CPE. The author's own CPE stands in 33.7% of records and was never measured | Small: it could suggest names to whoever fills the profile |
| **[Package URL](https://www.packageurl.org/docs/purl/introduction)**: one package name across ecosystems | On open source products only | **partly** | M: 3 `purl:` lines. M (E): 11.6% of records carry one, dropped | Box |
| **[CSAF 2.0](https://docs.oasis-open.org/csaf/csaf/v2.0/os/csaf-v2.0-os.html)**: an advisory as JSON | Reads it, exports none | **not** as a producer | M (E): 0 of 12 trial advisories valid as held, 12 of 12 with completed CPE and placeholders | Box until an instance asks |
| **[VEX](https://www.cisa.gov/sites/default/files/2023-04/minimum-requirements-for-vex-508c.pdf)**: a status per product, "not affected" justified | `vex_status` on computed answers | **partly**: no justification, one wrong word | M (E): "cannot tell" shown as `under_investigation` would claim 2,449 investigations that nobody runs | Yes, small: remove the label |
| **[OSV](https://ossf.github.io/osv-schema/)**: packages and ranges | Reads it, exports none | **aligned** as a reader | J (`tools/fetch_source.py osv`) | No gap |
| **[STIX 2.1](https://docs.oasis-open.org/cti/stix/v2.1/os/stix-v2.1-os.html)**: typed, valid objects | One report per entry, stable ids | **partly**: invalid files, no products | M (G): 3 of 4 bundles invalid since 12-22, no test checks them. Cause: an entry id stored as a URL | Yes. A strict consumer refuses the file |
| **[TAXII 2.1](https://docs.oasis-open.org/cti/taxii/v2.1/os/taxii-v2.1-os.html)**: a live API | Static bundles to poll | **set aside** 2026-08-29 (`site/build.py:10928`, no ADR) | J (G): the decision holds. OpenCTI's built-in poller cannot read our URL without a connector | Box until an OpenCTI user asks |
| **[MISP core format](https://www.misp-standard.org/rfc/misp-standard-core.html)**: events, attributes, tags | Static feed, one event per entry | **partly**: `id`, `org_id`, tasks | M (G): 1,315 events, all 458 ATT&CK tags match MISP's galaxy | Yes for tasks. Box for the ids |
| **[OpenCTI model](https://docs.opencti.io/latest/usage/data-model/)**: containers and typed links | Uses accepted relation types | **partly**: guidance is lost | M (G), client source read, no live import: Exposure, Detection, Triage and takeaway lines are hidden on 306 reports. Tasks are exported nowhere | Yes (was small) |
| **[MITRE ATT&CK](https://attack.mitre.org/resources/working-with-attack/)**: use the versioned dataset | Pinned, active ids only (0009) | **aligned** | M: local v20.2 equals upstream | No gap |
| **[MITRE D3FEND](https://d3fend.mitre.org/about/)**: countermeasures mapped to techniques | Nothing | **not** | M: no use in `site/`, `docs/`, `tools/` | Box |
| **[OWASP LLM Top 10, 2025](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)**: mark external content, least privilege, adversarial tests, cross-checks | Cross-checks are strong. "Content is data" is an instruction (0038) | **partly**: marking, privilege, tests | M (F): injected text reaches the agent unmarked, the research agent has a shell and `bypassPermissions`. M (F, I): the merge runs no gate. M (I): 11 of 83 intel runs changed a tool or hook. About 2.0% of 1,169 claims wrong after publication | Yes |
| **ISO/IEC 27001 5.7** ([public summary](https://www.isms.online/iso-27002/control-5-7-threat-intelligence/)): collect and analyse on three levels | Operational and tactical. Strategic set aside (0015), indicators set aside (0001) | **partly** | J: the platform cannot show that an organization used it in its risk process | Box |
| **[NIST SP 800-150](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-150.pdf)**: sharing rules, handling marks, correct and retract | Corrects openly (0016). No handling mark kept (0007) | **partly**: marks, notice of corrections | M (F): 452 corrections, none returns to the feed | Yes, when a correction moves a task or the priority |
| **[CSF 2.0](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf) ID.RA-02, -03**: receive intelligence, record threats | The core function | **aligned** | M (B): 36 of 36 core items reached a fire, 33 have an entry | No gap in reach. Drops: see SSVC |
| **CSF 2.0 ID.RA-01, -05**: know own flaws, set priority | Estate layer, empty until a product is named (0030, 0044) | **partly** by configuration | See the CVE row (E) | Only in an instance |
| **CSF 2.0 DE.AE-07, GV.SC-07, ID.IM**: use in event analysis, supplier risk, lessons | Triage lines, supplier incidents, audit | **partly** (was aligned): supplier drops, reader lessons | M (B): a supplier incident at about 570 municipalities was dropped by 4 runs. M (G): Triage on 40 of 195 findings, which needs an honest source, so no quota | Yes for supplier drops |
| **[TLP 2.0](https://www.first.org/tlp/)**: four labels, ask before sharing wider | No gate (0007). Exports state their own label | **set aside** for filtering. **Not** for labelling | J, code: `site/stix_model.py:173` sets TLP:WHITE and `site/misp_model.py:200` sets "all communities", closed source or not. No other lane checked it | Yes, in a private instance |
| **[ISG](https://www.fedlex.admin.ch/eli/cc/2022/232/de) Art. 74a to 74h**: authorities report certain cyberattacks to BACS within 24 h | Watches the law as policy | **not** as a function | M: 8 of 31 home incidents mention a duty | Belongs elsewhere |
| **[CSV](https://www.fedlex.admin.ch/eli/cc/2025/169/de) Art. 12 to 16**: triggers, 14 days to complete | Nothing | **not** | J: Art. 12 exempts no authority | Belongs elsewhere |
| **[FADP](https://www.fedlex.admin.ch/eli/cc/2022/491/en) Art. 24**: report a high-risk breach to the FDPIC as quickly as possible | Not in `policy_watch` | **not** | J: binds private persons and federal bodies, not cantons or communes | Belongs elsewhere |
| **Sector rules**: [ISV](https://www.fedlex.admin.ch/eli/cc/2023/735/de) Art. 12 (federal), cantonal law (Bern: 24 h, 72 h for personal data) | News of a duty is covered | **partly**: no list of duties | J: Bern read in our entry, not in the law. 25 cantons not searched | Belongs elsewhere |

**Count, 34 rows:** 4 aligned, 22 partly, 6 not, 2 set aside by decision (TAXII, TLP filtering). Disputed: SSVC and PHIA.

**Reporting duties.** A mark "this class is reportable" would be on for nearly every confirmed intrusion at an authority, so it would tell nobody anything (J). The deadline belongs in the organization's response plan. The platform's share is news about the duty. One hole: `policy_watch` does not name data protection law.

## The five gaps that would help a reader most

1. **Late (ENISA timely).** Median 22.2 h from signal to entry. Lane B's causes by share of the delay: dropped first 53%, daily slot 32%, no fire 15%. Lanes B and C hold the proposals.
2. **Guidance and tasks stop at our own site (STIX, OpenCTI).** Lane G P3 and P4: write them into the report description, refuse a source that is no URL.
3. **False "affected" rows and dropped fix text (CVE format).** Only an instance with products sees it. Lane E P3 and P4.
4. **One injected page can reach every reader (OWASP LLM01).** Lane F P4 marks the page. Lane I P1 runs the gate at the merge.
5. **Nothing comes back, and corrections go unseen (CTI-CMM, SP 800-150).** Lane H P2: a link on each entry. Lane F P2: a correction that moves a task returns to the brief.

Next in line: the TLP label, labelled lines without a mark for inference (lane D), the CVSS version.

## Gaps named and left

- CSAF export, OSV export, package URLs, matching by CPE: no reader asked, and exact names match correctly.
- TAXII server, MISP `id` and `org_id`, D3FEND ids, an SSVC outcome label.
- Kept page copies (ICD 206): cost more than they return (lane D agrees).
- Strategic reports (0015), organization-side practices of CTI-CMM, ISO 5.7 and CSF, reporting-duty fields.
- An EPSS date: dropping the field from entries is simpler.

## Proposals that no other lane holds

1. **Sharing label.** With a `closed_sources` entry or a `config/instance.yaml`, write no TLP mark and MISP distribution 0. On the public site write TLP:CLEAR. Replaces two constants. It withholds nothing, so 0007 stands. The operator should confirm that reading. Cost: about 20 lines, no tokens. Breaks: consumers see new markings once. Test: a fixture entry with a closed source, both exports read.
2. **CVSS version in the field**, for example `"4.0/9.3"`. Replaces the bare number and the rule that puts the version in prose. Cost: half a day. Breaks: readers of `cvss` in the frontmatter. Test: one fire, where every new score shows its version.
3. **A fire's push stops when it changes `tools/`, `.github/`, `.claude/` or `prompts/` without naming it in the run record.** Replaces the notice of 0038. `.claude/memory/` stays exempt. Cost: a few lines in `tools/publish_run.py`. Breaks: undeclared self-edits. Limit: an injected agent can declare too, so this makes a change visible and does not prevent it. Test: replay the 11 intel runs since 10-01 that changed a tool or hook (lane I) and count the stops. Lane I asks the operator the stronger question: hold such changes for a person. If the answer is yes, this proposal falls away.

## Limits

- ISO texts are not public. The NATO text behind the Admiralty system was not read. ICD 203, ICD 206 and OWASP were read in part.
- PHIA puts "likely" at about 55 to 75 percent (D), the NATO bands that FIRST names at 60 to 90. That speaks for naming the owner of the word.
- No live OpenCTI or MISP server was used. The law texts came from the Fedlex file store.
- Lane numbers were taken over from their reports and not measured again. Samples of 10 to 30 with one rater are weak evidence.
