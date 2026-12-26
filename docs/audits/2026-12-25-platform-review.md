# Platform review: 2026-12-25

**Base:** `d6589159` (v4.156) · **Shipped:** v4.157 · **Window:** fires since 2026-11-27 · **Evidence:** `work/platform-review-2026-12-25/` (`ledger.md`, `lanes/L1.md` to `L10.md`, `impl/`)

## 1. Summary

- **Top finding:** fires drop what a later fire publishes. 9 of 39 critical or high entries were dropped first, at a median delay of 76 h against 28.6 h.
- **One miss is still open:** MongoDB Ops Manager CVE-2026-155101. It waits in the backlog for the next fire.
- **Quality:** facts a responder needs never reach the composer, fields that restate the entry fail verification most, and the Triage line fell to 12% in December.
- **Cost:** an intel fire averaged 38.0 USD (12-21 to 12-25) and the last audit 202 USD. A further 30% cut is not available from machinery alone.
- **Shipped as v4.157:** a drop-reason rule, research fields, a site that leads with priority, a threat map, scope rules (empty), source fixes. No fire has run on it.
- **You must:** apply the workflow patch (action 1), then decide the `CLAUDE.md` trim, the settings line, the audit scope, scoping values and cadence.
- **Check soon:** the reader pool has been out of credit since 12-24.

Cold review of the working tree: round 1 found no blocker, 4 major and 8 minor defects, all fixed or answered by their owners.
Round 2 confirmed the four major defects fixed and the CHANGELOG entry sound, and found three new minor defects (a precondition matcher that was too lenient, a typo, and a stalled first pass counted as a clean trial fire). Their owners fixed all three. The gate replay of the drop-reason warning stayed at 9 of 232 drop lines, 5 of them known wrong drops. The largest correction from the review: the first wording of the drop-reason rule let an item pass the inclusion gate automatically. The shipped wording only makes the composer judge the flaw against the existing PD-11 (b) test and name the part that fails.

## 2. Findings

### 2.1 Discovery and triage

**Triage loses more than discovery does.** A four-domain replay of the 12-25 window plus a latency study of 39 critical or high entries since 11-27.

- **Wrong-drop pattern.** Mirth Connect, Ivanti ITSM, ServiceNow, Keycloak, Samba, FortiWeb, Cacti, Trellix and NetScaler were dropped, then published. The drop lines lean on missing exploitation, KEV listing or proof of concept. Some also name a real precondition or an unreadable advisory. Five of these entries now record exploitation.
- **Open miss.** The 12-24 fire dropped MongoDB Ops Manager as "patch cycle". Its own S1 note said pre-auth Global Owner takeover with default self-registration. The 12-25 fire had the article in its S4 slice and wrote no drop line.
- **ZeroTier was a timing gap, not a triage error.** The vendor notice is timed 01:00Z. The fire probed at 03:55Z. The first registered carriers published at 07:30Z and 10:20Z. A feed of Hacker News titles would likely have caught it (not proven), and is now a discovery-only candidate source.
- **SEPPmail follow-up.** Only 15.1.2.2 closes the flaw. The revision watch did not read the three vendor pages the critical entry cites. It now does.
- **Never seen:** an authentik forward-auth bypass of 11-25. It is now too old, so no action.

**Latency.** Median from first public report to `discovered_at` is 28.8 h (critical alone the same).

- 20 of 39 came out in the first daily slot after their source date. The schedule explains their whole delay.
- 53% of all delay hours fall after that first slot.
- No fire ran on 12-08 or 12-09 (72 h gap). No cause is recorded.

**Sources.** 376 of 389 probed sources were relevant and 9 unsolved. 12 source edits are applied. `ws.parlament.ch` answers HTTP 403, and it is the only carrier of Federal Council answers. The recipe now falls back to `api.openparldata.ch`, which carries events one to two days late.

**Headline watch.** S3 searched 8 of the same 10 names in six fires, and 48 of 65 printed headlines named one actor (ARTEX).

**Suppliers.** 9 of 23 Swiss public-sector incidents since 09-26 came through or happened at a supplier (hand count). Four fires dropped the Abacus Research incident.

### 2.2 Composition and verification

**The verifier loop earns its cost.** It is 389 of 841 USD of fire cost since 12-04 (46%). Post-fix passes are 67% of the split verifier cost. The review keeps the loop and double-CLEAN whole. The confirmation pass ran five times since 12-04, all five found real truth defects (8 in total), at 0.82 USD a fire on average.

**First-pass truth defects, 12-14 to 12-25 (215):** scope 66, modality 50, attribution 23, date 19, others 57.

- **Responder facts never reach the composer.** Of 74 "missing responder fact" findings since 12-10, 56 quote a passage that no findings file held. The research `claims:` schema did not list detection, exposure, post-patch check or interim steps.
- **Restating fields break truth.** First-pass defect rates: summary 17.9%, title 14.9%, headline 14.3%, Detection line 21.1%, against 9.6% for the body. The composer often held the source's hedged words and compressed them away.
- **Unneeded notes.** 42 of 47 multi-source entries in December carried a `sourcing_note`. 12 of 30 truth findings on notes sat on them.
- **The hedge list was weak** outside the fires it was tuned on: 40 flags, 1 hit.
- **Fixes create defects and the log hid why.** 80 of 84 remediation notes on 12-24 were one identical sentence.
- **The Triage line collapsed.** 35 to 41% of entries carried one from August to November, 12% in December, 0 of 12 criticals. 15 of 16 critical or high entries whose Detection line says "unexpected" or "unusual" had none. The likely cause (inferred) is the verifier line that called an absent Triage line never a defect.
- **The later-pass sweeps now find little.** On the new `sonnet`, pass 3 and later found 1 truth defect in 631 unchanged claims. Three fires are too few to cut on.

### 2.3 Cost

All USD figures are estimates from `usage.json`. The prices were solved on 2026-12-03 and never re-checked against the newer `sonnet` or `opus` bills.

| Period | Intel fires | Mean USD | Main / research / verifier | Audit USD |
|---|---|---|---|---|
| 12-10 to 12-13 | 4 | 57.0 | 22 / 22 / 55% | 153 |
| 12-14 to 12-20 | 7 | 46.6 | 26 / 27 / 47% | 202 |
| 12-21 to 12-25 | 5 | 38.0 | 26 / 33 / 41% | none yet |

- **Cost follows claims.** USD = 10.5 + 0.169 x first-pass claims (r² 0.93, seven fires from 12-18). Restating surfaces are 23% of first-pass claims and 30% of findings.
- **Week of 12-14 to 12-20:** about 529 USD, 38% of it the audit.
- **Audit:** truth-pass claims grew from 1,433 to 1,832 to 3,636. The main agent made 1,156 calls, 98% with a single tool.
- **Compaction fails open** on a model id that `.claude/settings.json` does not name. On 12-23 the main agent peaked at 755K.

