# T: the threat model

## Design

One artifact with five parts: Organization (from `config/org-profile.yaml` only), Requirements, Events, Scenarios, Landscape (ranked from the entry store). Records are one file each under `threat-model/`. The public example ships none.

Decisions, in decision-record form (A numbers them from 0034, they supersede 0031 where it speaks of the threat map):

1. **State is computed from dates when a record is read.** A stored state goes stale when a fire is missed. `sweep` writes the change into the file for the reader of the file, and nothing depends on it.
2. **An operator record is byte-preserved.** Tools only append to `evidence`, `answers` and `changes`. Each write proves this, and `check --since-ref HEAD` proves it for the gate. Consequence: the tool does not set `expired` or `past` in an operator file, it appends a change line.
3. **Agents add events and scenarios, never requirements.** An agent scenario needs one matching entry. An agent event needs a page and a verbatim quote, which `add` compares with the fire's cached body. Without a cached body it prints a note and does not compare.
4. **A match needs two facts or one name.** A scenario matches on a named actor, or on a vector or technique together with a product class, or on a theme tag of a home incident. The tool proposes, the agent decides whether the entry shows the scenario.
5. **Questions are due by elapsed time.** `probe.json` keeps what was asked. Two fires a day ask once. After a gap the task looks back to the last time it was asked.
6. **Generalizing rows lead.** Way in at product class, techniques in our sector and incident themes come first. Actor names carry the note "weak evidence". `T1190` alone and `data-breach` never count, because they match nearly everything.
7. **The model admits and excludes nothing.** PD-11 is unchanged, and the digest says so in its second line.
8. **An answer says only what its entries say.** Every CVE id and number in the summary must stand in a named entry. "Nothing found" names what was searched and is written at most once a week.

Rejected: stored misses, a cap on scenarios, a hit rate in the snapshots (it can be recomputed), matches on a product class alone, `sweep` inside `plan_sweep.py` (a replay would write tracked files).

## What shipped

| File | Content |
|---|---|
| `tools/threat_model.py` (was `threat_map.py`) | `digest`, `tasks`, `match`, `check`, `build`, `names`, `hit-rate`, `sweep`, `add`, `revise`, `evidence`, `answer`, `status`. Audit only: `review`, `confirm`, `pin`, `unpin`, `snapshot` |
| `tools/threat_records.py` (new) | Record library: parse, validate, append, state, routing, tasks |
| `site/threat_landscape.py` (was `threat_map_model.py`) | Ranking. New rows `exposure`, `sector_technique`, `incident`. A `confidence` per row. Region and sector now weight a vote |
| `threat-model/README.md`, three empty directories | Operator contract, one example per record type, validated by a test |
| `tools/plan_sweep.py` | Digest at `work/<run-id>/threat-model.md`, `## Threat model tasks` at the top of each slice, `threat_tasks` in `probe.json`, event terms in the press watch |
| `site/product_classes.yaml` | Header comments only |
| `tools/threat_map.py`, `site/threat_map_model.py` | Temporary shims. Delete each with its last caller |

State moves to `state/threat_model.json`. Neither the old nor the new file exists yet, so nothing migrates. The first audit snapshot creates it.

### Tests

- `test_threat_model.py` 32 of 32. One test runs every agent command against an operator record and compares the bytes.
- `test_plan_sweep.py` 54 of 54, `test_prompt_commands.py` 6 of 6, `test_check_run.py` 59 of 59, `site/test_build.py` exit 0. The last three ran with the shims in place.
- `plan_sweep.py` ran end to end in a scratch copy with `--no-probe`. The press watch ran live there with the fixture's event terms.
- Not run: `check_run.py --all`, `site/build.py`, a plan with the full feed probe.

### Hit rate

Share of entries that a row carried on the day their week began. "Targets" are critical and high entries and home incidents. "Others" are all other entries: a list that only grows longer raises both.

| Lists | 4 weeks: targets | others | 16 weeks: targets | others |
|---|---|---|---|---|
| Before (vector, class, actor) | 34 of 59 (58 %) | 47 of 66 (71 %) | 123 of 171 (72 %) | 212 of 299 (71 %) |
| After | 42 of 59 (71 %) | 38 of 66 (58 %) | 128 of 171 (75 %) | 169 of 299 (57 %) |
| After, without incident rows | 33 of 59 (56 %) | 38 of 66 (58 %) | 118 of 171 (69 %) | 169 of 299 (57 %) |

