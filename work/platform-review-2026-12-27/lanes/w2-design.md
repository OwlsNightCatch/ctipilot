# Lane w2-design: outages (2.1) and the feed rule (2.3)

Design and replay only, 2026-12-27. No code, prompt or state was changed. Line numbers were read while other lanes edited `prompts/cti-run.md` and `tools/check_run.py`, so search for the quoted symbol first and use the number as a hint.

Skills used: `engineering:architecture`, `engineering:testing-strategy`.

---

## A. Outages without an attacker

### A1. Decision

**A kind of its own: `kind: outage`.** It carries `techniques: []`, always. It means: a service failed, and no cited source states an attack.

| | Kind `outage` (chosen) | `incident` with a marker (rejected) |
|---|---|---|
| Code that asks for `kind == "incident"` | Leaves outages out without a change | Counts an outage as an attack until each place learns the marker |
| Places that would need the marker | none | `site/threat_landscape.py:210`, `:378`, `:420`, `tools/threat_records.py:620`, `tools/threat_model.py:351`, `tools/scope_rules.py:118` (treats every incident as exploited), `tools/revision_watch.py:526-530`, `:597`, `tools/check_run.py` `ATTACK_REQUIRED_KINDS`, `site/build.py:5941` |
| If one place is missed | The outage is missing from a list | The threat model learns an attack that never happened |
| ATT&CK gate | Needs no exception, the kind is not in `ATTACK_REQUIRED_KINDS` | A second exception beside the constituency floor, and a way to ship an attack without a mapping |
| Filter and exports | The site's chip, STIX label and MISP tag come from the kind by themselves | Each needs the marker added |
| Cost | A new value for consumers of the JSON files | A new field for the same consumers |

Also rejected: `policy` as a stopgap (the DENIC entry of 2026-05-09). The taxonomy defines it as a regulatory action. A tag alone fails for the same reason as the marker.

**What the entry must say.** Who states that it was no attack, and as of when ("HUG rules out a cyberattack at this stage"), or "cause not stated". Never "no attack" as the pipeline's own words.

**If the cause turns out to be an attack,** the same entry changes: an `update` record with `kind`, `techniques` and what else moved in `fields`. It keeps its id. The reverse is a `correction`.

**A suspected or confirmed intrusion is never an outage.** A precautionary shutdown during a security investigation stays an `incident` under the incident floor.

### A2. Places to change

| Place | Change |
|---|---|
| `site/content_model.py:48` `KINDS` | add `"outage"` |
| `site/content_model.py:247` `KIND_DAILY_SECTION` | `"outage": "active-threats"`. The section holds incidents and disclosures. The titles at `site/build.py:2652`, `:2663`, `:3953` gain "outages" |
| `site/taxonomy.yaml:47` | theme `outage` with a comment, because the gate asks for at least one tag. Only this kind carries it |
| `site/threat_landscape.py:41` `SKIP_KINDS` | add `"outage"`, so it gives no vote to the threat model |
| `tools/check_run.py:4573` `ATTACK_REQUIRED_KINDS`, `:4574` | no change. Add a test that `outage` is in neither set |
| `tools/check_run.py:4771`, beside the empty mapping FAIL | new check `outage-form`. FAIL on an `outage` with a technique, with an `actor:`, `campaign:` or `malware:` key, or with priority `critical`. WARN above `FLOOR_PROSE_WORDS` (120) words before the labelled lines |
| `site/build.py:5941` and the text at `:5904` | leave `outage` out of the hunt backlog |
| `site/stix_model.py:363` `report_types` | `["outage"]` for this kind (the vocabulary is open). Today every kind but `vulnerability` becomes `threat-report` |
| `site/misp_model.py:113`, `site/stix_model.py:314`, JSON and feeds | no change, they pass the kind through |
| `site/build.py:4270` (filter), `:3595` (words) | no change, the chip "Outage" appears from `ACTIVE_KINDS` |
| `prompts/cti-run.md:91` PD-11(c) | add the sentence of A3 as a second path under (c) |
| `prompts/cti-run.md:80` | name `outage` beside `policy` as a normal kind |
| `prompts/cti-run.md:96` breach gate | "An outage without an attacker is judged by the outage sentence of (c), not here." |
| `prompts/cti-run.md:374`, `:376` (S2, S4) | return an outage that meets the sentence. No new source and no new sweep |
| `prompts/cti-run.md:624` incident floor | one sentence: an outage has the same length, `routine` by default, `notable` when it took down emergency numbers, patient care or a security control |
| `prompts/cti-run.md:635` ATT&CK rule | an `outage` maps nothing |
| `prompts/entry-template.md:155` | a short `outage` skeleton |
| `prompts/check-run-fixes.md` | a row for `outage-form` |
| `.claude/agents/cti-research.md:69` | the same sentence in the relevance bar |
| `.claude/agents/cti-verification.md:177` (F16) | outage above `notable`: F16. A cited page that states or suspects an attack: F11. "No attack" without its owner: F3 |
| `docs/pipeline.md:147`, `:314`, `:434-445` (kinds table), `:1809` (gate list) | the kind, its empty mapping, the new check |
| `.claude/memory/decision-2026-12-06-constituency-incident-floor.md` | one line: outages have their own kind, the floor is for attacks |