**Can a further 30% be cut? Not by machinery.**

- All measured levers on the 529 USD week sum to 103 to 111 USD (about 20%), and 49 of that had already shipped before this review (the v4.152 sweep rule).
- v4.157 ships one more lever: derived record summaries and fewer notes, 19 to 24 USD a week (estimate).
- Still open: audit truth passes skip settled claims (11 to 13), halve the verifier definition (11 to 12), fewer audit calls (11), `CLAUDE.md` table (2).
- The last 10% needs about 20% fewer claims: fewer or shorter notable and routine items. That is a relevance decision, not a tool change.
- v4.157 also adds cost: the restating sheet (13 to 20K tokens a fire), more S1 items (not measured), about 235 tokens of map digest.

### 2.4 Prompts and rules

- One correction-wording rule stood in five places with different wording.
- Memory still held a sweep that v4.113 had removed. `verification.md` duplicated the checklist and Phase 5.7. About 244 bare version tags stood in five prompt files.
- The audit spawn budget contradicts itself: `quality-audit.md` says ten research spawns in one place and 20 spawns in another. The 12-20 audit logged 33. The 20 was your directive (action 4).
- Size cuts save little money (about 3.4% of cache reads a fire). The gain is clarity.
- Deferred retro suggestions were never reopened: 18 of 25 predated the last audit window, and at least 6 had already shipped.
- Now: `cti-run.md` 175,488 to 165,983 bytes, `verification.md` 15,436 to 6,777, `MEMORY.md` 10,702 to 5,806. `quality-audit.md` grew from 73,662 to 77,242 because it took over the truth-pass text.

### 2.5 Reader value and site

- Every critical entry in the sample of 35 names the step, the version boundary and a compromise check.
- On 12-25 the two criticals stood in rows 13 and 14 of 14. Task lists sorted home region before priority.
- `briefbook.json` held the labelled lines only inside `html`, so an agent had to parse it.
- The same fixed version appeared on a median of 4 reader surfaces. `immediate_action` ran to a median of 87 words.
- 11 of 16 routine incidents exceeded the two-sentence floor. A few marginal entries shipped.

### 2.6 Publish chain

- A failed merge run cancels the live deploy: 13 failures, 11 deploys cancelled, the 12-25 fire off the site for 19.9 min.
- All 13 failures are "couldn't find remote ref" with the commit already in `main`. Nothing was lost.
- The branch delete can drop a push that lands between fetch and delete (mechanism confirmed, not seen).
- Of 38 run records: 35 `ok`, 3 `main-only`, 0 `pending`.

### 2.7 Store health

- Before the changes: `check_run.py --all` 36 pass, 0 warn, 0 fail, 30 acknowledged, and a warning-free build. After them the gate reads the same.
- 209 non-legacy entries exceed their word bound. Past content was not reworked.
- Audits filed 57 of 58 corrections since 11-27. About 25 are source misreads. 309 non-legacy entries from July to September carry no audit record, 96 high and 4 critical among them.
- One live defect: the Java4Shell entry lists Ubuntu 18.04 and 20.04 fixes without the Ubuntu Pro condition. A backlog row is open. This review wrote no changelog record.

## 3. What shipped in v4.157

"Replay" means measured on past fires or today's store. "Untested" means no fire has shown the effect. **No fire has run on v4.157, so every effect on fires is unproven.**

| Fix | Files | Measured effect | Status |
|---|---|---|---|
| Drop of a control-giving unauthenticated flaw names the precondition (composer and research) | `cti-run.md`, `cti-research.md`, `research-missions.md`, `cti-verification.md` | None yet. S1 will return more items | Untested |
| `drop-reasons` gate warning | `tools/check_run.py`, `check-run-fixes.md` | 9 of 232 drop lines flagged, 5 known wrong drops | Replay, patterns fitted to these lines |
| Prior drops matched by title words at claim time | `tools/claim.py` | 64 of 391 claims print one (was 32), some loose | Replay |
| Revision watch reads vendor pages of critical and high entries | `tools/revision_watch.py` | 20 to 28 more pages a fire, 4 of 28 unreadable | Replay. Reports from the second read on |
| Source edits and parliament fallback | `sources/sources.json`, `tools/fetch_source.py` | Live read returned 9 affairs where the old call failed | Tested live once |
| Six backlog rows | `state/coverage_backlog.md` | MongoDB, ZeroTier, SEPPmail, Censys WordPress, amendes.gouv.fr, Java4Shell | Next fire |
| Four claim kinds and a missing-kind warning | `cti-research.md`, `tools/findings_close.py` | 21 of 25 warnings right by reading (on pages it was tuned on) | Replay |
| Restating sheet, five-fire trial, replaces the hedge list | `tools/claim_ledger.py`, `tools/fire_review.py`, `cti-run.md` | Source words in view for 57% of modality and scope defects (3 fires), 48% (12 fires) | Untested |
| Triage, `immediate_action`, actions, routine incidents, titles, notes | `cti-run.md`, `entry-template.md`, `cti-verification.md` | None yet | Untested |
| Length and negative-Detection gate warnings | `tools/check_run.py` | 12 long blocks and 12 of 111 Detection lines since 11-27 | Replay |
| Record summary taken from the section | `tools/entry_record.py` | Would remove 20 of 23 hand-written record claims | Replay |
| Smaller scope files | `tools/claim_ledger.py` | 13.5 to 15.9% smaller | Replay |
| Audit items on deferrals, fire review, threat map, scope drops | `quality-audit.md`, `tools/retro.py`, `tools/fire_review.py` | 20 retro decisions filed, `fire_review.py` now matches the run record | Untested in an audit |
| Priority-first feed and action items | `site/build.py`, `brief.js` | Fires with rows out of order 26 of 39 to 0 | Tested |
| `guidance` fields in JSON | `site/build.py` | `briefbook.json` 4.80 to 5.20 MB | Tested |
| Threat map, `/threat-map/`, map-based headline watch | `tools/threat_map.py`, `site/threat_map_model.py`, `tools/plan_sweep.py` | See section 5 | Replay, one live search |
| Scope rules and attack surface | `config/org-profile.yaml`, `tools/scope_rules.py` | See section 4. Empty, so prompts are unchanged | Replay |
| Site build inside `publish_run.py push` | `tools/publish_run.py` | Adds about 105 s. A failed build is exit 4 | Tested |
| Prompt and memory cleanup, version-tag lint | prompts, agent definitions, `.claude/memory/` | Sizes in section 2.4 | Tested (command and compose checks) |

