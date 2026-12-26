# Lane C: triage

**Verdict: holds with changes.** The four tests of PD-11 and the refusal to let a score admit an entry hold against the evidence. The text of the gate is looser than what the fires do, it gives no yardstick for exposure, and two of its rules contradict each other on small Swiss incidents.

Marks: **[M]** measured, **[J]** judged. Scripts, cards, gate text and both cold readings stand in `work/architecture-challenge-2026-12-26/C/`.

## 1. Standards read

| Standard | Text read | What it asks here |
|---|---|---|
| CISA SSVC guide, November 2022 | `https://www.cisa.gov/sites/default/files/publications/cisa-ssvc-guide%20508c.pdf` | Five decision points: exploitation, technical impact, automatable, mission prevalence, public well-being. Table 9 gives 36 rows and four outcomes. "Unknown" is no value: the analyst takes the most reasonable assumption |
| CERT/CC SSVC | `https://certcc.github.io/SSVC/howto/deployer_tree/` (opening part only) | The deployer decides per patch and needs an inventory of its products |
| CVSS 4.0 | `https://www.first.org/cvss/v4.0/specification-document` | Base is only one part. The consumer adds threat and environment |
| EPSS | `https://www.first.org/epss/faq` | Probability of exploitation in 30 days. "EPSS is not a complete risk score" |
| CISA KEV | `https://www.cisa.gov/known-exploited-vulnerabilities` | Three criteria: a CVE id, reliable evidence of active exploitation, a clear remediation |
| Two analysts, one decision | Plain test, no source text | Two cold readers of the same rule |

## 2. Is the gate one rule an outsider can apply?

**The text is a set of cases around one rule.** [M]

- PD-11 is 1,075 words (`prompts/cti-run.md:86-107`). A reader also needs Phase 2 item 8 (202 words, line 444), the critical rule for edge flaws (160 words, line 609) and the incident floor (184 words, line 615).
- The core is short: relevant, and one of (a) to (d). It dates from 3.3 (`prompts/CHANGELOG.md`).
- Later releases added cases: 3.5 (completeness), 3.19 (actions split off), 3.29 ("otherwise is real"), 4.2 (quality first), 4.17 (the high bar, the incident floor), 4.79 and 4.80 (constituency incidents kept), 4.95 (critical edge flaws), 4.147 (identity core, many-CVE releases), 4.152 (whole advisory batches), 4.157 (drop reasons, suppliers, scope marks, threat map), 4.161 (rule advisories).
- Most additions trace to one named miss. None removed an older case that I found in the CHANGELOG lines on PD-11.

**Replay.** Population: items with an id in `triage.json` of ten December fires, 43 published as new and 103 dropped on relevance (drops for "covered" or "out of window" removed by hand). Sample: 15 and 15, seed 20261226. Two cold agents, one Sonnet and one Opus, saw only the gate text and the fact cards.

| Pair | Same publish or drop decision | Cohen's kappa |
|---|---|---|
| Reader 1 and reader 2 | 26 of 30 | 0.59 |
| Reader 1 and the fire | 19 of 30 | 0.27 |
| Reader 2 and the fire | 23 of 30 | 0.53 |

- **Every disagreement with the fire goes one way.** Neither reader dropped any of the 15 published items. Reader 1 published 11 of the 15 dropped ones, reader 2 published 7. [M]
- Seven dropped items were published by both: ManageEngine Applications Manager, Okta on O-UNC-053, Aleno, seven Linux TCP root exploits, GESBAC, the BLA obfuscator, HESPERIS (cards 3, 4, 7, 9, 25, 26, 28). None has an entry today (`tools/lookup.py`). [M]
- The two readers agree on the priority of 13 of the 22 items both published. Bedag Informatik got `high` from one and `routine` from the other. The fire triaged it `high` and the entry stands at `routine`. [M]
- They called 7 and 8 of their own 30 decisions a coin flip. [M]

**Which clause the seven turned on.** [J]

| Clause | Cards | The gap |
|---|---|---|
| (d) primary technical analysis | 4, 26 | The fire asks for a European victim or a real attack. The text of (d) does not |
| (c) nexus and lesson | 7, 25, 28 | The fire asks for a named public-body customer or a vector |
| Item 8, unauthenticated control of a management product | 3 | Both readers took item 8 as a reason to publish. Record 0028 says it does not widen the gate |
| (a) or own mechanics | 9 | Local root with public exploits is not placed |

So the real bar is stricter than the written one, and it lives in the habits of the fires. A stricter model or a more literal one would change the volume. If the readers' rates held for all 103 relevance drops, those ten fires would have shipped about 48 to 76 more entries beside the 43. This is an extrapolation from 15 cards.