The DENIC entry stays `policy`. It is a migrated entry, and those are not touched (directive of 2026-12-04).

### A3. The size bar as one sentence for the prompt

> An outage of an IT, cloud or telecom service with no attacker stated gets an entry (`kind: outage`) when it hit a public body of the home region, a critical service there (emergency numbers, hospital, telecom, energy, water, payments) or a service whose users in the home region a cited source names, **and** a cited source states that it lasted an hour or more, that the public could not use the service, or that an authority warned the public. A provider's own short status notice alone never carries one.

Three readings of Q7 are in it, for the commander to confirm:
- "Swiss" is written as "home region", because prompts carry no organization value.
- "A critical service" means one in the home region. Without that, every foreign hospital outage qualifies (UZ Brussel, 2026-11-10).
- "Reached the public" is tested by use or by a warning. Press coverage alone would let everything in, since a press article is how a fire learns of it.

Two sources and the carve-outs hold as for every entry.

### A4. Replay

**The nine dropped items are nine drop lines about five events, and two of the five are not outages without an attacker.**

| Drop line | Event | Under Q7 | Why |
|---|---|---|---|
| `runs/2026-11-13/2026-11-13T0256Z-intel.md:1088` | Microsoft 365, 12 to 13 November | **Entry** | Nearly 24 hours by the later report. SRF, Inside IT: Swiss companies, slight effects at the federal administration. Defender XDR was down too, so `notable` |
| `runs/2026-11-14/2026-11-14T0255Z-intel.md:550` | same | none of its own | Same finding |
| `runs/2026-11-15/2026-11-15T0356Z-intel.md:470` | same | quiet update | First cause stated (capacity upgrade) |
| `runs/2026-11-17/2026-11-17T0355Z-intel.md:472` | same | quiet update | Cause revised. The phishing lure in this line is a separate item and stays dropped |
| `runs/2026-11-18/2026-11-18T0356Z-intel.md:581` | same | quiet update | Preliminary report: a defect in a gateway process |
| `runs/2026-12-19/2026-12-19T0355Z-intel.md:1277` | Schaffhausen 112, 117, 118 | **Entry** | 23:33 to 03:28, whole canton, public warned through Alertswiss. "Cause not stated". `notable`. Both articles relay one cantonal notice, so the verification value says single source |
| `runs/2026-12-22/2026-12-22T0355Z-intel.md:1112` | HUG Geneva | **Entry** | All day, operations postponed, about 30 emergency patients redirected. HUG rules out an attack "at this stage". Failover to the second data centre did not start. `notable` |
| `runs/2026-12-19/2026-12-19T0355Z-intel.md:1265` | ILS Erding (Bavaria) | no | Not an outage: 112 stayed up, unauthorised access was suspected and police investigate. Outside the home region. The incident floor decides, as it did |
| `runs/2026-12-27/2026-12-27T0355Z-intel.md:997` | Blackboard | no | Blackboard investigates a security incident. No institution in the home region named |