Read it with care:
- **The gain in targets comes from the incident rows.** They match home incidents by construction, and every home incident is a target. Without them the new lists reach one target fewer over four weeks and five fewer over sixteen.
- The other gain is fewer false matches: 9 fewer of 66, and 43 fewer of 299.
- I chose the rows while looking at these same weeks. The next four weeks are the first independent test.
- Region and sector weights change the order, not the hit rate (within one target).
- Actor names carried 2 of 59.
- Confidence holds up for exposures: rows rated high were hit again in 91 % of cases, medium 78 %, low 73 %. For actors it was 55, 32 and 16 %.

### Digest and tasks with the fixture

Fixture: two PIRs, two RFIs, three events, three scenarios (`scratch/T2/fixture-records/`).
- Digest: 3,688 characters, about 900 to 1,000 tokens (estimated from characters, not counted by a tokenizer). Without records about 1,470 characters.
- Tasks: 2,775 characters over all four domains. A slice's task section including its instructions is about 1,900 to 2,500 characters.
- `tasks` printed 10 questions: S1 RFI-2026-001, PIR-001, RFI-2026-002. S2 the three events. S3 two elements of PIR-001. S4 two elements of PIR-002. Below them it listed the entries that already name an RFI's search terms: SEPPmail 4, telephony 5.
- Term hits are leads, not answers. For the telephony RFI they include a .NET entry and a Brotli entry that only mention a product.
- The live press watch with "WEF" and "Davos" returned no event line. A 30 day search showed mostly sports and economy for "Davos". The title filter drops these. The README now tells operators to choose narrow terms.

### What an agent would have added, 12-18 to 12-25

I chose these from the findings by hand and passed each through `add` in the scratch copy. All five were accepted. The page quotes were not compared, because those fires' cached bodies are not in this container.

| Fire | Record | Basis | Cases `match` proposed over the same eight fires, earlier ones included |
|---|---|---|---|
| 12-18 | SCN-ai-agent-takes-records | T I&M supplier entry | Bedag, Vaudoise |
| 12-19 | EVT-2027-chrome-p256 (2027-03-15) | Google's post: Chrome drops P-256 authority keys | none, lead window starts in January |
| 12-20 | SCN-supplier-exposes-public-customers | Abacus entry | BTEE, Oberentfelden, RailAway |
| 12-23 | EVT-2026-holiday-break (12-22 to 01-04) | Basel-Stadt release | none tested, the event was due as an S2 question |
| 12-23 | SCN-access-gateway-login-bypass | Evidian entry | PingAM, Keycloak, IBM Verify fit. ARTEX, Oracle CPU, Samba and Java4Shell do not clearly fit |

- The last row shows why `match` only proposes: by title, four of seven proposals need a no.
- Not worth a record: the ENISA consultation deadline, the BACS food sector roundtable, vendor release dates (they belong to entries).
- No finding of these fires named the WEF meeting in January. An agent would have missed it. An operator has to add such known dates.

## Requests per owner

**S (site)**
1. Page `/threat-model/` with the five parts, a redirect from `/threat-map/`, and `data/threat-model.json`.
2. Read records with `threat_records.load`, `state`, `live`, `answering` and `lead_start`. Show every record and the whole attack surface (ruling 13, see the last section).
3. Show event and scenario `actions` on this page while the record is live, never in the brief's Action Items.
4. Import `threat_landscape` and `threat_model`, then delete `site/threat_map_model.py`. `period()` no longer returns `misses`.
5. Show the new row kinds and `confidence`. The method text must say that home region (2.0) and sector (1.5) weight a vote. Show the hit rate from `threat_model.hit_rate` with its "others" share.
6. `content_model.validate_entry`: allow the optional entry field `requirements` (list of record ids). Show it on the entry page.
7. Navigation, `llms.txt`, `site/README.md`, tests.

**K (core tools)**
1. `check_run.py`: point `check_threat_map_state` at `state/threat_model.json` and `threat_model.dump_state`. Add a check that calls `threat_model.record_problems(since_ref="HEAD")` in run scope and without the argument in `--all`.
2. An id in an entry's `requirements` must exist: FAIL for the run's own entries.
3. `publish_run.py`: replace the state path in `FIXED_PATHS` and stage `threat-model/`. Without this a fire's records never reach `main`.
4. `drop-reasons`: match "threat model" as well as "threat map".
5. `entry_record.py` and `findings_close.py`: accept `requirements`.
6. Delete `tools/threat_map.py` once the prompts and docs no longer name it.