## 4. Relevance scoping: `scope_exclusions`

A list of technology the organization states it does **not** run. It ships empty (`scope_exclusions: []`). One dimension only: threat class, region and sector rules were rejected.

**Safeguards**

- A rule applies only when **every** affected product of a finding is excluded.
- It never covers a `critical` finding, or a `high` one with confirmed or suspected exploitation.
- It never covers a supply-chain path into something you run, or a campaign that also targets the constituency.
- `effect: drop` means no entry and a `scope:<rule-id>` drop line. `effect: brief` means a short entry. No rule lowers a priority.
- `review_by` is at most 12 months out. An expired rule goes inactive and warns. A term also in use is a config error.
- The tool marks, the agent decides. The gate warns on a misused rule.

**Replay over 15 fires (12-11 to 12-25) with six sample rules**

- 24 of 435 findings items and 8 of 76 new entries (10.5%) match.
- 590 of 11,168 verifier claim checks (5.3%), about 17 of 676 USD.
- No critical or exploited high item was dropped. Proxmox (high, not exploited) and seven notable entries were.
- Five of the eight dropped entries were exploited, all `notable`. Use `effect: brief` if you want those kept.
- Without the safeguard, Popup Maker, CAREL and Mirth Connect (high, exploited) would have gone too.
- Limits: the rules were written after seeing the window, and entry facts are today's. The supply-chain and actor safeguards were not simulated.

**The six sample rules, as a proposal only** (from `scratch/A/six-rules.yaml`, illustrative):

```yaml
scope_exclusions:
  - id: "no-web-cms-plugins"
    name: "WordPress, Joomla and Movable Type sites and their plugins"
    match:
      - "wordpress"
      - "joomla"
      - "movable type"
      - "powercms"
      - "popup maker"
      - "yootheme"
      - "regular labs"
      - "meta box"
      - "polylang"
    effect: "drop"
    reason: "illustrative sample"
    added: "2026-12-25"
    review_by: "2027-06-25"
  - id: "no-kvm-xen-hosts"
    name: "Proxmox VE, QEMU and Xen Orchestra as hypervisor stacks"
    match:
      - "proxmox"
      - "qemu"
      - "xen orchestra"
      - "libvncserver"
      - "spiceterm"
    effect: "drop"
    reason: "illustrative sample"
    added: "2026-12-25"
    review_by: "2027-06-25"
  - id: "no-media-lowcode"
    name: "FileMaker and CatDV servers"
    match:
      - "filemaker"
      - "catdv"
    effect: "drop"
    reason: "illustrative sample"
    added: "2026-12-25"
    review_by: "2027-06-25"
  - id: "no-hosting-panels"
    name: "Webmin, cPanel and Plesk hosting panels"
    match:
      - "webmin"
      - "usermin"
      - "cpanel"
      - "plesk"
    effect: "drop"
    reason: "illustrative sample"
    added: "2026-12-25"
    review_by: "2027-06-25"
  - id: "no-health-integration"
    name: "Mirth Connect, BridgeLink and Open Integration Engine"
    match:
      - "mirth"
      - "bridgelink"
      - "open integration engine"
    effect: "drop"
    reason: "illustrative sample"
    added: "2026-12-25"
    review_by: "2027-06-25"
  - id: "no-refrigeration-controls"
    name: "Danfoss and CAREL refrigeration and HVAC supervisors"
    match:
      - "danfoss"
      - "carel"
    effect: "drop"
    reason: "illustrative sample"
    added: "2026-12-25"
    review_by: "2027-06-25"
```

**Your choice.** The profile is a public demo, so real exclusions would disclose something about an estate. Either (a) keep it empty here and use rules in a private fork, or (b) adopt some of these as an editorial choice about the public brief.

## 5. The organization threat map

**What it is.** A ranking of actors and tools, techniques, access vectors and product classes, derived on demand from the entry store (`tools/threat_map.py`, `site/threat_map_model.py`, `site/product_classes.yaml`). An entry counts once and its weight is shared among the keys it names. An actor needs two entries to rank. It is published at `/threat-map/` and `data/threat-map.json`.

**Attack surface: from your configuration only.** `attack_surface` in `config/org-profile.yaml` names what you run, your suppliers and your services. Nothing is scanned and no agent fills it. It raises weight and never lowers it. A product missing there is unknown, never excluded.

**The loop**

1. Each fire rebuilds the map and reads a digest of about 235 tokens (`work/<run-id>/threat-map.md`).
2. A match is an argument for relevance, named in the include reason. The item must still clear the inclusion gate (PD-11 a to d) on its own facts.
3. The weekly audit runs `review`, answers what assumption was wrong and what was missed, pins a threat only with a citation, then writes a `snapshot` to `state/threat_map.json`.
4. After four audits with no better off-map share or watch yield, the audit proposes to take the digest out.

**What it showed on today's store**

- Access vectors: exploitation of public-facing applications leads, then valid accounts and phishing.
- Actors and tools: ARTEX leads because the store holds 15 entries on it, not because it hit Switzerland.
- Stable over time: overlap between builds two weeks apart is 80 to 100% for actors and 90 to 95% for techniques.
- Off the map in the next 14 days, four windows: actors 73%, techniques 29%, vectors 5%, product classes 34%.
- Headline watch: 28 distinct names over six fires instead of 13. One live search found all 7 old headlines plus 4 new ones, which flatters the new watch.
- Business applications and ERP were 4.7 times as frequent in Swiss entries as in the rest (9 of 56 against 17 of 488, small counts).

**What it does not do**

- It never excludes, and a drop reason may not cite it. 73% of entries that name an actor name none of the top 15.
- No gain in recall is shown.
- It describes our coverage and what victims publish, not the world. 16 of 23 Swiss public-sector incidents state no access vector.

**Exit-rule baseline (headline watch, 17 fires, 12-11 to 12-25):** 180 headlines, 5 findings items, 1 entry record. The yield rests on the agent's own `discovery_trace`. All 17 fires used the old name selection.

**Fill `attack_surface` in a private deployment**

```yaml
attack_surface:
  reviewed: "2026-12-25"
  publish: false
  components:
    - class: "network-edge"
      exposure: "internet-facing"
      criticality: "high"
    - class: "virtualization"
      name: "Example Hypervisor"
      vendor: "Example Vendor"
      exposure: "internal"
      criticality: "high"
  suppliers:
    - name: "Example Hosting AG"
      relationship: "managed service provider"
      criticality: "high"
  services:
    - name: "citizen portal"
      criticality: "high"
      depends_on: "web-cms, identity"
```