**Limits.** The sample is half published, the true share is about 30%. The cards came from research agents, so I cut their sentences on why an item was borderline. The readers applied today's text to items of older versions. Cards 3 and 25 meet rules that shipped on 12-25. They had no coverage brief.

## 3. Drop regret

`state/cve_history.jsonl` holds 331 CVEs with 430 events, all of them `dropped` and all from the backfill. No `returned` event exists yet, so I matched the drops with the entries. [M]

- 30 dropped CVEs got their first entry after the drop, in 24 entries: 1 critical, 7 high, 15 notable, 1 routine by today's priority. Another 33 dropped CVEs had an entry before the drop and are no regret.
- 8 dropped CVEs entered KEV on or after the day of the drop. Seven have an entry. One has none by decision (CVE-2026-106931, a product of the Japanese market).

**Was the deciding information public on the day of the last drop?** I compared each drop line with the dates of the sources in the entry.

| Answer | Entries | Cases |
|---|---|---|
| Yes | 16 | Acronis plugin, FortiSandbox and FortiSIEM, WS_FTP, Linux TCP, Android SMS, Quay, Windchill, Roller, Movable Type, Jira, Ivanti ITSM, FortiWeb, FileMaker, ServiceNow, Samba, MongoDB Ops Manager |
| No, a new fact came | 8 | SAP July, MikroTik, AhsayCBS, .NET code integrity, PXECUTE, Mirth Connect, Apache httpd, Keycloak |

The dates are measured. The assignment is my reading.

**What the gate lacked in the 16.** [J]

1. **A test of the flaw's own mechanics (8):** WS_FTP, Linux TCP, Quay, Jira, Ivanti, FortiWeb, Samba, MongoDB. The clause existed since 3.29, but the line rested on missing exploitation. Record 0028 now covers most of them.
2. **A yardstick for exposure (4):** Acronis, Roller, Movable Type, ServiceNow. All four were known as exploited on the day of the drop. They fell because no Swiss use was shown.
3. **A rule for an unreadable vendor page (2):** Windchill and FileMaker. FileMaker was dropped as "KEV listing only, vendor page unreadable" and published a day later from the same two sources.
4. **A look at the reopen condition (1):** FortiSIEM. A public exploit write-up is dated 10-20. The fires of 10-21 and 10-22 dropped it again.
5. **Unclear (1):** Android, a denial of service with a public exploit.

Record 0028 does not reach group 2. It is about control without login and says nothing about how to judge exposure while the product watchlist is empty.

## 4. False inclusion

Sample: 30 of the 189 non-legacy entries since 2026-11-01 with priority below `high`, seed 20261226. Question: would a responder at a Swiss public body do anything different after reading it? **All of this is judgment by one reader.**

**The honest answer is no for 9 of 30.** [J]

| Kind | No | Of |
|---|---|---|
| Vulnerability | 1 | 14 |
| Threat and research | 4 | 11 |
| Incident | 4 | 5 |

- The no list: Sophos fake interview, BOSSAI, Okta on mail.tm, Booba, PXECUTE, God Mode at the Border, French Treasury, Axpo, LeaderboardCoup.
- **Clearest no:** Axpo ("no change to your controls follows from releases that name no vector or actor", its own takeaway). French Treasury (no product, no CVE, advice to install Microsoft fixes). Booba (list the hosts without an agent).
- **Clearest yes:** Contracon (look for a FortiGate automation stitch that recreates a hidden administrator). Kaspersky on ESXi (find monitoring servers that store a root password). Events Booking for Joomla (exploited, common on communal sites).

**The incident result has a cause in the text.** The calibration says: "Only for awareness": drop (line 100). The incident floor says a confirmed incident on the constituency "is kept at this floor, not dropped" (line 615). Of 23 `routine` incident entries since 11-01, 22 have no action. [M] Three of the last twelve state in their own takeaway that no control changes (Axpo, tl Lausanne, Nestlé). [M] Both readers named this contradiction without a prompt.

A peer still wants to know that a neighbour was hit. That is a list line, not an entry with sources, verifier passes and a page. [J]

## 5. The gate against SSVC