**P (prompts and docs)**
1. Phase 0: "Run `python3 tools/threat_model.py sweep --run-id <run-id>` and read `work/<run-id>/threat-model.md`. It directs collection and explains relevance. It admits and excludes nothing."
2. Research definition: "Answer the `Threat model tasks` of your slice first. An item that answers one carries `requirements: [<id>]`. A thin finding is a lead, title and URL in the notes. If nothing turned up, say what you searched."
3. Phase 4: "Run `python3 tools/threat_model.py match --run <run-id>` after composing. Record a case with `evidence <id> <entry-id>... --run-id <run-id>` only when the entry shows it. Close a question with `answer <rfi-id> --outcome answered|partial|nothing-found --run-id <run-id>`."
4. Same place: "Add a dated event or a way of attack the model lacks with `add --file F --run-id <run-id>`. Never edit a record by hand."
5. Audit item 17: "Run `review`. Confirm, revise or retire each agent record that is due, check that its cases show it, then `snapshot --run-id <run-id>`. Judge the lists by targets against others. If exposure rows do no better on targets than on others for three audits, change the rows."
6. `check-run-fixes.md` row, the threat map clause in `research-missions.md`, `docs/pipeline.md` § Threat model (record fields, `requirements` on entries), architecture, operating, routines, `README.md`.

**F (fork)**
1. `threat-model/requirements`, `events` and `scenarios` and `state/threat_model.json` belong to the instance. `threat-model/README.md` and the tools are platform.
2. `config/org-profile.yaml` line 123 and `docs/customization.md` line 191 still say "threat map".

**Integration**
- `CLAUDE.md`: one command row for `tools/threat_model.py`. Memory: the directive note keeps its rule (configuration only, never scan) and gains the new name.
- A: decision records from the list above.

## Open points

1. **Local press for other countries.** `PRESS_SWEEP` in `plan_sweep.py` knows only Switzerland. A fork in another home region gets event terms in the US edition only. Recommendation: move the table into the organization's configuration.
2. **Known dates.** Agents add only what they read. Recommendation: the operator adds the WEF meeting and the 2027 voting dates in a private fork.
3. **Audit rights.** The tool tells an audit from a fire by the run id. That prevents mistakes, not misuse.
4. **Two products have no class**: quantum-catdv-server and nu-html-checker. I left them, both appeared once.
5. `scratch/T2/before_after.py` recomputes the "before" row. It needs `old/` beside it.

## Follow-up 1: press editions from the profile

- `plan_sweep.press_edition()` replaces the Swiss table. Country and languages come from `config/org-profile.yaml`. The queries cover ten languages (de, fr, it, en, es, nl, pt, sv, no, pl), and 15 countries have default languages.
- **The profile carries no country and no languages today**, only `home_region`. `switzerland`, `us` and `uk` map to a country. Regions such as `dach` or `nordics` do not. So I read an optional block, which the validator already lets through:

```yaml
organization:
  press:
    country: ""      # ISO code, such as "NL". Empty: taken from home_region
    languages: []    # such as ["nl"]. Empty: the country's own
```

- An unknown country, a region of several countries or an unknown language falls back to the English US edition. The slice and the console then say which setting is missing.
- Unchanged for the shipped profile: old and new code gave identical queries and identical text for the press sweep and the threat watch, over 24, 96 and 168 hours on the same live answers. This was measured before the cadence patch, which changes the sweep on purpose.
- Tried live with made-up profiles: Sweden 16 headlines (12 from the home press), the Netherlands 45 (28), `dach` the fallback with its note.
- Denmark is left out: a search in Google's Danish edition returned Norwegian pages only.
- Still Swiss only: the neighbour public-sector sweep (`NEIGHBOUR_SWEEP`). Another country gets none, and its slice no longer mentions one.

**Requests.** K: check `organization.press` in `compose_prompts.py` (two capital letters or empty, a list of two-letter codes), because today a typing error only shows as the fallback note. F: add the empty block to `config/org-profile.yaml` and describe it in `docs/customization.md`. This closes open point 1 for the press and the event terms.

## Follow-up 2: the cadence patch

