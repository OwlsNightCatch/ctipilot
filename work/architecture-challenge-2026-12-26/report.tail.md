### F12. Smaller findings

- **Guidance does not reach a STIX consumer. Change.** The four guidance lines sit in the platform's own extension, which `pycti` does not read and the `misp-stix` converter lost. `recent.json` hides 234 Detection lines, and tasks are in neither STIX nor the MISP feed. Add the text to the report `description` and the tasks to MISP. Keep the extension keys. Decide first how `modified` moves for old reports. Test: an import shows the Detection line.
- **CVSS without its version. Change.** 144 of 222 scored entries name the version. It gets its own key beside the score (the form `4.0/9.3` would be read as 4.0 by `content_model.cvss_score`).
- **The task block sits a screen down on a phone. Change.** "Do now" starts 0.95 to 1.05 screens down on a finding page. Site only. Two time groups for tasks were cut: they state a deadline nobody gave.
- **Home incident press rests on one search engine. Try.** `news-search` uses one engine (`tools/fetch_source.py:5005`), the first source for 7 of about 20 Swiss incident entries. A second engine only for the case that all tries fail, after its terms are checked. It showed 3 of the 7 finds in a trial.
- **Audit item 7 checks only the audit's own fixes. Change.** Review sessions shipped 132 of 139 adopted changes. Item 7 covers fixes from every session. A metric is named only where the same fires give a comparison, as in ADR 0032.
- **One recommendation stands in all 11 audit reports since 10-11. Change.** It expires after three reports, and the default is always the present practice.
@@SPLIT@@
## 5. What to stop doing

1. **Printing a latency from dates without a time** (F6). The figure misled a cadence question.
2. **Saying what is not so:** that `main` refuses direct pushes, that notification hooks exist, that a CVE record "names no fixed version" when it does (F1, F4, F5).
3. **"Newest entry wins" on the CVE page** (F1).
4. **A guess about the estate as the reason to drop an exploited flaw** (F2).
5. **The weekly source-health workflow.** The fire sweeps source health itself once the last sweep is 20 hours old (`prompts/cti-run.md:701`), and the workflow is the one place with an unpinned install beside a write token (F10). Judged by the cold review, so check first that nothing else reads its output.
6. **EPSS in entries.** No entry discovered after 11-26 carries one, and a value without a date is wrong the next day. It leaves the template.
7. **`multi-source` on a report that restates one observer** (F8).
8. **Carrying an unanswered recommendation past three reports** (F12).
9. **Proposing a cut again before its recorded condition is met.** Three findings of this program fell for that reason: the late verifier passes (ADR 0024 waits for 1,000 once-read claims, 325 exist), the PD-11 rewrite, and filled requirements (operator orders of 12-04 and 12-25). A review reads the reopen condition first.
10. **Numbers that drive no decision.** Lane H found no decision for 10 of 24 numbers the platform keeps about itself (`lanes/H.md`). The audit names a decision for each or removes it. The cold review cut the exchange of tiles, not this question.

Left to their own exit rules and not cut here: the headline watch (ADR 0034, four audits), the restating sheet (ADR 0032, five fires), the KEV and critical-CVE pairs between the sweep plan and the stream (one fire so far).

## 6. The standards crosswalk