Result: **three entries in 57 days**, and seven of the nine drop lines would have been that entry or its updates.

Two more events stood in the findings files and not in the list of nine:
- **Salt**, fixed-line internet, 2026-11-18, about 20:00 to midnight (`work/2026-11-22T1407Z-audit/findings.G2.yaml:279`): meets the size bar, but has one source. An entry only with a second one.
- **UZ Brussel**, 2026-11-10 (`work/2026-11-11T0256Z-intel/findings.S4.yaml:233`): no, outside the home region.

So the expected volume is one or two a month. This is a lower bound: no agent was asked for outages, so an unknown number never reached a findings file.

### A5. Record

Title: **"An outage without an attacker has a kind of its own"**. It extends [0017] (what passes the relevance gate) and [0009] (no mapping without behavior), and supersedes neither. Reopen when: more than four outage entries appear in a month, or one entry of this kind turns out to have been an attack that a cited source had already stated.

### A6. Tests

- `tools/test_check_run.py`: an outage with an empty mapping passes. One with a technique, an `actor:` key or priority `critical` FAILs. 121 words WARN, 120 do not. An `incident` with an empty mapping outside the floor still FAILs.
- `site/test_build.py`: the entry stands in its section, has a filter chip, is absent from `hunts.json`, and leaves `threat_landscape` output byte for byte equal with and without it.
- `site/test_exports_guidance.py`: STIX `report_types` is `["outage"]`, MISP carries `ctipilot:kind="outage"`.
- `tools/test_entry_record.py`: a record that moves `kind` from `outage` to `incident` with techniques passes the gate.

---

## B. What returns an entry to the feed

### B1. The rule

`age = record.at - entry.discovered_at`, the same measure as record 0060, the limit of 30 days included. `need` and `may` are what `change_moves` returns today.

```
returns(record) = record.change is present, and the gate accepts it only if:

type update, not internal
  age <= 30 days:  kind in may + withdrawn*                         (as today, plus one kind)
                   required when need is not empty                  (as today)
  age >  30 days:  kind in {exploited, priority} and kind in need   (required)
                   or kind = withdrawn*                             (allowed)
                   anything else is refused: the update is quiet
type correction:   as today (0060)
improvement, internal: never
* the entry named a fix before, and that CVE's `fixed` text changed or it lost `patch-available`
```

`need` already means what Q4 says for two of the three cases. `exploited` is a CVE not called exploited before, and a mere KEV listing is not one. `priority` is a rise, and a lowered priority is none.

**One kind is missing: `withdrawn`** ("Fix withdrawn"). Meaning: a fix the entry named was withdrawn or reissued, or no longer protects, so whoever applied it must act again. Kind `fix` cannot carry this, because the diff cannot tell a withdrawn fix from a new version:

- 10 updates of the 60 days moved a named fix by the tool's test (`target_moves`). By their summaries none withdrew a released fix. The closest was a planned release replaced by another (Cisco wireless backhaul, 2026-10-31, young). The two on old entries were a reworded version (Simatic IoT2050, 2026-11-07) and patches released for more models (Xerox, 2026-12-23).
- The one real case was missed by that test: Cisco Secure Email Gateway, 2026-11-04, entry 49 days old and critical. Cisco reissued 15.5.5-014 under the same number and asked those who had patched to check.

So the composer declares it, the tool checks that a named fix moved, and the verifier checks the claim. "Reissued" is my reading of Q4's "withdrawn". Read strictly, the Cisco case would be quiet.

Rejected: a cut at 30 days without exceptions (hides Forminator and Elementor Pro). Kind `fix` on old entries (lets in the two false cases and every first fix). Age from the last return instead of from `discovered_at` (a long story would never age, and 0060 measures it the other way).

**One conflict needs a decision.** `prompts/computed-advisory.md:11` tells a fire to write an `action` line when a rule of the organization adds an advisory to an existing entry. On an entry older than 30 days the new rule would refuse it. Proposal: allow kind `action` at any age when the record adds an id to `rule_advisory.ids`. The public profile makes none, so nothing in the replay changes. Without the exception an instance would not see an advisory that its own rule asked for (0049).