| Decision point | Gate today | Better for this reader |
|---|---|---|
| Exploitation | Strong in (b), the critical rule and KEV leads. Minimum evidence is not stated: a bare EUVD flag or one vendor's telemetry was a guess for reader 2 | **SSVC** on evidence: "reliable evidence" from "a credible source" |
| Automatable | Not named. "Unauthenticated network attacker control" is close. The stream rule uses it | **Equal.** One word would help, no new rule |
| Technical impact | "Control" in item 8 means total | **Equal** |
| Mission prevalence | Replaced by "plausible exposure" and lists of product kinds that differ: "exposed edge", "identity core", "edge, mail, identity or management" | **SSVC.** It forces a value where the gate leaves a doubt that resolves to drop |
| Public well-being | Absent, although emergency services are in the profile | **SSVC in principle.** I found no case that turned on it |
| Newness, a decision in 7 days, a transferable lesson | Present | **The gate.** SSVC ranks patches. It has no place for campaigns, incidents and research |

**Ten published entries**, drawn with the same seed from the 60 vulnerability entries since 12-01 that carry a CISA assessment. The three technical values are from the CVE records of today. Keycloak uses the public exploit its entry cites. Mission is unknown here, so I give medium and high.

| Entry | Values | SSVC medium / high | Priority |
|---|---|---|---|
| Cisco ASA and FTD | active, yes, total | Act / Act | critical |
| AEM Forms (old KEV row) | active, yes, total | Act / Act | notable |
| Acronis cPanel plugin | active, yes, partial | Attend / Act | notable |
| iOS MobileBackup | active, no, total | Attend / Act | notable |
| Linux BPF local root | active, no, total | Attend / Act | notable |
| Keycloak brokering | poc, no, total | Track* / Attend | high |
| IBM Verify Identity Access | none, yes, total | Track / Attend | high |
| Ivanti ITSM | none, yes, total | Track / Attend | high |
| YOOtheme Pro | none, yes, total | Track / Attend | notable |
| Webmin login bypass | none, yes, total | Track / Attend | notable |

- Read Act as critical, Attend as high, Track* as notable. Six of ten are consistent for one of the two mission values. In the other four SSVC asks for more, and all four are exploited.
- Over all 64 entries with a CVE record, 27 are exploited and 10 of those are `notable`. [M]
- The written high bar explains this (exposure, 7 days, in the window). For a brief about what is new the platform's order is defensible. A patch team must not read `notable` as "patch later". [J]

**The same public facts lead to both outcomes.** [M] In December 15 published entries have the best values "no exploitation, automatable, total impact". 23 CVEs with exactly these values were dropped and never got an entry, 17 of them with a CISA assessment dated on or before the drop day. Published: Webmin, HPE Central, Mirth Connect. Dropped: ManageEngine Applications Manager, Xen Orchestra, ConnectWise R1Soft, Intercede MyID. Class and conditions of the product decide, and the gate has no agreed list for that.

## 6. Recorded, visible, reversible

Source: 378 `borderline-drop:` lines of the 31 December fires. [M]

| Property | Result |
|---|---|
| Recorded with a reason | Mostly. 355 of 378 name a reopen condition. `triage.json` exists for 13 of 31 fires. The 12-24 fire has 17 drops there and 15 lines, the 12-25 fire 9 and 8 (some lines join items, so this is no exact loss) |
| Visible | Yes, on the run page (`site/build.py:9225`). By CVE only for lines that carry an id. 298 of 378 lines carry none |
| Reversible on a new fact | **Only by CVE and only for exploitation.** All 430 stored drops have no facts, so a public exploit does not bring them back (`tools/vuln_history.py:119`) |

Three holes:

1. **Reopen conditions that no tool can see.** 48 lines name a proof of concept, 162 a deployment or nexus, 170 a vector, detail or statement (a line can name several). 248 of 355 name neither exploitation nor a proof of concept. After 14 days they are out of the brief.
2. **An exploited flaw that was dropped never returns.** From v4.161 a drop stores its facts. When they already say exploited, `news()` returns nothing for good (`tools/vuln_history.py:121`). That is the group of Movable Type, ServiceNow and Roller. I read the code and did not run a case.
3. **Vulnerability drops without an id.** A word search finds 65 lines without a CVE that speak of flaws, advisories or patches. At least a dozen are plain vulnerability drops, for example "the window's eight EUVD 9.0+ records" (12-14), LiteLLM and Apple 27.3. The rule to put ids first is new in v4.161, and one fire has run since.

## 7. Rule or judgment