- Class ids come from `site/product_classes.yaml`. Fill this block or `watchlist.products` and `watchlist.suppliers`, never both.
- Run `python3 tools/compose_prompts.py --write` and commit the composed files. It warns when `reviewed` is over 180 days old.
- `publish: false` keeps values off the site. **The repository still carries them**, so a real estate belongs in a private fork.
- If you later empty the block, delete the snapshots in `state/threat_map.json`, which were ranked with it.

## 6. Deferred and rejected

| Item | Decision | Reopen when, or why not |
|---|---|---|
| Medium-risk cuts in `cti-run.md` | Deferred | Four fires with no rise in first-pass findings |
| Trim the verifier definition (about 2.1 USD a fire) | Deferred | A session replays a past first pass against the trimmed text |
| Research recipe catalogue moves into the slice | Deferred | Next review, needs a `plan_sweep.py` design |
| Cut third and later verifier sweeps | Deferred | About 1,000 once-read claims on the new `sonnet` |
| Audit main agent batches its calls | Deferred | After the 12-27 audit shows what v4.149 did to the call count |
| 209 over-length entries, older carry-forwards | Deferred | You order a trim wave |
| Publish chain: no retry on the merge push, pending-run slot | Deferred | A merge push fails, or a third near-simultaneous push is cancelled |
| Retro 12-10#R5: parliament source as essential | Deferred | S2 finds a second unlisted answer. The fallback may already meet this, so the audit should decide |
| Retro 12-11#R6: walled hosts (source proposal below) | Deferred | The proposal is applied or dropped |
| Retro 12-20#R1: advisory date on EUVD rows | Deferred | Costs about 15 GitHub API calls a fire. One batch cost 12 opens |
| Retro 12-22#R5: one claim per vendor in `cves[].fixed` | Deferred | 3 entries since 12-01, not worth the change to claim identity |
| Retro 12-24#R1: child-page warning | Deferred | A verifier again finds the cited item on a child page |
| Retro 12-24#R3: print the fixed sentence beside each delta | Deferred | A verifier again finds a fix logged but not made |
| Extra pass for unread last fixes | Rejected | Audits found 1 defect in 54 such fixes |
| "Named term" pre-check list | Rejected | 24 flags, 3 hits, 42 defective clauses |
| Theme, region or sector exclusions | Rejected | 19 theme matches gave 1 published entry, and that was a false match |
| Region and sector multiplier on the map | Rejected | Did not improve the match (actors 19 of 77) |

**Source proposal for retro 12-11#R6.** `cyberattaque-org` is already `webfetch` and `binarly-blog` now reads its feed. What remains: note on `dcod-ch` that article pages reset while the feed reads (or mark it `webfetch`), mark `ne.ch` and `nestle.com` as press-only, and list the Ivanti, Apiiro and Broadcom client-rendered pages as unsolved so slices stop spending calls on them.

## 7. Operator actions

1. **Apply the workflow patch.** The routine token cannot push workflow files. From the repo root on a fresh `main`:

   ```bash
   sed -n '/^```diff$/,/^```$/p' work/platform-review-2026-12-25/operator-workflow.patch.md | sed 1d | sed '$d' | git apply
   ```

   It makes the merge run exit 0 when its commit is already in `main`, deletes the branch only if unchanged, moves deploy `concurrency` to the job, and deploys on `config/**` and `attack/**`. It was tested against a local bare repo. Afterwards, shorten `.claude/memory/scheduler-and-workflow-races.md` and line 18 of `auto-publish-routine-fixes.md`.

2. **Decide the `CLAUDE.md` trim.** `work/platform-review-2026-12-25/operator-claude-md.proposal.md` has paste-ready blocks: 44,906 to 24,150 characters, about 0.22 USD a fire and 2.11 USD an audit. **Apply its addendum even without the trim:**
   - Line 27 (`fire_review.py`) still names the removed hedge list.
   - Add `tools/threat_map.py`, `tools/scope_rules.py` and `claim_ledger.py <run-id> --sheet`.
   - Update `entry_record.py add` (summary optional), `publish_run.py push` (builds the site, needs `timeout: 600000`), `plan_sweep.py` and `revision_watch.py`.
   - Line 123: compaction is measured near 303K, not 400K.

3. **Add the compaction fallback** to `.claude/settings.json`, just above `"modelSettings"`. Untested in a routine. After the next model change, check the main agent's peak context in `usage.json`.

   ```json
   "autoCompactWindow": 400000,
   ```

4. **Decide the audit scope and the spawn budget.**
   - Proposal: stop re-reading claims that the last audit and a fire both read as correct and whose page is read from cache (847 of 3,636 claims on 12-20, 1.2% defects against 5.4%, 11 to 13 USD, up to ten small defects lost). Keep titles, headlines, summaries, actions and changed pages.
   - Spend the budget on July to September high and critical entries with no audit record (100 entries, 15 a week is about 7 weeks, cost not measured) and on re-reading the last fixes (the 12-20 audit left 33 unread).
   - Spawn budget: say whether the cap is 20 spawns in total or 10 research spawns plus verifier shards. Then one text gets corrected.

5. **Decide scoping values and attack surface** (sections 4 and 5). The default is to do nothing: both ship empty.

6. **Decide cadence.** A second daily fire would cut the 28.8 h median latency and would have caught ZeroTier the same day. No fire ran on 12-08 or 12-09 and no cause is recorded, so check your routine history.

7. **Refill the reader key.** The pool has been out of credit since 12-24. The pipeline is built to work without it, and four affected sources now read through `WebFetch`.

## 8. What the weekly audit should watch

**Item 16 (fire review), from the 12-27 audit on**

- First-pass modality findings: 18 on 12-24 and 10 on 12-25. The count should fall.
- Triage share: 12% in December, 0 of 12 criticals. It should rise without new overreach findings.
- Restating sheet: after five trial fires, keep it only if the restating fields' truth-defect rate is at or below the other claims' rate (13.5% against 8.5% without it).
- `drop-reasons`: are the warnings right on new fires, and is any critical or high item still dropped first?
- Did S1 return far more items, and what did that cost?
- Do fires stop typing record summaries? The saving starts only then.
- `immediate_action` within 60 words, and the responder-kind warning's precision.
- Audit main-agent call count against 1,156.

**Item 17 (threat map)**

- Off-map share, 28 days to 12-25: actors 71% (17 of 24), access vectors 6% (6 of 96), product classes 32% (31 of 96).
- Watch yield against the baseline of 180 headlines, 5 items, 1 record over 17 fires.
- The first `snapshot` creates `state/threat_map.json`. Check it is committed.

**Item 18 (scope drops):** idle while no rule exists. If you adopt rules, sample their drops.

## Wave 2 (v4.158)

### 1. What the operator ordered