### B2. Places to change

| Place | Change |
|---|---|
| `site/content_model.py:126` `CHANGE_KINDS` | add `"withdrawn"` after `"fix"` |
| `site/reader_view.py:33`, `:39` | labels "Fix withdrawn" and "Withdrawn fix corrected" |
| `site/assets/css/styles.css:3902`, `:4122` | color of `.ck--withdrawn` as for `exploited` |
| `tools/entry_record.py:603` `change_moves` | add `withdrawn` to `may` by the test above, outside the priority filter. `need` stays |
| `tools/entry_record.py:678` | `UPDATE_RETURN_DAYS = 30` beside `CORRECTION_RETURN_DAYS`, two constants, so each can move alone |
| `tools/entry_record.py`, new `returning_moves(need, may, age, rec)` | cuts both lists for an old entry |
| `tools/entry_record.py:271` `record_problems` | pass the cut lists for an `update` |
| `tools/entry_record.py:704` `change_problems` | keep the **uncut** `need` for the `internal` branch. An internal record that adds a first fix or a task to an old entry must still FAIL, because its history would hide it. The refusal names the age and the three cases |
| `tools/entry_record.py:243-275`, the NOTE on a moved target | on an old entry it asks only "was a fix withdrawn or reissued?" |
| `tools/check_run.py:4196`, `:7673` `check_change_lines` | a constant for the first version of the rule, passed on as `corrections=` is today, so older records are not judged |
| `prompts/cti-run.md:577-582` step 3a | the rule in three sentences, kind `withdrawn` in the list |
| `prompts/computed-advisory.md:11` | the exception above |
| `prompts/check-run-fixes.md:53` | the row `change-line` |
| `.claude/agents/cti-verification.md:169` (i) | a line on an old entry must state one of the three cases. An `update` without a line on an old entry is F8 only for these three |
| `docs/pipeline.md:242`, `:464`, `:568-622`, `:1797` | the kind, the age, the gate list |
| `CLAUDE.md`, rule "ALWAYS change a published entry through its changelog" | "an `update`" becomes "an `update` (on an entry older than 30 days only when newly exploited, raised, or its fix is withdrawn)". The commander edits it |
| `site/build.py`, `site/assets/js/brief.js` | no change. Both read `reader_view.change_of` or its output |

`updated_at` keeps moving on every reader-facing update. The coverage index and the feeds need it (0042).

### B3. Replay, 60 days to 2026-12-27 09:00Z

**The count holds: 236 returned, 115 quiet.** I rebuilt each entry before and after its record from git and ran today's `change_moves` on the pair. 230 of the 236 could be rebuilt. The other six are on young entries.

**Entries older than 30 days: 51 returned, 19 would return.**

| Kind the site showed | Before | After | By the new rule |
|---|---|---|---|
| action | 35 | 9 | 8 exploited, 1 withdrawn (Cisco Secure Email Gateway) |
| priority | 9 | 7 | exploited, each also raised. The two that fall out were lowered (Berlin, DGFiP) |
| exploited | 2 | 2 | exploited |
| no kind | 3 | 1 | exploited (Danfoss, KEV of 2026-11-25) |
| fix | 2 | 0 | |
| **Total** | **51** | **19** | 18 exploited, 1 withdrawn |

**Entries at most 30 days old: 185 returned, the predicate is today's.** Today's tool, applied to those old records:

| Kind the site showed | Before | Line required | Composer decides | Refused | Not rebuilt |
|---|---|---|---|---|---|
| action | 146 | 47 | 66 | 29 | 4 |
| priority | 20 | 18 | 1 | 0 | 1 |
| no kind | 10 | 3 | 2 | 4 | 1 |
| fix | 7 | 1 | 4 | 2 | 0 |
| exploited | 1 | 1 | 0 | 0 | 0 |
| affected | 1 | 0 | 1 | 0 | 0 |
| **Total** | **185** | **70** | **74** | **35** | **6** |