- **What a rule settles today: nothing live.** The stream gave 0 leads in its one fire. Scope rules and rule advisories have no input in the public profile. So no rule settles something that needs judgment, and nobody can say yet whether one will. [M]
- **What a rule could settle: the search, not the decision.** I tried the obvious rule on December: drop a CVE that is not exploited, has no public exploit and is not both automatable and total. It drops 25 of the 75 CVEs that never got an entry. It also drops 13 of 64 published entries, 5 of them `high` (QEMU, Keycloak, Evidian, Shibboleth, Samba). The values are of today, not of the drop day. [M]
- The reverse rule, publish everything automatable and total, would add up to 23 CVEs in 26 days and undo record 0017. [M for the count]
- **Repeat work is the part a rule can take.** About 66 of 378 lines say in some form that nothing new happened (word match, rough). Node.js CVE-2026-143945 was judged on 12-19, 12-22 and 12-23, Ivanti ITSM on 12-10 and 12-11. [M]
- 298 lines without a CVE are campaigns, incidents and reports. Public records decide none of them.

Records 0028 and 0046 hold here: a score or an SSVC value may raise a lead, never admit or drop one.

## 8. Findings, ranked by effect on a reader

1. **Exposure has no yardstick.** Four exploited flaws were dropped because no Swiss use was shown, then published. 20 of 74 December drop lines with a CVE rest partly on "niche" or "no Swiss deployment" (word match). CatDV was published although its own triage note calls the nexus indirect. Confidence: high.
2. **The written gate is looser than the practised one.** 11 and 7 of 15 dropped items pass it for a cold reader, and no published item fails. Confidence: medium, 30 cards.
3. **The incident floor contradicts the calibration.** 4 of 5 sampled incidents change nothing for a responder. Confidence: medium, small sample and one judge.
4. **Most drops cannot come back.** Section 6. Confidence: high.
5. **Drop lines still rest on missing exploitation alone.** 27 of 74 name no condition of the flaw or its exposure (word match). Eight of the 27 concern a CVE that has an entry. All predate the fix of v4.157. Confidence: medium.

## 9. Proposals

**P1. Exposure by product class.** Replace the lists of product kinds in PD-11 (b), item 8 and the critical rule with one list of class ids from `site/product_classes.yaml` (25 classes, already maintained). A product in a listed class counts as exposed. "No known Swiss deployment" is then no drop reason for an exploited flaw.
- Alternative: a filled watchlist. The operator decided against it.
- Replaces: three differing lists and the phrase "widely deployed".
- Cost: about half a day, no extra call per fire. Breaks: more entries for exploited niche products. The critical rule keeps its present four classes, so its bar does not move.
- Test: replay the 74 December lines and count what flips. Accept when Movable Type and ServiceNow flip and fewer than five others do.

**P2. Write the practised bar into the gate and cut the cases.** Turn PD-11 into the four tests, each with one "not when" line taken from real drops: (c) not when no vector, no public-body customer and no lesson is stated, (d) not without an observed attack or a detection a team can use now. State the minimum evidence for "exploited". Move the reasons to the decision records.
- Alternative: keep the text and accept that each model draws its own line.
- Replaces: the calibration paragraph, the breach gate paragraph and the examples inside (b). Target: at most 600 of 1,075 words.
- Cost: one day with a cold review. Saves about 600 tokens per read. Breaks: a lost case can bring back an old miss, so each removed case needs a card in the test.
- Test: the same 30 cards with two new cold readers. Accept at 26 of 30 against the fire for both readers.

**P3. Small Swiss incidents become one line.** A constituency incident without vector, actor or behaviour goes to a dated list on the site (victim, date, source, what to ask the provider), not to an entry. It becomes an entry when a vector or an actor is named.
- Alternative: keep the entry and accept the contradiction.
- Replaces: the second half of the incident floor and about 23 entries in eight weeks.
- Cost: a small data file and one page section, one to two days. Saves composition and verifier claims. Breaks: the entity link and the changelog for these cases, and source rules must still hold for the line.
- Operator question, because 4.79 decided the opposite on purpose: do peers need an entry, or only the fact?
- Test: list the 23 entries as lines and ask one responder what is missing.

**P4. A drop carries a typed reopen condition.** One word from `exploited`, `public-exploit`, `vendor-detail`, `victim-named`, `none`, in the drop line. The history stores it. A drop with known exploitation returns when its own condition is met, which closes the hole at line 121.
- Alternative: longer drop lines in the brief. Record 0050 rejected that for its reading cost.
- Replaces: the free sentence after "Reopen on".
- Cost: about a day in `tools/vuln_history.py` and the gate. Breaks: old lines have no type and keep today's rule.
- Test: feed the 24 cases of section 3 and count how many return on the right day.

## 10. Not tested

- The gate against items that no research agent returned. The sample starts after collection.
- The stream and the return rule on live fires. One fire, 0 leads, 0 returns.
- Agreement on false inclusion. One judge only.
- SSVC with a real mission value. The profile has no inventory by the operator's decision.
- The effect of v4.157 on drop reasons. Its single CVE drop so far (imperia CMS) names its precondition.