You answered seven points. The workflow patch stays your action. The `CLAUDE.md` trim, the compaction fallback and the audit scope were approved. Scoping values and attack surface stay empty in the public example. Cadence stays daily, but fires must work at any cadence and fill gaps by themselves. The reader key comes later. You then ordered a fork model (own profile and settings, upstream improvements, never upstream intelligence, own publishing), a threat model in place of the threat map that feeds the fires and takes operator and agent records, decision records, and a review with new ideas. Later you ordered that the threat model shows everything, including attack surface and records, and that the public demo holds nothing sensitive.

### 2. What shipped

- **Threat model.** Five parts: organization, intelligence requirements, events, scenarios, landscape. Records are one file each under `threat-model/`. The public example ships none.
- **Records.** Operators write any record, and tools only append to theirs. Agents add events and scenarios, never requirements. Requests for information get answers with entries or a stated empty search.
- **Collection.** The model sets research tasks, a digest and press watches. It never admits or excludes an item. Nothing is withheld from the site or the fires.
- **Cadence.** `tools/cadence.py` derives each window from the last sweep and each lookback from the last good read. In a 108 h replay the press sweep printed 113 headlines against 45 before.
- **Fork model.** `config/fork-manifest.yaml` classes every path, `tools/fork_sync.py` pulls the platform and never the intelligence, and `deployment.main_branch` and `deployment.confirm` set publishing.
- **Goals and records.** `docs/goals.md`, records 0001 to 0041 under `docs/adr/`, checked by `tools/adr.py`.
- **Audit scope.** Settled claims are skipped with a one in ten sample. Older high and critical entries without a claim-level read are queued. The cap of 20 covers research and truth spawns.
- **Lookup and recall check.** `tools/lookup.py` answers a CVE, product, actor or technique from the store. `tools/recall_check.py` found 9 of 9 NCSC-NL and CERT-EU advisories covered for 12-11 to 12-25.
- **Safety and dependencies.** Page content is data, not instructions. `push` stops on a key value in the staged diff. 14 packages are pinned in `tools/requirements.txt`.
- **`CLAUDE.md` trim.** 45,150 to 28,458 bytes. All 37 rule rows and all hard invariants were kept, seven dropped details restored.
- **Settings.** One line in `.claude/settings.json`: `"autoCompactWindow": 400000`.

### 3. Corrections to the wave 1 report

- **Queue.** The report said 100 entries no audit has read. Correct: the queue holds 96. 16 have no audit verdict at all and 80 only an old whole-entry verdict.
- **Saving.** The report said the skip saves 11 to 13 USD an audit. Correct: about 4 USD, because the always-read classes cut 847 claims to 309.
- **Queue cost.** A batch of 15 entries costs about 7 USD.
- **Net.** An audit costs about 3 USD more than before. You approved on the old figures.

### 4. What the cold reviews found and what was done

Round 1, collection and the fire's path: 1 blocker, 4 major, 7 minor.

- **Blocker.** Model text reached the site unverified, and a wrong answer stayed. Fix: it is in the claim ledger, and answers can be replaced or withdrawn.
- **Major.** Two writers of one record broke the merge. Fix: `merge_state.py` merges records and the state file.
- **Major.** One list item of the wrong type stopped the whole model. Fix: it is named and costs that record only.
- **Major.** Four-part versions read as addresses. Fix: a new indicator check.
- **Major.** A hand-written operator record passed the gate. Fix: records are compared with the fire's base.

Round 2, fork, publishing, rules and records: 1 blocker, 3 major, 13 minor.

- **Blocker.** A filled profile failed the gate. Fix: suites bring their own values, and `test_filled_profile.py` pins it.
- **Major.** `check` judged old pulls by today's rules. Fix: each pull is judged by the rules of its commit.
- **Major.** `init` deleted an existing fork's content. Fix: it refuses, and `init --adopt` keeps the content.
- **Major.** No agent knew it worked in an instance. Fix: the rule files, `CLAUDE.md` and both master prompts say so.

The fix-check (R3) confirmed all nine fixes and found two new majors and five minors: two addresses in one sentence cleared each other, and a shallow upstream made `fork_sync.py` fetch without end.
Fixes: the indicator check now refuses in doubt, and `fork_sync.py` refuses a shallow upstream folder, disables lazy fetch and stops a hanging git process group.
Incident: that loop ran away in the review (about 1,400 git processes, 14 of 16 GB). The processes were stopped and the real repository was checked intact.

### 5. Measured, and what is not yet proven

- **Hit rate, four weeks.** On critical, high and home incident entries: 58% (34 of 59) to 71% (42 of 59). On other entries: 71% to 58%.
- **Not an independent result.** The gain on targets comes from incident rows, which match home incidents by construction. Without them it is 56% (33 of 59). The rows were also chosen on these weeks. The next four weeks are the first independent test.
- **Fork, scratch repositories.** A pull brought tool and prompt changes, kept local values and brought no upstream entry. The gate and site build passed there.
- **Fork, public address.** `init`, `init --adopt`, `status` and `pull --no-gate` ran on a throwaway clone. A pull with the gate has not run against it.
- **Not run.** No fire on v4.158. The rsync workflow and GitLab Pages job were only parsed. The fire watch has not run on GitHub. The settled-claim path ran only in a unit test and a replay. The round 2 fixes got no third cold review.
- **Not looked at in a browser.** The entry page's "Answers" group and the answer history fold were tested in HTML only.

### 6. Open points for the next review

- `silent-edit` still compares with `HEAD`. Reopen before a fire may commit mid-run, or at the next review.
- A fork that adopts content and then changes region, sectors or triage scheme fails the gate on old entries.
- A very old git with a shallow remote server could still loop until the 180 s limit.
- When a person and a fire edit the same record field on one branch, the later change wins and the other is printed.
- A key committed by hand before `push` is still pushed (declined for now).
- The indicator check refuses 51 of 231 entry sentences with four-part numbers in records and pin reasons. The error says how to write a version.
- Ideas held: a frozen triage case set, a hunt filter by telemetry, a consumer test in the audit.
- Hygiene held: `source_candidates.py`, the long verification-lessons memory and the size of `prompts/CHANGELOG.md`.
- Two leads are in the backlog: the priority of IBM Verify Identity Access, and CVE-2026-127506 missing from an Oracle entry's `cves[]`.

### 7. Operator actions

These replace wave 1 actions 1 to 4. Run the commands from the repo root on a fresh `main`.

1. **Apply `work/platform-review-2026-12-25/operator-workflow.patch.md`.** It now also deploys on `tools/**` and `threat-model/**`.

   ```bash
   sed -n '/^```diff$/,/^```$/p' work/platform-review-2026-12-25/operator-workflow.patch.md | sed 1d | sed '$d' | git apply
   ```