- `scratch/C2/plan_sweep.patch` is applied whole. After the press change four hunks failed instead of one. I placed them by hand.
- The threat model uses the shared clock: `cadence.run_time`, `earlier_fires`, `due` and `stretch_days` replace my own copies. My four hours of grace are now `REREAD_HOURS`.
- Two results of that: an audit no longer counts as having asked a question or searched a name, and a pause no longer shortens a memory. A rotating name reaches back seven days plus the pause.
- Headlines and event terms do not rest. Every fire searches them, as the cadence design says for the press.
- **One defect in the patch, fixed:** `build` called `news_remember` without the root, so its test appended to `work/2026-12-02T0355Z-intel/news-seen.tsv` in the repository. The call now names the root and the test checks it. I deleted that file. It was untracked and held only the test's line.
- A full plan with live feeds ran in a scratch copy, without `--window-hours`: window 24 h, no press error, 45 headlines shown, 74 cut, none of those from the home press.
- Tests: plan_sweep 61, threat_model 33, cadence 6, prompt_commands 7, check_run 62 (other sets added tests), all pass. `site/test_build.py` exits 0.

## Follow-up 3: an entry that is folded away

- Confirmed: a scenario whose case was folded failed `check` with "no such entry", for good.
- `threat_records.folded(entries)` maps a removed id to its survivor. `resolved(record, folded)` gives a reader the record with ids that stand. The file keeps what was written. Validation, `match`, `evidence`, `answer`, `add`, `review`, the digest and `answering()` use it, and new writes name the survivor.
- **Second permanent failure, same cause, also fixed:** an answer's facts are compared with its entries, and an answer cannot be rewritten. If an entry was folded or changed after the answer, a fact it no longer states is now a warning. A new answer still fails on it.
- The hit rate needed no change. It reads what a scenario looks for and never its cases. A test pins that.
- **Request to S:** `public_threat_records()` in `site/build.py` drops a folded case without a word. Replace `row["evidence"] = [i for i in r["evidence"] if i in known]` with `row["evidence"] = [i for i in threat_records.standing(r["evidence"], gone) if i in known]`, and set `gone = threat_records.folded(entries)` once above the loop. Requirement answers go through `answering()` and need nothing.
- **Request to the owner of `tools/fold_entries.py`:** when a survivor is itself folded later, carry its `merged_from` ids to the new survivor. Today they are lost, so the first id resolves nowhere and its old link breaks too. Carry its `requirements` as well, or the entry stops answering its question.

## Ruling 13: nothing is withheld, and the fire gets the whole organization part

**Removed.** The `publish` field is gone from the record schema, the README and the tools, and so is `threat_landscape.published_surface`. A legacy `publish` key is dropped while reading. It is no error, no warning and changes no output. `threat-model/README.md` now says that everything is shown and where to host it.

**Added.**

- **Digest:** a block "What the organization runs" with every product (vendor, class, exposure, criticality, note), class, supplier and service. Nothing is cut except notes over 80 characters.
- **Tasks:** `ORG-products` for S1 (advisories, exploited listings, end of support), `ORG-suppliers` for S4 (breaches and claims at suppliers and at the makers of products), `ORG-services` for S4 (attacks on comparable services). The first two are due every day, services every seven days, through `cadence.due`. `probe.json` remembers them in `threat_tasks`. The section tells the agent to use `watchlist_sweep` and the `watchlist` mark, never `requirements`. A class without a product gets no task, as the profile text says.
- **Supplier press watch:** `plan_sweep.py` searches supplier names beside incident words, in the US edition and the home country's. Its headlines stand in `slice.S4.md`, because S4 owns suppliers. It searches ten names a fire: up to five highly critical ones and then the longest unsearched. The legal form (AG, GmbH) is left out of the search. A failed search is named in the slice, and the next fire reaches back over it. `probe.json` keeps it as `supplier_watch`.

**Measured** with a made-up profile (8 products, 2 classes, 5 suppliers, 3 services, `scratch/T2/fixture-profile/`), in a scratch copy:

- Digest 2,655 characters (about 700 tokens) with the surface alone, 4,877 (about 1,300 tokens) with the ten fixture records as well.
- A full plan with live feeds ran: tasks at the top of S1 and S4, five supplier names searched without an error. No headline came back, as the companies do not exist, so only the tests show a supplier headline reaching the slice.
- Shipped empty profile: digest, tasks, names, printed plan and every slice are byte for byte the same as before, compared without feed reads. The digest and tasks also match with the fixture records.
- Tests: threat_model 37, plan_sweep 62, cadence 6, prompt_commands 7, check_run 62, scope_rules 9, findings_digest 5, fold_entries 5, all pass. `site/test_build.py` exits 0. Not run: `check_run.py --all` and `site/build.py`.

**Requests.**