@@CROSSWALK@@
| **[OpenSSF Scorecard](https://github.com/ossf/scorecard/blob/main/docs/checks.md)** and **[SLSA 1.0](https://slsa.dev/spec/v1.0/levels)**: branch protection, tests before merge, pinned dependencies, least token rights, provenance | Feature branch and auto-merge (0003). No force push or deletion on `main`. No pull request rule, no status check, `contents: write` in all four workflows, one unpinned install, no provenance | **partly** | I: API `rules/branches/main`, `.github/workflows/source-health.yml:67` | Yes for the rule on `main` and the pin (F5, F10). Provenance: no reader asked |

**Count, 35 rows:** 4 aligned, 23 partly, 6 not, 2 set aside by decision (TAXII, TLP filtering). Disputed between lanes: SSVC (lane C wants its mission question in the gate, lane J rejects only a second label) and the yardstick (lane D wants the owner beside each likelihood word, lane J fixed bands).

**Reporting duties.** The Swiss texts were read at source: ISG Art. 74a to 74h (24 h to the BACS, for federal, cantonal and communal bodies), CSV Art. 16, FADP Art. 24. A mark "this class is reportable" would be on for nearly every confirmed intrusion at an authority, so it would tell nobody anything. The deadline belongs in the organization's response plan. One hole: `policy_watch` does not name data protection law.

**Gaps named and left** because no reader would gain: CSAF, VEX and OSV export, package URLs and CPE matching, a TAXII server, D3FEND ids, an SSVC outcome label, kept page copies (ICD 206), strategic reports (0015).

## 7. Questions for the operator

Each speaks to a hard rule or a standing order. The evidence is in the finding named.

1. **The citation ban on CVE record pages (F1).** May the record be cited as a corroborating source for fix and workaround only? Yes: an entry like Evidian carries its fixed builds with a citation, about one entry a month. It reopens a door closed after 21 entries had cited such pages. No: with F1 the entry can still say that the builds stand in the record the CERT links.
2. **The doubt sentence of PD-11 (F2).** Do you confirm that for a flaw with reported exploitation, "no known use here" does not decide a drop? Yes: a handful more entries a month, and a ServiceNow case no longer waits 60 h. No: fires keep guessing an estate that ADR 0030 calls unknown.
3. **Corrections and the brief (directive of 08-28, ADR 0042).** May a correction on a critical or high entry that moves a task or the priority carry a change line? 22 of 73 corrections since 10-26 did, 17 of them on critical or high entries. Yes: a reader who acted sees the change in the brief, with bursts after audits (9 fell on one Sunday). No: it stays in the closed list under the feed, on the entry page and in the feeds.
4. **`main` and unattended tool changes (ADR 0003, 0038).** Should `main` get a rule that refuses direct pushes, as two documents already say? Should a fire's changes to `tools/`, `prompts/`, `.claude/` and `site/` still merge unattended (11 of 83 runs)? Holding them closes the widest path from a hostile page to the site, and repairs would wait for you.
5. **Who is told (ADR 0014).** Does anyone act between 18:00 and 07:00 Swiss time? If not, one fire a day is right and stays. Should an instance be able to send a critical finding to an on-call channel by webhook (one key, one secret, about two messages a week)?
6. **The sharing label (ADR 0007).** Every export says TLP:WHITE and "all communities" (`site/stix_model.py:173`, `site/misp_model.py:200`), also on an instance with closed sources. Is a truthful label a filter? This waits for the first instance.
7. **The rating on the first line (ADR 0010).** 86% of entries carry one of two values. Keep the code in data and exports and take it off the reader's first line, or keep it? Lane D advises the first. The rule "exactly one rating" stays either way.
8. **Who owns `prompts/research-missions.md`?** It holds the standing questions of every fire, and agent sessions changed it five times since 12-19. ADR 0034 says agents never write requirements. Is it a requirement or a prompt?
9. **Old flaws that KEV adds in a batch.** 14 were dropped on 12-16 for "no reported use against European public bodies", a test PD-11 does not contain. One short entry for such a batch, or the drop?

## 8. What was not examined

- **No reader.** Whether anyone acts on an entry is unknown. No field or channel holds it. Page views and feed use were not read.
- **No live consumer.** No OpenCTI or MISP server took an import. The OpenCTI judgment rests on its client's source.
- **The newest rules.** One fire ran on v4.157 or later, none on v4.161 or v4.162. Findings that depend on them say "measure first".
- **Incidents and campaigns** have no outside reference list, so their miss rate is unknown. The relevance of 14 KEV additions without an entry was not judged.
- **Detection lines** were not in the residual error sample.
- **A live agent on a hostile page** was not tried. The test stopped at the extractor.
- **An instance.** The computed layer ran on a fixture with invented products. The routine token's limits were not tested.
- **Standards not read at source:** ISO/IEC 27001 and 27002 (one public summary), NATO AJP-2.1, the MISP core format, D3FEND, the OpenCTI data model. CTI-CMM was read in 4 of 11 domains, the OWASP list in 4 of 10 risks.
- **Single raters** carry the false inclusion count, the sentence marks and the correction causes. Costs are the tool's estimates, not a bill.

## 9. Review

`Review:` the cold lane (`lanes/cold.md`) argued for the present design on 24 findings. 17 survive, 16 of them narrowed, and 7 do not. It overturned the PD-11 rewrite and the product class list (F2), the typed reopen condition, the cut of late verifier passes, the `offers` field, operator-owned requirements, the one-line list for routine incidents, a priority rule for exploited flaws, and the removal of the paired KEV and critical-CVE steps. It moved four proposals to operator questions (Q1, Q3, Q4, Q6). Its own trial showed that a gate at the merge would stop legitimate releases. Its general charge stands: several lanes measured fires that ran before the rule they judged.

## Appendix: findings that did not survive

| Finding | Why it fell |
|---|---|
| Most drops cannot come back (typed reopen condition) | v4.161 already puts CVE ids first on each drop line and no fire has run on it. Two of the proposed types have no source a tool can read. Wait and measure after five fires |
| Late verifier passes buy nothing | 443 of the 734 reads were the evidence for a cut v4.152 already made. 325 once-read claims exist against the 1,000 of ADR 0024. The saving is at most 3.25 USD a fire |
| The discriminator is rare, entries do not point to ready material | v4.157 tells the composer to look for the Triage line and the verifier files a missing one. The pointer rests on two entries and fits in Detection today |
| No intelligence requirements | The records are empty by the operator's orders of 12-04 and 12-25. ADR 0034 is one day old and has an exit rule |
| Routine incident entries change nothing | The incident floor answers a real miss (v4.79). Five incidents, one judge. "No action" is not "no value" |
| Exploited flaws at `notable` | No proposal of its own. Two of the four cases are not reachable before authentication |
| Steps done twice | The pairs differ: on 12-26 the EUVD window listed 16 critical flaws and the stream gave 0 leads |