2. **Apply `work/platform-review-2026-12-25/operator-fire-watch.patch.md`.** It turns a scheduled run red when no intel fire landed for 36 hours.

   ```bash
   sed -n '/^```diff$/,/^```$/p' work/platform-review-2026-12-25/operator-fire-watch.patch.md | sed 1d | sed '$d' | git apply
   ```

3. **Refill the reader key.** You said later. The pool has been out of credit since 12-24.
4. **Decide what the ideas lane left to you** (read `work/platform-review-2026-12-25/wave2/I.md`): how long `work/` keeps its bulk, a feedback path for readers, and whether to retire the cleanup program (on hold). Also confirm that verifier passes stay outside the cap of 20 spawns, which you did not answer.
5. **Know this before you fill an attack surface.** Product, vendor and supplier names then go into outside searches, supplier names to Google News. A private host does not change that.

Two further waves followed the same day, see the next section.

## Wave 3 and wave 4 step one (v4.159)

### 1. What the operator ordered

You ordered a feed where updates do not compete with new findings, a simpler site, and entries cut to the essentials. You also ordered a critical look at OpenCVE and a deterministic vulnerability part beside the agents, so that analysts spend less time on the question whether they are affected.

### 2. What shipped

- **Quiet updates** (record 0042). An update returns its finding to the feed only with a change line of at most 25 words. The tool requires the line when a flaw becomes exploited, the priority rises, a first fix appears or an action is new.
- **Word budget** (record 0043). Each part of an entry has a bound, for example 220 words for a `notable` analysis and 280 for `high` and `critical`. Facts that are never cut may use a margin of a quarter. The gate warns and never fails on length.
- **Site.** The landing page is grouped by priority with the tasks on their own tab. An entry page shows the last change, the facts and what to do now before the analysis. No entry file changed.
- **Verification.** A citation now covers the uncited sentences before it, and each of these stays a claim of its own.
- **Computed vulnerability layer, step one** (records 0044 and 0045). `tools/vuln.py` compares public CVE records with the products and versions in the profile. It answers affected, fixed version installed (by the record), not affected (only by a statement of the vendor or a person) or cannot tell, with a reason. It ships empty, no fire runs it and the site does not show it.
- **OpenCVE stays optional.** It matches names and never versions, so it does not answer the question either. Its knowledge base merges records that this layer reads at their source. An own instance can be linked.

### 3. Measured, with the limits

| What | Result | Limit |
|---|---|---|
| Landing page, 24 hours | 2,617 to 772 words, 8.9 to 3.1 screens on a desktop, 16.0 to 5.2 on a phone | One day's window, before the review fixes |
| Change lines, last 30 days | Required on 46 of 201 updates, all 46 useful. Allowed on 127, 95 of them useful | Labels of one reader |
| Derived lines for older updates | 117 of 201 return, precision 0.80, recall 0.855 | One returned row in five should have stayed quiet. Ends as new records replace old ones |
| Fixed version in the fact strip | On 20 pages only, where all CVEs share it and no task names a version | The other pages show the state and link to the details |
| Entries over the new bounds | 371 of 373 since October would warn | Old entries stay as they are. The site folds them |
| Three entries rewritten by the reviewer | 391 to 201, 439 to 198 and 398 to 170 words, no decision lost | No large advisory and no real campaign in several stages was tried |
| Layer, 22 made-up products, full CVE list | 1,745 rows affected, 12,014 fixed version installed, 276 not affected by a statement, 2,347 cannot tell | Not a real estate. One later table line moves one row from the second group to the last |
| Exploited and read as fixed, to confirm once | 192 rows: 49 in full, 143 as counts per product | 131 of the 143 are Windows. In full when the CVE or its KEV listing is younger than 365 days |
| Second reader (`readback`) | 159,970 versions tried, 0 contradictions | It reads the same records, so it cannot see a moved fix or a required setting |
| Versions read as fixed, against the vendors | Microsoft 19,294 pairs of CVE and product, Tomcat 26,521 answers, 59 PAN-OS advisories, no wrong bound | It shows that the version is right, not that the update is enough |
| First update over the whole CVE list | 300 s and 385 MB, later about 6 s | Again when a product is added |

- **Five classes of false all-clear were found, one by the author and four by cold reviews** (record 0045). The last one no comparison can see: the version is fixed and the vendor asks for more than the update, for example PaperCut CVE-2026-94182. So a comparison no longer says "not affected", and six known cases are open questions. Others can exist unnoticed.
- **Nothing here says that no vulnerability was missed.** The layer lists what it cannot see.

### 4. What the cold reviews found

**Review A** (gate, prompts, verification): 1 blocker, 5 major, 12 minor. All fixed, one narrower than asked.

- **Blocker.** Short sentences such as "There is no workaround." lost their claim row. Now every whole sentence is a claim.
- **Major.** A citation moved to the end weakened the page checks: the covering page is now checked first. A replaced action and a first fixed version did not count as a change: both do. An internal record could hide one: the gate fails it. The verifier had two rules for what a citation covers: one is left.
- **Narrower.** A CVE id forces no change line only when the entry held no id before, because a second exploited flaw is news.

**Review B** (site and layer): 4 blockers, 8 major, 11 minor. All fixed.

- **Blockers.** The fact strip showed one CVE's fix for an entry with several, on 55 entries. The layer cleared open versions in three ways: PAN-OS hotfixes (two of the flaws exploited), .NET rows beside Windows, and Veeam releases without a build number. Any doubt is now "cannot tell", and Veeam lost its tested rule.
- **Major, site.** "Back" lost the chosen window. The closed list said "nothing new to do" over real fixes. Entries without a CVE id showed no fix state.
- **Major, layer.** An old Red Hat statement counted for ever, a slow server could hold the update, several updates stood where one is enough, `explain` left out the deciding lines, and Grafana names were missing.

**Fix-check** (fresh reviewer): three fixes on the first parts, then three on the layer.

- The strip still named superseded fixes on five pages. A task whose target version moved could not return an entry. "No confirmed fix" counted as a fix. All three are fixed and checked again.
- **Blocker on the layer (N2).** The fifth class above. Fix: a comparison answers "fixed version installed", and known cases stand in a table.
- **Major on the layer.** "All versions unaffected" ignored a bound (N3), and a product with two versions got the update of one (N4). Both are fixed with tests. The changes after N2 to N4 got no further cold review.

### 5. Open