- **P or F, `docs/private-deployment.md`:** say that the supplier watch sends supplier names to Google News from the first fire on, and that agents put product and supplier names into searches. A private host does not change that. There is no switch for it. A supplier that must not be named there stays out of `suppliers`. **The operator should know this before filling the block.** The threat model README says it in one line.
- **P:** `cti-run.md` line 318 lists what closes S4. Add the supplier press watch.
- **S:** `shown_threat_records` still subtracts `"publish"` from the fields. It does nothing now and can go.
- **K:** nothing. The surface shape of `compose_prompts.py` is used as it is.

## Review round 1

**B1, the verifier reads what a fire writes into the model.**

- `tools/claim_ledger.py`: `threat_claims()` adds one row per statement. The shape is that of an entry claim, `entry` is the record's path without `.md` (`threat-model/requirements/RFI-2026-001`), and `urls` holds the pages of `sources[]` or the linked entries as `entries/<id>.md`. The scope reads such an entry from the repository.
- Claimed: on an agent's record every statement that is new or changed since the fire's base, and on any record the fire's standing answer and the reasons in its change lines. Not claimed: an operator's own text, a replaced answer, the lines a tool writes by itself, `searched` and leads.
- A fix to an entry sends each answer or scenario line that rests on it back to a reader.
- `verify_close.py` and `--coverage` need no special case. A test runs the whole pass, with a finding on a record. `locate` knew only entries, runs, docs and retros, so it learned `threat-model/`.
- No touched record, no change: ledger, scope and brief of the six latest fires are identical to those of the old tool.
- **Wrong answers:** `answer <id> … --why "<what was wrong>"` replaces the standing answer. The new one carries `supersedes`, both stay in the file. `nothing-found --why` withdraws an answer and reopens the request. Without `--why` an answered request still refuses. `review` lists each answer given since the last audit with its entries.
- An agent's own record is corrected with `revise --file F --why "<page or entry id>"`, as before.

**M1.** Reproduced with two branches that both ran `sweep` (`scratch/T2/r1/repro.sh`, `OLD=1` for the old tool). `merge_state.py` now merges a record key by key with its comments. Lists are united, and one note of an ended event stays. Two edits of one operator field stay unresolved and name both values, unless one side holds a fire's rows, then the other side stands. On an agent's record the later change stands and the other is printed. A record its owner deleted stays deleted. `state/threat_model.json` merges by run and by pin.

**M2.** A list item or text field of the wrong type is an error that names the field and says to put it in quotes. One such record no longer stops `check`, the digest or the press watch.

**M3.** `threat_records.indicator()` replaces both patterns, pins included. Both review cases pass. Fifteen address sentences of my own stay refused. Of 231 sentences with four-part numbers in entries since October it accepts 200. The other 31 are real versions, refused where nothing beside them says so, a word of network traffic like "proxy" stands near, or the number is 127.0.0.1. The error says how to write a version.

**Minors.** A folded actor key resolves to the key that stands. A failed neighbour query counts as a press error, so the next fire reaches back over it. An operator's comment that is changed, removed or added by a tool is an error, and `append` keeps the file's text. The organization tasks now say to read public reporting only and never to contact a system of the organization or a supplier.

**Requests.**

- **P, `.claude/agents/cti-verification.md`, after the list of scope row fields:**
  > **Threat model rows.** A row whose `entry` starts with `threat-model/` is text this fire wrote into a record of the threat model, and it is published like an entry. Check it against its `urls`. For a page, as always. For `entries/<id>.md`, read that file in the repository: the statement may say only what the entry says, with the same hedge, bound and date. F1, F3 to F5, F13 and F14 apply as for an entry. `hypotheses[i]` is a forecast: it must follow from the evidence and be worded as one. `actions[i]` takes F18. `matches` lists what the record looks for: each value must fit the evidence. Text without a row is the operator's or an earlier fire's. Never report it. A finding names the record path as `entry`.
- **P, `cti-run.md` Phase 5.7, after "every registry record the fire added or changed":**
  > , and every statement the fire wrote into the threat model (an answer, a new or revised event or scenario)
- **P, `cti-run.md` Phase 5.7, remediation:**
  > A finding on a threat model record is fixed with the tool, never by hand: `python3 tools/threat_model.py answer <rfi-id> … --why "<what was wrong>"` for an answer (`--outcome nothing-found` withdraws it), `revise <id> --file F --why "<page or entry id>"` for an agent's record. A fire that wrote a record and no entry still runs the loop.