So 70 to 150 young returns, and **89 to 169 in all, against 236**. The width is the composer's judgement, which no replay can measure. The cut on young entries comes from 0042, in force since 2026-12-25, and not from this change. This change alone takes away the 32 old ones.

**The two of 2026-12-26 still return.** The prototype gives for both `required ['exploited']`, and their written lines carry that kind:
- Forminator, CVE-2026-15748, `2026-08-19/cve-2026-15748-forminator-forms-unauth-file-upload-rce`, 128 days old.
- Elementor Pro, `2026-08-28/elementor-pro-unauth-file-upload-rce-validator-desync`, 119 days old.

**What the rule costs.** Six of the 32 held back need a line today (a new task or a first fix), so 0042 judged such moves worth a return:
- ScreenConnect, 2026-11-17: Huntress saw the flaw used against service providers, and every technician client needs the update. The entry already called it exploited. **This is the one I would have wanted to see.**
- Certighost, 2026-11-12: a ransomware group tried it. No success is stated.
- Veeam, 2026-12-02: exploitation said without a named source. It returned on 2026-12-17, when it was confirmed.
- First fixes: N-able N-central 2026-12-11, Quay 2026-12-20, Danfoss 2026-12-23.

One more needs no line today and still matters: Danfoss, 2026-11-14, entry 32 days old. Six new flaws without a login affected the firmware up to 5.3.2, with no fix and no known exploitation.

They stay on the entry, in the closed list and on `/changes/`. Q4 accepts this.

### B4. Records already written

**The rule holds only for records written from its prompt version on. The site does not apply it to older ones.** No file changes.

- Of the 236, 229 carry no change line. The site reads their kind from the text, and that text cannot prove the case: 9 of the 19 that should return show as "action" and one shows no kind. A render rule on the shown kind would hide those ten newly exploited or reissued cases.
- The effect of waiting is small and short. The feed offers at most 7 days and one more day at a time. In the last 7 days 7 old entries returned, and 2 of them would under the new rule. In 14 days it is 15 and 6.
- All 7 records that carry a line fit the new rule. Two are on old entries, both newly exploited.

The reader sees past returns unchanged, on the feed for up to a week and on `/changes/` for 35 days. From the new version on, an old entry comes back only with "Now exploited", "Priority changed" or "Fix withdrawn".

### B5. Record

Title: **"An update returns an entry older than 30 days only when it is newly exploited, raised or its fix is withdrawn"**. It amends [0042] (the four moves and the moved target get an age). [0060] stays as it is, and its measure of age is reused. It touches [0049] through the exception for a rule-made advisory. Reopen when: an audit finds a quiet update on an old entry that a team needed at once (the ScreenConnect case is the pattern), or `withdrawn` stands on a record whose source names only a new version.

### B6. Tests

- `tools/test_entry_record.py`, one table over `(discovered_at, swap, kind, result)`: exactly 30 days and one second more, as the test at `:1079` does for corrections. Old entry: newly exploited needs a line, KEV on an exploited CVE does not, raised needs one, lowered is refused, a first fix and a new action are refused, `withdrawn` is accepted when `fixed` moved and refused when no fix was named before.
- The same file: an `internal` record with a first fix on an old entry still FAILs. `rule_advisory` with a new id accepts `action` on an old entry.
- `tools/test_check_run.py`: a record of the version before the rule is not judged by age.
- `site/test_build.py:819` already asserts a word for every kind, so it fails until both label maps have `withdrawn`. Add: a derived old record keeps its state.
- Fixtures from the replay: Forminator, Elementor Pro, Cisco Secure Email Gateway, Xerox.

---

## Limits

- The Q7 judgement on each outage uses the facts in the findings files. No page was read again.
- "Composer decides" is a range and no estimate.
- The `exploited` and `priority` cases come from the tool's own diff. The one `withdrawn` case comes from a word search over the summaries of the updates, read by hand, so another could be hidden behind other words.
- The replay reads each old record with today's tool. The fire that wrote it worked under other rules.