- No fire has run on v4.159. Whether entries get short without losing conditions is not known yet. The next review decides about a hard limit.
- The page checks on covered sentences are shown by tests only. No cached page of a past fire is on disk, so the rate of false warnings is unknown.
- 6 of 20 quiet December updates hide a check or a step. They are old records, and no rule on fields can see them.
- The browser test for "back" is not in the repository, whose tests use no browser.
- "Fix planned for 26.1" still counts as a named fix. No entry has such a text today.
- Ten of the 24 products in the naming table have no tested rule, among them FortiOS, BIG-IP, ESX and Cisco ASA. A patched FortiGate still shows questions.
- `more_than_update` is as complete as someone made it. The layer sees no flaw without a CVE.
- **For the weekly audit, not fixed here:** the Danfoss entry of 2026-08-28 names CVE-2026-129713 as unfixed in its tasks, but `cves[]` lacks it. The Ivanti EPMM entry of 2026-05-08 carries `fixed` builds that its own text says a later update covers. No entry exists on PaperCut CVE-2026-94182 (CVSS 9.3).

### 6. Decisions that step two waits for

Step two would let the fires and the verifier use the layer, show it on the site and run it on a schedule.

1. **Versions.** May a private instance keep product versions in its profile? Without them the layer lists CVEs and decides nothing.
2. **Terms.** The OpenCVE knowledge base states no license, and nobody has read the terms of the Microsoft, Cisco, Fortinet, Broadcom and Citrix advisories. Nothing of them goes on the public site before that is settled.
3. **OpenCVE.** Do you want to run an own instance? Advice: only when somebody works on lists in it.
4. **Deadlines.** The CISA table as the default, or your own classes?
5. **Schedule.** A workflow of its own, or the speed of the fires?
6. **Phone message** for a row that is affected, exposed and exploited and has no entry. Advice: only in a private instance, after four weeks of clean numbers.
7. **The list to confirm.** Most of it is Windows. May the build numbers of Microsoft's update guide settle these rows, or does a person read each advisory? Advice: the guide for the version, a person only for flaws on record that need a setting.

Before step two goes live in an instance, one person should compare four weeks of step one with today's way of working.

## Wave 5 (v4.160): CVE stream, rules, ids

**The order.** You asked for a deterministic way to find relevant vulnerabilities beside the agents, rules whose results an agent analyses, rules that make an advisory without an agent, and one way to name products and vendors. You added that OpenCVE is not to be duplicated, and that a second stream of CVEs should stand beside vendors and news.

### What was measured first

| What | Result | Limit |
|---|---|---|
| All new CVE records, 30 days | 21,797, or 727 a day | |
| The two rules of the stream, vendors of the store alone | 325 CVEs, 85 with an entry. 45 of these would have come earlier, by 0.6 days at the median. 47 stood in no file of any fire | Lead over news was not measured. The shipped rule adds the vendors of KEV |
| Critical and high vulnerability entries the rules meet | 22 of 36, KEV alone 18 | They miss flaws with a login, a lower score or no CVE id |
| Replay of the shipped rules, 30 days | 9.8 leads a day with carried ones, at most 15 open in a fire and 24 carried over | A replay, no fire |
| Product names in the entries | 1,149 of 1,151 lead to one id | 269 of 289 replayed leads have a vendor id |

### What ships

- **A stream of leads for every fire** (record 0046), also with an empty profile. A CVE is a lead when it is exploited, or critical and easy to attack at a known vendor. A lead is researched, then published or dropped with a reason. It never becomes an entry by its score.
- **Rules for an organization's products** (record 0047), empty here. Your example is one line: `advisory: exposed + cvss > 9`. A computed advisory holds only what a public record states and stays out of the feed.
- **One id for a product and one for a vendor** (record 0048). No entry was edited.
- **The page `/stream/`** with the leads of 7 days, each with its reviewed entry or the reason it has none, and what the stream cannot see.

### What does not ship, and why

- **Red Hat's own list is the largest hole.** About 3,200 CVEs in 90 days concern RHEL 9 and never name it (from a sample of 150). The records that do name it are 523.
- **The files of Atlassian, Palo Alto Networks and Microsoft.** Atlassian names 38 CVEs for Jira, the CVE records name 5 of them.
- **The OpenCVE knowledge base.** 586 MB to clone and 5.3 GB on disk. Of 6,473 CVEs 95 stood only there, and most of those were wrong.
- **NVD.** Outside Microsoft and Chrome it had product data for 47 of 893 CVEs, after a median of 14 days.
- **A computed run between fires.** It needs a workflow file, which only you add.

### One real run before release

- In a scratch folder, against the live sources: the first read took 5 seconds and gave no lead for the window of the next fire. A window of 7 days took 10 seconds and gave 25 leads, 15 open, with 19 more carried over.
- **The first site build with these leads failed** on an em dash in a vendor name. A fire builds the site before it pushes, so it could not have published. The page now rewrites such characters, with a test, and the second build passed.

Review: one cold review (`work/platform-review-2026-12-25/wave5/R7.md`), the fire path first. Verdict: release after named fixes. It found no blocker in the design, 5 majors and 9 minors. Integration found one blocker before it (a vendor name with an em dash failed the site build). The majors: a read without KEV moved the cursor and lost leads for good (28 CVEs in a replay), a lead mixed an exploited flaw with unexploited ones, CISA's assessment was missed where CISA is the assigner, a lone surrogate in a record ended the stream without a file, and a key-shaped string in a record would have failed the site build and the publish check. All are fixed with a test each, and the reviewer re-ran its cases for the first four. The fifth is masked at the source and on the site. Not checked by anyone: a whole fire with agents working leads, and a real merge of two state files.

### Limits, and what is left to you

- No fire has run on v4.160. What the leads cost and how many become entries is unknown. The weekly audit reports both.
- An advisory is as right as the CVE record and the version in the profile. No real estate was tried.
- **Decide:** whether Red Hat's list is the next step, whether you want a workflow for runs between fires, and whether an instance may keep product versions in its profile. The other questions of wave 4 stand, except the first use by a fire and on the site, which this order settled.

## Wave 6 (v4.161): composed advisories, CVE history, vendor lists, review of everything

**The order.** You asked for step three (vendor lists and a run between fires), for advisories of a rule that an agent researches and writes without triage, for leads and CVEs whose triage is visible over the years, for names that fit industry standards, and for a review of all prompts, tools, documents and the site, on desktop and phone. You add the workflow patches yourself.

### What the reviews found

| Review | Blocker or broken | Major | Minor |
|---|---|---|---|
| Prompts, agents, memory (`RP.md`) | 0 | 8 | 37 |
| Tools (`RT.md`) | 0 | 4 | 17 |
| Documents (`RD.md`) | 0 | 8 | 21 |
| Site: desktop reading, phone and tablet, reference pages (`RU1.md` to `RU3.md`) | 4, 3, 3 | 10, 9, 13 | 13, 10, 13 |