- **P, `cti-run.md` § Feeding the threat model:** add "Run these before the gate, so the verifier reads them." In `quality-audit.md`, the step that runs `threat_model.py review`: "Read each answer it lists against its entries and correct a wrong one with `--why`."
- **S, `site/build.py` `answers(r)`:** show the text of `threat_records.current_answer(r)` and of `nothing-found` answers only. An earlier replaced answer becomes one line, "Corrected on <date of the answer that supersedes it>", without its wrong text.
- **K, open from the review and not mine:** M4 (the gate does not see an operator's record or a requirement that a fire writes by hand). `record_problems(since_ref)` in my tool finds a changed one, and `check_run.py` decides when it runs. `check-run-fixes.md` can say that a version needs its product or the word "version" before it.
- **CLAUDE.md, `merge_state.py` row:** add the threat model records and `state/threat_model.json`.

**Tests:** threat_model 41, claim_ledger 52, plan_sweep 63, cadence 6, fold_entries 5, findings_digest 5, prompt_commands 7, check_run 66, verify_close 7, run_record 27, publish_run 21, `merge_state.py --selftest` and `site/test_build.py`, all pass. Not run: `check_run.py --all` and `site/build.py`.

## Review round 2

**Major, two addresses cleared each other.** `threat_records.indicator()` is rewritten and now refuses in doubt. A number is a version only by the words directly beside it: a version word, "or later", a product's name (also its last words, like `NGINX Plus`), or a list that starts from such a version and stays near its first number. A neighbour that is no version proves nothing. The reviewer's pattern alone was not enough: "SEPPmail 15.1.3, 91.92.93.94" and "went to 91.92.93.94 and later to" still passed. The three gaps they left open (after "since", after "the affected portal answered", IPv6) are closed, and so is an address as the host of a URL. The end of one field no longer explains the start of the next. A test pins 30 more address sentences, and 38 sentence patterns with one to three addresses gave no miss.

**Cost.** Of 231 entry sentences with four-part numbers since October, 51 are refused. It was 31 before this round, so 20 more. Six of the 51 name 127.0.0.1. My count is by sentence and larger than the reviewer's 194, so the two do not compare. Only threat model records and pin reasons are checked this way, entries keep the gate's own scan. The way out is in the error text and the README: write the product or "version" before the number.

**Minor, an operator's edit in a merge.** A record the operator took over on one side is theirs whole, and each dropped change of the fire is printed. On an agent's record an edit by hand wins over a fire's. `revise` now writes "Revised <fields>: <why>", so the merge knows which changes are a fire's. Two edits by hand stay unresolved with both values. A record deleted on one side and edited by hand on the other stays unresolved. Lost comments always do. One case is left: a branch where a person edits the same field that a fire revised on that same branch cannot be told from the fire's text. The later change then wins and the other is printed.

**Minor, `searched` and leads.** The page shows both, so both get a row. `answers[i].searched` has the kind `search-log`, and `answers[i].leads[j]` is checked against its page. The `matches` row now also lists tags, services, suppliers and watch terms. An answer that found nothing is claimed as well.

**Minor, a sweep alone.** A brief names a record only when its scope holds a claim of it. With no claim the scope and the brief are the same as without the sweep.

**Check 18** is the verifier's style check: no addresses, hashes, attacker domains or attacker-chosen names, no vanity metrics, English, no em dash, no workflow language. My paragraph named only the truth codes, so nothing sent the verifier to look for an indicator in a record. The tool cannot see an attacker's domain, only the verifier can.

**Requests.**

- **P, `cti-verification.md`, threat model paragraph, after "and `actions[i]` takes F18.":**
  > Check 18 applies to every row, above all its ban on indicators: an address, a hash, an attacker's domain or an attacker-chosen name in a record is a finding.
- **P, same paragraph, after the sentence on `matches`:**
  > `answers[i].searched` (`kind: search-log`) says only where and for what the fire searched: a statement about the world in it is F3. `answers[i].leads[j]` is the title of the linked page and claims no more than that page does.
- **P, `cti-run.md` decision rules (the reviewer's minor 3):** "findings on entries" becomes "findings on entries and threat model records".

**Tests:** threat_model 42, claim_ledger 52, plan_sweep 63, prompt_commands 7, check_run 66, verify_close 7, merge_state 2 and its selftest, fold_entries 5, run_record 27, publish_run 21, `site/test_build.py`. Ledger and scope of the four latest fires are the same as before the threat model rows. Not run: `check_run.py --all`, `site/build.py`.