The owners worked on every broken and major finding. The cold review then found one of them still open (the filter panel on a phone is cut) and one half done (tasks of other products on a product page): the review line below says what became of these. What was left of the minor ones stands with its reason in the owners' reports (`work/platform-review-2026-12-25/wave6/`). The worst were: "Copy for ticket" gave program code on all 43 entries with an immediate action, RSA's new flaw was shown as exploited although only its older one is, and most filters of the landing page could not be reached on a phone.

### What ships

- **An advisory of a rule is researched, written and verified, and nobody asks whether it matters** (record 0049). The entry says that a rule admitted it. It needs a product in the profile, so here nothing changes.
- **Every CVE that was a lead or was dropped keeps its history** (record 0050), and a dropped one comes back when it is exploited, when a public exploit appears or when it becomes critical. 2,236 CVEs have a state on `/cves/`: 1,645 published, 268 dropped, 323 named, no open lead. 32 came back after a drop. 258 have a small page of their own.
- **Leads are on the landing page**, at most five, marked as not reviewed. `/stream/` shows 14 days of reads.
- **Vendor lists** for RHEL 9, Jira and PAN-OS, read when the profile names them (record 0051). RHEL 9: 4,748 CVEs in 90 days, the CVE records name it for 524.
- **A run between two fires** as a command, with its workflow as patch 3 (record 0052).
- **CPE, package URL and the status words of CSAF** beside the platform's own ids.
- **The site:** search finds findings first, one page frame and type scale. The landing page loads 86 KB on a phone instead of 2,081 KB.
- **The tools:** a publish call ends inside its time limit and says when a merge did not happen. The gate's suites take 28 seconds instead of 113.
- **Removed:** the store cleanup program (record 0053) and one tool that nothing called. The ATT&CK pin is v20.2, which changed no technique.

### What does not ship, and why

- **Microsoft's files.** The records named the product in 1,077 of 1,077 CVEs of December, and all 6 flaws Microsoft called exploited stood in KEV by the next day.
- **Vendor feeds as an alarm.** They lead the CVE record by 0.3 to 1.6 hours.
- **Red Hat's list for RHEL 10.** No such file exists, the other format means about 400 files a day.
- **A list of all records read**, about 830 a day. OpenCVE does that.
- **A shorter `feed.xml`** (1.9 MB). Subscribers read the full text from it.

### Limits, and what nobody tested

- No fire has run on v4.161. One ran on v4.160 (`2026-12-26T0355Z-intel`, 8 new entries, 8 updates, eight verifier passes): the stream read all sources and gave no lead, so what leads cost is still unknown. The path for advisories ran with fixtures and three made-up products only: 4 advisories, 22 CVEs, 143 rows for an agent.
- No patch has run on GitHub: neither the pull request nor the push of the CVE watch through the ruleset nor its start of the site build.
- The history of old drops was built from 195 run records. 1,043 of 1,365 drop lines name no CVE and are not in it. It holds 430 events on 331 CVEs. The old drops carry no facts of the day, some have no reason because their line gave the CVE none of its own, and a few carry an odd product name.
- One test of `tools/test_vuln.py` failed once and its name was not kept. V7 did not see it again in 60 runs, and 30 more runs during the integration passed (104 of 104 tests each, while other files of the tool still changed). The cause is not known.
- One screenshot run sent about 20 page views from `127.0.0.1` to the site's own analytics on 2026-12-26. It held no organization data.

Review: three cold passes. The first read the fire path, the tools and the prompts (`work/platform-review-2026-12-25/wave6/R8.md`): no blocker, 5 majors, among them drop lines with several CVEs that gave every CVE the last product's reason, 48 history rows that said "Dropped" for a CVE that already had an entry, and a gate that passed an invented `rule_advisory` block. The second read the site on a phone and a desktop (`wave6/R9.md`): 2 broken, 6 major, 14 minor. 91 CVEs of the CISA KEV catalogue printed "Exploited: Not reported", and the filter panel on a phone was still cut although it was reported as fixed. Of 42 broken or major findings of the first three site reviews it found 37 fixed. All were fixed by their owners with a test each. The store now keeps the KEV listings of its own CVEs (384 on 2026-12-26), and an absence reads "Not assessed here". A browser check that measures the panel, the tables and the filters runs with the site tests where node and Playwright exist. The third pass re-ran every case (`wave6/R10.md`): release, every finding fixed except one partly (the side column of an entry page is longer than its text on about a third of the December entries). It found one more major that only an instance can meet (an advisory was placed on the newest entry that holds the CVE, not on the one about the product), fixed after it, and four minors. Not checked by anyone: a whole fire with agents working a lead or an advisory, a merge and site build after a real push of this release before it shipped, any workflow patch on GitHub, colour contrast after the last fixes.

### What is left to you

This list replaces the operator actions and open decisions of all earlier sections. **To do:** the three workflow patches, the reader key and two old branches stand in [`docs/operator-patches.md`](../operator-patches.md) with commands, checks and undo. The proposal for a shorter `CLAUDE.md` is closed. **To decide:**

| # | Question | Advice given so far |
|---|---|---|
| 1 | May a private instance keep product versions in its profile? | Without them the computed layer lists CVEs and decides nothing |
| 2 | Vendor terms: may advisories of Microsoft, Cisco, Fortinet, Broadcom and Citrix, or the OpenCVE knowledge base, feed the public site? | Nothing of them goes there before somebody has read the terms |
| 3 | Do you want to run an OpenCVE instance of your own? | Only when somebody works on lists in it |
| 4 | Deadlines: the table of CISA, or your own classes? | None |
| 5 | A phone message for a row that is affected, exposed and exploited and has no entry? | Only in a private instance, after four weeks of clean numbers |
| 6 | May build numbers of Microsoft's update guide settle the Windows rows of the list to confirm? | The guide for the version, a person only for flaws on record that need a setting |
| 7 | How long does `work/` keep its bulk? About 189 MB of it are raw page bodies of past runs that git tracks | None. Nothing was deleted |
| 8 | A way for readers to send feedback? | None |
| 9 | Do verifier passes stay outside the audit's cap of 20 spawns? | They do today |
| 10 | A second daily fire? | It would cut the median latency of 28.8 hours |
| 11 | May the site keep a page for every CVE that was ever a lead? | Yes for now. The site has 472 MB, these pages add about 70 MB a year, and GitHub Pages names 1 GB as the limit |

**For the next audit.** 16 of the 474 technique ids named in the store, the registry and the threat model are not active, in v20.1 and in v20.2: 7 are revoked (T1562, T1562.001, T1562.004, T1562.006, T1562.008, T1574.002, T1656) and 9 are not in the Enterprise dataset (T0814, T0866, T1417, T1453, T1512, T1516, T1541, T1626, T7250). The count is a text search, so it includes body text and old changelog records.
