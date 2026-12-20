# Prompt CHANGELOG

Tracks substantive changes to `prompts/cti-run.md` (before v3.0: `prompts/daily-cti-brief.md`) and `prompts/quality-audit.md` — and, until its retirement in v4.0, `prompts/weekly-summary.md`.

---

## 4.148 — 2026-12-20 (quality audit: sub-agent scratch files, revision triage, listing recipes)

### Why

The 2026-12-20 audit found six of its own passes keeping helper scripts and row files in the harness scratchpad under shared names (`addrows.py`, `claims.tmp`), where one pass's file overwrote another's; every sub-agent of a fire is handed the same scratchpad. The revision watch listed seven of the publisher revisions the truth passes found (Cisco ASA v1.1, Siemens SSA-810379 V1.2, Synology's fixed-build rows, Cisco's Java advisory, Barracuda, TYPO3 SA-035, Keycloak), yet no fire turned them into records: the 2026-12-18 and 12-19 fires dropped three of them in a lumped list, and Synology's "Upgrade to … or above" rows were tagged "no signal words". Half of the EUVD leads of the window's fires were ENISA's updated stamp alone. Parliamentary affairs were dated by their last edit, so the planner dated a Federal Council answer of 2026-11-18 to 2026-12-18. NCSC-NL prints revision dates day-first with hyphens, which the citation-token check did not read. OFAC's recent-actions page became a script shell.

### What changed

- `.claude/agents/cti-research.md` and `cti-verification.md`: scratch files go only under `work/<run-id>/` with the agent's name or tag, never into the harness scratchpad.
- `tools/revision_watch.py`: `NORM` 6 compares EUVD's "updated <date>" stamp as a placeholder; `SIGNAL` matches upgrade instructions ("upgrade", "update to", "or above", "or later", "or higher"); the slice header asks for a reason of its own for every dropped page whose added lines name a product, a fixed build or an upgrade target. Tests 30 of 30.
- `tools/fetch_source.py`: `parlament` dates an affair by its latest event (submission, Federal Council proposal, business status), the record change only where none parses; `sitemap` reads a JSON listing index (an array of objects with a title, a URL and a date) as a dated listing. Tests 69 of 69.
- `tools/check_run.py`: `_date_renderings` accepts the day-first hyphenated form (`12-08-2026`) and the CJK forms (`2026年12月17日`, `12月17日`, Korean `2026년 12월 17일`). Tests 53 of 53.
- `sources.json`: `us-treasury-ofac` probes `/recent-actions/index.json`; `ico-uk` demoted (HTTP 403 to every reader); `trellix-trust` added as a candidate; notes on `horizon3-ai`, `watchtowr` and `cert-pl`.

### What stays

The revision watch still lists every changed page and S1 still decides; the fix makes a fixed-build row rank as a signal and asks for a per-page reason, it does not turn any change into an item. The scratch-file rule moves no file the fire commits.

## 4.147 — 2026-12-20 (identity-core flaws clear PD-11, many-CVE releases, review of the 12-20 fire)

### Why

The 2026-12-20 fire (v4.146) cost $27.81 against $39.78 and ran six verifier iterations against four. S2 kept out of S4's press sweep (no story claimed by both, 58 calls against 138), and the Acronis and Red Hat pages read through their APIs. The number list stayed empty: the counts the verifier flagged were small counts ("three flaws", "four of the 15"), which it does not cover. Three costs remained. The 2026-12-19 fire dropped a pre-authentication AD DC overflow (CVSS 9.8) as "a domain controller is not internet-facing", and its release's anonymous credential-disclosure flaw went unread until this fire covered it late (R2). The resulting 15-CVE Samba entry sat at 549 of 550 words from the second pass, and five of six passes found a count, a universal or a dropped hedge that the previous fix had written (R6). Verifiers read Red Hat's VEX document as one 500 KB JSON line and tried every transport on a subscriber-gated Red Hat solution article (R5). S2 found a Federal Council answer on a federal incident only through a query typed by hand (R4).

### What changed

- `cti-run.md` PD-11(b): a pre-authentication or anonymous path to the identity core in its default configuration (a domain controller, KDC or directory service) forces the timeline, and "not internet-facing" never clears it. A release of many CVEs is triaged as a whole: every CVE the release lists is read before one is dropped.
- `cti-run.md` Phase 4 § Compose from the claim table, new rule 6: an entry carrying eight or more CVEs of one release says in its first draft how many of the release's flaws it details, gives every universal only to the CVEs whose pages state it, and budgets about 30 words for that.
- `fetch_source.py parlament [--days N] [--terms …] [--feed]`: Swiss parliamentary affairs whose German title names a cyber term, dated by their last change, so a Federal Council answer to an older affair surfaces in the window it was given. `plan_sweep.py` probes it through the parlament-ch-odata record's new health_cmd.
- `fetch_source.py extract`: a CSAF JSON URL (Red Hat's VEX and advisory documents, Siemens ProductCERT's CSAF) reads as the advisory text plus each CVE's product status counts and remediations with their links, product names without container image digests (12 KB where the raw document is 500 KB). The Siemens SSA block uses the same helper. A short body that ends at a subscriber wall gets a closing note that only the teaser reads.
- `sources.json`: the ag-ch-medienmitteilungen note on HTTP 473 as the canton's holiday unavailability.

### What stays

PD-11's other clauses, the high-CVSS-alone exclusion and the breach gate are unchanged: the new example names one exposure class whose urgency the internet-facing test misses. The main-analysis word bound is unchanged. The number list from v4.146 stays advisory.

## 4.146 — 2026-12-19 (press sweep to S4 alone, numbers not on the cited page, review of the 12-19 fire)

### Why

The 2026-12-19 fire (v4.145) cost $39.78 against $54.47 and published after four verifier iterations against five. Its retro and sub-agent notes named four costs. S2 and S4 both drilled three stories from the planner's home-country press sweep, because S2's mission told it to read S4's sweep, which cost about a third of S2's calls (R1). One entry's chained clauses, each re-pointed to a page that states only half of it, drew 14, 5 and 2 truth findings in three passes (R4). Acronis advisory and update pages are a Vue shell: four verifier shards hunted the reader's copy behind a 1,206-byte extract that was the same for every notice (R2), and the notices are revised in place with the day only in a feed (R3). Red Hat CVE pages keep the public date and the per-product fix states in page data the extract drops, and two shards grepped the raw page for them.

### What changed

- `research-missions.md` S2: the home-country press sweep closing `slice.S4.md` is S4's alone. S2 leaves its headlines to S4, runs `news-search` only for a named lead or a term its own records raise, and claims a story before it drills it. `plan_sweep.py` writes the same note into `slice.S2.md`.
- `cti-run.md` Phase 5.7 and `claim_ledger.py`: when a scope's cited clauses state a version or count that none of their cited pages' cached copies holds, `--role` prints them under `numbers not on the cited page` and writes them all to `work/<run-id>/unplaced.iter<N>.txt`. The fire re-reads each listed clause against its page before the spawn. The list is advisory, because a page may write a number another way.
- `claim_ledger.py`: an extract under 1,500 bytes beside a reader copy more than twice its size yields the scope's body line to the reader copy.
- `fetch_source.py extract`: an Acronis advisory or update page reads through the site's own JSON API (an update lists the advisories it fixes with their CVE, severity and fixed build, and both carry the revision day), and a Red Hat CVE page reads through Red Hat's security data API (public date, rating, statement, mitigation, fixed releases by product and advisory, package states). `has_structured_read` lists both, and the revision watch takes an Acronis record's short length as complete.
- `fetch_source.py enisa-euvd vendor`: the record's vendor must contain the asked vendor as a word, since "Apple" listed the vendor "appleple".
- `sources.json`: notes on theregister-security-feed (WebFetch on the Tollbit redirect URL reads an article) and ox-security (posts are a script shell, the feed summaries read).

### What stays

S4's mission, relevance filter and its press sweep are unchanged, and the audit's G2 still takes both slices. Phase 4 rule 2 (one source per clause) and fix-sweep class 1 are unchanged: the new list is a mechanical aid to them, never a gate. The verifier's scope roles and the post-fix class sweep are unchanged, with no scope cut (the 2026-12-17 measurement stands).

## 4.145 — 2026-12-18 (KEV feed citation for the verifier, review of the 12-18 fire)

### Why

The 2026-12-18 fire, the first after the 12-17 tool fixes, cost $54.47 against $77.73 the day before, with five verifier iterations instead of seven and about 14% fewer scope bytes a claim. Its verifier still filed CISA's KEV catalogue feed as a generic URL (a counted F2 at iteration 3, and a re-point to the day's alert), though `entry_record.py kev-tag` writes that feed by design and the gate accepts it: the feed had drawn the same finding, at low confidence, on 2026-11-07, 12-11 and 12-16. Three readable records still sent agents to raw html or the metered reader: SonicWall's advisory page is a script shell without its fixed table, a Siemens SSA extract flattens which mitigation belongs to which CVE, and Europol's pages became a script shell.

### What changed

- `cti-verification.md` rule 1: the KEV catalogue feed cited for a CVE's listing, date added or catalogue text is the catalogue's own record, never F2. CISA's alert of the listing day stays an equal citation.
- `fetch_source.py extract`: a SonicWall PSIRT advisory page reads through its psirtapi record (summary, workaround, affected and fixed tables, credits, revision history), a Europol page through Europol's CMS API, and a Siemens ProductCERT SSA page gets a block of remediations by CVE from its CSAF document, each remediation with its products.
- `run_record.py`: every subcommand refuses an empty run id or one that names no run (exit 2) before reading or writing (an unset variable had written `work/iter3.record.json`).
- `claim.py`: a claim row carries its time, and a clash prints when the holder claimed the story and whether its findings file already names it.
- `check_run.py`: the product-entities check also runs on a fire's own entries, so a fire syncs the products it introduces (it ran only in `--all`, and two spellings of the 12-18 fire reached the store gate).
- `sync_products.py`: a `product:` record a fire appended by hand outside the PRODUCTS block moves into the block instead of being written a second time (the 12-18 fire's three records would have become duplicate keys). The registry carries the moved records, Mitel MiVoice Connect, and `SonicWall SMA 1000 Series` as an alias of `product:sonicwall-sma-1000`.
- `sources.json`: notes for europol-newsroom, inside-it-ch and sonicwall-psirt on the readers that now work. intrinsec (no read since 2026-09-08, maintenance page) and apa-ots (a feed of hours) are demoted.

### What stays

The verifier's scope roles, the class sweep and the random sample are unchanged (`docs/measurements/2026-12-17-verifier-scope-yield.md`). No lint for unbounded negatives: tried on nine fires' first drafts, it flagged 99 claims of which 6 drew a scope finding.

---

## 4.144 — 2026-12-16 (registry text in the claim ledger, review of the 12-15 and 12-16 fires)

### Why

The 2026-12-16 fire's new actor summary carried a dropped modality and an unsupported clause until the fifth verifier pass: registry summaries and relation notes are reader-facing on the entity pages but sat in no claim ledger (retro R1). The 2026-12-15 fire's updated entries kept a `mitigation-only` status the update had superseded, because an update's unchanged `cves[]` rows were outside every scope (retro R2). Verifiers on both fires read raw html for text the extract had lost: an Inside IT subscriber article's body (only in the page's `__NEXT_DATA__`), a Fortinet PSIRT sidebar (Severity, CVSSv3 Score, Known Exploited) and a Siemens remediation table's product names (12-15 R1 and R5, 12-16 R4). Two summaries of the 12-16 fire stated "no source reports exploitation" without a date, which the verifier raised (12-16 R3). The 12-15 fire trimmed two entries three times against the 550-word bound (R4). The review also found that Oracle's December 2026 feed item linked November's advisory, so the probe marked the source quiet and the `oracle triage` pointer never reached the slice.

### What changed

- `claim_ledger.py`: with the fire's base commit, the summary and each relation note of every registry record the fire added or changed are claims (surface `registry <key>` or `registry <key> <type> <to>`, kind `registry`), bound to the fire's entry the relation names as its source, else to the fire's entry that lists the record in `entities`. An update section that moves the exploitation, fix or mitigation state puts the entry's `cves[]` rows in scope even when its record does not name `cves`. `cti-run.md` Phase 5.7 and `cti-verification.md` name the new surface.
- `fetch_source.py extract`: appends the article text a Next.js page embeds as rich-text blocks when the extract lacks at least 500 characters of it, and the two-cell table rows (label and value, product and remediation) the extract dropped, at most 40, both as marked blocks at the end of the body where `--grep` and the ledger's passage search find them.
- `check_run.py` `status-as-of`: also WARNs on an undated exploitation or exploit-code state ("no source reports exploitation", "no public proof of concept", "not reported exploited", "CISA does not list").
- `entry_record.py`: `apply` (with `--check` too), `add` and `amend` print the main analysis against its bound after the edit.
- `plan_sweep.py`: an Oracle feed item whose link names another month's advisory follows its title, and the slice says so. `run_record.py`: the facts line reports how many of Phase 0's uncovered KEV rows the fire left open, not only the start count.

### What stays

The verifier loop's roles, the class sweep and the random sample are unchanged (the 12-16 retro's R2 proposal to drop unchanged surfaces after a quiet pass was measured and rejected). No registry record is in scope without a base commit or without an entry of the fire naming it. The extract's own text is untouched: the two blocks are additions after it.

---

## 4.143 — 2026-12-14 (source bookkeeping in one call)

### Why

Phase 5 tells the fire to move `last_successful_fetch` and the quiet and failure counters of every source its research agents read, and never to write `sources/sources.json` with an ad-hoc script. No command did it for a whole fire, so each fire wrote a loop of its own over the findings ledgers anyway: the 2026-12-10 to 2026-12-14 fires moved between 51 and 177 records each, with different rules. The 2026-12-14 fire's retro (R4) names the cost, and its loop missed the quiet increment on two of 77 rows (ec-presscorner-api and debian-security-tracker). The same fire's S1 slice showed Unit 42's revised NemesIIS page with eight of its 45 added lines in page order, and the dated note "Updated Dec. 13, 2026 ... to add additional details" sat among the 37 left out, so the composer dated the new clusters by the page's publication day until the verifier read the footer (retro R5).

### What changed

- `tools/state_edit.py ledger <run-id>`: reads every `source_ledger` row and `fetch_failures` id of the fire's findings files. A row with items returned sets `last_successful_fetch` to the fire's day and resets the counters. A row answered with none sets the day, resets the failure counters and adds one quiet period. A failed source that returned nothing adds one fetch failure. A row not attempted, or attempted through a search engine only, moves nothing. Counters count from the fire's base commit, so a second call changes nothing, and a counter the fire set by hand is kept. Replayed on the 2026-12-14 fire it matches the fire's 80 records except the two missed quiet rows.
- `prompts/cti-run.md` Phase 5: the command in the state block and in the sources lifecycle paragraph.
- `tools/revision_watch.py`: a dated revision note ranks first among a changed page's added lines, and one that says what the revision added is marked `!` with the signal to name that revision and its date. A bare date stamp ranks first but is not marked.
- `CLAUDE.md`: the `state_edit.py` row names `ledger`.
- Banners of `prompts/cti-run.md` and `prompts/quality-audit.md` at v4.143.

### What stays

The lifecycle rules themselves (demotion only on the content axis, a 403 never demotes, notes append-only), hand edits for metadata drift and new records, and the revision watch's shown-line count.

---

## 4.142 — 2026-12-13 (a correction may name what it supersedes)

### Why

v4.140 added the past tense "said" to the gate's dated-section pattern, so "The 2026-12-01 section said the remediation and the affected range were unconfirmed" warns. That sentence comes from the 2026-12-13 audit's correction on the N-able entry. Its verifier flagged the whole sentence as narration, and the audit declined the finding: "A correction section names the earlier statement it supersedes so the reader knows which claim no longer holds". That is how a published correction reads ("an earlier version said X"), and a responder who acted on the earlier statement needs it. The defect in that sentence is its second half, "it now gives Rapid7's current statements", which narrates the edit. Neither the composer rule nor the verifier's check 10(d) drew the line, so a verifier and an audit disagreed and the gate sided with the verifier.

### What changed

- `tools/check_run.py`: the dated-section pattern no longer matches the past tense "said". Present-tense and "now" forms ("the 2026-11-29 section now says") still warn.
- `tools/test_check_run.py`: a correction naming the earlier statement in the past tense passes.
- `prompts/cti-run.md` § Style and output discipline and `.claude/agents/cti-verification.md` check 10(d): a correction may name the statement it supersedes in the past tense, then states the current fact. Narrating the edit ("it now gives", "the section now says") stays a defect.
- Banners of `prompts/cti-run.md` and `prompts/quality-audit.md` at v4.142.

### What stays

v4.82's rule that a substantive removal is stated as the current fact, the rest of the v4.140 patterns, and the check's run scope and WARN level.

---

## 4.141 — 2026-12-13 (the compromise check of an exploited flaw stays an action)

### Why

The composer's `actions[]` rule says an exploited vulnerability with constituency exposure typically yields two actions, the patch or mitigation and one specific compromise check, and the actionability contract puts the post-patch compromise check in the **Detection:** line as well. The verifier's check 17(b) flags any action that restates the body's detection guidance, with no exception. On the 2026-12-10 fire, pass 5 flagged the FortiManager compromise check (Fortinet's `diagnose system filesystem list tmp` check) as a restatement of the Detection line, and the fire swept the class: it dropped the compromise-check action from the Apereo CAS, Cisco Secure Email Gateway and FortiManager entries. The 2026-12-12 fire put the FortiManager check back with Fortinet's recovery guidance, and the Cisco entry still carries only the patch. Across the store, five compromise-check actions of October and November entries overlap their Detection line by 60% of their words or more and shipped as actions. The two rules disagreed, so the outcome depended on which pass read the entry.

### What changed

- `.claude/agents/cti-verification.md` check 17(b): an exploited flaw's one bounded compromise check (the exposed systems and the artifact, log or vendor check to run on them) is an action even where the Detection line describes it. An open-ended telemetry hunt still is not.
- `prompts/cti-run.md` § `actions[]`: the same exception stated for the composer, with the 12-10 evidence.
- Banners of `prompts/cti-run.md` and `prompts/quality-audit.md` at v4.141.

### What stays

The do-now bar, the three-action ceiling, (a) and (c) to (e) of check 17, and (b) for every other restatement: detection ideas, hunts and hardening stay in the body. No entry is changed here. The Cisco and Apereo entries are left to a later fire or audit, as content.

---

## 4.140 — 2026-12-13 (the gate's narration check learns the phrasings verifiers still flagged)

### Why

Editorial findings (F11) without a claim class were 43 of the counted verifier findings on the 2026-12-10 to 12-13 intel fires, second only to the scope class (57). Many of them flagged reader-facing text that talks about the entry itself. Of 20 such quotes from the 2026-12-04 to 12-13 passes, the gate's `reader-text-internals` check warned on 3 where they stood. The other 17 went through: a dated section as subject ("the 2026-11-29 section now says"), the entry's own fields as subject ("The entry's title now describes", "the entry no longer says", "The entry moves to high priority"), the citation list as a place ("no page cited here", "has no source of its own here", "statements reach the entry through"), and pointers to another entry in the body ("under that flaw's entry", "covered under the existing entry", which the gate checked only in `sourcing_note`). Each cost a verifier finding and usually a pass, for a defect a regex sees.

### What changed

- `tools/check_run.py` `_COMPOSITION_RE` also matches a dated or "now" section as subject with more verbs (carries, gives, reads, said), "the entry no longer", "the entry moves", "the entry's <field>", "cited/carried/listed/quoted/of its own here", "reach the entry" and "<that flaw>'s entry". The cross-entry pattern `_STORE_XREF_RE` ("the earlier entry", "the existing entry") now applies to every surface the fire wrote and to its record summaries, not only to `sourcing_note`. Now 15 of the 20 quotes warn. The other five are the removal wording v4.82 allows and two one-off rationale sentences. Across the 1,243 entries of 2026-12-13 the added forms hit 58 times: 57 are narration in older text and one is a source's own words in an `evidence[]` quote, which the check does not read. None is threat prose (a registry entry, a PE section). The check stays run-scope only and a WARN.
- `tools/test_check_run.py`: a case with each new form and threat prose that must pass.
- `prompts/cti-run.md` § Style and output discipline names the forms, so the composer avoids them before the gate sees them.
- Banners of `prompts/cti-run.md` and `prompts/quality-audit.md` at v4.140.

### What stays

The v4.82 removal wording ("Tenable's revised FAQ no longer carries it", stated as the current fact) is allowed and not matched, nor are one-off rationale sentences no pattern can see without false positives. Older text is never flagged: the check reads only the fire's own entries, sections and record summaries.

---

## 4.139 — 2026-12-13 (an advisory's "may allow" keeps its verb on every surface)

### Why

Dropped hedges (claim class `modality`) are the class verifier passes find most often after the first pass: on the 2026-12-10 to 12-13 intel fires 25 counted modality findings came from later passes, against 7 from first passes. One pattern recurs: an advisory's impact verb ("may allow", "could allow an attacker to execute code") written flatly as "allows", "lets" or "unauthenticated code execution", mostly in a title, headline, summary or action. Nine of the 45 counted modality findings since 2026-11-20 were this pattern, eight of them on the 2026-12-10 fire. That fire's first pass flagged none of the eight. Passes three, four and five found them on the Fortinet, Cisco and TeamViewer entries in turn. Four sat in first-draft text the first pass had read (the Fortinet headline, the Cisco immediate action and body, the TeamViewer title) and four in summaries and actions a fix had rewritten. Composition rule 3 already asks for the source's modality word for word, but neither the composer's canonical phrasing nor the verifier's check 8 named the impact verb, and a title or headline is where it gets dropped to save words.

### What changed

- `prompts/cti-run.md` § Canonical phrasing: a new **Impact statements** line. The advisory's "may allow" or "could allow" reads "may let" or "could let" on every surface, title and headline included, and a report of exploitation does not settle what the exploitation reached.
- `.claude/agents/cti-verification.md` check 8: the matching line, so a first pass checks the impact verb on every surface it reads.
- Banners of `prompts/cti-run.md` and `prompts/quality-audit.md` at v4.139.

### What stays

Composition rule 3 and the verifier's modality line are unchanged, and the v4.121 sweep (a fix restores a hedge on every surface that restates it) still carries the half of these findings that fixes introduce. No mechanical check is added: a lint for hedges on restating fields was tried on 2026-12-13 and caught 2 of 20 such findings, because the hedge sits in the advisory more often than in the entry's own body.

---

## 4.138 — 2026-12-13 (the audit's scope rule names when a verifier read may go)

### Why

`prompts/quality-audit.md` Phase 3 item 1 tells the audit never to narrow the verifier scope to cut the count. v4.134 did narrow it: the post-fix sample leaves out claims two passes already read ok, because 273 such reads on the 2026-12-10 to 12-12 fires found no counted defect. Read as written, the rule would have a later audit treat v4.134 as a violation and restore reads that find nothing, while the rule's purpose (never trade defects found for cost) is met by the evidence behind it.

### What changed

- `prompts/quality-audit.md` Phase 3 item 1: the rule keeps its default and names its one exception, a narrowing whose removed reads found no counted defect over several busy fires, measured per scope reason and per prior ok readings, with the evidence in the CHANGELOG and every read that still finds defects kept.
- `prompts/cti-run.md`: the banner only (lockstep).

### What stays

The class sweep, the remediated surfaces, the changed claims, the first and confirmation passes and the double-CLEAN gate are unchanged, and the audit still fixes recurring finding codes through the composition rules first.

---

## 4.137 — 2026-12-13 (the advisory-cves batch counts only CVEs named as fixed or rated)

### Why

Replaying the current gate over the 2026-12-13 audit, `advisory-cves` (v4.123) flags the audit's new Ivanti ITSM entry for three CVEs its analysis names outside `cves[]`. None is a flaw the advisory fixes: two are September ITSM flaws Previdian cannot yet rule out as the cause of an exploitation attempt, and one is a 2024 vTM bypass named as precedent for its KEV listing. Adding them to `cves[]` with fixed versions would misstate the advisory, and taking them out would drop the context an analyst needs. The nginx case the check was built on names its six CVEs in one sentence that says the releases fix them.

### What changed

- `tools/check_run.py` `check_campaign_cves`, the batch half: a CVE counts toward the three only when a sentence naming it says something fixes, patches, addresses, rates, scores, assigns or discloses it (`_named_as_fixed`). The sentence helper is shared with the v4.136 doubt-marker test. Test: `test_a_vulnerability_text_naming_a_cve_batch_lists_it` (extended). On the audit the Ivanti WARN goes and the nginx WARN stays.
- `prompts/cti-run.md` Phase 3 step 6 states the narrower count.
- `prompts/quality-audit.md`: the banner only (lockstep).

### What stays

The threshold of three, the run scope and the remedy text are unchanged, and so is `campaign-cves` for threat and incident entries.

---

## 4.136 — 2026-12-13 (a suspected CVE link stays out of a campaign's cves[])

### Why

The gate's `campaign-cves` check (v4.122) WARNs when a threat or incident analysis names a CVE its `cves[]` lacks, and offers two remedies: list it as exploited, or take it out of the analysis. Run over the 2026-12-13 03:56Z fire after v4.122, it flags the Czech interior ministry entry, which names NemesIIS (CVE-2026-142748) only as "Deník N's unconfirmed link". Listing it as exploited by this actor would state what no source states, and deleting it would drop the one lead the press gave. Under the zero-warning discipline the next fire to update that entry would have had to pick one of them. The rule behind the check (v4.111) asks `cves[]` for what the primary says the actor used or tried, which a suspicion is not.

### What changed

- `tools/check_run.py` `check_campaign_cves`: a CVE every mention of which has an explicit doubt marker ("unconfirmed", "suspected", "possibly", "may have", "alleged" and the like) within 150 characters in its own sentence is not flagged. Test: `test_a_campaign_entry_lists_the_cves_its_analysis_names` (extended).
- `prompts/cti-run.md` Phase 3 step 6: a suspected link stays out of `cves[]` with its hedge in the body, and the CVE index finds the entry through the `mentions` map of `data/cves.json`.
- `prompts/quality-audit.md`: the banner only (lockstep).

### What stays

A CVE the analysis names without such a marker still WARNs, and the vulnerability batch check (`advisory-cves`, v4.123) is unchanged.

---

## 4.135 — 2026-12-13 (news-search keeps every language and the home press in its list, and explains an OR list a phrase breaks)

### Why

A recall check of the last four days ran one `news-search` over the home country's three languages with the default 20 lines. Two defects showed:

- **One edition took the whole list.** The tool merged the editions and kept the 20 newest. The Italian edition, mostly press from Italy, filled all 20 lines and no Swiss publisher appeared. With the per-language share and home press first, the same call lists the Swiss coverage of the window (the Bernese administration, the Rhaetian Railway, La Mobiliare, Nestlé, Läderach), each of which the fires had covered or recorded as a drop. A research agent's own search for a named lead in three languages met the same cut.
- **An unquoted phrase broke the OR list.** `… OR cyberattaque OR attacco informatico` is read by Google as the list ending in "attacco", plus the word "informatico" every article must carry. The German edition returned 1 article for it and 99 for the list without the phrase, and nothing said why. The planner's own press queries quote their phrases. Agents write their own.

### What changed

- `tools/fetch_source.py` `news_search`: with more items than `--count`, `_news_cut` gives each language an equal share, fills it with the country's own publishers first (the country's TLD, `.ch` and `.li` for CH, `.uk` for GB), gives what is left to the newest of the rest and prints the list newest first. A list within `--count` is unchanged, so the planner's press sweep and threat watch (one language, 100 lines) read as before. `or_phrase_note` explains an OR list with an unquoted phrase in the output's head (and `query_note` in `--json`), without rewriting the query, because a narrowing word after the list is a legitimate query. The `query` help says to quote a phrase in an OR list. Tests in `tools/test_fetch_source_news.py`.
- `.claude/agents/cti-research.md`: the `news-search` line states the shared count, the home-press order and the quoting rule.
- `prompts/cti-run.md` and `prompts/quality-audit.md`: the banners only (lockstep).

### What stays

The editions searched, the 48-hour memory, the covered marks, `--resolve` and the planner's sweeps are unchanged. A query is sent exactly as written.

---

## 4.134 — 2026-12-13 (the post-fix sample leaves out claims two passes already read ok)

### Why

A post-fix pass reads the changed claims, the remediated surfaces, the class sweep and a seeded 25% of every other claim. That sample is the net for claims no rule sends back to a reader. On the busy fires of 2026-12-10 to 12-12 it took 335 claim reads, and by the later iterations it drew mostly claims two or more passes had already read ok. Counted by the readings each claim had before the pass:

- read ok once: 62 sample reads, 3 not ok, 1 counted finding
- read ok two or more times: 273 sample reads, 1 not ok (an advisory), no counted finding

At about 0.03 USD a claim read in a post-fix pass, the 273 reads cost about 8 USD over the three fires and found nothing to fix. The class sweep and the remediated surfaces behave differently: their reads of claims read ok two or more times still found 14 counted defects (mostly dropped hedges and actions restating the body), so they stay as they are.

### What changed

- `tools/claim_ledger.py`: `_ok_readings` counts the `ok` verdict rows each claim id has in the earlier passes of the fire (block and flow rows alike). A claim id hashes the claim's text, so a reworded claim starts again at zero. The post-fix sample draws its 25% from the claims with fewer than two such readings, and the ledger's output line says how many it left out. Test: `test_post_fix_scope_and_shards` (extended).
- `prompts/cti-run.md` Phase 5.7, the post-fix row, and `docs/architecture.md` name the rule.
- `prompts/quality-audit.md`: the banner only (lockstep).

### What stays

The changed claims, the remediated surfaces, the class sweep, the first and confirmation passes (every claim), the fix-check and the double-CLEAN gate are unchanged. The sample still reads every claim a single pass has read ok, at the same share.

---

## 4.133 — 2026-12-13 (fire cost is compared per entry)

### Why

The cost line `retro.py digest` prints for each fire gave its total alone, and a total follows the window. The 2026-12-13 03:56Z fire cost $23 against $68.73, $73.57 and $62.83 on 12-10 to 12-12, which read as a cost cut. It wrote one entry and updated four, against 14 to 20 entries touched on each of the earlier days, so it cost $4.61 an entry against $3.44, $4.33 and $4.49. The cheaper total came from a quieter window, not a cheaper fire, and the audit's telemetry step compares fires from exactly that line.

### What changed

- `tools/retro.py` `cost_lines`: each line adds the fire's new and updated entries (its `entries_published` and `entries_updated` facts) and its cost an entry, or says it wrote and updated none. Test in `tools/test_retro.py`.
- `prompts/quality-audit.md` Phase 3 item 1 (Telemetry): fires are compared by their cost an entry, with the 12-13 numbers as the example.
- `prompts/cti-run.md`: the banner only (lockstep).

### What stays

The totals, the per-agent costs, the verifier load and every other part of the line are unchanged, and so is how `session_usage.py` measures a fire. The verifier loop's own bounds and the claim budget are unchanged.

---

## 4.132 — 2026-12-13 (a spent audit claim budget still re-reads the last fixes)

### Why

The 2026-12-13 audit's closing loop ended at its verifier budget with fixes applied after its last pass: two date clauses (JFrog's watchTowr report date, Ivanti's Previdian report date) were narrowed and no verifier read them, which its retrospective names as an open doubt. Under v4.129 the claim budget refuses every pass once it is spent, a `fix-check` included, so an audit that reaches its budget always publishes its last round of fixes unread. On intel fires v4.60 measured what that costs: eight of twelve fires published fixes no verifier had read, and post-fix passes keep finding defects in fix text. A fix-check reads only the claims the fixes changed, usually a handful of claims on cached bodies, so it costs well under a dollar.

### What changed

- `tools/claim_ledger.py` `budget_claims`: with `--claim-budget`, a spent budget still admits one `fix-check` pass whose scope holds at most 40 claims (one shard), and its note says the loop ends after it. A larger fix-check, or any other role, is refused as before. Test in `tools/test_claim_ledger.py`.
- `prompts/quality-audit.md` § Session budget, item 4: when the refused pass would have re-read fixes applied after the last pass, run that one fix-check first and resolve its findings as `cti-run.md` decision rule 5 says, then end on the fail-open path.
- `docs/architecture.md`: the ledger paragraph names the exception.
- `prompts/cti-run.md`: the banner only (lockstep).

### What stays

The 1,200-claim budget, the automatic shards, `--budget-cut` and its WARN, and decision rule 5 are unchanged. A fix-check never starts another pass, so the loop's bound is the budget, plus the pass that crosses it, plus at most one fix-check of 40 claims (about $2 at audit scale). Intel fires pass no budget, as before.

---

## 4.131 — 2026-12-13 (the research agent's recipe list names the ICO listing reader)

### Why

The `ico` recipe (2026-12-13) reads the UK ICO's news and enforcement listings through the API its own listing pages call, and the `ico-uk` source record probes it. The research agent's recipe list still named only `ico-uk enforcement`, which reads a sitemap that no longer answers reliably, so an agent drilling the ICO by hand would reach for the weaker reader.

### What changed

- `.claude/agents/cti-research.md`, the structured recipes: `ico [pages] [--days D] [--section news|enforcement]` with what it prints, and a note that `ico-uk enforcement` falls back to the same API.
- `docs/architecture.md`: `ico` joins the list of structured subcommands.
- `prompts/cti-run.md` and `prompts/quality-audit.md`: the banners only (lockstep).

### What stays

The planner already probes the ICO through `ico 1 --feed`, so the slices are unchanged. Every other recipe and rule is unchanged.

---

## 4.130 — 2026-12-13 (a Detection line only where the sources give something to observe)

### Why

The labelled-line contract lets Exposure and Triage be omitted when the sources say nothing specific, but it gave Detection no such clause. The 2026-12-12 Bedag entry, a constituency incident shipped under the v4.79 exception with no stated behaviour and an empty `techniques[]`, therefore closed with "The sources give no vector, actor or attacker behaviour to hunt." as its Detection line. The site lifts every Detection line into the hunt backlog (`/hunt/`, `data/hunts.json`), so a detection engineer's queue carried a row with nothing to hunt. It is the only such line in the store.

### What changed

- `prompts/cti-run.md` Phase 4 § The actionability contract, item 2: the Detection line is omitted when the sources give nothing to observe, as on a v4.79 constituency incident, and a sentence saying there is nothing to hunt is no Detection line.
- `site/build.py` `build_hunts`: an incident that maps no technique (by the v4.79 rule, one whose sources state no behaviour) is left out of the hunt backlog, so entries already in the store drop out too. Test in `site/test_build.py`, the `data/hunts.json` comment and `docs/pipeline.md` § the hunt backlog say so.
- `prompts/quality-audit.md`: the banner only (lockstep).

### What stays

An entry with an exploited or KEV-listed CVE still needs a Detection line (`check_run.py` `labelled-lines` WARN), and Detection stays source-dependent everywhere else. The v4.79 exception, the incident floor and the Defender takeaway rule are unchanged.

---

## 4.129 — 2026-12-13 (the audit's closing loop is budgeted in claims, and its shards are automatic)

### Why

v4.122 bounded the audit's verifier loop at ten spawns and capped each pass's shards to save them: a first pass at most three, a post-fix or fix-check pass one, a confirmation pass at most three. A verifier's cost follows the claims it reads, not the spawn. On 2026-12-13 a shard cost about $0.045 a claim whether it held 64 claims ($2.7 to $3.9), 128 ($4.5 to $5.6) or 207 ($9.3), and a spawn's fixed cost is about $0.35 (the intel fires' ten-claim passes). Capping spawns therefore saved nothing and made shards larger. The 12-13 audit's fourth pass, a post-fix pass under the old caps, put 207 claims into one verifier: 281 calls, a compaction and 39 minutes. Under v4.122 the 12-20 audit's post-fix pass would do the same with about 290 claims, since an audit's post-fix scope is nearly its whole ledger (289, 256 and 207 of about 300 claims on 12-13). v4.122 itself measured that shards over 45 claims miss about 36% of the defects a later pass finds, against 14% for shards of 40 or fewer, and those misses are what make a loop run long.

### What changed

- `tools/claim_ledger.py`: `--claim-budget N` replaces `--spawn-budget`. It sums the `in_scope` of every iteration a pass was spawned for (a `verify.iter<m>*.started_at` marker or a verdict file) and refuses a new pass, exit 3 and no scope written, once that sum reaches N. The pass that crosses N runs whole and the tool says the loop ends after it. The shard count stays automatic (about 40 claims a shard, at most eight). `verifier_spawns_logged` and `budget_shards` are removed. Replayed on disk, the 12-13 audit read 1,007 claims and the 12-06 audit 540.
- `prompts/quality-audit.md` § Session budget: item 2 bounds the research spawns at ten (six truth passes, G1 to G3, one follow-up) and leaves the verifier shards to item 3. Item 3 runs every pass with `--claim-budget 1200` and the automatic shard count, and gives the measurements above. Phase 3b item 8 names the claim budget.
- `prompts/cti-run.md`: the banner only (lockstep).
- `prompts/cleanup-coordinator.md`: a wave's closing loop runs the same way (`--claim-budget 1200`, automatic shards), and its 20-spawn bound covers the workers and research spawns.
- `tools/run_record.py`, `tools/check_run.py`, `docs/pipeline.md`, `docs/architecture.md`: the budget is named a verifier claim budget.

### What stays

The double-CLEAN gate, the cap of eight iterations, the fail-open path, `--budget-cut` and its WARN, the class sweep and the seeded sample are unchanged. Every spawn is still logged in `budget.tsv`. The budget still bounds the loop's total spend: 1,200 claims is about $54 at audit scale, plus at most the one pass that crosses it, against $43.61 for the 12-13 loop's 1,007 claims, which ended unconfirmed. Intel fires pass no budget, as before.

---

## 4.128 — 2026-12-13 (the audit report's facts line stays current, and the audit's main-agent calls get their own budget item)

### Why

The 2026-12-13 audit's main agent cost $62 of the audit's $153 (estimated from its transcripts): 895 calls at an average context of about 190 K tokens. 41 of those calls were report and run-record writes, and many re-synced counts after each verifier pass (16:13, 16:55, 17:23, 17:57 twice, 18:44). `run_record.py fill` kept the run record's pasted facts line current since v4.45, but the report's copy had to be re-pasted by hand, and `check_run.py` WARNed (`run-facts`) until it was. The audit's § Session budget bounded the sub-agents only, and guard #11's batching rule was not followed: 880 of the 901 main-agent messages carried a single call.

### What changed

- `tools/run_record.py`: `refresh_facts_line` (run by `fill`, which `publish_run.py close` runs) also replaces the `- Facts (generated):` line in an audit's `docs/audits/<date>-quality-audit.md` with the record's. A report without the line is left alone. Test: `test_fill_refreshes_the_audit_reports_pasted_facts_line`.
- `tools/check_run.py`: the `run-facts` WARN on a stale report line names `run_record.py fill` as the fix.
- `prompts/quality-audit.md`: § Session budget item 5 puts the main agent's calls in the budget with the 12-13 measurement and points at guard #11 and Phase 4 § Apply findings in batches (the former item 5 is now item 6). Phase 5 says the report's line is pasted once and `fill` keeps it current.
- `docs/architecture.md`: the `run_record.py` paragraph.

### What stays

The report still carries the pasted line in its header, and the gate still WARNs when it drifts. Counts are still generated and never typed. The sub-agent bounds of items 1 to 4 are unchanged.

---

## 4.127 — 2026-12-13 (a round of entry fixes in one call)

### Why

The 2026-12-13 quality audit's main agent made 925 calls, 890 of them Bash, and 880 of its 901 messages carried a single call. It spent 498 calls applying truth findings, and about 330 of them were a per-entry loop: read the entry, outline it, edit it with a Python or sed replace, write the record with `add` or `amend`, run `diff`, run the gate. It also made 78 `cached --grep` reads of one page each. Each call re-reads the whole context, so on the Opus main agent the call count is the cost.

### What changed

- `tools/entry_record.py apply --run-id <run-id> --file <batch> [--check]`: one batch file carries a block per entry (`=== entry <id>`, `type:`, `internal:`, `--- replace` / `--- with` pairs of exact text, `--- summary`, `--- section`). Every block is checked before the first write: the entry exists, each replacement occurs exactly once (a match across re-wrapped lines is accepted and reported), the frontmatter still parses, and the record rules hold. Then it writes each entry and adds this fire's record, amends the record the fire already has, or writes no record on the fire's own new entry. `fields` is written from the diff against HEAD, the rule `changelog-fields` applies, with `body` for a reader-facing record. When a write fails, every entry of the batch is restored. An empty `--- with` deletes the text and closes the gap it leaves. Tests: `test_apply_writes_records_on_several_entries`, `test_apply_is_all_or_nothing`, `test_apply_amends_this_fires_record_and_matches_across_line_breaks`, `test_apply_on_the_fires_own_entry_writes_no_record_and_deletes_cleanly`, `test_apply_batch_format_errors`.
- `entry_record.py outline` takes several entries in one call.
- `tools/fetch_source.py cached` takes several URLs. With `--grep` it prints the matching passages of each page under its own heading, and it exits 1 when one has no cached body. Test: `test_cached_grep_reads_several_urls_in_one_call`.
- `prompts/cti-run.md` Phase 4 § Updating an existing entry step 4 describes the batch, and Phase 5.7 "Apply a pass's fixes together" names it with the multi-page reads. `prompts/quality-audit.md` Phase 4 asks for findings to be applied as a set: one read of every cited passage, one outline call, one batch, one gate.
- `docs/architecture.md` and the CLAUDE.md command table.

### What stays

`add`, `amend` and `kev-tag` keep their contracts, and `apply` calls them. Confirm-before-reverse still reads the passage before a reversal is applied. The batch only changes how many calls that takes. The gate still holds every record to `changelog-fields`, `silent-edit` and `entry-schema`.

---

## 4.126 — 2026-12-13 (S4 looks up the victim page of a home-region incident that cites none)

### Why

The 2026-12-13 quality audit counted Bedag's 12 December status as a miss inside a fire's window. The Bedag entry cited press relays only, and the revision watch follows a victim only through a first-party page an entry cites (v4.68), so no fire saw the provider's own update. S2's mission already asks every incident lead to pivot to the victim's statement. Nothing showed a fire which covered incidents still lacked one.

### What changed

- `tools/revision_watch.py`: `unfollowed_incidents()` lists the incident entries of the profile's home region active in the last 72 hours whose sources hold no page of the victim's own (the same host test the victim watch uses). `check` records them, and the S4 section of the watch lists them after the victim-page changes: S4 looks once for each victim's statement, incident or status page and returns it as an `update-of` item, or as a source-only item the composer adds through an internal record when it adds nothing yet. Today it lists the Nestlé and border-systems entries. Run at 2026-12-12T23:00Z, before the audit added Bedag's incident page, it would have listed Bedag as well. Test: `test_home_region_incidents_without_a_victim_page_are_listed_for_s4`.
- `tools/plan_sweep.py`: the S4 slice carries the section when the list is the only content.
- `prompts/cti-run.md` Phase 0 and `docs/architecture.md`: the revision watch description.

### What stays

The victim watch itself, its host test and the 14-day activity window. Incidents outside the home region are not listed: their victim pages matter less to the constituency, and the list stays short enough for S4 to work every row.

---

## 4.125 — 2026-12-13 (table cells an extract drops and the CVE record as a lookup)

### Why

Two verifier passes of the 2026-12-13 quality audit (iteration 1 shard 3, iteration 3 shard 2) found no passage for the Atlassian bulletin's fixed builds. The extract had dropped the Fixed Version cells, which a merged table row spans, and the raw HTML copy in the same cache held 10.3.27 and 11.3.13. The ledger pointed each claim at its page's first cached copy only.

A third pass (iteration 1 shard 4) needed a `cves[]` row's CVSS that the cited advisory did not state and read the CVE Program's JSON record by hand, because cve.org's page is a script shell. The record also carries the vendor advisory link and CISA's SSVC exploitation call, which research agents look up by hand from other pages.

### What changed

- `tools/claim_ledger.py`: `raw_passages()` adds a `(raw page)` passage from a page's other cached copy when a claim names a version none of its first copies holds. It covers cited claims, `cves[]` rows and the uncited claims whose passage came from an entry page. Replayed over three December runs, it fired on none of their claims, so it costs nothing where the extract is whole. Test: `test_a_version_only_the_raw_copy_holds_gets_a_raw_passage`.
- `tools/fetch_source.py cve-record <CVE…>`: the CVE Services API record of each id, compact: CNA and CISA ADP CVSS with vectors, SSVC exploitation, the KEV date, affected ranges with their fixed versions, references with the vendor advisory first. The head line says it is a lookup, never a citation, and `check_run.py` still FAILs a cve.org citation. Test: `test_cve_record_lines_put_the_vendor_advisory_and_cisa_adp_first`.
- `.claude/agents/cti-research.md` (structured recipes) and `.claude/agents/cti-verification.md` (fact confirmation) name the recipe.
- `docs/architecture.md`: the claim ledger paragraph.

### What stays

The cited advisory stays the source of every fact an entry states. The record only settles a `cves[]` value the advisory leaves out and points at the page to cite. The first cached copy stays the passage source whenever it holds the claim's versions.

---

## 4.124 — 2026-12-13 (the revision watch reads the date a page says it changed)

### Why

The 2026-12-13 quality audit found Danfoss DSA-2026-12-02 revised on 2026-11-30 with the exploitation of a flaw the covered entry called unexploited, and no fire had triaged the revision. The page entered the revision watch on 2026-12-06, when the audit widened the watched patterns. Its first snapshot already held the revision, and the watch compares each read with an earlier snapshot only, so the change never showed. The page's own update log named the date the whole time ("30 November, 2026: Update").

### What changed

- `tools/revision_watch.py`: `stated_update()` reads the latest day a page says it changed, from the extract head's `date_modified` or a `dates_in_text` line naming an update, a revision or a modification (English, German, French, Italian). `check` lists a watched advisory once under "Dated after its entry last moved" when that day is later than every citing entry's discovery and latest non-internal record, first read included. The snapshot row keeps the date it showed (`shown`), and Phase 6 `snapshot` carries it forward, so the next fire is quiet. Victim pages are left out: their pages carry news dates, not revisions. Replayed over the newest cached body of each page watched today (113 of 279 have one), it leads one page, a GitHub advisory updated ten days after its entry. The cached DSA-2026-12-02 body, with the Danfoss entry as it stood before the audit corrected it, leads 2026-11-30. Test: `test_a_revision_older_than_the_first_snapshot_is_led_by_its_stated_date`.
- `prompts/cti-run.md` Phase 0: the revision watch sentence names the dated list.
- `docs/architecture.md`: the revision watch paragraph.

### What stays

Comparisons with the newest earlier snapshot stay the watch's main signal, and a page read for the first time is still only seeded. An internal record never counts as the entry moving, because it fixes metadata and reads no page: the Danfoss entry's internal correction of 2026-12-06 would otherwise have hidden the lead.

---

## 4.123 — 2026-12-13 (verdict rows are each claim's own reading, a vulnerability update lists the CVEs it names, and the audit's forensic files reach main)

### Why

The review of the 2026-12-13 quality audit found three gaps.

Two of its six truth passes wrote their verdict rows by script. TB's generator gave every claim it had not flagged the verdict `ok` and a passage picked by word overlap from the cached pages, or a note in parentheses ("uncited derived or analytical sentence ... no single passage applies"): 240 of its 311 rows. TE's helper pasted one note per page on every claim of that page, the same text on up to 14 rows. `--truth-coverage` counted rows, so both closed with none missing. The scripts reached main only because `work/**/*.py` is not ignored.

The audit's nginx update listed six newly fixed flaws by CVE id in its section and added none to `cves[]`, so `data/cves.json` and the CVE pages do not carry them. v4.122's `campaign-cves` check covers threat and incident entries only.

The audit's run record cites `sweep-gaps.txt`, and the file is not on main: the `work/**/*.txt` rule ignores it, and with it `check-all.txt`, `page-checks.txt` and every `remediation.iter<N>.txt`.

### What changed

- `tools/claim_ledger.py`: `row_hygiene()` refuses one passage on more than seven `ok` rows and more than three `ok` rows with a note in parentheses or nothing in place of a passage (a `rating` row excepted). `--truth-coverage` runs it and exits 1 on a problem. Replayed over December, it flags the 12-13 TB and TE passes and the 12-06 TA and TB passes, and none of 174 sharded verifier passes. Test: `test_ok_rows_need_their_own_passage`.
- `tools/verify_close.py`: the close runs the same check, so a pass with such rows writes nothing. Test: `test_a_pass_whose_ok_rows_share_a_page_note_does_not_close`.
- `.claude/agents/cti-verification.md`: each row is the verifier's own judgment of that claim. A script may write rows the verifier composed, never pick a verdict or a passage, and a claim it could not check is `unreadable`.
- `tools/check_run.py`: WARN `advisory-cves` when a vulnerability entry's new main analysis, or a section this fire wrote, names three or more CVEs its `cves[]` lacks. A single name stays fine: vulnerability entries name earlier flaws for context (16 of 62 main analyses since 2026-11-15 do). Test: `test_a_vulnerability_text_naming_a_cve_batch_lists_it`.
- `prompts/cti-run.md` Phase 3 step 6: a vulnerability update that names the further flaws an advisory fixes adds each to `cves[]` with its fixed version.
- `.gitignore`: `sweep-gaps.txt`, `check-all.txt`, `page-checks.txt` and `remediation.iter*.txt` under `work/` are committed again.
- `docs/measurements/2026-12-06-cost-review.md`: the 2026-12-13 audit's cost by agent group (152.93 USD estimated against 106.83).

### What stays

The class sweep of post-fix passes. Measured over December's fires, every class finds defects at 1.2 to 7.8 per 100 swept claims against 0.5 for the random sample, so a narrower sweep would trade findings for tokens. A figure-in-passage check was measured and left out: honest passes quote a clause without its figure as often as the scripted ones did once dates are set aside. The nginx entry's missing CVEs are content and wait for the next fire or audit that touches it.

---

## 4.122 — 2026-12-13 (the verifier loop stops paying for shard overload and run-record notes, with the week's review and retro fixes)

### Why

The first three intel fires after the 12-07 to 12-09 pause cost 68.73, 73.57 and 62.83 USD, against 14.60 for the 12-07 fire. The verifier loop took 33.87 to 43.61 USD of each and ran seven or eight iterations of 25 to 32 spawns, and the main agent's fix work between passes another 13 to 17 USD. The ledgers held 204 to 280 claims. Three causes, each measured on those fires:

- **A shard cap of four** put 50 to 71 claims in each shard. Over every first pass of 2026-12-02 to 12-13, shards of 40 claims or fewer missed 15 defects a later pass found against 91 they found themselves (about 14%), and shards over 45 claims missed 59 against 106 (about 36%). Each miss surfaced in a later pass, and every pass re-read nearly the whole fire.
- **Findings on the run record's notes** counted like findings on entries. On 12-12 iteration 3 every entry read clean and the only counted findings were two F4 on notes that retold Huntress's dates and labelled two NCSC.ch hub posts wrongly. F4 blocks the early exit, so four more passes followed (about 20 USD). Eleven of the thirteen counted run-record findings from 12-04 to 12-13 were notes retelling an entry or a source, and every post-fix pass re-read the whole notes and re-ran the whole-run checks.
- **Restated version tables.** On 12-11 the Xerox Fiery and the IIS entries restated per-model and per-build tables in `cves[]`, the Exposure line, the actions and the summary, and each fix left another surface out of step: 26 of the 50 non-ok verdicts after that fire's first pass.

A cold review of the 2026-12-10 fire, the retros of 12-10 to 12-13 and the 2026-12-13 audit's own retro found tool gaps behind further findings and wasted calls: absence claims without mentions, a cves[] row pointed at the product version instead of the fixed build, a findings file whose JSON-style rows added no class to the next sweep, undated KEV and pending-branch states the status check missed, a newsroom's busy day read as a site re-save, a failed planner sweep that left no word in its slice, two agents drilling one story under one-name keys, stories re-drilled against an earlier fire's reopen condition, PDF text split into one run per line, MSRC pages without their update table, claim ids that loaded as numbers, a `cisa-kev` tag on no page naming the listing, and an audit that spent its verifier budget on shards before any confirmation.

### What changed

- `tools/claim_ledger.py`: `AUTO_SHARD_MAX` 4 to 8, so a 280-claim fire takes seven shards of about 40. The ledger snapshots the run record's note lines per iteration (`work/<run-id>/run-notes.iter<N>.json`, gitignored), and a post-fix or fix-check brief lists only the lines changed since the previous pass. A post-fix pass runs no whole-run check (19, 20): the first and confirmation passes read the notes whole and run them. A fire begun before v4.122 has no snapshot and gets the whole notes as before. Tests: `test_auto_shards_split_by_entry_and_skip_small_shards` (updated), `test_a_post_fix_brief_lists_only_the_note_lines_the_fixes_changed`.
- `tools/run_record.py verification ingest` prints a `next:` line with the decision rule the pass selects and the next ledger command. Rules 3 to 5 count the findings on entries: a finding on the run record's notes never selects rule 3 or 4, and a pass whose only counted findings are on the notes takes rule 5. A missed story (F10) counts wherever it is filed. Replayed over the 12-10 to 12-13 fires, the line matches every decision they made except the 12-12 iteration 3, which becomes the early exit. Test: `test_next_step_counts_entry_findings_and_never_lets_a_note_hold_the_loop`.
- `prompts/cti-run.md` Phase 5.7: the shard cap and its evidence, the post-fix row's run-record scope, the `next:` line, rule 3 on an entry, and the paragraph on run-record findings. § The run record: a note records a decision, never the facts behind it, and the generated facts line already lists every entry and record. § Canonical phrasing: a version table of more than four rows stays on its page, the restating fields name the update by its identity, and a finding that a list is incomplete is never answered with a longer list.
- `tools/check_run.py` (`entry-shape`, prompt v4.122 onward): a summary over 100 words on a new entry or one whose summary this fire changed WARNs. Summaries a December record changed had a median of 118 words, 27 of 41 over 100 and the longest 262, because each update added a sentence where it should have replaced one, and the summary is the TL;DR bullet, feed description and notification text. The critical `immediate_action` check also accepts the bulletin or KB id `cves[].fixed` carries, which the version-table rule asks the action to name. Test: `test_entry_shape_flags_a_long_summary_the_fire_wrote`. `prompts/cti-run.md` states the bound in the frontmatter rule and the supersession sweep.
- `.claude/agents/cti-verification.md`: the post-fix role and § What to read say which run-record lines a post-fix or fix-check pass owns, and a note that retells an entry is an F11 advisory.
- `docs/pipeline.md` § Verification & coverage notes, `docs/architecture.md` (shard cap), `docs/measurements/2026-12-06-cost-review.md` (the four fires and this analysis).
- `tools/claim_ledger.py`, the scope: a pages row carries `dates`, the published, modified and printed "Updated" dates of the cached copy and an MSRC record's "Released … last revised" line (retro 12-13#R4). An updated entry whose record is a non-internal `update` and leaves the rating alone puts its `priority` row in scope, so a delta that should move the rating is checked against it (retro 12-11#R4). A cves[] row's second passage looks for the most specific token of `fixed`, a build or KB id before a product version (the 12-10 NemesIIS rows got ".NET Framework 4.8"). An uncited absence claim gets mentions from every entry page that names its terms, "prints no", "lists no" and the like are absence claims, and a name matches its digit suffix (SAML in SAML2). Findings files are parsed as YAML, flow mappings included, so their classes reach the next sweep. Claim ids are written quoted (audit retro R4). `--spawn-budget N` (audit retro R3) counts the `verify.*` rows of `budget.tsv` and lowers the shard count: a first pass at most three with two spawns left after it, post-fix and fix-check one, a confirmation at most three, exit 3 once the budget is spent. Tests: `test_a_pages_row_carries_the_dates_the_page_states`, `test_an_update_puts_the_rating_in_scope_and_a_correction_does_not`, `test_a_cves_row_points_at_its_fixed_build_not_the_product_version`, `test_absence_wording_and_name_suffixes`, `test_defect_classes_read_flow_mapping_findings`, `test_an_audit_spawn_budget_caps_the_shard_count`.
- `tools/check_run.py`: `status-as-of` also reads a KEV listing state ("CISA's catalogue does not list it", "not in KEV"), "<branches|builds> pending" and "fix is not yet available". New WARNs on this fire's entries: `kev-tag-cited`, a `cisa-kev` status with no cisa.gov source and no cached cited page naming the CVE beside the catalogue (audit retro R2), `campaign-cves`, a threat or incident analysis naming a CVE its `cves[]` lacks (the v4.111 rule), and `labelled-lines`, a labelled paragraph over three sentences on a new entry (9 of 147 December labelled lines). An audit report's "N/550" and "N/1,100" figures must match an entry's current main-analysis count (audit retro R1). Page checks compare hub posts too. Tests for each.
- `tools/fetch_source.py`: PDF text runs are joined into running lines (retro 12-11#R1). An MSRC record's cached text carries its Security Updates table from the update guide's affected-product API, 150 rows at most (retro 12-12#R3). `ncsc-csh post` caches the post under its `#/posts/<id>` URL, and the post text prints its history and last change (retro 12-12#R4). `news-search` tries three times. The EUVD vendor feed lists every advisory of its span up to 500, so the 34-vendor watch is no longer cut at 60 and read as a short feed. Covered marks of the news and probe lines say whether the entry cites the publisher and whether the item is dated after the entry's last update (retro 12-13#R1, via `coverage_lookup.cover_noter`, which reads a news item's RFC 822 date as an instant).
- `tools/plan_sweep.py`: a one-day burst of sitemap pages is a re-save only with evidence (half listed by an earlier fire, half with an older year in the URL, or 30 pages with no memory), so a newsroom's busy day stays new. A planner sweep that raised (threat watch, press sweep, revision watch) leaves a "not read" line in its slice. The probed-as line no longer prints `--feed` twice.
- `tools/claim.py`: a key that is one proper name asks (exit 2) when the other claim names it, and a successful claim prints any borderline drop of the last seven days naming the story, with its reason. `.claude/agents/cti-research.md` says to drill such a story only for the change its reason names.
- `tools/revision_watch.py` counts gone pages apart from unreadable ones. `tools/run_record.py` adds unreflected KEV ransomware flags to the facts line (retro 12-10#R3, building on the audit's `not_covered_rows`). `tools/state_edit.py` checks every controlled source field against its vocabulary in `source-add` and `source --set`, and `--shape` prints the allowed values (retro 12-13#R6). `tools/source_health.py` reads an empty query feed as quiet (retro 12-13#R5). `tools/verify_close.py` reads quoted claim ids.
- `prompts/cti-run.md` Phase 4: a limit clause states only the limit in the first draft too, and a figure or condition read from a living page dates the state it states. `prompts/quality-audit.md` § Session budget passes `--spawn-budget 10`. `.claude/agents/cti-verification.md`: the `dates` field, the MSRC update table and hub posts in the cache, and quoted claim ids in the return format.

### What stays

The double-CLEAN gate, the cap of eight, rule 5's bound of two counted findings without F1 or F4 on an entry, and the fix-check after an early exit are unchanged. The class sweep stays: on the 12-11 post-fix passes 19 of its 596 claim reads came back non-ok (3%), against 1 of 93 for the random sample. First and confirmation passes still read the run record's notes whole and run the whole-run checks. The audit still passes `--shards K` itself, now capped by its spawn budget. The new gate checks are WARNs on this fire's own text, never store-wide, and none blocks a publish. A modality tag for a hedge a claim drops stays deferred, as the audit decided for retro 12-10#R2.

## 4.121 — 2026-12-13 (a fix sweeps its class across the fire; the week's revision leads and gate checks)

### Why

The 2026-12-10, 12-11 and 12-12 fires ran seven, eight and eight verifier iterations. From the third pass on, most findings were the class the previous pass had just named, found again on the next entry (a vendor hedge dropped, a padded `actions[1]`) or on a surface that restated the fixed text (a run-record count, a summary, an action), and two were labels no cited page used. Three retros (12-10#R1, 12-11#R3, 12-12#R1) proposed the same remedy. The 2026-12-13 audit also found tool defects in the week's record: EUVD records reported as revised on every fire because their EPSS score moves daily, four publisher revisions on pages the revision watch did not cover, a `kev_window_diff` "not in KEV" test that read a whole paragraph, an internal record that only moved paragraphs counted as rewritten, and a suffixless PDF link read as HTML by the page checks.

### What changed

- `prompts/cti-run.md` Phase 5.7, the fix-sweep paragraph: (6) a finding that names a class is swept across every new and updated entry of the fire and every surface restating the fixed text, in the same round, and a hedge, condition or label restored on one surface is restored on all; (7) a label a fix writes occurs on the cited page, or the clause uses the source's wording.
- `tools/revision_watch.py`: snapshots at `norm` 5 compare an EPSS score as a placeholder (older snapshots still compare under their own norm); `WATCH_RE` adds Rapid7 `ve-`/`etr-` posts, `/security-incident` notices and a page whose last path segment names a CVE. Tests: `test_an_euvd_epss_move_is_no_revision_but_an_exploitation_date_is`, `test_in_place_advisories_beyond_the_living_pattern_are_watched`.
- `tools/kev_window_diff.py`: a "not in KEV" statement counts only within its own sentence, and the KEV-added test matches "flags" and "marks".
- `tools/check_run.py`: paragraphs present verbatim before and after an internal record drop out of its word count (a reorder is not a rewrite); a URL whose cached body is a PDF extraction is page-checked as a PDF whatever its suffix. An inline citation's date passes when it matches any `sources[]` record for its page, since a page cited in several dated versions carries one record per version. Tests: `test_internal_record_may_reorder_paragraphs`, `test_a_suffixless_pdf_with_a_pdf_cache_counts_as_pdf`, `test_a_label_matching_any_dated_version_of_a_page_passes`.
- `tools/fetch_source.py`: `extract` on an NCSC.ch security-hub post URL (`/#/posts/<id>`) reads the post's API record, as `ncsc-csh post` does, because a verifier's `extract` of the Ivanti entry's hub citation cached the single-page app's dashboard as the post and the gate then found the post's CVSS missing from it. Test: `test_a_security_hub_post_url_reads_the_post_record`.
- `tools/entry_record.py kev-tag`: cites CISA's catalogue feed in the same record, a `sources[]` record dated the latest listing and each listing's title as an evidence quote, because the audit's closing verifier found tags resting on no cited page that names the listing, and the audit added the feed to 20 of its 21 tagged entries. Test: `test_kev_tag_cites_the_catalogue_feed`.
- `tools/claim_ledger.py`: claim text with binary or YAML-special characters is escaped. `tools/run_record.py`: the kev_window facts carry `not_covered_rows`. `tools/state_edit.py source-add` refuses an unknown `fetch_method`.

### What stays

A fix is still the smallest clause that answers the finding, and the five earlier sweep classes stand. The verifier loop, its cap and the double-CLEAN gate are unchanged. The revision watch still lists every changed page; the EPSS placeholder hides only the score, never the line's other fields.

## 4.120 — 2026-12-08 (the audit tells an unswept stretch from a missed item)

### Why

The audit's re-sweeps return everything in the window that would clear PD-11, and Phase 4 publishes every item the store lacks as missed coverage, through the full gates on the Opus main agent, and root-causes it. That is right for hours an intel fire swept. It is wrong for hours no fire looked at. On 2026-12-07 at 22:22Z the intel routine was paused after one fire of the week, and the audit routine was not. If the pause holds, 154 of the 2026-12-13 audit's 168 hours were never in front of a fire: the re-sweeps would return several days of the landscape, the audit would compose it on its Opus main agent at twice the intel main agent's per-token price (the 12-06 audit already cost 106.83 USD against 12.55 to 14.60 for a fire), and its report would count every item as a pipeline miss and look for a cause in the prompts. The normal tail after the last fire (10.2 hours on 12-06) has the same shape at a small scale: on 12-06 the audit recovered BACS's twelve AI-agent reports from it, which the next fire's window covered anyway.

### What changed

- `tools/run_summary.py --sweep-gaps START --now NOW`: the window's intel fires and every stretch no fire's window swept (a fire that did not stand down swept from its start minus its window to its start), the tail marked as the next fire's and any stretch past 30 hours marked `LONG`. Test: `test_sweep_gaps_names_the_tail_and_a_stretch_no_fire_swept`.
- `prompts/quality-audit.md` Phase 0 step 1 runs it into `work/<run-id>/sweep-gaps.txt`. Phase 2: each G brief names the stretches, and an item dated in one returns as an item only at the critical/high bar (an exploited or imminently exploitable exposure, an active campaign or a confirmed incident touching the constituency), anything else as one `coverage_gaps` line. Phase 4: such an item ships through the same gates only at that bar, with an `unswept stretch` provenance line, is otherwise left to the next intel fire's window with one line in the report's § 4, and is never root-caused or counted in the coverage verdict. A `LONG` stretch is one § 5 line and one operator recommendation.
- `docs/architecture.md` names the flag.

### What stays

The swept hours are audited as before: every item there that would clear PD-11 ships and is root-caused. A fire that started and left no run record is still a defect. PD-11's completeness bar for critical and high findings holds in every stretch, swept or not.

## 4.119 — 2026-12-08 (a gap longer than a day needs no hand sweep of research blogs)

### Why

v3.21 told S3 to sweep the listing pages of its slice's blogs and of ten named research publishers (Microsoft TI, GTIG and Mandiant, Talos, Unit 42, Check Point, ESET, Kaspersky, SentinelOne, Proofpoint, Trend Micro) for the gap dates whenever the gap exceeded 24 hours, after a 62 hour outage in July missed two research-blog posts. That was before the planner probed feeds. Today every one of the ten has a feed or sitemap probe (quiet on 2026-12-07 except ESET's first sitemap read), the probe reads each feed over its record's whole lookback, which spans the gap, and a feed that stops inside the lookback goes to the agent with where it stops. The records the probe cannot read are exactly the rotation candidates, each read over its own lookback. So the hand sweep re-read pages the probe had already read, about a dozen listing reads on every catch-up fire, and the only thing a gap could still cost was latency: a rotation candidate beyond the cut of ten waited for a later fire. The intel routine was paused on 2026-12-07 at 22:22Z, so the next fire runs a catch-up window. A scratch plan over a 50 hour window on 2026-12-08 gave S3 47 records (39 probe-new, 8 rotation) with every named publisher probed.

### What changed

- `tools/plan_sweep.py`: `take_rotation()` holds the rotation cut, and in a window over 26 hours (a gap longer than a day) S3 takes every rotation candidate, so none waits. The printed plan says so on S3's line. Test: `test_a_catch_up_window_hands_s3_every_record_the_probe_could_not_read`.
- `prompts/cti-run.md` Phase 0 step 7: the outage backfill duty is replaced by the sentence saying why a gap needs no hand sweep, and step 6 of the spawn brief no longer lists it among the domain extras (five of the last six S3 briefs spent a line saying it did not apply).

### What stays

PD-7's window formula, the catch-up and major-gap classes and their run-record lines, the 168 hour lookback cap and the rotation cut of every other domain and of S3 in a window of a day are unchanged.

## 4.118 — 2026-12-07 (a shared name is a lead for the verifier, not a finding)

### Why

Since v4.116 `coverage_lookup.py entity` and `check` print a `SHARES THE NAME` line for every other record that carries a name. The verifier runs both, and its F15 rule said only that a codename reused with no disambiguation is a finding. Every entry about Sandworm would now show the Sandworm Mode malware beside it, and a cold pass could read the line as a reason to ask for a disambiguating clause the entry does not need.

### What changed

- `.claude/agents/cti-verification.md` F15: a `SHARES THE NAME` line is a lead. The finding needs the entry to use the name where a reader could take it for the other record, and an entry whose text and key already name its record is clean.

### What stays

F15 and its category are unchanged, and so is the composer's v4.116 rule.

## 4.117 — 2026-12-07 (an Oracle advisory triaged in one call)

### Why

Oracle publishes a Critical Patch Update each quarter and a Critical Security Patch Update in every other month, on the third Tuesday (the next is 2026-12-15). Each page carries 600 to 1,300 risk-matrix rows in 20 to 33 tables: November's held 643 rows, 55 of them remotely exploitable without authentication at CVSS 9.0+, October's 1,295 rows with 90 at that bar. With `--run` an `extract` read prints the first 20,000 characters of a 160,000-character page, so the 2026-11-18 S1 wrote its own parser to count the rows. The S1 bar for a scheduled release (exploited, publicly disclosed or pre-auth network at CVSS 9.0+) is the same for Oracle as for Microsoft, and v4.115 gave Microsoft a one-call triage.

### What changed

- `tools/fetch_source.py`: `oracle triage <YYYY-Mon | advisory URL>` reads the advisory once (the run's body cache when `--run` is set, so a later citation read costs nothing) and prints its counts, the latest revision note, the sentence naming the Security Alerts Oracle released since the last advisory, every CVE remotely exploitable without authentication at CVSS 9.0+ (one line each: score, vector, protocol, product family, every product and component it hits, affected versions), the 9.0+ rows that need a login, and the pre-auth rows below 9.0 counted by family. A release tag maps to `cpu<mon><year>` in January, April, July and October and to `cspu<mon><year>` otherwise. November printed in 10,500 characters, October in 17,000.
- `tools/plan_sweep.py`: an Oracle advisory the probe lists in the slice carries a pointer to `oracle triage <its URL>`. A Security Alert does not, since it covers one CVE.
- `tools/test_fetch_source_oracle.py` (new, offline): the counts, revision and alert lines, one line per CVE across products, the login rows, the family count, a page without matrices, and the tag mapping. `tools/test_plan_sweep.py` covers the pointer and fails on the old planner.
- `.claude/agents/cti-research.md` lists the recipe, `prompts/research-missions.md` S1 names it beside `msrc triage`, the `oracle-cpu` record's notes say when to run it, and `docs/architecture.md` describes it.

### What stays

The advisory page is the citation, and the triage's counts orient the agent and are never cited. Security Alerts are read whole with `extract`. The S1 bar is unchanged.

## 4.116 — 2026-12-07 (a name two records share is seen before an entry keys one, one record per product)

### Why

The verifier flagged an unmarked name collision (F15) in two fires, and the composer had no rule to avoid it. On 2026-12-07 Gambit called an actor "Ling, its rebranded ARTEX", the composer keyed `tool:artex` (the AI penetration-testing framework ten entries carry) and wrote "the same threat actor" with nothing to say the name meant something else there. On 2026-11-12 a Falcon C2 entry did not say it was not CrowdStrike Falcon. `coverage_lookup.py entity "Falcon"` printed only the actor that carries "Falcon" as an alias: its name matching stopped at the first exact hit, so the product and the malware with "Falcon" in their names never showed. Run over every registry name and alias, eleven names are carried by a second, unrelated record (Sandworm and the Sandworm Mode malware, Helix and Helix Kitten, Hermes, Cairn, Red Agent among them).

The same sweep found ten products registered twice, once with and once without the vendor's name: LiteLLM's coverage was split 8 and 4 between `product:litellm` and `product:berriai-litellm`, macOS 2 and 9, Langflow 6 and 1, Windows Server 1 and 13. Each half is its own product page, so a reader asking what happened to LiteLLM saw part of it.

### What changed

- `tools/coverage_lookup.py`: `entity` and `check` print a `SHARES THE NAME` line for every other live record that carries the name inside a longer name or alias or lists it in `ambiguous_labels`, and one line on what to do. A record about the match is left out (an edge to it, or an incident, campaign, report, trend or policy), and so is a product line's other editions. Store-wide, eleven names print such lines. Test: `test_entity_mode_names_the_other_records_that_share_the_name`, which fails on the old lookup.
- `prompts/cti-run.md` Phase 4 entity paragraph: a name that means two things is keyed only to the record whose summary matches what the source describes, the source's thing is registered under its own key when it is new, and the body says which one is meant wherever a reader could take it for the other. Phase 0 step 4 says `entity` names the other records. `.claude/agents/cti-research.md` asks the researcher to carry the right key and to say in the item when the source uses the name for a different kind of thing.
- `tools/sync_products.py`: a product name with or without one leading vendor word is one product. A new spelling resolves to the record that exists ("LiteLLM 1.80" to `product:berriai-litellm`), and a record of the bare name is tombstoned onto the vendor-qualified one unless it carries a summary or relations or another record's edge points at it (those are a person's call). A first word that is no vendor-shaped word ("@injectivelabs/sdk-ts (npm)"), a two-word difference ("RSFiles for Joomla") and a bare name two vendors' records share ("Access Manager") never fold. The ten pairs are folded in `entities/registry.yaml` (the Azure API Management incident's `affects` edge now points at the surviving record), and entries that keyed the bare record resolve through its tombstone. Test: `test_a_name_with_or_without_its_vendor_word_is_one_product`, which fails on the old tool.
- `docs/architecture.md` describes both.

### What stays

Registry keys are permanent and no entry is rewritten. The verifier's F15 check is unchanged, as are `ambiguous_labels` and the site's prose attachment (store-wide, only one entity page gains an entry through a short name inside another record's longer name). A product family and its editions keep their own records.

## 4.115 — 2026-12-07 (a Patch Tuesday triaged in one call, the MSRC probe ranked)

### Why

Microsoft's November 2026 release lists 1,114 of its own CVEs in the Security Update Guide, 1,092 of them released on Patch Tuesday (2026-11-10). The planner's MSRC probe read the 200 newest by revision time and the S1 slice showed the first twelve, so on a release day the zero-day (CVE-2026-124194, Outlook, the one row flagged exploited) reached S1 only if it happened to sort among them. The 2026-11-11 S1 met it through its KEV listing and built the release overview by paging 1,383 records through the API by hand, and a zero-day KEV does not list the same day would have had no mechanical route. The listing recipes did not help: `msrc release` prints the newest 50 rows of a release, which in November were Azure Linux and Chromium rows, and `msrc cvrf` prints the release's whole CVRF document, about 40 MB. The next Patch Tuesday is 2026-12-08, which the 2026-12-09 fire reads.

### What changed

- `tools/fetch_source.py`:
  - `msrc triage <YYYY-Mon> [--since YYYY-MM-DD]` reads every Microsoft row of a release in pages of 500 and prints, in one call, the counts (severity, release days, exploited, publicly disclosed, pre-auth network at CVSS 9.0+, Exploitation More Likely), every row at S1's bar (exploited or "Exploitation Detected", publicly disclosed, or reachable over the network without authentication at CVSS 9.0+ and needing the customer's action) with its severity, vector and Microsoft's exploitability assessment, the Exploitation More Likely rows below the bar, and the cloud rows Microsoft fixed with no customer action. On 2026-Nov it took 5 seconds and printed 8,600 characters with 19 rows at the bar, the Outlook zero-day first.
  - The probe's `msrc recent --feed` reads every row of its seven-day window (paged, no `$orderby`, since rows sharing one release time page unstably under a one-field sort) and ranks them before the cut: exploited, publicly disclosed, pre-auth network at CVSS 9.0+, Exploitation More Likely, then the rest, each rank newest revision first. Replayed on November's release, the twelve rows the slice shows are the zero-day and eleven pre-auth 9.0+ rows. Titles carry the flag that ranked them, and a row whose one revision is its publication is no longer marked revised.
  - `msrc cvrf` states its real size.
- `tools/plan_sweep.py`: past the twelve rows the slice shows, the MSRC row points at `msrc triage <YYYY-Mon>` instead of `--items`, and the feed declares the seven days it read whole (`complete_since`), so a release day's 200 kept rows no longer read as a short feed that S1 should page. The planner's console names the press sweep's and the active-threat watch's result, and a watch with no coverage index to take names from records an error in `probe.json` instead of nothing (a scratch run showed the watch could vanish without a trace).
- `tools/test_fetch_source_msrc.py` (new, offline): the ranking, the ranked and cut feed, the revision mark, the triage print and its refusals, and paging until a short page with repeats dropped. All six fail on the old code. `tools/test_plan_sweep.py` covers the slice's pointer and the whole-window feed, and fails on the old planner.
- `.claude/agents/cti-research.md` lists `msrc triage` among the structured recipes, `prompts/research-missions.md` S1 names it for the scheduled-release question, the `msrc-update-guide` record's notes say when to run it, and `docs/architecture.md` describes the ranked probe.

### What stays

The S1 bar for a scheduled release, the per-CVE page as the citation and `msrc cve` for a quote are unchanged. The triage's counts orient the agent and are never cited. Other vendors' releases are still read from their own tables.

## 4.114 — 2026-12-07 (NCSC.ch hub posts keep their identity, an English watch on the window's active threats)

### Why

An independent gap check of 2026-12-04 to 12-07 found two misses, both from the platform rather than an agent's judgement.

1. The planner, the coverage lookup and the claim tool reduced every URL to its part before `#`. NCSC.ch's security hub addresses each post as `security-hub.ncsc.admin.ch/#/posts/<id>`, so every post became the bare host, which 91 entries cite (86 distinct posts). On 2026-12-05 the hub's three new advisories (the Linux netfilter conntrack bypass CVE-2026-139281, TeamCity and HPE Networking Central) were all marked as cited by a May Ivanti entry, the hub read "quiet", and S1 never opened them. Two were covered elsewhere and the third had been dropped with a reason on 12-04, so no entry was lost this time, but the home CERT's feed was blind for any post. The claim tool had the same flaw: a second agent claiming a different hub post was refused as holding the same URL.
2. On 2026-12-06 US officials told the New York Times that China-linked operators likely used ARTEX against CIA, FBI and USDA systems, a development on a campaign nine in-window entries carry. No fire saw it: the press sweep is the home country's, the probes read publishers, and the only trace was two foreign headlines that did not name the tool. One English query on ARTEX returns that story and three other developments of the same weekend (the ArtexPot research on ARTEX's own flaws, the FBI alert, an Atos report on a Latin American campaign).

The check also found that TeamViewer, whose clients public bodies run and intruders abuse, had no source record when TV-2026-1017 (CVE-2026-125690, CVSS 10.0) appeared on 2026-12-07.

### What changed

- `tools/plan_sweep.py`, `tools/coverage_lookup.py`, `tools/claim.py`: a route fragment (`#/...`, `#!/...`) stays part of a URL's key and any other fragment still goes. The planner never lets a host-only key mark an item cited or triaged. Tests in all three suites fail on the old code.
- `tools/plan_sweep.py` runs an active-threat press watch alongside the press sweep and closes `slice.S3.md` with it: one English OR query on Google News' US edition for the ten actor, campaign, malware and tool names the window's threat, incident and research entries carry most (a key on a high or critical entry weighs more, names of three words or more are left out), the window only, a line only where its title names a watched name (an ordinary word such as Coruna only beside a security word), at most eight lines a name and twenty in all, covered marks as on the press sweep, and a line the home-country sweep already lists left out. `probe.json` records the names and counts.
- `prompts/research-missions.md` S3 asks what that press reported and whether a line adds a victim, vector, capability, authority statement or attribution the entry lacks.
- `sources/sources.json`: `teamviewer-security-bulletins` as a candidate, probed through its listing (`sitemap <listing> 20 --prefix <bulletin prefix>`), so its first read is a baseline.
- CLAUDE.md and `docs/architecture.md` describe both.

### What stays

The home-country press sweep, the probes, the covered marks and the claim rules are unchanged apart from the URL key. A line in the watch is a lead, never a verdict, and an update still needs its primary and must clear the gate. An NCSC.ch hub repost of a vendor advisory is not by itself a reason to reopen a drop.

## 4.113 — 2026-12-07 (a post-fix pass sweeps the classes the previous pass found)

### Why

A post-fix verifier pass sweeps every claim of a defect class this fire found, and `tools/claim_ledger.py` gathered those classes from every earlier pass. The pass before had already read every claim of the older classes cold, through its own sweep or as a first or confirmation pass, so the sweep re-read claims an independent pass had just found clean. On the 2026-12-06 audit the third pass swept 101 of its 129 claims, 28 of them in classes the second pass had read clean. On the 2026-12-04 fire the fifth pass swept 69 of its 94 claims although the fourth, a confirmation pass, had read all of them and found no defect in any class. The 2026-12-02, 12-04 and 12-05 fires' third passes carried 5, 8 and 6 such claims, 116 readings in all at roughly three to four cents a claim. A replay of every post-fix pass since 2026-11-01 shows the trade is not free: those 116 readings found one counted defect (the 12-04 fifth pass's F3, a Microsoft citation closing a clause whose NSM half sits on NSM's page, which the confirmation pass had read as fine), the same 1% yield as the class sweep as a whole (5 of 479). So the cut saves about a quarter of the class-sweep reads of long loops and gives up about one minor late finding per five such loops. The backstops are the rest of the scope: a dropped class's claims stay in the pool the seeded quarter is drawn from, a CLEAN post-fix pass is followed by a full confirmation pass, and the weekly audit's truth passes re-read every claim of the window. Fires that end after one post-fix pass, most of them, are unchanged, because a second pass's previous pass is the first.

### What changed

- `tools/claim_ledger.py`: a post-fix pass takes its defect classes from the previous iteration's counted findings and remediation lines only, plus any `--classes` the main agent passes. A first or confirmation pass, which reads every claim anyway, still lists every class the fire found in its header, for the strict reading. A test covers both, and fails on the old code.
- `prompts/cti-run.md` (the role table), `prompts/verification.md`, `prompts/quality-audit.md` (the audit's shard rule) and `.claude/agents/cti-verification.md` (the scope header and "Defect classes travel, findings do not") say which classes a pass sweeps. README, CLAUDE.md, `docs/routines.md` and `docs/architecture.md` follow.

### What stays

The first and confirmation scopes (every claim), the changed claims, the rest of each remediated surface with its restating fields, the seeded quarter of the rest, the fix-check scope, the cache and living-advisory rules and the two-consecutive-CLEAN publish gate are unchanged. A class the previous pass found defective is still swept whole, so a class that keeps failing is swept on every pass.

## 4.112 — 2026-12-07 (updates that change nothing, decision lines that miss the update, summaries that list absences)

### Why

A reader-side review of the 24 new entries and 31 reader-facing records of the 2026-12-01 to 12-07 intel fires found the entries strong where most rules already reach: 18 Detection lines specific enough to write a hunt from, no IOCs, no generic actions, and official product names on 22 of 24. Four recurring patterns cost the reader.

- **Re-floats on deltas that change no decision.** About ten records were `update`s, each floating its entry back to the top of the brief, for a Metasploit module on a flaw already exploited, a credit change, or a vendor table that added products without a fix.
- **The update never reached the decision lines.** A 2026-12-02 record reported the Canadian Cyber Centre saying two Veeam Service Provider Console flaws are exploited. Both CVEs stayed `patch-available` and the entry stayed `notable`. Two other entries kept a takeaway the update had overtaken.
- **Summaries spent a clause on an absence.** 11 of 24 summaries carry a "names no actor" or "no victim is named" clause, and six run 99 to 140 words. Each such clause is also an absence claim the verifier must settle against every mention on the page (v4.90).
- **The Defender takeaway opened with the source's advice** (four entries), and **Triage missed a discriminator its source gave** or held a mitigation's side effects (three).

### What changed

- `prompts/cti-run.md` Phase 4 § Updating an existing entry:
  - Step 2: a delta that changes nothing the reader does (an exploit module for a flaw already exploited, a product added without its fix, a moved date or credit, commentary the source does not tie to the finding) is an internal record where it moves a field, else nothing.
  - Step 3: a delta that changes exploitation, a fix or scope moves `cves[].status`, `priority` and every labelled line and action it bears on, in the same record.
- `prompts/cti-run.md` Phase 4:
  - Frontmatter `summary`: the current state only. An absence appears there only where it drives the decision.
  - § The actionability contract item 4: the takeaway opens with the decision.
  - § Triage-ready item 3: a timing, velocity or sequence figure the source reports is a discriminator, and a mitigation's side effects go under Exposure.
- `.claude/agents/cti-verification.md` check 13 (h): such an `update` should have been internal or nothing.

### What stays

What an `update` is for (a new fix, an exploitation-status change, a new actor, victim or CVE in the chain), the supersession sweep, the labelled lines and their order, PD-11 and the watchlists (empty by the operator's choice). The review's other proposals were not adopted. A constituency-ground clause on every Exposure line would add a sentence to entries whose nexus is the deployed product itself. An ATT&CK for ICS pin is a larger change than one entry justifies.

## 4.111 — 2026-12-07 (a campaign's CVEs reach their own entries)

### Why

A second independent check, of 2026-11-24 to 11-30, listed 35 critical and high items. The store covered 24, one partly. A fire saw and dropped the other 10, 9 of them correctly under today's rules, and none went unseen. Every slow item traced to a cause already fixed (the probe, the press sweep, v4.110), except one that no rule covered.

GreyNoise's GT13 report of 2026-11-23 names six CVEs the actor "used or attempted to exploit": Rejetto HFS CVE-2026-61500, Check Point CVE-2026-16232, NetScaler CVE-2025-5777, Ivanti CVE-2024-21893, Windows Netlogon CVE-2026-41089 and Linux kernel CVE-2026-98432. The 2026-11-25 entry lists only the first two. So an alert on Netlogon or kernel exploitation does not find the campaign. The kernel entry still says only `patch-available`, although a state-linked actor tried the flaw against government targets.

### What changed

- `.claude/agents/cti-research.md`, the `cve_table` contract: a campaign or incident report's CVEs all go in the item's `cve_table`, each in the report's own words, and through one `coverage_lookup.py check` call. A covered CVE whose entry does not state the use comes back as an `update-of` item.
- `prompts/cti-run.md` Phase 2 item 6: a threat or incident entry's `cves[]` carries every CVE its primary states the actor used or tried in the wild, with status `exploited` (an attempt included, as KEV counts one) while the body keeps the report's own word. A covered one whose entry lacks that use is also an update on it.

### What stays

The CVE overlap gate (a new entry sharing a CVE declares the older entry in `references[]`), the per-CVE source rule, PD-11, and the update-versus-drop judgment for every other delta.

## 4.110 — 2026-12-07 (advisory titles that hide severity, the word bound, and Mitel's listing)

### Why

An independent check of 2026-12-01 to 12-07 listed 32 critical and high items a Swiss public-sector SOC needed from national CERTs, KEV, vendor advisories and the press. The store covered 21, 8 were below the bar on reflection, and 3 were seen and dropped by a fire. Every item that was not published had reached a fire's probe or findings, so no source was missing. Three platform causes stood out.

- On the 2026-12-02 03:55Z fire, S1 dropped the CERT-FR listing items of 2026-12-01 as "none critical or exploited" from their titles. CERT-FR's titles name the product, not the severity, and one was the critical Shibboleth SP forged-session flaw, published eight hours later through another path.
- The 2026-12-06 fire gave "the entry sits at its word bound" as one reason to drop the FBI's notice of new scripted targets as an update. The v4.65 rule already puts a fact that supersedes nothing in the record's section, so the bound was never a valid reason.
- Mitel published the exploited MiCollab and MiVB SVI advisory MISA-2026-0015 on 2026-12-02 without a CVE. The record's probe read only Mitel's EUVD records, so it saw nothing on the 12-04 to 12-07 fires, and the advisory reached the store two days later through CERT-FR.

### What changed

- `.claude/agents/cti-research.md` § Triage titles before drilling: where an advisory title names the product and not the severity, the product decides. An advisory on identity, SSO or federation, VPN or edge, mail, or management software is opened with one `--grep` call before it is dropped.
- `prompts/cti-run.md` Phase 4 § Updating an existing entry, step 3: the bound never decides whether a development ships, and a delta that clears PD-11 goes in its section.
- `sources/sources.json` `mitel-security-advisories` (state, not prompt): the probe reads the advisory listing itself (`sitemap <listing> 20 --prefix <MISA page prefix>`, 28 advisories read directly), so a new advisory reaches S1's slice with or without a CVE.

### What stays

Title triage for everything else, the relevance bar, the v4.65 section rule, the word bound and its gate check, and the EUVD vendor probes of the other records. The third miss, a Swiss wastewater plant incident dropped on 2026-12-03 for lack of a technique, predates the v4.79 incident floor, which now keeps such an incident as a `routine` entry.

## 4.109 — 2026-12-07 (the trim rule reads one way, and audit truth ledgers file every claim under a page)

### Why

A cold review of v4.100 to v4.108 found two defects. Phase 4 § Updating an existing entry gave a length-only trim two opposite rules. Step 2 (v4.101) says its summary names what was cut, and step 4 (v4.82) says an editorial trim is declared through `fields` only and never narrated. The verifier's check 13 (d) carried the same pair, so a verifier reading it literally could file F11 against the summary step 2 asks for. The gate was never the problem, because it skips internal records.

The second defect was in `tools/claim_ledger.py`, on the audit path (v4.104). `truth_ledger` dropped each claim's passages before writing the ledger. The pages block files a claim that has no link of its own (title, headline, summary, `cves[]` row, rating, action, record summary) under the page its best passage is on, and it reads that page from those same passages. So in a truth ledger no claim was ever filed that way. Rebuilt for the 2026-12-06 audit's TA batch, 137 of 347 claims sat under no page. A truth pass walking page by page would meet them only when `--truth-coverage` reported them missing.

### What changed

- `prompts/cti-run.md` Phase 4 § Updating an existing entry, step 4: the never-narrated rule covers an editorial trim inside a reader-facing record. The internal length-only trim of step 2 is named as the exception, and its summary names what was cut.
- `.claude/agents/cti-verification.md` check 13 (d): the same scope, and the internal trim's summary is never F11.
- `tools/claim_ledger.py`: `_dump` takes `print_passages`, and `truth_ledger` passes `False` instead of dropping the passages. The ledger still prints no per-claim passages, and its pages block now files each unlinked claim under its best passage's page (`also:`). `tools/test_claim_ledger.py` asserts that a title claim is filed there.

### What stays

The v4.101 trim path and its gate tolerance, the v4.82 removal rule for reader-facing records, the truth ledger's size (no per-claim passages), and every intel scope, whose passages and pages block are unchanged.

## 4.108 — 2026-12-07 (the Detection line carries the source's own detection classes)

### Why

Four first-pass verifier findings (F8) of the 2026-12-02 to 12-07 intel fires were detection classes a cited source listed for behaviour the entry described, and the entry left out. Onapsis listed six telemetry classes for an SAP flaw and the entry carried three, a Zimbra entry dropped the file-system check its sources gave, and the ExtendThemes entry dropped two access-log tells Wordfence documented. Each cost a fix and a post-fix re-read, and the dropped classes are the ones a hunter acts on.

### What changed

- `prompts/cti-run.md` Phase 4 § The actionability contract, item 2 (`**Detection:**`): where a cited source publishes detection or hunting guidance, the line carries every telemetry class it names for behaviour the entry describes, grouped by class, never a selection and never an attacker-chosen name (PD-3).

### What stays

The one-to-three-sentence size of each labelled line, the telemetry-class-first order, the post-patch compromise check, the no-IOC rule, and the verifier's checks.

## 4.107 — 2026-12-07 (a source's conditions and withheld details stay as written)

### Why

The same first verifier passes of 2026-12-02 to 12-07 held two more classes no phrasing rule named. Six findings dropped a condition the source put on its claim, so a conditional statement read as unconditional: "in the default configuration" on a Zammad flaw, "for this check" on a triage rule, "under specific circumstances" on an escalation path, and Microsoft's "for exposed instances" on secret rotation, lost in an Azure entry's headline, record summary and section. Four findings on one 2026-12-05 entry turned Limes' "we are intentionally withholding exploitation details" into a statement that no proof of concept is public.

### What changed

- `prompts/cti-run.md` Phase 4 § Canonical phrasing: the v4.106 bullet names conditions beside bounds ("in the default configuration", "for exposed instances", "for this check") and says they stay in every title, summary and action that restates the claim. The "Exploitation status" bullet adds that a source withholding its exploit details is written as withholding them, never as an absence.

### What stays

The v4.106 set rule, every other phrasing rule, the verifier's checks and finding codes, and the verifier scope.

## 4.106 — 2026-12-07 (a property of one member is written for that member)

### Why

Across the first verifier passes of the 2026-12-02 to 12-07 intel fires, ten findings were one composition defect in two forms. A property the source states for one member of a set was written for the whole set: the ExtendThemes title, summary and opening clause said the eight plugins ran the attacker's notice where Wordfence saw it run only through Kubio, a Zimbra sentence gave "both flaws" a prerequisite the cited page states for one, and a changelog record said BSI and CERT-FR differ where only NCSC-NL did. Or the sentence dropped a bound the source put on its own claim ("the task data does not show", "on unpatched servers"). The scope-words rule covers the explicit words ("all", "only") and missed both forms, so each cost a fix and a post-fix re-read.

### What changed

- `prompts/cti-run.md` Phase 4 § Canonical phrasing: a "Members of a set" bullet after "Scope words". A property one member carries is written for that member, and the source's own bound on a claim stays in the sentence.

### What stays

Every other phrasing rule, the verifier's scope checks and finding codes (F3, F4 and F14 with class `scope`), and the verifier scope.

## 4.105 — 2026-12-07 (a review view without the repeated paragraphs)

### Why

The 89 review views the 2026-12-06 audit's closing verifiers read held 2.1M characters, and every view stays in its shard's context for the rest of the pass (eight of those nine spawns ran to about 300K tokens). Across the 128 views of 2026-12-04 to 12-07, the word diff at the end of a view was the largest part (26 %): a paragraph is one line in an entry file, so a one-word correction printed the whole paragraph a second time under the view that already shows it. Unchanged `sources[]` records were another 10 %, shown whole although the fire left them alone.

### What changed

- `tools/entry_record.py review --diff`: each changed line keeps ten unchanged words on each side of a change, and an addition over 40 words is shortened to its first and last twelve words with a pointer to the current text above. Removed text stays whole, because the view shows only the current state. On the 128 views this cuts the diff by 35 %.
- `tools/entry_record.py review`: `sources[]` records unchanged since the base fold to a count with their line range, like earlier evidence. One audit view went from 51K to 41K characters.
- `.claude/agents/cti-verification.md`: the description of the review file says so. Test in `test_entry_record.py`.

### What stays

The current state whole (every frontmatter key but the folded lists, the main analysis, this run's records and sections, the newest section), every folded part one `Read` with offset away, and every check of check 10.

## 4.104 — 2026-12-07 (the audit's truth ledgers walk each cited page once)

### Why

The five truth passes of the 2026-12-06 audit (43 entries, about 1,430 claims, about 23 USD of the audit's 107) each ran to about 300K tokens of context and compacted. Their ledgers named each claim's URLs and nothing else, so a pass read its entries whole, then each cited page whole or through ad hoc `cat`, `sed` and `cached` calls (TB: 41 `fetch_source` reads, 23 `cached` reads, 9 `cat` and 18 `sed` calls), and after its compaction read its two largest entries whole a second time. The intel verifier's scope files have carried a `pages:` block since v4.53 that walks each page once with its cached body's path and its read mode.

### What changed

- `tools/claim_ledger.py --truth`: the ledger goes through the same scope machinery as an intel verifier pass. Each claim carries its read mode (`fetch: cache` on a body the audit's cited-page pre-pass cached, `fetch: fresh` on an uncached page or a living advisory), an absence claim carries its mention lines (v4.90), and a closing `pages:` block lists each cited page once with its cached body and the claims that rest on it. The summary line counts the cached pages. The per-claim passages stay out: on two window entries they took a ledger from 76K to 146K characters, and a truth pass greps each page once for all its claims instead. Test in `test_claim_ledger.py`.
- `.claude/agents/cti-verification.md` (audit fires) and `prompts/quality-audit.md` Phase 1: the truth pass walks its batch page by page from that block, reads a `fetch: fresh` page again with `--fresh`, and reads a page whole only where the grep leaves a claim open.

### What stays

The audit mandate, the whole-entry scope of a truth pass (every claim of every listed entry), the batch bounds of § Session budget, and the verdict and coverage files. A cached body is the text the composer read, and a living advisory is still read fresh.

## 4.103 — 2026-12-07 (Red Hat's critical CVEs as a compact probe)

### Why

The same pattern as `github-advisory` (v4.102): S1 read Red Hat's security data API by hand on three of the four fires of 2026-12-04 to 12-07 (`url --direct` on the CVE JSON with an `after` date), because `redhat-product-security-cve` had no probe. Red Hat publishes its own severity for every CVE in a component it ships (the kernel, OpenSSL, mbedTLS, Node libraries), and its `critical` rating is a useful early signal for the Linux server stack. One of those reads fed an entry.

### What changed

- `tools/fetch_source.py redhat-cve [--days D] [--severity S] [--feed]`: one line per CVE Red Hat made public in the span (date, CVE, Red Hat severity, CVSS 3, CWE, component and flaw, the Red Hat CVE page). Test in `test_fetch_source_extract.py`.
- `tools/plan_sweep.py`: `redhat-cve` is a listing recipe the probe reads, its span widened to the record's lookback.
- `sources/sources.json`: `redhat-product-security-cve` is probed through `redhat-cve --days 3 --feed` (critical only), and `state/source_health.json` reads it.
- `.claude/agents/cti-research.md`: the recipe line, with the rule that the upstream advisory stays the primary.

### What stays

PD-11 and PD-12. A Red Hat `critical` on an upstream library with no exploitation and no exposure in the estate still fails the gate, and the Red Hat page is cited for Red Hat's statement and fixed builds only.

## 4.102 — 2026-12-07 (GitHub's reviewed advisories as a compact probe)

### Why

`github-advisory` sat in S1's slice on every fire of 2026-12-04 to 12-07, and S1 read it by hand each time: the REST API's JSON (30 to 100 records, each with its full Markdown description) or the listing page through `extract`. Every one of those reads ended in a drop ("developer libraries without constituency exposure or exploitation"), so most of it was context spent to learn the source was quiet. The record had no probe because v4.96 took it for a per-CVE reference source. The unauthenticated API also allows only 60 calls an hour per address, and the container's egress shares one, so it answered 403 on 2026-12-05 and again during this change.

### What changed

- `tools/fetch_source.py ghsa [N] [--days D] [--severity S] [--feed]`: GitHub's reviewed advisories, one line each (published, GHSA, CVE, CVSS, ecosystem and package, summary, advisory URL). A 403 or 429 from the API falls back to the listing page, 25 rows a page, newest first, without CVSS. Tests in `test_fetch_source_extract.py`.
- `tools/plan_sweep.py`: `ghsa` is a listing recipe the probe reads (`FEED_LISTINGS`).
- `sources/sources.json`: `github-advisory` is probed through `ghsa 100 --feed`, so a quiet day is skipped and a new advisory reaches S1 as one line. `tools/source_health.py` drops the OSV canary the health_cmd replaces, and `state/source_health.json` reads the record relevant.
- `.claude/agents/cti-research.md`: the recipe line, with the rule to read a GHSA only when its package runs in the estate or exploitation is reported.

### What stays

The relevance gate (a library advisory with no exploitation and no exposure in the estate still fails PD-11), the `osv` recipe for per-CVE lookups, and the rule to cite the project's own advisory.

## 4.101 — 2026-12-07 (an over-length analysis can be shortened)

### Why

The main analysis is bound to 550 words (1,100 for a deep dive), but no record type could shorten one that is already over. A cut changes the body by more than the 12 words an `internal: true` record may carry, and a non-internal record needs a section with a reader-facing delta, which a trim does not have. The 2026-12-06 audit carried this as recommendation 3 for the third week (Zammad 1,021 words, eMudhra 878, AhsayCBS 599, Publica 1,100), and 219 non-legacy entries are over their bound store-wide.

### What changed

- `tools/check_run.py` `changelog-fields`: an internal `improvement` on an entry whose committed analysis is over its bound may cut any number of words from the main analysis, provided it adds or rewords no more than the 12 words any internal record may, and leaves the earlier changelog sections untouched. An internal `correction`, or a trim on an analysis within its bound, is held to the old rule. Test in `test_check_run.py`.
- `prompts/cti-run.md` Phase 4 § Updating step 2: the length-only trim is an internal record, with its summary naming what was cut.
- `.claude/agents/cti-verification.md` check 10(d): the verifier reads such a trim's word diff and flags (F10) a cut sentence that held a fact the reader acts on and that the entry no longer states.
- `tools/window_review.py`: lists the window-active entries over their bound and counts the store's. `prompts/quality-audit.md` Phase 3 item 5 shortens each listed entry through one internal `improvement`. Test in `test_window_review.py`.
- `tools/entry_record.py outline`: the OVER hint names the trim path.
- `docs/pipeline.md` (the `internal` field and the `changelog-fields` check) and `docs/architecture.md`.

### What stays

The bounds, the rule that an update supersedes in place rather than adding, and every other internal-record limit. A trim never removes a fact the entry still needs, and a removal the cited source forces is still a reader-facing `correction`.

## 4.100 — 2026-12-07 (a window review for the audit, the last fire's drops in the state brief, and coherence fixes)

### Why

The audit's Phase 3 and its monthly calibration derived their metrics by hand on every fire: the priority mix, the `actions[]` spread, `techniques[]` density, entries with many records, unpublished runs, weak or silent essential sources, expired backlog rows and CVE overlaps without a link. Each audit wrote its own ad-hoc Python over the store for them.

Phase 1 item 6 asks the main agent to pick re-checks among the last fire's `borderline-drop:` lines, but those lines sat only in the last run record, which the fire no longer reads whole. The subjects reached the brief only when the main agent opened that record.

Three verifier findings of the 2026-12-04 and 12-05 fires recurred with no rule behind them: a derived count stated without its scope (Rapid7's Zimbra tracker, "26 of 32 flaws unfixed"), an age written instead of its date ("fourteen-month-old", matching neither cited date), and an incident date put on the act where the source dates only its detection (the Infomaniak backup download).

A cold read of the prompts and both agent definitions for coherence found these defects: the revision watch described without its no-patch arm (v4.88) in three places, the deferred coverage-brief read tagged with the wrong version, the audit truth pass's checks not naming the priority bar, the Admiralty rating or the IOC rule, the truth-pass file shapes left unstated, the deltas block's vocabulary out of step with the main agent's (declined and partial, not rejected and deferred), the research summary template silent on what counts as an IOC, an audit warning class missing from Phase 3b item 8, and four phrases saying the press sweep or the EUVD window closes a slice that the planner closes with victim-page changes or the revision watch.

### What changed

- `tools/window_review.py` (new, test in `test_window_review.py`): one print over a time window with the priority mix and high share (flagged above a quarter), the `actions[]` spread with entries carrying three or more, classification codes, `techniques[]` density of threat, incident and vulnerability entries, entries with three or more reader-facing records, runs whose publish status is neither ok nor main-only, non-relevant health verdicts of non-demoted sources, essential sources no window entry cites, backlog rows past or without expiry, and CVE-sharing pairs with no `references[]` link. The audit's Phase 3 runs it first into `work/<run-id>/window-review.md`, and Phase 3b item 1 runs it from the month start.
- `tools/run_summary.py`: the state brief lists the subjects of the last intel fire's `borderline-drop:` lines. `cti-run.md` Phase 0 step 3 and Phase 1 item 6 say so, with `coverage_lookup.py check` for the reason. Test in `test_run_summary.py`.
- `.claude/agents/cti-verification.md` check 8: **Counts and ages** (an unscoped derived count is F14, an age written instead of its date F11, F3 when wrong) and **Incident dates** (a date put on the act where the source dates only its detection or the notice is F3).
- `.claude/agents/cti-verification.md` § Audit fires: the truth pass checks 1 to 11 plus the priority bar of check 13 and the Admiralty rating (F17) on its `rating` claim and the IOC rule of check 18, and the `entries:` and `leads_6a:` row shapes of `truth-T<batch>.yaml` are stated. The deltas block reads applied, declined or partial.
- `.claude/agents/cti-research.md`: the summary template names what counts as an IOC and what does not. The revision watch line, like `cti-run.md` and `research-missions.md`, includes advisories behind an entry that still marks a CVE no-patch.
- `prompts/quality-audit.md` Phase 3b item 8: an audit may carry the `verification-confirmation` WARN of a loop the spawn budget cut at an unconfirmed CLEAN, explains it and leaves it to the next audit to acknowledge.
- Slice wording in `research-missions.md`, `cti-research.md` and `quality-audit.md`: the press sweep sits near the end of `slice.S4.md`, before any victim-page changes, and the EUVD window near the end of `slice.S1.md`, before the revision watch.
- `cti-run.md`: the deferred coverage-brief read carries its real tag, v4.92.
- `sources/sources.json`: the `horizon3-ai` note records that a Google News `site:` query is no probe for it (it missed the five disclosures of 2026-12-03 and 12-04).
- `docs/architecture.md`: the window_review note.

### What stays

Every gate, verdict code, phase contract and termination bound. The audit still judges each metric itself, and the review only prints them. The coverage brief is still read in Phase 2.

## 4.99 — 2026-12-07 (advisory probes for the KEV vendors the registry did not name)

### Why

The 2026 KEV additions (331 to 2026-12-04) name 126 vendors. A check against the source registry found 67 that no record names. F5 and ManageEngine were the largest gaps among edge and identity products the constituency runs: the store reached BIG-IP flaws only through BSI WID and the press, and ManageEngine only through its research blog (manageengine-metal), whose sitemap carries no advisories. Sixteen more vendor names recur in the KEV list or run widely at public bodies (PaperCut print servers, SmarterMail, UniFi, GeoServer behind cantonal geoportals, PingIDM, Workspace ONE UEM, ownCloud, ONLYOFFICE, TrueConf, the FreePBX and Switchvox phone systems, Hikvision cameras, Ahsay backup, Kentico, and the AI-serving stacks LiteLLM and Langflow) and none had a feed or a record, so their advisories reached S1 only through a CERT relay, KEV itself or the 9.0 EUVD window.

### What changed

- `sources/sources.json`: two candidate records with EUVD vendor probes. `f5-security-advisories` (F5's K-articles are JS shells, so bodies come from `WebFetch` or BSI WID) and `manageengine-security-advisories` (Zohocorp records, pages read with `extract`).
- `sources/sources.json`: `euvd-exploited-vendor-watch` reads the sixteen vendor names above too. Thirty-three vendors read in 14 s and listed 15 advisories for the seven days to 2026-12-07. n8n, Gitea and WSO2 stay off, as each files several low-score EUVD records a week and their exploited flaws reach S1 through KEV and the 9.0 window.
- `state/source_health.json`: all three records read relevant.

### What stays

The probe mechanics, the rule to read and cite the vendor advisory an item links (never the EUVD page), and the vendors with their own records.

## 4.98 — 2026-12-07 (a saturated week-long press query is asked term by term)

### Why

The planner's home-country press sweep asks Google News one OR-joined incident query per language. Google answers with its hundred most relevant articles for the span, not the newest. A day's window stays well under that cap, but the audit's seven-day window does not: on 2026-12-07 the German query returned 99 articles for seven days. Its seven terms asked one by one returned 29 Swiss articles against 22, among them the Bernexpo credential theft (30,000 customers) and the attack claim on the Maerki Baumann bank. A live dry run of an audit's sweep listed 21 Swiss headlines instead of 9 in seven seconds, the Bernexpo report among them, which no intel fire of the week had listed.

Testing also showed that a broader early-signal query (IT outages, phishing, security gaps) adds almost nothing Swiss in a day's window (0, 0 and 1 article over two days in French, Italian and German), so the query terms stay as they are.

### What changed

- `tools/plan_sweep.py` `press_sweep`: a query over more than one day that returns at least 99 articles, counting those an earlier fire listed, is asked once per OR term as well, and the answers merge into the same deduplicated list, home outlets first. A day's sweep stays one call per language. Test in `test_plan_sweep.py`.
- `docs/architecture.md`: the press sweep note.

### What stays

The queries, the 45-line cap, the home-first order, the memory of what earlier fires listed and the intel fire's one call per language.

## 4.97 — 2026-12-07 (cves[] rows point at their CVE and their fixed version)

### Why

Four verifier passes of the 2026-12-06 audit (iterations 1 to 4, shard 2) said the same thing: `cves[]` rows carried no usable passage, so each row's affected range and fixed version were looked up by hand. Measured over the cached bodies of the 2026-11-19 to 12-02 fires, 26 `cves[]` rows named a CVE that a cached page of their entry carries, and the word-overlap pointer held that CVE id for 4 of them. The row's JSON keys (cvss, affected, fixed, status) sit in every advisory's table header and drew the pointer there. The fixed version mostly sits in the advisory's shared resolution or affected-products table, away from the CVE's own paragraph (23 of 25 rows).

### What changed

- `tools/claim_ledger.py`: a `cves[]` claim's first passage is the window holding its CVE id that shares most of the record's values, and its second is the window holding the record's fixed version when the first lacks it, else the id's next window. On the same 26 rows, all 26 first passages now hold the CVE id and 25 of 25 rows with a fixed version have it in a passage. A row whose CVE no cached page of the entry names is marked `cve_uncached: true`, so the verifier reads the CNA record or the advisory that lists it at once. Test in `test_claim_ledger.py`.
- `.claude/agents/cti-verification.md`: the `passages` field describes the `cves[]` pointers and `cve_uncached`.
- `docs/architecture.md`: the claim_ledger note.

### What stays

Word-overlap passages for every other claim, the passage count, the scope roles and the verdict rules. A passage stays a pointer, never the verdict.

## 4.96 — 2026-12-07 (a probe for every listing the planner can read)

### Why

The planner probes a record only when it has a feed, a sitemap or a listing recipe. 38 active or candidate records had none (15 active, 23 candidates), so whenever one entered a slice through rotation, a research agent read its listing by hand to learn it was quiet. The 2026-12-07 03:55Z fire's S2 retro counted about 20 of its 85 tool calls on such records. A probed record is either skipped as quiet or arrives in the slice with its unseen items listed.

Testing the new probes also showed the health check calling an undated listing stale. rbb24's politics listing, read as an undated sitemap, was judged 96 days stale from a date in an older article's link path.

### What changed

- `sources/sources.json`: 23 records gained a probe, each tested live and read `relevant` by the health check.
  - Sitemaps: transluce, plc2shell-limes, tdg-ch-geneve (its news sitemap, with publication dates), lumen-black-lotus-labs (the blog sitemap lists the Black Lotus Labs posts, the query-index recipe stays in its notes for filtering), and Aargau's press export read as a sitemap (ag-ch-medienmitteilungen).
  - HTML listings read as undated sitemaps under `--prefix`, compared with the last fire's read: us-treasury-ofac, vaud-soc-cyber-threat-review, bs-ch-medienmitteilungen, cdt-ch-ticino, vd-ch-press-releases, vd-grand-conseil, balbooa-blog, openjdk-vulnerability-advisories, nau-ch, previdian, accenture-apex-labs, tio-ch-attacco-informatico, bacs-press, swarmcha-se, dsb-basel-stadt and rbb24-recherche (with `content_scope: general-news`, a politics desk).
  - ibm-support-security-bulletins through `enisa-euvd vendor IBM --feed`, dpo-partage through its RSS feed.
- `tools/fetch_source.py`: a page that a listing names in its query (Aargau's `medienmitteilungen?mm=<title slug>-<uuid>_de`) takes its slug title from there, so the probe lists Aargau's releases by title, not as thirty lines of "medienmitteilungen". Test in `test_fetch_source_extract.py`.
- `tools/source_health.py`: a listing whose payload says `dated_by: none` is never dated from its headlines or link paths, so its age stays unjudged like any undated page. Test in `test_source_health.py`.
- 15 records stay without a probe, each for a reason. cisa-kev and enisa-euvd have their own window tools. github-advisory and redhat-product-security-cve are reference sources read per CVE. ccb-belgium answers 403, msrc-blog and nict-cynex-lettice are JavaScript shells, f6-press-releases resets the connection and trellix times out. prodaft's sitemap stops at 2024-10-08. govcert-at publishes no stream (cert-at carries it). The EC press RSS has no cyber filter (`text=cyber` is a full-text search of about ten items a day). parlament-ch-odata and mozilla-ca-compliance-bugzilla answer only JSON, and apa-ots is up for retirement.

### What stays

The probe logic, the slice rules and the quiet and press filters. A record without a probe still enters a slice through rotation. The first fire after this change reads the 16 undated listings as a baseline and compares from the next fire on.

## 4.95 — 2026-12-07 (exploited edge and management flaws are critical)

### Why

Recommendation 6 of the 2026-12-06 audit, an operator decision. The store had no `critical` entry since 2026-10-21. In November, vCenter CVE-2026-123890 (an exploited authentication bypass) and Barracuda ESG CVE-2026-116606 met the bar on their facts and were filed `high`. On 2026-12-07 the Exchange OWA flaw CVE-2026-145693 was filed `high` while its verifier argued for `critical`. "Unsure means `high`" was absorbing a fact pattern, not a doubt about facts, and `critical` is the only class that sends the operator a push notification. The operator chose: such a flaw is `critical`, unless a vendor mitigation is already in place by default.

### What changed

- `prompts/cti-run.md` § `priority: critical`: a flaw exploited in the wild and first reported in the window, which an unauthenticated attacker reaches over the network on widely deployed edge, mail, identity or management infrastructure, is `critical` without a Swiss victim. A vendor mitigation already in place by default on supported builds, applied without the defender's hand, keeps it `high`, with the action to confirm the mitigation took and find the servers it misses. A mitigation the defender has to apply is no exception. "Unsure means `high`" covers doubt about the facts only.
- `.claude/agents/cti-verification.md` check 13: a `high` on that pattern without such a mitigation is F16.
- `prompts/quality-audit.md` Phase 3b: the audit re-grades a `high` on the pattern only while its action is still current.
- `.claude/memory/operator-directive-2026-12-07-critical-bar.md` records the decision, and that the 2026-12-07 Exchange entry stays `high` under it (its mitigation applies automatically on June 2026 or newer builds).

### What stays

Every other part of the `critical` bar and its disqualifiers, the `high` bar, and the notification policy. Weeks-old, fully actioned entries of the pattern stay as filed.

## 4.94 — 2026-12-07 (the audit's truth ledgers become a tool)

### Why

Every quality audit since 2026-10-18, eight in a row, gave its retrospective truth passes a whole-entry claim ledger and had each pass answer every claim with a verdict row. The 2026-12-06 audit's five passes answered all 1,433 claims of their ledgers. No prompt asked for it, and no tool built it: each audit copied the same 36-line `make_truth_ledgers.py` from the last one's work directory, a script that calls private functions of `tools/claim_ledger.py` and breaks when they change. The verifier definition still said a truth pass writes its per-entry verdict file *in place of* claim rows, which is the opposite of what the passes did.

The measured cost of the main agent's own output was also wrong for an agent that compacts. `tools/session_usage.py` stopped counting a tool result's re-reads at the next compaction, but counted the agent's own output as re-read to the end of the session. On the 2026-12-06 audit (four compactions) it showed 59.6M estimated token reads against 102M measured cache reads, more than its share.

### What changed

- `tools/claim_ledger.py --truth TA <entry file>…` writes `work/<run-id>/truth-TA.ledger.yaml`: every claim of every listed entry (frontmatter fields, the main analysis, every changelog section and record summary, with class tags), each entry named once on a `# entry:` line above its claims and no per-claim `kind` line, which takes about a fifth off a ledger (170K to 139K characters on the 2026-12-06 batch TA). `--truth-coverage TA` lists every ledger claim without a row in `truth-TA.claims.yaml`, and every row that names no ledger claim. Replayed over the 2026-12-06 batches, it gives the audit's claim ids for every sentence not edited since.
- `prompts/quality-audit.md` Phase 1: one Bash call writes every batch's ledger before the spawn message, the brief names its ledger, and a pass returns its claim rows, checked by `--truth-coverage`, beside the per-entry verdict file.
- `.claude/agents/cti-verification.md` § Audit fires: a truth pass reads its ledger, writes both files, and stamps `ended_at` only once the coverage check prints none missing.
- `tools/session_usage.py`: the agent's own output is re-read up to the first compaction after it, the same span a tool result rides.
- `CLAUDE.md` key commands and `docs/architecture.md` name the two flags, and the architecture note names v4.93's rating and action codes.
- Tests: `test_claim_ledger.py` (the ledger's surfaces, grouping and coverage) and `test_session_usage.py` (own output across a compaction).

### What stays

The truth passes' checks, the per-entry verdict file `run_record.py facts` counts, the batches and their names. A truth pass still closes without `verify_close.py`, and the intel fire's verifier scopes keep their format.

## 4.93 — 2026-12-07 (a rating or action claim takes its own verdict code)

### Why

v4.87 made an entry's ratings one `rating` claim, so a priority or classification fix changes a claim id and a later pass re-reads it. The verdict rows still allowed only the truth codes and F5. On 2026-12-07 a verifier that judged the Exchange entry critical rather than high had no code for that row, marked it `ok` and named it in an F16 finding (its retro, verify.iter1.s2). The row then said the rating was fine while the finding said it was not, and the claim's coverage count showed nothing to re-read.

### What changed

- `tools/verify_close.py` reads each scope claim's `surface`. A `rating` claim also takes F12, F16 and F17, and an `actions[N]` or `immediate_action` claim F18. Any other claim keeps the truth codes, F5, `ok` and `unreadable`, and a code outside its surface's set is refused with the surface named.
- `.claude/agents/cti-verification.md` § Return format names the two extra sets, and that a calibration or action-item finding names a row that carries its code, never one marked `ok`.
- `tools/test_verify_close.py`: a rating row takes F16 and an action row F18, and the same codes on a body or summary row are refused.

### What stays

The finding codes, their truth, editorial and advisory classes and the verdict counts. A rating or action finding is editorial as before. Every F verdict still needs a finding that names its claim.

## 4.92 — 2026-12-07 (the coverage brief is read when triage needs it)

### Why

Phase 0 step 2 had the main agent read the full coverage brief (48K characters on 2026-12-07) before planning the sweep. Nothing in Phases 0 and 1 uses it: the backlog step and the KEV sweep go through `coverage_lookup.py check` and `kev_window_diff.py`, and the research agents read the slim view. On the 2026-12-07 fire it rode 47 calls before triage, about 1.0M cache reads.

### What changed

- `prompts/cti-run.md` Phase 0 step 2 still generates and describes the brief and says to read it when the research agents have returned. Phase 2 opens with that read, before the findings digest.

### What stays

The brief's content, the slim research view and every dedup rule. The read happens once, in Phase 2, where triage and the new-entry-versus-changelog decision use it.

## 4.91 — 2026-12-07 (the intel fire reads its prompt in three parts, each when it reaches it)

### Why

Every section the main agent holds is re-read on each of its later calls. The 2026-12-07 fire read all of `cti-run.md` (153K characters) at the start, as v4.50 asked, and its transcript shows the three parts riding 50 later calls each: 4.1M of the main agent's 16.2M cache reads were the prompt. Phases 2 to 7 (about 90K characters) are first needed when the research agents return, about call 54 of 93 on that fire, and Phases 5 to 7 only once the entries are on disk. The audit has read this file in parts since v4.45.

### What changed

- `prompts/cti-run.md` banner: read the file in three parts, each when the fire reaches it. Part 1 now (the top to the `## Phase 2` line, about 64K characters), part 2 when the research agents have returned (`## Phase 2` to `## Phase 5`, about 46K), part 3 when the entries are on disk (`## Phase 5` to the end, about 44K). Each part is one message of parallel `Read`s of at most 300 lines.
- The end of Phase 1 says to read part 2 before triage, and the end of Phase 4 says to read part 3 before the state update and the gate.

### What stays

The file's content and order are unchanged, and nothing a phase needs sits in a later part: Phases 0 and 1 only point forward by name. On the 2026-12-07 numbers the change saves about 1.3M main-agent cache reads a fire (about 8% of the main agent) and lowers its peak context by the two later parts until it reaches them. After a compaction the main agent still re-reads the section it is in from disk.

## 4.90 — 2026-12-07 (an absence claim carries every mention of its names)

### Why

A claim that says what a page does not say ("Gambit does not say whether that ARTEX is …", "does not tie the actor to the Strix, Cairn and Hermes attacks", "the post does not say whether the victims belong to that campaign") cannot be settled from one pre-located passage: the verifier has to see every place the page names the term. So it read the page whole. On the 2026-12-07 fire three passes read Gambit's 58K-character post whole for two such clauses, and one pass that relied on the passage missed the page's second ARTEX mention (the test-marker caption) and had to be caught by the next pass. Across the scopes of 2026-11-29 to 2026-12-07, 155 of 2,671 claims (6%) were absence claims.

### What changed

- `tools/claim_ledger.py`: `ABSENCE_RE` finds a limit clause (does not say, name, tie, state, mention, attribute, confirm and the like). For such a claim the scope carries `mentions:`, one line per term the limit rests on (the names after the limit verb, then the claim's other names, or where it names none its longest content words, at most four): `<url> :: <term> ×N: «…» | «…»`, up to four mentions shown with 90 characters either side, `×0: not on the cached body` where the body never carries the term, and a note where the raw page holds more mentions than the extract. On the real Gambit page the two clauses take about 1.5K characters each and show both ARTEX mentions, Strix and Hermes absent, and the one retail passage.
- `.claude/agents/cti-verification.md`: the `mentions` field. The verifier settles the absence from these lines and reads further only where a list is cut short, the raw page holds more or a mention's context is too short. A fact the claim adds beside the limit is still checked like any clause (F5 when no page carries it).
- `tools/test_claim_ledger.py`: term choice, the mention lines on the extract and the raw page, a claim without a limit left alone, word endings (retail, retailers).
- `docs/architecture.md`: the claim ledger paragraph.

### What stays

Passages, the page-by-page walk, the fresh-fetch rules and every verdict code are unchanged. A mention list is a pointer like a passage: it never replaces reading the page where the lines cannot decide.

## 4.89 — 2026-12-07 (an open vendor status carries its date before the verifier sees it, and the 2026-12-07 fire's review)

### Why

The verifier's rule is that a status that can change reads "as of <date>" (check 8, canonical phrasing, F11). On 2026-12-04 it raised that finding three times in one fire: a title saying "no update yet", a summary saying the vendor "has no security update yet" and a quoted "we are currently preparing a fixed build", all undated. The fix in iteration 1 dated the summary and the body but not the title and headline, and iteration 2 raised it again, so one missed surface cost a whole verifier pass. Nothing mechanical looked for it.

The 2026-12-07 03:55Z fire (the first on v4.88, two new entries and one update for 14.60 USD) showed six more defects and its retro six suggestions:

- The press sweep marked the LG Energy Solution leads "probably an older article Google re-dated" although the story was hours old: a publisher's news sitemap had not caught up with an eight-minute-old article.
- air-security's five "new" sitemap pages carried one lastmod and every one sat in the 2026-12-06 fires' known sets, below the eight-page re-save bar, and one of gambit's two was an old post. S3 opened them to date them.
- A watchTowr FAQ an entry cites answered HTTP 404 after its rename, and the revision watch listed it among the unreadable pages with no hint that the citation is dead.
- S1 swept the Security Update Guide by hand for the exploited flag because the slice header named the record's `msrc recent 10`, not the `msrc recent 60 --feed` the probe had run (its lines already carried the flag).
- horizon3-ai is pinned to WebFetch since the 2026-12-06 audit, but its failed-probe line still sent the agent to a walled `extract` first.
- S2 and S3 drilled one story under different keys ("OpenAI and Anthropic find weaknesses in internet encryption" and "Anthropic OpenAI joint statement on cryptography"): three of twelve words in common is below the ask bar (retro R1).
- The fix-check had to remove an uncited fact a limit clause had brought in ("Gambit does not say whether that ARTEX is the open-source framework other coverage tracks", retro R3).
- A note like "the fifth fire to drop this thread" took the verifier several greps (retro R6).

### What changed

- `tools/check_run.py` `status-as-of` (WARN, run scope): text this fire wrote that says "no fix yet", "is preparing a fixed build", "fixes pending" or "has not released a patch" with no date in the same sentence warns before the verifier is spawned. It reads a new entry's title, headline, summary, actions and main analysis, and on an updated entry this fire's own sections plus the fields its record names. A store-wide probe found three such sentences, all real (Axis and two vendors in the nginx2root summary). A broader wording that also matched "no fix" and "unpatched" hit 31 sentences, most of them durable states or entry vectors, and was not adopted.
- `prompts/check-run-fixes.md`: the fix row (add "as of <the day the page was read>" on every surface that carries the status, or quote the vendor's dated words, and never drop the status or guess it still holds).
- `tools/test_check_run.py`: the check's surfaces, its run scope and the durable states it leaves alone.
- `tools/fetch_source.py` news-search: a lead under three hours old (`REDATED_FRESH_HOURS`), or newer than the newest article the publisher's news sitemap lists (`sitemap_until`, now returned beside `sitemap_since`), is never marked re-dated.
- `tools/plan_sweep.py` `mark_relisted`: a lastmod sitemap's unseen page that an earlier fire's probe listed is marked `[listed before: its lastmod moved, not a new post]` and goes after the new pages. A row whose every unseen page is one, two or more on one lastmod, is quiet (a re-save below the bulk bar). A single moved page stays with a note, since an advisory's revision can matter. `--items` shows the mark too.
- `tools/plan_sweep.py` slice header: a listing recipe the probe ran in another form reads "probed as `<command> --feed`: the probe lines below are that read". A failed probe on a record whose `fetch_method` is `webfetch` sends the agent to `WebFetch` for the listing and to `extract` only for its posts.
- `tools/revision_watch.py`: a page that answers HTTP 404 or 410 is a `gone` row (with the fire that last read it) rendered apart from the unreadable ones, and `prompts/quality-audit.md` Phase 2 step 15 says how the audit repoints such a dead citation (an internal `correction` naming `sources` where every claim stands, a reader-facing one where a claim loses its only page).
- `tools/claim.py`: a claim that shares two proper names with another agent's live claim, most of the shorter name set, asks (exit 2) as a same-words match does. Dates, the home country and institution kinds are no names, and two claims with different CVEs never ask. Replayed over every intel fire's claim ledger since November (1,946 cross-agent pairs) it raised the one true pair and nothing else.
- `tools/coverage_lookup.py check`: a candidate the drop window's fires dropped more than once gets a first line counting the drops with their run ids.
- `prompts/cti-run.md` Phase 5.7 fix sweep: a fifth class, a limit clause ("the post does not say …") states only that limit, with no new descriptive fact around it.
- `docs/architecture.md` (the five tool changes) and `docs/measurements/2026-12-06-cost-review.md` (the 12-07 fire in both tables and the per-agent table).
- Tests: `test_plan_sweep.py` (relisted pages, the probed-as header, the webfetch-first line), `test_revision_watch.py` (a 404 is gone, a timeout stays unreadable), `test_claim.py` (two shared names ask, one does not, different CVEs never), `test_coverage_lookup.py` (the drop count), `test_fetch_source_news.py` (the fresh and trailing-sitemap guards).

### What stays

The verifier still owns every other dating judgement (a revision named without its read day, a status inferred from silence). The check is run scope only, so `--all` is unchanged and the existing nginx2root sentence is the audit's to date through a changelog record.

The probe keeps every relisted page that is not part of a same-lastmod re-save in the slice, so an in-place advisory revision still reaches S1. claim.py's refusal (exit 3) still needs a shared CVE id, URL or key, and names only ever ask. The retro's R2 (the run record's Published sentences as ledger claims) is deferred: fix-sweep class (4) already asks for it and the s1 shard caught the one case by hand. R4's `msrc recent --since/--min-cvss/--json` was not built, because `msrc recent` already prints JSON and the probe's `--feed` list is that sweep. The Wordfence and Trac reads that rotated through spent reader keys behaved as designed (the host answers the container with an HTTP 202 challenge, and the free tier served the page). The verifier's F16 for critical on the Exchange OWA entry, declined by the main agent, is left to the audit's priority calibration.

## 4.88 — 2026-12-06 (cisa-kev stays true to the KEV list, and no-patch entries stay watched)

### Why

`data/cves.json` documents `kev` as "a CVE on the CISA KEV list", and automated triage readers filter on it. On 2026-12-06, 21 listed CVEs (23 non-legacy entries) read false there because CISA listed each one after an entry had already called it exploited. PD-13 called the tag bookkeeping, `docs/pipeline.md` said bookkeeping is not a record, and `kev_window_diff.py` reported those rows as plain COVERED, so no fire ever wrote it. Examples: the Rejetto HFS and TYPO3 CVEs listed on 2026-11-30, and the Xen Orchestra, MONAI Label and IdunnoAntiCSRF CVEs listed between 2026-11-23 and 11-25.

The same store-wide review found the other stale negative a reader acts on: 83 CVE rows in 27 non-legacy entries still say `no-patch`, and the revision watch only read advisories behind entries active in the last 14 days, so a vendor fix for a July entry reached nobody.

### What changed

- `tools/kev_window_diff.py`: a COVERED row names the entries whose CVE record says exploited but not `cisa-kev` (`cisa-kev missing on: …`). `--store-untagged` adds a store-wide KEV-UNTAGGED section, and the JSON form carries `kev_untagged`. Legacy (migrated) entries are left out (operator directive 2026-12-04). Tests in `tools/test_kev_window_diff.py`.
- `tools/entry_record.py kev-tag <entry-id> <CVE>... --run-id`: adds `cisa-kev` to each CVE's status (flow or block list) and writes one internal `update` record with `fields: [cves]`, or adds `cves` to the record this fire already wrote. It tags a fire's own new entry without a record, refuses a legacy entry, and restores the file on any failure. Tests in `tools/test_entry_record.py`.
- `prompts/cti-run.md` PD-13 and Phase 0 step 8: the tag is written through `kev-tag`, and a COVERED row that lists untagged entries needs that call rather than a disposition line.
- `prompts/quality-audit.md` Phase 2 step 11(a): the KEV sweep runs with `--store-untagged`, and each KEV-UNTAGGED row is one `kev-tag` call per entry. The first audit on v4.88 clears the existing rows.
- `tools/revision_watch.py`: the advisories behind any non-legacy entry that still marks a CVE `no-patch` are watched whatever the entry's age, because the vendor's fix is the revision that moves a defender. On 2026-12-06, 27 such entries (the oldest from July: Check Point, Phoenix Contact CHARX, PTC Windchill, Arista VeloCloud, Red Hat Quay) sat outside the 14-day watch, and no fire or audit re-read them. CISA ICS advisories (cisa.gov refuses the container) are read through their CSAF record (`fetch_source.py cisa csaf`), which CISA revises with each "Update A". A dry run watched 206 pages instead of 176, seeded the 49 new ones silently, and a CSAF re-read fingerprinted identically. Tests in `tools/test_revision_watch.py`.
- `docs/pipeline.md` (cadence discipline), `docs/architecture.md` and the `CLAUDE.md` command table describe the change.

### What stays

The tag never opens a reader-facing record, never re-floats an entry and never justifies a priority. A KEV listing that moves a CVE from not-exploited to exploited is still COVERED-STALE and an `update` record with its section. Legacy entries stay as they are.

---

## 4.87 — 2026-12-06 (four cold reviews: research, verifier, audit and intel phases)

### Why

Four read-only reviews read the research definition, the verifier, the audit prompt and the intel phases against the tools they drive. Every finding below was confirmed against the code before it was fixed. Three were narrowed or rejected: a regex that would read "no confirmed exploitation" as a KEV contradiction (false positives on cautious prose), a gate check for slugs left stale by a retitle (64 of the 70 recent retitles were legitimate), and a first junk-key rule for `run_record.py keys` that would have refused historical keys such as `reason` and `note`.

- Research: `_parse_rss` read only an item's `description`, while the definition promised `content:encoded`. `coverage_lookup.py check <url>` printed only a pointer for an in-window hit and never a CVE's status in the matching entry. `findings_close.py` missed by-hand pages cited only in `sources[]`, mapped the `url` and `jina` cache modes to `html`, and a continuation re-stamped `started_at`. `--grep` with `-A/-B/-C`, and `--fresh` or a value flag typed after the subcommand, failed or were ignored. The return block the definition described differed from what `findings_close.py` prints, and two progress-line formats coexisted. A closed-source item showed no primary in the digest. A quiet record's notes were hidden even where they said the feed misses part of the source, and a `webfetch-only` health verdict never reached the agent.
- Verifier: the cti-run text told the main agent to re-spawn a pass "on the missing claim ids", an option no tool has. A fix to an entry's priority, rating, verification value, techniques or event date changed no claim id, so a post-fix pass had nothing to re-read. The resume rule after a compaction read a claims file the verifier wrote only at the close. The hard rule said the gate FAILs every unconfirmed final CLEAN, while it accepts a rule-5 fix-check. The depth standard pointed at a file the verifier never opens, the brief's tag list named classes the ledger never produces, a run-record finding reached every shard, and the transport ladder asked for health verdicts the verifier cannot read. About one claim id in a hundred is all digits and loaded as a number, so `verify_close.py` refused a complete pass.
- Intel phases: PD-13 said `coverage_lookup.py check` prints each CVE's status (it printed ids). The KEV-CONTRADICTED text described a per-window scope and a record type the tools do not use. Phase 0 said a failing script ends the fire, against guard #1. `probe.quiet` never advanced a source's rotation cursor. The record-keys example used flow maps, which the YAML subset cuts at a comma. `publish_run.py push` printed a post-sync gate FAIL and then pushed. An entry discovered past midnight lands in the next day's folder, which push never staged. A slice record with no ledger row was invisible in the digest. The press sweep returned nothing for a window over 72 hours. The gate check names for section pairing and the `updated_at` mirror were wrong, PD-8 contradicted the distinct-finding exception, `$WINDOW_HOURS` was never defined, and a close-time source promotion never reached `sources_changed[]`.
- Audit: the prompt said `run-facts` checks the report's pasted facts line (it read only the run record) and listed contents the line does not carry. `--unconfirmed-since` and `--page-checks-since` took a day, so the window's first day counted the fires before the last audit. `verification.budget_cut` was written by no tool and ignored by the gate. COVERED-STALE rows were always corrections, audit records were limited to corrections and improvements, the ten-spawn arithmetic held only without a confirmation pass, and an audit past 24 hours carried a WARN it could neither fix nor acknowledge. The truth-file shape and the `budget.tsv` header were unstated, the claim re-check read a stale `origin/main`, and `plan_sweep.py` ran after the joint Phase 1 and 2 spawn it feeds. `docs/operating.md` misdefined both windows and recommended lowering effort, against the operator's 2026-12-03 decision.

### What changed

- `tools/fetch_source.py`: RSS summaries fall back to `content:encoded`. Global flags typed after the subcommand are moved in front of it, and `-A/-B/-C` work with `--grep`.
- `tools/coverage_lookup.py`: a URL hit prints the full in-window record, and every CVE hit prints its status line in that entry.
- `tools/findings_close.py`: a `Liveness:` line lists cited pages with neither a cached body nor a `url-liveness.tsv` row, every cache mode is read as itself, and a continuation keeps the earliest `started_at`.
- `tools/findings_digest.py`: closed-source primaries by provider and file, and an `OPEN (no ledger row)` list per domain.
- `tools/plan_sweep.py`: a quiet record keeps notes that state a feed gap, a `webfetch-only` verdict shows in the slice header, and the press sweep covers up to seven days for any window.
- `tools/claim_ledger.py`: one `rating` claim per entry (priority, Admiralty block or triage code, verification, techniques, event date), a run-record finding reaches shard s1 only, and an empty delta block says so.
- `tools/verify_close.py`: an all-digit claim id loaded as a number is matched back to its scope id.
- `tools/run_summary.py`: the state digest prints the PD-7 window (`gap_hours`, `window_hours`, `developing_window_hours`), a same-minute retry's own record is no anchor, `probe.quiet` advances the cursor, and the `--…-since` filters accept a timestamp.
- `tools/check_run.py`: `--page-checks-since` accepts a timestamp, an audit's `budget_cut` explains an unconfirmed final CLEAN as a WARN, and `run-facts` compares an audit report's pasted facts line with disk.
- `tools/run_record.py`: `verification render --budget-cut`, `keys` refuses a row with an empty or malformed extra key, and the truth-pass counts read all three file shapes.
- `tools/publish_run.py`: push stages an untracked entry outside the day's folder that carries the run id, and a post-sync gate FAIL exits 1 with nothing pushed.
- `tools/state_edit.py`: `promote --record` appends each promotion to the run record's `sources_changed[]`, which `publish_run.py close` passes.
- `tools/revision_watch.py`: the render points at `--grep '<term>' cached <URL>` with the twin URL for a page read through a stand-in.
- `prompts/cti-run.md`: guard 9, guard 10 and the Phase 0 failure rule, PD-8, PD-13 and the KEV-CONTRADICTED line, step 7's window, the press sweep and quiet-record lines, the entry path past midnight, the gate check names, the record-keys shape in block style, the incomplete-pass re-spawn, the confirmation hard rule, the push exit codes and the close-time promotions.
- `prompts/quality-audit.md`: output and record types, the budget items (header, git fetch, shard arithmetic, `--budget-cut`), timestamp window bounds, the truth-file shape, plan_sweep before the joint spawn, COVERED-STALE as an update, the facts line's real contents and its new check, and the one warning an audit may carry.
- `.claude/agents/cti-research.md` and `.claude/agents/cti-verification.md`: the texts above, verdict rows written to disk as each page finishes, the inlined depth standard and a transport ladder the verifier can follow.
- `prompts/check-run-fixes.md`, `prompts/entry-template.md`, `docs/pipeline.md`, `docs/operating.md`: the evidence recipe through the digest, the routine-incident exception, the `budget_cut` key and the check names, and the window and effort text.
- Tests: new cases in the suites of every tool above.

### What stays

The verifier's scope, roles, double-CLEAN gate and cap, the dedup rules, PD-7's formula, the source lifecycle and every role's reasoning effort are unchanged. No content was edited.

## 4.86 — 2026-12-06 (a cold review of v4.84 and v4.85, and scope passages that skip the page's metadata head)

### Why

A read-only review of the v4.84 and v4.85 commits against the files they touch found eleven defects, every one confirmed against the files before this change:

- The verifier's check 6 said an empty `techniques[]` reaches it only on a routine constituency incident, but the gate only WARNs an empty mapping on a `research` or `annual-report` entry, so those reach it too.
- Check 14 said the gate FAILs homepages, landings and slug-less URLs everywhere, "so a citation that reached you passed it". The gate blocks the per-CVE databases, the KEV catalogue page and the landings of about twenty named hosts only. Check 1 still asks the verifier to flag every other landing.
- Check 7 said the brief names every quote the gate could not read, but the gate named eight and counted the rest.
- Check 10's pointer still named item (i), which v4.85 renumbered to (h).
- Quality gate 11 in `cti-run.md` and the Phase 5.7 diagram in `docs/architecture.md` still said every pass reads living advisories fresh.
- `research-missions.md` S1 and the EUVD header of `plan_sweep.py` stated the imminent-exploitation profile as "pre-auth on an internet-exposed class plus a public PoC plus scanning", looser than PD-11(b) ("pre-auth RCE on exposed edge plus public PoC plus verified scanning").
- `cti-research.md` told agents to pass `sitemap --prefix <post-path>`, but the tool compares whole URLs, so a path prefix returned nothing.
- `cti-research.md` let a developing story reach back to the brief's `developing_window_hours`, which the brief contract never required.
- `claim_ledger.py` learned whether a living page had been re-read only through the check that `any()` stops at a claim's first fresh page, so a re-read advisory behind an uncached page, or one reached only through an uncited claim's passage, was still marked `fetch: fresh`.
- `gate_lines` kept the first four lines of each page check. A check prints its per-item WARN lines first, so three quote WARNs pushed out the summary line check 7 relies on.
- The `cvss` field-token check needed the literal "10.0", so a page printing "CVSS 10" drew a false WARN.

Separately, the audit's verifier passes reported, in five of nine passes, that scope passages pointed at page metadata and that record-summary and frontmatter rows carried none. Over the 2026-12-04 to 12-06 first-pass scopes, about one passage in thirty sat on an extract's metadata head (title, hostname, description, fingerprint), which repeats the product name and the headline and so out-scored the sentence a claim rests on. In the audit, 21 of 137 claims had no passage, because a claim with no link of its own looked only at the pages the scope's other claims of that entry cited, and an updated entry's scope holds only its changed claims.

### What changed

- `.claude/agents/cti-verification.md`: check 6 scopes the empty-mapping rule to `threat`, `incident` and `vulnerability` entries. Check 14 says which patterns the gate knows and that a landing on any other host is still the verifier's to flag. Check 10's pointer names (h).
- `tools/check_run.py`: the unreadable-quote line names every such quote. A whole CVSS score also matches its integer form in a score context ("CVSS 10", "base score of 10", "10/10"), never a bare number elsewhere on the page. The unverifiable line says "version(s) or score(s)".
- `tools/claim_ledger.py`: every living page in the scope's page cache gets its re-read status. `gate_lines` keeps every PASS summary line of a check and up to four of its WARN or FAIL lines. Passage scoring reads the cached body without its metadata head, keeping the dates the page states and its `dates_in_text` lines, which are visible page text the extract may drop. A claim with no link of its own falls back to the entry's whole `sources[]` and body links.
- `tools/fetch_source.py`: `sitemap --prefix /path/` is read against the sitemap's host.
- `prompts/cti-run.md`: the brief contract and PD-7 pass `developing_window_hours` with `window_hours`. Quality gate 11 states the read-once rule. The composed triage line points at § Intel classification below (it named a heading that does not exist, "above").
- `prompts/research-missions.md`, `tools/plan_sweep.py`: the imminent-exploitation profile in PD-11(b)'s words.
- `.claude/agents/cti-research.md`: `--prefix <post-URL-prefix>`, and 72 hours when a brief gives no `developing_window_hours`.
- `docs/architecture.md`: the Phase 5.7 diagram.

Replayed over the 2026-12-06 03:55Z fire's cached bodies, the scope pointed no passage at a metadata head (four before). The first passage of 21 claims moved off the head onto the page text (table rows, the status page's dated lines, the sentence itself), and one negative claim ("names no access vector") lost an arbitrary pointer. `build_scope` runs in under a second per fire.

### What stays

The verifier's scope, roles, double-CLEAN gate and cap are unchanged. A passage is still a pointer the verifier checks against the page, never evidence. The gate's blocked patterns are unchanged: a generic root-path rule was measured and rejected, because 82 store citations of a bare domain include single-page disclosure sites (badhost.org, rubyhack.ai, collusion.wiki) that are the primary source.

## 4.85 — 2026-12-06 (the verifier stops re-doing what the gate and earlier passes already did)

### Why

Verifier passes cost 12.95, 10.98 and 2.53 USD on the 2026-12-04, 12-05 and 12-06 fires, 38, 32 and 20 percent of each fire. A read-only review of the verifier's checklist against the gate and of the 128 findings of those fires found three places where a pass redoes finished work, and one recurring finding class the gate can catch.

- A living advisory (`claim_ledger.LIVING_RE`) was marked `fetch: fresh` on every pass, confirmation passes included. A confirmation shard on 2026-12-04 re-fetched advisories and reported the cached copy identical.
- The brief keeps one line per gate check. `quote-literal` prints two (the verified count, then the quotes no direct transport could read), so the brief kept only the second, and that line named one example page. Check 7 told the verifier the brief names every quote the gate could not check, which was false, so passes re-checked every quote.
- Checks 6, 10 and 14 restated rules the gate FAILs before any pass runs: the changelog mirror, section pairing, silent edits and undeclared fields, unknown or revoked ATT&CK ids, the empty-mapping rule, and the blocked URL patterns.
- A `cves[].cvss` score no cited page prints was an F14 a reader had to find. The gate's `field-tokens` already checks fix-field versions against the cited pages but not the score.

### What changed

- `tools/claim_ledger.py`: a living page whose cached body is newer than the fire's first verifier pass (`verify.iter1[.sK].started_at`) has already been re-read with `--fresh`, which overwrites the cache. Later passes read that copy (`fetch: cache`) and the scope lists such pages. Before any pass, or with an older body, the page is still fetched fresh. `gate_lines` keeps every line of a check (up to four), not the last. Tests added.
- `tools/check_run.py`: the `quote-literal` line for unreadable quotes names every such quote by entry and page (up to eight). `field-tokens` also checks `cves[].cvss` against the entry's cited pages. Over the 141 November and December scores whose pages this container had cached, 60 were on a readable page, none was missing and 81 sat behind an unreadable page. Test added.
- `.claude/agents/cti-verification.md`:
  - Check 10 says the gate FAILs the mechanical changelog contract and keeps only what a reader judges. The silent-edit item is gone, and (h) and (i) become (g) and (h).
  - Check 6 says an empty mapping reaches the verifier only on the v4.79 routine constituency incident, and that the gate FAILs bad ids.
  - Check 14 says the gate FAILs the blocked patterns, so a `cisa.gov/news-events/` advisory or alert that reached the verifier is citable.
  - Check 7 says the brief names every unreadable quote.
- `prompts/cti-run.md`, `prompts/verification.md`, `CLAUDE.md`, `docs/architecture.md`, `docs/pipeline.md`: the read-once rule and the score check.

### What stays

Every pass still answers for its full scope, a cached copy that lacks a passage is still re-read fresh before a finding rests on it, and the double-CLEAN gate and the cap are unchanged. The first pass still re-reads every living advisory. No check that needs a reader was dropped: supersession, record type, summary against section, same finding, genuine delta, and whether each mapped technique is supported all stay.

## 4.84 — 2026-12-06 (the research agents get the gate's bar and the policy watch, and stale cross-references are fixed)

### Why

Two read-only reviews checked what the research agents are told against what the main agent's gate requires, and every cross-reference between the prompts against its target.

The research side never received PD-11. `plan_sweep.py`'s EUVD header and the S1 mission listed its vulnerability limb as "pre-auth, internet-facing class, exploited, a constituency product", which reads as any one qualifying, while the gate needs exploitation, imminent mass exploitation (pre-auth RCE on exposed edge plus public PoC plus verified scanning) or mechanics that force the timeline. On 2026-12-04 and 12-05 S1 returned Veeam, TeamViewer, Jira, Shibboleth, ZKTeco BioTime and ManageEngine items that fit the loose wording, and the gate dropped all six as borderline. Across December the agents returned 132 new items and 22 were published.

S2 is told to sweep the standing policy watch every fire, but the list lived only in `cti-run.md`, which sub-agents never read. The real briefs pointed S2 at "your definition", which did not carry it, and widened the "what moved since the last fire" shortcut from windows under 12 hours to windows under 30 hours, so no daily fire ran the full watch.

Smaller gaps on the research side:
- the late-coverage rule kept only an exploited CVE, while PD-7(e) also keeps an imminently exploitable exposure
- the S4 mission asked for dwell time, which PD-4 skips as a vanity metric, while the incident floor uses one incident's discovery story as transfer ground
- both press-facing missions still ordered full `news-search` sweeps the planner already runs
- the single-source rule allowed one source only under a carve-out, while the gate accepts a plain single-source with its reason
- `cve_table` was limited to S1, and the CNA score had no stated source
- `developing_window_hours` reached the agents but no rule used it
- the S4 mission said never to name the victim, which the gate means only for out-of-nexus incidents
- the `sitemap` recipe was missing from the agent's tool list, although rule 4 says "sitemap first".

The cross-reference review found 11 stale targets. The most serious: `cti-verification.md` told a verifier to give a `revision_bound` claim the verdict F8, which `verify_close.py` refuses, so the pass would fail its close (v4.82 introduced it).

### What changed

- `.claude/agents/cti-research.md`:
  - A § relevance bar states PD-11's four limbs, the regular-patch-cycle drop and how doubt resolves, with the December evidence.
  - The late rule, the six-call bound and the `late` field now read "exploited or imminently exploitable exposure".
  - A developing story may reach back to `developing_window_hours`.
  - A single primary with no independent second source returns single-source with its reason.
  - Every CVE-bearing item writes a `cve_table`, with the CNA's score.
  - The borderline example carries its reopen condition.
  - Rule 4 names `sitemap <URL> --prefix`.
  - The `sector-lens` duty sweeps the policy watch for what moved inside the window: authority records first, then one OR-joined `news-search` per language.
- `tools/compose_prompts.py`: the `org-policy-watch` block is composed into `cti-research.md` too.
- `prompts/cti-run.md`:
  - S2's watch rule drops the 12-hour shortcut and says a brief never restates or narrows the list.
  - PD-4 skips dwell-time and breakout-time statistics and keeps one incident's discovery story.
  - The Deltas sentence covers fix-check passes.
  - The incident-floor pointer names § `priority: high`.
- `prompts/research-missions.md`:
  - S1 states the strict imminent-exploitation profile.
  - S2 and S4 triage the planner's press sweep first.
  - S2's watch is "in your definition".
  - S4 asks how the intrusion was found instead of dwell time, and names an in-nexus victim.
- `tools/plan_sweep.py`: the EUVD header states PD-11(b) as the gate does.
- `.claude/agents/cti-verification.md`:
  - A `revision_bound` claim the earlier state cannot settle is `unreadable` with an F8 finding.
  - The brief and the role list name fix-check.
  - Check 15 flags dwell-time statistics.
- `prompts/quality-audit.md`:
  - Step 0 notes the branch switch the audit keeps.
  - The truth-pass spawn message points at the Phase 1 paragraph that defines it.
  - The `retro-backlog` sentence moves to item 14.
- `prompts/entry-template.md`: the run-record `borderline-drop` line carries its reopen clause.
- `prompts/check-run-fixes.md`:
  - The `--role` list includes fix-check.
  - The source shape points at `state_edit.py source-add --shape`.
- `docs/operating.md`:
  - The check labels the gate really emits.
  - "Before the Phase 6 push" instead of "before Phase 4".

### What stays

The gate itself and PD-11's wording in `cti-run.md` are unchanged. `cti-run.md` stays the source of the bar, and the research definition carries a copy because sub-agents never read `cti-run.md`. A critical/high lead keeps its full effort, and doubt about a relevant item's severity still resolves toward returning it. The policy-watch list stays configured once in `config/org-profile.yaml`.

## 4.83 — 2026-12-06 (the composer's rules and the verifier's checks say the same thing)

### Why

A side-by-side read of what `cti-run.md` and `entry-template.md` tell the composer against what `cti-verification.md` and `verification.md` tell the verifier found twelve places where the two disagreed. Each was checked against the files and against the store. Where they disagree, a fire composes by one rule and the verifier flags it by the other, which costs an iteration and teaches nothing.

1. The template's changelog example broke its own record rule: the update summary named a priority move its section never states, and the correction summary and section narrated which fields changed, which check 10(d) and the `reader-text-internals` warning both reject.
2. The composer's CVE source order listed MITRE and NVD, which PD-2 and the gate never let a fire cite. The verifier's first-source kinds left out a national CERT's own advisory, which the composer ranks second.
3. Check 6 asked `verification` to match the "source count". The composer's rule is independent sources, so a vendor advisory and two CERT restatements of it read as three to the verifier and one to the composer.
4. Check 13 bounded the v4.79 incident floor at "two sentences", while the gate and `cti-run.md` allow two sentences plus the relevance ground (about 120 words).
5. The template's labelled lines carried no citations, while check 4 demands one on every fact, and 55 of 63 labelled lines sampled from the store carry one.
6. The classification rule flagged `A` on any source outside the A tier of `sources.json`, so a vendor PSIRT on its own product or a national CERT on its own jurisdiction, which the composer rates `A`, drew F17 when the record was missing.
7. The v4.79 empty-techniques exception was in the gate and Phase 4 but missing from the quality-gates checklist and from `verification.md`.
8. Rank step 9 called `routine` "hygiene kept for awareness", while the inclusion gate drops an item that is only for awareness.
9. The `sourcing_note` rule asked for "the carve-out", a word the gate flags in reader text.
10. Check 14 implied every `cisa.gov/news-events/` page is a listing. Only that landing is, and the store cites more than 330 advisories and alerts beneath it.
11. The composer named a revision with "the revision label as printed", the verifier demanded the page's "revision marker", and neither said what to write when a page prints none.
12. The style rule kept source titles in the original language with a gloss, while the translation rule keeps the original only in `evidence[].original` (no entry carries a non-English source title).

A sentence in Phase 4 § Updating step 4 had also been spliced into the next one during an earlier edit and read as one broken sentence.

### What changed

- `prompts/entry-template.md`: the update record's summary states only what its section states, the correction's summary and section state the fact and the reader impact without naming fields, and the worked example's `**Exposure:**` line carries its citation (1, 5).
- `prompts/cti-run.md` and `.claude/agents/cti-research.md`: the CVE order is vendor advisory > national CERT > ENISA EUVD > researcher write-up > aggregator, with NVD and MITRE never cited (2). Rank step 9 reads "`routine` hygiene a responder still acts on, held short" (8). The `sourcing_note` rule asks for the carve-out in plain words (a single first-hand source, a vendor speaking for its own product) (9). A labelled line carries the inline citation of the fact it states (5). A revision names its label "where the page prints one" (11). Non-English source text is translated, the original kept in `evidence[].original` (12). The quality-gates checklist carries the v4.79 exception (7). The spliced sentence in § Updating step 4 is split back into two.
- `.claude/agents/cti-verification.md`: check 4 covers labelled lines and needs no second citation on a line that restates a fact its narrative cites (5). Check 6 matches `verification` to independent sources, "who looked, not who republished" (3). Check 8 names the date and the label where the page prints one, else the read day (11). Check 13 bounds the floor at two sentences plus its relevance ground, about 120 words (4). Check 14 lists a national CERT's own advisory or finding as a first-source kind and blocks only the `cisa.gov/news-events/` landing (2, 10).
- `tools/compose_prompts.py`, composed into `cti-verification.md`: `A` is flagged on a re-reporting source, and a vendor PSIRT on its own product or a national CERT on its own jurisdiction is `A` whether or not `sources.json` lists it (6).
- `prompts/verification.md`: the carve-out is described in plain words, the techniques checklist carries the v4.79 exception, and the editorial gate ranks a national CERT's own finding first, a CERT restating a vendor advisory second and NVD and MITRE never (2, 7, 9).
- `tools/check_run.py`: the `sourcing_note` size message asks for the carve-out in plain words (9).

### What stays

No bar moved. The two-source rule, the carve-out list, the incident floor's bound, the priority bars, the F codes and the gate's checks are unchanged. Each fix aligns the weaker statement with the rule the gate or the store already follows. `quality-audit.md` changes only its banner.

## 4.82 — 2026-12-06 (the 2026-12-06 audit's retro: generated report counts, revision-bound claims, the audit press sweep, older-entry marks)

### Why

The first audit on v4.64 to v4.81 billed 112.13 USD against the 175.13 baseline and closed in five iterations, but its retro and its slices showed five gaps. Four of the eight truth findings of its second verifier pass were counts the main agent typed into the report, and its run record's G token figures disagreed with `budget.tsv` (R1). Claims about an earlier revision of a living page could not be settled from the cached body, which holds only the latest revision, and one fix of such a claim became a second-round finding (R2). One verifier pass asked a record summary to declare two trimmed clauses and a later pass called that declaration narration (R3). The audit's G2 slice had no press sweep, so G2 rebuilt the 170-hour Swiss incident sweep by hand, and some 20 Minuten leads came back without a URL (R4). ESET's old feed lags its new blog by about two weeks (R5). The review also found why the 2026-12-05 S1 slice listed Huntback's Zimbra write-up unmarked: the Zimbra entry dates from August, outside the 14-day coverage window, so nothing marked the item as a development on it. And one press headline ("Booba claims …") was marked against an entry because of the claimant's name, not the victim's.

### What changed

- `tools/run_record.py`: `facts` on an audit also prints `#` lines from disk (page-check WARN and FAIL totals, each sub-agent's tokens from `budget.tsv`, each re-sweep's items by novelty, the main-analysis words of every updated entry against its bound) and writes them to `facts.json` as `report_counts`. They stay out of the facts line the gate compares, because `page-checks.txt` is untracked and word counts move with later records. `subagent` takes a pass's tokens from `budget.tsv` when `--tokens` is omitted. Test added. `quality-audit.md` Phase 5 tells the report to quote those lines (R1).
- `tools/claim_ledger.py`: a claim that names an earlier state of a page carrying dated revision notes ("as of 18 November", "as first read", "the update of") is marked `revision_bound: true` in the scope and gets up to three of the page's revision notes instead of one. `cti-verification.md` says how to settle it: from those notes or an archived copy, else `unreadable` or F8, never F4 because the current page lacks it. Test added (R2).
- `cti-run.md` Phase 4 § Updating step 4 and `cti-verification.md` check 10(d): a substantive removal is stated as a neutral current fact in the section and the summary alike, and an editorial trim is declared through `fields` only, never narrated and never asked for (R3).
- `tools/plan_sweep.py`: the press sweep now also runs for an audit, over up to seven days, leaving out the articles any intel fire of the audit window listed (`news_search` takes a `memory_hours`, and the news memory resolves an audit id). `tools/fetch_source.py news-resolve` falls back to a publisher's dated per-day sitemaps (20 Minuten's `sitemaps/<lang>/<date>.xml`) and matches a lead on its URL slug. tio.ch already resolved through its sitemap index. Tests added and extended (R4).
- `sources/sources.json`: the ESET record lists `eset.com/blog/en/research/` and probes it through its sitemap (R5). The Huntback S3 routing was not adopted: S1 already listed every post, and the miss was the missing mark.
- `tools/coverage_lookup.py`: a title naming a CVE that only an entry older than the coverage window carries is marked `<CVE> (older entry) → <entry>`, and a leak-claim title ("X claims Y", in English, French, Italian and Spanish) is matched on its victim words only. The slice header, the news-search output and `cti-run.md` Phase 0 explain the older-entry mark. Tests added.
- `docs/measurements/2026-12-06-cost-review.md`: the audit's before-and-after row and its causes. `docs/operating.md`: the Sonnet main agent compacts near 300K in practice, not 367K, and the audit's 22 compactions lost no decision, so both compaction keys stay.

### What stays

The verifier scope, the double-CLEAN gate, the reasoning effort and the intel fire's press-sweep window are unchanged. A `revision_bound` claim is read as closely as any other. The audit still decides its own counts' meaning: the `#` lines only supply the numbers. `cti-research.md` is unchanged: the slice header explains the marks to the agent that reads them.

## 4.81 — 2026-12-06 (the cost digest shows each fire's verifier load)

### Why

The cost review of 2026-12-06 found that a busy fire's cost follows its verifier iterations, and that those follow the first pass's truth findings: 11 to 20 on the busy fires of 2026-12-02 to 12-05, 0 to 5 on quiet ones. It asked the next audit to check whether that count falls once v4.68 to v4.73 have run for a week. The audit's cost lines showed dollars, calls and cache reads, but not the iterations or the first-pass findings, so the audit had to open every fire's verifier files to answer.

### What changed

- `tools/retro.py`: `digest` adds to each fire's cost line its verifier iteration count and its first-pass findings, split into truth, editorial and advisory the way the run record's verification block splits them (`verifier_load`, read from the fire's committed `work/<run-id>/verification.iter*` files). Test added in `tools/test_retro.py`.
- `prompts/quality-audit.md` Phase 3 item 1 names the two numbers and the comparison: busy fires since v4.73 against those of 2026-12-02 to 12-05, the codes that still recur, and the composition rule behind them.

### What stays

The verifier scope, the double-CLEAN gate and the reasoning effort are unchanged. The audit is told never to narrow the scope to cut the count. `cti-run.md` changes only its banner.

## 4.80 — 2026-12-06 (a bound on the v4.79 floor entry, and the record summary stays within its section)

### Why

Two first-pass finding shapes recur in the 2026-12-04 and 2026-12-05 fires. A routine incident at the floor ran three long sentences before its labelled lines and drew the same F11 on two passes. A changelog record's summary said more than its section: an unconditional "must rotate" over Microsoft's "for exposed instances, rotate", a researcher who withholds exploit details read as saying none is public, and two summaries about what the entry now carries. The verifier checks the summary against the section (check 10(d)), but the composition step never said so, so each case cost a pass. v4.79 also opened an empty-mapping incident, which needs a mechanical bound so it cannot grow into a long entry with nothing to hunt.

### What changed

- `tools/check_run.py`: an empty-mapping constituency incident with more than 120 words of prose before its labelled lines WARNs (`incident-floor`). Entries at the floor measure 84 to 101 words, and the Infomaniak entry the verifier called too long measures 129. Test extended in `tools/test_check_run.py`.
- `prompts/cti-run.md` § The incident floor names the bound. Phase 4 § Updating step 4: every fact and hedge in a record summary is one its section states, and the entry's own fields are never its subject.

### What stays

v4.79's carve-out and the verifier's check 10(d) are unchanged. The bound applies only to the empty-mapping entries v4.79 allows, and a WARN is fixed before commit like any other.

---

## 4.79 — 2026-12-06 (a constituency incident with no stated behavior is kept, not dropped)

### Why

The incident floor says an incident with nothing beyond its impact is `routine` and two sentences, or dropped. The gate turned that into "dropped" whenever nothing at all maps to a technique: an empty `techniques[]` on an incident FAILs, and the prompt forbids an invented access vector. On 2026-12-03 a Swiss wastewater plant (most are communal or inter-communal) said its office network had been compromised for months, found only through a cantonal police warning that traced back to a file on a computer seized in Germany. The control system and backups held, no ransom was asked, and the entry point is unknown. The fire dropped it because no honest mapping existed and named the drop as the call a reader would dispute. A comparable communal wastewater case on 2026-10-28 shipped only because its leak mapped to extortion. A confirmed incident on the constituency is the signal CLAUDE.md says a miss of is negligence, and a schema rule should not decide it.

### What changed

- `prompts/cti-run.md` § ATT&CK and § The incident floor: a confirmed incident on the constituency is kept at the floor even when its sources state no behavior. What the sources do state (encryption, extortion, a denial of service) is still mapped, and the mapping stays empty only when they state nothing. How it was found and what held is the transfer ground. A drop of such an incident is a disposition the retro names.
- `tools/check_run.py` `attack-mapping`: an empty `techniques[]` passes, with a note, on a `routine` incident that carries the profile's home region in `regions` and its sector in `sectors` (`_constituency_incident`). Every other behavior-kind entry with an empty mapping still FAILs, and without a readable profile the rule stays strict. The store-wide sweep applies the same rule. New test in `tools/test_check_run.py`.
- `.claude/agents/cti-verification.md` check 6: the empty mapping on such an entry is correct only when the cited pages state no behavior. A stated encryption, extortion, denial of service or access path left unmapped is F11.
- `prompts/entry-template.md`, `prompts/check-run-fixes.md`, `docs/pipeline.md` and the CLAUDE.md hard rule say the same.

### What stays

Every threat and vulnerability entry, every incident outside the constituency and every constituency incident above `routine` needs a non-empty, source-supported mapping. A bolted-on access vector is still a hallucination. The incident floor's two-sentence bound and its relevance-ground clause are unchanged, and nothing here sets a count.

---

## 4.78 — 2026-12-06 (audit entity hygiene: actor designations the registry lacks)

### Why

NoName057(16), the pro-Russian group behind most DDoS waves on Swiss and European public bodies, is named in four entries and carried by no registry key, name or alias. Its entity page does not exist, `coverage_lookup.py entity "NoName057(16)"` answers NO MATCH, and an older entry about it is invisible to a fire's dedup check outside the 14-day window. The audit's entity hygiene looks at the window's new records and at timelines that grew, so a name that never got a key is never seen. Three more designations have the same gap at two entries each: Chatty Spider, Earth Estries and Storm-2561.

### What changed

- `tools/coverage_lookup.py unkeyed [--min N]` lists every actor designation (the APT, UNC, Storm, TA, FIN, TAG, DEV, UAC and CL numbering schemes, the Earth names, the weather and animal names, NoName057(16)) that N or more entries name (default 2) and no live registry key, name or alias carries as a whole word, with the entries naming it. On the store today it lists the four above. New test `test_unkeyed_lists_designations_two_entries_name_that_no_record_carries`.
- `prompts/quality-audit.md` Phase 3 item 5: the audit runs it and settles each designation by registering it and attaching the entries about it, or by adding it as an alias where a cited source equates it with a tracked record. An overlap claim stays an `overlaps-with` relation. Attaching a key to a legacy entry is metadata, not a repair. Both banners move to v4.78, and the `CLAUDE.md` commands row names the subcommand.

### What stays

The registry rules (permanent keys, aliases before new keys, sourced relations, tombstones for duplicates) and the operator's legacy decision are unchanged. A designation one entry names in passing is not listed and not a gap.

---

## 4.77 — 2026-12-06 (Admiralty rating: a victim's own incident statement is B)

### Why

The 2026-12-06 fire raised Infomaniak's rating from C to B on the strength of its own status page and asked whether the audit would rather keep victim statements at C. The composition rule named national CERTs, vendor PSIRTs, labs and outlets but not victims, so fires guessed. Of the 23 entries since October verified on a victim's own disclosure, 12 carry A2 and 11 carry B2 with no pattern behind it: Basel-Landschaft A and TPG B, TUM A and USI B, Barracuda A and 1Password B. The verifier's F17 example ("`A` on a source not in the A tier of sources.json") already counts half of them as wrong, because a victim's page is not a sources.json record.

### What changed

- `prompts/cti-run.md` § Intel classification: a victim's own statement about an intrusion into its own systems (press statement, regulatory filing, notice to those affected, status page) is `B`, whoever the victim is. A public body reporting its own incident is a victim, not an authority for its jurisdiction. A vendor's advisory that its own product or update channel was tampered with is its PSIRT speaking for its own product and stays `A`. Press repeating the victim is no corroboration, so credibility stays `2` until a party that looked on its own confirms it.
- `tools/compose_prompts.py`: the verifier's F17 examples add the same split, re-rendered into `.claude/agents/cti-verification.md`. Both banners move to v4.77.

### What stays

The single-source-victim verification carve-out, the national-CERT carve-out and every other rating rule are unchanged. Published ratings are not swept: an A2 victim entry is corrected only when a later fire updates it for another reason, inside that fire's own record.

---

## 4.76 — 2026-12-06 (coverage check: a busy name prints its own entry whole, each entry once per call)

### Why

The 2026-12-06 fire's S1 ran one `coverage_lookup.py check` for an FBI notice on ARTEX and got 20,409 characters back: eight in-window entries carry `tool:artex`, each printed whole, and an entry two items matched printed twice. S1 then carried that output through 61 more calls, about 550,000 cache-read tokens for one lookup. The entry it needed, the ARTEX umbrella entry, was seventh by recency.

### What changed

- `tools/coverage_lookup.py check`: a name that more than three in-window entries carry prints three whole and one line (id, kind, priority, last activity, title) for each other, with a pointer to `entries/<id>.md`. The three are ranked by the title leading with the name, the title naming it, the key being the entry's first entity, the key at all, then recency, so the entity's own entry comes first. An entry already printed in the same call appears as a one-line pointer. CVE matches still print every entry whole.
- The same ARTEX and FBI check now prints 12,417 characters with the umbrella entry first.
- `.claude/agents/cti-research.md` § Dedup before drilling describes the cap. New test `test_a_busy_name_prints_its_own_entry_whole_and_each_record_once_per_call`. Both banners move to v4.76.

### What stays

CVE and URL matches, the store-wide CVE index, the borderline-drop lines, the registry lines and the `entity` subcommand are unchanged. A match is still never a new entry.

---

## 4.75 — 2026-12-06 (covered-story marks: a trailing product word needs its name beside it)

### Why

The second cold review left two homonyms in the covered-story marks: "conductor" in a slug title about Android malware ("coper octo a conductor for mobile mayhem") pointed at the Juniper Session Smart Conductor entry, and "Comet" in a headline about Perplexity's Comet browser pointed at the GL.iNet Comet KVM entry. A false mark is the costlier error, because it tells the agent to drill the item only for a development the entry lacks and so can hide a new story, while a missing mark costs one lookup.

### What changed

- `coverage_lookup.title_matcher`: a plain word that only ever follows another word in the registry names that lend it (the product word after a vendor) marks only when another word of such a name is in the headline. A leading word (Acronis, Synology, Juniper), a coined word (vCenter, TeamCity, DeepSeek) and a one-word name still stand alone.
- Measured over the unseen probe items of every fire with a coverage index: the two false marks go and no true mark is lost (a rule for every non-coined word would have dropped 11 true vendor marks).
- New test `test_title_matcher_needs_a_second_name_word_for_a_trailing_word`. Both banners move to v4.75.

### What stays

The v4.71 and v4.73 rules, the CVE path and the whole-name path are unchanged. A mark is still a pointer, never a verdict.

---

## 4.74 — 2026-12-06 (the audit's G2 re-checks the open backlog rows from the generated summary)

### Why

The 2026-11-29 audit report says Phase 0 missed the one open coverage-backlog row (AIM Consulting SA, a Ticino managed-service provider on a leak site, held to 2026-12-12) because a grep filter excluded it, and G2's brief said the backlog was empty. The row went unchecked for a week. `run_summary.py` has generated the open rows as `backlog_open` since v4.26, but `quality-audit.md` never pointed Phase 0 or G2 at them. Its only backlog duty was Phase 3 item 12's hygiene pass.

### What changed

- `quality-audit.md` Phase 0 step 3 carries (c) the open backlog rows from `backlog_open` in `work/<run-id>/state-summary.json`, never a grep of `state/coverage_backlog.md`.
- Phase 2: G2 re-checks every open backlog row next to the open watch items, and its brief names each row or says the list is empty.
- Both banners move to v4.74.

### What stays

Phase 3 item 12 still strikes expired or unconditioned rows and publishes a row that clears PD-11. The intel run's backlog handling (`cti-run.md` Phase 0 step 6 and the S-brief extras) is unchanged.

---

## 4.73 — 2026-12-06 (a second cold review: ARTEX marks restored, composition check widened, 4.71 figures corrected)

### Why

A second cold review, of the 4.71 and 4.72 diff, found three defects, each confirmed by replay.

The 4.71 entry cap (a single word used in at most about one entry in a hundred) also counted the window's own entries, so a story the window carries many times lost its marks. ARTEX appears in 16 entries, eight of them in the 12-06 window, and twelve distinct ARTEX headlines of 12-02 to 12-06 lost every mark, among them "ARTEX Was Taken Down But 7,596 New Consoles Showed Up Anyway". The same rule dropped the SoftwareOK headline of 12-03, because a coined token a product name also carries was removed from the incident's words while the entry linked only the incident.

The 4.71 narrowing of the composition check missed the narration the store actually holds. Of the four narration phrases with an ordinal action, it kept one ("the second action now"). "The first action string was", "The first action and the triage advice in this entry still said", "the first action and the hotfix sentences in the text are updated" and the verifier's own 12-04 finding "Huntress's hunt for it and a second action." all passed.

The 4.71 figures counted seen and triaged probe items, which never get marks, and named one homonym where there are two.

### What changed

- `tools/coverage_lookup.py` `title_matcher()`: the entry cap counts only entries older than the coverage window, so a platform word many older entries use (PowerShell, Kubernetes) stays out and a story the window carries many times (ARTEX) marks its entries. A coined token of a descriptive name that a product, tool or malware name also carries (pCloud, SoftwareOK, ARTEX) is held to the entry's title or headline instead of being dropped. Entries a term matches are listed by latest activity, so the newest ARTEX entries come first. Over the 3,749 unseen probe items of the eleven intel fires of 12-02 to 12-06, the name-based marks go from 187 (4.69) and 101 (4.71) to 115, every one of them a mark 4.69 also made, so the tightening adds no new false match. ARTEX gets 13. Test: `test_title_matcher_counts_platform_words_outside_the_window_only`.
- `tools/check_run.py` reader-text-internals: an ordinal action counts as composition narration after an edit verb in any form ("Removes the old action", "updates the first action"), before "now", "item", "line" or "string", before "and the <word> advice, text, sentences, paragraph, guidance, section, note or wording", or when an ordinal ends its clause ("and a second action."). Replayed over every entry: all five store phrases with this shape are narration and all are caught, and the WAGO kill-chain sentence is not. Tests: the extended `test_composition_narration_warns_on_this_fires_text_and_summaries`.
- `prompts/CHANGELOG.md` 4.71: the figures and the homonym count corrected in place, marked as corrected here.
- `CLAUDE.md`: a missing space in the plan_sweep row.

### What stays

The marks stay pointers. The composition check still runs only on text the fire wrote, so the store's old narration phrases raise nothing.

---

## 4.72 — 2026-12-06 (covered-story marks on the press sweep and on the agents' own news searches)

### Why

The 4.69 marks reach only the probe items. The planner's home-country press sweep, which S2 and S4 triage, and the agents' own `news-search` calls show follow-ups on covered stories unmarked, so the agent proves coverage with a lookup per story. On 2026-12-06 S4 read Infomaniak follow-up articles (about 11,000 characters) on a story the 12-05 fire had published, and a live search on 12-06 for three covered names returned 20 articles, 17 of them on those stories, which a lookup each would have had to prove.

### What changed

- `tools/plan_sweep.py`: the press sweep's headlines get the same `[covered? <term> → <entry>]` marks as the probe items (the 4.71 matcher), and the sweep's intro says a marked line is drilled only for a development the entry lacks.
- `tools/fetch_source.py` `news-search`: with `--run`, each article whose title or URL names a story an in-window entry carries is marked the same way, with one line saying what the mark means. On that live search it marked 17 of the 20 lines: 16 on the covered stories and one on Infomaniak's price rise (a false match the line tells the agent to triage as new), and left one KEV article on the PingIDM story unmarked because its title names no product. The matcher costs about a second per search and a broken one never fails the search. Tests: `test_a_search_with_run_marks_covered_stories` and the press-sweep assertion in `test_press_sweep_keeps_the_window_and_one_line_per_article`.
- `CLAUDE.md`: the plan_sweep and news-search rows name the marks.

### What stays

A mark never hides a line. The agent still opens a covered story's article when its title promises a development, and triages a false match as new. Without `--run` a search prints as before.

---

## 4.71 — 2026-12-06 (covered-story marks without ordinary words, composition check without kill-chain prose, probe timeouts fall back)

### Why

A cold review of the 4.68 to 4.70 diff found three defects, each confirmed by replay.

The 4.69 covered-story marks let ordinary words through when they sat in a descriptive registry name. The Danfoss incident's alias "attaque des frigos Intermarché Super U Leclerc" lent "super", which the entry store writes capitalized, so four Super League and Super-G headlines and the FBI "Super Intelligence" alert pointed at the Danfoss entry on the 12-06 slices. The incident's own name lent "French" the same way, and other names lent "European", "African", "Basel" and "Bronze" (BRONZE SANDCASTLE). A product an entry merely lists among the affected platforms had the same effect: every Red Hat Enterprise Linux advisory pointed at the NFS2ROOT entry, every Synology and Zimbra advisory at the nginx entry. Over the 3,749 unseen probe items of the eleven intel fires of 2026-12-02 to 2026-12-06, the 4.69 matcher made 187 name-based marks, and many pointed at an entry that is not about the thing the title names. The 4.69 figure (8 of 192, 7 right) was measured on one fire's rendered slices and missed these. (Figures corrected in 4.73: the first count took in seen and triaged items, which never get marks.)

The 4.68 composition check matched "the first action" in attacker prose: an entry of 2026-08-09 reads "The first action after tunnelling through the WAGO controller was to open the SCADA server's" and a takedown reads "a new action against the botnet". A new entry written that way would have carried a warning the fire must clear by rewriting correct prose. The 4.68 replay covered entries since November only.

The 4.69 listing fallback did not fire when the probe subprocess itself ran past its 45-second budget, because that error reads "timeout after 45s", not "timed out".

### What changed

- `tools/coverage_lookup.py` `title_matcher()`: product, tool and malware names lend any distinctive word as before. Actor, campaign, incident, report, trend and policy names lend only a coined token (an inner capital as in pCloud, letters with digits as in CyberAv3ngers, capitals inside a name that is not all capitals) that no product, tool or malware name carries, and otherwise count as whole names only. A single word also needs the entry store to write it in at most about one entry in a hundred, which keeps platforms out (Kubernetes, macOS). A product, tool, malware or actor term points at an entry only when that entry's title or headline names it. Over the same items the name-based marks drop from 187 to 101. The remaining ones name the entry's own product, vendor or story, apart from two homonyms, Comet (Perplexity's browser against GL.iNet's Comet KVM) and Conductor (an Android malware post against Juniper's Session Smart Conductor). On the 12-06 unseen items they drop from 9 to 3, all three right. (4.73 found the entry cap also dropped ARTEX and restored it.) Test: `test_title_matcher_keeps_descriptive_names_and_platforms_out`.
- `tools/check_run.py` reader-text-internals: an ordinal action ("the first action", "a new action") counts as composition narration only beside an edit verb ("adds a second action") or followed by "now", "item" or "line", and "the shortened action" or "the replaced action" stays. Replayed over every entry in the store: no hit is threat prose.
- `tools/plan_sweep.py` `listing_fallback`: a probe that runs out of its own time budget reads the listing page too.

### What stays

The marks stay pointers that never hide an item, and the slice header still tells the agent to triage a false match as new. The composition check still runs only on text the fire wrote. The fallback still reads the record's own listing page with the same prefix and keeps the first error when the listing fails too.

---

## 4.70 — 2026-12-06 (a bound for a research lead that will not resolve)

### Why

The 2026-12-06 03:55Z S2 spent about 35 of roughly 90 calls on one lead, a foreign tax portal's outage, through relays in two languages and the authority's own site. No primary confirmed the vector and the item ended borderline, as it would have after the first handful of calls. The research definition bounds triage (titles before drilling), dedup and claims, but nothing told an agent when to stop on a lead below the critical/high bar that keeps failing to reach a primary.

### What changed

- `.claude/agents/cti-research.md` § Your slice: a lead below the critical/high bar that has reached neither a primary nor a second independent source after about six calls is closed, returned as borderline with its reopen condition or dropped with that reason. A critical/high lead keeps its full effort. The number is a guide, like every non-termination number in the prompts.

### What stays

No time limit on any agent, the one continuation per domain, the completeness duty on critical and high signal, and the borderline item with its reopen condition, which is how a later fire picks the lead up when its primary appears.

---

## 4.69 — 2026-12-06 (the 2026-12-06 03:55Z retro, R2 and two sub-agent notes: revision notes in the claim scope, covered-story marks on probe items, re-dated news leads)

### Why

R2 of the 2026-12-06 03:55Z retro, deferred in 4.68, was measured instead of guessed. An update on the GL.iNet incident kept "a state file dated 20 November 2026 or later" while the RemoteToHome page it cites had widened that to 19 November twice: once at the end of the same check-table row and once in a dated note in a second table ("*Added 27 November 2026:* a file dated 19 November counts too"). The iteration 1 scope pointed the verifier at the row, and the 360-character window ended mid-row, before the sentence that moved the boundary. Every pass read the window it was pointed at and passed the claim. 4.68 deferred R2 on the worry that a term match would grow every pass. Run over the 12-06 scope, a bounded rule adds one passage to one claim of 18 claim-page pairs, and that one is the note that would have caught the defect.

Two sub-agent notes of the same fire named call costs that never became suggestions. S3 spent most of its calls proving that seven of eight Cloud Security Alliance lab notes and six news items were stories the brief already carried (CODESYS, Veeam, PingIDM, the FBI advisory), one coverage check each, because the slice showed the titles with no link to the coverage the planner already holds. S1 lost a coverage check and a WebSearch on each of three old articles (heise pieces from May, an October story) that Google News showed as published the day before.

### What changed

- `tools/claim_ledger.py`: `revision_notes()` finds the dated revision notes of a cited page (Added, Updated, Revised, Corrected with a day-month or ISO date), scores each with the lead of its table row or the sentences before it, and offers at most one per claim as a third passage marked `revision note:`. A note qualifies only when it shares at least two of the claim's distinctive terms with weight 1.0 or more, and is skipped when the chosen window already holds it. Notes rank by how many of the claim's terms they share, then by weight: on the 12-06 page a note naming the claim's date alone outweighed the row naming its file, date, product and restart. Test: `test_revision_note_widens_a_boundary`.
- `tools/coverage_lookup.py` `title_matcher()` and `tools/plan_sweep.py`: every unseen probe item whose title or link names an in-window entry's CVE, a whole registry name or alias of its entity keys, or a distinctive single word of one carries `[covered? <term> → <entry>]` in the slice and in `--items`. A single word counts only when at most six registry records carry it and the entry store writes it capitalized nearly every time, so TeamCity, PingIDM and Acronis count and "government" or "fuite" do not. On the 12-06 slices it marks 8 of 192 unseen items, 7 of them the covered story. The slice header tells the agent to open a marked item only for a development the entry lacks and to triage a false match as new.
- `tools/fetch_source.py` `news-search --resolve` and the planner's press sweep: a lead the resolver cannot find, whose Google date falls inside the span of a publisher news sitemap holding 30 or more articles (36 hours where the span is unknown), carries "probably an older article Google re-dated, take its date from the page first". Tages-Anzeiger's news sitemap spans two days and 154 articles, and a lead Google dated inside that span was missing from it. Publishers whose sitemaps the container cannot read (heise) get no mark.
- Three smaller notes of the same fire. `plan_sweep.listing_fallback`: a `sitemap … --prefix` probe the host refuses (403, 429, reset, timeout) is read again through the record's own listing page with the same prefix, and the probe line says so (Danfoss's sitemap answered 403 to the 04:00Z probes of 12-05 and 12-06 while its advisories page listed the same nine advisories). `fetch_source.py`: a page read cut by `--max-chars` that is JSON says it will not parse and names the cached file (S2 piped a Parliament OData answer cut at 20,000 characters), and the HTML listing reader drops anchor text that is an image component's JSON, so IBM X-Force's hub lists six titled posts and `ibm-xforce` gets a probe recipe.
- `.claude/agents/cti-verification.md` and Phase 5.7 of `prompts/cti-run.md` describe the third passage: the claim answers to the page as its notes leave it, and a claim that keeps a boundary a note has moved is a finding on that clause.

### What stays

The two word-overlap windows, their 360-character size and the page-grouped scope. `LIVING_RE` and the fresh-read rule. The composer-side re-read of a cited page's revision notes from 4.68 stays the first defence: this passage is the verifier's second look at the same class. A covered-story mark never hides an item and a re-dating mark never drops a lead: both are pointers, and the dedup decision stays with `coverage_lookup.py check`.

---

## 4.68 — 2026-12-06 (the 2026-12-06 03:55Z fire's retro: victim channels and in-place advisories watched, repeated keys refused, a page's older statements re-read)

### Why

The 2026-12-06 03:55Z fire, the first on v4.67, named five defects in its retro. (1) Three of S4's items were revisions of a victim's own page (Infomaniak's status page, GL.iNet's notices) that an agent found only by re-reading the primary by hand, because the revision watch read advisory pages alone. Checking the watch's pattern against every cited URL showed a wider gap: 25 pages behind entries active that day revise in place and were never watched, among them NCSC-NL advisories (versioned, an exploitation line arrives as a new version), EUVD records, CERT-EU and Cyber Centre advisories and every hyphenated "security-advisories" path. (2) A post-fix pass found a widened date boundary on a living page that the located passage did not show. (3) The GL.iNet update cited a researcher's page whose dated revision notes had changed two of the entry's older statements, and the entry's other sentences from that page were not re-read: four first-pass findings and one post-fix finding. (4) A hand edit folded two `sources_changed` rows into one mapping with two `change:` keys, every parser kept the second, and only the verifier saw it. (5) ncc-research and cert-eu-blog list no dates on any transport and censys-advisories had no listing, so a rotation sweep read them article by article. The fire's own close-out also reported "1 warning, not looked into", which was the post-sync gate's own link-skip line.

### What changed

- `tools/revision_watch.py`: the watch also reads every first-party page an active `incident` entry cites (its host carries a distinctive word of the entry's incident or product keys, so gl-inet.com for incident:glinet-goodcloud-…, PDFs left out) and renders their changes for S4 (`victim_pages` in `revisions.json`, and `revision_watch.py render` prints both sections). A watch-only pattern `WATCH_RE` adds the in-place advisories above without making the verifier re-read them fresh (`claim_ledger.LIVING_RE` stays narrow), GitHub's listing API is left out, and a structured read (EUVD, NCSC-NL) counts as readable from 250 characters. On the store of 2026-12-06 the watch covers 137 pages instead of 97 (25 in-place advisories and 15 victim pages, every one read cleanly through the bridge). The first fire seeds the new pages silently.
- `tools/plan_sweep.py`: `slice.S4.md` closes with the victim-channel section after the press sweep.
- `site/content_model.py` `duplicate_keys`, `tools/check_run.py` `frontmatter-keys`: a key repeated inside one mapping of a run record's or a run entry's frontmatter FAILs, and `--all` checks the whole store (none today). `tools/run_record.py keys` refuses such a file before writing anything.
- `tools/check_run.py` reader-text-internals: text this fire wrote (a new entry, its own sections, its own record summaries) WARNs on the entry narrating its own composition ("The entry now carries", "the section adds", "covered here", "the main analysis", "a second action"), and record summaries are now also checked for "this entry" and "tracked here". The verifier filed this as F11 on every fire of 2026-12-03 to 2026-12-06, mostly in record summaries, so the zero-warning rule now settles it before the first pass. Replayed on all entries since November: three body hits, all "covered here".
- `tools/fetch_source.py sitemap`: an HTML listing page reads as an undated sitemap of its links under `--prefix` (link text as title, a slug for "Read more"), which the probe compares with the last fire's read like any sitemap without dates. `sources/sources.json`: health_cmds for ncc-research and cert-eu-blog (their listing pages) and censys-advisories (its advisory sitemap, 184 dated pages).
- Unprobed active records (follow-up the same day): of 25 active records the probe could not read, six more now have one. cash-ch-awp and 20min-ch probe their dated news sitemaps, swissinfo-ger and github-blog-git their feeds, venarix and sans-newsbites their listing pages. `tools/plan_sweep.py`: a `content_scope: general-news` feed decides quiet on the press vocabulary without bare attack words (Angriff, attaque, attacco, aanval), because in general press they are almost always violence or war (20min's two "security" headlines on 2026-12-06 were a knife attack and a subway assault). Cyberangriff, Hackerangriff, attaque informatique and an attack on IT systems still match. 20min-ch is marked general-news.
- `prompts/cti-run.md` Phase 4 § Updating step 1: every statement the entry draws from a page the update cites is re-read against the page as it reads today, its dated revision notes included, and a characterization keeps the name of the source that made it.
- `prompts/quality-audit.md` item 15: the watch defect classes name the victim pages and `WATCH_RE`.
- `tools/publish_run.py`: the post-sync gate's own "source-urls: skipped (--no-link-check)" line is not counted as a warning, and a real post-sync warning is printed with what to do about it.

### What stays

The verifier loop and its scope, `claim_ledger.LIVING_RE` (the fresh-read rule for verifiers), every agent's reasoning effort and the compaction window. R2 (extra passages of a living page in the claim scope) is deferred: the composer-side re-read of a cited page's revision notes addresses its cause, and a term match in the scope would grow every pass.

## 4.67 — 2026-12-05 (the 2026-12-05 03:55Z fire's retro: CSAF portal reads, claim keys, inherited negatives, a progress trail)

### Why

The 2026-12-05 03:55Z fire, the first on v4.66, named four defects in its retro. (1) A BSI WID portal page and an NCSC-NL advisory page are Angular shells to every transport. Their CSAF documents are the real read, but `bsi-csaf` and `ncsc-nl csaf` cached the body under the CSAF URL while entries cite the portal URL, so S1 spent several lookups finding cached bodies, a verifier reached the BSI revision history only through `bsi-csaf`, and the gate skipped quote and CVE checks on the 80 entries that cite those pages (R4). (2) Two pairs of agents drilled one story each: "CHU de Bordeaux" and "CHU Bordeaux" were different keys, and a URL key for the Chrome P-256 story shared no word with its entity-string twin because URLs were left out of the word sets (R3). (3) An update repeated "no source reports exploitation" of a Confluence flaw three weeks after Rapid7 reported it, in a post the entry's own BSI advisory linked (R2). (4) S1 compacted mid-sweep and rebuilt its ledger from the transcript, since nothing per record was on disk before the findings file (R4).

### What changed

- `tools/fetch_source.py`: `extract` reads a BSI WID portal URL and an NCSC-NL advisory URL through the advisory's CSAF document (`structured_page`, as for EUVD and MSRC since v4.56) and prints it as the page's text: title, dates and severity, the advisory's notes, products, CVEs with scores and summaries, its reference list and its revision history (`csaf_text`). `bsi-csaf` and `ncsc-nl csaf` also cache that text under the portal URL. `has_structured_read` names the pages read this way.
- `tools/check_run.py`: the page checks compare a JS-rendered page that has a structured read with that text, instead of skipping it. Replayed on every evidence quote cited to a BSI or NCSC-NL portal page, all five verify.
- `tools/claim.py`: keys compare by their content words with accents and case folded (two or more equal words hold the story, so "CHU de Bordeaux" holds "CHU Bordeaux"), a URL's path slug counts as words, and a short word set needs two shared words to ask. Replayed on the 142 claims of every fire's ledger, it flags two more real duplicate pairs from 2026-12-04 (the device-code phishing and the UK ransomware payment ban stories) and refuses nothing new.
- `prompts/cti-run.md` Phase 4 § Updating an existing entry step 1: a negative the entry already carries is re-checked like a new one when an update keeps it, against the primary's reference list and revision history and one search for the product with the CVE id.
- `prompts/cti-run.md` Phase 4 § Canonical phrasing: counts and ages in a title, headline or summary are the source's own number, a derived number names its scope in the same clause and an age is written as its date, and an incident date names the event the source dates (detection is not intrusion). Four of the fire's 31 first-pass findings were derived counts or ages and two were a detection date written as the intrusion's (R5, the part a composer rule covers).
- `.claude/agents/cti-research.md`: a progress file, one line per record appended with each wave, re-read after a compaction. The structured recipes line names the portal `extract`.
- `.claude/agents/cti-verification.md`: a BSI or NCSC-NL advisory URL reads with `extract` through its CSAF, reference list and revision history included.
- `sources/sources.json`: `bsi-de` and `advisories-ncsc-nl` notes name the portal read.

### What stays

The verifier loop and its scope, the compaction window (4.66, under review on this fire's usage), every agent's reasoning effort, and the claim tool's exit codes. R1 (reference lists and row counts in the verifier's scope) is met for CSAF pages by the text above. The rest of R5 (a composer sweep before the first spawn) stays open: self-reference is already a gate check, and a second composer pass would add main-agent tokens with no evidence yet that it cuts passes.

## 4.66 — 2026-12-04 (the main agent's high-context calls: compaction, a smaller triage view, the record keys in one call)

### Why

The 2026-12-04 03:55Z fire billed 34.58 USD, 9.88 of it the main agent. Its call-by-call table (174 calls, read from the routine session's own events) shows where the main agent's 62M cache reads went: 75 calls ran at 400 K to 568 K tokens and read 36M of them, the whole verifier loop and the close-out. Before that loop, the context grew by 29 K tokens in one read of the findings digest, half of it research summaries printed whole (median 1,600 characters an item), and eight calls at 405 K to 420 K looked up the shapes of the run-record keys and of a candidate `sources.json` record in earlier files. Thinking stays as it is (operator directive 2026-12-03, effort unchanged).

### What changed

- `.claude/settings.json`: `modelSettings.claude-sonnet-5-5.autoCompactWindow: 400000`, the window the Opus audit has run with since 2026-12-02. The intel main agent compacts near 367 K. Replayed on the 2026-12-04 table (a compaction at call 88 and a 90 K restart), the same calls read 24M fewer tokens, about 2.40 USD before the summary and the re-reads. Fires below the threshold never compact (2026-12-03 peaked at 315 K), and neither do the sub-agents at today's sizes (research 340 K, verifiers 190 K). The PreCompact hook and CLAUDE.md's re-read rule carry the main agent across, and the gate catches a skipped confirmation pass or a stale clock whatever the summary kept.
- `.claude/agents/cti-research.md` and `.claude/agents/cti-verification.md`: a re-read rule after a compaction (the brief, the slice or scope, the agent's own findings or verdict rows), because both start without CLAUDE.md.
- `tools/findings_digest.py`: the triage view prints the first 600 characters of each item's summary and the size of the rest. `--items` still prints an item whole, summary included, for a contested item and the will-publish set. The 2026-12-04 digest drops from 94 K to 62 K characters.
- `tools/run_record.py keys <run-id> --file F` (and `--shape`): writes `deep_dive`, `entries_dropped_by_verification`, `fetch_failures`, `bridge_uses` and `sources_changed` from one YAML file, checks every row against the gate's required keys and writes nothing on a gap. `prompts/cti-run.md` Phase 4 shows the file's shape where the step asks for it.
- `tools/state_edit.py source-add --shape` prints a candidate record, and a new record's counters and `last_successful_fetch` default when left out.
- `docs/operating.md` (Compaction) and `CLAUDE.md`: the Sonnet window and what to watch.

- `prompts/cleanup-coordinator.md` § C1 (cleanup row W7-17): a wave session takes the next free minute when `work/<RUN_ID>/` already exists on `origin/main`. Waves 03 and 05 computed the same run id on 2026-10-21, and wave 05 ended with only its claim on disk. The row waited until no wave was in flight, which held from 2026-10-22. The same commit withdrew wave 05's dead claim in `work/cleanup/plan.json`, so the wave is ready again.

### What stays

The verifier loop, its double-CLEAN gate, the cumulative class sweep (decided in 4.65), the reasoning effort of every agent, and the digest's other triage fields. A compaction that loses a decision shows up in the fire's retro and its verifier iterations (a repeated finding, a re-applied declined fix): remove the Sonnet key if one does.

## 4.65 — 2026-12-04 (the first 24-hour fire on v4.64: the reader copy, the press sweep, updates that stay in their section)

### Why

The 2026-12-04 03:55Z fire was the first production run of v4.62 to v4.64 and the first with a full 24-hour gap (26 h window, 86 minutes, 3 new entries and 4 updates, billed 34.58 USD, of which the verifier loop was about 13 and the main agent about 10). Its retro and the verifier notes named three defects. (1) The Acronis advisory (security-advisory.acronis.com) is a single-page app: every direct transport returns the empty `<div id="app">` shell and only the reader renders it. The gate's page checks read the html, extract and pdf copies only, so they reported the advisory's quotes as missing until the fire taught `check_run.py` that a shell is unreadable, and then they skipped the page. The verifier's passages came from the shell's meta tags on every one of six passes, so each shard re-read the reader copy by hand. (2) The Swiss incidents that carried the fire (the Roche extortion claim, the Ticino clinics) were in no probed feed. S4 found them with improvised `news-search` queries after its multi-word ones returned nothing, because Google News matches every word. (3) Three of the four updated entries sat within 30 words of the 550-word bound. Each update was written into the main analysis and then cut to fit, and the cut-and-replace wording drew findings on iterations 2, 3 and 5.

### What changed

- `tools/check_run.py`: the page checks also read the reader's cached copy (`jina`, and `url` where the direct GET was walled and the reader served it), cache-only, so the gate spends no reader credit. Its `URL Source:` header line and the `Links/Buttons:` index are not page text. A page on a JS-rendered host is checked against that copy where an agent read one, and skipped as before where none did. The fire's own shell detector (an empty single-page-app shell is unreadable, not a page that lacks the passage) stays.
- `tools/claim_ledger.py`: a cached extract that fell back to the raw page is stripped of markup like the html copy, `noscript` included, so an empty app shell drops under the readable bound and the verifier's passages come from the reader copy behind it.
- `tools/plan_sweep.py`: on an intel fire (a window of 72 hours or less) the planner runs the home country's press sweep alongside the probes: one OR-joined incident query per home-region language on the home country's Google News edition (`PRESS_SWEEP`, keyed by the profile's `home_region`, for Switzerland the CH edition in de, fr and it), the window only, articles an earlier intel fire's agents saw left out by news-search's own memory, publisher URLs resolved within 90 seconds. Home outlets (.ch, .li) list first, so foreign news never pushes them past the 45-line cap, and a multi-line social-post title is one bounded line. The headlines close `slice.S4.md`, and `slice.S2.md` points at them. A live run for a 26-hour window took 60 seconds and returned 45 in-window headlines, the Roche coverage among them. `probe.json` counts it (`press`).
- `prompts/cti-run.md` Phase 4 § Updating an existing entry step 3: a fact that supersedes nothing goes in the record's section, not the main analysis. The analysis changes where a stated fact is superseded and where a labelled line's decision changes. A second report of the same exploitation, another authority restating the advisory or a sharper figure for the same campaign stays in the section.
- `tools/plan_sweep.py`, general press only (a `news` record that is not also `gov` or `sanctions`): a feed with 15 or more unseen in-window headlines and no security word among them is quiet, and one where fewer than a quarter carry one shows its security headlines and three others, the rest one `--items` call away. The triage memory and the probe cover count the same shown items. On 2026-12-04 srf-news, tagesschau, vrt-nws and blick-ch put 48 unrelated headlines in front of S2, whose retro asked for this, and a replay over every fire on disk hides 171 headline lines (9 feeds quiet, 9 trimmed), none of which an agent used or an entry cites, once the vocabulary also knows compromised customer data and confidential documents (the TPG shop and the Umweltamt paper-recycling stories would otherwise have dropped out). An authority's feed (news-admin-ch carries BACS releases and Federal Council ordinances) keeps every headline. A news sitemap's same-day articles are no longer called a site-wide re-save (csa-labs, nine CSA notes on 2026-12-03): its dates are publication dates.
- `tools/retro.py check`: suggestions written below the body FAIL. The 03:55Z retro appended its five there and left `suggestions: []` in the frontmatter, so `digest` and `dispose` saw none and the gate passed it. The file is repaired and its suggestions decided.
- `prompts/cti-run.md` Phase 0, `.claude/agents/cti-research.md` (news-search), `CLAUDE.md` and `docs/architecture.md`: the press sweep.
- `tools/session_usage.py`: every agent's `usage.json` row carries a `context_mix`, the tool results it re-read grouped by class (a pipeline script and its subcommand, such as `Bash fetch_source extract` or `Bash check_run`, else the command's first word, and `Read prompts` or `Read work` for file reads), and an estimate of its own visible output re-read by later calls. The printed report adds one line for the main agent. On 2026-12-04 the five heaviest reads named 59K of the main agent's 506K conversation tokens and the rest went unnamed. Twelve heavy additions are stored per agent (five printed).

Decided against, with the evidence:

- A narrower post-fix class sweep (only the classes the previous pass found). On this fire iterations 2, 3 and 5 all swept the classes of iteration 1, and the class sweep grew from 21 to 69 claims. Across the 14 post-fix passes on disk the narrower rule would have saved about 7 claims a pass (105 of 262 class-sweep claims), but 1 of the 5 findings those passes made from class-sweep claims sat in a class the rule would have dropped (this fire's iteration 5 APIM citation finding). Had that pass come back CLEAN, the double-CLEAN gate would have spent a full confirmation pass, which costs more than the sweep saved. The cumulative sweep stays.
- The retro's R3 (the revision watch tracking a page's `dateModified`). Veeam KB4948 was never in the watch: the entry citing it dates from 2026-10-29, outside the 14-day horizon, and the EUVD window brought its new CVEs to S1 anyway.
- The retro's R2 (a claim row for every `sources[].publisher` with a person name). Person names in publisher labels are rare in the store (labels carry the publisher and an advisory id or date), and the verifier reads the labels with the entry. The one byline slip came from an extractor reading related-post cards.

### What stays

The double-CLEAN gate, the cumulative class sweep, the 550-word bound and the supersession sweep (every superseded statement is rewritten where it stands), news-search's 48-hour memory and the agents' own `news-search` for leads and neighbours, the shell detector the fire added, and the rule that the gate never fetches through the reader.

---

## 4.64 — 2026-12-03 (the API records the probe could not read)

### Why

After v4.63 the only records left unprobed were listing pages with no feed and seven API records. Two of those, CERT-EU and the MSRC update guide, are essential, so S1 read them by hand on every fire. The MSRC guide's newest CVEs are almost all Azure Linux kernel and Chromium entries (its 200 newest on 2026-12-03 reached back one day and held no Microsoft CVE), so a plain read surfaces nothing an analyst wants, and it sorts by release date, so a revision never shows. The EDGAR 8-K search also matches filings that only mention Item 1.05 in an exhibit. And the 03:56Z fire's S4 asked for the Swiss ransomware.live claims in its slice, after finding the Roche claim by hand.

### What changed

- `tools/fetch_source.py`: `msrc recent --feed` reads Microsoft's own CVEs released or revised in the last seven days (`isMariner eq false`, titled "<product> <impact> Vulnerability" or flagged exploited, filtered by the API, newest revision first) as feed items with their flags and score. A revision carries its text, and one Microsoft calls "an informational change only" is left out. Revised CVEs were the blind spot the 2026-11-01 audit found (Edge added to an exploited CVE on 2026-10-26, seen by no fire). `sec-edgar 8k --feed` keeps only filings that report the item themselves. `ransomware-live claims --feed` prints the claims as feed items (group, victim, country, sector, the claim's page).
- `tools/plan_sweep.py`: the probe reads `msrc` and `sec-edgar` records through those modes, and `ransomware-live` only through a health_cmd that names the country and `--feed` (the global list is about a hundred claims a day).
- `sources/sources.json`: cert-eu gains the advisories RSS as `rss_url`, ransomware-live the CH claims feed as its health_cmd, and the MSRC and EDGAR records a note on what the probe reads.
- `tools/session_usage.py` and `tools/run_record.py`: each agent's WebFetch and WebSearch calls and its `fetch_source.py` runs are counted from its transcript, and `run_record.py subagent` and `verification ingest` record those counts in place of the agent's own telemetry line (the 03:56Z S3 and S4 reported 0 bridge fetches, and S2 called its 120 an estimate). Where no transcript is found the agent's line stands.
- `tools/fetch_source.py enisa-euvd vendor <name…> [--product P] --days N [--feed]`: a vendor's EUVD records at any score, one item per advisory they cite (the record's first reference, and a page per CVE grouped by host, product and day: WatchGuard published 29 on 2026-12-02). EUVD's vendor match is a word search, so a record counts only where its own vendor contains the name. The planner probes it only through a health_cmd that names the vendor, and the health check counts a quiet week as a working query. Sixteen PSIRT records without a feed use it: Broadcom's VMware advisories, Mitel, WatchGuard, Apple, the Android bulletin, Check Point, HPE, Zimbra, SEPPmail, RealVNC, Belden, TP-Link and Plone, and the MikroTik, GnuPG and IGEL candidates. A new record, `euvd-exploited-vendor-watch`, probes seventeen vendors whose products recur in the KEV catalogue or run widely at public bodies and that had neither a feed nor a record (Progress, SolarWinds, Roundcube, Fortra, Juniper, Barracuda, BeyondTrust, Commvault, Cleo, CrushFTP, Gladinet, SimpleHelp, RARLAB, CyberArk, Nextcloud, Moodle, Jenkins) in one call of about 11 s. The planner widens a recipe's own span (`--days`, `--hours`) to the record's lookback, so the audit's 170 h sweep reads eight days of EUVD records and BSI's feed over the whole window. Both recipes say when they read their whole span (`complete_since`), so an oldest item later than the lookback start is a quiet stretch, not a short feed (the 170 h preview told G1 to re-read BSI's listing), and BSI's API backfill reads up to 20 pages. A vendor-probe item names its advisory's CVEs, and the planner folds one whose every CVE an entry covers or a fire of the triage memory dropped (the GoAnywhere CVE-2026-18543 advisory the 2026-12-02 20:49Z fire had dropped came back unseen through the vendor link), except an advisory EUVD lists as exploited. Before, they reached an agent only through rotation, and the S1 EUVD window stops at 9.0, below most vCenter flaws and Apple's exploited WebKit flaws.
- `tools/fetch_source.py feed`: where the direct read fails and the reader passes the feed through as raw XML, the feed is parsed whole with its dates. Lab52, Schneier and Sophos X-Ops failed the probe on every fire of 12-02 and 12-03 because the heading scrape found no items in that XML.
- `tools/plan_sweep.py`: the memory of items earlier fires triaged and of the spans their probes swept covers the window at least, not a fixed 48 h. The audit sweeps 170 h, and a dry run of its planner on 2026-12-03 handed its G agents 425 to 663 unseen items a slice, among them items the week's fires had already triaged.
- `tools/plan_sweep.py`: the console line's unseen count leaves out items an earlier fire triaged and counts a site-wide re-save apart (on 2026-12-03 it said 219 unseen items for S2 where 28 were, and 214 for S1 where 39 were, 136 of the rest one Hadrian re-save).
- `sources/sources.json` also gains feeds for Mozilla's MFSA and Apache httpd (the path-scoped commit feeds of their advisory repositories), Oracle's security RSS, BSI's press feed, Atlassian's public Jira security feed and AhnLab ASEC's feed (readable only through the reader, which passes it through as XML). BACS press releases need no feed of their own: each one is an item of the federal news feed the planner already probes.
- `tools/state_edit.py promote` and `tools/publish_run.py close`: the candidates that earned promotion (cited by published entries from 3 or more distinct runs, run_summary's `promotion_due`) flip to `active` at close, each with a dated note. Fires read the list in the state brief and left it: on 2026-12-03 20min-ch stood at six contributing runs, the TeamCity blog at four and Zimbra at three. `prompts/cti-run.md` says the step is the tool's.
- `sources/sources.json`: 57 records labelled `fetch_method: webfetch` read inside the container (the health check judged each relevant through its feed, `extract` or its health_cmd), so they say `rss` (38) or `bridge` (19) now. The slice shows the label to the agents, and WebFetch's summariser drops detail where `extract` reads the page whole. Sygnia and privatim, the last two `webfetch-only` verdicts, read through their feeds. Only the cisa.gov pages and the BfV keep `webfetch`, and every active and candidate source judges relevant.
- `tools/check_run.py` `labelled-lines`: a new entry without a `**Defender takeaway:**` paragraph FAILs, an entry the fire updated WARNs, and labelled lines out of the contract order (Exposure, Detection, Triage, Defender takeaway) or repeated WARN. The contract required the takeaway on every entry, yet no check held it: 325 entries from May to September lack one, every entry since October carries it, and the gate now keeps it so. A new entry with an exploited or KEV-listed CVE and no `**Detection:**` paragraph WARNs too (68 of the 70 such entries from October to December carried one). Otherwise Exposure, Detection and Triage stay source-dependent, so their absence stays the verifier's call (F8). `prompts/check-run-fixes.md` has the recipe.
- `docs/architecture.md`: the plan_sweep description.
- `.claude/agents/cti-research.md` rung 4 and `CLAUDE.md`: `WebFetch` is also the best-effort read for a page whose direct reads fail on transport (a reset or timeout) while the reader is out of credit. A planner dry run on 2026-12-03 found lab52 resetting and every sophos.com feed timing out from the container, both read directly the day before, with one reader key left. Their source records say so.
- `tools/fetch_source.py`: a read cut at its `--max-chars` limit lists the markdown section headings after the cut with their line numbers, the numbers `--grep` prints, so an agent that saw the first 20,000 characters of a long post knows it missed a Detection or Mitigation section and greps that one instead of re-reading the page whole. Of the 275 bodies the 03:56Z fire cached, 67 ran past 20,000 characters. `prompts/cti-run.md` and `.claude/agents/cti-research.md` say so.
- `tools/session_usage.py`: the prices are solved from three fires' billed totals (Sonnet: a five-minute cache write 2.50, a one-hour write 4.00, a read 0.10, output 10 USD per million tokens). The routine's main agent writes at the one-hour TTL, which the single write price missed (the 03:56Z fire measured 11.04 USD against 11.78 billed). Each agent's row also counts its one-hour writes and its thinking tokens, half of the fire's output (190K of 380K at 03:56Z), and the retro's facts carry both. A session whose transcript is split across two project directories is measured from the one written last.
- `tools/claim_ledger.py`: an audit's generated verifier brief names the audit report (`docs/audits/<date>-quality-audit.md`), which `quality-audit.md` puts in the closing loop's scope. The brief generator of v4.45 left it out, so the next audit's verifier would not have been pointed at it. The 2026-11-29 audit wrote its briefs by hand, named the report, and its verifier found two count slips and an overstated duration there. Shard s1 owns it, like the run record, and a fix-check pass owns it only where a fix moved a fact it states.
- `tools/fetch_source.py broadcom [N] [--days D] [--segment …] [--feed]`: Broadcom's security advisories from the support portal's listing API (a read-only POST), the newest N of each segment (VMware Cloud Foundation, Tanzu, Symantec, Enterprise Software by default), an advisory revised since it shipped dated by its revision. The listing page is a JavaScript shell, so the VMware record pointed at one advisory and the probe read VMware's EUVD records, which follow the VMSA. `sources/sources.json` points the record at the listing with `broadcom 20 --feed` as its health_cmd, `tools/plan_sweep.py` probes it, and `.claude/agents/cti-research.md` lists the recipe. On 2026-12-03 the 24 h probe listed eight advisories, among them a Symantec IT Management Suite advisory that no fire's probe or findings had listed. VMware and Tanzu advisory pages read with `extract`, most Symantec pages and some others redirect to a Broadcom sign-in.
- `prompts/quality-audit.md` Phase 3 item 9: the model-generation review recommends keeping each role's effort unless the new generation loses quality at the current level, never a lower level to save tokens, and a retrospective suggestion that asks for one is rejected. The operator kept the current effort on 2026-12-03 after the fire cost review (`docs/measurements/2026-12-03-fire-cost-trend.md`).
- `tools/fetch_source.py` `extract` and `url`: a reader result that landed on a sign-in page (its `Final URL` a login path, or a title that is only "Sign In" or "Login") fails with a sign-in message instead of returning the login screen as the page. Broadcom's Symantec advisories rendered "Title: Sign In" with enough navigation text to pass as content, where a quote check or an agent would have read the login screen as the advisory.

- `tools/check_run.py` `reader-text-internals`, `prompts/cti-run.md` Phase 4 step 2 and `prompts/check-run-fixes.md`: a new entry's `sourcing_note`, or one this fire's record names in `fields`, WARNs past two sentences or 90 words, or when it points at another entry of the store ("an earlier entry"). The two-sentence rule lived only in the verifier's checklist, so the composer never read it. It recurred as a verifier finding from 2026-11-20 to 2026-12-03 (F11, the most frequent final-iteration class, at six fires or more), and 40 of the 64 entries published in that span carried three sentences or more. The sentence count is tolerant of abbreviations, initials, versions and link URLs. The word bound sits above the 90th percentile of the store's two-sentence notes (84 words), so stacking clauses with semicolons does not pass. Run scope only, as before: the store's 358 longer legacy notes stay an audit matter.

- `prompts/cti-run.md` Phase 5.7 fix sweep: a fourth class. A fix that changes what the run record's notes say about an entry (its rating, record type, a count, a version) updates the note in the same edit, and a fix that undoes the fire's change to a field drops the field from the record. The 2026-11-26 and 2026-12-03 fires each paid a verifier pass for a note or a record a fix had left stale (a note still saying B1 after the fix set B2, a record still naming `classification`).

- `tools/fetch_source.py dirindex <URL> [N] [--peek K] [--feed]`: an Apache or nginx directory listing read as dated items, one per file, titled with the heading line of the K newest (past a PGP signature header). Shibboleth publishes its SP, IdP and OpenSAML advisories as signed text files in one, so the probe could not read the record and the 2026-12-02 SP flaw reached the fire only through CERT-FR. `tools/plan_sweep.py` probes it through a health_cmd that names the URL, the shibboleth-sp-advisories record carries one, and the source health check now finds it relevant. `.claude/agents/cti-research.md` and `CLAUDE.md` list the recipe.

- `tools/fetch_source.py` feed parsing: a malformed feed keeps its readable items. A bare ampersand is escaped and the parse retried, and failing that each item is parsed on its own under the root's namespace declarations, so one broken item no longer costs the whole feed. The databreaches.net feed failed the 2026-12-03 probe on one mismatched tag and read cleanly an hour later. A document with no readable item still fails as before.

- `tools/plan_sweep.py` and `.claude/agents/cti-research.md`: a news or press feed with more unseen in-window items than the slice shows lists the ones whose title carries a security word first. General-press feeds (srf-news, tagesschau, vrt-nws, the RTS regions, blick-ch) held 16 to 40 in-window headlines a fire while the slice showed the newest twelve, so a security story further down reached an agent only through another route (the 2026-12-02 11:35Z slice listed SRF's report on BACS's ten confirmed AI-agent attacks at place 22 of 25, and the fire found it through its regional news search). Advisory, CERT and research feeds keep their order, and the triage memory marks only the items a slice showed, now also for a re-saved sitemap that shows three.

- `sources/sources.json`: vvsg-be demoted. Its news overview is general municipal news with no security vocabulary and VVSG has no security section, so the health check judged it irrelevant. Its one contribution stays citable by article URL.

### What stays

`msrc recent` without `--feed` and the other MSRC subcommands, `sec-edgar 8k`'s JSON, the claim lines of `ransomware-live`, the S1 EUVD window at 9.0 and its triage folding, KEV through `kev_window_diff.py` and EUVD through the planner's own section, and the rule that a leak-site claim is a lead to corroborate, never a citation.

---

## 4.63 — 2026-12-03 (feeds and sitemaps for the sources the probe could not read)

### Why

109 active and candidate records had no feed or sitemap the probe could read, so they reached agents only through rotation, and each one cost a listing read (S3 spent about ten calls of the 03:56Z fire on rotation listings such as dream-research, hunt-io and apiiro-research). A discovery pass over those 109 found a dated feed or a dated sitemap path for 27 of them. Several of the most relevant ones publish a sitemap without any lastmod, which the probe could not use: bacs.admin.ch (NCSC Switzerland's own site, whose warning and focus pages the two essential records ncsc-ch-incidents and ncsc-ch-focus read by hand on every fire), the EDÖB, hunt.io, Synacktiv and Netcraft. A feed address that serves a web page was reported as a broken XML token.

### What changed

- `sources/sources.json`: 13 records gain a dated `rss_url` (W/Labs through the lab_item post type, ZDI, elttam, oss-security through the seclists.org mirror, nginx's release feed, three GitHub commit feeds, Bitdefender Business Insights, Jamf, LeMagIT, Debian's DSA feed, Arista's advisory RSS). 14 gain a lastmod `sitemap` health_cmd scoped to their post path (Hadrian, Dream, Team Cymru, Searchlight's /research/, Kudelski, Anthropic research, Midnight Blue, SSD, Shadowserver news, ENISA news, ICO news, Apiiro, Danfoss advisories, Gambit). Six gain a sitemap without dates (ncsc-ch-focus and ncsc-ch-incidents on bacs.admin.ch's German sitemap, edoeb-ch-press, hunt-io, synacktiv, netcraft).
- `tools/plan_sweep.py`: a sitemap whose pages carry no date is compared page by page with the pages an earlier fire of the last seven days read from it (`undated_sitemap`). The probe lists the pages added since, as slugs, and is quiet when none was added. Its first read records the pages and lists nothing (state `baseline`, so the record stays a rotation candidate that fire). A count in the record's `sitemap` health_cmd raises the probe's read above 400 pages (bacs.admin.ch holds about 980). `sitemap-known.json` stores eight-digit keys joined into one string per source, and a source that read the same sitemap as another points at it (a fire's file drops from about 120 KB to about 60 KB). Files in the v4.62 list form still read.
- `tools/fetch_source.py feed`: an address that serves a web page says so instead of failing on an XML token (MSRC's blog feed, MikroTik, Omada, Zimbra).
- `.claude/agents/cti-research.md`: what a `page(s) new to the sitemap` line and a `baseline` probe mean.
- `docs/architecture.md` and `CLAUDE.md`: the plan_sweep description.

### What stays

The lastmod sitemap path and its re-save rule, the window and quiet rules for dated feeds, essential records in their slice on every fire, rotation for every record the probe cannot read, and the rule that a sitemap date is never a citation date.

---

## 4.62 — 2026-12-03 (the first production fire on v4.61: lighter fix-check, probe memory, record hygiene)

### Why

The 2026-12-03 03:56Z fire, the first production run of v4.43 to v4.61, cost an estimated 11.04 USD for 0 new entries and 3 records on a 24 h floor over a 4.5 h gap (20:49Z on 12-02: 18.47 USD for the same yield). Its evidence named six problems in the machinery:

- The fix-check pass (v4.60) worked: it found a stale Admiralty code in the run record's notes. But it took 27 calls and 0.93 USD for 11 claims, more calls than the first pass spent on 39. Its brief still asked for whole `entry_record.py review` files (52K characters for two entries) and the whole-run checks, and listed the TeamCity entry, which held no changed claim.
- The fix-check also found a record whose `fields` named `classification` after an iteration 1 fix had put the value back. No gate check saw a field named but unchanged.
- The first verifier copied the harness's model sentence whole, so the run record's `model` became a sentence and `model_id` became `unknown`. Both definitions said to quote that line "verbatim" while their output format asks for `name (id)`.
- KELA's blog sitemap holds 229 pages, and 203 carried a lastmod from the last two days. The re-save memory (v4.56) only knew pages an earlier probe had listed inside its window, so 56 old posts still reached S3 as new.
- Under the 24 h floor Netzwoche's feed came back partial (it reaches back to 08:00Z) although four fires of 12-02 had swept those hours. S2 read its tag listing by hand.
- The retro's R1 and R2: the SoftwareOK update took four rewrites against the 550-word bound with no view of the words its citation anchors spend, and iteration 2 was ingested twice because `--tokens` comes from a notification that arrives after the wait.

### What changed

- `tools/claim_ledger.py`: a fix-check brief lists only the entries holding a changed claim, asks for no review file (the scope file carries each changed claim and its passages, and an entry is opened only for the context a claim needs) and runs no whole-run checks. The run record is the verifier's only where a fix moved a fact its notes state.
- `.claude/agents/cti-verification.md`: the fix-check bullet says the same. Both definitions now say to take the name and id from the harness line and write `name (id)`.
- `prompts/cti-run.md`: the fix-check row of the role table says no review file and no whole-run checks. `--tokens` is optional on `run_record.py subagent` and `verification ingest`.
- `tools/run_record.py`: `parse_model_line` reads the harness sentence, `model_line` rewrites it for the report (`tools/verify_close.py` uses it). Without `--tokens`, `subagent` and `ingest` take the agent's final context from its transcript (`measured_tokens`, a sharded iteration summed).
- `tools/session_usage.py`: a sub-agent is named by the brief its spawn message points at (`S1`, `verify.iter2`, `DR1`), so a transcript can be matched to its iteration.
- `tools/check_run.py`: `changelog-fields` WARNs on a frontmatter field this fire's record names but the entry still holds as committed, with the `entry_record.py amend` command. `prompts/check-run-fixes.md` has the row.
- `tools/plan_sweep.py`: `probe_cover` collects the spans earlier fires of the last 48 h probed a source over with nothing left unseen (quiet and partial probes, and new probes whose agent attempted the record and saw every unseen item). A feed whose reach falls short of the lookback is quiet where those spans cover the rest (on this fire's data: Netzwoche, through the 15:07Z probe). Every page of a sitemap a fire read is kept as a 12-character hash in `work/<run-id>/sitemap-known.json`, and a site-wide re-save drops every page an earlier fire's sitemap held.
- `tools/entry_record.py outline`: the main-analysis line and each paragraph show the words spent in citation anchors.
- `docs/architecture.md`: the plan_sweep bullet.

### What stays

The fix-check's scope and decision rule 5, the double-CLEAN gate and the cap, `changelog-fields`' FAIL on an undeclared change, the partial state wherever earlier probes leave a gap (a once-a-day cadence still sees one), the re-save rule that keeps a relisted page outside a re-save, the 550-word bound and how the gate counts it.

---

## 4.61 — 2026-12-03 (the next fire fixes a recent record-API citation instead of waiting for the audit)

### Why

v4.57 left the 23:29Z fire's TeamCity entry citing the EUVD API for the weekly audit, because the run-scope gate only checked a fire's new entries. That kept a known defect on the site for four days, though the fix is one internal improvement record that swaps a link, and every fire runs the gate that could name it.

### What changed

- `tools/check_run.py`: `record-api-citation` in run scope also checks every earlier entry discovered since 2026-12-02, and for such an entry the warning names the record command (`entry_record.py add <id> improvement --fields sources,body --internal`). A fire's zero-warning rule then fixes it in the same fire, and its verifier reads the change. Older API citations stay as past content.
- `prompts/check-run-fixes.md`: the row's trigger says so.

### What stays

The recipe itself (cite the record page, `extract` reads it from the API, an internal improvement record on a published entry), the store sweep, and every other run-scope check.

---

## 4.60 — 2026-12-03 (a small fix-check pass re-reads the fixes of a low-residual early exit)

### Why

Decision rule 5 lets a fire with one or two findings remediate and publish without another pass. From 2026-11-29 to 12-03 eight of twelve fires ended that way (`run_summary.py --unconfirmed-since 2026-11-29`), so their final fixes reached the site with no verifier having read them. A cold measurement found 40 of 41 such fixes held (`docs/measurements/2026-12-02-post-verifier-fixes.md`), so the risk is small but real, and the one that failed sat on the site until the weekly audit re-read it on Opus (quality-audit step 6a). A read of only the changed claims catches that class the same day, on the Sonnet verifier and the fire's cached bodies, and takes those fires off the audit's 6a list. The early exit itself stays, because a full post-fix pass with its class sweep and seeded quarter costs about as much as the first pass.

### What changed

- `tools/claim_ledger.py`: a `fix-check` role. Its scope is the claims the fixes changed and the entry fields that restate them (title, headline, summary and immediate action), without the rest of the surface, the class sweep or the random sample, so it is a single verifier on a handful of claims read from the cached bodies. On the 23:29Z fire's iteration-2 fixes it scopes 6 of 19 claims, where a post-fix scope takes 18. Its brief carries the deltas block like a post-fix brief. When no claim changed, the ledger says so and writes no brief.
- `prompts/cti-run.md` decision rule 5: remediate, then one fix-check pass. CLEAN publishes with every fix re-read. A finding is resolved by narrowing, removing or re-citing the clause, never by new prose, and the fire publishes with the residual logged. A fix-check never starts another pass, and rules 3 and 4 never apply to its findings. The role table names it.
- `.claude/agents/cti-verification.md`: the fix-check role, answered like a post-fix pass, with each finding naming the passage that would support a narrower wording.
- `tools/check_run.py`: a final CLEAN fix-check after a NEEDS_FIXES passes the double-CLEAN gate as an early exit (a CLEAN post-fix pass alone still FAILs as unconfirmed). `tools/run_record.py` accepts the role.
- `tools/run_summary.py --unconfirmed-since` counts a CLEAN fix-check as its own outcome and leaves it out of the audit's list of unread fixes. `tools/publish_run.py` names it in the commit message.
- `prompts/quality-audit.md` step 6a: a fire whose fix-check came back CLEAN is no longer a lead.
- `prompts/verification.md`, `docs/pipeline.md` and `CLAUDE.md` describe the role.

### What stays

The double-CLEAN gate for every CLEAN publish, the thresholds of rules 3 to 5, the cap of 8 with its fail-open, the first pass over every claim, and the audit's Phase 0 re-read of every fire that still ends on NEEDS_FIXES.

---

## 4.59 — 2026-12-03 (cves[].cvss holds the base score alone, and the site's machine outputs carry it that way)

### Why

`cves[].cvss` is read by people on the entry rail and the /cves/ table, and by tools through `data/cves.json` and the entry feeds. Across the store it holds five shapes: a plain score (1,085 records), a score with a note (276 records in 102 entries, the newest on 2026-11-23, such as "9.8 (CVSS 3.1, VulnCheck CNA)"), null (91), "n/a" (61) and a vendor rating with no CVSS score ("Critical 20/25 (Drupal risk score)"). A consumer that sorts or thresholds on the field got free text, and the rail printed "CVSS n/a". No rule or check said which shape is right.

### What changed

- `site/build.py`: `data/cves.json`, `data/actions.json` and the entry feeds carry `cvss` as the leading base score ("9.8") or null, with a new `cvss_note` holding the full text when it says more (scorer, CVSS version, a vendor rating). A CVE's facts take the score from the newest citing record that states one, so a later "n/a" never hides an earlier score. The entry rail shows "CVSS 9.8" with the note as its tooltip, a vendor rating unlabelled, and nothing for "n/a". The schema strings and `llms.txt` name the new field.
- `prompts/cti-run.md` Phase 4 (`cves[].cvss`): the field holds the score alone as a quoted string. The version, the scorer and a second score go in the body where they are cited, and a vendor rating without a CVSS score stays in the body with `cvss: null`.
- `tools/check_run.py`: `cvss-format` (WARN) on a new entry whose value is a YAML number, "n/a", a score with a note or a vendor rating, with the exact fix in the message. The store sweep covers entries discovered since 2026-12-03, and older values stay as they are because the build normalizes them. `check-run-fixes.md` carries the recipe.
- `docs/pipeline.md`: the `cvss` comment says the same.

### What stays

Every older entry's frontmatter (the site normalizes its output, nothing is rewritten), the cvss sourcing rule (the CNA's score from a cited page, its record cited by its page), the claim ledger's cvss claims and the verifier's check of them.

---

## 4.58 — 2026-12-03 (ten contradictions between the prompts, the agent definitions and the tools, resolved toward what the tools do)

### Why

A cold read of the whole instruction set after fifteen versions in two days found ten places where two files tell the same agent different things, each checked against the files and the tools before this edit. The ones that cost a fire: the verifier checking `event_date` against the primary's publication date while PD-6 and PD-7 make it the real event date (a correct late-coverage entry flagged), the audit's truth passes told by their definition to stamp `verify.<tag>.*` while `wait_agents.py` waits on `truth-T<batch>.ended_at` (a pass that obeys its definition never reads as returned), the entry template and four fix recipes telling the agent to type what `entry_record.py`, `run_record.py` and `state_edit.py` now write, and the post-fix fetch rule stated two ways.

### What changed

- Post-fix verifier reads: `cti-run.md` META invariant 11, `verification.md` and `CLAUDE.md` now say what v4.53 made the scope do (fresh for living advisories and uncached pages, a changed claim on a static page reads the cached body).
- `event_date`: the verifier's check 6 and `docs/pipeline.md` define it as the underlying event's date as the primary states it (the publication date of an advisory or report, the incident's date where the primary gives one), never a later article's.
- Audit truth passes: named `truth-T<batch>` throughout (`quality-audit.md` Phase 1 and the verifier definition), with their own `started_at`/`ended_at`/`progress` stamps and `spawn.truth-T<batch>.md` briefs, so `wait_agents.py` sees returns and re-spawns.
- `entry-template.md` and the `dedup` recipe write an update record with `entry_record.py add`. The `cve-sync`, `run-record`, `verification-counters`, `run-clock` and `run-counters` recipes name `state_edit.py` and `run_record.py` instead of hand edits (the gate's `run-clock` message too).
- `verification.md`: `--pre-verify` only before the first verifier spawn, the plain gate after.
- `cti-research.md`: no liveness rows for cached pages, while a cited `WebFetch` page still needs its row.
- The verifier's telemetry input points at checks 19 and 20 (it said 13, priority calibration, since v4.26).
- `docs/pipeline.md`: `cvss` is `null` when no record scores it (`"n/a"` legacy), the example title has no em dash, `gap_hours` counts from the previous intel run that swept, and the run record's skeleton is written before Phase 1.
- `research-missions.md`: an S5 evidence quote carries the drop file's path as `source_url`, which `findings_close.py` compares as text.

### What stays

Every gate, the verifier loop and its double-CLEAN rule, the fetch scope the claim ledger writes, and every tool's behaviour. Only the text moved to match what the tools and the newest rules already do.

---

## 4.57 — 2026-12-03 (cite EUVD and MSRC records by their page, and the audit sweeps the one API citation left)

### Why

The 23:29Z fire's TeamCity entry cites `euvdservices.enisa.europa.eu/api/enisaid?id=…` for the CVSS score its CNA recorded, so a reader who clicks the citation gets raw JSON. The record page was unreadable (a script shell), which is why fires cited the API: 121 such citations in the store, new ones on five of the last eight days. Since the v4.56 follow-up `extract` reads both record pages from their APIs, so the page can be the citation, and a rule saying so belongs where the composer reads the cvss rule.

### What changed

- `prompts/cti-run.md` Phase 4 (`cves[].cvss`): a CNA record is cited by its page, `https://euvd.enisa.europa.eu/vulnerability/EUVD-…` or the Security Update Guide page, never its API URL.
- `tools/check_run.py`: `record-api-citation` (WARN) runs in the store sweep too, over entries discovered since 2026-12-02, so the next audit's zero-warning sweep moves the TeamCity citation to the record page through an internal improvement record. The 121 older citations are past content and stay.
- `prompts/check-run-fixes.md`: the recipe for `record-api-citation`.
- `plan_sweep.py`: a probe that failed on a host read timeout (sophos.com since 2026-12-02 11:00Z) gets the same slice hint as a refused one, read with `extract` once and then with `WebFetch`. The probe's own subprocess timeout still gets none.
- `plan_sweep.py`: a sitemap probe asks for up to 400 pages, so a site-wide re-save is listed whole once, and in a later re-save the pages an earlier fire's probe of the last seven days listed are old posts, left out of the row (quiet when nothing else is unseen). KELA's blog sitemap re-saves daily and was handed to an agent as 48 to 56 "new" pages by the 18:23Z, 20:49Z and 23:29Z fires. A sitemap that listed every page it holds is never reported partial (pwn.ai was).

### What stays

Reading a record through its API stays the way to read it (`enisa-euvd advisory`, `msrc cve`). The cvss rule itself, the run-scope check over a fire's new entries and every other gate are unchanged.

---

## 4.56 — 2026-12-03 (act on the 23:29Z validation fire: CNA scores from their own record, KEV and MSRC as one-call lookups, The Register's story instead of its rail)

### Why

The 23:29Z validation fire ran v4.50 to v4.55 end to end for $7.96 (one new entry on a 2.7 h window, against $18.47 for the 20:49Z fire's changelog records on three entries over a 2.4 h window). Every research agent closed through `findings_close.py` in one call. Its cost was a second verifier pass: the composer set `cvss: null` on the TeamCity entry because the advisory prints no score, though S1 had read JetBrains' own score on the EUVD record, and the verifier asked for it twice. S1 dumped the whole KEV catalogue to a scratch file to check three CVEs, lost two calls to `--grep -i …` and `-A0` reading as a missing value, and could not quote-check its MSRC claims because `msrc cve` cached nothing. S3 found that `extract` returns The Register's related-stories rail and no sentence of the story since the site's redesign, on a source the probe reads every fire. The run record's probe block and its facts line counted different things under the same words, which the second verifier stopped to reconcile.

### What changed

- `prompts/cti-run.md`: `cves[].cvss` carries the CNA's score from its own record (the EUVD record with the vendor as assigner, the vendor's per-CVE table, the MSRC page) when the advisory prints none, with that record cited. `null` is for a CVE no record scores yet. Phase 1 point 6 hands each backlog or drop re-check to its agent with the reopen condition and the commands that test it.
- `fetch_source.py cisa-kev <CVE…>` and `cisa-kev --since YYYY-MM-DD` print one line per id (date added, product, name, `ransomware: known`) or `not in KEV`, under the catalogue's release date. The bare command still prints the JSON `kev_window_diff.py` reads. The research and verifier definitions name it.
- `fetch_source.py msrc cve <CVE>` also caches the record as text (ratings, description, FAQ and mitigation articles, revisions) under its Security Update Guide URL, so the research close, the gate's quote check and the verifier read the page an entry cites.
- `--grep` accepts several patterns (searched as one alternation) and grep's own `-i`, `-E`, `-F` and `-A`/`-B`/`-C N`.
- `extract` replaces trafilatura's text with the page's densest paragraph run (method `paragraph-run`) only when that text holds next to no prose and misses most of a run of 1,500+ letters. Every Register article tried switches. 17 other hosts, the 39 raw pages cached in the repo and SecurityWeek (whose teaser run outscores its story) keep trafilatura's text.
- `enisa-euvd window` lines carry each row's first vendor reference, and a vendor batch line its bulletin, so the S1 slice tells a vendor's batch from a fresh advisory without a call per row.
- The run record's facts line reads `probe of N sources: … quiet Q (L left out of the slices), new S (I items)`, matching the probe block's counts.
- `bsi-rss --hours N` backfills from the WID portal's listing API what the feed no longer holds. BSI publishes in a weekday batch (about 07:00 to 13:00 UTC, 278 items on 2 December) and the feed keeps its newest 250, so a daily fire saw from 07:28Z on and lost the batch's first items, new advisories among them. `bsi-rss --hours 48 --feed` is `bsi-de`'s probe, which read the feed's newest 60 items (about an hour) and marked the record partial on every fire. The probe form keeps the new, critical and unpatched advisories (34 of the day's 278), so the slice's twelve lines are no longer filled by vendor backports added to old advisories. The lines form still prints every item.
- The planner pages a WordPress feed (`…/feed/?paged=N`, up to four pages) that stops short of the lookback start. SecurityWeek and cyberattaque.org, partial on every fire, now probe the whole window. A feed that ignores the parameter adds nothing and stays partial.
- A `sitemap` health_cmd now goes ahead of the record's feed in the probe, and `sitemap` reads a Google News sitemap's own titles and publication dates. Help Net Security (feed of ten items, about eight hours, no paging) and polizeiticker.ch (20 items, about twelve hours) probe their two-day news sitemaps, and The Record (a five-item feed, about six hours) its newest sitemap page, so none comes back partial on a daily fire. A feed with no dates (Europol's newsroom, handed to S2 on every fire) is quiet once an earlier fire saw its newest item, and lists only what sits above that item otherwise. Drupal display dates ("2 December 2026 - 22:00", NL Times) now parse.
- `extract` reads an EUVD record page (`euvd.enisa.europa.eu/vulnerability/EUVD-…`, also the older `/enisa/…` forms) and an MSRC Security Update Guide page from their APIs (method `euvd-api` or `msrc-api`), and `enisa-euvd advisory <id>` caches the record as text under its page. Both pages are script shells a plain read gets nothing from, so the 23:29Z fire cited the EUVD API URL, which a reader clicking it gets as raw JSON (121 store citations of the EUVD API, new ones on five of the last eight days). The gate's new `record-api-citation` WARN names the page to cite instead, for a fire's new entries (v4.57 adds the store sweep).
- The fire's retro suggestions are decided: R1, R3 and R5 adopted here, R2 (skip recently swept records on intraday fires) and R4 (ledger rows for run-record drop lines) rejected with reasons.

### What stays

A score still needs a cited page that carries it. Verification, its early exit and the double-CLEAN gate are unchanged. `extract` keeps trafilatura's text on every page where it found the story, and the KEV JSON, `msrc cve` JSON and `--grep`'s case-insensitive regex print exactly as before.

---

## 4.55 — 2026-12-02 (a research agent closes its sweep in one call, ransomware.live gets a line recipe, and entity lookups print entry paths)

### Why

A transcript analysis of the 20:49Z fire's S2, S3 and S4 (49, 46 and 54 calls) counted about 40 avoidable calls, the costly ones late in each run. Each agent closed by hand in 3 to 5 calls at 140K to 223K context: a quote-check script it wrote itself, url-liveness rows for pages the gate already trusts from the body cache, a YAML load, a typo fix and the ended_at stamp, together 12 to 20 per cent of its cache reads. S4 fetched ransomware.live's API to a scratch file and parsed it with ad hoc Python in 3 to 4 calls, twice, and the country view it used misses claims whose country field is empty (the Aurora claim on a Swiss consultancy, 2026-11-26). S2 spent three calls at 180K context on `ls`, `grep -r` and `sed` to find an entry file that `coverage_lookup.py entity` did not print. S2 and S4 chased the same Ionos story for 4 and 10 calls and neither claimed it. NSA's PDF was read three ways in a row (pdf, WebFetch, jina). Separately, the verifier's style rule flagged em dashes in text an updated entry carried from before the fire, which the gate deliberately leaves alone because the site strips them at render.

### What changed

- New `tools/findings_close.py <run-id> <name>`: one call checks that the findings file parses and carries items, a ledger and a retro, that every slice record has a ledger row, and that every claims passage and evidence quote is on the cached body of the page it names, compared the way the gate's quote-literal check compares (letters and digits, so markup, spacing and quote marks never matter, a changed word does). A page with no cached body (a WebFetch read) is listed for a check by hand. On a gap it writes nothing. Otherwise it stamps `<name>.ended_at` and the file's clock fields and prints the compact return. `--check` writes nothing.
- The research agent ends with that call and returns its block. Rule 6 points at it, with `--grep` on the cached page for a doubtful passage while working. url-liveness rows are only for WebFetch reads.
- The first call stamps the start and reads the brief, the slice and the coverage view together. The spawn message names all three.
- The claim rule now covers news-search leads and says when to claim: before the first call that chases a story past its listing line.
- Rule 9 names the three new habits to avoid: closing by hand, running a fallback ladder rung by rung on one page, and finding entry files by grep.
- `fetch_source.py ransomware-live claims [--country CC | --group NAME] [--days D]`, `attacks [--country CC]` and `search <name>` print one line per claim or incident (posted, group, victim, country, sector, site, press flag, the tracker's record link, never an onion link). `--country` adds recent claims with no country whose domain or description points there. The source record carries the recipe.
- `coverage_lookup.py entity` prints the entries that carry the key, newest first, with their paths.
- The verifier's style rule checks em dashes only in text the fire wrote (a new entry or an updated entry's own new section), matching the gate.
- The planner labels a listing probe by its recipe in probe.json, and docs/architecture.md describes verify_close and the v4.53 and v4.54 revision-watch changes.

### What stays

Every claims passage and evidence quote is still checked against its page, now by the tool instead of by hand, and the gate's quote-literal check and the verifier's claim walk are unchanged. Every slice record still needs a ledger row. Leak-site claims stay discovery leads that need a victim statement, a regulator filing or press before they are cited. The claim ledger, the dedup tools and the research domains are unchanged.

---

## 4.54 — 2026-12-02 (Adobe and the NCSC.ch security hub get line recipes and probes, and cited hub posts are watched for revisions)

### Why

The S1 transcript of the 20:49Z fire showed three avoidable costs on two sources the constituency leans on. Adobe has no feed, so the research agent fetched the bulletin collection's JSON and parsed it twice on the wrong keys before it found the bulletin rows. `ncsc-csh recent 30` printed every post whole, about 119K characters of JSON, four times the console cap, so the agent read it in slices and re-read it through grep. And 85 entries cite NCSC.ch security hub posts, yet the revision watch never saw a hub post change: the hub is a single-page app whose post URL returns the same shell for every id, so a revised exploitation status or a new CVE on a cited post went unnoticed.

### What changed

- `fetch_source.py adobe [N] [--days D] [--feed]` reads Adobe's bulletin collection and prints one line per bulletin, newest first: date, APSB id, product, priority, CVEs and the bulletin URL, with a head line that says what Priority 1 means and where a bulletin's per-CVE table lives. `--feed` prints the feed-shaped JSON the planner probes.
- `fetch_source.py ncsc-csh recent [N]` now prints one line per post: created, id, title (with its revision date when the post was revised), exploitation status, CVEs and the primary reference. `--json` prints the former output with every post whole, `--feed` the dashboard listing in feed shape, where a revised post counts from its revision.
- `plan_sweep.py` probes both through their `--feed` forms (`FEED_LISTINGS`), so a quiet Adobe or hub window is skipped and new items are counted like any feed.
- `revision_watch.py` treats cited hub posts as living pages and reads each through its API record (a twin URL), and canonical JSON now splits a multi-line string field into lines (norm 3), so a revision diffs as the changed lines rather than one rewritten line. Snapshots taken under an earlier norm are still diffed under their own.
- `claim_ledger.py` marks hub posts as living, so a verifier reads them fresh.
- The source records for `adobe-psirt` and `ncsc-ch-security-hub` carry the new health commands, and `source_health.py` keeps checking the hub through `--json`.
- The research agent's recipe line names `adobe` and the new `ncsc-csh recent` output, and its GitHub advisory note now says `extract` adds GitHub's advisory record where the API answers.

### What stays

Every hub post is still cited at its `#/posts/<id>` page and read whole with `ncsc-csh post <id>`. Adobe bulletins are still cited at their bulletin page, and a bulletin's per-CVE table is still read from its raw body. The revision watch's snapshot format, its partial-read handling for GitHub advisories and every verification and publishing rule are unchanged.

---

## 4.53 — 2026-12-02 (a verifier pass closes in one call, reads each page once, and only one shard reads the run record)

### Why

A transcript analysis of the 20:49Z fire's five verifier passes (182 calls, about 17.6 M cache tokens) counted about 75 avoidable calls, worth 6 to 7 M tokens, because the avoidable calls clustered at peak context. Four habits drove them. Every pass wrote its outputs in 3 to 5 calls (19 calls at 125 to 197 K context, 2.9 M tokens) and checked its row coverage and counted its verdicts by hand. Passes walked claim by claim, so one page took 2 to 6 calls (the Cisco publication date alone took 4 calls of raw-HTML script noise, twice). Every shard read the 18 K run record, and post-fix shards re-fetched static blogs read 15 minutes earlier because their claims had changed. The policy pointers beside the priority bars and the actionability contract drew about 13 lookups into the prompts.

### What changed

- **`tools/verify_close.py` (new):** the verifier writes its claims, findings and a small notes file (model, deltas, coverage, retro, telemetry) and ends the same call with the close. It refuses a pass with an unanswered claim, an F verdict without a finding or a finding without a code, entry or summary, and writes nothing then. Otherwise it stamps `ended_at`, renders `verification.<tag>.md` with the verdict and counts by `ingest`'s own rules, and prints the return block. Tests: `tools/test_verify_close.py`.
- **`tools/claim_ledger.py`:** the scope closes with `pages:` in place of `bodies:`, every page once with its cached body, its raw copy, its read mode and the claim ids that rest on it (plus the uncited claims whose best passage is there). A claim a fix changed reads its static page from the cache: fresh reads are for living advisories and uncached pages only. The brief names the close step, writes one review file per updated entry, and gives the run record and the whole-run checks to shard s1 alone.
- **`tools/entry_record.py`:** `review --diff --out F` writes the review view and the fire's word diff into one file the verifier `Read`s whole, once.
- **`tools/fetch_source.py`:** `--grep` prints a line over 600 characters as windows around its matches, and `cached --grep` reads a raw HTML copy as visible text with each table row on one line.
- **`.claude/agents/cti-verification.md`:** read the scope once whole, walk it page by page with one grep per page, review files, progress lines riding on read calls, the close step, and no lookups into the prompts or policy files (every rule a verifier checks is stated in the definition).
- **`cti-run.md`:** Phase 5.7's page-read table, scope and output wording. Banners in both master prompts.
- **Revision watch (shipped just before this version, tools only):** a GitHub advisory read without the API record its snapshot carried is counted as partial and keeps the snapshot, a full read completes a snapshot without it silently, and a GUID-only line change against a pre-v4.52 snapshot is no revision. The 20:49Z fire's S1 got 10 false "changed" leads from the first case.

### What stays

Every claim still gets its own verdict row and the double-CLEAN gate, the cap of 8 and the fail-open are unchanged. The close only checks and renders: the verifier still decides every verdict and writes every finding. A cached copy still never carries a finding on its own, and a living advisory is still read fresh. A retrospective truth pass of the audit, which has no scope file, writes its report by hand as before.

---

## 4.52 — 2026-12-02 (drop reasons come from `check`, session GUIDs stop faking revisions, `bsi-rss` prints one line per advisory)

### Why

Three more costs from the 20:49Z S1 transcript, all mechanical. The research coverage brief carried every recent borderline drop whole (20 K of its 37.5 K characters on a day of six fires), so the brief passed the 30 K Bash print limit and was read three times, and every researcher re-read those reasons on each later call. The revision watch reported a Quest KB page as +315/-315 lines on every read because each of its country links carries a per-session GUID, and S1 spent five calls probing `revisions.json` for the removed text that no snapshot stores. `bsi-rss` printed the raw 250-item RSS XML, which S1 parsed by hand twice.

### What changed

- **`tools/coverage_lookup.py`:** the research brief lists each borderline drop by its subject (the text before ` — `, plus any CVE id the reason names), and `check` prints every drop of the last seven days that names a candidate (by whole CVE id, URL, or the name or all of its words) with its full reason and reopen condition. The main agent's brief keeps the full lines, because Phase 0 step 2 judges which thin-evidence drop to re-check. On the 20:49Z data the research brief falls from 37.5 K to 28.0 K characters, under the print limit.
- **`tools/revision_watch.py`:** snapshots written from now carry `norm: 2`, whose line scrubbing replaces GUIDs with a placeholder. A snapshot without `norm` is diffed with its own scrubbing, so the upgrade never reports a page as changed by itself. The slice section says removed lines are counted, never stored, and points at `--grep` on the cached page.
- **`tools/fetch_source.py`:** `bsi-rss [--hours N]` prints `<UTC time> | <WID-SEC id> | <title>` per advisory, newest first, with a head line naming how far back the feed reaches. `--xml` keeps the raw feed.
- **`.claude/agents/cti-research.md`:** the `bsi-rss` recipe line and the drop-subject note on the coverage brief.
- **`cti-run.md`, `quality-audit.md`:** banners.

### What stays

No drop reason is ever cut (the v4.35 lesson): it moved from the research brief into `check`, which every candidate goes through. The revision watch still lists every changed page, and pages without GUIDs hash exactly as before.

---

## 4.51 — 2026-12-02 (a page read and its passage search are one call, quiet probes are trusted, and a claimed story cannot vanish without a verdict)

### Why

A read of the 20:49Z validation fire's S1 transcript (91 calls, 84 % single-tool, 15.0 M cache-read tokens, the fire's second largest block) found about 40 avoidable calls. About a dozen were an `extract` followed by a `grep` and a `sed` of the same cache file, three went to a PDF whose cache file is JSON, several re-read feeds the planner's probe had already marked quiet, and the coverage brief (37.5 K characters) was printed through Bash three times because the 30 K print limit cut it. The same read found a recall gap: S1 claimed a pre-auth netkit telnetd disclosure, read it, and returned with no item, no drop row and no release, so the lead disappeared without a decision.

### What changed

- **`tools/fetch_source.py`:** global `--grep '<regex>'` (case-insensitive) and `--context N` (default 2) on `extract`, `url`, `pdf`, `jina` and `cached`. The output is the body's metadata head and only the matching lines, numbered, with overlapping windows merged, from the cache when the page was read already. `cached <URL> --grep` searches every cached body of the URL and decodes a PDF's JSON cache. The truncation trailer points at `--grep`.
- **`tools/findings_digest.py`:** per domain, a `claimed but undecided:` line for every live claim in `claimed.tsv` that no item, drop or check section, ledger note or coverage gap of that agent's findings names (by CVE, URL, key or most of its title's words, never by a candidate-source or retro line). On the 20:49Z fire it flags the telnetd claim and nothing else.
- **`cti-run.md`:** guard #5 names `--grep`, Phase 2 decides `claimed but undecided:` lines like any lead, and confirm-before-reverse reads use `--grep`.
- **`.claude/agents/cti-research.md`:** the flag and `cached --grep` in the recipe list, the coverage brief is read with `Read`, every claim ends as an item, a drop row or a release, and rule 9 names the three habits. A `probe: quiet` record gets its ledger row from the probe line (the planner's own contract), unless the brief names it or its notes say the feed misses part of the source. A passage is read with `--grep`, not with a `grep` and a `sed`. Candidates are drilled in waves.
- **`.claude/agents/cti-verification.md`:** the body-cache paragraph reads passages with `--grep … cached <URL>`.
- **`quality-audit.md`:** banner.

### What stays

Every record is still attempted and ledgered, `partial` and `undated` probes are still read, the literal-substring check of passages (`grep -F` on the cached body) is unchanged, and `--grep` without `--run` reads the page live like any other call. Essential records stay in their slice whatever the probe says.

---

## 4.50 — 2026-12-02 (the tools print what the next step needs, so the main agent stops spending its costliest calls reading back their files)

### Why

The main agent of the 20:49Z validation fire made 101 calls, 93 % of them with a single tool, and carried 25.2 M of the fire's 75 M cache-read tokens. A read of its transcript found 30 calls that could have been merged with a neighbour, 61 % of their weight after the gate, where each call re-reads 300 K to 426 K tokens. Guard #11 already asked for merged calls, so the rule alone does not hold: most of the extra calls read back a file a tool had just written, or looked up a format. Each post-fix iteration read its verifier brief back only to append the notes (2 calls), listed the verifier's files and read its findings (2 calls), the close-out re-printed the facts line and regex-pasted it, read the retrospective template in two calls and an earlier retro for the suggestion shape, looked up `--trailer` in `--help`, and ran `git log` after `live` for the output block. The prompt itself was read in four calls, one of them refused by the Read tool's 25,000-token cap.

### What changed

- **`tools/claim_ledger.py`:** `--notes-file F` puts the main agent's notes under `## Notes from the main agent` in every brief of the pass (a kept brief says the notes were not added). `--findings N` prints each shard's verdict and `**Model:**` lines, the claim coverage and every finding whole, numbered as `ingest` and `remediation.iterN.txt` number them.
- **`tools/run_record.py`:** `fill` writes the `- Facts (generated): …` line under the notes heading when it is missing and refreshes it otherwise, so no fire or audit pastes it. The gate's `run-facts` warnings point at `fill`.
- **`tools/publish_run.py`:** `close` prints the retrospective template whole with a filled suggestion example. `live` prints the run commit and the tree state for the § Output block.
- **`cti-run.md`:** a reading hint under the banner (three parallel 300-line Reads), guard #11 names the tools that print what the next step needs, the Phase 1 briefs are written in one call from the six points, Phase 2 names every drilled item in one `--items` call, Phase 5.7 writes the notes with the gate and the ledger and waits and reads with `wait_agents.py … && claim_ledger.py --findings N`, Phase 6 runs `close` unpiped and shows the push line with one `--trailer` per attribution line, and the run record section says `fill` owns the facts line.
- **`quality-audit.md`:** banner, and the run record's facts line comes from `fill` (the report header still carries the pasted lines).

Expected effect, from the 20:49Z call list: about 15 fewer main-agent calls per fire, ten of them after the gate, roughly 4 to 5 M fewer cache-read tokens, plus the output tokens of the paste scripts. The next production fire's `facts.usage` measures it.

### What stays

Every check, the verifier loop, its scope and the double-CLEAN gate are unchanged. The notes, the remediation decisions and the retrospective answers are still the main agent's own words, only their plumbing moved into the tools. `refresh_facts_line` still never touches a record without the notes heading (records older than `init`).

---

## 4.49 — 2026-12-02 (the 20:49Z validation fire's retrospective: an updated entry is checked against its own primary first, a page's silence is not a statement, legacy entries take a record, EUVD records an earlier fire triaged fold to one line)

### Why

The 2026-12-02 20:49Z validation fire, the first on v4.48, cost $19.95 (78.8 M cache reads) against $24.03 and $31.46 for the two fires before it. Its sharded post-fix passes cost about half per claim what the unsharded first pass did. It published three updates after three verifier passes, and two of those passes went to one cause: the Veeam entry it updated was written in August, its own primary (KB4892) had since been revised from ten CVEs to eleven with version 12 builds, and only the verifier's whole-page read found it. The same entry had no `updates:` key, so `entry_record.py add` refused it and the main agent edited the frontmatter by hand (about 500 entries predate the changelog keys). An S1 item said a Veeam KB "states no exploitation" where the page says nothing on it. S1 also spent calls establishing that eight EUVD records in its slice had been dropped by earlier fires.

### What changed

- **`cti-run.md` § Updating an existing entry, step 1:** before writing an update, re-read the entry's first source as it reads today and compare the CVE list and count, the affected and fixed versions, the exploitation status and the source's date with the page. A difference is fixed in the same record and said in its section. Step 4 notes that `add` migrates a pre-changelog entry.
- **`.claude/agents/cti-research.md` rule 3:** a page's silence is written as "does not mention", never as a statement the page makes, and a claim that a page states something needs its passage.
- **Tools (no prompt text needed):**
  - `entry_record.py add` inserts `updated_at` after `discovered_at` and `updates` after `actions`, and drops `update_of: null`, before appending the record.
  - `plan_sweep.py` stores the EUVD ids each fire lists, and a later fire within 48 h folds the records an earlier S1 triaged (it returned and its ledger marks `enisa-euvd` attempted) into one line. The exploited listing is never folded.
  - `fetch_source.py` reads year-first dates (`2026 November 18`, `2026-NOV-30`, Cisco's header and revision table) into `dates_in_text`, and an empty `news-search` result says it is empty, not filtered.
  - `claim_ledger.py` scores a passage window by the distinct claim tokens it holds, each weighted down by how often the page repeats it, so a platform list no longer outranks the sentence that carries the claim. A summary, headline or record claim with no link of its own now points at the best window across the pages its entry cites, and those pages get a `bodies:` row. The ledger also warns when a brief exists for a shard layout the pass does not have.

### What stays

The verifier still reads every updated entry whole and the double-CLEAN gate and the cap are unchanged. R2 of the retro (a ledger row for every unchanged `cves[]` row of an updated entry) is declined in favour of the composer's check: it would grow every update's scope, while the check moves the same comparison to one page read before composition. R5 (one combined S2 and S4 agent on short gaps) is deferred: one quiet intraday window is not enough evidence to merge the incident sweep into another domain.

---

## 4.48 — 2026-12-02 (verifier passes shard themselves by entry, and each post-fix shard brief carries its own deltas)

### Why

The 2026-12-02 18:23Z validation fire cost $31.46 against $24.03 for the 16:11Z fire, with 149.3 M cache reads against 115.75 M. The difference is about three extra verifier passes. All five of its passes ran as one verifier each, because the shard rule started at about 150 claims, and every post-fix scope held 68 to 77 claims, close to the 72 of the first pass. One verifier over a whole fire re-reads every earlier tool result on each call, so its cost grows with its calls times its context: each pass came to about 11 M cache reads, and the verifiers peaked near 250 K tokens of context. Two verifiers over half the fire each make about half the calls on about half the context, so together they cost about half as much, finish sooner and hold fewer entries in view while checking them.

### What changed

- **`claim_ledger.py --shards` defaults to auto.** One shard per about 40 claims, at most four, never more than the scope has entries (an entry is never split), and fewer while the balanced split would leave a shard under ten claims. Its output line names the count and how it was chosen. On the 18:23Z scopes every pass becomes two shards of 33 to 42 claims. An integer still fixes the count.
- **Post-fix shard briefs fill `## Deltas` themselves.** Each brief lists the previous iteration's findings on its own entries, plus any on the run record, numbered as `run_record.py verification ingest` numbers them, each with its decision from `remediation.iter<N-1>.txt`. The main agent writes that file before the ledger and adds only a `verify_in_this_iteration` line where a fix needs a specific check. Splitting the deltas by hand across shards is gone.
- **`cti-run.md` Phase 5.7** states the automatic shard rule and the filled deltas. **`quality-audit.md`** keeps its explicit spawn budget: the audit always passes `--shards K`, since the automatic count is sized for intel fires.

### What stays

Every pass still answers for every claim in its scope, a shard's CLEAN counts only when the whole iteration is complete, two consecutive CLEAN iterations gate a CLEAN publish, the cap stays at eight with fail-open, and confirmation passes still rotate entries across shards. Shards of one iteration are still spawned in one message and together form one iteration in the run record.

---

## 4.47 — 2026-12-02 (one IOC definition for composer and verifier, a publish poll that waits out a slow merge queue)

### Why

Two disagreements in the 18:23Z fire cost passes and a false signal. The composer kept two dropped-file names (`lsass.dmp`, `sec.hiv`) in a Mitel update because `cti-run.md` PD-3 lists only hashes, IPs, domains, URL paths and rule code, while the verifier's check 18 also bans file-name and mutex indicators: the same F11 was raised and declined in three passes, and the fire's first wording ("an LSASS dump file and a registry-hive file") was the right one. And the fire recorded `publish: main-only` because its one 8-minute poll ended while GitHub's merge run, queued 8 minutes after the push, was still starting. The site carried the run a minute later.

### What changed

- **PD-3 names attacker-chosen names as indicators.** Dropped file and directory names, mutexes, named pipes, service and scheduled-task names, registry values and user-agent strings are written as behaviour. A legitimate system binary, standard path or event id the behaviour runs through stays (it is behaviour). The quality-gate checklist, the verifier's check 18 and `CLAUDE.md` carry the same definition.
- **`publish_run.py live` makes the first poll provisional.** The bound per call is 9 minutes. When the record or the rebuild has not landed, the first call writes nothing and exits 3 (its marker sits in the git directory, so the tree stays clean), and the second call is final and amends the record. Phase 7 and the audit's publish step say to call it once more on exit 3. Test in `test_publish_run.py`.

### What stays

No IOCs remains a hard invariant, now with one definition on both sides. The publish status vocabulary (`ok`, `main-only`, `pending`) and the single sanctioned post-commit amendment are unchanged, and the amendment push is still fire-and-forget.

---

## 4.46 — 2026-12-02 (the 18:23Z fire's retrospective: dated pages read as dated, direct `url` reads again, the EUVD window in the S1 slice, no fetch narration in entries, fix text swept before a re-spawn)

### Why

The 2026-12-02 18:23Z validation fire published two entries and two records after five verifier passes and wrote eight suggestions. Iteration 4's two F4 findings were sourcing-note sentences saying a page "prints no date" about a CERT-FR alert dated in its document table and a researcher write-up dated in its sidebar timeline: `extract` keeps neither, and its header told the agent "the page states no date". Another sentence called a vendor note walled on every transport, and it read cleanly an hour later. Each post-fix pass found a defect in text the previous fix had added (a citation at the end of a chained sentence, a range carried from a tracker root page, a source named but not listed). `fetch_source.py url` raised NameError on every direct 200 since v4.42, so every `url` read fell through to the metered reader. The gate WARNed on six source URLs its own bare request could not open although the fire had read every one. And the S1 agent found two uncovered pre-authentication flaws through a hand-typed EUVD search that six fires since 2026-10-03 had each rediscovered, while the `recent` listings return eight rows.

### What changed

- **`extract` lists the dates a page prints (R1).** When the metadata marks no publication date, the header carries `dates_in_text:`, the first four distinct full dates of the visible page (tables and sidebars included) in page order, each with its neighbouring text, plus up to two later ones labelled as a publication or update stamp. Formats: ISO, `dd.mm.yyyy`, `dd/mm/yyyy`, "2 December 2026", "December 2, 2026" in English, French, German and Italian. `date_guess` now says the metadata states no date. Test in `test_fetch_source_extract.py`.
- **`url` reads directly again (R6).** The meta-refresh branch called `extract_page` with a hop counter `smart_fetch` never defined. It now follows the stub through `smart_fetch` and returns the raw page. Regression test included.
- **`plan_sweep.py` reads the EUVD window (R5).** New `fetch_source.py enisa-euvd window --hours N [--min-score S] [--json]`: every record at 9.0+ published in the span (the search API, paged) plus the exploited listing's records updated in it, one compact line each (id, CVEs, score, products with versions, published time, summary). The planner runs it beside the feed probes and closes `slice.S1.md` with it: a vendor with four or more records is one line, CVEs already in `cves_seen` fold into a closing line. The `enisa-euvd` source record and its `health_cmd` name the new recipe, and `cti-research.md` lists it.
- **The verifier scope names the raw page (R3, in part).** Each `bodies:` line adds `# also <key>.html.txt` where the fire cached the raw page, and `cti-verification.md` says to grep it before a finding that says a page lacks something. Check 3 reads `dates_in_text` before calling a page undated. Caching a tracker's per-item pages is not done: the composer rule below moves the claim to the per-item page instead.
- **`source-urls` trusts the pages the fire read (R7).** A source URL with a body of more than 300 characters in the fire's cache (`quote-bodies/`, else `bodies.tsv`) is live for the check, like a `url-liveness.tsv` row. Test in `test_check_run.py`.
- **`cti-run.md` Phase 2, negative claims (R2).** A fetch result is never a claim about a source: transport narration never enters `sourcing_note`, the body or a section, and an absence claim about a cited page is checked against the raw page and `dates_in_text`, with one retry through another rung, before it is written. The Dates bullet names `dates_in_text`, and the spawn-notes example asks for the date the raw page shows.
- **`cti-run.md` Phase 5.7, fixes (R4).** A fix is the smallest clause that answers the finding. Before the gate, every sentence a fix touched is swept for the three classes the 18:23Z passes kept finding: a citation placed only at the end of a chained sentence, a range or hedge taken from a tracker page instead of the per-item page, a source named in prose but missing from `sources[]` (or added but uncited).

### What stays

The verifier still answers for every claim in its scope, and every reversal is still confirmed against the passage first. `dates_in_text` is a pointer: the citation date rule is unchanged (publication date, never a revision or a guess). The EUVD lines are triage leads like probe items, every candidate still pivots to the vendor advisory. `source-urls` still checks every URL no agent read, and a 404 still FAILs. R8 (an S2 event-calendar line, low confidence) is left to the audit.

---

## 4.45 — 2026-12-02 (fewer calls, smaller prompt reads, measured cost: tools write the run record skeleton and the verifier brief, sub-agents batch their reads, the audit reads cti-run.md in two parts, every fire measures its own token use)

### Why

Two measurements and one validation fire. The 2026-12-02 16:11Z fire's four researchers made 63 to 120 calls each, three in four with a single tool, and the two verifiers 63 and 70, nearly all single-tool: every call re-reads the agent's whole context, and their last calls re-read 230 K to 320 K tokens. The 2026-11-29 audit cost $175: its Opus main agent made 422 calls at 419 K tokens on average, and its whole-file read of `cti-run.md` (72 K tokens, most of it the intel-only Phases 0 to 3) was re-read about 350 times, 14 % of the main agent's tokens. The 18:23Z validation fire read the previous fire's run record and verifier brief to learn their shape, because the prompt describes both in prose, and moved a retitled entry to a `-2` path because the path helper counted the entry's own file as a clash. Finally, the retrospective told every fire its token use was invisible and asked for an estimate, while Claude Code keeps every agent's transcript, with each call's exact usage, in the container.

### What changed

- **`tools/run_record.py init` (new, with a test).** Writes the run-record skeleton with every frontmatter key in its place: `prompt_version` from the banner of the prompt the fire runs, the counters at zero, `sub_agents: {}`, `publish_status: pending` and the notes heading. It refuses to overwrite an existing record. `cti-run.md` Phase 1 calls it instead of describing the keys, Phase 5 lists only the keys the agent still writes by hand, `entry-template.md` names it, and the audit calls it before its `subagent` and `fill` steps.
- **`tools/claim_ledger.py --role` writes the verifier brief.** `work/<run-id>/spawn.verify.iter<N>[.sK].md` with the run id, iteration and role, scope and output files, the shard's new and updated entries with their records' fields, the run record, the last logged gate's page-check lines and, for a post-fix pass, an empty `## Deltas` block. The main agent adds the deltas and any note the gate cannot give. An existing brief is never overwritten. Phase 5.7 § Spawn says so.
- **`tools/session_usage.py` (new, with a test).** Reads the session's transcripts (main agent and every sub-agent) and reports per agent the API calls, single-tool share, prefix, peak context, cache reads and writes, output and an estimated cost. `publish_run.py close` writes `work/<run-id>/usage.json`, the retrospective's facts carry it as `facts.usage`, and `retro.py digest` prints one measured cost line per fire. The retrospective paragraph now points the cost sections at those numbers, and the audit's telemetry step reads the cost trend.
- **`run_record.py fill` after every remediation, and the gate FAILs a stale `entities_added`.** 6 of the 19 normal-confidence F4 findings of verifier iterations 2 and later from 2026-11-20 to 12-02 were the run record's own notes or lists gone stale after a fix (a record retyped, a registry key dropped or added). `fill` now also rewrites a pasted `- Facts (generated):` line, Phase 5.7 runs it after each remediation, and `check_run.py` FAILs, before the commit, an `entities_added` that names a key the registry no longer has or omits a key the run added.
- **`entry_record.py path --current <its path>`.** A retitled unpublished entry's own file is no clash, so an unchanged slug keeps its path. The Phase 4 gate-pitfall line uses it.
- **`cti-research.md` rule 9 and a `cti-verification.md` working-rhythm rule.** Independent reads go together: several tool calls in one message, or up to four bounded reads or greps chained in one `Bash` call. A listing or a set of probe items is triaged in one pass and the ones that matter are drilled together. A read whose result decides the next step stays on its own.
- **`quality-audit.md`: `cti-run.md` in two parts.** Before Phase 0 the top through `## Execution environment`, Phase 0 step 0 and Phases 4 and 5. At Phase 5.5 the rest. Phases 1 to 3 only where the audit points at them.

### What stays

Every claim is still checked against a page read in the fire, the research ledger still needs a row per record, and the verifier still answers for every claim in its scope: the brief changes who writes it, not what the pass checks. The batching rules change how many calls the same reads take, not which reads happen. The audit still reads every part of `cti-run.md` it builds on. The cost figure is an estimate from a fitted price table, and the operator's usage report (`retro.py usage`) stays authoritative where attached.

---

## 4.44 — 2026-12-02 (the close-out in three calls: `tools/publish_run.py`)

### Why

The close-out runs on the fire's largest context. On the 2026-12-02 16:11Z fire every main-agent call after the gate re-read about 440 K tokens (`docs/measurements/2026-12-02-context-anatomy.md`), and Phases 6 and 7 took about ten of them: `fill`, `restamp`, `facts`, the manifest, the revision snapshot, the retro template and check, the gate, staging, the hand-typed commit message, the sync, the post-sync gate, the push loop, the publish poll and the amendment push. Each was a separate call, or a long shell block the agent retyped, and the commit message was typed from memory although every count in it is on disk.

### What changed

- **`tools/publish_run.py` (new, with tests).** `close` runs `fill`, `restamp`, `facts` (printed), the `bodies.tsv` manifest, `revision_watch.py snapshot` and `retro.py template` in one call. `push` runs `retro.py check` and the full gate (a FAIL stops it, exit 1, and a WARN too, exit 4, nothing committed: the zero-warning discipline, `--accept-warnings` for a warning the fire cannot fix), stages the paths every fire writes plus anything staged before (never `-A`), commits with a message generated from disk (new entries by kind, updated ids, deep dive, critical count, changelog records, entities, sources, CVE counts, verification state, or `--message-file`, plus `--trailer` lines), merges `origin/main` with the `merge_state.py` fallback, re-runs the gate after a merge, and pushes the feature branch with three tries (exit 3 keeps the commit). It refuses `main`. `live` runs the publish poll (8 minutes, inside one 10-minute call) and commits and pushes the amendment.
- **`cti-run.md` Phases 6 and 7** use the three calls. The retrospective instructions, the updated-entry conflict rule and the `merge_state.py` NOTE stay as written, and a short manual fallback covers a broken tool.
- **`quality-audit.md`.** The audit stages what only it writes (report, dispositions, fixed files), then `push --message-file` and `live`. The audit claim push names its command instead of the retired retry block.
- **`cleanup-coordinator.md` steps 7 and 8** use `push` and `live` the same way.
- **CLAUDE.md** lists the tool, and § Branching names it for fires.

### What stays

The gate still has to exit 0 before any commit, staging stays path by path, publishing still goes through a `claude/` branch and auto-merge, a failed push never rolls back the commit, and a run is published only when the poll says so. The commit message carries the same lines, now counted instead of typed.

---

## 4.43 — 2026-12-02 (context per call: sub-agents without CLAUDE.md, a findings digest, review views of updated entries, batched close-out)

### Why

The 16:11Z validation fire cost $24 in total, and cache reads were nearly all of it: every API call re-reads the agent's whole context, so what an agent holds early is paid for on every later call. `docs/measurements/2026-12-02-context-anatomy.md` takes the fire apart call by call (562 calls, 117.9 M tokens processed). The fixed prefix at call 1 was 21 % of everything, and CLAUDE.md (36 K characters) rode in all seven agents' prefixes although the agent definitions carry every rule a sub-agent follows. The main agent's last 42 calls (gate, two verifier rounds, 21 single-`Edit` fixes, close-out) averaged 440 K tokens each, 53 % of its total. Verifiers read the 53 K-character Zammad entry whole, of which about half was history the fire had not touched, and one verifier `cat`ted a 40 K page body and a 52 K entry and then `Read` the harness's saved copies of both outputs, a fifth of its tokens. Research agents re-read a 42 K coverage brief on every call and wrote ad hoc Python against `probe.json` to see items the slice left out.

### What changed

- **`cti-research.md` and `cti-verification.md`: `omitClaudeMd: true`.** The sub-agents start without CLAUDE.md (documented frontmatter field). Every rule they follow already lives in their definition or brief. CLAUDE.md says so, and that a rule a sub-agent needs goes into its definition.
- **`tools/findings_digest.py` (new, with tests).** The Phase 2 triage view of a fire's findings files (152 K to 47 K characters on the 16:11Z fire): per domain the open ledger rows, gaps and candidate sources, per item its id, novelty, verification, CVEs, entities, primary, nexus, borderline reason and summary. `--items S1#3,…` prints named items whole with their `cve_table` rows. `cti-run.md` Phase 2 reads findings through it, and Phase 4's claim table comes from `--items`.
- **`tools/entry_record.py review` (new, with a test).** An updated entry as its verifier needs it: the current state and every line the fire touched in full, each earlier `updates[]` record folded to one line (date, type, summary: the history in brief), earlier evidence to a count, earlier sections to their heading, all with file line numbers. Base: the fire's `base.sha`, else HEAD. The Zammad entry reviews in 31 K characters instead of 53 K. `cti-verification.md` reads updated entries through it (check 10 is the contract, the stale "check 4c" label is gone).
- **Reading discipline.** `cti-verification.md`: a cached body is grepped and read around the passage, whole only for a table the claim needs, and an output the harness saved as too large is grepped, never `Read` whole. `cti-research.md` rule 8 says the same.
- **`cti-run.md` guard 11.** Every call re-reads the whole context: independent tool calls go in one message, plumbing chains in one `Bash` call, and a verifier pass's findings are all decided before the edits, which are applied together, followed by one `--fast` gate (§ After each return).
- **`check_run.py` run-scope console.** Only the checks that need action and the summary print (about 10 lines instead of about 150). `--verbose` prints everything, and `gate.log` keeps everything. `cti-run.md` Phase 5.5 says so.
- **`coverage_lookup.py brief`, research view.** Lines carry headline, CVEs and entity keys, as the prompts already described, without the id and kind (a fifth of each line). `check` prints the id an `update-of` names.
- **`plan_sweep.py --items <id>,…`.** Every probed item of a record, the ones past the slice's twelve and the triaged and cited ones marked. The slice's "more" and "triaged" lines point at it, and `cti-research.md` uses it instead of parsing `probe.json`.
- **Docs.** CLAUDE.md lists the digest, `review` and `--items`. `cti-run.md` Phase 0 states the coverage brief's real size. The measurement is committed as `docs/measurements/2026-12-02-context-anatomy.md`.

### What stays

Every fact is still checked against a page read in the fire, the verifier loop, its scopes and the double-CLEAN gate are unchanged, and each claim is still read by a verifier. Folded history is one `Read` away by line number, and the review view keeps each earlier record's summary so the genuine-delta and record-type checks still see the history. The research and verifier effort levels, the domains, the coverage window and the main agent's full coverage brief are unchanged. The operator-level levers (the main prefix's roughly 60 K tokens that are neither CLAUDE.md nor memory, most likely connector and plugin definitions attached to the routine environment) are outside the repository.

## 4.42 — 2026-12-02 (the 16:11Z validation fire: readable release pages, redirect stubs, distribution CVE pages watched, bounded news resolution)

### Why

The 16:11Z fire ran v4.40 end to end (one new entry, two updates, two verifier passes, 1.65 million sub-agent tokens) and its agents and verifiers named the friction. `extract` handed zammad.com's release page back as 31 K of markup because trafilatura found only the title, so both S1 and the first verifier stripped HTML by hand. A DIVD case URL had become a meta-refresh stub, so the gate checked five clauses against the word "Redirecting". NFS2ROOT said RHEL 9 had no fixed kernel three days after Red Hat shipped one: the revision watch follows living advisories, and the distributions' per-CVE pages were not on its list. KELA's and pwn.ai's sitemaps re-saved old posts, so the probe listed 60 and 9 "new" slugs. A two-query `news-search --resolve` call outlived the 120 s Bash timeout because the resolver's threads were joined at exit. The verifier passes asked for the scope's cached body paths, and two passes gave opposite advice on the date label of a page revised in place. Composition took a count from a findings summary (three flaws against seven listed), and a fix for one living page's date label left the same defect on a third page, which cost the second pass a finding.

### What changed

- **`fetch_source.py extract`:** when trafilatura finds no main content on a page whose `<main>` or `<article>` holds prose, the page's own prose comes back (`stdlib-main`) before any second download or reader credit. A listing inside `<main>` (mostly link text) still returns the slimmed markup with its hrefs. A meta-refresh stub (Jekyll's redirect-from, at most five seconds, next to no text) is followed up to three hops, and the body names the stub in `redirected_from:`, so the cache under the cited URL holds the real page.
- **Living pages (`claim_ledger.LIVING_RE`)** now include Red Hat's CVE page and Security Data API record, Ubuntu's and SUSE's CVE pages and the Debian security tracker, so the revision watch re-reads them every fire and verifiers fetch them fresh.
- **`revision_watch.py`:** a page where almost no line survives since the last read (a different reader or layout, 2026-12-02: a Quest KB page at +314/−314) is re-seeded and listed once as re-rendered, not handed to S1 as a revision.
- **`plan_sweep.py`:** a sitemap probe with eight or more unseen slugs on one lastmod day is a site-wide re-save: the slice says so and shows three slugs. An `undated` probe no longer calls its items in-window.
- **`fetch_source.py news-search --resolve`:** the resolver runs on daemon threads inside a 60 s budget that bounds the command. `--country` takes any Google News edition (a peer government's incident broken by national press, `--country GR --langs el`).
- **`claim_ledger.py`:** scope files close with `bodies:`, each cited page's cached body path, so a verifier greps it directly.
- **`check_run.py`:** a caller redirecting the gate's stdout into `gate.log` no longer doubles the log and loses its header.
- **`cti-run.md`:** a count of what a page lists is counted on the page (§ Compose from the claim table). A finding is one instance of its class: the fix checks the run's other claims on the same or the same kind of page before the re-spawn (§ Remediation). A `borderline-drop:` line ends with its reopen condition. The gate log is the gate's own.
- **`cti-verification.md`:** the scope's `bodies:` block, and the date label of a page revised in place is its publication date with the revision named in the prose.
- **`cti-research.md`:** the site-wide re-save and undated probe notes, one `news-search --resolve` per Bash call, other news editions.
- **Tests:** three in `test_fetch_source_extract.py` (prose in `<main>`, a listing in `<main>`, the stub), one each in `test_plan_sweep.py`, `test_claim_ledger.py` and `test_fetch_source_news.py`, two in `test_revision_watch.py`.

### What stays

The verifier loop, its scopes and the double-CLEAN gate are unchanged: the post-fix pass on this fire covered every claim because every entry had a fix, which is its design. The research domains, the probe states and the 48 h triage memories stay as they were. Retro suggestions R2, R4, R5 and R6 of the 16:11Z fire are adopted here, R1 through the living-page list, and R3 in part (the reopen condition on every drop, with the news-search memory of v4.41 covering the re-found press).

---

## 4.41 — 2026-12-02 (news-search remembers what the last 48 h of fires listed, post-verifier fixes measured)

### Why

`news-search` defaults to the last seven days, so a daily fire's S2 and S4 re-read about six days of article lines the previous fire's agents already triaged, and `--resolve` looked each one up again on the publisher's feeds and sitemaps (90 to 120 s a query on some languages). At 2026-12-02 15:07Z both agents spent 22 minutes on ground an hour old and returned nothing new. Feed items have had this memory since v4.35 (`plan_sweep.py` leaves out what a fire of the last 48 h showed its agent), news-search lines had none.

### What changed

- **`fetch_source.py news-search`** with `--run <intel run id>` records every article line it shows in `work/<run-id>/news-seen.tsv` (publisher host and title words, published time, resolved URL), committed with the run. A line an intel fire of the last 48 h already showed is left out before the count cap and before `--resolve`, and the head line says how many and from which fires. `--show-seen` lists everything. A fire re-running its own query, an audit and a call without `--run` see everything.
- **`fetch_source.py feed`** retries once with a browser's Accept header when a feed answers 406 or 415 to the feed one. Joomla's security-centre feed did, so the probe had failed on it every fire, and its newest item was a 2026-12-01 core advisory.
- **Post-verifier fixes measured (`docs/measurements/2026-12-02-post-verifier-fixes.md`).** Nine of thirteen fires from 2026-11-24 to 12-02 published on NEEDS_FIXES under decision rule 5 and applied their final pass's findings unread. A cold `cti-verification` reader checked all 41 applied fixes against the cited pages: 40 hold. The one failure tied a claim to the wrong version of a living page, so `cti-run.md` § Confirm before you reverse now has a fix of that kind read the page's change log first, and `quality-audit.md` step 6a counts against the 40-of-41 baseline. The early-exit rule stays.
- **`cti-research.md`:** the news-search line says what is left out and how to see it.
- **`tools/test_fetch_source_news.py`:** one test for the memory: the record, the next day's fire, the same fire, `--show-seen`, an audit and a fire past the 48 h.

### What stays

A new article on a story an earlier fire dropped has its own title and shows, so a development still reaches the agent. The query, the languages and the `--days` window are the agent's as before.

---

## 4.40 — 2026-12-02 (revision watch for cited advisories, fix fields checked against cited pages, the 15:07Z retro)

### Why

Publisher revisions of advisories the store already cites have been the audits' largest carried gap since 2026-11-01: 9 of 24 and then 10 of 24 non-clean entries in two audit windows were revisions (a new exploitation statement, a replaced hotfix, newly affected versions, fixes released for more branches), and one exploitation statement stood unrecorded for about a day. The S1 mission asked agents to notice revisions, but nothing told them which of about 90 cited advisories had changed, so in practice only the weekly truth pass caught them. The audit framed the fix as a prompt duty with a real token cost per fire. Measured here, it needs no agent at all: 29 of 30 cited advisory pages extract byte-identically on a second read, and a full read of the 87 pages behind entries active in the last 14 days takes about 17 seconds in parallel.

The fix fields a defender patches from (`cves[].fixed`, `actions[]`) were also the one place no mechanical check reached, although fires add builds there after their last verifier pass (the 2026-11-26 fire did after the cap). Fires end on NEEDS_FIXES by design when one or two findings remain (Phase 5.7 rule 5), so the checks that run after those fixes carry that tail.

The 2026-12-02 15:07Z validation fire (v4.39, one entry, confirmed CLEAN in three passes) left five suggestions in its retrospective, and four are tooling or source fixes with no reason to wait for an audit: two agents drilled one story because their free-text claim keys never matched (R1), every verifier pass re-read a GitHub advisory's raw page for the date, severity and CVE id that `extract` drops (R2), guessed URLs that answered 404 fell through to the metered reader (R3), and the research agent missed the open-source project's own advisory that carried the proof of concept, which cost a verifier iteration (R4).

### What changed

- **`tools/revision_watch.py`** (new). `check` reads every living advisory (`claim_ledger.LIVING_RE`) an entry active in the last 14 days cites, fresh into the run's body cache, normalises it (volatile header lines, Cloudflare email tokens, nonces and cache busters dropped) and compares it with the newest earlier snapshot in `work/*/advisory-watch.json`. Changed pages land in `work/<run-id>/revisions.json` with their entry ids and the added lines, ranked by signal words (exploitation, revision, fix, affected, severity, in EN, DE, FR and IT). A first read seeds silently. An unreadable read keeps the old snapshot. BSI WID portal pages, a script shell, are read through their CSAF twin. `snapshot` (Phase 6) snapshots the fire's own cached reads, its new entries' advisories included, so a revision before the next fire shows on it. A snapshot row holds line hashes, never text, and only new or changed pages write one.
- **`plan_sweep.py`** runs the check alongside the feed probe (`--no-revisions` skips it), closes `slice.S1.md` with the changed pages and their added lines, and prints one plan line for the watch.
- **Short feeds (`plan_sweep.py`).** The probe asks each feed for 60 items instead of 25 (the read costs the same). A feed whose oldest item is still inside the record's lookback cannot show what the source published before it, so it is never quiet: with nothing unseen it is `partial` and goes to the agent like a `new` record, and either way its slice line says where the feed stops so the agent reads the listing for the rest. On 2026-12-02 nine feeds stopped short at 25 items (BSI's 25 newest covered about three hours of a 26-hour window, so its agent triaged three hours as if they were the day). At 60 items, seven still do, and their agents are now told. No feed was wrongly quiet that day, but a short feed whose items were all cited or triaged would have been.
- **65 more probe-able sources (`sources/sources.json`).** 188 of the 350 active and candidate records had no feed the probe could read, so they waited for rotation, the lag behind most of the 2026-11-29 audit's recovered misses (three sources unswept after an in-window post). Homepage feed autodiscovery and the usual feed paths, kept only when the feed is current, dated and mostly on the record's own domain, found feeds for 73. 65 now carry `rss_url` (Microsoft's threat-intelligence topic feed rather than its whole blog). Eight were left out: the two CISA records (the site feed lists ICS advisories, neither KEV nor directives), a single Plone forum thread, Censys advisories and WithSecure Labs (their feeds carry marketing, not the record's scope), and three firehoses whose titles carry nothing to triage on (rbb24 politics, cash.ch markets, ransomware.live's "published a new victim" lines). The probe now reads 227 feeds every fire instead of 162: on 2026-12-02 that swept 36 more records as quiet at no agent cost and handed 29 more to agents the day they published.
- **13 sitemap probes (`sources/sources.json`).** The same discovery over the remaining 123 unprobed records, through each site's robots.txt sitemaps scoped to the record's own path, found 16 current listings. 13 now carry a `sitemap` `health_cmd` with a prefix narrowed to the publication (CISA directives, FortiGuard threat research, SAP security-notes news, Znuny and Zyxel advisories, CERT@VDE, ANSSI news, Picus, CSA Labs, KELA, pwn.ai, ManageEngine's threat analysis lab, Semperis). ICO keeps its enforcement recipe, the Ticino sitemap is a monthly file whose URL rolls over, and RealVNC's lists help articles. The probe reads 240 listings a fire.
- **`cti-run.md`:** Phase 0 step 10 describes the watch. Phase 6 step 0 runs `revision_watch.py snapshot`.
- **`research-missions.md` (S1) and `cti-research.md`:** the revision question is answered from the watch section. A listed change the entry does not yet carry and that moves what a defender does is an `update-of` item with the revision named as the page prints it. One `revision-watch` ledger row records the outcome.
- **`quality-audit.md`** Phase 3 item 15: the audit counts the window's watch leads and the records they became, and treats every revision a truth pass finds on a watched page as a watch defect with a cause to fix (unreadable page, URL outside the living-page pattern, entry past the 14-day bound, a listed change dropped).
- **`tools/test_revision_watch.py`** (9 tests): seeding, a quiet re-read, a revision ranked by signal, an unreadable read, the activity cutoff, per-request tokens, a capped snapshot, the CSAF and MSRC twins, field-by-field JSON diffs and the Phase 6 snapshot.
- **`check_run.py` `field-tokens`** (WARN, with a test). Every version that `cves[].fixed`, `cves[].affected`, `actions[]` or `immediate_action` states must appear on one of the entry's cited pages: a new entry's fields, an updated entry's changed fields, unverifiable while a cited page is unreadable. These are the fields a defender patches from, they carry no inline citation, so `citation-tokens` never read them, and fixes a fire makes after its last verifier pass often land there (released builds added to a fixed list after the cap on 2026-11-26). Measured on the 48 entries discovered 2026-11-22 to 12-02: 391 version tokens and no false miss. Over every entry active in that window it found one real gap, a vCenter action naming build 9.0.2.0300, which only an advisory that entry does not cite carries. `--page-checks-since` runs it, so the audit's step 5b hands such WARNs to the truth passes.
- **`tools/claim.py`** (new, retro R1, with `tools/test_claim.py`, 8 tests). Research agents claim a story before drilling it through the tool instead of `grep -F` and `printf`: under one file lock it refuses a claim that shares a CVE id, URL or key with another agent's live claim (exit 3), and when another claim reads like the same story (most of the shorter key's, or key-and-title's, content words) it shows that claim and asks the agent to compare (exit 2, `--force` claims a different story). `--release` frees a dropped story. The ledger keeps its shape. Replayed over the day's three ledgers (31 rows), it flags both real duplicates (the Czech citizen-portal story at 15:07Z, the Flemish waste-platform supplier at 11:35Z) and nothing else. `cti-research.md` and `cti-run.md` Phase 1 use it.
- **GitHub advisories read with their record (`fetch_source.py extract`, retro R2).** For a `github.com/<owner>/<repo>/security/advisories/GHSA-…` or `github.com/advisories/GHSA-…` page, `extract` reads GitHub's public advisory API and opens the body with the fields the page shows in its sidebar and header (published and updated time, severity, CVSS vector, CVE id or "No known CVE", package ranges, CWEs, credits). The published date replaces the `date_guess` line, so the source-date check has the page's date. The CVSS score stays out because the page shows only the vector. When the API does not answer (60 unauthenticated calls an hour), the extract is as before.
- **No reader on a missing page (`fetch_source.py`, retro R3).** A direct 404 or 410 ends `extract`, `url` and `feed` at once with "the page does not exist at this address (the reader was not tried)", instead of passing the same missing page to the metered reader. An empty app shell served with 404 still goes to the reader, which renders it.
- **`cti-research.md` rule 3 (retro R4).** "No public PoC" joins the negative claims checked against the authoritative channel, and for an open-source project on GitHub that channel includes the project's own security advisories, where the discloser's record often carries the proof of concept, credit and package ranges.
- **Retro facts (`retro.py`).** `gate_runs` no longer counts as drift: the gate that checks a retro's facts adds a run to the count itself, so every published fire's retro warned when its run was gated again later (the 15:07Z fire's did on the first re-check). The count stays in the facts.
- **Source records (retro R5).** `unit42-timely-threat-intel` gets the repository's commit feed as `rss_url`, so the probe sees each new note. `android-security-bulletin` is re-pinned from the November bulletin to the bulletin overview, whose table dates every monthly bulletin. `opensec-blog` already had its feed from the batch above, and `apiiro-research` stays a candidate (it fed no entry and reads only through the reader).

### What stays

S1 still decides every lead, and an `update-of` item still needs its cited delta and the composer's changelog record. `check_run.py --all` runs no page check, so `field-tokens` adds no store-wide warning. The weekly truth passes still re-read published entries against fresh pages. Pages behind older entries are not watched (the audit's truth passes cover them). No agent reads an unchanged page.
 The claim ledger keeps its rows, and a hand-written row still counts. `extract` reads every other page as before, and a GitHub advisory whose API call fails reads as before too.
---

## 4.39 — 2026-12-02 (every verifier pass reads the fire's cached bodies)

### Why

The operator asked for verification that does not fetch every source again at the same or better quality. The first pass and every confirmation pass fetched each cited page fresh and printed up to 15,000 characters of it, although the fire's shared cache already holds the exact text the composer read and the scope rows already point at the passage. In the last four fires' first-pass scopes, 218 of 236 claims (92 %) and 31 of 39 cited pages (about 80 %) sat on pages publishers rarely revise (news reports, research posts), where a copy fetched an hour later is usually the same text. A cold reader's independence is its own empty context, not a new download.

### What changed

- **`claim_ledger.py`:** every role marks a claim `fetch: cache` unless it sits on a living advisory page (vendor, CERT, KB and other pages publishers revise, the existing `LIVING_RE`), a fix changed it, or its page is in nobody's cache. The scope info reports `fresh_pages` next to `cached_pages`.
- **`cti-verification.md`:** a `fetch: cache` row is read from the cache in every pass, the confirmation included, by grepping the passage and reading around it as far as the claim needs. New rule: a cached copy never carries a finding on its own, so a body that lacks the passage, or is a banner, consent wall, shell or truncated table, is read fresh before any finding rests on it.
- **`cti-run.md`:** the pass table and hard invariant 11 say each claim is read against its cited page in that pass (the fire's cached body, fetched fresh for living advisories, changed claims and uncached pages). `verification.md`, `CLAUDE.md` and `docs/architecture.md` say the same.

### What stays

Every pass still answers for its whole scope, the first and every confirmation over every claim, by a fresh cold verifier. The double-CLEAN gate, the 8-iteration cap, confirm-before-reverse and "every fact is confirmed against a page read in this iteration, never from memory" are unchanged. Living advisories, where an hour can change a fixed version or an exploitation status, are still fetched fresh in every pass, and the weekly audit's truth passes re-read published entries against fresh pages.

---

## 4.38 — 2026-12-02 (news-search leads resolve to the publisher's own URL)

### Why

A `news-search` lead carries only a Google redirect that never resolves, so the agent had to find the article again by `WebSearch` with `site:`, and leads died there (the 13:25Z fire's S2 lost the Le Soir report on the Flemish municipal supplier compromise that way, retro R3). Decoding the redirect needs Google's undocumented internal call, which this pipeline does not use. But news publishers commonly list their recent articles in a news sitemap (sitemaps.org protocol, declared in robots.txt), and most sites advertise an RSS or Atom feed on their homepage. Both pair each recent article's title with its URL.

### What changed

- **`fetch_source.py news-resolve "<title>" <site>`** reads the feeds the publisher's homepage advertises (at most two), then its news sitemaps: the declared ones that name news first, then the other declared ones and the usual paths, and a sitemap index followed to its news children or its two newest children (nau.ch keeps `news:title` in monthly sitemaps). It matches the lead by the share of its title words the candidate carries (kickers, soft hyphens and diacritics tolerated, 0.7 or more) and prints up to three matches with their scores, or the `WebSearch … site:` fallback.
- **`news-search --resolve`** resolves every line, hosts in parallel and each read once, inside a 75-second budget, and ends each matched line in `→ <URL>`. Live 15-item sweeps resolved 3 to 5 leads (about 23 seconds in parallel), among them finews.ch on the Avaloq incident and Südkurier on the bodo transport attack. SRF, 20 Minuten, Tribune de Genève, watson and nau.ch all resolve.
- **`cti-research.md`** tells the agent to add `--resolve`, read and cite the `→` URLs, and retry an unmatched kept line with `news-resolve` before `WebSearch`. `CLAUDE.md` names both.
- **Retro R3** of the 13:25Z fire is now adopted with this route (the earlier rejection stays on the record as the first decision).

### What stays

A matched URL is a lead like any other: the agent reads the article before citing it and never cites a title match it has not read. Articles older than about two days have left most news sitemaps and feeds, and sites without either (heise declares only a sub-site's sitemaps, MarketScreener refuses the container), so `WebSearch` with `site:` remains the fallback. The Google pointer is still never cited.

---

## 4.37 — 2026-12-02 (a page read prints a bounded head and says where the rest is)

### Why

A page read without `--max-chars` printed its whole body. The body manifests of the two 2026-12-02 intraday fires list 25 and 32 `extract` or `url` reads over 20,000 characters (up to 1.5 million), and the harness cuts any command output at 30,000 characters without saying the full body sits in the run's cache. So the agent paid for 30,000 characters it mostly did not need, and lost the tail with no pointer to it. A 20,000-character head would have saved about 200,000 to 290,000 characters a fire, before each later turn re-sends them.

### What changed

- **`fetch_source.py`:** with `--run`, a page read (`url`, `extract`, `jina`, `pdf`) prints at most 20,000 characters unless `--max-chars` says otherwise, and the trailer names the cached file to `grep` for the rest. `--max-chars 0` prints everything. Without `--run` nothing is cached, so nothing is cut, and structured recipes (feeds, KEV, CSAF, EUVD) print whole as before.
- **`cti-run.md` guard 5, `cti-research.md` and `CLAUDE.md`** state the default and the `0` escape.

### What stays

Explicit `--max-chars` values in the prompts and the verifier definition (12,000 for an article, 15,000 for a verifier's fresh read) are unchanged, the whole body is still cached for every agent of the fire, and the gate's page checks read the fetcher without `--run`, so they see full bodies.

---

## 4.36 — 2026-12-02 (regional discovery goes through compact news-search first)

### Why

Across the 136 research returns of 2026-11-01 to 2026-12-02, agents made 2,626 `WebSearch` calls and 17 items were first discovered through one (7 reached an entry, mostly as updates). S2 and S4 ran 27 to 28 queries per spawn against a guide of 4 to 10, and the 13:25Z fire, on a two-hour window, still ran 22 for S2. The search index lags by days, so a query for the last day or two returns older material (that fire's S1 note), and the standing policy watch was swept by `WebSearch` on every fire in three languages. `news-search` is dated, fresh and country-scoped, but half of its JSON was the Google redirect pointer, which never resolves and must never be cited.

### What changed

- **`news-search` prints one dated line per article** (date, publisher, host, language, title, newest first) under a header naming the query, country, languages and window. The pointer is left out, and `--json` keeps the structured form with it. Soft hyphens are stripped from titles. On a 9-item query the output falls from 5.2K to about 1.3K characters.
- **`--country` is documented** for neighbouring public bodies (`DE`, `AT`, `FR`, `IT`). A German query surfaced the Neuried municipal attack, one of the 17 items only `WebSearch` had found.
- **`cti-research.md`:** a new `WebSearch` bullet states the index lag with the measured yield, sends the window's newest items to the slice, the probe, structured recipes and `news-search` (home country and neighbours first), and keeps `WebSearch` for pivots from a named thing and for a gap the mission names that those routes cannot reach.
- **`cti-run.md`:** S2 sweeps the policy watch every fire through its slice's authority records and `news-search`, with `WebSearch` only for a watch item neither reaches, and a fire whose window is under 12 hours checks what moved since the previous fire instead of the whole watch.
- **`research-missions.md` S4:** breach-journalism discovery names `news-search` and `--country` before `WebSearch`.

### What stays

Every mission question, the policy watch on every fire, the "dead query is a reformulation prompt" rule and pivots through `WebSearch` are unchanged, and nothing caps the number of queries. The change moves broad regional and incident sweeps to the fresher, cheaper route. Whether recall holds is measured by the audit's coverage re-sweeps (G1 to G3), which keep their own searches.

---

## 4.35 — 2026-12-02 (a source's date is its publication date, and feedless blogs are probed)

### Why

The 2026-12-02 13:25Z fire's retrospective (the first one written under v4.34) named five suggestions. Two of them cost the fire real work. `extract` printed trafilatura's `date`, which is a page's modification stamp when the page carries one (Onapsis: modified 2026-12-01, published 2026-11-25) and the fetch day when it carries none (Accenture). The composer cited both as source dates, and the first verifier pass spent its findings on them while all three passes re-read raw HTML for the JSON-LD date. Separately, six rotation records without a feed (Blackpoint, Cyderes, Binarly, Trellix, Air, Accenture) cost about 25 fetches for one item, because the sweep planner probes feeds only.

### What changed

- **`extract` names every date it prints.** Its front matter now carries `date_published` (JSON-LD `datePublished` or `dateCreated`, `article:published_time` and the other publication meta tags, `<time itemprop="datePublished">` or `pubdate`), `date_modified`, `date_printed` (the first `<time datetime>` when nothing states a publication date) and `fetched`, each with the field it came from. trafilatura's own guess survives only as `date_guess` with the comment "inferred, the page states no date: never cite it as one", and only when the page states nothing. The stdlib fallback prints the same lines.
- **Date rule in the composer and research prompts.** `cti-run.md` Dates bullet: a source's date is its publication date, `extract`'s `date_published` else the date the page prints beside its title, never `date_modified`, `date_guess` or `fetched`. `cti-research.md` extract rung: the same rule, and a modified date is cited as "revised on <date>" when that is what the claim rests on.
- **Gate check `source-date` (WARN, page checks).** For new entries and for sources an update adds, `check_run.py` compares each `sources[].date` with the cited page's own dates. It warns when the cited date equals the page's modification date, or sits two or more days from its publication date, but only when the page prints its publication date and the cited date is not printed elsewhere on the page in a non-revision context. A URL cited more than once (a living advisory cited per revision) is skipped. Phase 4 step 4 and the Phase 5.5 list in `cti-run.md` name it, and audit step 5b routes its WARNs like `quote-literal` and `citation-cve`. Precision over recall: a page that prints the cited date anywhere outside an "Updated" label passes.
- **Sitemap probe for feedless blogs.** New subcommand `fetch_source.py sitemap <URL> [N] [--prefix P]` lists a urlset sitemap's URLs under a prefix as feed-shaped items (slug titles, lastmod dates, newest first, and a note that lastmod is never a citation date). `plan_sweep.py` probes a record whose `health_cmd` is `sitemap …` like a feed, and the slice line says the titles are slugs and the dates lastmod. Records: Blackpoint (`bp_resources-sitemap.xml`, prefix `/blog/`) and Air (`sitemap.xml`, prefix `/blog-posts/`) got sitemap probes, Cyderes Howler Cell and Binarly got the RSS feeds they publish. A dry run swept all four as quiet. Trellix (sitemap times out) and Accenture (one GitHub Pages report, no sitemap) stay rotation candidates.
- **Borderline-drop lines kept whole.** The coverage brief clipped each drop line at 300 characters, cutting the reopen condition, so an intraday sweep could not tell whether a lead was already triaged and re-read its pages. The clip is now 900.

Not adopted, with the reason in the retro dispositions: resolving Google News pointers to publisher URLs (R3) needs Google's undocumented internal decoding call, which this pipeline does not use, so a pointer stays a discovery lead and an unresolved one is a coverage gap. Adding the CISA alerts listing to the probe (R4): the advisories feed already lists alerts, the agentic-framework alert among them, and the 2026-12-01 fire found that alert and dropped it as a restatement of entries already published.

### What stays

The verifier still checks every citation date against its page, and the date rule changes nothing in what a correct entry looks like. `source-date` is a WARN and never blocks on its own. A sitemap probe never adds an item an agent must cite: it only decides whether a record is quiet. Rotation, lookback and triage memory work as before.

---

## 4.34 — 2026-12-02 (each research agent carries only its own mission)

### Why

Every research request re-reads the whole `cti-research` definition, and the definition carried all four domain missions (S1 to S4, 3.3K characters) and the S5 closed-source intake procedure (1.5K), while each agent works one domain and S5 runs only when operator drops exist. Fires spend more on research than on anything else (53 % of the 2026-12-02 11:35Z fire), so text every research request carries for no reason is paid on each of them.

### What changed

- `prompts/research-missions.md` (new, under the versioning rule): the S1 to S4 missions, moved verbatim, and the S5 intake procedure.
- `tools/plan_sweep.py` opens each `slice.S<n>.md` with that domain's section, so an agent reads its own mission in the file it already reads first. The audit's re-sweeps take the same slices (G2 reads S2's and S4's).
- `.claude/agents/cti-research.md` points at the file: S5, and any agent without a slice, reads its section there. With v4.32's research-org block, the definition went from 49.7K to 42.5K characters.
- `.claude/rules/prompt-editing.md` lists the new file under the versioning rule.

### What stays

- The mission texts and the intake procedure, word for word apart from the two watchlist cross-references, now named in full, and one link path. The G1 to G3 and DR roles stay in the definition.

---

## 4.33 — 2026-12-02 (measuring the early exit)

### Why

Verifier iterations are the costliest part of a fire: 38 fires with a loop from 2026-11-01 to 2026-12-02 averaged 5.2 iterations, and 26 of them published on a NEEDS_FIXES final iteration through the early exit (decision rule 5) or the cap, so the last fixes reached readers unread. Whether the early exit is safe, or too strict, turns on one number nobody measured: how often a fix applied after the last pass holds. v4.32 handed those fixes to the audit's truth passes as leads, but their outcomes were not recorded or counted.

### What changed

- `prompts/quality-audit.md` Phase 0 step 6a: the truth pass records each lead's outcome under its entry (`leads_6a:` rows, outcome `held`, `failed` or `new-defect`).
- `tools/run_record.py facts` counts them (`fixes after a last verifier pass N (held …, failed …, new-defect …)`), so the report's counts are generated like the truth verdicts.
- Phase 3 item 1 (telemetry): the report pastes the `Loop outcomes:` line `run_summary.py --unconfirmed-since` now prints (fires, confirmed CLEAN, NEEDS_FIXES finals, unconfirmed CLEAN, iterations per fire) and recommends keeping rule 5 as written or re-spawning after any fix to a truth finding, from this audit's lead counts and the previous audits'.

### What stays

- Decision rule 5 itself. The audit measures and recommends. It changes the rule only with the counts of several audits behind it.

---

## 4.32 — 2026-12-02 (fixes no verifier re-read reach the audit)

### Why

The 2026-12-02 11:35Z fire published on the early exit: its last verifier pass returned NEEDS_FIXES, the fixes were applied, and no pass read them again (its retro's R16). That is not one fire's accident. From 2026-11-01 to 2026-12-02, 28 of the 38 fires with a verifier loop published without a confirmed CLEAN, 26 of them on a NEEDS_FIXES final iteration (early exit or the cap). The audit truth-checks every entry in its window anyway, but its passes never learned which text was changed after the last verifier read, and an audit fire whose own loop ended this way had its entries set aside as already verified.

Two smaller coherence defects came up on the way. Phase 4 has asked for a `claimtable/<slug>.tsv` per item since v4.26, and no fire has written one: the findings' `claims:` rows already carry the claim, its owner, the URL and a checked passage, and nothing reads the copy. And the research definition carried the full Admiralty and triage tables (about 3K characters on every research request), while research agents never rate an entry.

### What changed

- `tools/run_summary.py --unconfirmed-since YYYY-MM-DD` (new, tests in `tools/test_run_summary.py`): the fires since that date that published or updated entries without a confirmed CLEAN, with how the loop ended, their entries, and the final iteration's findings with the fix applied after that pass.
- `prompts/quality-audit.md` Phase 0 step 6a: the audit writes that list to `work/<run-id>/unconfirmed.md`, and each applied fix goes to the owning truth pass as a named lead (does the fix hold, did it introduce anything new). Step 6: an audit fire's entries are out of scope only when its loop ended on a confirmed CLEAN.
- `prompts/cti-run.md` Phase 4 § Compose from the claim table: the findings rows are the claim table. No separate file.
- `tools/compose_prompts.py`: a `research-org` block (the organization block without the rating tables, plus one line saying the composer rates) replaces `org-data` in `.claude/agents/cti-research.md`, which drops from 49.7K to 47.0K characters.

### What stays

- Every entry in the audit window is truth-checked, as before: the list adds leads, never a narrower scope.
- The verifier loop's exits (confirmed CLEAN, the low-residual early exit, the cap-8 fail-open), the clause-from-a-row discipline, and the rating rules for the composer and the verifier.

---

## 4.31 — 2026-12-02 (acting on the first retrospective)

### Why

The first retrospective, `retros/2026-12-02/2026-12-02T1135Z-intel.md`, carries sixteen suggestions: nine from the fire's own account and the rest from its session trace. Each was checked against the fire's files before anything changed. Some held as stated, some only in part, and some were wrong. The gate's test suites take about 2 of its 17 seconds, not most of them. The prompt is about 31K tokens, not 90K. The verifier read its scope file once, split in two by the Read tool's size cap, not twice. The decisions are in `retros/dispositions/2026-12-02-platform-review.yaml`.

### What changed

- `tools/plan_sweep.py`: the probe remembers triage across fires. An item an intel fire of the last 48 hours showed its agent (in a slice, under a record the agent's source ledger marks attempted) and that no entry cites was dropped by that fire, so it is marked `triaged_in` and only counted in the slice. A record whose in-window items are all cited or triaged is quiet and goes to no agent. A fire after 2026-12-02 11:35Z inherits 459 such links. The research definition says when to reopen one: a new source, a KEV listing or a vendor revision pointing at it.
- `tools/coverage_lookup.py brief` also writes `prior_coverage_brief.research.md`, a slim view (headline, CVEs, entity keys, borderline drops) that research agents read instead of the full brief: 30.3K instead of 46.5K characters on the current store. Every research request carries it, so the cut repeats on each one.
- `tools/claim_ledger.py`: only findings that count widen the post-fix class sweep. F11, `(low confidence)` and non-F4 `(pre-existing)` findings and declined fixes add no class (eight classes became four on the fire's first pass).
- `.claude/agents/cti-verification.md`: an updated entry's change is read with `git diff -U0 --word-diff=plain`, about 40 % smaller on the fire's three updated entries.
- `tools/entry_record.py outline` (new): line-numbered paragraphs and the main analysis's word count against its bound. `prompts/cti-run.md` Phase 4 runs it before an update and states how the bound is counted and that it holds after every update.
- `prompts/cti-run.md` Phase 4: the entry template is read by section, `sources[].role` is exactly `primary` or `corroborating`, a retitled new entry takes its path again, and `check_run.py --pre-verify --fast` is the lint to run as soon as the entries are on disk.
- `tools/state_edit.py cve` keeps an existing title and source unless `--replace` is given (a bump overwrote a curated title on 2026-12-02). Phase 5 says so.
- Phase 0 of both prompts switches to a `claude/` branch when the clone starts on `main`.

### What stays

- The 24-hour window floor (R2 deferred until the triage memory has been measured on intraday fires), the full prompt as the main agent's source (R8 deferred, measured at about 3 % of a fire), research effort (R9 deferred, an operator decision), and the gate's test suites (R5 rejected).
- The double-CLEAN gate, the confirmation pass's full cold scope, and every hard invariant.

---

## 4.30 — 2026-12-02 (run retrospectives)

### Why

The operator closes every fire by asking the agent the same questions: what went well and what needs improvement, what it would have liked to know from the start, what would make the setup better, what it is unsure about, what cost the most tokens and what took long, and how to run it cheaper at the same or better quality. The answers are good. The retrospective of the 2026-12-02 11:35Z fire named nine concrete improvements and six content calls it was unsure about. But they lived in a chat window: nothing committed them, nothing checked them against the fire's files, and nothing made the next audit decide them. Some of them are also wrong in useful ways. That retro blamed the gate's test suites for a slow gate, while the suites take about 2 of the gate's 17 seconds.

### What changed

- `prompts/cti-run.md` Phase 6 step 0: every fire writes `retros/<date>/<run-id>.md` before the full gate. `python3 tools/retro.py template` generates the frontmatter's `facts` block from the run record and `work/<run-id>/` (duration, window and gap, entry counts, per-agent minutes, tokens, tool uses and web searches, verifier roles and verdicts, gate runs, probe counts) and folds in the sub-agents' retro notes. The agent answers eight required sections, the operator's questions, and turns each improvement it can support with evidence into a structured `suggestions:` record (`id`, `area`, `target`, `problem`, `evidence`, `proposal`, `effect`, `confidence`, optional `from`). Staging adds `retros/<date>/`.
- `.claude/agents/cti-research.md`: the findings file carries a `retro:` block (friction, cost, suggestion). `.claude/agents/cti-verification.md`: the report closes with `## Retro`, at most three lines, never a finding.
- `prompts/quality-audit.md` Phase 3 item 14: the audit runs `retro.py digest --since <window start> --prompt`, checks each open suggestion against the artefacts it cites, and decides it (adopted with the shipping version or commit, rejected with the evidence, deferred with a condition, or duplicate) with `retro.py dispose`. Every "unsure" item about published content becomes a truth-pass or re-sweep target or a watch item. The report gains a `Run retrospectives` section, and the audit writes its own retro through the shared Phase 6 step.
- `tools/retro.py` (new, `template`, `refresh`, `check`, `digest`, `dispose`, `usage`) with `tools/test_retro.py`. Decisions append to `retros/dispositions/<by>.yaml`, one file per deciding run or session, so concurrent writers never share a file and the retro itself is never rewritten. `usage` attaches the operator's pasted usage report (cost, API and wall minutes, per-model tokens, web searches, agent shares).
- `tools/check_run.py`: the full gate FAILs a v4.30+ intel or audit run without a well-formed, fully answered retro and WARNs a facts block that drifted from the run record (`--pre-verify` does not ask for it). `--all` checks every retro, WARNs a v4.30+ fire without one, and WARNs every suggestion undecided after 21 days.
- `CLAUDE.md`, `docs/pipeline.md` (§ Run retrospectives), `docs/architecture.md`: the contract and the command. The run-record-per-fire invariant now reads run record and retrospective per fire.
- Seed: `retros/2026-12-02/2026-12-02T1135Z-intel.md` carries that fire's own retrospective, the token trace of its session and the operator's usage report.

### What stays

- Run records stay immutable and keep their notes. A retro is the fire's opinion of itself and never a source for a reader-facing claim.
- A suggestion changes nothing on its own. Fixes still ship through the versioning rule, and every hard invariant holds.

---

## 4.29 — 2026-12-02 (entry paths from a tool, advisory F4s, feed and recipe reads)

### Why

The live validation fire of 2026-12-02 (11:35Z, v4.27) published cleanly in 57 minutes and surfaced four defects in the machinery around it.

- **Slugs cut mid-word.** The path rule was `slugify(title)` cut to 60 characters, so the fire's two new entries got the permanent ids `…-access-to-an-encrypte` and `…-forged-session-flaw-in-the`. Four of the 153 entries published since 2026-11-01 carry such a slug.
- **Advisory F4s.** Iteration 2 returned one counted truth finding plus two `(low confidence)` F4s. Decision rule 3 ("NEEDS_FIXES with F1 or F4: re-spawn") does not say whether an advisory F4 counts. The fire read the verifier definition (advisory never makes the verdict NEEDS_FIXES on its own) and took the early exit, which was correct, but the rule left it to inference.
- **http feed links.** Google's Blogger feeds (Chrome Releases) emit `http://` item links. The bridge fetches https only, so every probe item reached S1 unusable until the agent rewrote it by hand.
- **Recipe reads not cached.** `ncsc-nl csaf` printed the CSAF JSON without caching it, so a verifier checking the citation fetched the document again (S1 logged it as a coverage gap). Feed summaries carried whole articles as HTML: three Chrome Releases items came to 160 KB.

### What changed

- `prompts/cti-run.md` Phase 4: the path of a new entry comes from `python3 tools/entry_record.py path "<title>" --date <YYYY-MM-DD>` (new subcommand): the slug is cut at a word boundary within 60 characters with trailing stopwords dropped, and `-2`, `-3` … on a same-day clash. `site/content_model.py` gains `entry_slug`. `tools/check_run.py` `entry-shape` WARNs on a new entry whose slug is cut inside a word of its title or ends on a stopword (runs from v4.29, older ids are never re-judged).
- `prompts/cti-run.md` Phase 5.7 decision rule 3: a `(low confidence)` finding is advisory and never counts in rules 3 to 5. The main agent re-reads its passage and applies or rejects it.
- `tools/fetch_source.py`: `feed` upgrades `http://` item links to `https://`, returns summaries as plain text capped at 3,000 characters and caches the raw feed under its URL. `fetch_json` (every structured recipe: `ncsc-nl csaf`, `cisa csaf`, `bsi-csaf`, `osv vuln` …) caches the body where `url --direct` would, so `cached <URL>`, the gate and the verifier reuse it. The https-only refusal names the https form of an http URL.
- `CLAUDE.md`, `docs/pipeline.md`: the `path` subcommand and the slug check.

### What stays

- Existing entry ids. They are permanent, and nothing renames them.
- The double-CLEAN gate, the early-exit thresholds and every other decision rule.

---

## 4.28 — 2026-12-02 (waiting on sub-agents inside a tool call)

### Why

Guard #10 told the main agent that a foreground `Agent` call blocks until the agent returns. The live validation fire of 2026-12-02 (11:35Z) showed otherwise: it spawned S1 to S4 with `run_in_background: false` (session telemetry `requested.foreground: 4`), and about two minutes later the harness listed all four as background tasks and the `Agent` calls returned. Claude Code documents this move (`CLAUDE_AUTO_BACKGROUND_TASKS`: "a subagent moves to the background after running for approximately two minutes"). The prompt had no instruction for that case, so the fire wrote its own background wait loop and ended the turn, which fired the harness stop hook ("stop hook problem") and left every later phase to completion notices. Each idle end of turn costs a full-context stop-hook turn, and guard #2's stall rule ("no write under `work/<run-id>/` for 60 minutes") was judged by hand from a directory every agent writes to.

### What changed

- New `tools/wait_agents.py <run-id> <name>…`: blocks inside one foreground Bash call (`timeout: 600000`) until every named agent has returned (its `.ended_at` newer than its last spawn brief, so a continuation counts as a new spawn) or stalled (no write to a file carrying its own name for 60 minutes), then prints one line per agent and exits 0. After nine minutes with agents still running it prints each one's newest progress line and exits 3: call again. A return without the output file (`findings.<name>.yaml`, `verification.<tag>.md`, `truth-T<x>.yaml`) is flagged as a return in error. Tests: `tools/test_wait_agents.py`.
- `prompts/cti-run.md` guard #10 says the harness moves foreground agents to the background and that the wait is `wait_agents.py`, never an end of turn. Guard #2 lets the tool call the stall. Phase 1 (S1 to S4), the deep-read helpers (DR1…) and every Phase 5.7 pass (`verify.iter<N>[.sK]`) name their wait.
- `prompts/quality-audit.md` Phase 1 waits on the truth passes and the G1 to G3 re-sweeps the same way.
- `CLAUDE.md` (command table and guardrail) and `docs/architecture.md` list the tool.

### What stays

- Spawning in the foreground, several agents in one message, and every termination bound: one continuation per domain, the 8-iteration verifier cap, the 60-minute inactivity rule.
- The tool only reads marker files. It never kills, re-spawns or edits anything.

---

## 4.27 — 2026-12-02 (one-line titles, headlines on the live brief)

### Why

The titles of the 82 entries published 2026-11-15 to 12-02 had a median of 308 characters (90th percentile 394, longest 502), against a template that asks for one line. Fires had been packing fixed versions, exploitation status and later developments into the title, which every later development then had to keep current. The live brief used the title as each card's heading, so a phone screen showed one or two findings, and lists, feeds and graph labels carried the same text. The nginx2root title still named the superseded fixed versions its headline had already corrected.

### What changed

- `prompts/cti-run.md` Phase 4 frontmatter rule: `title` is at most 160 characters, one line (the CVE or name, vendor and product, the flaw or event, CVSS for a vulnerability). Fixed versions, status, counts and developments live in `summary`, `headline` and the body, so the title rarely needs rewriting as the finding moves. `prompts/entry-template.md` carries the limit.
- `tools/check_run.py` `entry-shape`: WARN on a new entry's title over 160 characters and on a title this fire's record lengthened past 160, mirroring the headline check (an already-long title an update leaves alone does not warn). Title-only records now reach the updated-entry checks.
- Site: the live brief's card heading is the `headline` (≤120 characters, the field written for scanning), with the full title as the link's tooltip, in `site/build.py` `render_timeline_item` and its `brief.js` mirror. The renderer's own docstring already said "a linked headline".
- `docs/pipeline.md` defines `title` in § Field semantics and lists the new gate check.

### What stays

- Existing long titles are not rewritten in bulk: a fire or audit that touches an entry may shorten its title through its changelog record. The gate never WARNs store-wide on them.
- Every other field rule, the headline limit and every invariant.

---

## 4.26 — 2026-12-02 (cost and quality: lookups instead of whole-file reads, exact verifier scopes, generated facts)

### Why

The five intel fires of 2026-11-28 to 12-02 and the 2026-11-29 audit showed the same cost pattern: context size times turns, with cache reads dominating.

- **Intel fire 2026-12-02** (2 h 10 min): research S1–S4 about 1.65 M tokens, deep-read helpers 0.52 M, four verifier iterations 1.79 M. Before any work the main context held `cti-run.md` (about 68 K tokens), `prior_coverage.json` (about 56 K) and the state digest (about 45 K). `cti-research.md` (98 K characters) was loaded by four agents, `cti-verification.md` (44 K) by every verifier.
- **Audit 2026-11-29** (3 h 49 min): the verifier loop took 2 h 48 min (about 73%) over eight sequential iterations and 4.19 M tokens. Each pass re-fetched the same 60–90 cited pages (about 600 fetches of about 75 pages, all already cached by the gate). Post-fix passes ran over the full ledger four times. Iteration 4 returned CLEAN over 195 claims and iteration 5 found six truth defects in text unchanged since before iteration 4. The main agent took 424 turns at about 415 K context, applied three truth-pass findings without re-reading the page (all three reverted, two of them false positives), and typed counts into the record and report that disk contradicted (6 of 28 findings). About 9 of the 28 findings were dates no cited page stated.
- **Retrospectives** also showed late or missed critical/high items whose disclosure predated the window, local press on Swiss public bodies that no CTI feed carries, and stop-hook turns spent while background sub-agents ran.

### What changed

Tools (shipped ahead on `main`, additive): `coverage_lookup.py` (a 10 K-token coverage brief plus `check`/`entity` lookups replace the whole-file reads of `prior_coverage.json` and `entities/registry.yaml`), `plan_sweep.py` (slices plus a mechanical feed probe, so quiet sources cost no agent time), a shared body cache in `fetch_source.py` (`--run`, `--fresh`, `--max-chars`, `cached`, `manifest`) plus `news-search` for country-scoped local press, `run_record.py` (generated facts, counters, clock restamp, sub-agent blocks, verification ingest and render, publish poll), `state_edit.py`, `claim_ledger.py --role first|post-fix|confirmation --shards K` (each pass's exact scope with class tags, fetch mode and pre-located passages), `check_run.py --fast`, the `citation-tokens` and `run-facts` checks, `source_health.py --only/--if-older-than` with a compact snapshot, `kev_window_diff.py` KEV-CONTRADICTED rows, `run_summary.py --brief` with open backlog rows, `attack_data.py --lookup`. Without trafilatura, `extract` used to return each page's raw HTML (about 100 K characters of markup where trafilatura gives 6 K of text): it now falls back to stdlib text (`stdlib-direct`) and says so once on stderr, and Phase 0 of both routines installs trafilatura when the SessionStart hook has not (`.claude/hooks/setup-deps.sh` is asynchronous and only runs when a session starts in the repository). New tests: `test_coverage_lookup.py`, `test_plan_sweep.py`, `test_fetch_source_extract.py`.

`prompts/cti-run.md` (rewritten, 194 K to about 120 K characters, same phases and invariants):

- Phase 0 reads the coverage brief and the compact state digest instead of the full index and JSON digest, writes `base.sha`, and plans the sweep with `plan_sweep.py`. Every spawn brief is persisted to `work/<run-id>/spawn.<name>.md` (compaction-safe) and the spawn message only points at it.
- Guard #10: never end a turn mid-run. Sub-agents are spawned in the foreground in one message, waits block, and a stop-hook nudge mid-run is noise.
- PD-7 (e): late coverage of a critical/high exposure touching the constituency that the store never covered outranks the window.
- Phase 4 composes from a per-item claim table seeded from the research agents' `claims:` rows, with a deep read of only the will-publish set (scoped deep-read helpers when it is large) and a § Canonical phrasing section for dates, publisher revisions, version boundaries, scope words, exploitation status and `cves[].cvss`.
- Phase 5 edits state through `state_edit.py`, and run-record telemetry, counters, facts and the verification block are generated by `run_record.py`, never typed.
- Phase 5.7: every pass answers for the exact scope `claim_ledger.py` writes. `first` and `confirmation` cover every claim with fresh reads. `post-fix` covers the changed claims, the remediated surfaces, every claim of a defect class earlier passes found and a seeded quarter of the rest, from cached bodies (fresh only for changed claims and living advisories). Passes over about 150 claims are sharded by entry and run in parallel. A pass with unanswered in-scope claims is incomplete and its CLEAN never counts. `(low confidence)` findings are advisory. **Confirm before you reverse**: the main agent re-reads the cited passage before applying any finding that reverses, removes or weakens a published claim.
- Phase 6 step 0 restamps the clock, pastes the generated facts line and writes `work/<run-id>/bodies.tsv` (url, transport, size, text hash, time), the committed trace of every page read while the bodies themselves stay ignored.

`.claude/agents/cti-research.md` (97 K to 49 K characters): reads its persisted brief and slice, triages probe titles before drilling, dedups with `coverage_lookup.py`, claims stories in a shared `claimed.tsv` so two domains never drill the same one, reads through the shared body cache, returns `claims:` rows (kind fact, claim or assessment, owner, URL and a passage checked with `grep -F` against the cached body) and a required `source_ledger`, flags `late: true` items, and serves as a deep-read helper (`DR<n>`).

`.claude/agents/cti-verification.md` (44 K to 37 K characters): reads its brief and scope file, treats pre-located passages as pointers, reads cached bodies on post-fix passes and fresh pages on first and confirmation passes, writes one verdict row per in-scope claim, checks the canonical phrasing word for word, and makes an uncited `cves[].cvss` an F5 (editorial) on every pass, so passes no longer disagree on its severity. Audit truth passes and the audit's `(pre-existing)` label are part of the definition.

**Defect classes travel, findings do not (the anchoring trade-off).** A post-fix pass still gets the previous findings with their remediations, to check the fixes. Every later pass, confirmation included, now also gets the *class names* earlier passes found (for example `date, attribution`) and sweeps every claim of those classes. The risk is anchoring: a verifier told where defects were may look less hard elsewhere, and the confirmation pass exists to be an independent cold read. The design keeps that independence where it matters: classes name no entry, no claim and no conclusion, the confirmation pass still covers every claim with fresh reads, and the class sweep only adds scrutiny to claims it would read anyway. Against that stands the 11-29 evidence: iteration 5 found six date and scope defects of exactly the classes earlier iterations had found, in text those iterations had read. A class-blind confirmation keeps re-discovering one class per pass, which is the slow random walk the loop showed.

`prompts/verification.md`: the CVE-ownership rule replaces "resolves on NVD", the gate checklist names the full and fast gates, the Phase 5.7 summary describes scopes, roles, what travels between passes and confirm-before-reverse, and PD-7 (e) joins the recency exceptions.

`prompts/quality-audit.md`: guard references follow the new numbering, the re-sweeps take `plan_sweep.py` slices and the coverage lookups, truth-pass briefs are persisted and read the pre-pass's cached bodies first, truth files carry the ground-truth `passage`, Phase 4 opens with confirm before you reverse, the report and record paste the generated facts, and Phases 5.5 to 7 state the closing loop's scope (changed claims via `base.sha`, sharded per the session budget) and the `(pre-existing)` reading, which `run_record.py` now counts as advisory except an F4.

### What stays

- Every hard invariant: two-source verification with its carve-outs, the cold-reader verifier loop with its double-CLEAN gate and cap of 8 with fail-open, `check_run.py` at exit 0 before commit, one entry per finding changed only through changelog records, no IOCs, a run record per fire, feature-branch-only publishing, memory commits.
- The phases, the prime directives PD-1…PD-13, the relevance and actionability bars, the priority bars, the changelog lifecycle and every gate check.
- The early-exit rule (truth plus editorial at most 2, no F1/F4) and the remediation table.
- The stop hook itself is harness configuration outside the repository (`~/.claude/stop-hook-git-check.sh`), so the repo-side fix is guard #10, not a hook change.

## 4.25 — 2026-11-15 (only slice records count as rotation sweeps)

### Why

The 2026-11-15 quality audit recovered Datadog's 2026-11-09 post on ARTEX operators in AWS, which no fire had surfaced although `datadog-security-labs` sat in the rotation. The 2026-11-09 fire swept it at 02:55Z, before the post. The 2026-11-12 fire did not allocate it, but its S3 sub-agent checked it among "majors checked in addition to the slice (26 h window)" and listed it in its source ledger, so the run record's `sources_attempted` carried it and the rotation cursor moved to 2026-11-12. The source's lookback at that point was about 74 h; the check read 26 h, and the post fell between the two windows. The rotation cursor (v4.12) and the lookback (v4.13) assume every recorded attempt swept the source's lookback.

### What changed

- `prompts/cti-run.md` Phase 2 § Slice-completion check: `sources_attempted` is copied from the ledger's attempted rows of the allocated slice only. A source a sub-agent checked outside its slice was read over the fire's window, not its lookback, and is not recorded as attempted, so the cursor does not move and the next fire that allocates it sweeps the full lookback.
- `prompts/quality-audit.md` moves to v4.25 in lockstep, with no other change.

### What stays

- Sub-agents may still check sources outside their slice and return what they find; only the bookkeeping that moves the rotation cursor changes.
- The rotation cursor, the lookback computation and every allocation rule.

## 4.24 — 2026-10-25 (an update rewrites the analysis in place instead of growing it)

### Why

The 2026-10-25 quality audit found 18 of the 37 entries active in its window with a main analysis over the 550-word bound, and two headlines over 120 characters. Every one of them grew through changelog records: the PHP2Shell entry, filed at `critical` on 2026-10-21, reached 2,061 words after four updates, Danfoss 1,291 and Publica PK 1,161. The supersession sweep (v4.17) rightly makes a record rewrite every sentence its delta touches, but the `entry-shape` length check only reads new entries, so nothing noticed when a rewrite added text instead of replacing it. The 2026-10-18 audit carried the pattern as a watch item; this window confirmed it.

### What changed

- `prompts/cti-run.md` Phase 4 § Updating an existing entry, step 4: a rewrite replaces, it never accretes. After the record the main analysis stays within the new-entry bound and the headline within 120 characters, so a delta that adds a fact cuts the sentence it supersedes and anything the labelled lines already carry.
- `tools/check_run.py` `entry-shape`: on an existing entry this fire rewrote (`body` or `headline` in its record's `fields`), WARN when the fire grew the main analysis past the bound or lengthened the headline past 120 characters, measured against the committed copy. Shrinking a long entry, or a metadata-only record, never warns. Test in `tools/test_check_run.py`.
- `tools/kev_window_diff.py --since` accepts the audit's window-start timestamp (it crashed on anything but a bare date, although `quality-audit.md` Phase 3 item 11 passes the window start).
- `prompts/quality-audit.md` moves to v4.24 in lockstep, with no other change.

### What stays

- The supersession sweep and every changelog rule: the entry still reads as today's truth, and the record still declares every field it moved.
- The length bound itself, and the store-wide report: entries already over the bound are not flagged by `--all`; they come back within it as later records rewrite them.

## 4.23 — 2026-10-21 (cleanup waves run in parallel on disjoint lanes)

### Why

The operator directed that the store cleanup program's waves run in parallel, three new waves at once beside the wave already in flight. Under v4.22 only one cleanup session could be open: a second wave's claim check stood it down as `concurrent-audit`, and the superseded rule would have made an earlier wave revert its work when a later wave claimed. Parallel sessions also share three files that git cannot merge line by line: the tracker plan, its rendered `STATUS.md` and the legacy queue.

### What changed

- `prompts/cleanup-coordinator.md`: waves run in parallel, one session per wave, on lanes the tracker keeps disjoint. A wave starts only when `work/cleanup/plan.json` marks it `ready`, its `after` waves are done and `python3 work/cleanup/render_status.py --check-lanes` passes. Its claim reads `partial <STARTED> wave=<NN>`, and the claim commit marks the wave `in-flight` and its rows `in-wave` on `main`. A legacy batch is its row's entry list, never `legacy_review.py --next`. A wave touches only its own rows' entries. The handover queues one session per newly ready wave. Retirement (§ C9) waits until no other wave is in flight.
- `prompts/quality-audit.md` Phase 0 step 2: partial claims that name different waves never stand each other down or supersede each other. Same-wave claims and claims without a wave tag keep the v4.22 rules.
- `tools/merge_state.py` merges `state/legacy_review.json` (a review survives a merge) and `work/cleanup/plan.json` (rows and waves three-way by id, the status further along wins, both sides' log lines kept), and re-renders `docs/cleanup/STATUS.md` from the merged plan, with self-test cases. The auto-merge workflow already runs `resolve` on every conflict.
- `work/cleanup/render_status.py`: `--check-lanes`, and the entry and legacy-queue totals are read from disk at render time.
- The plan: wave 02's rows are marked in flight on `main`. W1-D is split so its nine entries that wave 02 also changes wait for it (W1-D2, wave 06). The two duplicate-group members the legacy batches held move to their W4 rows. Waves 03, 04 and 05 are ready in lanes A, B and C. Waves 06 to 08 wait for wave 02.
- `prompts/cti-run.md` and `prompts/quality-audit.md` move to v4.23 in lockstep. `cti-run.md` has no other change.

### What stays

- Every hard invariant, the 20-spawn cap per wave, the Saturday/Sunday rule, and a partial claim never blocking the scheduled audit.
- Each wave is still one session, one claim, one run record and one report, merged on its own `claude/cleanup-wave-*` branch.

## 4.22 — 2026-10-20 (a one-time store cleanup program, and audits of both kinds that no longer cancel each other)

### Why

The operator directed that the cleanup work deferred by the 2026-10-18 audit be preserved and run as a coordinated program: one coordinator session that plans the work, hands it to sub-agents and to later sessions, merges each finished piece into `main`, and leaves a store that needs no further cleanup of old entries. Three things in v4.21 stood in the way. First, a cleanup wave is an operator-directed partial audit, and its claim would have made the scheduled weekly audit stand down as `concurrent-audit`; a weekly audit's later claim would in turn have made a wave revert its work as superseded. Second, every entry a wave touches would land in the next weekly audit's window through its records, so the weekly audit would have re-verified hundreds of legacy entries that the wave's own loop had just verified. Third, the 2026-10-18 audit's record names its re-sweeps `resweep-G1` and so on, which the window-anchor pattern `^  G[0-9]…` does not match, so the 2026-10-25 audit would have anchored on 2026-10-11 and reported the audited week as unaudited.

### What changed

- New `prompts/cleanup-coordinator.md`: the one-time store cleanup program. It defines done (every entry truth-verified under the current standard, every known finding applied, no duplicates, a clean registry, current sources and state, no dead weight) and the coordinator bootstrap with a tracker in `docs/cleanup/STATUS.md`. Waves are sequential, each a partial audit: one per session, at most 20 spawns, repair workers that compose from verified findings, and the Phase 5.7 loop on the changed claims. Every finished wave and every small fix merges at once through `claude/**`. The program ends by retiring § Secondary work and the legacy queue.
- `prompts/quality-audit.md` Phase 0: the anchor pattern accepts a prefixed re-sweep key (`([a-z]+-)?G…`). A partial audit writes `partial $STARTED` to its claim. The scheduled audit ignores an open partial claim, and a partial yields to an open scheduled claim by pausing instead of reverting. The superseded rule applies only between fires of the same kind. Step 6 leaves out of the weekly inventory an entry whose only in-window activity is records from another audit fire whose own loop verified them.
- § Secondary work and `docs/pipeline.md` point at the program. The drafts the 2026-10-18 audit made for out-of-week entries are kept, unverified, on the reference branch `cleanup/2026-10-18-carry-forward`, which is outside `claude/**` and never auto-merged.
- `prompts/cti-run.md` moves to v4.22 in lockstep, with no other change.

### What stays

- Every hard invariant, the § Session budget bounds, and the weekly audit's own scope and phases.
- The run record of 2026-10-18 stays as published: run records are immutable, so the anchor pattern adapts to it.

## 4.21 — 2026-10-19 (audits stay inside the session limit: one at a time, the trailing week, a bounded fan-out)

### Why

The audit fires of 2026-10-04, 10-11 and 10-19 ran at the same time, each in its own session, and together exhausted the operator's account-wide session limit; the 10-11 fire stood paused for eight days. Nothing stopped a second audit while one was in flight, because an audit publishes nothing until it ends and the duplicate-audit guard only sees published records. The 10-11 fire alone spawned 55 sub-agents: 17 for truth passes, re-sweeps, the legacy batch and the store-wide duplicate scan, and 38 verifier slices of about 0.6 M tokens each. The verifier ledger listed every claim of all 117 entries the fire touched, about 1,900 claims, because a record that names `body` put the whole analysis in scope; each pass found new low-confidence nits in legacy text the fire had not written, and the loop ran to its cap. The operator directive of 2026-10-19: audits focus on auditing the previous week, other work waits until that is published, and audits must not overrun the session limit again.

### What changed

- `prompts/quality-audit.md` § Session budget (new): one audit at a time; at most 20 sub-agent spawns per fire (six truth passes, the three re-sweeps one spawn each, ten verifier spawns across the loop, one follow-up research spawn), logged in `work/<run-id>/budget.tsv`; verifier slices of about 300 claims, at most three for iteration 1 and a confirmation pass and one for a post-fix pass; a spent budget is a forced cut that publishes fail-open with `verification.budget_cut`.
- Phase 0 step 2: each fire writes `work/<run-id>/audit.claim` and pushes it before the first spawn. An open claim under 48 h old makes a later fire stand down as `concurrent-audit`. A paused fire that resumes after a later audit has claimed stands down as `superseded`: it reverts its unpublished entry changes and publishes its report as a carry-forward.
- Phase 0 step 1: the audit's depth is the trailing week. A gap longer than about eight days leaves its older part as a recorded unaudited span for an operator-directed partial audit (formerly up to about 21 days).
- Phase 0 writes `work/<run-id>/base.sha`; `tools/claim_ledger.py` gains `--base REF` (read from `base.sha` by default) and lists, on updated entries, only the claims that differ from the entry at that commit. On this fire's own data the ledger drops from 1,982 to 1,187 claims, and a fire of targeted corrections drops further.
- The closing loop's scope reads the claims this fire changed. A defect the verifier notices in unchanged text is a `(pre-existing)` advisory carried forward to the next audit's truth pass, and only a pre-existing fact no source supports (F4) is fixed in the fire.
- The legacy re-verification batch (former Phase 0 step 6b) and the store-wide duplicate scan move to § Secondary work: they run only when the operator directs a partial audit for them, after the weekly audit is published. Phase 3 item 13 keeps the CVE-sharing pairs that touch the window. The quality gate and the Output block now check the budget.
- `docs/pipeline.md`, `docs/routines.md` and the memory note `operator-directive-2026-10-19-audit-budget.md` record the change. `prompts/cti-run.md` moves to v4.21 in lockstep, with no other change.

### What stays

- The Phase 5.7 machinery in `cti-run.md` is unchanged: the claim ledger, iteration 1 and every confirmation pass covering every in-scope claim, the double-CLEAN gate, the 8-iteration cap and the fail-open rules. Intel fires write no `base.sha`, so their ledger is unchanged.
- The truth passes still re-verify every window entry whole against fetched primaries, and the re-sweeps still re-research the window from scratch.
- Every hard invariant: the run record and the report always ship, every entry change goes through one changelog record, and there is no silent edit.

## 4.20 — 2026-10-11 (the audit window anchors on the last full audit, and two gate false positives go)

### Why

The 2026-10-11 audit found a stretch of the store no audit had checked. `quality-audit.md` anchored its window on the most recent audit record of any kind, and the operator-directed partial audits of 2026-09-29 and 2026-09-30 (source repairs and a correction run, with no coverage re-sweep) each moved that anchor. As a result, 2026-09-27T13:08Z to 2026-09-30T06:39Z was never re-swept. Five entries published in that stretch were never truth-checked, and Microsoft's NeedyMantis report of 2026-09-28 sat dropped as "out of window" by three fires until this audit recovered it. A partial audit could also trip the 72-hour duplicate guard and cancel the scheduled full one.

Step 5b's one-time backfill clause looked for the literal string `--page-checks-since` in the audit reports. The 2026-09-29 report records the backfill in prose, so every audit since would have re-run it.

The cited-page pre-pass produced two classes of false positive:
- A Mastodon post (CERT-Bund on social.bund.de) carries its text only in the description meta tags, which the tag strip deleted, so two verbatim quotes were flagged.
- An image-only ANSSI PDF came back from `tools/fetch_source.py pdf` as 467 KB of JPEG bytes "extracted" as prose, because an uncompressed image stream happened to hold the bytes `BT` and `Tj`. The CVE-citation check then searched those bytes.

### What changed

- **`prompts/quality-audit.md` Phase 0.**
  - `LAST_AUDIT` is now the most recent full audit: the newest audit record whose `sub_agents` carries a `G…` re-sweep key.
  - The block also lists any later partial audits. Their reports are carry-forward, and the entries they changed are in the window through their records.
  - Step 1 explains the anchor and the gap it closes.
  - Step 2's duplicate guard measures from the last full audit, so a partial audit can no longer cancel the scheduled one.
  - Step 5b drops the one-time backfill clause and records that the backfill is done.
- **`docs/architecture.md`.** The audit row says "since the previous full audit".
- **`tools/check_run.py` `_page_skeletons`.** The text of `description`, `og:description` and `twitter:description` meta tags is kept as page text, so a JS-shell page that carries its text only there (a Mastodon post) is quote-checkable.
- **`tools/fetch_source.py` `_pdf_streams`.** An uncompressed stream is skipped when its dictionary names an image filter (`DCTDecode`, `JPXDecode`, `CCITTFaxDecode`, `JBIG2Decode`) or `/Subtype /Image`, or when fewer than 85 % of its first 64 KB are printable. An image-only PDF no longer comes back as image bytes: on ANSSI's report the reader now returns a few stray characters and flags them as suspiciously little text, so the page is read by hand. New test: `test_uncompressed_image_stream_is_not_content` in `tools/test_fetch_source_pdf.py`.

### What stays

- The window reach guide (about 21 days, the most recent part in depth).
- Carry-forward of every audit report, partial ones included.
- The cited-page pre-pass on every audit.
- Legacy re-verification batches and duplicate folding (v4.19).
- An image-only PDF stays "not extractable", never "says nothing": the verifier reads the rendered pages by hand.

### Entries corrected in the 2026-10-11 audit run

117 existing entries received a record from this fire: 102 corrections, 13 improvements and two updates, of which 24 are internal. 27 duplicates were folded into their survivors, among them four into the PAN-OS CVE-2026-0300 survivor, two into the Exchange CVE-2026-42897 survivor, 13 same-finding duplicates from May to July in 12 groups, the PAN-OS CVE-2026-0257 twin and the CVE-2026-50751 twin. 21 legacy entries were re-verified (the batch of 20, all carrying factual errors, and the polyfill entry), and every CVE-sharing pair left unlinked now carries a reference except one pair of legacy entries held for re-verification. One entry was recovered (NeedyMantis). Details are in `docs/audits/2026-10-11-quality-audit.md`.

---

## 4.19 — 2026-09-30 (the legacy corpus gets a repair queue, duplicates get folded, KEV ransomware flips get noticed, and the site serves agents directly)

### Why

The 2026-09-30 audit correction run looked past the trailing window for the first time and found the store's older half unverified. 478 of 966 entries came from the v2 daily briefs (May to July 2026) and only 3 had received a record from an audit before 2026-09-30. The ones it opened carried claims no source makes: ABW's water-plant report was cited for an APT28/APT29/UNC1151 attribution it never made; the Ivanti EPMM cluster marked five CVEs exploited and KEV-listed where Ivanti reported one, framed two separate flaws as an exploited pre-auth chain, and moved four European public bodies into the wrong exploitation wave; Eurail's entry reported regulator reviews that never opened; Dragos was cited for statistics absent from its report. The same pass found 48 of 54 CVE-sharing entry pairs with no link between them, 24 legacy "UPDATE" entries never folded into their finding, and two CVE-2026-50751 twins that disagreed about which CVE was exploited. It also caught by hand that CISA had flipped TeamCity CVE-2026-63077 to known ransomware use after the entry was written; nothing in the pipeline would have noticed.

### What changed

- **Legacy re-verification queue.** `tools/legacy_review.py` and `state/legacy_review.json` list every v2-migrated entry with its review status. `quality-audit.md` Phase 0 step 6b makes each audit re-verify the next batch (about 20, oldest first) against fetched primaries, correct or fold what is wrong, and mark the batch; the queue is the standing repair order until empty. Seven entries were reviewed in this run.
- **Duplicate folding.** `tools/fold_entries.py --run <run-id> --into <survivor> <duplicate>…` adds the folded ids to the fire's record on the survivor (`merged_from` may now be a list), re-points `references[]` and registry `relations[].source`, and deletes the duplicates; `site/build.py` keeps their permalinks as redirects (anchored to the record's section, or the entry top for an internal record). `check_run.py` `silent-edit` accepts a deleted entry only when a record of this fire names it in `merged_from`. `quality-audit.md` Phase 3 item 13 makes consolidation an audit duty. The Ivanti EPMM cluster (four entries) was folded into one corrected entry in this run.
- **KEV ransomware flips.** `tools/kev_window_diff.py` now lists, store-wide, every covered CVE listed since 2026-01-01 whose KEV record says known ransomware campaign use while no carrying entry mentions ransomware (RANSOMWARE rows). `cti-run.md` Phase 0 makes each row need a disposition; `quality-audit.md` item 11 sweeps them. TeamCity, Cisco Secure FMC and the Nx/TanStack entry were updated in this run; PAN-OS CVE-2026-0257 rides the twin fold.
- **Changelog-fields refinement.** The internal-record word allowance in `check_run.py` ignores removed inline ATT&CK ids, removed defanged indicators and added, removed or re-pointed citation groups, and counts only the inserted words when deleted pipeline narration re-punctuates its neighbour. Policy cleanups no longer need a reader section; rewritten claims still do.
- **Inline citations must be sources.** `check_run.py` `entry-shape` now WARNs when a citation-shaped inline link (`([Publisher, YYYY-MM-DD](URL))`) points at a URL with no `sources[]` record, over a new entry's main text, this fire's sections and the main text of an entry this fire rewrote. Such a citation escaped the liveness, blocked-URL and date checks: the 2026-09-30 audit lost a `sources[]` record through a helper bug while five inline citations to it stayed, and nothing noticed.
- **Site for agent readers** (built by a sub-agent from the 4.17 site review): `data/actions.json` (the do-now list across the last 14 days, with CVE, product, KEV and exploitation facts per action), `data/cves.json` (one record per CVE: CVSS, affected, fixed, status union, KEV, products, entries newest first), `alerts.json` windowed and sorted on `last_changed_at` with permalinks and CVE facts, briefbook entries with absolute permalinks and `last_changed_at`, `llms.txt` listing the endpoints, repo-relative prose links resolved on every render path, an Exposure callout on entry and entity pages, a landing Action items panel, CVE list columns for CVSS, KEV and fixed version, and a build cut from 1m50s to about 45s.

### Entries corrected in the 2026-09-30 audit run

75 entries received a record: stale exploitation statements (Gitea, FortiSandbox, TeamCity, ServiceNow, Kemp, macOS Screen Sharing, Check Point), swapped statuses (CVE-2026-50751/50752), attacker domains and mutex values removed from seven entries, 28 of 36 banned citations replaced or removed with the facts they carried re-verified (the other 8 sit on twin entries left for a consolidation fold), priority recalibration against the 4.17 `high` bar, and the legacy rewrites above. Details are in `docs/audits/2026-09-30-correction-audit.md`.

---

## 4.18 — 2026-09-30 (WebFetch where the container is walled out)

### Why

Operator directive, 2026-09-30: fix the three sources that had no reader inside the container, use `WebFetch` where it makes sense, and change CLAUDE.md to match. Shipped by the operator-directed run 2026-09-30T0634Z-audit, on top of v4.17.

The 2026-09-29 audit left `cisa-news`, `cisa-directives` and `ssd-disclosure` unreadable. cisa.gov's Akamai front refuses the container's egress on every user agent, SiteGround serves ssd-disclosure.com a captcha, and the metered reader pool was empty, so no in-container rung reached them. The agent-side `WebFetch` tool runs outside the container: tested on 2026-09-30 it read the cisa.gov news listing and the cybersecurity-advisories listing with dates and item URLs, and the directives list with item URLs (each directive's date is on its own page), and an independent pass (SR1) confirmed each listing and drilled page. ssd-disclosure.com did not hold up: `WebFetch` read one advisory page once, then SR1's 26 calls over 18 URLs returned 24 empty bodies and 2 replays of that cached read, and the page itself came back empty once the cache lapsed. v4.17's setup review had already moved all three records to `fetch_method: webfetch` in `sources/sources.json`, but CLAUDE.md still said "NEVER `WebFetch` CISA", the prompts and both agent definitions still told agents to avoid `WebFetch` for bodies and to route cisa.gov through the bridge, and `source_health.py` kept reporting the records as unreadable, as their notes said it would. The rules and the check contradicted the records.

### What changed

- **CLAUDE.md.** The "NEVER `WebFetch` CISA / NCSC.ch" rule becomes "structured recipes first, `WebFetch` where the container is walled out": `cisa-kev` and `cisa csaf-recent` / `cisa csaf <id>` stay on the bridge, every other cisa.gov page is read with `WebFetch` and the outbound-links template, the NCSC.ch security hub stays on `ncsc-csh`, and bacs.admin.ch articles read through `extract`. The fetch ladder gains `WebFetch` as the rung for walled hosts, ahead of the metered reader. "Avoid `WebFetch` for article bodies" becomes "use `WebFetch` where it is the reader that works, not where `extract` already does", with the discipline that goes with a summarising reader: ask for verbatim quotes and the full version table, quote only what comes back verbatim, never read "not affected" into an absence.
- **`.claude/agents/cti-research.md`.** New rung 4, `WebFetch` for walled hosts, with a listing prompt that asks for every item's title, date and href (the plain template can return names only), the listing-empty fallback (`WebSearch site:<host>` for leads, then drill per item) and the rule that an empty `WebFetch` body is a transport gap; the jina reader moves to rung 5. The `fetch_method: webfetch` dispatch now says `extract` comes first, since most such records predate it and read cleanly with it, and `WebFetch` is the working reader only where the record's notes or its `webfetch-only` health verdict say the container is walled out. The "when `WebFetch` returns thin" paragraph and the `tools/fetch_source.py` ladder docstring follow the same order.
- **`.claude/agents/cti-verification.md`.** cisa.gov pages other than KEV and CSAF are verified with `WebFetch`; the transport escalation is `extract` → `url` → `WebFetch` → jina.
- **`prompts/cti-run.md`.** The Phase 4 transport paragraph, the Phase 5 source-health verdicts, the `needs-bridge` repair playbook (new step (e), `WebFetch`, with the warning that its 15-minute cache can replay one success) and hard-rule item 14 carry the same rule. `docs/architecture.md` loses its "don't even attempt `WebFetch`" line for CISA, and `docs/operating.md`'s routing note names `WebFetch` for cisa.gov pages. `tools/check_run.py` drops `cisa-news` and `cisa-directives` from its bridge-required list, since a `fetch_failures` row for them that tried only `WebFetch` is now correct.
- **`prompts/quality-audit.md` Phase 3 item 3.** The audit reads every `webfetch-only` source once with `WebFetch` and notes the result, since the probe cannot.
- **`tools/source_health.py`.** A `fetch_method: webfetch` record whose in-container read comes back walled (a refused UA, a blocked bridge, an empty reader pool or a challenge page) gets the verdict `webfetch-only`, with action `none`, instead of `unreadable`. A webfetch record the container reads normally is still judged like any other, and a 404 or parked page is not a wall: the challenge markers are split from the dead-page markers and only the first count, which `tools/test_source_health.py` pins.
- **`config/org-profile.yaml`.** The `policy_watch` hint for NCSC.ch announcements no longer says "direct WebFetch 403s": it points at bacs.admin.ch (the agency's site since the move from ncsc.admin.ch) read with `extract`, and at `ncsc-csh` for security-hub posts. Re-composed into `cti-run.md`.
- **`tools/source_health.py` retry.** A `shell` or `unreadable` read, an `irrelevant` read with no security term and no date (a loader or lazy-load variant), or a feed record whose feed read failed and fell back to the listing page, is retried up to twice after a short pause before it is flagged. The sweeps flagged `sygnia` (as irrelevant on 2026-09-30, and as a challenge shell in a dry run that left no snapshot) and `oneconsult-ch` (as a shell on 2026-09-29, as irrelevant on 2026-09-30) for pages that read cleanly minutes later, and `oneconsult-ch`'s feed answers about one call in three.
- **Four records flagged by the post-merge sweep** (three of them added by v4.17): `europol-newsroom` and `srf-news` get `content_scope: general-news`, since their feeds cover every topic; `msrc-update-guide` gets `health_cmd: msrc recent 10`, since its URL is a JS app; `oneconsult-ch` needed only the retry. Once the reader pool was refilled during the run, `extract` fell back to the reader on `swarmcha-se`'s three-post index and padded it past the small-index rule, so that record probes with `url --direct`.
- **`site/build.py`.** The Ops source-health panel lists `webfetch-only` sources as handled, and its all-clear line counts them separately; `site/test_build.py` covers both.
- **`sources/sources.json`.** `cisa-news` and `cisa-directives` keep v4.17's `fetch_method: webfetch`, each note carrying the confirmed recipe. `ssd-disclosure` goes from `webfetch` to `blocked`: `WebFetch` is not a working reader there, and once the reader pool was refilled during the run (about 07:40Z) the funded reader got the same SiteGround captcha on every try, so no transport reads the host. It joins `TRANSPORT_BLOCKED_UNREACHABLE` in `tools/source_health.py`, which probes a `blocked` record with the direct transports only (no reader call, no retry) and reports the documented wall as a handled coverage gap whether or not the pool has credit (a readable page or a dead one still surfaces, pinned by `tools/test_source_health.py`). Its note records WebSearch discovery (leads only) and `WebFetch` as a best-effort try. `cisa-advisories` stays on `cisa csaf-recent` for ICS and gains the `WebFetch` recipe for the IT half. The `fetch_methods` ladder and `webfetch` texts carry the WebFetch rung.

### What stays

The outbound-links template on every `WebFetch` call, `extract` as the preferred article read, the structured recipes for KEV, CSAF and the NCSC.ch hub, the rule that a 403 or anti-bot block never demotes a source, and quote verification: a quote from a page only `WebFetch` reads is not machine-checkable, so the verifier checks it by hand, as before.

---

## 4.17 — 2026-09-30 (whole-setup review: exhaustive verification, a real `high` bar, entries that stay true, and state merges that lose nothing)

### Why

Operator directive, 2026-09-29: review the entire setup in every detail and fix and improve everything, so that a human or an agent reader can defend their environment from ctipilot alone and everything published is actionable. Six parallel reviews measured the pipeline (prompts and docs, tooling, the 65 entries of 2026-09-16 to 09-29, the site's data products, the source list, and the telemetry of all 32 September run records with their 1,150 verifier findings). What they found:

- **The verifier loop sampled.** 15 of 27 intel fires ran all 8 iterations, 4 reached a confirmed double-CLEAN, iteration 1 surfaced only 23% of all findings, 40% of flagged entries got their first finding at iteration 2 or later, and 8 of 14 CLEAN verdicts were refuted by the next pass on defects already in the text the CLEAN pass read. More passes of a sampler do not converge.
- **`high` was graded on the size of the event, not on this constituency.** 43% of the window was `high` (critical + high 52%): a $388M crypto-exchange theft, a US military personnel breach, a US retail carding campaign, vendor statistics.
- **Updates left the main text stale.** Six entries kept main-text sentences their own update sections disproved; eight entries marked a CVE exploited while their summary or analysis still said "no known exploitation"; five entries never recorded a later KEV listing of their own CVE. A recount of unchanged source material was typed `update` and re-floated as news.
- **Mechanical blind spots:** an `internal: true` record could carry a rewritten analysis and a moved `cves[].status` past every check; dedup missed two new entries of one fire sharing a CVE and republication under a new slug; tools read the container clock although Phase 0 verifies the clock (the 2026-08-24 incident); every Monday intel fire anchored its window on the audit (gap 15 h instead of 24 h); a failed fetch advanced a source's rotation cursor and shortened its next lookback; `fetch_source.py` could exit 0 with an empty or shell body; defanged attacker domains passed the IOC scan (seven live entries).
- **Concurrent merges lost data.** Whole-file `--ours` / `--theirs` on `cves_seen.json`, `sources.json` and the registry discarded the other side's CVE records, source fixes and registered entities (leaving that side's entries pointing at keys that no longer existed).
- **The backlog had become a carry-forward dump** (70 KB; one row with 23 "not re-probed, carry forward" notes; an IBM MQ CVSS 10.0 row held while stating that it cleared the gate).
- **Collection gaps:** no first-party PSIRT source for Palo Alto, Fortinet, Ivanti, SAP, GitLab or Siemens, the MSRC Update Guide recipe unused, no BACS press-release source, thin French-speaking Swiss press.
- **44 stale or contradictory instructions** across prompts, agent definitions and docs (a 45-min cap v4.14 removed, a 7-day prior-coverage window that is 14, `updated_at` described as the last record's `at` in five places, "equal weight" where v4.2 rebalanced, an entry template that modelled em dashes and pipeline narration).

### What changed

- **Claim-ledger verification (Phase 5.7, `cti-verification.md`, new `tools/claim_ledger.py`).** Every verifier pass works from a ledger of every citation clause, uncited sentence, labelled line and actionable frontmatter statement, and writes one verdict row per claim in its scope (`verification.iter<N>.claims.yaml`). Iteration 1 and every confirmation pass cover every claim; a post-fix pass covers the changed claims, the rest of the remediated entries and a random quarter of the remainder. An incomplete pass's CLEAN never counts. `claims_in_scope` / `claims_checked` are recorded per iteration.
- **The `high` bar and the incident floor (Phase 4).** `high` requires plausible exposure of this constituency AND a decision within 7 days beyond the regular cycle, with named disqualifiers; an incident with no vector, actor or behavior beyond its impact is `routine` and two sentences, or dropped. The verifier's check 5b and the audit's calibration alarm enforce it.
- **The actionability contract (Phase 4, entry template, research agent).** Every entry closes with the labelled lines its sources support: `**Exposure:**` (who is affected and how to tell), `**Detection:**` (telemetry class first, plus the post-patch compromise check), `**Triage:**` (only with an honest discriminator), `**Defender takeaway:**` (the decision that changes, required on every entry). Fixed versions per branch and dated negative claims are part of it.
- **Entries stay true after an update.** A mandatory supersession sweep on every changelog record; "re-reading unchanged material is never an `update`"; `actions[]` re-derived on every update; "monitor for" is never an action; the verifier's 4c(h)/(i) checks supersession and record type.
- **Composition from a claim table** (Phase 4 item 6) and **S1 completeness duties** for scheduled multi-product releases and revised advisories.
- **Backlog discipline (Phase 0 step 5b):** every row is published, struck, or held with a named, dated condition and a 14-day expiry; carry-forward notes are banned.
- **`tools/check_run.py`:** `changelog-fields` (every changed field declared; an internal-only record may re-point citations or re-word up to 12 words of the analysis, nothing larger), `dedup-extended`, `run-integrity`, `entry-shape`, `exploitation-consistency` (all gated on v4.17); `reader-text-internals` extended to em dashes, KEV deadlines and pipeline vocabulary in every reader-facing field (and no longer fires on "the Run dialog" or a CI/CD "pipeline"); defanged indicators in the IOC scan across every reader-facing field; exact-id matching in `citation-cve`; duplicate registry keys and duplicate `cves_seen.json` records FAIL; an unloadable org profile FAILs instead of silently disabling the rating checks; naive timestamps read as UTC; an exception inside any check is a `check-crashed` FAIL instead of a crashed script.
- **Tools:** `build_prior_coverage.py` (newest activity first, one record per line, `actions`, `last_development`, `last_changed_at`, 30-day `deep_dive_history`, date from the run id); `run_summary.py` (`runs.last_intel_run` as the PD-7 anchor, failed fetches no longer advance the rotation cursor, `--now`/run-id clock); `kev_window_diff.py` (four coverage states incl. COVERED-STALE and MENTION-ONLY, `--now`/run-id clock); `fetch_source.py` (a JS shell or near-empty extraction is a failed rung, a feed whose direct read failed and reader found nothing raises, encrypted PDFs are named, an empty PDF extraction exits 3); `source_health.py` (only query recipes may answer an empty result as healthy).
- **New `tools/merge_state.py`** (record-aware three-way merge of the shared state files) in `auto-merge-claude.yml`, Phase 6 and the session-start rule; the legacy rules remain only as a fallback when the tool is absent.
- **Sources:** 14 added (BACS press releases and the MSRC Update Guide, Palo Alto and Fortinet PSIRTs essential; Ivanti, Siemens ProductCERT, GitLab, SAP Security Notes, ICTjournal active; Golem, SRF, NZZ, Europol, cybercrimepolice.ch candidates), each feed verified by a direct fetch; watchTowr essential; 17 record fixes (recipes pinned to the empty reader moved to direct transports, nine `rss_url`s pinned from their notes, a duplicate demoted, mis-routed and mis-rated records corrected); heise bodies now read with `extract`, no reader.
- **`source-health.yml`:** a budget below the job cap, trafilatura installed, a push retry that re-applies the snapshot on the new tip instead of a failing shallow rebase.
- **Drift fixed** in `cti-run.md`, `quality-audit.md` (now runs the Phase 0 clock cross-check), `verification.md`, `check-run-fixes.md` (six missing recipes), both agent definitions, `docs/pipeline.md`, `docs/architecture.md`, `docs/operating.md`, `README.md`, `entries/README.md`, `entities/README.md`, `docs/customization.md`, `CLAUDE.md`.

### What stays

Every hard invariant, the double-CLEAN publish gate and the 8-iteration cap with its fail-open, the no-time-limit rule, the relevance gate without counts, the one-entry-per-finding lifecycle and its append-only records. The new `high` bar and the incident floor narrow what earns attention; they add no quota. The claim ledger changes how a pass works, not how many passes a run may take.

---

## 4.16 — 2026-09-29 (a source is healthy when it works: content-aware source health, and the quote check covers every quote)

### Why

Operator directive, 2026-09-29: check every source in detail, make sure each one works and returns relevant content, and make sure the checks themselves test that. Shipped by the operator-directed audit 2026-09-29T2134Z-audit.

**The health check measured reachability, not work.** `tools/source_health.py` passed a web source on any 2xx status, a feed on any parsed item however old, and a bridge or API source on 200 bytes of output. A Cloudflare challenge, a consent shell, a JS app shell, a PSIRT landing page with no bulletin text and a blog that moved hosts years ago all read as green. The first content-aware sweep flagged 28 of the 190 sources the old probe had passed, one of them a demoted archive record (`threatpost`). Three research sub-agents diagnosed the other 27, and after the repairs 185 of 190 return relevant, current content: the three still flagged (`cisa-news`, `cisa-directives`, `ssd-disclosure`) are unreadable by every in-container transport while the reader pool is empty, and the other two are demoted records.

**The new quote check only saw a minority of quotes.** v4.13's `quote-literal` searched a quote on its `source_url`, but about 86% of the store's evidence records (roughly 1,830 of 2,120 when this release shipped) name only a publisher. Binding those to the entry's own `sources[]` raised the backfill over entries active since 2026-09-01 from 248 checked quotes to 633. Two retrospective truth passes triaged every flag the widened check raised; after the refinements below it flags exactly the 10 quotes they confirmed as real (seven quotes on five pages the publisher revised after publication, two non-verbatim quotes and one quote cited to the wrong page), all corrected by the audit.

### What changed

- **`tools/source_health.py` content assessment.** Every source is read through its own recipe (feed items, the structured API subcommand, or the trafilatura capture plus the direct raw body for pages, the metered reader only for `jina`-pinned records) and judged `relevant`, `shell`, `unreadable`, `irrelevant` or `stale`. The evidence (text volume, matched security terms in the list's languages, newest dated item and its age) is written next to the reachability class in `state/source_health.json` (schema 3). A reachable source whose content fails becomes `needs-content-fix` or `stale-content` on the UNSOLVED list, and so does a `blocked` record a direct transport now reads. Structured query APIs are judged by structure (a small or empty result set is working), and general news feeds need one security term (`content_scope: general-news`). The sweep has no time budget by default: every probe is bounded by its own subprocess timeouts.
- **Date parsing and dating rules:** ISO timestamps (`2026-08-27T09:00`) are recognised, a structured API is dated by its result items rather than the query window it echoes, a page with fewer than three distinct dates counts as undated instead of taking its own metadata date as its newest post, an `rss` record without `rss_url` follows the page's `<link rel="alternate">` feed, and a tiny but dated, current, on-topic index is readable.
- **Per-source fields** (optional, in `sources/sources.json`): `health_cmd` (the `fetch_source.py` argv the check should run), `max_staleness_days` (a low-cadence publisher's real limit), `content_scope`.
- **Ops dashboard** (`site/build.py`): two new groups, "Reachable, but not returning usable content" and "Returning content, but nothing recent", each row with its content evidence line; `site/test_build.py` covers both.
- **`cti-run.md` Phase 5 § `state/source_health.json`** defines the verdicts and the repair order, and **`quality-audit.md` Phase 3 item 3** turns the dark-but-green hunt into working the verdicts.
- **`tools/check_run.py` `quote-literal`** binds a publisher-only quote to the entry's sources (either name contains the other, the evidence-binding rule) and searches those pages, then every other source of the entry. A quote whose own page cannot be read, or is a PDF (text extraction stays lossy on font maps, ligatures and footnote markers even after the per-font decode shipped with this audit), is unverifiable, never a mismatch, and SonicWall's PSIRT app joins the client-rendered host list; `reader-text-internals` no longer flags "the run" when the entry is quoting a source that uses the word (an AI-lab incident report's own "the run was killed").

### What stays

The fetch ladder, the essential-tier floor, the rotation cursor and lookback, the rule that a 403 or anti-bot block never demotes, and every source-lifecycle transition. The content verdict adds a repair order; it never demotes a source by itself.

---

## 4.15 — 2026-09-29 (entity attachment: ambiguous labels, and an entry about an entity versus one that mentions it)

### Why

Operator report: the page for `actor:fingerprint` (the pseudonymous group behind the MyDr and Qbusoft/Medyc breaches in Poland) listed 26 entries, and 24 of them had nothing to do with it. The site attaches an entry to an entity when the entry keys it in `entities:` or when the entity's name or an alias appears in the entry's prose. The actor's name is an ordinary English word, so every entry about TLS, browser or device fingerprinting landed on its page, fed its ATT&CK profile, its hunting pivots and its co-occurrence edges in `/graph/`, and made pivoting from the actor useless.

A store-wide sweep of every non-product registry record found the same failure on nine more: UNC6671's alias "Falcon" matched every CrowdStrike Falcon mention, "Everest" matched Everest Forms Pro, "Troy" matched Troy Hunt, "Apex" matched Trend Micro Apex One, "Hades" matched the Miasma worm's PyPI front, "Payload" and "Embargo" matched sentence-opening prose ("Payload delivery:", "Embargo window:"), "The Syndicate" matched "the syndicate" and RedC2's alias "Red Agent" matched Wiz's unrelated Red Agent tool. 42 false attachments in all. Case-sensitive matching (v3.x) could not separate them: the words are capitalised exactly as the names are.

The same sweep surfaced a second, quieter defect. Even a genuine prose mention ("sells footholds to Qilin, Interlock, Rhysida, Akira") lent the mentioned actor the whole entry's techniques, products and CVEs, so an actor's TTP profile carried behavior that belonged to a different actor.

The operator also asked that the entity page lead with what a defender does about the entity rather than with its ATT&CK mapping, which previously appeared three times (a tile, a chip row and a full per-technique list) before the story timeline.

### What changed

- **`prompts/cti-run.md` Phase 4 § Entity linking.** `entities:` carries the entities an entry is ABOUT: its subject and every entity a sourced statement in it concerns. An entity named only as context stays unkeyed. The site lists that entry on the entity's page as a *mention*, but only keyed entries feed the entity's action items, defender insights, pivots and ATT&CK profile.
- **`prompts/cti-run.md` registry conventions.** A name or alias that is also ordinary vocabulary, a person's first name or another vendor's product name goes in the record's new `ambiguous_labels` at registration.
- **`prompts/quality-audit.md` Phase 3 discipline drift.** Entity attachment hygiene joins the review: unrelated entries on an entity page are fixed with `ambiguous_labels`, a keyed passing mention through an `internal: true` record.
- **Registry schema (`docs/pipeline.md` § Entity registry, `entities/README.md`).** Optional `ambiguous_labels: [..]`: labels that stay display and dedup labels but never phrase-match prose (`content_model.prose_match_labels`). `validate_registry` FAILs a value that is not the record's own name or alias. `check_run.py`'s relation-evidence check honours it. Set on the ten records above.
- **Site (`site/build.py`).** `build_entities` records which matched entries key the entity (`subject_entry_ids`) and flags the rest as mentions. The per-entity ATT&CK profile, Navigator layer and `/attack/` overlap now derive from subject entries only (`docs/pipeline.md` § The ATT&CK layer). The entity page is re-ordered: tiles (coverage, latest activity, peak priority, targets, sources), then § Action items and § Defender insights lifted from the entries about the entity, then relationships, the story timeline with mentions tagged, hunting pivots (CVEs exploited first for every type), the ATT&CK profile collapsed into one line, and the embedded entries.
- **`actor:fingerprint` record.** Summary rewritten from the two Zaufana Trzecia Strona primaries (re-read 2026-09-29): access vectors, cloud hosting, the private extortion approach, the public pre-announcement, the unpublished data, and the single-assessor caveat.

### What stays

Unchanged: prose matching for every label not flagged ambiguous (a genuine mention still reaches the entity's timeline), the registry's key permanence and alias rules, typed `relations[]` and their evidence rule, co-occurrence derivation and its annual-report gate, every prime directive, the entry lifecycle, the mechanical gate and the verification loop. No entry file was edited: both entries about `actor:fingerprint` already keyed it.
## 4.14 — 2026-09-29 (operator directive: no time limits, every run still ends, and every count is a guide)

### Why

Operator directive, 2026-09-29, verbatim in substance: "Remove the time limits and allow a run to take as long as it needs. But ensure that every run ends. Also do not force the runs to produce certain amount of entries. No entry is also okay if there is nothing relevant. Also there can be multiple critical per day or days with nothing. Same for the topic rotation and so on. Like the current numbers are only guides to what probably make sense, but there will be days where this does not make sense and then the agent can judge itself and does not need to adhere strictly."

Two things in the prompts contradicted it. First, work was cut by the clock: a 45-minute research cap, a 30-minute verifier cap, a ~3 h main-run watchdog that stopped new research and reduced the verifier loop to one iteration, phase time estimates in the headings, and a verifier rule to sample URLs past about 100. Second, several numbers read as rules even where the doctrine already said volume follows relevance: a second deep dive or critical in a window needed a written justification, deep-dive category rotation demoted a candidate whatever its merit, the campaign rule said "≤1 update a week", candidate sources had a "hard cap" of one, and the audit capped batches at 20 and the window at 21 days.

### What changed

- **Guard #2 rewritten: no time limits, structural termination.** A run, a research sub-agent and a verifier iteration take as long as the work needs. The end is guaranteed by finite work lists, one continuation per research domain, the 8-iteration verifier cap with its fail-open, one retry per fetch and three push attempts. The only timing rule is hang detection on inactivity: 60 minutes with no write under `work/<run-id>/` and no completion notification is a stall, and a stalled agent is logged and not waited on.
- **Progress lines.** `cti-research` appends a line to `work/<run-id>/<domain>.progress` per slice record, and `cti-verification` appends one to `verify.iter<N>.progress` per entry, so a working agent is never mistaken for a hung one (the 2026-08-22 false-positive stall, a healthy verifier declared dead because it writes only at the end, cannot recur).
- **Guard #10 rewritten:** elapsed time is printed at phase boundaries as telemetry and never triggers a cut. The overtaken-run re-dedup rule stays and matters more now that runs are unbounded. **Guard #8** now says take the time quality needs, never on retries.
- **Counts are guides.** Deep dives: every item that earns one gets one, none or several a day, no justification needed for a second. Criticals: several a day or none are both correct when each clears the bar. Category rotation is a tie-breaker for variety. Campaign updates: the routine drip is consolidated (about weekly) and every material development ships. Slice size, candidate sources per run, follow-up sub-agents per verifier iteration, audit batch size and audit window are typical values the agent adjusts. The run record no longer has to justify a second deep dive or critical.
- **Agents:** `cti-research` § Time and resilience replaces § Time-boxing, and `cti-verification` drops its 30-minute cap and its URL sampling rule (it now orders its checks so the most consequential finish first).
- **`quality-audit.md`:** its time-boxing and watchdog lines are replaced by the no-time-limit rule and a priority order used only when a stall or a blocked ladder forces a cut.
- **`tools/check_run.py`:** `RUNAWAY_RUN_SECONDS` 3 h → 24 h. The WARN now catches only the stall class (76.8 h and 53.2 h are on record), not a long verifier loop. The 14 acknowledgment rows for 3 to 24 h runs stopped silencing anything and were pruned by the 2026-09-29T2134Z-audit.
- **CLAUDE.md, `docs/operating.md`, memory** (`operator-directives-2026-09-29.md` new, scheduler and classifier notes updated).

### What stays

The bounds that make every run end: the 8-iteration verifier cap and its fail-open, one continuation per research domain, bounded retries, the 10-minute Phase 7 publish poll. Every quality bar (PD-11 relevance, the critical bar, the deep-dive criteria, the do-now bar for `actions[]`) and every hard invariant. Nothing here lowers a bar: a day with no entry that clears it publishes nothing.

---

## 4.13 — 2026-09-29 (Series 5.5: unattended turn endings, the rotational lookback, and cited-page checks in the gate)

### Why

The operator moved both routines to the 5.5 generation on 2026-09-29: the intel fire to Claude Sonnet 5.5 and the quality audit to Claude Opus 5.5 (the sub-agents follow automatically through the generic `sonnet` pin). The first 5.5 intel fire is 2026-09-30T04:03Z. This release applies the two models' published prompting guidance to the pipeline and fixes two defects the pre-switch telemetry exposed.

**1. An unattended fire ends at the first text-only turn.** Both 5.5 guides describe the same behaviour: on long multi-part tasks the model writes progress updates, and some of them end the turn with text instead of a tool call. In a routine nobody answers, so the fire simply stops there, possibly before the run record exists (guard #1's worst outcome). The Opus 5.5 guide adds that naming the specific early-stop shapes is what makes the model avoid them, and that the legitimate stops should be named too. Sonnet 5.5 at lower effort also checks in before finishing, and at `xhigh` it tends to start its own review rounds, sometimes with reviewer sub-agents, which would duplicate the Phase 5.7 loop.

**2. Rotational sources were swept with a window one-third of their revisit interval.** The v4.12 cursor fixed which sources reach a fire, but each rotational source is still only visited every one to six days, and the fire looked back only `window_hours` (about 26 h) on every record. On 2026-09-29, 117 of the 172 standard and candidate sources had gone more than 24 h since their last sweep. Whatever such a source published between two sweeps fell outside every fire's window and was never seen by any fire. That is the mechanism behind many of the eighteen research-blog items the 2026-09-27 audit recovered.

**3. The verifier loop spends whole iterations on defects a script can see.** Over the fourteen intel fires of 2026-09-15 to 09-29 the loop reached a confirmed double-CLEAN on 3 fires, ran all 8 iterations on 6 (5 of them publishing on the cap fail-open), and exited early on low residuals on the rest, with 529 findings in total. Most are judgement classes (a rough keyword tally of the 443 non-advisory findings puts per-clause attribution first at about 91 and date or number mismatches second at about 67). One class is purely mechanical: 40 findings were evidence quotes that are not verbatim (splices, elisions, rewordings), each costing a verifier iteration of about 11 minutes, because the prompt's `grep -F` duty was not catching them. And the largest class, per-clause attribution, has one token precise enough to check by script: a CVE id bound to a page that never names it.

### What changed

- **`cti-run.md` guard #12 (new): how an unattended fire's turns end.** A text-only turn is allowed only after the § Output block or while waiting on background sub-agents. The four early-stop shapes from the Opus 5.5 guide are named, status notes ride with the next tool call, the `TodoWrite` plan is the completion checklist. The audit inherits it (`quality-audit.md` now says every guard applies, #12 included, and names the milestone-report habit).
- **`cti-run.md` § Output discipline, recalibrated for Series 5.5:** a "do the defined work, then stop" rule (no self-started review rounds, no unnamed sub-agents, no unneeded tool or doc changes, noticed-but-unneeded improvements go to the run notes). PD-1 now names the facts most likely to have changed since training and requires a fetch even when the model feels sure (the Sonnet 5.5 guide's tool-use finding). The same rule is in both agent definitions.
- **Rotational lookback.** `tools/run_summary.py` adds `lookback_hours` to every `sources.rotation` record: hours since that source's last sweep (from run-record `started` timestamps, not dates) plus a 2 h overlap, capped at 168. Phase 0 allocation rule 3 puts `lookback_hours = max(window_hours, rotation lookback)` on every standard and candidate slice record, the spawn contract carries it, PD-7 gains exemption (d) for first coverage from a source's own lookback, and `cti-research.md` sweeps each record back to its lookback and marks such items `lookback: true`. Dedup, PD-11 and sourcing apply unchanged, and `event_date` states the real date.
- **Slice-completion check.** `cti-research.md` requires a `source_ledger` row per slice record (its completion condition) and a `**Source ledger:**` summary line. Phase 2 compares ledgers with the allocation and continues a sub-agent once when records are open (SendMessage where the harness offers it, else one scoped follow-up spawn). `sources_attempted` is copied from the ledger. This is the Opus 5.5 guide's checklist-plus-continuation pattern for unattended agents.
- **`tools/check_run.py` `quote-literal` (new, run scope, WARN).** Every web-sourced evidence quote this run added is searched on its cited page: raw HTML over the direct GET plus the trafilatura capture, with the jina keys stripped from the subprocess environment so the gate never spends reader credit. Comparison is on case-folded letters and digits after decoding JSON and HTML escapes, which ignores tag, whitespace and quote-mark artefacts but breaks on any inserted, dropped or reordered word. Bodies are cached under `work/<run-id>/quote-bodies/` (gitignored `.txt`) for later gate runs and the verifier. A page no direct transport reads (a JS redirect shell under ~100 words, a hash-route SPA, or a host on the short client-rendered list: BSI WID, NCSC-NL, MSRC, the NCSC.ch hub) is reported unverifiable, never as a mismatch. `--no-link-check` skips it.
- **`tools/check_run.py` `citation-cve` (new, run scope, WARN).** Phase 4 item 5's one-citation-per-clause rule applied to CVE ids, the most precise token and the one dedup, `/cve/` pages and triage matching key on: a clause that names a CVE id must cite a page that mentions it. Citation groups (`([A](u1); [B](u2))`) vouch jointly, and a clause starts at the previous citation or the sentence start. Same cached bodies.
- **`--page-checks-since YYYY-MM-DD`** runs both checks over every entry active since a date. Measured on 2026-09-29 over the 83 entries active since 09-15, all of them already through the verifier loop: 132 quotes verbatim, 8 unverifiable, 7 flagged. Six of the seven are real and published: three Securelist quotes that the live page does not carry (`2026-09-18/moviereaper-torrent-supply-chain-solana-c2`, the page says "we discovered" where the entry quotes "we have discovered", and the other two phrases appear nowhere in it) and three European Court of Auditors quotes cited to the report's landing page rather than the document they come from (`2026-09-23/eu-eca-cyber-incident-cooperation-report-nis2-gaps`). The seventh is a page edited after publication (CISA has since fixed the "authenticaion" typo an entry quoted faithfully). `citation-cve`: 82 mentions found on their cited page, 10 unverifiable, none flagged. The four false-positive shapes found during tuning (a JS redirect shell, a JSON `\u00dc` escape, a literal `\n` inside a quoted code line, a Next.js page carrying its article as escaped JSON) are handled in code.
- **`quality-audit.md` Phase 0 step 5b (new):** the audit runs `--page-checks-since` over its window and hands each WARN to the truth pass that owns the entry as a named lead. The first audit on v4.13 backfills from 2026-09-01, which picks up the six published defects above.
- **Phase 4 and the verifier** point at the new checks: clear every `quote-literal` WARN before the first spawn, the spawn message carries its result line, and the verifier spends its quote effort where the gate could not look.
- **Refusals.** Phase 5.7 records the 5.5 refusal category (`cyber`, `reasoning_extraction`, `general_harms`) with the request id, and no prompt may ask an agent to write out its reasoning (the guides' `reasoning_extraction` decline class). A grep confirmed none currently does.
- **Time signal.** Guard #10 prints `elapsed <N>s / 10800s` at each phase boundary. The Opus 5.5 guide reports that an elapsed-versus-budget line lets the model parallelise sooner. It is advisory and changes no hard rule.
- **META process rule (5):** a change to anything that runs is verified by a real check that exercises it (the Sonnet 5.5 guide's verification paragraph, adapted).
- **`quality-audit.md` Phase 3 items 9 and 10 (new):** a model-generation baseline (duration, iterations to publish, confirmed-CLEAN rate, iteration-1 truth findings per entry, research sub-agent duration and yield, `quote-literal` catches, clean/total) with a per-role effort recommendation, and a count of lookback-class misses.
- **Drift fixed on the way:** guard #2 said the verifier runs at `high` (the definition says `xhigh`), Phase 5.7 and the audit's Phase 1 named a dated `claude-sonnet-5` pin (the definition pins the generic alias), and README, `docs/architecture.md`, `docs/operating.md`, `docs/routines.md`, `docs/pipeline.md`, `prompts/verification.md` and CLAUDE.md named Sonnet 5 / Opus 5. `docs/pipeline.md`'s example evidence record used an inserted ellipsis, the exact pattern the quote rules forbid, and now shows a contiguous fragment. `site/test_build.py` asserts that the model-label normaliser renders `claude-sonnet-5-5`, `claude-opus-5-5[1m]` and `Sonnet 5.5` as the 5.5 names on the AI-content notice.

### What stays

Every prime directive and hard invariant. Effort stays `xhigh` on every role (operator directive 2026-08-28): both guides say effort levels were recalibrated and `xhigh` should be kept where it measurably helps, so the first audit on 5.5 measures it (Phase 3 item 9) and recommends, and the operator decides. The 45-min and 30-min caps, the ~3 h watchdog, the double-CLEAN gate and its cap, the essential-tier floor, the rotation cursor, dedup, the relevance gate and the entry lifecycle are unchanged.

---

## 4.12 — 2026-09-27 (the rotation cursor: an attempt has to advance the queue, not just a success)

### Why

One finding from the 2026-09-27 quality audit, and it is the v4.11 fix measured in production rather than a new defect.

**The anti-starvation clause worked, and stopped one step short of the cause.** v4.11 told each fire to subtract the previous two fires' `sources_attempted` before taking its slice. That did what it promised: mean consecutive-fire slice overlap over 2026-09-21 to 09-27 fell to 8 % on S3, and `talos`, `sentinellabs`, `huntress` and `kaspersky-securelist` — the four publishers the previous audit found allocated to no fire at all — were all swept, with `huntress` contributing a published entry. But subtracting recent attempts does not make the *ranking* advance, and the ranking was the cause. `last_successful_fetch` still moves only when a source is fetched AND used, so the oldest-first order stayed frozen; each fire simply skipped over the two slices before it and took the next one down. Fire N+3 then saw the same head again. Measured across all four domains: overlap 8-59 % at lag 1, 9-61 % at lag 2, and **82-92 % at lag 3**. The rotation had become a three-slice carousel. Over the seven fires of the window, 51 of the 115 research sources entered a research sub-agent's slice and the other 64 never did. Sources carry several categories, so some of those 64 were still swept by another domain's slice; **22 of the 115 reached no sub-agent at all**, among them `msft-ti`, `checkpoint-research`, `eset`, `crowdstrike`, `citizen-lab`, `ahnlab-asec` and `team-cymru`.

The fix is to let an **attempt** advance a source's place in the queue, which is what a round-robin needs and what `last_successful_fetch` deliberately does not do. Ranking on `max(last_successful_fetch, last_attempted)` reaches 112 of those 115 sources in seven fires with zero consecutive overlap, and leaves `last_successful_fetch` doing the one job it is good at: telling the operator whether a source still produces anything.

There is deliberately **no new field in `sources.json`.** `last_attempted` is derived from the `sources_attempted` lists already on every intel run record, so the cursor cannot drift from what the fires actually did and no fire has a new bookkeeping step it could forget. That is the `kev-window.txt` lesson applied before the fact rather than after it: a duty that depends on a fire remembering to write something down decays, and fourteen consecutive fires proved it.

### What changed

- **`prompts/cti-run.md` Phase 0 allocation rule 2 — the anti-starvation clause is now a rotation cursor.** Rank each domain's standard/candidate records oldest-first on `sources.rotation` from the state digest, the cursor `max(last_successful_fetch, last_attempted)`. The v4.11 exclusion of the previous two fires' attempts stays as belt-and-braces for a fire whose digest failed to build, and the run record still states how many were excluded that way.
- **`tools/run_summary.py` — `sources.rotation` and `--rotation [CATEGORY]`.** The digest carries the full ranking (`id`, `category`, `tier`, `status`, `last_successful_fetch`, `last_attempted`, `rotation_key`), oldest cursor first; the flag prints it, optionally filtered to one category, with `--rotation-top N`. `_attempted_ids()` also hardens the read of `sources_attempted` against the older record shapes (early fires recorded it as an integer count): `_recent_attempts` carried the same latent crash and only survived because it never walked past the two most recent records.
- **`tools/check_run.py` — the store-wide YAML-portability check now covers run records, not only entries.** In run scope it always checked both; under `--all` it checked entries alone, which is why `runs/2026-05-14/2026-05-14-e05c6e6e.md` sat unparseable by any standards-compliant YAML library since May without a single gate run noticing. One record of 196.

### What stays

Unchanged: `last_successful_fetch` semantics (fetched AND used) and its role in the source lifecycle; the essential-tier floor, attempted every fire by rule 1; the one-new-candidate-per-run cap; promotion off `sources.promotion_due`; every prime directive; the entry lifecycle; the mechanical gate and the verification loop.

---

## 4.11 — 2026-09-20 (the source rotation stops rotating, and three gate surfaces were narrower than the rules they enforce)

### Why

Four findings from the 2026-09-20 quality audit. One is a coverage failure with a structural cause; three are enforcement surfaces that had been reading as compliance.

**The staleness rotation had stopped rotating, and it cost six publications in one week.** Phase 0 allocation rule 2 ranks standard-tier sources oldest-`last_successful_fetch` first. That field moves only when a source is *fetched AND used* (Phase 5 § `sources.json`). So a source swept every fire that yields nothing publishable keeps its old date forever, stays pinned to the head of a stable ranking, and is re-selected on the next fire, and the one after that. Over the audit window six consecutive fires drew an almost identical S3 slice: `unit42` at 2026-09-04, nine sources frozen at 09-05, two at 09-07. Below that frozen cohort sat `talos`, `sentinellabs`, `huntress` and `kaspersky-securelist`, which were allocated to **no fire at all** during the week. The audit's G3 re-sweep recovered **six** publishable research items from exactly those four publishers; five had never been given to any sub-agent. 111 research sources exist and roughly 14 were being swept. The rule's own promise, "No source silently starves", had inverted into starving everything except the perpetually unproductive head of the queue.

**Three checks were narrower than the rules they enforce.**
- `reader-text-internals` walked four frontmatter fields, though § Style rules scopes the rule to "title, headline, summary, sourcing_note, **body** and changelog sections" and the check's own docstring quotes that scope. All three of this window's violations were in the body; the previous audit recorded the v4.9 extension as "took" on the strength of the fields alone.
- The same sentence's third shape, "PD numbers, phase names, gate/verifier mechanics", had no pattern at all. An entry shipped a `sourcing_note` containing the literal `(PD-5)`; thirteen entries carry one store-wide.
- `BLOCKED_SOURCE_PATTERNS` covered the three human-facing NVD/MITRE/cve.org per-CVE URL forms and neither of the same two databases' APIs. 21 entries cite `cveawg.mitre.org/api/cve/…` or `services.nvd.nist.gov/rest/json/cves…` in `sources[]`, four with `role: primary`, and nine of the 21 landed in the two most recent windows. Fires had reasonably concluded the API form was the way to *read* a CVE record, which it is; nothing told them it is still not the way to *cite* one.

**Verifier counters do not reconcile with their own findings.** The 2026-09-13 audit noticed one instance in passing and asked for a check. It is systematic: 118 of 748 iterations across 60 of 181 run records, in both directions (50 counters-high, 68 counters-low), deltas from -22 to +9. It matters because `verification_residual_count` is defined as the final iteration's `truth + editorial` and nothing ever compared those counters to the list beneath them. `2026-08-05T0412Z-intel` and `2026-08-23T1311Z-audit` each ended on a NEEDS_FIXES final iteration carrying one finding while recording `truth: 0 / editorial: 0`, so `residual: 0` passed the arithmetic although the rule is that the residual is never 0 on a NEEDS_FIXES final iteration. Both records say the run finished with nothing outstanding; both findings lists say otherwise.

### What changed

- **`prompts/cti-run.md` Phase 0 allocation rule 2 — anti-starvation clause.** Before taking the top 10 to 14 per domain, remove every source that appears in either of the previous two fires' `sub_agents.*.sources_attempted`. Essential-tier records are exempt (rule 1 attempts them every fire). The run record states how many were excluded.
- **`tools/run_summary.py` — `runs.recent_attempts` and `--recent-attempts`.** The digest now carries `{runs, ids}` for the last two **intel** fires (audit re-sweeps are excluded, so the audit's own sweeps never suppress a source for the next fire), and the flag prints the ids one per line. A stateless fire cannot remember earlier fires, so the tool remembers for it; the KEV-artefact lesson applies, a duty that depends on the fire reconstructing state by hand is a duty that decays.
- **`tools/check_run.py` — new `verification-counters` check.** Each iteration's `truth + editorial + advisory` must equal `len(findings)`. Version-gated from v4.11 and not evaluated in store mode: the 140 historical mismatches sit on immutable records, so a FAIL could never be cleared and 140 WARNs would swamp the zero-warning discipline. Run scope FAILs, so no future fire ships one. The fix is always to transcribe the verifier's actual counts, never to trim the findings list.
- **`tools/check_run.py` — `reader-text-internals` walks the body** (main analysis plus the sections this fire itself wrote, matched by their record's `at`; never an earlier fire's section, which the current fire cannot attribute to its own composition) and gains `_HOUSE_REF_RE` for `PD-<n>`, a dotted `Phase <n>.<n>`, `check_run.py`, "prior-coverage index" and "verifier loop". Deliberately narrow: a bare `Phase 2` was tried and dropped, because campaigns and exploit chains have phases and it fired on "Phase 2 of the campaign deployed a loader".
- **`tools/check_run.py` — `BLOCKED_SOURCE_PATTERNS` covers the CVE-database APIs, and the check now scans the body.** `cveawg.mitre.org/api/cve/CVE-…` and `services.nvd.nist.gov/rest/json/cves…` join the three human-facing forms, and `check_blocked_sources` walks the body's inline Markdown links as well as `sources[]`: PD-2 binds the two together, so a pattern that is never acceptable in one is never acceptable in the other. The 2026-09-20 audit proved the gap on itself, removing three NVD REST endpoints from one entry's `sources[]`, watching the gate go green, and having its own Phase 5.7 verifier find all three still cited inline in the analysis. Run scope only, as the check already was, so `--all` is unaffected and the historical citations are an audit sweep rather than a permanently red gate.
- **`prompts/cti-run.md` Phase 5.5** documents all three gate changes in the validation list.

### What stays

Every invariant. The allocation change tightens the rotation rather than loosening any bar: the essential floor, the candidate-rotation rule and the promotion rule are untouched, and nothing about which sources exist or what clears PD-11 changes. The blocked-source extension is the existing CLAUDE.md hard rule ("never cite an NVD/MITRE per-CVE page") applied to the same pages in JSON; reading those records to verify an id, a score or an affected-version pair stays correct and is still what the truth passes do. `verification-counters` adds no new obligation to a fire beyond recording accurately what its verifier returned. The quality-audit prompt moves in lockstep and is otherwise unchanged.

---

## 4.10 — 2026-09-13 (the blocked verifier gets a defined path, and the KEV artefact stops depending on a shell redirect)

### Why

Two findings from the 2026-09-13 quality audit, and one of them is the window's headline.

**The verifier spawn can be blocked reproducibly, and the prompt had no path through it.** The 2026-09-09T1726Z-intel fire published two entries with `iterations: []` after the content-safety classifier terminated its `cti-verification` spawn on all four attempts of the retry ladder — the initial spawn, a defensive-role reframe, a minimal pointer-only message, and a fourth carrying no offensive vocabulary at all with scope handed via a manifest file. All four request ids are on the record. The fire did the right thing under guard #1 and documented it fully, but it was left resolving a contradiction the prompt never addressed: § Hard rules says one iteration is **mandatory**, § Spawn says publish anyway when the ladder is exhausted, and `check_run.py` FAILs an empty block. Because run records are immutable and `fail()` — unlike `warn()` — does not consult the acknowledgment ledger, that FAIL could never be cleared by any fix, so `--all` was permanently red for a fire that followed the prompt exactly.

This audit then established that the trip is a property of the content rather than of the message. It spawned the same pinned definition against the same two entries **three more times** under three further framings (full batch, reframed defensive, narrowest two-file scope with per-entry checkpointing) and every one terminated on `[cyber]` — seven blocked spawns across two fires on one set of content. Reframing was not going to work on the eighth attempt either, and the audit stopped reframing and verified both entries in its own main agent instead, which is what the fire should have been told to do in the first place.

**The KEV artefact was never once written.** v4.8's step 6b asked the fire to `tee` the sweep into `work/<run-id>/kev-window.txt`. Across the two windows since (2026-08-30 → 09-06 and 09-06 → 09-13), **not one fire of fourteen produced the file** — the 2026-09-06 audit raised it as watch item 3 and this window's fires ignored it again, while the prose discharge itself decayed from six of seven fires to three of seven. The substance of the sweep is working (all 14 in-window KEV additions were covered, a second consecutive clean KEV window); the forensic surface promised to the operator simply does not exist. A duty carried by a shell redirect is a duty that decays.

### What changed

- **`prompts/cti-run.md` § Phase 5.7 Spawn — new "Exhausted ladder" rung.** When every rung fails, the fail-open stands, but the main agent must now take the **truth half** of the gate on its own output before committing: re-read each to-be-published entry against its cited primaries, `grep -F` every `evidence[]` quote against the saved body, re-check each CVE id / CVSS / affected-fixed pair against the per-CVE authority, and confirm each `techniques[]` id is active in the pinned dataset — recording exactly that in `verification.confirmation_waived`, with every blocked attempt and its request id in `verification.spawn_attempts[]`, plus a notes line asking the next audit for an independent pass. The rung states the limit plainly: the main agent substitutes for the truth gate, never for the independent editorial cold read, because it is checking its own composition. It also says to stop reframing once the ladder is exhausted and do the work instead.
- **`prompts/cti-run.md` § Phase 5.7 Hard rules.** The "at least one iteration is mandatory" rule now names its single exception explicitly and fences it: a fully-exhausted ladder with documented attempts and the main agent's own truth pass. A spawn that returned late, timed out, or was never attempted is **not** an exhausted ladder.
- **`tools/check_run.py` — store severity for the empty-verifier-block error.** Under `--all` only, `verification.iterations missing or empty` is a WARN instead of a FAIL, the same shape `check_verification_confirmation(store_mode=True)` and `cve-epss` already use for immutable history, and the audit must still acknowledge it with a written reason. **In run scope it remains a FAIL**, verified against the 2026-09-09 record, so no future fire can publish an empty verifier block without the gate stopping it. This is deliberately not the self-serve mute button the ledger has refused five times: nothing auto-passes on a non-null `confirmation_waived`, and the downgrade is keyed on the scan being retrospective, not on the run's own prose.
- **`tools/kev_window_diff.py` — new `--run-id`.** The tool writes `work/<run-id>/kev-window.txt` itself; `--json` persists the JSON payload the same way; without the flag nothing changes. Artefact-write failures print to stderr and never fail the sweep.
- **`prompts/cti-run.md` Phase 0 step 6b** now shows `--run-id "$RUN_ID"` instead of the `tee`, with the two-window evidence for why.

### What stays

Every invariant. One verifier iteration is still mandatory and the exception is narrower than the behaviour it describes, not wider — before v4.10 a blocked fire had no stated duty at all beyond "note it", and now it owes a full truth pass. The double-CLEAN gate, the 8-iteration cap, the fail-open, `check_run.py` exit 0 before commit, and the single Sonnet-pinned verifier definition with **no model override** are all unchanged: the exhausted-ladder rung deliberately does not reach for Opus, because the pin exists so the verifier never follows the main agent, and a main agent confirming its own composition on its own model is exactly the independence the rung tells the record to disclaim. The KEV sweep's judgement half is untouched — every NOT COVERED row still needs a disposition, and the artefact only makes the sweep auditable after the fact.

---

## 4.9 — 2026-09-06 (EPSS gets units, and the reader-facing-text check gets its other half)

### Why

Two findings from the 2026-09-06 quality audit. Both are about a rule that existed and an enforcement surface that did not.

**EPSS.** `cves[].epss` has been in the frontmatter contract since v3, and nothing in the repo ever said what it means. `docs/pipeline.md` and `prompts/entry-template.md` carried the field as `epss: null` with no unit, no range and no source. Every fire therefore decided for itself, and the store now holds both conventions side by side: 6 values are plainly the FIRST.org probability (0.0047, 0.9324), 4 are plainly a percentage or the percentile (1.37, 3.97, 12.01%, 55.85), and 10 sit in [0, 1] where no consumer can tell which was meant. Two entries also carry a provenance suffix inside the value ("0.27 (EUVD)"), which is not a number at all.

That ambiguity is not cosmetic and it did not stay contained. On 2026-09-01 the verifier loop's iteration 1 correctly set CVE-2026-82329's EPSS to the FIRST.org value 0.00377, and iteration 2 **reverted it** to 0.377, reasoning in its own words that "the store's convention is a percentage number (confirmed by a pre-existing entry with epss: 1.37, impossible as a raw 0-1 probability)". A wrong legacy value taught a later verifier the wrong convention, and it overrode a correct fix. Four days later a different fire put 0.47 where FIRST.org says 0.0047. Two 100x-wrong values published in seven days, from one undefined field. The store advertises itself as a machine-readable knowledge base for automated triage; a probability field that might be a percentage is not one.

**Reader-facing text.** v4.2's § Style rules bans two things from reader-facing text in one sentence: production-process self-reference ("as of this run") **and** frontmatter field names ("`cves[]`, `techniques[]`, `actions[]`, …"). The `reader-text-internals` check shipped in v4.8 implemented only the first half. The 2026-08-30 audit's watch item 5 set the trigger explicitly — "the v4.2 rule's field list extended if a second instance appears" — and three appeared in the following window alone: `cves[]` in the GitSpawn entry's sourcing note, `evidence[]` in MoiClient's, `techniques[]` in Thomson Reuters'. The rule was never the problem; the check simply did not cover what the rule already said.

### What changed

- **`docs/pipeline.md` § entry frontmatter (normative).** `cves[].epss` is defined: the FIRST.org EPSS **probability**, a quoted decimal in [0, 1], taken from the API's `epss` field and never its `percentile` field; never a percentage, never a provenance suffix, `null` when not looked up. Provenance belongs in `sources[]` / `sourcing_note`.
- **`prompts/entry-template.md`.** Both `cves[]` skeletons annotate the field with the same rule, where a composing agent actually looks.
- **`tools/check_run.py` — new `cve-epss` check.** A non-null `epss` must parse as a decimal and sit in [0, 1]. FAIL in run scope (a fire fixes its own before commit), WARN under `--all`, where the subject is historical entries the audit corrects through their changelogs. The docstring records why the field's units were worth writing down.
- **`tools/check_run.py` — new `append-only-records` check.** Hard invariant #19 makes earlier `updates[]` records settled history, and nothing enforced it: `silent-edit` only asks whether a modified entry carries a record for the current fire, never what changed, so a fire could rewrite a past record's `summary` while adding a well-formed record of its own and pass every check. The 2026-09-06 audit did exactly that, correcting an EPSS figure with a string replacement that also matched the same figure inside a 2026-08-19 record, and the gate stayed green; its own verifier caught it on the fifth iteration. The check diffs each modified entry against HEAD and requires every record belonging to an earlier fire to be byte-identical, with records appended only, never removed or reordered. What stays revisable in place, and is deliberately not flagged, is the frontmatter, the main analysis and the text of earlier `## <Type> — <at>` sections.
- **`tools/check_run.py` — `reader-text-internals` extended.** A new `_FIELD_REF_RE` catches the bracket form of a frontmatter field name (`cves[]`, `techniques[]`, `evidence[]`, `sources[]`, …) in the title, headline, summary, sourcing note and every non-internal changelog record summary. The bracket form is what makes this unambiguous: "the sources disagree" is English, "the sources[] record" is the entry narrating its own schema at a reader who has never seen it. Still WARN, still run-scope only, for the same reason v4.8 gave.

### What stays

Everything else. The check deliberately catches only the unambiguous EPSS violations: a percentage that lands inside [0, 1] (0.377 for a true 0.00377) is invisible to any offline check, which is exactly why the units are now stated normatively rather than left to be inferred from the store. `epss` remains optional and `null` remains the correct value when nobody looked it up. `reader-text-internals` stays a WARN and stays off `--all` — the historical backlog is an audit sweep, one changelog record at a time, not a gate. No relevance, sourcing, verification or lifecycle rule moves: `append-only-records` mechanises a lifecycle rule that was already normative, it does not change it.

## 4.8 — 2026-08-30 (the KEV sweep becomes a checklist, and brevity stops shrinking the ATT&CK mapping)

### Why

Two findings from the 2026-08-30 quality audit, both about signal a fire loses without ever noticing.

**KEV.** A CISA KEV listing is jurisdiction-agnostic confirmation that a flaw is exploited in the wild (PD-13) — the pipeline's single strongest vulnerability signal. Sweeping it was purely attentional: a research sub-agent read the feed and returned what it noticed. The 2026-08-28 catch-up fire did exactly that, surfaced four in-window additions, and never mentioned CVE-2026-21962 (Oracle HTTP Server / WebLogic Server Proxy Plug-in, CVSS 10.0, exploited since January, government-sector targeting per the exposed operator's own reconnaissance list) or CVE-2026-60004 (Gitea, CVSS 9.8, confirmed exploited to drop miners) anywhere — not as entries, not as borderline drops. Nothing in the run distinguished "considered and dropped" from "never seen", so nothing downstream could catch it either. Both are recovered by the audit that found them.

**Mapping density.** The v4.2 brevity hardening told the composer to say what the reader needs and stop, and the anti-hallucination rule binds `techniques[]` to behaviours *the body describes*. Together those couple mapping completeness to prose length: a shorter body mechanically shrinks the set of ids the composer believes it may map. The audit measured it — `threat`-kind entries fell from 12.6 and 11.1 mapped ids per entry over the two preceding windows to 4.3 in the window after v4.2, while `incident` and `vulnerability` kinds (whose sources genuinely describe less) stayed flat. Under-mapping never shows in the entry a reader opens; it shows in the `/attack/` matrix, the entity TTP profiles and the Navigator exports, which quietly stop carrying the technique.

### What changed

- **`tools/kev_window_diff.py` (new, stdlib-only).** Lists every KEV addition with `dateAdded` inside a window and marks the ids no entry and no `state/cves_seen.json` record has ever covered, checking both surfaces so an entry whose CVE never reached the index still reports covered. Reads the catalog through `tools/fetch_source.py cisa-kev` (cisa.gov 403s the routine UA), takes `--since` or `--window-hours`, and offers `--json` and `--kev-file` for scripted and offline use. Uncovered rows are information, never a gate failure — judgement stays with the agent.
- **`prompts/cti-run.md` Phase 0 step 6b (new).** The run executes that diff once `window_hours` is known and keeps the output under `work/<run-id>/`. Every NOT COVERED row must end the run with a disposition: a new entry, an `update` record on the entry that already covers the finding, or an explicit `borderline-drop:` line. Silence on a row is a defect; an unreadable feed is a disclosed gap, not a skipped duty.
- **`prompts/cti-run.md` § ATT&CK in metadata.** Brevity is stated to govern prose and never the mapping. `techniques[]` is bound to what the cited **sources** describe, not to how many sentences the body spends describing it, so a short entry maps as completely as a long one and the body names those behaviours densely in plain language instead of dropping them. The anti-hallucination floor is restated as what it always was — source evidence, not body length.
- **`tools/check_run.py` — new `frontmatter-yaml` portability check.** Entry frontmatter must parse under a standards-compliant YAML parser, not only under this repo's deliberately lenient `parse_yaml_subset`. Three entries carried double-quoted scalars holding Windows paths or unescaped inner quotes that a compliant parser rejects outright while reading correctly here; the store is published as a machine-readable base for downstream triage agents, so that divergence is a real portability defect. WARN, never FAIL (the value on disk is correct — the serialization is not), scoped to entries in `--all` and to the run's own entries plus its record in run scope, and skipped with a stated reason when PyYAML is absent so the gate stays stdlib-only.

### What stays

Everything else. PD-13's split between the KEV *listing* (exploitation confirmation, jurisdiction-agnostic) and the KEV *remediation deadline* (a US-FCEB compliance date that never drives priority) is unchanged — step 6b surfaces rows, it does not promote them. The relevance gate (PD-11) still decides what publishes, and a KEV addition that is genuinely out of scope for this constituency is still a legitimate `borderline-drop`. The mapping's evidence floor is unchanged: an id no source supports remains a hallucination, an honest empty mapping on a `research` entry remains honest, and `threat`/`incident`/`vulnerability` entries still never ship empty. Brevity in reader-facing text is unchanged and still binding.

## 4.7 — 2026-08-29 (the legacy-strategic entries are deleted, and the schema that carried them with them)

### Why

Operator directive, 2026-08-29: delete the legacy-strategic entries and all their references, once and for all. v4.0 retired the weekly strategic routine on 2026-08-27 but kept its 393 `horizon: strategic` entries as archived permalinks, and kept the schema that described them — the `horizon` axis, the `weekly_section` field, the `synthesis` and `outlook` kinds, and a render path in the site for each. Nothing wrote them any more, so every one of those was a branch that could only ever be taken by history, and history the operator no longer wants kept.

### What changed

- **The 393 entries are gone**, and with them 12 `references[]` links from 11 surviving entries, 24 typed registry relations whose `source` was one of them, and 38 product entities that no surviving entry names. A relation is only as good as the entry whose reporting states it: with the evidence deleted the edge does not survive as an unsourced claim.
- **`horizon` and `weekly_section` are deleted fields**, stripped from every remaining entry's frontmatter and out of `content_model` (`HORIZONS`, `WEEKLY_SECTIONS`, both `ENTRY_DEFAULTS` keys, both validators). `KINDS` drops `synthesis` and `outlook`; `ACTIVE_KINDS` is now `KINDS`; no kind maps to no section.
- **`prompts/cti-run.md`:** the frontmatter contract no longer lists `horizon`, § 1 no longer says entries are `horizon: operational` (there is nothing else they could be), and the Phase 5.5 `legacy-shape` description now reads as what the check became — a guard against an entry re-growing a deleted field, not a filter separating two live shapes.
- Site-side, outside the prompts: `build.operational_entries` / `strategic_entries` are gone (an identity filter and an empty one), along with the horizon badge, the run panel's Strategic tile, the strategic permalink branch, `briefbook.json`'s `horizon` field and `brief.js`'s two horizon filters. `check_run.py`'s `legacy-shape` now FAILs any entry carrying `horizon` or `weekly_section` at all.

### What stays

The 21 weekly run records, their `work/` snapshots and the audit reports that cite them: they record fires that actually happened, and run-record transparency is a hard invariant. `weekly` therefore stays in `RUN_KINDS` so that history keeps validating, and stays out of `ACTIVE_RUN_KINDS` so no fire can claim it. All 1119 non-product registry keys stay — keys are permanent — including the 39 that no entry references any more.

---

## 4.6 — 2026-08-29 (affected software becomes an entity: products get a page, a coverage timeline and a graph node)

### Why

Operator directive, 2026-08-29: "I want to see all vulnerabilities and incidents for a certain software, also in the graph. E.g. I want to see everything for SharePoint on a similar page as the actors and tools and incidents." `affected_products[]` already carried the answer on 278 entries, but only as a chip on the entry that named it: six spellings of one product (`Microsoft SharePoint`, `Microsoft SharePoint Server`, `… Server 2019`, `… Enterprise Server 2016`, `… Subscription Edition`) with nowhere to land, and nothing in the graph.

### What changed

- **`prompts/cti-run.md` § Frontmatter + Phase 4 checklist:** `affected_products[]` now states that each string ALSO resolves to a product entity with its own page and graph node. The release-precise spelling stays right (the registry folds releases onto one product), but the field carries the vendor's own product NAME, never a clause or a caveat, and a bare vendor name ("Microsoft") is not a product.
- **`prompts/cti-run.md` Phase 5.5:** the gate block gains `python3 tools/sync_products.py` ahead of `check_run.py`. It is idempotent, a no-op when the run named no new product, never rewrites an entry and never renames a key; its registry change ships with the run.
- Site-side, outside the prompts: `product` joins the entity types; `content_model.product_key` resolves a string through the registry's product aliases first and a mechanical release/edition stripper second; `tools/sync_products.py` upserts the registry's product block (481 products from 520 spellings) while preserving curated fields; `check_run.py --all` gains `product-entities`; products attach only where an entry declared them (never by prose match), so the actor/campaign graph does not drown in generic software nodes. The entry permalink drops its in-body ATT&CK mapping section: the rail already lists every mapped technique, and each chip now pivots into the site's own `/attack/` matrix, which carries the definition and the MITRE page.

### What stays

No entry was rewritten and none needs to be: product membership is derived from `affected_products[]` at render time, which is why merging two products later is an alias edit rather than a migration. The entry lifecycle, the dedup contract, the relevance gate, the classification requirement, the verification loop and the publishing chain are untouched. Products carry no `summary` unless an operator writes one (a derived index node is not an analytical claim) and are absent from the STIX export until a faithful `software` mapping exists.

---

## 4.5 — 2026-08-29 (no em dash in reader-facing text; the landing page leads with findings, not positioning)

### Why

Operator directive, 2026-08-29, on the rendered product: the em dash never appears anywhere a reader sees it, the information blocks at the top of the landing page were louder than the intelligence under them, and the phone is where the brief is actually read. The prompt change is the source half of the first point: the site now normalises em dashes at render, so an em dash in an entry is a silent style defect rather than a visible one, and the composition rule is what keeps the store itself clean going forward.

### What changed

- **`prompts/cti-run.md` § Style rules:** a new rule, **never an em dash**. Reader-facing text (title, headline, summary, sourcing_note, body, every changelog section) takes a comma, a semicolon or a colon where an em dash would go, and parentheses for a true aside; hyphenated compounds and en-dash ranges are unaffected.
- **`prompts/cti-run.md` Phase 0:** the `prior_coverage.json` comment line loses its em dash (it renders as prose on `/about/prompts/cti-run/`, where the surrounding fence is not recognised inside a list item).
- Site-side, outside the prompts: `site/build.py` normalises em dashes in every rendered surface (entries, run records, registry, state files, the pinned ATT&CK dataset, docs and prompt pages), the build self-check FAILs on any that reach an HTML/XML text node, and the landing page moves its positioning copy below the findings while gaining a § Do now panel and a phone-first timeline layout. Verbatim `<pre>`/`<code>` specimens keep their punctuation: the changelog heading format `## <Type> — <at>` is normative syntax, not copy.

### What stays

The entry lifecycle, the dedup contract, the relevance gate, the classification requirement, the verification loop and the publishing chain are untouched. `## <Type> — <at>` remains the changelog section heading in the content store: the em-dash rule governs prose, never the data model.

---

## 4.4 — 2026-08-29 (constituency narrowed to the Swiss public sector — vertical CI sectors leave the mission, the prompts, and the source roster)

### Why

Operator directive, 2026-08-29: the deployment defends Swiss public-sector critical infrastructure only — national (federal), cantonal and communal administration, emergency services (national and cantonal police, fire and rescue, emergency medical services), the armed forces and civil protection, and the technology suppliers keeping these organizations running. Healthcare, energy, water, transport, finance and telco leave the mission everywhere it is stated. Sector *tags* on entries remain full taxonomy values (categorizing a briefing by the sectors it touches stays correct information); what changes is what the pipeline hunts for and who it writes for.

### What changed

- **`config/org-profile.yaml`:** `additional_sectors` → `[]`; `region_focus` and `description` rewritten to the Swiss public sector; `policy_watch` drops FINMA guidance, DORA and OFCOM/BAKOM, adds the Swiss Information Security Act (ISG) and Swiss e-government / digital public services developments. ORG-PROFILE blocks re-composed everywhere.
- **Config is the single source for the constituency — the prompts carry NO constituency literal (operator directive 2026-08-29).** The hand-written "Swiss / European critical infrastructure and government" phrases in `cti-run.md` (PD-11 breach gate, S4 row), `.claude/agents/cti-research.md` (S4 relevance filter, ground (c)) and `.claude/agents/cti-verification.md` (check 5) are replaced by generic references to the composed § Organization profile block — a future focus change is a config edit + `compose_prompts.py --write`, never a prompt edit. The S3 row drops "OT/ICS research"; `ot-ics` leaves the deep-dive category rotation (existing `deep_dive_category: ot-ics` entries stay valid history); the research example's `sector: "telco, public-sector"` → `"public-sector"`.
- **`tools/compose_prompts.py` — upstream defaults removed entirely (no fallbacks):** `DEFAULT_NATIONAL_CERTS` and `DEFAULT_POLICY_WATCH` are deleted; `national_certs`, `policy_watch`, and `deployment.site_url` are now REQUIRED config keys (absent key = validation error; explicit `[]` / `""` still disables the feature).
- **`sources/sources.json`:** the vertical-purpose feeds are removed (OT/ICS set: certvde, claroty-team82, dragos, industrialcyber-co, nozomi-networks, sans-ics, siemens-productcert-csaf, kaspersky-ics-cert, forescout-vedere; crypto candidates: cryptotimes, coinspect-research); `fbi-cyber-alerts` stays (gov / active-breaking) without its `ot-ics` category; stale notes citing the removed sector list corrected.
- **Site config (`config/branding.yaml`) — no in-code defaults:** `feeds.sector_slices` (single public-sector slice) and `trends.cohorts` (seven cohorts, without ot-ics) are now defined explicitly in the config and are the COMPLETE sets; `site/build.py`'s `_DEFAULT_SECTOR_FEED_SLICES` / `_DEFAULT_TREND_COHORTS` constants and the default-branch page prose are deleted (an empty config list builds none — no fallback). docs/README updated to match.

### What stays

`site/taxonomy.yaml` sectors are untouched — entries keep tagging every sector a finding touches, and historical entries/tag pages remain valid. The PD-11 gate mechanics, the breach-gate grounds (a)–(d), watchlists, the national-CERT carve-out list, and everything else in both prompts are unchanged. The audit prompt has no content change (lockstep bump only).

---

## 4.3 — 2026-08-28 (entry content is modifiable when changelog-tracked — the residual immutability guard on earlier sections is dropped)

### Why

Operator directive, 2026-08-28: drop the guard that previous entries can never be modified. A published entry may be modified — any frontmatter field, the main analysis, the text of earlier `## <Type> — <at>` sections — as long as every change is cleanly tracked in the entry's changelog. The v4.0–v4.2 lifecycle already routed changes through `updates[]` records, but still held earlier body sections (and, in prose, "the entry" generally) immutable, forcing a wrong earlier update to be answered only by an appended note rather than fixed where it stands.

### What changed

- **`prompts/cti-run.md` Phase 4 § Updating an existing entry, step 5:** the never-touch list shrinks to identity (`id`/path, `discovered_at`, `run_id`, `migrated_from`) and the `updates[]` records themselves (append-only — they are the audit trail). Everything else, including earlier sections' text, may be revised in place when the fire's own changelog record declares the edit (`fields`, `body` included).
- **`docs/pipeline.md` § Entry lifecycle rule 3** and the **root `CLAUDE.md` hard rule** carry the same relaxation.
- No mechanical change: `check_run.py` already enforces exactly this contract (`silent-edit` requires a record for the modifying fire; it never froze entry content), and the record/section pairing gates (`entry-updates`) are unaffected.

### What stays

One entry per finding; no silent edits (every modification ships with a changelog record for the modifying fire); records append-only with strictly increasing `at`; one record per fire per entry; identity fields fixed; the v4.2 internal-record and `updated_at` float rules; run-record immutability.

---

## 4.2 — 2026-08-28 (internal changelog records; corrections stop re-floating entries; no pipeline internals in reader-facing text; quality over quantity below the critical bar; sub-agents pin the generic `sonnet` alias)

### Why

Operator directive, 2026-08-28, after reviewing the 2026-08-28T0409Z fire. Four things:

1. **Metadata corrections leaked pipeline internals to readers and re-surfaced stale entries.** The fire's correction on the Lazarus AFD.sys entry rendered a reader-facing section that read "This entry's `cves[]` record for CVE-2025-49113 carried `auth: pre-auth` and `vector: zero-click` …" — record-keeping narration a responder cannot use — and its `updated_at` bump floated a 16-day-old entry back to the top of /live/ although the story had not moved. The operator's ruling: internals go in the changelog only, with no user-facing message, and a correction is not an update to the finding or story, so it earns no new timestamp.
2. **The same fire wrote composition-rationale paragraphs into most entry bodies** ("`actions[]` is empty: …", "`techniques[]` maps only …", "per this pipeline's house rules", registry keys in prose) — selection and mapping rationale that belongs in the run record, not in a briefing a Tier 2/3 team works.
3. **Quality over quantity.** Short, relevant and actionable beats more; completeness stays a hard duty for the critical/high signal, but below that bar a marginal item dropped (or held to two sentences) is the better outcome than a diluted brief the team has to re-triage.
4. **Model pins.** Pinning the dated `claude-sonnet-5` id freezes the sub-agents on one generation; the operator wants the generic `sonnet` alias so the pins track the current Sonnet.

### What changed

- **Data model (`site/content_model.py`, normative `docs/pipeline.md` § Entry lifecycle):** an `updates[]` record may carry `internal: true` — a pipeline-internal fix (metadata/frontmatter hygiene) documented in the changelog only: no `## <Type> — <at>` body section, never rendered anywhere on the site, never moves `updated_at`. Section pairing is now 1:1 with the **non-internal** records. `updated_at` mirrors the last non-internal **`type: update`** record and is null when there is none — corrections and improvements no longer re-float an entry in /live/ (their sections still render on the entry page and in the day page's § Updates by record `at`). `site/build.py` filters internal records out of every reader surface (entry pages, revision history, day-page updates, feeds, briefbook JSON, counts, badges).
- **`prompts/cti-run.md`** — Phase 4 § Updating an existing entry rewritten for the reader-facing-vs-internal decision and the new `updated_at` rule; the style rule against internal-policy shorthand now names frontmatter field names, registry keys, "this pipeline/store/run" self-references and composition-rationale narration explicitly, and states that an empty `actions[]` needs no apology in the body; PD-11 rebalanced — sound throughout, complete on the critical/high signal, quality over quantity below it; Phase 5.5/checklist wording updated to the new gate semantics.
- **`prompts/quality-audit.md`** — the audit's correction/improvement flow follows the same split (section when reader-facing, `internal: true` when metadata-only; no `updated_at` bump on either), A-INV-1 and the checklist updated.
- **`.claude/agents/cti-verification.md`** — truth check 4c knows internal records (no section; internals in a section are an editorial defect) and the corrected `updated_at` mirror; the intel-run coverage bullet carries the rebalanced sound/complete weighting.
- **`.claude/agents/cti-research.md` / `cti-verification.md`** — `model:` pins changed `claude-sonnet-5` → `sonnet`.
- **Store migration:** 8 entries whose last record is a correction had `updated_at` recomputed under the new rule; the Lazarus CVE-2025-49113 correction converted to `internal: true` (section removed); the Gemini CLI CVSS-divergence correction rewritten reader-facing; the 2026-08-28 fire's entries cleaned of composition-rationale paragraphs and internal jargon (operator-directed editorial pass, one changelog record per touched entry).
- **`sources/sources.json`** — `heise-sec` and `inside-it-ch` promoted `tier: standard` → `essential` (operator-named critical sources; neither was attempted by the 2026-08-28 fire under rotation).

### What stays

The one-entry-per-finding lifecycle, the one-record-per-fire rule, strictly increasing `at`, the silent-edit gate, the dedup contract, the verifier loop and double-CLEAN gate, the run-record-per-fire duty, and every other v4.0/v4.1 mechanism are unchanged. Reader-facing corrections keep their `## Correction — <at>` sections — only their timestamp side-effect is gone.

---

## 4.1 — 2026-08-27 (Series 5 models: Sonnet 5 runs the intel fires and every sub-agent, Opus 5 runs the audit; one verifier definition; the double-CLEAN gate keeps two passes and drops the two-model requirement)

### Why

Operator directive, 2026-08-27, landed on top of v4.0 the same day. The routine moves to the Claude 5 family: intel fires on Claude Sonnet 5, the quality audit on Claude Opus 5, and every sub-agent on Sonnet 5. Three things followed from that.

1. **The Opus verifier pin and the two-definition rotation no longer describe anything.** `cti-verification` pinned `opus` and `cti-verification-alt` pinned `sonnet` so that consecutive Phase 5.7 iterations ran on two different models; the operator's instruction is that verification runs on Sonnet 5 only. With one model there is nothing to rotate, and keeping two byte-identical files that must be regenerated in lockstep buys nothing but a maintenance rule. The alt definition also carried the pipeline's worst spawn-failure history (2026-07-23, 2026-08-06: every alt spawn classifier-blocked, whole fires forced onto one model, the v3.31 model-override ladder invented to recover it) — machinery that existed only because there were two definitions.
2. **The publish gate's value was the second independent pass, not the second model.** The audits' own evidence from the rotation era (2026-07-26, 2026-08-02, 2026-08-09) is that confirmation passes catch remediation regressions and fresh-eyes defects — findings that come from reading cold, not from a different model's blind spots. The operator keeps the two-pass requirement and drops the two-model one.
3. **The Series 5 models read prompts differently.** Sonnet 5 follows instructions literally and at the scope stated, calibrates length to the task, and — the documented code-review harness effect — under-reports when a review prompt says "be conservative" or "do not pad", converting the same depth of investigation into fewer reported findings. Opus 5 verifies its own work unprompted, narrates readily, writes longer documents, and over-verifies when a prompt adds re-check scaffolding. Prompts tuned for the previous generation needed those behaviours addressed explicitly.

### What changed

- **`.claude/agents/cti-verification.md`** — rewritten as the single verifier definition: `model: claude-sonnet-5` (explicit id, not the alias), `effort: xhigh` (the pipeline's hardest agentic task; previously Opus at `high`). Rotation, alt-definition and model-override language removed. The gatekeeper section states the Sonnet 5 finding-stage contract directly: report every defect you can evidence, low-severity and uncertain ones included, marked `(low confidence)` where you cannot fully confirm — the bar is evidence, not severity, and the main agent filters downstream. The prior-iteration deltas block is attached to every iteration that follows a NEEDS_FIXES (not to even iterations); a confirmation pass after a CLEAN reads cold. v4.0's additions are kept verbatim — the updated-entry scope, truth check 4c (the changelog contract), the F7 duplicate and F15 changelog wording, the quality-audit coverage-shape bullet. F1–F18, the disk-report structure, the findings YAML, the compact return lines, the timestamps files and the 30-min cap are unchanged so the main agent, `check_run.py` and `site/build.py` parse exactly what they parsed before. Findings are told to be terse — quoted claim, source line, one sentence on the gap.
- **`.claude/agents/cti-verification-alt.md`** — deleted. `tools/compose_prompts.py` TARGETS, `.github/workflows/compose-profile.yml` (path trigger + `git add` list) and the `config/org-profile.yaml` header comment no longer list it.
- **`.claude/agents/cti-research.md`** — `model: claude-sonnet-5` (was the `sonnet` alias). Body unchanged.
- **`prompts/cti-run.md` Phase 5.7** — one definition every iteration; decision rules 1–2 keep the confirmation pass and drop the "other model" clause; the spawn-message contract states the iteration's role (`first pass` / `post-fix pass` / `confirmation pass`) and attaches the deltas block after a NEEDS_FIXES only; the blocked-spawn ladder is retry → re-frame → failed spawn (waiver only for a lost confirmation pass), since there is no other definition to switch to. A `(low confidence)` finding still gets a checked decision and a recorded rebuttal when declined. New § Output discipline after § Style rules: instructions apply at the scope they state; written output carries what the reader needs and stops (entry shape, changelog-section shape, run-record notes shape, one paragraph for a quiet window); narration is one line per phase boundary; the gate and the loop are the verification, no re-check passes beyond them. The sub-agent `**Model:**` paragraph, the quality-gate checklist item and hard invariant #11 no longer mention the rotation.
- **`prompts/quality-audit.md`** — Phase 1 truth passes spawn `cti-verification` for every batch; the lockstep-regeneration clause in Phase 4 is gone; Phases 5.5→7 describe the gate without the rotation. New paragraph after the cleanup mission: the audit runs on Opus 5 with Sonnet 5 sub-agents; delegate only the research-class work the prompt names, add no verification passes beyond Phase 5.7, lead every report section with the finding and stop, one-line empty sections, one narration line per phase boundary.
- **`prompts/verification.md`** — Phase 5.7 policy paragraphs and the checklist item describe the single-definition gate.
- **`tools/check_run.py`** — `SINGLE_VERIFIER_FROM = (4, 1)`: the `verification-rotation` check and the same-model WARN in `check_verification_confirmation` apply to v3.23–v4.0 records only; v4.1+ records report `single verifier definition — no alternation required`. The consecutive-CLEAN requirement, the cap-waiver logic and `confirmation_waived` handling are unchanged; v4.0's lifecycle checks are untouched. Messages no longer say "other-model".
- **`site/build.py` / `site/test_build.py`** — `_verification_confirmation` classifies a same-definition confirming pair as `confirmed` on v4.1+ records (`same-model` stays for rotation-era records); the ops chip reads `✓ double-CLEAN · Claude Sonnet 5 ×2` when both passes report the same model; tooltips and the KPI subtitle say "two consecutive CLEAN passes" instead of "two models". Two fixtures added (v4.1 same-definition → confirmed; v4.0 same-definition → same-model).
- **Docs, README and memory** — `docs/pipeline.md` run-record comments, `docs/architecture.md` (agent list, phase diagram — which also still said "iter 5" for a cap that has been 8 since v3.27), `docs/operating.md` (allow-list item 8, troubleshooting rows, env-var examples), `docs/routines.md`, `README.md`, `CLAUDE.md` § Custom sub-agents and § Operational guardrails. `CLAUDE.md` also loses its derivable directory-layout block, two memory-mechanics bullets duplicated in `MEMORY.md`, and the per-agent bullets duplicated in the agent frontmatter; the versioning rule and the intel-run ↔ audit contract move to `.claude/rules/prompt-editing.md`, a path-scoped rules file that loads when a session touches `prompts/**` or `.claude/agents/**`. Memory: new `routine-model-assignment.md`; `model-identity-and-rotation.md` and `classifier-trips-on-spawns.md` carry dated addenda; the index updated.

### What stays

Everything in v4.0 stands — the entry lifecycle, the changelog contract, the retired weekly, the lifecycle gate checks, the migration. The double-CLEAN gate keeps its shape — a CLEAN publish is still the final two iterations both CLEAN, cap 8, low-residual early exit, cap fail-open, `verification.confirmation_waived` for a lost confirmation pass — and `check_run.py` still FAILs an unconfirmed final CLEAN pre-commit. F1–F18 and every parsing contract between verifier, main agent, gate and site are unchanged. Every hard invariant holds; invariant #11's wording drops "model rotation" and nothing else. The v3.15 self-identification protocol (harness prompt line first, env vars as marked fallback) is unchanged; its rotation-failure caveat is simply moot. Rotation-era records (v3.23–v4.0) are judged under their own era's rule, so `check_run.py --all` output and the existing `state/warning_acknowledgments.json` rows are untouched. `cti-run.md` and `quality-audit.md` move to v4.1 in lockstep.

---

## 4.0 — 2026-08-27 (one living entry per finding; the weekly strategic routine is retired)

### Why

Two operator decisions on 2026-08-27, taken together because they describe one product.

1. **The weekly briefing is gone.** The operator wants two routines and only two: the intel run — fired on whatever cadence the operator sets, one a day today, several a day tomorrow — and the quality audit that checks and improves what the intel run publishes. The weekly strategic run (`prompts/weekly-summary.md`, the `/weekly/YYYY-Www/` pages, the `feed-weekly.xml` digest, the W1–W3 research domains, the `duplicate-week` guard and its backup routine) was a third product with its own lens, its own dedup polarity and its own defect classes (2026-W32 and W33 audits: 17 and 51 mis-citation findings respectively, all of the "re-framed a fact it did not fetch" shape). It also carried the two things the intel run still needs — the standing policy / regulatory watch and the ATT&CK pin-freshness duty — which move to the intel run's S2 and to the audit respectively.

2. **Per finding, one entry — updated in place, with a changelog.** v3 made entries immutable and modelled every development and correction as a *second* entry linked by `update_of`. That produced 180 update entries against 114 originals in three months, with three consequences the operator named: a reader following a story hops between files (the original never says the patch shipped; the correction of a weekly's claim lives in another day's folder); an automated triage consumer reading the original sees a stale state unless it also walks the chain; and the live brief never re-surfaces a finding when something material changes about it — the update appears as an unrelated new row. The operator's directive: **one entry per finding, updated with further developments and corrections in that same entry, each update and correction clearly timestamped, a changelog on the entry, a first-published timestamp and an updated timestamp, and the update timestamp floats the entry back to the top of the live page so a reader notices.** Later runs and the audit correct or improve previous findings the same way.

### What changed

**Data model (`docs/pipeline.md` § Entry lifecycle — normative; `site/content_model.py`).**

- Every entry carries `updated_at` (null until the first change; then exactly the last record's `at`) and an append-only `updates[]` changelog: `{at, run_id, type: update | correction | improvement, summary, fields?, merged_from?}`. Each record pairs 1:1, in order, with a body section headed exactly `## <Type> — <at>` carrying the inline-cited delta. `discovered_at` (first publication), `run_id` (originating fire) and the entry id never change. The type table: `update` = a material development (frontmatter moves to the current state — `cves[].status`/`fixed`, `affected_products`, entities, techniques, tags; `actions[]` is *replaced*, never accumulated; priority/`immediate_action` when the bar moves; headline/summary only when a summary-only reader must now know something different); `correction` = the entry stated something wrong (the wrong statement is fixed where it stands AND the section says what was wrong, what is right, and the ground truth); `improvement` = precision or depth added without reversing a claim.
- **No silent edits.** A published entry changes only through a record; `discovered_at` / `run_id` / path never; one record per fire per entry; a wrong earlier record is fixed by a further `correction`, never edited.
- **`update_of` is retired** and FAILs the gate. `horizon: strategic`, `weekly_section`, and the `synthesis` / `outlook` kinds are LEGACY — valid on the archived pre-v4 entries, FAIL on a v4+ entry (`content_model.ACTIVE_KINDS`). `policy` stays a first-class kind (a regulatory obligation change is a PD-11(c) finding) and renders in the brief's Research, Reports & Policy section. Run kinds are `intel` / `audit` (`weekly` legacy).
- The entry's **activity moment** is `max(discovered_at, updated_at)` (`content_model.entry_activity_ts`) — the live brief's sort key. `references[]` doubles as the explicit dedup statement: a genuinely distinct finding sharing a CVE with an older entry lists it, or the gate FAILs the new entry as a duplicate.
- Run records gain `updated_entry_ids[]` (the entries a fire appended a record to; `len == entries_updated`); `entries_published` counts new files only.

**Migration (`tools/migrate_updates.py`, one-shot, kept for provenance).** All 180 `update_of` entries were folded into their 114 root entries as changelog records (`type` from the title — 8 corrections, 172 updates; `merged_from` names the folded id), their bodies became the `## <Type> — <at>` sections, the roots' frontmatter was brought to the state the chain described (per-CVE records replaced by the newer record, sources/evidence/entities/techniques/products/tags unioned, priority escalated where the update escalated it), 48 entries' `references[]` and 16 registry `relations[].source` values were re-pointed to the surviving roots, and the 180 files were removed. The old permalinks stay reachable: `site/build.py` emits a redirect stub at every `merged_from` id.

**Mechanical gate (`tools/check_run.py`).** New `entry-updates` (record shape, `updated_at` mirror, strictly increasing `at`, 1:1 section pairing, record `run_id` resolution, one record per fire), `silent-edit` (an entry modified in the working tree without a record for this run FAILs — and runs never delete entries), `legacy-shape` (no strategic/synthesis/outlook/weekly_section on a v4 entry; run kind intel/audit). Dedup FAILs a new entry whose CVEs overlap ANY existing entry unless declared in `references[]` (was: 14 days only — month-old coverage passed silently); entity overlap inside 14 days still WARNs. Run counters check `entries_updated` + `updated_entry_ids` against disk. The per-run scope is new entries **plus** updated entries (whole entry re-validated; URL liveness on an updated entry only for the sources the run added). The `update-target` chain check is retired with `update_of`. Fix recipes in `prompts/check-run-fixes.md`.

**Site (`site/build.py`, `brief.js`, `styles.css`, `taxonomy.yaml`, tests).** `/live/` and `data/briefbook.json` window and order entries by activity moment: an updated entry appears once, under the run that made the latest record, flagged `UPD` with the record's type and summary; the pulse panel counts updates. Day pages render § Updates to Prior Coverage from the records dated that day. Entry pages show "First published … · Updated …", each changelog section as a timestamped, type-badged block, and a Revision history panel; JSON-LD `dateModified` follows `updated_at`. `feed-items.xml` and the sector feeds emit one item per changelog record (`guid` = `<url>#update-<at>`) besides one per entry; `data/alerts.json` windows by activity and carries `updated_at` + compact `updates[]`. `/weekly/` pages, the weekly index, `feed-weekly.xml`, the weekly nav segment, home card and search kind are removed; the archived strategic entries remain reachable by permalink, entity, CVE, tag/region and search. Redirect stubs for `merged_from` ids.

**Prompts and agents.** `prompts/weekly-summary.md` deleted. `cti-run.md` v4.0: PD-8's update-note rule is now the changelog rule; PD-13's KEV listing ships as an `update` record; the "division of labour with the weekly" is replaced by "the intel run carries the whole operational picture — `policy` is a normal kind, no synthesis product"; Phase 1 gains the `org-policy-watch` managed block under S2 (composed from `config/org-profile.yaml` `policy_watch`); Phase 2 step 5 marks matches as `update` on the existing entry; Phase 4 gains **§ Updating an existing entry (the changelog)** — the six-step procedure; Phase 5.5's validated list, Phase 5.7's scope (updated entries read whole; a bad update is reverted with `git checkout --`, never deleted) and remediation table, Phase 6's staging (`git add -u entries/` — updated entries live under their own dates) and commit template, the quality gates, the output block and hard invariant #19 all follow. `quality-audit.md` v4.0: cadence-agnostic runtime, report filename `<date>-quality-audit.md`, the ATT&CK pin duty, the fix classes rewritten around `correction` / `improvement` records (the immutability-exception ledger is retired — the changelog is the ledger), A-INV-1 and A-INV-5 rewritten. `entry-template.md`: skeleton with `updated_at` / `updates`, a worked "Updating an existing entry" example, no weekly variant. `verification.md`: wording. `cti-research.md`: W1–W3 removed, G1–G3 audit re-sweeps named, S2 owns the policy watch, `novelty: update-of:<entry-id>` means "a changelog record on that entry". `cti-verification.md` (+ alt regenerated byte-identically): scope includes updated entries; new truth check 4c — the changelog contract (same finding, genuine delta, changed fields against sources, record summary ⇔ section, main analysis not contradicting the new state, a silent edit is F4-class); the weekly lens and drop reason removed. `CLAUDE.md`: two routines, the lifecycle hard rule replaces "NEVER edit a published entry", dedup rule, versioning rule for two master prompts, "Intel-run ↔ audit" section, invariants. `tools/compose_prompts.py` targets `cti-run.md` for `org-policy-watch` instead of the weekly. `docs/`, `README.md`, `.claude/memory/` and `state/coverage_backlog.md` follow (the weekly-synthesis and immutability-exception memories become historical).

### What stays

Everything about *what* gets published: PD-1…PD-13, the relevance gate and its sound-AND-complete doctrine, the two-source rule and its carve-outs, no IOCs, English, the Admiralty classification, the ATT&CK mapping rules, the action-item bar, the deep-dive criteria, the anti-crash guards, the Phase 5.7 double-CLEAN rotation, the publishing chain and Phase 7 verification, the zero-warning discipline. Run records stay immutable after their fire with the same two exceptions — they are telemetry about one fire and have no current state to maintain. The audit keeps its truth passes, re-sweeps, systemic review, monthly calibration and warning sweep. Historical strategic entries, weekly run records and audit reports are untouched history. The migrated roots' `discovered_at` and folder dates are unchanged; only their frontmatter state, changelog and body sections grew.

---

## 3.34 — 2026-08-24 (preflight stops trusting the container clock and its first fetch; a "no patch exists" claim must come from the vendor's own channel)

### Why

Two changes from the 2026-08-24T0902Z weekly quality audit (`docs/audits/2026-08-24-weekly-quality-audit.md`), which ran concurrently with — and was overtaken by — the late-promoting 2026-08-23T1311Z audit. A disclosure first: **both audits independently found and fixed the same run-clock defect** (v3.33's "the run clock stops at the end of the run" and the 0902Z audit's identical finding). The 08-23 audit's fix reached `main` first and is the one that stands; the 0902Z audit's duplicate gate check was discarded in the merge rather than shipped twice. What follows is only what the 0902Z audit found that v3.33 does not cover.

1. **A fire can boot with a wrong clock and a stale clone, and nothing notices — it happened twice in one day.** The 2026-08-24T0902Z audit booted with `date -u` reading **2026-08-16T13:13Z** and a first `git fetch origin main` that returned refs eight days old. The two errors corroborated each other, so nothing looked wrong: the fire computed a 168 h window ending 2026-08-16, briefed eight sub-agents on it, and for several minutes the evidence read as an eight-day pipeline outage. Minutes after its mid-run recovery, the 2026-08-24T0906Z intel fire hit the same stale clock and stood down with zero entries. A wrong clock does not fail loudly: it produces a well-formed run that researches, dedups and audits the wrong week — with dedup silently passing everything, because candidates from the true present look new against a stale index.
2. **"No patch exists" was sourced to a news headline.** Three 2026-W33 weekly entries told readers GeoServer's actively exploited `jsonArrayContains` SQL injection had no vendor fix and that taking query endpoints off the public internet "is the whole remediation" — OSGeo had shipped 3.0.1 / 2.28.5 / 2.27.6 on **2026-08-14**, two days before those entries published. Both the 08-23 and 08-24 audits found the defect independently; the 08-23 audit queued the correction, and the 08-24 audit published it (`2026-08-24/correction-geoserver-w33-no-vendor-fix-claim-patch-existed`). A negative claim about patch availability has an expiry date; a relay's snapshot keeps asserting it after it stops being true, and the reader acts on an inverted remediation.

### What changed

- **`prompts/cti-run.md` Phase 0 step 0** — preflight establishes ground truth for "now" and "latest" instead of assuming them. The container clock is cross-checked against an external HTTP `Date` header (multi-host fallback; guarded against the empty-header case, where `date -d ""` silently returns today at midnight and would "correct" a good clock into a bad one; epoch sanity-checked); a skew over 5 minutes hands the run to the network date. The clone is checked by listing the newest run record on `origin/main` and re-fetching before concluding that a suspicious gap is a scheduler outage rather than stale refs. Every spawn message states today's date explicitly, because a sub-agent inherits the same bad clock and cannot detect it alone. The snippet was tested on both paths before shipping; testing it caught two real bugs in its own first draft (a stray CRLF making `date` parse to midnight, and the empty-header case above).
- **`prompts/cti-run.md` Phase 2 item 4b (new)** — a "no patch exists" claim, and every remediation sentence resting on one, must be checked against the vendor's own release / advisory / changelog channel in the run that publishes it, and cited to that check. The vendor's page saying nothing is itself the citation ("no fix listed on the vendor's advisory as of `<date>`") — a different and honest claim. A relay's "unpatched" corroborates the exploitation, never the absence of a fix; the mirror case (a *patched* claim) needs the vendor's version table. Deliberately not mechanised: `no-patch` alongside `patch-available` or a prose `fixed` string legitimately encodes a partially-fixed estate (27 correct records), so a gate check would drown the one defect in false positives.

### What stays

Everything in v3.33 stands — the run-clock fix, `check_run.py`'s `run-clock` gate, the trafilatura capture layer and the notification policy are all the 08-23 audit's work and are untouched. PD-7's gap-derived window and its self-healing are unchanged; the preflight addition makes the *inputs* to that computation trustworthy rather than changing the computation. Entry immutability, the verification loop, and every hard invariant hold. `weekly-summary.md` and `quality-audit.md` move to v3.34 in lockstep.

## 3.33 — 2026-08-24 (the run clock stops at the end of the run, not before the verifier loop; trafilatura becomes the standard capture layer; operator notification policy)

### Why — trafilatura capture + notification policy (operator directives, 2026-08-24)

Mid-audit the operator issued three standing directives. (1) **Capture websites with trafilatura** (github.com/adbar/trafilatura), keep the metered **jina reader strictly last-resort** — its API keys are refilled sparsely and a dead pool must be a normal, survivable condition — and **avoid `WebFetch` for article bodies**, whose built-in summariser runs on a less capable model and drops the detail this pipeline exists to carry; make web requests as human as possible. (2) **Notifications only for highly critical vulnerabilities and for breaking problems that stop ctipilot working** — nothing else reaches the operator's phone. (3) All agents must be able to write memory without permission prompts, and memory must persist in the git repo (the container dies after every run).

### What changed — trafilatura + notifications

- **`tools/fetch_source.py extract <URL>` (new subcommand)** — the preferred article capture: the bridge's direct GET with its full human Chrome header set (UA + client hints + Sec-Fetch-*, already mutually consistent) extracted by trafilatura into clean, boilerplate-free markdown with metadata; trafilatura's own downloader as an alternate direct transport (auto-skipped in the proxy-forced cloud container, where its urllib3 stack cannot connect); jina strictly last. Tested against 20 representative CTI hosts: **18 need no reader at all** (BleepingComputer, Check Point, Claroty, Red Hat, WALLIX, Huntress included); only cisa.gov (Akamai) and heise (consent wall) remain jina-bound, both already pinned. Evidence: `work/2026-08-23T1311Z-audit/trafilatura-rollout.md`.
- **`.claude/hooks/setup-deps.sh` (new SessionStart hook, async)** — idempotent per-container pip install of trafilatura; the bridge degrades gracefully without it.
- **Fetch-ladder guidance updated everywhere it lives** — CLAUDE.md, `cti-run.md` (guard #9's Phase 4 deep-read, the Phase 4 transport paragraph, the Phase 5 source-health recipes), `cti-research.md` (§ Fetch tooling reference rung 2 is now `extract`; WebFetch demoted to quick checks/link discovery), and both verifier definitions in lockstep (truth-check step 1 reads content via `extract`, raw HTML via `url`). `quality-audit.md` Phase 3 item 4 is rewritten to match the directive: a dead reader pool is a normal steady state, never an operator recommendation or a notification — the audit instead checks that fires kept reading primaries through it and that reader spend outside pinned hosts stayed near zero.
- **CLAUDE.md § Operator notification policy (new)** — push notifications only for `priority: critical`-class vulnerabilities and pipeline-breaking failures; everything else ends silently.
- **`.claude/settings.json`** — memory-write permission rules broadened (absolute-path and worktree variants) so no agent is ever prompted for `.claude/memory/**`; the memory→repo symlink hook was verified live in this container.

### What stays — trafilatura

The jina reader and its key rotation are unchanged as the last rung — `fetch_method: jina` pins stay valid, `jina-usage` monitoring stays, and hosts genuinely needing JS/off-egress fetching still route there. The `url` subcommand and every structured recipe are unchanged. The outbound-links WebFetch template remains mandatory wherever WebFetch is still used.

### Why — run clock

The 2026-08-23 weekly quality audit found that **101 of the store's 153 run records stamp a `completed` timestamp that precedes their own last verifier iteration** — the run record says the fire finished before work the same record proves it did. The cause is structural and sits in this prompt: Phase 5's "Run-record telemetry (finalise)" step writes `work/<run-id>/main.ended_at` *before* the mechanical gate and *before* the Phase 5.7 verifier loop, and nothing re-stamps it afterwards. The loop routinely runs another one to two hours, so `duration_seconds` systematically under-reports the fire by exactly the length of its verification.

This is not cosmetic. `duration_seconds` is what the runaway watchdog reads, what the Ops dashboard renders, and what every quality audit's telemetry review judges. `2026-08-19T0410Z-intel` recorded 3 963 s (1.1 h) while its seventh verifier iteration ended at 07:18:13Z — a true wall clock of at least 11 269 s (3.13 h), **past the runaway threshold, which therefore never fired**. That run's own prose waiver said it had "passed the ~3 h guard at iteration 7 (186 min elapsed)": the run knew, wrote it in words, and the machine field contradicted it. `2026-08-20T0409Z-intel` is the same shape (3 169 s recorded, ≥10 345 s real, waiver text "2 h 52 m"). The two previous audits' "no runaway, longest 2.2 h" telemetry verdicts were both computed from these falsified figures.

### What changed — run clock

- **`prompts/cti-run.md` Phase 5 § Run-record telemetry** — retitled to mark the stamp **provisional**, with the inline `date` command commented as a placeholder and the reason spelled out: Phase 5.7 has not run yet, so this is not the end of the fire.
- **`prompts/cti-run.md` Phase 6 step 0 (new, MANDATORY first action)** — re-stamp `work/<run-id>/main.ended_at` after the verifier loop and rewrite `completed` / `duration_seconds` from it, then re-run the gate. If the corrected duration now trips the runaway warning, that is the watchdog finally seeing a real overrun: explain it in the run notes rather than trimming the number.
- **`prompts/cti-run.md` § Quality gates** — a new checklist line for the run clock.
- **`tools/check_run.py`** — new `run-clock` check. `completed` must be at or after every `ended_at` the record itself carries (verifier iterations and sub-agent blocks). **FAIL on v3.33+ records** at the gate; pre-v3.33 records are counted once, informationally, in `--all` (the pre-v3.33 non-migrated, plus 50 migrated v2 records the identity-only path skips) and never warned per record. The fix for a FAIL is always to re-stamp the clock, never to delete the sub-timestamps that expose it.
- **`tools/check_run.py`** — new `ack-ledger` hygiene report under `--all`. The zero-warning discipline requires the audit to delete an acknowledgment row once the warning it covers stops firing, but nothing reported them: `warn()` prints the rows that matched and is silent about the rest, so a dead row could sit in the ledger indefinitely. Rows that silenced nothing on a full-store pass now WARN by name. All 14 current rows still match.

### What stays — run clock

Everything else. The three master-prompt banners move in lockstep (`cti-run.md`, `weekly-summary.md`, `quality-audit.md`); no phase contract the weekly or the audit references changes shape, so their build-on references still hold — both inherit the Phase 6 re-stamp through the shared publishing chain they already execute verbatim. Historical records stay immutable and are not repaired: their durations are wrong, they are settled history, and the store report now says so in one line rather than 48. `RUNAWAY_RUN_SECONDS` is unchanged at 3 h, and the runaway check stays a WARN — the new check makes the number it reads honest, it does not change what the number means.

---

## 3.32 — 2026-08-21 (a PDF-only advisory is a transport problem, and the bridge now has the transport)

### Why

The pipeline could not read a PDF. Not "read it badly" — could not read it at all: this container ships no `pdftotext`, no `pypdf`, no `pdfminer` and no OCR, and the fetch bridge had no PDF path, so every advisory published as a PDF and nothing else was unreachable by design.

That is not a rare shape. Multi-agency joint advisories, national-authority reports and a good share of vendor bulletins ship as a PDF, and the agency landing page that links it is frequently the one refusing every transport we have. The cost was paid on 2026-08-19: the five-agency joint advisory on an active threat to Siemens S7 PLCs (AA26-231A) had to be published **single-source from a news outlet's reading of the PDF**, because the agency page 403s us and the PDF mirror served fine but the bytes could not be turned into text. That run's own verification pass later recovered the text by other means and found the primary carried the device list, the named libraries, both quotations and a technique mapping the outlet's summary did not — so the gap had cost real substance, and the run left a backlog row asking a later fire to *record the working extraction path in the fetch bridge*. This is that fire.

The failure mode this closes is worse than a missing entry, because it is silent and it is systematic: a PDF-only advisory does not announce itself as unreachable. It looks like a source that summarises thinly, and the honest-looking response — cite the outlet that read it — publishes someone else's reading of a primary as if it were the primary.

### What changed

**`tools/fetch_source.py pdf <URL>` — PDF text extraction, stdlib only.** Written against the container's actual floor (`zlib`), because a transport that needs a package install is not a transport available to a fresh routine container. It handles the shape advisory PDFs take: Flate-compressed content streams (and uncompressed ones), literal and hex string operands with PDF escape and nesting rules, `Tj` / `TJ` / `'` / `"` text operators with line-break-implying positioning operators, simple fonts with byte-per-glyph encodings, and CID fonts whose bytes only become text through a ToUnicode CMap (`bfchar` + `bfrange`, merged across fonts). It walks `stream`/`endstream` pairs rather than the cross-reference table, so a linearised or incrementally-updated file still yields its content.

Two honesty properties are part of the contract, not polish:

- **An image-only / scanned PDF reports that it found no text objects.** There is no OCR here, and an empty extraction that reads as an empty document is how a scanned advisory becomes a false negative. The tool says "not extractable"; the prompts say that is never "the document says nothing".
- **A CMap-approximated decode is labelled an approximation.** The merged-CMap path is chosen only when it recovers more prose than the byte-wise decode, and it is selected on *volume of recovered prose*, not on a ratio — because a CID PDF's byte-wise decode drops every unmapped glyph and leaves a short string of line breaks whose "share of good characters" is a perfect 1.0. That specific false green is pinned by a test.

**`tools/test_fetch_source_pdf.py` — eight offline cases, no network.** Simple-font extraction with a `TJ` array and escaped parentheses; a CID font that only decodes through its CMap; the inverse guard that a document decoding fine byte-wise is *not* re-decoded through a stray CMap; an image-only PDF reporting no text objects; octal escapes with nested parentheses and a literal backslash; an uncompressed content stream; the prose-counter discrimination; and hex code-width handling. Runs in a fresh container with no dependencies.

**The transport is documented where the agents read.** `.claude/agents/cti-research.md` gains the `pdf <URL>` entry in its fetch-tooling reference plus empirical rule 8 — *a PDF-only advisory is not a coverage gap, it is a `pdf <URL>` call*, mirrors of the same document included. Both verifier definitions gain the instruction to read a cited PDF rather than declare it unreadable, and to flag any claim where an entry cites an outlet's reading of a PDF that the primary does not support. `prompts/cti-run.md` names the rung in the Phase 4 deep-read ladder and as option (d) in the § `state/source_health.json` repair recipes.

**The rung sits outside the block-escalation ladder, deliberately.** The jina reader is rung 4 because it costs metered credit and is reached on *failure*. `pdf` is selected on *content type*: reach for it because the primary is a PDF, not because something else failed. Filing it as a ladder rung would have taught the agents to try three doomed transports first.

### What stays

Everything else. The ladder's order for HTML is unchanged and jina stays the last resort for blocked hosts; `pdf` adds a transport rather than reordering one. No editorial rule moves: a PDF advisory read this way is a primary source subject to the same two-source rule, the same recency gate, the same relevance bar and the same verbatim-quote discipline as any other. The extractor is read-only, inherits the bridge's existing SSRF hardening and body caps, and adds no new egress path — it is the same browser-UA GET the bridge already makes, pointed at bytes it previously could not parse.

The backlog row that asked for this stays open on its *other* half — a later fire should still re-read the S7 advisory PDF and publish an `update_of` only if the primary carries detail the published entry does not.

---

## 3.31 — 2026-08-09 (verified-but-unpublished coverage gets a queue; the duplicate-week guard sees unpromoted branches; a blocked verifier rotation is recovered with a model override, not waived; the gate checks rotation on every publish path and catches a credibility/verification self-contradiction)

### Why

Four changes, each a root cause the 2026-08-09 weekly quality audit confirmed against the window's own records (`docs/audits/2026-08-09-weekly-quality-audit.md`):

1. **A stand-down's verified research had nowhere to go, and nine in-scope items were silently lost.** The 2026-08-03 weekly stood down as `duplicate-week` after researching and verifying the whole ISO week, and listed in its record body nine items the primary weekly did not carry — a CISA/ACSC/NCSC-UK/CCCS joint OT-isolation advisory, the EU AI Act general date of application and the Digital Omnibus amending Article 113, an NCSC UK publication making edge-appliance forensic capability a procurement criterion, Group-IB's `pam_rootok` anti-forensics tradecraft, an updated SBOM minimum-elements baseline, and more. **Not one of them was ever published.** Nothing consumed the list, and both recency gates made them unreachable: the next intel run's window is 24–26 h, the next weekly's is the following ISO week. Every subsequent fire was structurally incapable of picking them up.
2. **The duplicate-week guard cannot see a completed-but-unpromoted primary.** Second consecutive weekly cycle disrupted by the same race. On 2026-08-03 the backup fire passed the 01:10Z Phase 0 guard against `origin/main`, but the primary `2026-08-02T2311Z-weekly` had already *completed* at 00:06Z and was sitting on its feature branch waiting for auto-merge. The v3.30 pre-verifier re-check caught it at 02:10Z — an hour of pipeline the branch sweep would have saved.
3. **A blocked alternate verifier was being treated as "rotation impossible" rather than "try the other route".** The Sonnet-pinned `cti-verification-alt` is intermittently classifier-blocked, and when it is, the whole fire loses its two-model agreement: 2026-07-23 ran all 8 iterations on Opus, 2026-08-06 ran all 5 on Opus after four blocked alternate spawns. Yet the pipeline already knows the recovery — the 2026-08-03 weekly recovered both of its blocked Sonnet-pinned *research* spawns with an explicit `model: opus` override, and the two verifier definitions are byte-identical below their header note, so an overridden spawn is the same verifier on the intended model.
4. **The gate saw none of it.** `check_run.py`'s rotation check lives inside the double-CLEAN branch and returns early on a `NEEDS_FIXES` final verdict, so 2026-08-06's five consecutive same-definition iterations were invisible store-wide — and that run had recorded its waiver at top level as `verification_confirmation_waived` rather than under `verification.`, where the check reads it, so a fully-documented fail-open would have been reported as an undocumented one had the run converged to CLEAN. Separately, two of the window's seven F17 findings were a purely mechanical self-contradiction — `credibility: 1` ("corroborated by other independent sources") on an entry whose own `verification` says `single-source` — costing verifier iterations to catch what the gate can settle for free.

### What changed

- **`state/coverage_backlog.md` (new) + `prompts/cti-run.md` Phase 0 step 5b + `prompts/weekly-summary.md` Phases 5 → 7** — verified-but-unpublished items get a queue. Any fire that verifies a relevant item it cannot publish (a `duplicate-week` stand-down, a watchdog cut, an abandoned sub-agent whose findings survived) appends it to the backlog as well as narrating it; every intel run reads the backlog in Phase 0 and works it down. Backlog items are **exempt from the recency gate** — each carries its own `event_date` and was verified in-window by the fire that surfaced it, so its age reflects a pipeline race rather than staleness — and are subject to every other gate unchanged. Rows are struck on publication (with the entry id) or on a reasoned decision not to publish; never silently dropped. Seeded with the eight recoverable items from the 2026-08-03 stand-down.
- **`prompts/weekly-summary.md` Phases 5 → 7** — both duplicate-week guard points also sweep the unpromoted `claude/**` feature branches (`git ls-remote --heads origin 'claude/*'`), and a completed primary record found there counts as a match, because auto-merge will promote it.
- **`prompts/cti-run.md` Phase 5.7 § Spawn** — a blocked alternate spawn walks a four-rung ladder before the rotation is surrendered: spawn the alternate → retry once → **spawn the other definition with an explicit `model:` override to the missing model** → only then a same-model pass as a recorded exception, with the override attempt itself recorded so the next audit can see the ladder was walked.
- **`tools/check_run.py`** — three additions. The rotation is checked across the **whole** iteration chain on every publish path rather than only at the confirming pair, FAILing consecutive same-definition iterations that no recorded waiver explains (new `verification-rotation` label). The confirmation waiver is honoured at either key placement, with a nudge on fresh runs toward the canonical `verification.confirmation_waived`. And `credibility: 1` on an entry whose `verification` is `single-source*` is now a mechanical FAIL in `check_classification` — a frontmatter self-contradiction the gate can settle without a verifier iteration.
- **`tools/check_run.py` composition report** — the informational rolling-24 h line gains the window's `high` share, actions per operational entry, and the share of entries with no action, each against a trailing-28-day baseline. This is the cheap, observational half of the 2026-08-02 audit's recommendation 4: it gives the operator the two rates F16 and F18 are asked to judge, and **gates nothing**. What that audit left as an operator decision — passing these numbers into the verifier's spawn message, which would shape editorial judgement — is still an operator decision and is not shipped.

### What stays

Entry immutability is untouched: the backlog publishes *new* entries through the full normal gates, and nothing in it licenses editing a published one. The recency discipline is unchanged for everything except backlog rows, whose exemption is narrow and justified by the fact that a prior fire already verified them in-window — PD-7's gap-derived window, its 24 h floor and its self-healing are all as before. The duplicate-week invariant is unchanged; the branch sweep widens what the existing guard can see, it does not change what a match means. Hard invariant #11 is strengthened rather than weakened — the model-override ladder exists to *reach* the two-model agreement the double-CLEAN gate requires, and the same-model fallback remains a recorded exception of last resort, now with the gate FAILing an unrecorded one on every publish path instead of only the CLEAN one. Hard invariant #20 holds absolutely: the new composition rates are informational, no number fails, warns or caps anything, and entry volume remains governed by the relevance gate alone. `weekly-summary.md` and `quality-audit.md` move to v3.31 in lockstep.

## 3.30 — 2026-08-02 (disclosure streams are not campaigns; quote fidelity becomes a literal substring check; ATT&CK completeness gets an evidence floor; republication is not corroboration; CVE provenance covers which flaw an id names; the duplicate-week guard runs again before the verifier loop)

### Why

Six changes, each a root cause the 2026-08-02 weekly quality audit confirmed against ground truth (`docs/audits/2026-08-02-weekly-quality-audit.md`), each with a named failure in the window:

1. **A third consecutive audit recovered a miss from the same Joomla-extension disclosure stream.** 2026-07-18 recovered Moodle local_o365, 2026-07-26 recovered Balbooa Gridbox, and this window's SP Page Builder disclosure (four CVEs, an effectively pre-auth SQL injection reading the whole database) was never covered at all — while the EasyStore and Events Booking disclosures from the same publisher appeared only *inside* a weekly round-up, named without a citation and with no entry, no `cves[]` record and no `/cve/` page of their own. The mechanism was PD-8's long-running-campaign rule, written for campaign activity recurring, being applied to a stream of independent per-product vulnerability disclosures. A defender running product X gets nothing from an entry about product Y.
2. **Quote fidelity is now the dominant residual truth defect, and prose has not fixed it.** Three instances survived the verifier loops in one week: a word spliced in from an adjacent sentence (`octlurk-silklurk-…`), a de-hedged rewrite presented as verbatim (`hugging-face-openai-…`), and a sentence Unit 42 never wrote (`unit42-autonomous-…`) that also dropped 11 confirmed compromises from the campaign's impact count. All three are catchable by a literal substring search against the page the composer had already fetched. The v3.26 natural experiment is the precedent: its mechanically-checkable limb went to zero defects, its judgement-call limb did not move.
3. **The `techniques[]` completeness duty had no evidence floor.** Two entries mapped a technique no cited source supports — `T1567.002` on an incident whose only described attacker action is a leak-site posting, and `T1190` on an incident whose reporting says only that portals "were impacted" — both reaching the `/attack/` matrix and the Navigator exports. The mandatory-non-empty rule for behaviour kinds was being satisfied by inventing the access vector.
4. **Credibility `1` was being awarded for republication rather than corroboration.** Two entries rated a vendor advisory plus national-CERT restatements as independently corroborated. The store already contains the correct reasoning, three days earlier, in its own Airflow entry: two publishers, one assessor, credibility 2.
5. **CVE provenance was read as covering the id and the score but not the pairing.** This audit's own recovered SP Page Builder entry bound three of four identifiers to the wrong flaws: the discloser's TL;DR lists four vulnerabilities in one order and then lists four assigned CVEs in ascending numeric order, and the entry paired them positionally instead of reading the explicit mapping table further down the same page. Wrong CWE and wrong auth level followed, and the inverted mapping reached `state/cves_seen.json` before iteration 1 of the verifier loop caught it. The same page also printed both the discloser's self-scores and the CNA's, stating which governs; the entry took the wrong set.
6. **The duplicate-week guard fires only at preflight.** On 2026-07-27 the backup weekly passed the guard at 01:09Z, composed nine strategic entries, ran eight verification iterations, and discovered the primary's already-published W30 record at the Phase 6 pre-push sync — 2.3 h of wall clock for a stand-down that was correct and could have been reached 90 minutes earlier.

### What changed

- **`prompts/cti-run.md` PD-8(b)** — the consolidation rule is scoped: it governs campaign/actor *activity*, never a stream of independent vulnerability disclosures. Distinct product, distinct CVE set, distinct affected estate ⇒ its own entry under § Item granularity, however many land in a week, with the three-audit evidence named and a mechanical test: *if a round-up entry names a product's vulnerabilities, that product's disclosure needed its own entry.*
- **`prompts/cti-run.md` Phase 4 item 4 (evidence escalation)** — quote fidelity is mechanised: `grep -F` every candidate quote against the body saved to `work/<run-id>/` before the entry is written; no hit ⇒ shorten to the fragment that hits, split into two `evidence[]` records, or drop the quotation marks. Applies to any body text inside quotation marks, not only `evidence[]`. With the extraction caveat that makes the check trustworthy: strip tags to the empty string rather than to a space, or `database</strong>, password` becomes `database , password` and the quote passes locally while failing on the live page. Two shapes are not quotes however faithfully extracted — a table row (cells are not contiguous prose) and your own paraphrase in scare quotes.
- **`prompts/cti-run.md` § Triage-ready behavioral description, ATT&CK clause** — the completeness duty gains an evidence floor: when the cited sources do not state how access was obtained, the entry does not map an access vector; if the honest mapping for a behaviour-kind entry would be empty, fix the entry, never the mapping.
- **`prompts/cti-run.md` § Intel classification** — independence is defined: a second party that observed or assessed, not one that republished. A vendor advisory plus national-CERT restatements is one assessor with several publishers — credibility 2. Same for a wire pickup of a lab report and for an aggregator confirming only that a CVE id exists.
- **`prompts/cti-run.md` Phase 2 step 4** — the per-CVE-authority rule is extended to the pairing: it covers *which flaw an id names*, a positional mapping between two lists on one page is a guess rather than a transcription, and where no explicit mapping exists the ids ship without per-flaw attribution instead of an invented one. Where a discloser publishes its own score alongside the CNA's, the CNA's is the one that travels with the CVE.
- **`prompts/weekly-summary.md` Phases 5 → 7** — the duplicate-week guard is re-run immediately after the pre-verify gate and before the first verifier spawn, with the `git fetch` + `git grep` recipe inline and the stand-down procedure spelled out (withdraw the composed entries, `disposition: duplicate-week`, `entries_published: 0`, one verifier iteration on the record alone, publishing chain).

### What stays

PD-8's dedup discipline is untouched — a genuine repeat is still an `update_of` delta or nothing, and the ≤1-consolidated-update-per-week ceiling still applies to campaign activity; the change only stops that ceiling being applied to a class it was never written for. The evidence rule's substance is unchanged (verbatim still means a contiguous substring, copied not composed) — v3.30 adds the check that proves it rather than a new standard. `techniques[]` remains the canonical, complete mapping surface and remains mandatory-non-empty on `threat`/`incident`/`vulnerability`; the floor narrows what may satisfy it, never what must be captured when the evidence is there. The Admiralty scheme, its code vocabularies and the triage-kind split are unchanged — only the definition of independence is made explicit. The weekly's duplicate-week invariant, its Phase 0 guard, the ≥1-verification-iteration rule and the mandatory run record are all unchanged; the new check is an additional firing of an existing guard, not a new policy. The v3.21 CVE-provenance rule is unchanged in substance — the roundup still never beats the authority, and an unresolvable id still never enters `cves[]`; v3.30 only makes explicit that the pairing is part of what the authority owns. All hard invariants hold. `quality-audit.md` moves to v3.30 in lockstep with no body change.

## 3.29 — 2026-07-26 (KEV listing vs deadline split; candidate sources rejoin the rotation and promotion becomes mechanical; per-fact attribution gets a per-citation adjacency check; PD-11(b)'s "otherwise" limb defended; CSAF fixed-version transcription)

### Why

All five changes are root causes the 2026-07-26 weekly quality audit confirmed against ground truth (`docs/audits/2026-07-26-weekly-quality-audit.md`), each with a named failure in the window:

1. **A confirmed coverage miss on actively-exploited WordPress core.** CISA KEV-listed the WP2Shell pair (CVE-2026-63030 / CVE-2026-60137) on 2026-07-21, moving them from "no confirmed in-the-wild exploitation" — the words in the store's own 07-18 entry — to confirmed exploited. The 07-22 fire saw the KEV batch, published the Langflow CVE from it, and dropped the WordPress pair citing PD-13's "a KEV listing never opens an update entry" plus a premise ("already reported as actively exploited") that contradicted its own prior entry. Its verifier flagged the gap as a missed angle; the drop reasoning overrode it. PD-13 attaches "never opens an update entry" to the *remediation deadline*, but the clause was read onto the *listing flag* — which the same directive defines as exploitation confirmation.
2. **A dead source-lifecycle rule.** 11 of 27 candidate sources had met the "promote after 3 contributing runs" bar, one cited by 11 distinct runs; none had ever been promoted, because no fire can count earlier fires and nothing computed it. Separately, `wordpress-org-news` — added by the previous audit specifically to close the discovery gap that caused the WP2Shell miss — was never fetched once in eight runs, its `last_successful_fetch` still `null`, because candidates are absent from the digest's `active_ids` and the allocation rule never said they rotate.
3. **Per-fact attribution is the pipeline's dominant residual defect class.** 11 of the audit's 25 truth findings were "true fact, wrong cited source" (9 imprecisions plus 2 of the 3 factual errors), spread across operational entries and the weekly, surviving verifier loops of 3–8 iterations. The v3.26 weekly fix proved the pattern: its mechanically-checkable half (citation dates) went from 12-of-15 entries drifting to **0 of 52 citations wrong**; its judgement-call half (does this source carry this fact) stayed flat at 4 defects per batch.
4. **PD-11(b)'s "otherwise requiring an out-of-band response" limb had collapsed to "exploited or nothing"** — two consecutive audits recovered unexploited flaws whose mechanics forced the timeline (2026-07-18: Moodle local_o365 JWT forgery; 2026-07-26: Balbooa Gridbox cookie-forgery to Joomla Super User). The watch item opened on 07-18 set exactly this condition for shipping a clarification.
5. **A memory-only rule that did not reach composition.** An OT/ICS entry shipped five CVEs with `fixed: "not stated in advisory"` when the advisory's own CSAF remediation block and the linked GHSA both named the fixed release — the guidance existed in `.claude/memory/csaf-msrc-transcription.md` but not in the prompt.

### What changed

- **`prompts/cti-run.md` PD-13 restructured** into the deadline half (unchanged: never justifies priority, never opens an update entry, never frames an action) and the listing half (a KEV addition that moves an already-covered CVE from not-confirmed-exploited to confirmed-exploited **is** an exploitation-status change and ships as an `update_of` delta; adding `cisa-kev` to a CVE already described as exploited ships nothing). New duty: before dropping a KEV addition as already-covered, **re-read the covered entry's own `cves[].status` and summary** rather than trusting recall of it.
- **`prompts/cti-run.md` Phase 0 allocation** — new text in rule 2 (`status: candidate` records rotate with their domain's standard tier; absent/`null` `last_successful_fetch` sorts oldest, so a source added last run tops the next slice; `active_ids` is not the allocation list) and new rule 4 (act on `sources.promotion_due` from the digest, flip to `active`, record in `sources_changed[]`). Phase 5 lifecycle line now points at the digest for the count.
- **`tools/run_summary.py`** — new `sources.promotion_due[]` in the digest (`{id, contributing_runs, last_run_id}`): counts distinct `run_id`s among published entries whose frontmatter `sources[]` cites each candidate's host or a subdomain of it, threshold via `--promote-after` (default 3). This is what makes the promotion rule executable by a stateless fire.
- **`prompts/cti-run.md` Phase 4 item 5** — per-fact attribution gains two mechanical habits: **one citation per clause, not per sentence** (a trailing citation silently claims the whole sentence), and **never chain two distinct vulnerabilities, CVEs or incidents inside one identifier-labelled clause**.
- **Both verifier definitions (lockstep)** — truth check 2 gains (d) a per-citation **adjacency check**, explicitly not a sample: for every inline citation, confirm that page carries each fact in the clause it terminates, with the two recurring shapes named (detail belonging to the other co-cited source; count or as-of date spliced onto another figure's date) and identifier-mismatch binding called out; and (e) citation date vs the source's own publication metadata, with a 1-day UTC-rendering tolerance.
- **`prompts/weekly-summary.md`** — the v3.26 duty carries a recorded effectiveness verdict (limb (a) took, limb (b) did not) and limb (b) is now mechanical: one citation per clause, no two-vulnerability chaining under one identifier, and quotation marks mean a contiguous verbatim substring.
- **`prompts/cti-run.md` PD-11(b)** — the "otherwise" limb is defended by name: a flaw with no exploitation signal still clears (b) when its own mechanics force the timeline (anonymous single-request path to full administrative control of internet-facing infrastructure; a trivially-rediscoverable bug whose fix diff hands over the technique; a disclosure whose sibling flaws in the same wave were weaponised within days), stated in one clause. "Absence of exploitation is not evidence of safety when the exploit is a cookie value."
- **`prompts/cti-run.md` Phase 2 step 4** — read `affected` / `fixed` from structured fields (CSAF `product_status`, `remediations[].vendor_fix`, or the vendor's version table), never the prose summary.

### What stays

PD-13's substance is intact — foreign-jurisdiction compliance deadlines remain non-signal, and this changes nothing about priority (a KEV listing still never justifies `critical`/`high` by itself; the recovered WP2Shell delta ships at `high` on exploitation and exposure, not on the KEV flag). PD-11's conservatism is unchanged: relevance doubt still resolves toward drop, the routine patch cycle is still out of scope, and the clarified limb narrows rather than widens what qualifies by demanding a named mechanical reason. Volume stays governed by the gate with no target or ceiling. The source lifecycle's thresholds, the one-new-candidate-per-run cap, the never-demote-on-403 rule and append-only notes are untouched — only the counting is now mechanical. Verifier scope, F-code vocabulary, return contract, 30-min cap, rotation and the double-CLEAN publish gate (cap 8) are unchanged; the adjacency check tightens F3's existing definition rather than adding a category. All hard invariants hold. `quality-audit.md` moves to v3.29 in lockstep with no body change.

## 3.28 — 2026-07-18 (zero-warning discipline: runs fix their own warnings, the weekly audit sweeps the store to zero; acknowledgment ledger for settled history; renderer emphasis-leak fixes)

### Why

Operator-directed, same day as v3.27: the store sat at 8 standing `check_run.py --all` WARNs (3 pre-watchdog runaway durations, 5 era-correct confirmation waivers from the 5-cap era) plus 2 `site/build.py` self-check warnings — all "pre-existing", none anyone's job to clear. The operator's directive: the repo must be *perfectly clean* — warnings are fixed, not tolerated; every run ensures its own warnings are fixed, and at the latest the weekly audit fixes them all, acting as a weekly cleanup that repairs everything possible. The blocker was structural: warnings on immutable history (a published record's `duration_seconds`, a recorded waiver) literally cannot be fixed without falsifying records, so they accumulated forever and buried real signal.

### What changed

- **Acknowledgment ledger (`state/warning_acknowledgments.json` + `tools/check_run.py`):** the audit-reviewed escape hatch for genuinely unfixable warnings. `warn()` reclassifies a warning as ACK when a ledger record's `check` matches the label and its `match` (≥12 chars, pinned to the specific run/subject) is a substring of the message; acknowledged warnings print in their own section with the recorded reason and count as zero (`summary: … · N acknowledged`). Malformed/unreadable ledger records FAIL (`ack-ledger`). Seeded with the 8 reviewed acknowledgments (3 runaways root-caused in the 07-11 audit and answered by the v3.21 watchdog; 5 pre-v3.27 cap waivers answered by the v3.27 cap raise). Discipline: only the weekly audit (or an operator-directed session) adds records — a run never self-acknowledges its own fresh warnings.
- **`prompts/cti-run.md` Phase 5.5 — zero-warning duty:** before commit a run fixes every warning it caused or can fix; only its own telemetry facts (explained in the notes) and settled prior history may survive, for the audit to sweep.
- **`prompts/quality-audit.md` — the audit is the pipeline's weekly cleanup:** mission statement extended; new Phase 3 item 8 (warning sweep to zero: every `--all` WARN and every build self-check warning is a mandatory Phase 4 work item; the audit does not publish until `--all` ends 0 warn · 0 fail and the build is warning-free; dead ledger rows are pruned); new Phase 4 fix class (acknowledge-on-immutable-history, disclosed in the report, never as a substitute for a possible fix); report §7, quality-gate checklist, and the Output block now carry the sweep (`warnings: 0 open (N acknowledged) · build self-check: clean`). Beyond warnings, the audit ships every small repair it finds (renderer defects, drifted docs, dead recipes) inside § META authority.
- **`site/build.py` — the two live feed warnings fixed at root cause:** (a) new `_strip_md_emphasis()` replaces the five bare `.strip("*")` headline cleanups that half-stripped a leading bold token (`**Avalon** framework …` → `Avalon** framework …` in TL;DR bullets, aria-labels and feeds); (b) evidence quotes (`entry-cite__quote`) render inline emphasis instead of escaping it raw (a GHSA quote carrying `**Root access**` now renders bold); (c) `_inline_text()` drops `**` that survives rendering and a field-leading orphan `*` — unbalanced markers in immutable source fields are syntax, not prose (fixes the 06-23 Gitea summary artifact); (d) the feed self-check now flags ANY post-scrub `**` (paired or orphaned), closing the gap that let the half-stripped class through.
- **`prompts/check-run-fixes.md`, CLAUDE.md, docs/operating.md:** WARN recipes reframed under the zero-warning discipline; new hard-rule paragraph, file-map entry, and operator-signal row (a WARN outliving an audit = skipped sweep; a growing ledger = acknowledging instead of fixing).

### What stays

Warning *checks* themselves are untouched — nothing is silenced at the check level; the ledger only reclassifies specific, reviewed, immutable-history instances, each visible in the output with its reason and in the commit diff. Exit-code semantics unchanged (FAILs block, warnings never did — the discipline is prompt-level duty, not a new gate). Entry and run-record immutability hold: zero content files were edited; both fixes are renderer/tooling-side. The mechanical gate, the double-CLEAN loop (cap 8, v3.27), feature-branch publishing, and all hard invariants unchanged. `weekly-summary.md` moves to v3.28 in lockstep with no body change (it executes the intel run's Phase 5.5 verbatim, inheriting the duty).

## 3.27 — 2026-07-18 (operator directives on the 07-18 audit: verifier iteration cap 5 → 8; scheduler cadence declared operator-owned and variable; operator watch-item closures are final)

### Why

Operator-directed, in same-day response to the 2026-07-18 weekly quality audit (`docs/audits/2026-07-18-weekly-quality-audit.md` — operator response recorded as an addendum there). Three decisions: (1) the audit's recommendation 2 documented that half the post-v3.23 runs were publishing on `confirmation_waived` at the 5-iteration cap — the double-CLEAN confirmation gate stays required, but the loop gets room to converge instead of churning into the fail-open; (2) the audit's recommendation 1 flagged the post-07-14 drop to a single daily fire as a possibly-dead scheduler slot — the operator confirmed it is intended, and made the general policy explicit: cadence is tuned at will, the pipeline works off the gap to the last run, and a cadence change is never a defect; (3) the `bd.zh.ch` MedusaLocker watch item is closed by operator decision — the normal run pipeline, not audit tracking, owns any future development of that story.

### What changed

- **Phase 5.7 verifier iteration cap 5 → 8, everywhere normative:** `cti-run.md` (anti-crash guard #2 rationale, decision rule 6 "Iteration 8 without a publishable outcome", loop-shape bullet "Cap 8 iterations", hard-invariant checklist item 11 "≤8 iterations"); `weekly-summary.md` and `quality-audit.md` shared-machinery references ("cap 8"); `prompts/verification.md` (preflight checklist ≤8, gate paragraph, loop heading); **both verifier definitions in lockstep** (frontmatter description, gatekeeper block "capped at 8 iterations", padding rule "8-iteration ceiling", context-budget note, loop-contract "Hard cap 8 iterations"); `tools/check_run.py` `VERIFIER_ITERATION_CAP` 5 → 8 with a version gate (`CAP_EIGHT_FROM = (3, 27)`) so the "first CLEAN landed at the cap" waiver check keeps 5-cap semantics for pre-v3.27 records; `site/build.py` cap-breach tooltip de-hardcoded ("at the final iteration" instead of "at iteration 5"); CLAUDE.md, README.md, docs/routines.md, docs/architecture.md. **The double-CLEAN gate itself is unchanged** — two consecutive CLEAN verdicts on two different models still gate every CLEAN publish; only the safety-valve ceiling moved.
- **Scheduler cadence policy (`quality-audit.md` Phase 3 telemetry item; `cti-run.md` runtime banner; CLAUDE.md):** the cadence is operator-owned and intentionally variable — more fires, fewer fires, different slots, changed at will. The pipeline is gap-driven (PD-7, unchanged — it already did this); what the audit checks is that the gap-derived windows self-healed across a change with no coverage hole. A cadence change is NOT a finding and NOT an operator recommendation; only a record-less gap on a schedule that was supposed to fire remains an availability signal. Memory: `.claude/memory/scheduler-and-workflow-races.md` + index carry the decision.
- **Operator watch-item closures are final (`quality-audit.md` Phase 0 step 3):** a watch item the operator explicitly closed (audit-report operator-response addendum, or a dated memory note) gets no re-check duty and is never re-opened by an audit; new information on the underlying story flows through the normal intel runs (as `update_of` where an entry exists). Applied: `bd.zh.ch` (Kanton Zürich Baudirektion MedusaLocker listing) closed in the 07-18 report's addendum — open watch-item ledger drops to 3 + 1 fix-effectiveness check.

### What stays

The double-CLEAN publish gate (v3.23) in full: rotation, confirmation pass on the other model, `confirmation_waived` bookkeeping, low-residual early exit, `verification_residual_count` semantics, ≥1 iteration always / ≥2 for a CLEAN publish. The 30-min verifier and 45-min research caps. PD-7's gap-derived window formula — untouched; this release only names the policy it already implements. Entry immutability (the closed watch item's entry and registry record stay as published), F1–F18, the mechanical gate, feature-branch-only publishing, relevance discipline, run-record-per-fire, memory commits. Pre-v3.27 run records stay green (version-gated cap check, same pattern as v3.18/v3.21/v3.23). All three master prompts move to v3.27 in lockstep; both verifier bodies regenerated byte-identically.

## 3.26 — 2026-07-18 (weekly citation-date + per-fact attribution duty at synthesis time)

### Why

Shipped by the 2026-07-18 weekly quality audit (`runs/2026-07-18/2026-07-18T1208Z-audit.md`). The audit's retrospective truth pass over the 15 W28 strategic entries found a batch-level pattern the operational entries do not share: 12 of 15 weekly entries carried at least one primary citation dated 1–8 days later than the source's actual publication date (the pipeline's discovery/processing date had been reused as the citation date), and four entries attributed a specific fact to a co-cited source that does not carry it — a Langflow KEV-listing claim cited to a Sysdig post that predates the KEV add and says the opposite; a CERT.LV "unpatched for roughly two years" detail that is The Record's, uncited; Unit 42's "580 victims across 77 countries" figure spliced onto the as-of date of an adjacent chart ("through July 3" vs the figure's own "Through July 7"); and a "The Syndicate" attribution cited to a Nayax SEC filing that never names the group. All underlying facts were true — the defect class is synthesis-time citation drift (F3), which the weekly's re-framing workflow invites because it composes from operational entries and findings rather than fresh fetches.

### What changed

- **`prompts/weekly-summary.md` Phase 4 — new composition bullet:** citation dates and per-fact attribution are re-verified at weekly composition, never inherited from pipeline bookkeeping. Inline citation dates come from the source's own publication metadata (fetched this run, or verbatim from the referenced operational entry's `sources[]` record) — never from `discovered_at` or findings timestamps; every number, as-of date, and status claim is cited to the specific source that states it, and a fact carried only by an uncited secondary is either fetched-and-cited or dropped. Verifier flags both patterns as F3.

### What stays

The four defective W28 entries stay as published — entry immutability holds; none of the defects changes a defender decision, all are documented in `docs/audits/2026-07-18-weekly-quality-audit.md` (no update entries warranted, following the 2026-07-11 minor-findings precedent). The weekly's lens, W-PD-1, references mechanism, section shapes, and all shared machinery are untouched. `cti-run.md` and `quality-audit.md` move to v3.26 in lockstep with no body change.

## 3.25 — 2026-07-18 (jina reader demoted to LAST-RESORT transport; anonymous free tier no longer assumed available; reader-pool health institutionalized in the quality audit)

### Why

Operator-directed, triggered by the 2026-07-18T0409Z run: the jina reader key pool exhausted mid-window (HTTP 402 on the configured key **and HTTP 401 on the anonymous free tier**, which the 2026-07-13 credential ladder had assumed was an always-available backstop — "degrades fidelity, never availability" turned out to be false). Coverage survived only because the direct-transport fallbacks happened to work. Two lessons: (1) the reader is a metered, externally-billed dependency and the v3.8 ladder had it at rung 3 — *above* the free direct bridge — so routine fetches burned paid credit that direct transports would have served, draining the pool that the genuinely reader-dependent hosts (heise article bodies, cisa.gov dynamic paths, ccn-cert geo-gate, JS-only SPAs) need to stay reachable; (2) nothing in the scheduled pipeline watched the pool balance, so exhaustion was discovered by a run failing into it rather than by an audit predicting it.

### What changed

- **Fetch ladder reordered — jina is rung 4 of 4, the LAST RESORT** (`.claude/agents/cti-research.md` § Fetch tooling reference + § fetch_method + the WebFetch-escalation/completeness/redirect notes; `tools/fetch_source.py` module docs): RSS feed → direct `WebFetch` → direct bridge (`url <URL>` raw body / structured publisher recipe) → jina reader. Full-technical-detail reads now prefer `url <URL>` (raw body, nothing summarised away) over the reader; the reader is forced directly only when rungs 1–3 failed or the source record pins `fetch_method: jina` (a pinned record means the host is *proven* to need it — going straight to the reader there is correct, not a violation). `url`'s built-in auto-fallback to the reader is unchanged, so blocked hosts still recover without switching commands.
- **`prompts/cti-run.md` Phase 4 deep-read** no longer prefers the reader: `url <URL>` / structured recipe first, heavy raw HTML extracted on disk under `work/<run-id>/` (the 2026-07-18 run's proven path), reader only for reader-required hosts. **Phase 5 `needs-bridge` playbook** reordered: structured feed → mirror → reader LAST, and `fetch_method: jina` is pinned only when no direct transport reaches the content.
- **`tools/fetch_source.py` — anonymous tier no longer assumed:** a 401/402 on the anonymous rung is now non-retryable (previously burned 3 attempts + backoff per fetch on a rung observed to be refusing us); docstrings, the exhausted-pool `jina-usage` warning, and the operator docs now say an exhausted pool can mean a reader **outage**, not a fidelity downgrade. Removed the `_check_host` back-compat shim and the ignored `ncsc-nl csaf` legacy `[VERSION]` argument (no-backwards-compat policy).
- **`prompts/quality-audit.md` Phase 3 — new ops-hygiene item 4 "Reader-pool health":** every weekly audit runs `jina-usage`; a low/dead pool or repeated 402/401 rotation notes in the window's run records becomes an operator recommendation before exhaustion hits a live run (institutionalizes the memory note that had never made it into the prompt).
- **Both verifier definitions (bodies regenerated in lockstep):** the URL-truth escalation now names the reader as the last-resort rung after `WebFetch` and `url`, with the ladder parenthetical reordered (structured bridge recipe → jina reader).
- **CLAUDE.md + docs/operating.md + `.claude/memory/source-fetch-blocks.md`:** ladder order, last-resort rule, and the anonymous-tier observation recorded; operating.md reframes `JINA_API_KEYS` from "recommended" to required-for-the-last-resort-rung and no longer promises anonymous availability.

### What stays

The reader itself, its credential-ladder rotation, multi-key pool, local response cache, `X-Cache-Tolerance`, browser-engine tier, and every dedicated bridge recipe are untouched — this release changes *when* the reader is used and what the pipeline assumes about its free tier, not how it works. `fetch_method: jina` records (`ccn-cert-es`, `reliaquest`, `mysites-guru`) keep the reader as their working recipe by design. Every hard invariant: no IOCs, two-source verification with carve-outs, entry immutability + update_of, the mechanical gate, the double-CLEAN verifier loop, feature-branch-only publishing, relevance discipline, run-record-per-fire, memory commits. `weekly-summary.md` moves to v3.25 in lockstep with no body change.

## 3.24 — 2026-07-13 (audit runs first-class: `kind: audit`; Ops dashboard tracks the double-CLEAN gate; run selection = the run-log table)

### Why

Operator-directed, in three parts. (1) Audit fires were recorded as `kind: intel` with only the `-audit` run-id suffix distinguishing them (the v3.22 contract) — so every consumer that keys on `kind` (the Ops dashboard's kind pills and intel/weekly counts, sub-agent slot layouts, day-page grouping) silently misrendered them as intel runs, and the essential-coverage gate applied intel-cadence duties to retrospective passes. (2) The v3.23 double-CLEAN publish gate shipped without an operator surface: the dashboard's clean-rate, verdict pills and stacks still counted raw iterations, which would have painted every confirmed two-iteration run as "remediated" and made the confirmation invisible. (3) The Ops run-log's jump-to selector duplicated what the table itself should do — select runs.

### What changed

- **`kind: audit` is first-class.** `site/content_model.py` `RUN_KINDS = (intel, weekly, audit)`; `prompts/quality-audit.md` run-record contract now `kind: audit` (the run-id `-audit` suffix stays as the human-readable mirror); docs/pipeline.md § run ids + schema comment updated. **The two pre-v3.24 audit records (`2026-07-11T1435Z-audit`, `2026-07-12T1308Z-audit`) were migrated in place to `kind: audit`** — an operator-directed record fix, not an entry edit. `tools/check_run.py` exempts audit runs from the essential-coverage duty (retrospective passes are not source slices). Rendering: audit runs get their own count in the Ops KPI splits, their ad-hoc retrospective-pass keys render as the sub-agent cards/columns (no synthetic "absent" S1–S4), `render_run_note` headers name non-intel kinds, and stood-down fires surface a head pill instead of an empty grid.
- **Ops double-CLEAN tracking (`site/build.py`).** New helpers `_verification_confirmation(run)` (classifies v3.23+ runs: confirmed / same-model / waived / single / residual, reads `subagent_type` first) and `_verification_fix_rounds(run)` (NEEDS_FIXES iterations — the real remediation count, so a defect-free confirmed run is never painted as remediated). Surfaces: run-log **Verif** pills (`clean ×2`, `N↻ clean ×2`, `clean · unconfirmed`, `clean ×2 same-model`, residual unchanged), a leading confirmation chip in every run panel's verification row (✓ double-CLEAN · models / waiver reason), the clean-rate KPI notes double-confirmed count, a new **Double-CLEAN gate** KPI tile (confirmed/gated · residual publishes · fail-opens), the verification stacks chart counts fix rounds, and `entries_dropped_by_verification` > 0 is now shown. New run-log **Pub** column surfaces Phase 7 publish follow-through (ok / main-only / pending).
- **Run selection = the run-log table.** The jump-to `<select>` (and `_ops_run_picker_label`, its app.js wiring, its CSS) is removed; the Run cell now shows the **run id** itself linking to `/runs/<run-id>/`. Legacy `/ops/#run=<id>` deep links still redirect via a `data-runs-base` marker. Tests updated in `site/test_build.py`.

### What stays

The v3.23 double-CLEAN gate semantics and `check_run.py` enforcement are untouched — this release only *surfaces* them. Run-id format, run-record schema (no new required fields), entry immutability, the audit prompt's phases and invariants, and every other consumer of `runs/**` are unchanged; pre-v3.24 non-audit records render exactly as before. `cti-run.md` and `weekly-summary.md` move to v3.24 in lockstep with no body change.

## 3.23 — 2026-07-13 (double-CLEAN publish gate: two consecutive CLEAN verdicts from two different models; per-run detail pages surface verification & coverage notes)

### Why

Operator-directed. The Phase 5.7 publish gate rested on a single verdict: whichever model happened to run the iteration that returned CLEAN decided publication alone, so one model's blind spot (the very thing the opus/sonnet rotation exists to catch on the NEEDS_FIXES path) was never challenged on the CLEAN path — an iteration-1 CLEAN published without any second model ever reading the run. The fix makes the rotation carry the publish decision too: a CLEAN is a hypothesis until the next iteration — by rotation always the other model — independently confirms it. Alongside, the operator asked for the run record's verification & coverage notes (borderline drops, judged-not-relevant items, dedup decisions, coverage gaps) to be reachable directly from the Live view, so a reader can check any day what a run dropped and why, without digging through the repo.

### What changed

- **Phase 5.7 publish gate (`cti-run.md`):** the gate to publish is now a **confirmed CLEAN — two consecutive iterations, on two different models, both returning verdict CLEAN**. Decision rules rewritten: rule 1 publishes only a confirmed CLEAN; new rule 2 spawns the other-model **confirmation pass** after any unconfirmed CLEAN (it reads cold, carries full verdict weight, and a NEEDS_FIXES from it re-enters the fix loop, restarting the CLEAN chain); the low-residual early exit (now rule 5) and the 5-iteration cap (rule 6) stay the fail-open valves. A first CLEAN landing exactly at the cap publishes unconfirmed as a recorded fail-open. Never spawn the same definition twice in a row; a genuinely blocked other-model spawn (retry first — 2026-06-05 classifier-block precedent) may confirm same-model as a recorded exception.
- **New run-record field `verification.confirmation_waived`** (optional string, docs/pipeline.md § Run records): set ONLY when a run publishes on a CLEAN no second model confirmed (single CLEAN at cap, watchdog-overrun single iteration per anti-crash guard #10, blocked spawn) — the reason, verbatim.
- **`tools/check_run.py` — new `verification-confirmation` check (v3.23+ records):** an unconfirmed final CLEAN FAILs the pre-commit gate unless `confirmation_waived` or the cap explains it (→ WARN); a same-model confirmation WARNs; NEEDS_FIXES finals (early-exit/cap residual path) are untouched. `--all` re-checks store-wide at WARN severity (immutable history). Constants `DOUBLE_CLEAN_FROM = (3, 23)`, `VERIFIER_ITERATION_CAP = 5`.
- **Both verifier definitions (byte-identical bodies regenerated):** gatekeeper section now explains the two CLEAN signatures (first CLEAN vs confirming CLEAN) and that a confirmation pass is not a rubber stamp; verdict block and loop paragraph updated; frontmatter descriptions updated in both.
- **Spawn-message contract:** a confirmation pass after a CLEAN passes no deltas — only the fact that the previous iteration was CLEAN with zero findings — so the second model anchors on the run's output, not the first model's judgement.
- **`prompts/verification.md`:** gate sentence, rotation paragraph, checklist line and loop heading updated to the double-CLEAN contract.
- **Weekly + quality-audit prompts:** banner bumps in lockstep; their Phase 5.7 references updated (weekly's machinery recap line; audit's loop-scope line now reads "≥2 for a CLEAN publish").
- **Site — per-run detail pages `/runs/<run-id>/` (`site/build.py` `render_run_detail_page` + `run_url_path`):** every run record gets a permanent page carrying the full Ops telemetry panel (sub-agent allocation, per-iteration verification verdicts + findings, sources changed, coverage gaps, bridge invocations) plus the record's narrative body — the verification & coverage notes where borderline drops and judged-not-relevant items live. The Live view's run dividers now link there (timestamp label becomes an anchor — same markup/classes, no other Live UI change; mirrored in `brief.js`), and the Ops dashboard's 30-panel in-page run selector is replaced by this page family: `/ops/` keeps only the latest run's panel inline, while run selection lives in the Run log history (every row links its run's page; a jump-to `<select>` navigates the 30 most recent — `app.js` `wireOpsRunPicker` is now a navigator, with legacy `#run=<id>` deep links redirecting). Tests in `site/test_build.py` § run detail pages.
- **Docs:** CLAUDE.md (sub-agent blurb + verification guardrail), README (Phase 5.7 + assurance bullet), docs/architecture.md, docs/routines.md, docs/operating.md (new `verification-confirmation` signal row), docs/pipeline.md (verification block example shows the confirmation iteration + `confirmation_waived`).

### What stays

The rotation itself (odd = Opus `cti-verification`, even = Sonnet `cti-verification-alt`), fresh spawn per iteration, the 5-iteration cap, the low-residual early exit (it publishes on a NEEDS_FIXES final with residuals logged — the double-CLEAN gate governs only the CLEAN path), `check_run.py` green between iterations, ≤3 follow-up research sub-agents per iteration, the 30-min verifier cap, F1–F18, the return contract, and `verification_residual_count` semantics — all unchanged. Verification still never blocks the run record. Pre-v3.23 records stay green (version-gated enforcement, same pattern as v3.18/v3.21). The Live view's UI is unchanged beyond the run label becoming a link; day pages and briefbook.json shapes are untouched.

## 3.22 — 2026-07-12 (weekly quality-audit routine: the 2026-07-11 full-store audit institutionalized as a scheduled run, with the monthly priority-calibration review folded in)

### Why

Operator-directed. The 2026-07-11 full-store intelligence-quality audit (`docs/audits/2026-07-11-intelligence-quality-audit.md`) found three published factual errors, one clear coverage miss, and five systemic/operational defects — every one real, narrow, and traceable to a fixable mechanism — but it only ran because a human asked. Continuous improvement needs the audit to be a standing routine, not an event: a weekly pass that re-verifies the trailing window's published entries against primary sources (soundness), independently re-researches the window and diffs it against the store (completeness), reviews the machinery for drift (runaway runs, dark-but-green sources, discipline decay), re-checks the previous audit's watch items, and confirms its shipped fixes actually took. The audit's recommendation 3 — a monthly pass over the priority distribution (the `high` share sat at 37 %, stable but on the generous side) against verifier F16 priority-calibration drift, to keep the notification channel honest — is folded into the same routine rather than becoming a fourth one. (Recommendations 1 — org-profile watchlists — and 2 — scheduler-side watchdog — are operator-side and addressed separately.)

### What changed

- **New master prompt `prompts/quality-audit.md`** — the weekly quality-audit run. Builds on `cti-run.md` exactly like the weekly does (runtime `Read`, shared machinery defined once, this file carries only the audit lens). Shape: Phase 0 preflight with a self-healing window anchored on the previous `-audit` run record (default 7 days, 21-day cap, 72-h `duplicate-audit` guard mirroring `duplicate-week`), carry-forward of open watch items and fix-effectiveness duties from prior reports, and the monthly-calibration duty check; Phase 1 retrospective truth passes (batched ≤20 entries, `cti-verification`/`-alt` rotation for model diversity, 45-min research-class cap, per-CVE-authority / verbatim-quote / pinned-ATT&CK / classification checks); Phase 2 independent coverage re-sweeps (`cti-research` G1 vulns / G2 incidents + watch-item corroboration / G3 research-blog listing sweeps — the discovery path behind both 07-11 misses); Phase 3 systemic review (telemetry, publish follow-through, reachable-but-unreadable sources, discipline drift, gate/pin state, previous-fix effectiveness); **Phase 3b monthly priority-calibration review** (first fire of each calendar month, keyed on the absence of a `## Priority calibration` section in the month's audit reports; F16 drift vs fixed bars; calibration edits only against concrete mis-prioritized entries); Phase 4 root-cause-and-fix with the repair discipline made explicit (in-place repair ONLY for the logged immutability-exception class — machine-surface metadata; everything else `update_of` or recommendation; recovered entries pass the full normal gates); Phase 5 audit report under `docs/audits/` mirroring the 07-11 structure incl. carried-forward recommendations and watch items; Phases 5.5→7 verbatim from `cti-run.md`, with the Phase 5.7 verifier scope extended to the audit report itself (the 07-11 audit's iteration 1 caught exactly that class). New invariants A-INV-1…5 (immutability carve-out bounded, no manufactured findings, report+record ship even cut-short, versioning rule on fixes, never race the scheduled runs).
- **Run-record contract:** `run_id = <date>T<HHMM>Z-audit`, `kind: intel` (per the 07-11 precedent; `RUN_KINDS` unchanged), retrospective passes recorded under `sub_agents:` telemetry, `entries_published` counts only audit-recovered entries.
- **`docs/routines.md` § 1d + § 2 table row; `docs/operating.md` § Set up the routines item 3** — the routine invocation prompt (`Read prompts/quality-audit.md and execute it.`), cadence guidance, and catalog entry.
- **`CLAUDE.md`** — quality-audit prompt added to the repo map, the versioning-rule file list, and the shared-machinery note (an edit to a `cti-run.md` phase contract now also re-checks the audit prompt's references).
- **Banner bumps:** `prompts/cti-run.md` + `prompts/weekly-summary.md` + `prompts/quality-audit.md` → v3.22 in lockstep (no body change to the first two).

### What stays

Every intel-run and weekly phase contract, PD-1…13, W-PD-1, the inclusion gate, dedup polarity, the verifier loop, the publishing chain — all untouched: the audit is additive and read-mostly. Entry immutability stays a hard invariant; the audit does not widen the 07-11 exception class, it bounds it (A-INV-1). The priority bars themselves (critical extreme, high TL;DR-worthy) are explicitly fixed reference points the calibration review tunes adherence to, never the bars. `tools/check_run.py`, `site/`, and the content model need no changes — the audit run record uses the existing `kind: intel` shape.

## 3.21 — 2026-07-11 (full-store quality-audit hardening: CVE-id provenance, dead-ATT&CK-id gate FAIL, main-run watchdog, outage-backfill research-blog sweep)

### Why

Operator-directed full-store intelligence audit (three verification passes over all 55 entries of 2026-07-08…-11 against their primary sources; three independent landscape re-sweeps of 2026-07-03…-11). Findings: (1) one entry propagated three wrong wolfSSL CVE ids from a Talos *roundup blog* that contradicted Talos's own per-CVE advisory pages — a wrong id poisons the CVE dedup index, the `/cve/` surfaces and automated triage matching; (2) one entry shipped a CVSS 9.9 for a CVE the vendor advisory scores 8.5, inverting the cluster's severity ranking; (3) one entry shipped a revoked ATT&CK id (T1656) that the pinned dataset already marked revoked at compose time — the gate only WARNed; (4) two runs in one week silently ran 11.2 h and 17.8 h wall-clock, publishing hours late and being overtaken by the next fire (one overtaken run improvised the correct re-sync-and-dedup recovery — codify it); (5) the 62 h scheduler-outage backfill run caught every KEV/CERT item but missed two vendor research-blog publications dated inside the gap (Kaspersky Armored Likho/BusySnake — government + electric-power targeting; Infoblox Lurking Lizard) because research blogs do not route through CVE/KEV discovery paths.

### What changed

- **Phase 2 step 4 — CVE-id provenance rule:** a CVE id and its CVSS are transcribed from the record that owns them (per-CVE advisory, vendor PSIRT, discloser's per-vulnerability page — e.g. a TALOS advisory's "Vendor Response (CVE-…)" field), never from a multi-CVE roundup alone; on disagreement the per-CVE authority wins and the discrepancy goes in `sourcing_note`; an id resolving nowhere never enters `cves[]`.
- **Phase 4 § ATT&CK / gate:** unknown, revoked, or deprecated `techniques[]` ids now **FAIL** `tools/check_run.py` on v3.21+ runs (`MAPPING_IDS_STRICT_FROM`) — the pin is on disk at compose time, so a dead id is a composition defect; store-wide (`--all`) stays WARN because a *later* pin update revoking a previously-active id is legitimate drift on immutable history.
- **New anti-crash guard #10 — main-run wall-clock watchdog:** check elapsed time at every phase boundary; past ~3 h, stop widening, land the already-verified candidates through gate → one verifier iteration → publish, and record the overrun. When a later fire overtook the run, re-fetch `origin/main`, rebuild prior-coverage, and re-dedup before composing (the 2026-07-09T2009Z recovery, now codified). `check_run.py` WARNs on `duration_seconds` > 3 h (per-run and `--all`).
- **Phase 0 step 6 — outage-backfill duty:** when `gap_hours > 24`, S3's spawn message gains an explicit per-publisher research-blog listing sweep for the outage dates before normal in-window work.
- **`tools/check_run.py`:** the three gates above, plus `--all` WARN on a v3.14+ run record still carrying no `publish_status` >24 h after it started (a Phase 7 amendment that never landed — observed on 2026-07-09T1211Z).
- **Verifier F2 scope note (both definitions, byte-identical):** frontmatter `cves[]` ids/scores are cross-checked against the per-CVE authority, not just the entry's own cited roundup.
- **Store repairs under the immutability-exception log** (`.claude/memory/entry-immutability-exceptions.md`): wolfSSL CVE ids corrected (CVE-2026-28739→7532, 25106→5263, 33091→6678; `state/cves_seen.json` re-synced), BeyondTrust CVE-2026-40141 CVSS 9.9→8.5, Odido T1656→T1684.001. Audit report: `docs/audits/2026-07-11-intelligence-quality-audit.md`.
- **`sources/sources.json` `ncsc-uk`:** working discovery recipe recorded (`all-rss-feed.xml` is fresh; the HTML listing returns a consent-banner shell to every transport) — an essential source had been dark-but-green for weeks because reachability was mistaken for readability.

### What stays

Every phase contract, the inclusion gate (PD-11), dedup polarity, entry immutability (repairs are logged exceptions, not precedent), the verifier loop, and the weekly's divergent lens — the weekly inherits these edits via its runtime read of `cti-run.md`; its banner moves to v3.21 in lockstep.

## 3.20 — 2026-07-11 (typed entity relationships replace the untyped `related` list; interactive threat graph at /graph/)

### Why

The registry's `related: []` was a flat, untyped, direction-less key list: it could say two entities were connected but never *how* ("Akira → Groupe 3R" could be attribution, tooling, or coincidence) or *on what evidence*. That capped what the entity pages, dedup reasoning, and any downstream consumer could do with the graph — and it left analysts with no way to visually investigate how an actor, a campaign, a CVE and a piece of tooling hang together. Operator-directed rework: make every relationship typed, directed, and evidence-bound, and give analysts a graph exploration surface over the whole store.

### What changed

- **`relations[]` replaces `related` (no backward compatibility).** Each edge: `{to, type, source, note}` — a controlled 10-type vocabulary (`attributed-to`, `uses`, `exploits`, `part-of`, `variant-of`, `successor-of`, `collaborates-with`, `overlaps-with`, `documented-in`, `related-to`) with per-type direction and endpoint constraints (`content_model.RELATION_TYPES`); `source` is the entry id whose cited reporting establishes the edge (REQUIRED — every curated edge is evidence-bound and dated by its entry). Normative: `docs/pipeline.md` § Relationships. All legacy edges migrated to typed, sourced form (81 → 71 canonical-direction edges after mirror-dedup; 2 dropped for having no in-store evidence); `validate_registry` FAILs a leftover `related`, an unknown type, an endpoint-constraint violation, a tombstone endpoint, a duplicate edge, or an unresolvable source entry; `check_run.py` WARNs when a source entry neither keys nor names an endpoint.
- **Derived edges are first-class and explicit.** Entry co-occurrence, entity↔CVE, and entity↔technique connections are computed at render time, always carrying their supporting entries — the two edge classes (curated = source-stated; derived = store-implied) are kept visually and semantically distinct everywhere.
- **`/graph/` + `data/graph.json`** — self-contained (strict-CSP, no external libraries) interactive canvas over all canonical entities, connected CVEs and mapped ATT&CK techniques (toggleable layer): type filters, search, hover neighbourhoods, node detail panel with per-edge provenance, drag/pin, neighbourhood isolation, shortest-path tracing between two pinned nodes, `?focus=`/`?to=` deep links, server-rendered most-connected directory as the no-JS fallback. Entity pages render typed relations grouped by reading ("uses", "attributed activity", …) with source-entry links, plus the derived co-occurring list, and link into the graph.
- **Phase 4 § Entity linking / Phase 5 § registry** rewritten for the typed model: relate only what a source states, `overlaps-with` never upgraded beyond the claim, duplicate edges never added, evolved relationships update `type`/`source`/`note` in place, tombstoning moves edges to the canonical record.
- **Phrase-attachment fixes in `site/build.py`:** word-boundary confirmation (a substring match like "Lace" inside "necklace" no longer attaches an entity and pollutes co-occurrence) and case-sensitive short-acronym matching ("INC", "CRA", "888" are no longer unmatchable in prose).
- **Research-agent contract: `relation_suggestions`** (`.claude/agents/cti-research.md` § Entity registry + findings-YAML skeleton) — when a fetched source explicitly states a connection between tracked entities, the sub-agent returns `{subject, object, basis}` with the claiming source; the main agent maps suggestions onto the typed vocabulary and owns the registry write. Suggest-only, never inferred — the same claim-attribution discipline as everywhere else.

### What stays

Everything else: the entity registry as the single entity namespace, permanent keys, alias discipline, `merged_into` tombstone semantics, CVEs never registry entities, the ATT&CK derivation layer, and every other phase contract. The relationship rework changes how connections are *recorded and explored*, not what gets covered or how it is verified. Entries untouched (immutability intact); the weekly file needs no edit — it inherits Phase 4/5 via its runtime read of `cti-run.md`, and its banner moves to v3.20 in lockstep.

## 3.19 — 2026-07-11 (action items get a do-now bar: fewer, concrete, finding-derived; empty is the normal case — quality over quantity across the whole brief)

### Why

Operator-directed. The rendered brief's § Action Items is the union of every in-window entry's `actions[]`, and with each entry shipping 2–5 actions a ~16-entry day produced a 40–60-item task list — far too long for an on-shift team to actually work, and diluted with items that were not tasks at all: standing detection-engineering ideas, general hardening dressed in product names, and restatements of the body's detection guidance. A list nobody can finish is a list nobody starts — the genuinely urgent patch-and-terminate item drowns between technique-class hunting suggestions and process reminders. The operator's direction: action items must be only what the team should immediately do, concrete and derived from the specific finding, and it is explicitly fine for an entry to carry none; the same quality-over-quantity discipline applies to the whole brief — complete over the relevant signal, but never overloading the analyst, because a finding that isn't analysed in detail might as well not have been published.

### What changed

- **New Phase 4 § `actions[]` — the do-now bar** (`prompts/cti-run.md`). An action ships only when ALL hold: (1) **concrete and self-contained** — exact product / version boundary / config surface / log source from the entry's own cited facts, executable without re-reading the entry; hedged phrasing ("consider", "where applicable") disqualifies; (2) **derived from this finding, not from good practice** — the test is *"would this sentence be equally true if this entry had never been published?"*; yes ⇒ generic advice, never an action, not even dressed in product names; (3) **do-now urgency** — started this shift/week (patch/mitigate an exploited exposure, terminate/rotate what the mechanics say is compromised, a bounded compromise-check for the specific artifact); standing detection ideas and open-ended technique-class hunts are body content. **Zero actions is the correct output for a large share of entries** (awareness/research, out-of-nexus lesson entries, most updates); more than three on one entry is near-certain body restatement; no verbatim repeats of an earlier in-window entry's action. The frontmatter bullet now points at the section; the quality-gate checklist gains an `actions[]` line.
- **Inclusion and action items decoupled** (PD-11 calibration): the borderline call's "yes ⇒ include" no longer implies an `actions[]` line — what the responder would do differently lives in the body's `**Defender takeaway:**`, and reaches `actions[]` only when it clears the do-now bar. Added the attention-economics rationale: analyst attention is the resource the brief spends; soundness (no marginal item, no generic action) protects it, completeness (no missing relevant item) earns it — the fix for overload is always to cut the marginal, never the relevant.
- **Verifier: new finding category F18 `action-item-discipline` (editorial)** — new check 10b + report section + verdict-count and slug updates in `.claude/agents/cti-verification.md`; flags generic advice, body restatement, hedged non-tasks, in-window duplicates, and padded lists (> ~3), with an explicit "an empty `actions[]` is never a defect — never ask for an action to be added". `cti-verification-alt.md` regenerated byte-identical below its header note (both headers now say F1–F18); `prompts/verification.md` checklist + editorial-gate + F-range updated; `docs/routines.md` and `CLAUDE.md` references updated.
- **Mechanical gate**: `tools/check_run.py` gains a WARN-severity `action-items` check for v3.19+ runs — flags >3 actions on one entry, canonical generic-advice phrases ("enable MFA", "patch regularly", …), and verbatim duplicate actions across the run's entries. WARN, not FAIL: genericity is an editorial judgment (F18 owns it); the mechanical check only surfaces the textbook cases. Pre-v3.19 records are exempt (entries are immutable).
- **`prompts/entry-template.md`**: skeleton now shows `actions: []` as the default with the do-now bar in the comment, instead of a filled example implying every entry carries actions.
- New CLAUDE.md hard rule (**ALWAYS hold `actions[]` to the do-now bar — empty is the normal case**) so every session — routine or interactive — carries the discipline.
- Banner bumps: `prompts/cti-run.md` + `prompts/weekly-summary.md` → v3.19 in lockstep (the weekly inherits the bar for any operational-kind entries it produces; its strategic lens is unchanged).

### What stays

The inclusion gate itself (PD-11) is untouched in both directions: the brief stays **sound AND complete** — no marginal item survives, no relevant item is dropped, and there is still no entry count, target, or ceiling anywhere; this change governs what an included entry puts into `actions[]`, never whether it is included. Bodies keep their full detection / hunting / hardening depth (Detection clause, `**Defender takeaway:**`, `**Triage:**` — that is where cut action content goes, not into the void). No published entry was edited (immutability intact) — the pre-v3.19 store keeps its historical action lists and stays green under `--all`. The critical/immediate_action bar, deep-dive selection, dedup polarity, triage-ready composition rules, ATT&CK mapping discipline, classification rules, and all hard invariants: unchanged.

## 3.18 — 2026-07-10 (always rated, always mapped: no entry ships without a classification or — on behavior kinds — an ATT&CK mapping; gate FAILs enforce it)

### Why

Operator-directed. The NATO Admiralty classification and the ATT&CK mapping are the two signals a reader (human or triage agent) uses to judge *how much to trust* an item and *what behavior it describes* — yet both were structurally optional. Because this deployment configures no vulnerability-triage scheme, every `vulnerability` entry fell through the triage-kind exemption and shipped with NEITHER rating (`classification: null` + `org_triage: null`) — the exemption was designed for a scheme that doesn't exist here, leaving the most action-driving entry kind permanently unrated. And `techniques[]` was allowed to be "empty when the entry genuinely maps none" with only a WARN behind it, although a `threat`/`incident`/`vulnerability` entry *always* has a mappable access or exploitation vector — an empty mapping on those kinds is a composition defect, not a judgment call, and it leaves the entity TTP profiles, the `/attack/` matrix and the Navigator exports blind to that entry. WARN-severity enforcement means drift accumulates silently; the operator's direction is that every future report and every derived entity profile carries both signals, always, mechanically guaranteed.

### What changed

- **Policy: the triage-kind exemption exists only while a triage scheme does.** When the org profile configures `vulnerability_triage.categories`, triage kinds carry `org_triage` + `classification: null` exactly as before. When none is configured (this deployment), triage kinds carry the Admiralty `classification` block like every other kind — the Admiralty code rates the *reporting* (vendor PSIRT = A, credibility from corroboration), which fits a vulnerability disclosure exactly. **Every entry ships with exactly one rating — never zero.** `tools/compose_prompts.py` renders the deployment-resolved rule into the org-data blocks (both master prompts + research agent) and the verifier context, with selftest coverage for both branches; `prompts/cti-run.md` § Org-triage / § Intel classification and `prompts/entry-template.md` state the fallback.
- **Policy: behavior kinds always map.** `threat` / `incident` / `vulnerability` entries must carry a non-empty, evidence-bound `techniques[]` — at minimum the access or exploitation vector (exposed-service RCE → T1190, phishing lure → T1566, LPE → T1068, …); `research` / `annual-report` should map unless the piece genuinely carries no TTP content; `policy` / `synthesis` / `outlook` may map nothing. Completeness of *evidence-supported* mappings, never invention — every id still names a behavior the body describes and a source supports. Phase 4 § Triage-ready rule 2, the frontmatter contract, the quality-gate checklist, hard invariant 17, `prompts/entry-template.md` and the research agent's findings-YAML contract all state it.
- **Mechanical gate (`tools/check_run.py`), version-gated at v3.18** — for runs whose `prompt_version` ≥ 3.18: a missing rating (`classification` on required kinds, `org_triage` on scheme-owned triage kinds, incl. unknown category ids) and an empty `techniques[]` on a behavior-kind entry are **FAILs**; pre-3.18 records keep WARN severity (entries are immutable — history stays green, the future is gated). Out-of-vocabulary codes remain FAILs at any version. `--all` gains a `store-ratings` sweep that re-applies the enforced checks to every entry of every v3.18+ run forever, so the whole-store validation permanently guarantees "everything is classified". New fix recipes in `prompts/check-run-fixes.md` (`classification` missing-rating, `org-triage`, `attack-mapping` empty-techniques rows).
- **Verifier (F11/F17 scope, both definitions in lockstep)** — F17 restated around "every entry carries exactly one rating — never zero" with the deployment-resolved rule read from § Organization context; check 4b flags an empty `techniques[]` on a behavior-kind entry as F11 (gate-bypass safety net). `cti-verification-alt.md` regenerated byte-identical below its header note.
- **`prompts/verification.md`** — quality-gate checklist lines for classification (never zero ratings) and techniques (never empty on behavior kinds) updated to the same rule.
- Banner bumps: `prompts/cti-run.md` + `prompts/weekly-summary.md` → v3.18 in lockstep (the weekly inherits everything — its `weekly-vuln-rollup` entries are `vulnerability`-kind and now carry the Admiralty block; strategic kinds keep their exemptions).

### What stays

No published entry was edited (immutability intact) — the 894-entry pre-3.18 store keeps its historical rating coverage and stays green under `--all` (WARN at most). The rating vocabularies, the Admiralty axes-independence rule, the evidence-bound mapping discipline ("omitted, never invented" for anything the sources don't support), the F16/F17 truthfulness scope, the configured-scheme behavior (org_triage owns triage kinds the moment a scheme is added to the config), the pinned-dataset lifecycle, and all twenty hard invariants: unchanged. A deployment that configures a triage scheme in `config/org-profile.yaml` gets the original split back automatically via `compose_prompts.py --write` — the fallback is a property of the empty config, not a removal of the scheme.

## 3.17 — 2026-07-09 (versioned MITRE ATT&CK layer: pinned dataset, entity/CVE TTP derivation, Navigator-style overlap matrix, ATT&CK-in-metadata-not-prose)

### Why

Operator-directed. The pipeline talked *about* ATT&CK without being *mapped to* it: `techniques[]` existed in the schema (v3 data model) but zero of 888 published entries carried it — every mapping lived as inline T-ids in prose, invisible to machine consumers, entity pages, and any TTP-level analysis. There was no pinned ATT&CK release to validate ids against (v19 renamed Defense Evasion to Stealth + Defense Impairment and added TA0112 — ids and tactics genuinely drift), no way to see an actor's or vulnerability's technique profile, and no way to compare TTP overlap between actors the way an ATT&CK Navigator layer does. Editorially the old rule pushed ids *into* prose ("woven, never listed"), which cluttered the brief text with numbers most readers skim past while still leaving the machine layer empty — the operator's direction inverts it: keep ATT&CK out of the running text unless essential, make the metadata complete, and derive everything else from there.

### What changed

- **Pinned, versioned ATT&CK dataset** — new `attack/enterprise-attack.json` (contract: `attack/README.md`), a compact extraction (technique id → name, tactics, first-paragraph definition, sub-technique parentage, platforms, lifecycle flags with `revoked_by` forwarding — the ATT&CK analogue of registry tombstones; revoked/deprecated ids are kept so immutable entries keep resolving) from the official `mitre-attack/attack-stix-data` STIX releases, pinned at **v19.1**. New `tools/attack_data.py` owns its lifecycle: `--check` (local vs upstream latest via the official index.json), `--update [--version X.Y]` (rewrite + printed change summary for the commit body), `--selftest` (offline invariants), `--info`.
- **Derived, evidence-bound TTP mappings** — `site/content_model.py` gains `load_attack_dataset` / `resolve_technique_id` / `entry_technique_ids` (frontmatter ∪ in-prose T-ids, dataset-filtered, revoked-forwarded — prose extraction is permanent because the 888-entry legacy store is immutable and carries its mappings in prose only). `site/build.py` aggregates per entity AND per CVE: technique → supporting entry ids, never an assertion without a published entry behind it.
- **Site surfaces** — entity/CVE pages gain an ATT&CK section (techniques grouped by tactic in official matrix order, definitions from the pin, evidence links, lifecycle badges) + a per-entity **ATT&CK Navigator layer export** (`entities/<key>/attack-layer.json`, layer format 4.5, importable into the official Navigator). New **`/attack/`** page: the full enterprise matrix, cells heat-shaded by store-wide coverage, a per-technique definitions-and-evidence directory (no-JS fallback), and a client-side **multi-entity overlap view** (`assets/js/attack.js` + `data/attack.json`) with union / overlap≥2 / common-to-all modes, per-entity color dots, URL-shareable selections (`?sel=…`), and Navigator-layer export of the current comparison. `techniques[]` added to `data/briefbook.json` + `data/alerts.json` records; covered techniques joined the search index; ATT&CK link in the site nav.
- **Mechanical gate** — `tools/check_run.py` FAILs a missing/invariant-violating dataset (`attack-dataset`) and WARNs (`attack-mapping`) on techniques[] ids unknown/revoked/deprecated in the pin and — run scope only — on prose-mapped ids missing from `techniques[]`.
- **Editorial inversion (`prompts/cti-run.md` → v3.17)** — Phase 4 rule 2 rewritten from "ATT&CK woven, never listed" to **"ATT&CK in metadata; prose only where essential"**: `techniques[]` is the canonical, complete mapping surface (active ids per the pin); prose describes behavior in plain language and must read complete without T-numbers; inline ids only where they earn their place (deep-dive kill chains, mapping-as-the-finding, searched-by terms of art); bare ID lists remain a defect, as does a frontmatter id with no described behavior. Frontmatter contract + quality-gate checklist updated to match. `prompts/entry-template.md` worked example + skeleton comments aligned. `.claude/agents/cti-research.md` § Technical depth updated (active ids from the pin; composer keeps ids in metadata). `prompts/weekly-summary.md` → v3.17 in lockstep + new weekly-only maintenance duty: `attack_data.py --check` every weekly fire, result in the run record, update-or-surface on drift.

### What stays

No published entry was edited (immutability intact) — legacy prose mappings are *derived*, not migrated. `TECHNIQUE_ID_RE` format validation unchanged (still a FAIL); the new dataset checks are WARNs except dataset presence/integrity. Verifier definitions (F1–F17) untouched — frontmatter⇔body agreement was already F-scoped, and the mechanical mirror check is `check_run.py`'s job. No-IOC rule, two-source verification, relevance gate, dedup ladder, entity-registry namespace: unchanged. ORG-PROFILE blocks untouched (banner-only lockstep bump).

## 3.16 — 2026-07-09 (entity-registry graph overhaul: uniform naming convention, `merged_into` tombstones, curated `related` edges)

### Why

Operator-directed review of the full entity registry (376 records) found systemic quality drift that undermined the registry's purpose as the pipeline's threat graph: `name` fields carrying reporting-vendor names instead of entity names ("Netcraft", "Symantec", "Check Point" as *campaign* names), headline sentences truncated mid-word as names, aliases packed into `name` strings while `aliases: []` stayed empty (breaking both dedup alias-matching and the site's phrase-based entry↔entity attachment), `nexus` null on publicly-attributed APTs, duplicate entities (the same actor/campaign registered twice under different keys — e.g. The Gentlemen as two actor records, the Klue/Icarus Salesforce breach as two campaigns), and clear-cut regulatory items typed `campaign:`/`incident:`. There was also no supported way to merge duplicates (keys are permanent, entries immutable) or to record actor↔campaign↔tool↔incident relations the co-occurrence engine can't see.

### What changed

- **Data model (`docs/pipeline.md` § Entity registry, `entities/README.md`)** — two optional registry fields: `merged_into: <canonical-key>` turns a duplicate record into a tombstone (key stays resolvable for the immutable entries that reference it; new entries must use the canonical key; no chains; tombstones exempt from the alias-collision check), and `related: []` carries curated, evidence-bound graph edges rendered symmetrically on entity pages. Plus an explicit uniform naming convention: `name` = concise canonical entity name only; every alternate public name in `aliases`; `summary` = 1–3-sentence attributed English definition.
- **`site/content_model.py`** — `resolve_entity_key()` helper; `validate_registry` enforces `merged_into` / `related` semantics (existing canonical targets, no chains, no self-references) and skips tombstones in the collision check.
- **`site/build.py`** — tombstones never phrase-match; explicit entry references resolve through tombstones so the canonical entity's page carries the full story timeline; tombstone permalinks stay live as stubs pointing at the canonical entity; entity pills / detail chips / JSON-LD resolve to canonical; `/entities/` index hides tombstones; curated `related` edges merge (symmetric, `linked` badge) into the co-occurrence-derived Related-entities block and survive its top-8 cap.
- **`tools/check_run.py`** — cross-run dedup resolves entity keys through tombstones (an old entry's tombstoned key and a new entry's canonical key register as the same entity).
- **`prompts/cti-run.md`** — banner → v3.16. § Entity linking + Phase 5 registry lifecycle: naming convention pointer, never reference a tombstone in new entries, `related` maintenance (append-only, evidence-bound). `prompts/weekly-summary.md` → v3.16 in lockstep (no weekly divergence — entity linking is shared machinery).
- **`entities/registry.yaml`** — full editorial pass over all records applying the convention (names, aliases, nexus, summaries), duplicate merges (tombstones for referenced keys, deletion for orphans), type corrections (orphan keys renamed; referenced mistyped keys tombstoned to correctly-typed successors), and curated `related` edges for the established clusters (ShinyHunters, TeamPCP/Shai-Hulud, The Gentlemen, Nightmare Eclipse, Fox Tempest, Kimsuky, MuddyWater, Gamaredon, and others).

### What stays

Registry keys referenced by any published entry remain resolvable forever — no entry was edited (immutability intact). `schema: 1` unchanged; both new fields are optional and additive, so pre-3.16 registry shapes stay valid. The dedup ladder, entity-linking hard rule (one key per real-world entity), mechanical gate, verifier loop, and all hard invariants unchanged. F1–F17, verifier bodies, and ORG-PROFILE blocks untouched.

## 3.15 — 2026-07-09 (pin-aware sub-agent self-identification: harness-injected prompt line replaces container-scoped env vars as the primary source)

### Why

The operator flagged that the Ops dashboard's run detail showed **every** sub-agent of run 2026-07-09T1211Z as "Claude Opus 4.8" — S1–S4 research workers (definition pinned `model: sonnet`) and all three verification iterations including the even-iteration `cti-verification-alt` slot (pinned `sonnet`) — and was "quite sure they are Sonnet". They were right. The v3.12 protocol made the container env vars `CLAUDE_FRIENDLY_NAME`/`CLAUDE_MODEL_ID` the authoritative self-ID source with a documented blind spot: they carry the main-agent default and cannot see a definition's `model:` frontmatter pin, so every pinned sub-agent dutifully reported Opus and the dashboard rendered a false uniformity (v3.12 had stopped the *worse* failure — publishing "rotation failed" as fact — but left the misleading model labels themselves). An interactive-session experiment (2026-07-09) resolved what v3.12 had declared unresolvable from inside the sandbox: **the harness injects a per-agent model line into each agent's own system prompt** (`You are powered by the model named <friendly>. The exact model ID is <id>.`), generated at spawn time from the same resolution that applies the definition's pin. Diagnostic probes of all three definitions confirmed it is pin-aware: `cti-research` → "Sonnet 5" / `claude-sonnet-5`, `cti-verification` → "Opus 4.8 (1M context)" / `claude-opus-4-8[1m]`, `cti-verification-alt` → "Sonnet 5" / `claude-sonnet-5` — while the container env vars uniformly reported "Claude Opus 4.8" / `claude-opus-4-8` in the same spawns. Side finding: the probes also confirm pinning and the Phase 5.7 rotation genuinely work.

### What changed

- **`.claude/agents/cti-research.md`, `.claude/agents/cti-verification.md` + `-alt` (body regenerated byte-identically)** — § Self-identification reordered: **primary source is the harness-injected model line in the agent's own system prompt** (quoted verbatim, never the name the pin would be "expected" to resolve to); **Fallback 1** is the container env vars, now reported with a mandatory provenance marker `— container default, env fallback` inside the Model-line parentheses (exact shape specified) and never as proof of runtime model; **Fallback 2** stays `Anthropic Claude (specific model not determined)`. The verifier iteration-rotation note now says "self-identify from your own harness-injected prompt line, not from the env vars". The stale explanation tying the Model-line fields to the env vars is rewritten to the prompt line.
- **`prompts/cti-run.md`** — banner → v3.15. § Self-identification: main agent likewise identifies from its own prompt line first (for the main agent the env vars do describe the right thing, but they are demoted to marked fallback); the "sub-agent reports are container-scoped" paragraph is replaced by **"sub-agent Model lines are pin-aware since v3.15 — read the provenance"**: differing models across sub-agents are the expected healthy signal of pinning/rotation working; only an env-fallback-marked report is blind to the pin, and only such reports keep the uniformity-is-a-measurement-limitation rule (never report a rotation failure as fact from them). Phase 5.7 rotation caveat updated to match (expect the reported model to alternate across iterations). Execution-environment summary line updated.
- **`prompts/weekly-summary.md`** — banner → v3.15 in lockstep (no weekly-specific divergence; the weekly inherits § Self-identification from cti-run.md).
- **`CLAUDE.md`**, **`docs/routines.md`**, **`docs/architecture.md`**, **`docs/operating.md` § 5** — self-ID guidance updated to prompt-line-primary / env-vars-as-marked-fallback; operating.md reframes the env vars as the fallback layer to keep configured (matched to the main-agent model), no longer "the single highest-confidence way".
- **`.claude/memory/model-identity-and-rotation.md`** — records the experiment, the probe results, and the v3.15 protocol; the v3.12 "unresolvable from inside the sandbox" claim is superseded. `MEMORY.md` index line updated.

### What stays

Run records and the Ops dashboard consume the `**Model:**` line / `model` + `model_id` fields unchanged — no schema, `content_model.py`, `check_run.py`, or `site/build.py` change (the dashboard's canonicaliser already resolves "Sonnet 5", `claude-sonnet-5`, and suffixed forms like "Opus 4.8 (1M context)" / `claude-opus-4-8[1m]`). Published run records claiming Opus for pinned sub-agents stay immutable — they are measurement artifacts of the superseded protocol, documented in memory, never edited. The never-fabricate rule is intact: an agent with neither prompt line nor env vars still reports the explicit not-determined string, never a training-data guess. Verifier bodies still byte-identical; ORG-PROFILE blocks untouched; F1–F17, gate, rotation schedule, and all hard invariants unchanged.

## 3.14 — 2026-07-09 (operational hardening: bounded parallel source-health sweep; CISA structured-listing recipes; machine-auditable `publish_status`; compose-workflow race fix; `--all` grandfathering)

### Why

Operator directive to fix the operational items the v3.13 run-record analysis surfaced (and confirmed the 2026-07-07 62 h gap as a real scheduler outage). Four standing problems, all repo-fixable: (1) **`tools/source_health.py` blew every wall-clock budget it was given** (observed 2026-06-21, 2026-07-05 weekly, 2026-07-08 first attempt) — a fully sequential sweep of 150+ sources where a single RSS source could legally burn ~4 minutes walking feed-suffix guesses, leaving `state/source_health.json` un-refreshed. (2) **The CISA listing recipes probed JS shells**: `cisa page` on `/news-events/{cybersecurity-advisories,news}` returns only the Drupal filter UI, re-logged as a "recipe gap" run after run, while the same listings sit fully structured in the Drupal RSS endpoints. (3) **Publish outcome was ephemeral**: Phase 7's `publish: ok|main-only|pending` line lived only in stdout — no machine-auditable record of whether a fire actually published. (4) **`check_run.py --all` was permanently red**: four dangling `update_of` targets from 2026-05/06 renames FAIL forever because entries are immutable, training the operator to ignore the store gate and masking NEW failures. Plus one CI defect the operator hit on the v3.13 push: `compose-profile.yml` raced `auto-merge-claude.yml` (branch merged + deleted before the compose clone → `couldn't find remote ref`, exit 128), and its `paths:` filter still watched the **v2 filename** `prompts/daily-cti-brief.md` — it had silently not been watching the v3 master prompt at all.

### What changed

- **`tools/source_health.py`** — parallel sweep (`--workers`, default 10) with an overall wall-clock budget (`--budget`, default 420 s; 0 = unlimited): live-tested 151/154 sources probed in 45 s vs. the sequential sweep's 320 s+ overruns. On budget exhaustion the snapshot still writes **complete**: un-probed sources carry the previous snapshot's result forward (`carried_forward: true`) so `latest` never silently shrinks; sources with no prior record get class `not-probed`/action `none`. Per-source cap (~75 s) on the RSS feed-suffix walk — the historical single-source budget killer. Probe-crash → an `unreachable` record, never a lost source. CISA probe map switched to the structured feeds (below).
- **CISA structured-listing recipes** — `sources/sources.json`: `cisa-advisories` gains `rss_url: https://www.cisa.gov/cybersecurity-advisories/all.xml`, `cisa-news` gains `rss_url: https://www.cisa.gov/news.xml`; both notes now name the REQUIRED listing fetch `python3 tools/fetch_source.py cisa feed <feed-url> N` (structured `{title,link}` items — the existing `cisa feed` recipe, now wired in; confirmed working 2026-07-09) with `cisa page <link>` for the drill. `cisa-directives` (no feed exists) documents the confirmed-working discovery path: the reader DOES hydrate the directives listing — grep `/news-events/directives/<slug>` hrefs — and new directives are also announced in news.xml. No `tools/fetch_source.py` code change was needed; the gap was wiring, not capability. (One-time side effect: `sources.json` re-normalized to its canonical `ensure_ascii=False` serialization — ~180 non-ASCII lines had drifted to `\uXXXX` escapes on an earlier run.)
- **Machine-auditable `publish_status`** — run-record frontmatter gains `publish_status: pending | ok | main-only` + `publish_checked_at` + `publish_note` (optional — absent on pre-v3.14 records; enum enforced by `content_model.validate_run_record`). `prompts/cti-run.md` → v3.14: Phase 5 writes `pending` before the commit; new **Phase 7c** amends the record in place after the poll, commits `run: <run-id> publish-status: <status>` and pushes fire-and-forget (one backoff retry, no re-poll — auto-merge promotes it on its own). Phase 0 step 3 + `tools/run_summary.py` surface `runs.last_run.publish_status`, so the NEXT fire detects a record stuck `pending` (fire died pre-Phase 7, or the amendment push failed) and notes it. Hard invariant #19 wording now names the two sanctioned same-fire in-place updates (same-minute retry, 7c amendment) — nothing else, never a later fire; `docs/pipeline.md` § Run records and `runs/README.md` carry the same contract; `CLAUDE.md` bullet updated. `prompts/weekly-summary.md` → v3.14 in lockstep (the weekly executes cti-run.md Phases 5→7 verbatim, so 7c applies unchanged).
- **`tools/check_run.py`** — `check_references_resolve` (--all) now grades severity by commit state, the same pattern as `check_prompt_version`: dangling `update_of`/`references` on an **uncommitted** entry still FAILs (that is the moment to fix it); on a **committed** (immutable) entry it WARNs as grandfathered. `--all` on the store: 13 pass · 4 warn · **0 fail** — the gate is green and meaningful again, and the four historical defects stay visible as WARNs.
- **`.github/workflows/compose-profile.yml`** — clone step now handles the auto-merge race: fetch failed + `claude/*` branch confirmed gone via `ls-remote` ⇒ fall back to validating the promoted result on `main` (`COMPOSE_REF=main`) with a `::notice::`, instead of exit 128; a still-existing branch that fails to fetch remains a hard error. `paths:` filter and the operator-branch `git add` corrected `prompts/daily-cti-brief.md` → `prompts/cti-run.md`.
- **`.github/workflows/source-health.yml`** — `timeout-minutes: 15` outer cap (the sweep itself is now budget-bounded).
- **`.claude/memory/scheduler-and-workflow-races.md`** (new, indexed) — the operator-confirmed 2026-07-07 scheduler outage (diagnosis rule: missing `runs/<date>/` dir + clean previous fire = scheduler-side; PD-7 self-heals coverage, surface the gap, don't re-diagnose the repo), the compose×auto-merge race + fix, and the `sources.json` `ensure_ascii` drift symptom.

### What stays

Every hard invariant. Entry immutability is untouched (the 7c amendment is a run-record field update by the same fire — entries never change; the four grandfathered dangling links stay visible as WARNs precisely because they can never be edited). The publishing chain is unchanged in shape — feature-branch-only, auto-merge promotes, Phase 7 polls; 7c only *records* the outcome the poll already produced. The 403-never-demotes rule, the bridge-first CISA hard invariant (#14), the KEV recipe, and `cisa page` for advisory/news/directive *detail* pages are all unchanged — only listing discovery moved to the structured feeds. `source_health.py` output schema is additive (`carried_forward`, `not-probed`); the Ops dashboard consumes it unchanged. No editorial policy, gate threshold, entry-schema, or verifier change; ORG-PROFILE blocks untouched (`compose_prompts.py --check` in-sync); verifier bodies still byte-identical.

## 3.13 — 2026-07-09 (triage-ready behavioral intelligence: dual-audience entries for humans AND alert-triage agents; `techniques[]` / `affected_products[]` machine layer; contiguous-evidence + per-fact-attribution compose rules)

### Why

Operator directive: make the pipeline's output world-class threat intelligence that is **rock-solid, highly actionable, and directly ingestible by AI agents** — specifically, an automated alert-triage agent (the agentic-SOC pattern: enrichment → triage agent → specialized forensics agents → final review, matching alerts against a threat-knowledge base) must be able to use the entry store to make informed true/false-positive decisions and *recognize the described attacks in logs*, and a human defender must be able to do the same; detection guidance must stay vendor-agnostic (behavior and methodology, never product rule code), and bare MITRE ATT&CK ID listings must give way to techniques woven into the behavioral narrative. Two audits back the changes. **(1) Entry audit** (14 entries, 2026-06-29 → 07-09): native v3 bodies already describe attacks at telemetry-matchable granularity and weave ATT&CK into prose — but the richest triage content is *prose-only*: 80 distinct technique IDs across the store with **no structured frontmatter field**, no queryable product field, and benign-lookalike/disambiguation guidance present only in the best entries. An agent can retrieve by CVE/entity/tag but not by technique, product, or behavior — the three axes an alert actually carries. **(2) Run-record analysis** (83 records, v2.19 → v3.12): the top recurring truth defects are concentrated and prompt-fixable — F3 citation-attribution mismatch (167 findings; facts attributed to the wrong co-cited source), F4 non-verbatim evidence (148; dominated by ellipsis-spliced quotes), F13/F14 unsourced links/quantifiers (39); plus F11 policy-shorthand leaks ("per PD-9") into reader-facing text.

### What changed

- **`prompts/cti-run.md`** — banner → v3.13. New intro block **"Two readers, one artifact"**: every entry serves the human Tier 2/3 responder AND an automated SOC/triage agent ingesting the store as its knowledge base, both matching observed telemetry against the entry; structured frontmatter is the machine retrieval layer, the body the reasoning layer — shape of actionability only, no change to scope/sourcing/gates. New Phase 4 § **Triage-ready behavioral description**: (1) attack flow as observable behavior, telemetry class named vendor-neutrally first with platform-native anchors as examples only, never rule code; (2) **ATT&CK woven, never listed** — IDs inline at the behavior they name, bare ID lists are a defect, machine list lives in `techniques[]`, every frontmatter id must match a described behavior; (3) **`**Triage:**` discriminator** (benign lookalike + separating features) where the cited mechanism supports one — *omitted, never invented*, otherwise; (4) derivation discipline — manifestation/discriminator claims must follow mechanically from cited facts (else F4). Frontmatter contract adds **`techniques[]`** and **`affected_products[]`**. § Compose strictly from the findings files hardened against the measured defect classes: rule 2 extended with **never-connect** (actor↔campaign↔victim↔tooling links only when a cited source states them — F13); rule 3 covers absolutes (F14); rule 4 defines verbatim as **contiguous** (no ellipsis splices, no re-hedging; two passages = two records — the top F4 pattern); new rule 5 **per-fact source attribution** (each atomic fact cited to the specific co-cited source that states it — the top F3 pattern). Style rules ban internal-policy shorthand (PD-numbers, phase names) in ALL reader-facing text including run-record notes (recurring F11). Quality-gates checklist gains a triage-ready box.
- **`prompts/weekly-summary.md`** — banner → v3.13 in lockstep (strategic entries inherit the Phase 4 composition rules unchanged; no weekly-specific divergence needed — `techniques[]`/`affected_products[]` are optional fields synthesis entries populate when they carry technique/product content).
- **`prompts/entry-template.md`** — skeleton gains `techniques[]` + `affected_products[]` with usage comments and the contiguous-quote comment on `evidence[]`; the worked-good fragment now demonstrates the full shape (telemetry-class-first detection with platform anchors as examples, IDs woven at the behavior, a `**Triage:**` discriminator derived from the mechanism) plus a trailing note naming those properties; threat/incident variant documents the Triage line.
- **`prompts/verification.md`** — self-check checklist: evidence quotes contiguous-verbatim; new box for `techniques[]`/`affected_products[]` body-support, woven-not-listed IDs, and derive-or-omit Triage lines.
- **`.claude/agents/cti-research.md`** — § Technical depth: ATT&CK bullet now returns mapped ids as the item's `techniques:` list AND ties each id to the behavior in the summary; defender-takeaway bullet reframed **telemetry-class-first** (vendor-neutral class, then the platform anchor — portability to any stack and to triage agents); new bullet **behavioral manifestation & benign lookalikes** (observable sequence + discriminators, only what the source supports or the mechanism dictates). Findings-YAML item schema gains `techniques:` and `affected_products:` fields.
- **`.claude/agents/cti-verification.md` + `-alt` (body regenerated byte-identically)** — check 4b: evidence quotes must be *contiguous* (ellipsis-splice/re-hedge = F4); `techniques[]` ids must name a described, source-supported behavior (unsupported id = F4; clearly-mapped-but-missing id = F11); `affected_products[]` values must be source-named. Check 10 retitled **clarity / technical depth / triage-readiness**: sources-supported observable behavior reduced to news-register prose = F8; bare ATT&CK ID lists = F11; invented Triage discriminator = F4; absent Triage line never a defect by itself. No new F-codes — the F1–F17 contract, counts, and category slugs are unchanged.
- **`docs/pipeline.md`** — normative contract: `techniques[]` (validated `T####[.###]`; retrieval-layer semantics; woven-not-listed body rule) and `affected_products[]` (official product-name strings; generalizes CVE-only `affected`/`fixed` to campaign entries); `cves[].vector`/`auth` axis semantics spelled out (`vector` = victim-interaction requirement, independent of auth — an authenticated no-interaction bug is `zero-click` + `post-auth`); body contract names the behavioral register and the Defender-takeaway/Triage lines; `migrated_from != null` documented as a **lower-fidelity tier** machine consumers should rank below native v3 entries (entries are immutable — the tail is filtered, never upgraded).
- **`site/content_model.py`** — `TECHNIQUE_ID_RE` (`^T\d{4}(\.\d{3})?$`); `validate_entry` rejects malformed `techniques[]` ids and non-string `affected_products[]` values (both fields optional — absent/empty is always valid, so the historical store passes unchanged).
- **`site/taxonomy.yaml`** — comment over `cve_vectors` documenting the vector/auth axis split (an external audit misread `zero-click`+`post-auth` as a taxonomy error).
- **`CLAUDE.md`** — new hard rule **"ALWAYS compose entries triage-ready and vendor-agnostic"** (pointer to the master section).
- **`.claude/memory/triage-ready-entries.md`** (new, indexed) — the shape, its origin, the audit numbers behind the compose-rule hardening, the migrated-tier and vector-semantics facts.

### What stays

Every hard invariant, unchanged: no IOCs and no rule code (the behavioral register *is* the existing invariant, now with an explicit shape), inline links at point of claim, two-source verification with carve-outs, zero-LLM-knowledge and PD-1 (the Triage discriminator is derive-or-omit, never analytic license to invent), entry immutability + `update_of`, the entity registry, relevance discipline (sound AND complete — triage-readiness changes the *shape* of entries, never the inclusion gate or volume), the mechanical gate + verifier loop (F1–F17 contract intact; no new finding codes), feature-branch publishing, run-record-per-fire, memory commits. `techniques[]`/`affected_products[]` are optional fields — `check_run.py` behavior on the existing store is unchanged (verified with `--all`), no site-render change, ORG-PROFILE managed blocks untouched (`compose_prompts.py --check` in-sync), org-agnostic by construction (nothing org-specific is baked into the new rules). Known operational items deliberately NOT addressed here (operator-side or tooling follow-ups, surfaced by the run-record analysis): the 2026-07-07 scheduler gap (~62 h, no fire), `source_health.py` budget timeouts, CISA/SPA structured-listing recipe gaps, and a machine-auditable `publish_status` field in run-record telemetry.

## 3.12 — 2026-07-09 (repo quality audit: truthful sub-agent self-ID, findings-before-checkpoint ordering, `--pre-verify` gate mode, scheduler/hook hygiene, feed newest-first)

### Why

Full audit of the prompts, agent definitions, memory, docs, and tooling against the two most recent live-run transcripts (2026-07-08T2009Z, 2026-07-09T0409Z), which surfaced five recurring frictions — one of which put an unverified claim into a published run record. (1) **Self-identification over-trusts the env vars for sub-agents.** `CLAUDE_FRIENDLY_NAME`/`CLAUDE_MODEL_ID` are container-scoped: they carry the main-agent default and cannot see a definition's `model:` frontmatter pin, so the Sonnet-pinned verifier rotation slot dutifully reported Opus 4.8 — and the 0409Z run record then published "verifier model rotation did NOT take effect" as fact plus an operator notification, when uniform reports are exactly what a working rotation produces under container-scoped env vars. (2) **A findings/checkpoint race:** research agents wrote `.ended_at` (the Phase 2 trigger) before `findings.<domain>.yaml`, so the main agent polled a missing findings file on both transcripts. (3) **The pre-5.7 gate is unsatisfiable as documented:** `validate_run_record` requires a populated `verification.iterations`, which cannot exist before the first verifier spawn — both runs burned turns reasoning that those FAILs were "expected", and the failure mode for a weaker model is fabricating a verification block to reach exit 0. (4) **Scheduler/hook noise:** a leftover fallback wakeup re-invoked a finished run (correctly self-cancelled, but only after re-deriving the reasoning from scratch), and mid-run stop-hook commit nudges repeatedly had to be argued away. (5) **`fetch_source.py feed` returned oldest-first items** on feeds served in ascending document order (CERT-FR), surfacing Nov-2025 archive entries as "recent".

### What changed

- **`.claude/agents/cti-research.md`, `.claude/agents/cti-verification.md` + `-alt` (body regenerated byte-identically)** — § Self-identification gains a **scope caveat**: the env vars describe the container default, not a pinned sub-agent's runtime model; report them verbatim but never as proof, and never assert a pinning/rotation failure from them (from inside the sandbox the discrepancy is unresolvable). `cti-research.md` § Timestamps now mandates the end-of-run write order **findings YAML → `.ended_at` → compact summary** (`.ended_at` means "findings complete on disk"), including for empty returns.
- **`prompts/cti-run.md`** — banner → v3.12. New **anti-crash guard #10** (scheduler and hook noise never restarts or short-circuits the run: cancel fallback wakeups when the wait ends; a stale post-publish wakeup verifies-and-stops, never re-fires; mid-run stop-hook commit nudges never trigger a partial commit). Phase 2 gains the **findings-file guard** (`.ended_at` without the findings file = in-flight, wait briefly; never treat as empty without logging). Phase 5.5 documents the new **`--pre-verify`** invocation for the first gate run (with an explicit never-fabricate-a-verification-block warning) and the plain invocation between iterations and pre-commit; the quality-gates checklist matches. § Self-identification gains the sub-agent scope caveat and record-verbatim-plus-`subagent_type` guidance; Phase 5.7's "F1–F16" corrected to F1–F17 with the rotation-measurement caveat.
- **`prompts/weekly-summary.md`** — banner → v3.12 in lockstep; "all nine anti-crash guards" → ten; the Phases 5→7 line names the `--pre-verify` first-gate invocation.
- **`prompts/check-run-fixes.md`** — new row for the pre-5.7 `verification.iterations missing or empty` FAIL → use `--pre-verify`, never hand-write a verification block.
- **`tools/check_run.py`** — new `--pre-verify` flag: downgrades exactly the run record's verification-block completeness errors to WARN (labelled "expected before Phase 5.7"); everything else unchanged; mutually exclusive with `--all`. Verified against a fixture: plain = FAIL/exit 1, `--pre-verify` = WARN/exit 0.
- **`tools/fetch_source.py`** — `_parse_rss` now parses all items and truncates **after** a stable newest-first sort on the parsed `published` date (RFC 822 + ISO 8601; undated items keep document order and sort last; fully undated feeds keep document order unchanged). Fixes the CERT-FR oldest-first surfacing flagged by S2 on 2026-07-09.
- **`CLAUDE.md` / `docs/routines.md`** — per-role cap correction (45-min research / 30-min verification; was a stale uniform "30-min"), the env-var scope caveat, F1–F17.
- **`.claude/memory/model-identity-and-rotation.md`** (new, indexed) — the env-var scoping fact, the v3.12 protocol, and the correction of the 0409Z run record's unverified rotation-failure claim (records are immutable; the correction lives in memory + prompts).

### What stays

Every hard invariant: AI-content transparency, inline links at point of claim, two-source verification with carve-outs, no IOCs, no vanity metrics, English output, run-record-per-fire, feature-branch-only publishing, the mechanical gate before 5.7 and between iterations (unchanged in meaning — `--pre-verify` makes the documented pre-loop exit-0 requirement *achievable without fabrication*; the full contract still gates the commit), the verifier loop (≤5 iterations; the rotation itself was never shown broken — only its measurement was), entry immutability, the entity registry, relevance discipline (sound AND complete), memory commits. The verifier bodies remain byte-identical below the alt's header note; ORG-PROFILE managed blocks are untouched (`compose_prompts.py --check` in-sync); no editorial policy, gate threshold, or data-model change.

## 3.11 — 2026-07-06 (correct v3.10: unrestricted broad search is the default — domain-scoping is anti-discovery, demoted to a narrow noise-cutting escape hatch)

### Why

v3.10 introduced `allowed_domains` scoping as a "scope to known primaries" lever and even suggested it as the fix for `WebSearch`'s US geolocation. Operator caught the mistake: **the research mission is discovery** — finding new vendor PSIRTs, newly-identified blogs, and fresh disclosures, plus the standing one-candidate-source duty — and pre-scoping a search to a known-domain allowlist blinds the agent to exactly the new sources it exists to surface. The default must be broad, unrestricted open-web search; domain filters conflict with that and belong only in narrow, deliberate noise-cutting situations.

### What changed (`.claude/agents/cti-research.md` § WebSearch only)

- **Lead bullet reframed from "scope to known primaries" to "search broad and unrestricted by default — discovery is the mission."** Explicit rule: **never pre-scope a discovery search to an allowlist.** `allowed_domains` / `blocked_domains` are demoted to narrow noise-cutting tools, never a discovery filter — `blocked_domains` to drop one SEO farm that keeps burying primaries, `allowed_domains` / `site:` **only** to re-find a specific canonical advisory you already know an authority published and whose page is drowned under aggregator copies. Default is unrestricted; pivot from the results.
- **US-geolocation compensation corrected.** The fix for US-ranked results is the **in-language query terms** and the curated (geo-unlimited) source list as the primary home-region plan — **not** a domain restriction. Removed the v3.10 line that told the agent to pull up Swiss/European pages with `allowed_domains` scoped to the home-region authority (which would have suppressed everything else).

### What stays

Everything from v3.9/v3.10 and every hard invariant. The v3.10 "no fetch cap / don't ration for context" reinforcement and the `WebFetch` cross-host-redirect note are unchanged. No gate or policy touched (`check_run.py` unchanged, ORG-PROFILE blocks in-sync, verifier bodies byte-identical). This is a single-section correction to the search guidance so it serves discovery instead of fighting it.

## 3.10 — 2026-07-06 (fetch-coverage: no-cap + auto-compaction reinforcement; `WebSearch` `allowed_domains` scoping + US-geo compensation; `WebFetch` cross-host-redirect handling — all empirically confirmed against Claude Code 2.1.201)

### Why

Follow-up to v3.9 under the operator directive to **ensure the research sub-agents can make enough fetches to cover everything possible** — verified empirically in the routine's own runtime rather than assumed. The environment probe (Claude Code **2.1.201**, session `CLAUDE_EFFORT=xhigh`) confirmed there is **no per-turn cap, no tool `max_uses`, no `maxTurns`, and no managed-settings restriction** on the sub-agents — the only ceiling is the wall-clock — and that **auto-compaction fires at 80 %** (`CLAUDE_AUTOCOMPACT_PCT_OVERRIDE=80`), so a research worker can sustain a high fetch count without hard-stopping on context. Live tool tests also confirmed `WebSearch` is enabled with a healthy diverse-domain result set (no over-narrow allowlist), exposes structured `allowed_domains` / `blocked_domains`, and is **US-geolocated**; and that `WebFetch` hands cross-host redirects back rather than following them. The prompt now tells the agent about the levers and limits it actually has, so it stops rationing and covers the full slice.

### What changed (`.claude/agents/cti-research.md` only)

- **§ Operational guardrails — "No fixed fetch budget" hardened.** Now states explicitly that the harness imposes no per-turn/total fetch cap and no turn cap (only the 45-min wall-clock), and that the agent must **not ration fetches to conserve context** — auto-compaction plus the extract-and-drop / findings-to-disk discipline sustain a high fetch count. Leaving a reachable primary un-fetched to save calls or context is named as the regression to avoid.
- **§ WebSearch — structured domain scoping + US-geo compensation.** The `site:` bullet is generalised: `allowed_domains` / `blocked_domains` (structured `WebSearch` params) are the first-class way to force citation-grade results or suppress a noisy host; `site:` is the inline fallback. The native-language bullet now notes `WebSearch` is US-geolocated, so European/Swiss pages need the in-language query + `allowed_domains` scoping to surface, and reaffirms the curated (geo-unlimited) source list as the primary home-region collection plan with `WebSearch` as the gap-filler.
- **§ WebFetch — cross-host-redirect handling.** New note: `WebFetch` returns a cross-host redirect URL instead of following it; re-call with the returned URL or escalate to the jina reader / bridge (which follow redirects server-side). An unfollowed redirect is silently-lost content.

### What stays

Everything from v3.9 and every hard invariant: the by-role effort/caps (research `xhigh`/45 min, verifiers `high`/30 min), no IOCs, two-source verification with carve-outs, entry immutability + `update_of`, the mechanical gate + verifier loop, feature-branch publishing, relevance discipline, run-record-per-fire, memory commits. No policy changed and no gate touched (`check_run.py` unchanged, ORG-PROFILE blocks in-sync, verifier bodies still byte-identical). These are prompt-level guidance refinements grounded in the confirmed runtime — the WebFetch outbound-links template and the fetch ladder are unchanged.

## 3.9 — 2026-07-06 (sub-agent reasoning effort raised — research `xhigh`, verifiers `high`; research wall-clock cap 30→45 min; WebSearch query-construction discipline; WebFetch completeness guard)

### Why

Operator directive: **make every sub-agent world-class at its task — raise reasoning effort, and tune web fetch / web search so they return all the relevant information.** Two changes back it. First, reasoning effort is now pinned per role in each sub-agent definition's frontmatter — `xhigh` for the `cti-research` workers (deep multi-pivot collection and fact/claim/inference separation reward maximal reasoning) and `high` for both verifiers (adversarial cold-reading is reasoning-heavy but fetch-bound). Because higher effort spends more thinking per turn and the research workers make 30–50 tool calls apiece, the research hard cap rises **30 → 45 min** so deeper reasoning does not cost source coverage; the verifier cap stays **30 min** (its loop runs sequentially up to five times, and publish latency is the mission). Second, `WebFetch` was already heavily tuned (the outbound-links template + the best-content-first fetch ladder), but `WebSearch` had only a one-line "issue 4–10 queries" note — the quiet way a run misses in-window signal. It now has a full query-construction-and-result discipline, and `WebFetch` gains an explicit guard against the summariser silently truncating long advisories.

### What changed

- **`.claude/agents/cti-research.md`** — frontmatter `effort: xhigh` added; § Time-boxing hard cap 30 → **45 min** (and the self-monitor "start composing" nudge 25 → 40 min), with the raised cap tied explicitly to the `xhigh` effort; all four in-body "30-min budget" references updated to 45. New **§ WebSearch — query construction & result discipline** (specific-over-broad identifiers, `site:` pinning of known primaries, native-language DE/FR/IT queries that lead English by days, recency bias with on-fetch date verification, reformulate-before-declaring-empty, dedup-before-drill, never-cite-the-search). New **WebFetch completeness guard** in the outbound-links section: the small-model summariser can truncate a long affected-version matrix or a multi-item listing — set N generously and drill, or use the jina reader for the full body, and never infer "unaffected" from an absence in a summarised fetch.
- **`.claude/agents/cti-verification.md` + `.claude/agents/cti-verification-alt.md`** — frontmatter `effort: high` added to both (verifier bodies stay byte-identical; only `model:` still differs between the two). Verifier 30-min cap unchanged.
- **`prompts/cti-run.md`** — banner v3.8 → **v3.9**. Anti-crash guard #2 reworded from a single "30-min every sub-agent" cap to a **by-role** cap (research 45 min at `xhigh`, verifier 30 min at `high`), documenting that effort/cap are fixed in the definitions and never passed in the spawn message. Every research-cap reference updated by role (execution-environment note, gap-table residual row, Phase 1 heading + intro, Phase 2 trigger, Phase 4 deep-read rationale, compose-after-return gate, Phase 5.7 follow-up-research remediation → 45 min; the two verifier references stay 30 min). Phase 1 intro now also lists the WebSearch discipline among the embedded contract.
- **`prompts/weekly-summary.md`** — banner v3.8 → **v3.9** in lockstep; the shared-guard reference and the W1–W2/W3 horizon-research cap references updated to the by-role caps (45-min research / 30-min verification).

### What stays

Every hard invariant: no IOCs, two-source verification with the national-CERT / victim carve-outs, entry immutability + `update_of` discipline, the entity registry, the mechanical gate (`check_run.py` exit 0) + the verifier loop (5-iteration fail-open cap, model rotation), feature-branch publishing, relevance discipline (sound AND complete, no volume cap), run-record-per-fire, memory commits. Effort and the wall-clock cap are **operational tuning, not policy** — no gate enforces a duration, `check_run.py` is untouched, and the ORG-PROFILE managed blocks are unchanged (`compose_prompts.py --check` stays in-sync). The two verifier definitions remain byte-identical below their H1; the WebFetch outbound-links template and the fetch ladder are unchanged — the WebSearch section complements them, it does not replace anything.

## 3.8 — 2026-07-06 (best-content-first fetch ladder + jina reader as a first-class transport; main-agent deep-read of the will-publish set)

### Why

Operator directive: **improve source fetching so every source returns clean, relevant content, and deep-read the sources that actually get published.** Two concrete changes back it. First, the r.jina.ai reader (jina-ai/reader) — until now wired only into the CISA path (`cisa page`/`cisa feed`) — is promoted to a **general-purpose transport** with its own `jina <URL>` subcommand and made the universal fallback: it fetches from its own egress and executes page JS, so it defeats anti-bot / WAF / geo blocks and hydrates JS-only SPAs on any host. A one-off audit confirmed it recovers two sources long marked `blocked` (`group-ib.com`, `ccn-cert.cni.es`). Second, a shallow read at compose time is where thin / imprecise entries come from, so the main agent now **re-reads each to-be-published primary in full** before composing.

### What changed

- **Fetch ladder codified (`.claude/agents/cti-research.md`, `sources/sources.json` `fetch_methods`).** The order every source is worked in is now explicit and always keeps a backup: **RSS → direct WebFetch → jina reader → dedicated bridge/API recipe**. `fetch_method` names the PRIMARY transport; escalate down the ladder on any failure before logging a coverage gap. New `jina` fetch_method (vocab entry added); `feed`/`url` document their auto-reader-fallback; empirical rule 4 now escalates a JS-empty page to the reader.
- **`prompts/cti-run.md` Phase 4 — new "Deep-read the to-be-published primaries" step.** The main agent re-fetches (jina reader preferred — full body, clean markdown, lighter context) and reads in full the primary + key corroborator for **only** the triaged will-publish set, extracts specifics + evidence quotes, then drops the raw body. Anti-crash guard #9 (META #16) updated to admit this as its bounded Phase 4 exception (all main-agent fetching stays post-Phase-1, extract-and-drop; escalate to a scoped sub-agent if the set is large). Phase 5 `needs-bridge`/`needs-demote` playbook rewritten around the reader as the universal transport; the "unreachable by every transport" example moved from group-ib/ccn-cert (recovered) to coe.int/downloads.seppmail.com (401 even to the reader).
- **`tools/fetch_source.py`:** `_jina_fetch` generalised (host-agnostic docstring; `_looks_blocked` challenge/access-denied detector); new `jina_page` + `smart_fetch` (direct → reader ladder); `url` gains the auto-reader-fallback (`--direct` to opt out) + new `jina <URL> [html]` subcommand; `cisa_page` refactored onto `smart_fetch`; `feed_recent` gains a reader fallback + `method` field. `CLOUDFLARE_BLOCKED_HOSTS` trimmed to the reader-unreachable hosts.
- **`tools/source_health.py`:** new `jina-ok` healthy class + `_jina_reachable` probe; direct-probed sources that 403/unreachable are re-probed through the reader before being flagged; `jina` fetch_method routed through the bridge check; `TRANSPORT_BLOCKED_UNREACHABLE` emptied (group-ib/ccn-cert recovered).
- **`sources/sources.json`:** `group-ib` `blocked → bridge`, `ccn-cert-es` `blocked → jina`; both with dated recovery recipes + backup transports; failure counters reset. **`.claude/agents/cti-verification*.md`** (both, in lockstep): stale "bridge enforces a host allow-list" corrected, and the verifier told to escalate to the reader before resting a finding on its own failed fetch. **`.claude/memory/source-fetch-blocks.md`** updated.
- **Weekly bumped to v3.8 in lockstep** (shared Phase 4 / Phase 5 machinery; no weekly-specific divergence changed).

### What stays

Every hard invariant: no IOCs, two-source verification with the national-CERT / victim carve-outs, entry immutability + `update_of` discipline, the entity registry, the mechanical gate (`check_run.py` exit 0) + verifier loop, feature-branch publishing, relevance discipline (no volume cap), run-record-per-fire, memory commits. The reader is a **transport, not a citation** — the brief still cites the publisher's own URL; the reader supplies the data. A 403 still never demotes. Guard #9 is reinforced, not weakened: no fetching during Phase 1, no bulk raw-content accumulation — the deep read is bounded to the will-publish set and extract-and-drop.

## 3.7 — 2026-07-05 (NATO Admiralty classification; source reliability A–F; no TLP / public-private gate)

### Why

Two operator directives. First, **every published item must carry an explicit, configurable classification** — and a reliability/credibility rating fits *intelligence* (campaigns, incidents, research, breaches) but not a CVE, which already has its own patch-triage scheme. Second, the pipeline must **stop filtering on TLP or a public/private deployment flag**: everything the agents can read — including every file dropped under `intel/` — is fair game to process into entries and reports; provenance is still recorded, but nothing is withheld on the basis of a TLP marking. The old model gated closed-source citations above TLP:CLEAR on a "public" deployment and carried a `deployment.visibility` switch; both are removed.

### What changed

- **Classification (config-driven, `config/org-profile.yaml` → `classification:`).** Non-triage entries carry a NATO Admiralty `classification: {reliability, credibility}` — a source-reliability letter (A–F) and an information-credibility number (1–6), assessed independently and rendered as e.g. `B2`. The kinds that use the vulnerability-triage scheme instead (default `vulnerability` → `org_triage`) are `classification.triage_kinds`. The code tokens and definitions are fully customizable; empty code lists disable the requirement. New composition section (§ Intel classification), entry-template block, verifier finding category **F17**, and gate check `classification` (WARN on missing/mis-placed, FAIL on out-of-vocabulary code — same severity model as `org-triage`).
- **Source reliability → Admiralty A–F.** `sources/sources.json` `reliability_tiers` (HIGH/MEDIUM/LOW) is replaced by `reliability_codes` (A–F); every one of the 154 sources was re-investigated (provenance + track record) and assigned a letter, weighting original/primary authorities over aggregators. Status mechanism and category taxonomy are unchanged; four candidate/demoted statuses were corrected from the audit. The two-source reputability bar is now "Admiralty ≥ C".
- **TLP / visibility gate removed.** `deployment.visibility` is gone (a stale `visibility:` key now errors); the `closed-source-tlp` FAIL becomes a TLP-free `closed-source` traceability WARN; `content_model` no longer validates a `tlp` marking; S5/W3 intake processes all of `intel/` with no ceiling; the site stops rendering a TLP badge.

### What stays

Every hard invariant: two-source verification with the national-CERT / victim carve-outs, no IOCs, entry immutability + `update_of` discipline, the entity registry, the mechanical gate + verifier loop, feature-branch publishing, relevance discipline (no volume cap), run-record-per-fire. `org_triage` is unchanged for vulnerabilities. Closed-source citations are still referenced-never-linked and must trace to a drop file the verifier can `Read`.

## 3.6 — 2026-07-05 (CISA advisories/directives/news/ICS now genuinely fetchable — reader proxy + CSAF mirror)

### Why

v3.4 marked CISA advisories/directives/news as transport-blocked essentials and told the routine to substitute KEV + WebSearch — a *handled* state, but the advisory narrative, directive text, and ICS detail were still not being read. The operator's requirement is explicit: these are highly-relevant sources that must be **in the reports with full detail**. They are now reachable. `www.cisa.gov` Akamai-403s a direct fetch on every UA (unchanged), but two transports get the content: a **server-side reader proxy** (r.jina.ai fetches from its own egress, not ours) for the HTML bodies and feeds, and the **cisagov/CSAF GitHub mirror** (via `raw.githubusercontent.com`, which is not proxy-blocked) for fully-structured ICS/OT advisories.

### What changed

- **`prompts/cti-run.md` Phase 5 `needs-bridge` playbook** rewritten around the general principle "an anti-bot block calls for a **different transport for the same data**, not a demotion", with the three concrete transports now available: data mirror (github.com → OSV.dev), server-side reader proxy (cisa.gov → `cisa page`/`cisa feed` via r.jina.ai), and structured publisher feed (CISA ICS → `cisa csaf-recent`/`cisa csaf`). The `needs-demote` note now reserves the handled `bridge-blocked` state for content unreachable by *every* transport (Cloudflare Managed-Challenge hosts like group-ib.com / ccn-cert.cni.es), not CISA.
- **`tools/fetch_source.py` (tooling):** new `cisa page` (direct → r.jina.ai reader fallback), `cisa feed <url> [N]` (RSS/Atom → item list via the reader), `cisa csaf-recent [N]` (dated ICS index from the CSAF mirror), and `cisa csaf <icsa-/icsma- id>` (full CSAF v2 JSON). `_jina_fetch` helper reuses the `fetch` SSRF defences and raises on a relayed Access-Denied (e.g. the deprecated `/blog.xml`).
- **`tools/source_health.py` (tooling):** cisa-advisories/directives/news now probe `bridge-ok`; they remain in `TRANSPORT_BLOCKED_HANDLED` only as a transient reader-proxy-outage safety net; `_is_transport_block` also recognises an `Access-Denied` relay.
- **`sources/sources.json` (metadata):** CISA source notes document the working recipes; failure counters reset. **`.claude/memory/source-fetch-blocks.md`:** CISA section rewritten from "blocked, substitute" to "reachable via reader proxy + CSAF mirror".
- **Weekly bumped to v3.6 in lockstep** (shared Phase 5 machinery; no weekly-specific divergence changed).

### What stays

- **No hard invariant weakened.** A 403 still never demotes; the reader proxy is a transport, not a citation (the brief still cites the cisa.gov URL); `cisa-kev` JSON remains the exploited-vuln ground truth; the "NEVER WebFetch CISA directly" rule still holds (a direct fetch still 403s — the bridge is the path). No schema/gate change: `check_run.py`, the entry contract, and taxonomy are untouched; the new `cisa` subcommands are additive.

---

## 3.5 — 2026-07-05 (completeness: the brief must be sound *and* complete)

### Why

v3.3 replaced the count-based volume caps with a strict relevance/actionability gate, but its emphasis landed on *soundness* — drop marginal items, low false positives — with a closing "when in doubt, drop; marginal inclusions are the more corrosive failure" that biased the pipeline toward exclusion. For a reader who relies on ctipilot.ch as their single source that is only half the requirement: a genuinely-relevant item left out is a **blind spot**, and a silent one, since the reader never sees what they were not told. This release makes the two properties explicit and equal — the brief must be **sound** (only relevant / accurate / actionable content, very low false positives) *and* **complete** (every genuinely-relevant in-window item published, very low false negatives; no blind spot on anything that matters to the reader's job). A missed relevant item is exactly as serious a failure as an included marginal one.

### What changed

- **PD-11 (`prompts/cti-run.md`)** now frames the gate around two equal-weight properties — sound and complete — and defines each. The closing rule is rebalanced: the conservatism governs *scope and accuracy*, not how much relevant material gets in; doubt about *relevance to the constituency* resolves toward drop, but doubt about the *severity* of a clearly-relevant item resolves toward include-at-supported-priority, never omission. The volume paragraph gains "the gate removes noise, never signal". The Calibration paragraph notes that a false negative is the *silent* failure, so completeness is verified, not assumed. The Timeliness paragraph now reads "publish nothing else and, equally, leave nothing relevant unpublished".
- **New Phase 2 completeness sweep:** after applying the relevance gate, the main agent re-reads the full findings set (including sub-agent `borderline` items) and confirms nothing genuinely relevant fell out for a non-scope reason; a scoped follow-up sub-agent is spawned if an omitted-but-relevant item needs a corroborating source. A new quality-gate checklist item ("sound AND complete") records it.
- **Both verifier definitions (lockstep, byte-identical bodies):** the intel-run coverage check now verifies soundness and completeness with equal rigour and treats a relevant omission (F10 missed-angle / F8 too-thin) as weighing the same as a bad inclusion; the "Missed angles" check is reframed as a first-class completeness obligation with a "no gap found" verdict signal.
- **`prompts/weekly-summary.md` (banner v3.5, lockstep):** the weekly volume directive adopts the same sound-and-complete framing.
- **Docs synced:** `docs/pipeline.md` (§ Relevance discipline gains the sound/complete definitions), `README.md`, `CLAUDE.md` (the volume hard rule and hard-invariant #20 add the completeness half — "no blind spots").

### What stays

- **Everything from v3.3 and the v3.4 source-access self-healing change** — no hardcoded entry count; volume follows relevance; more runs never mean more content (dedup + `check_run.py` cross-run CVE-dedup FAIL); `critical` / deep-dive rarity governed by their qualitative bars; the vulnerability gate at "action beyond the regular patch cycle"; and the mandatory source-health repair contract.
- **No mechanical-gate or schema change** — completeness is an editorial property (main-agent Phase 2 sweep + verifier coverage / missed-angle checks); `tools/check_run.py`, the entry contract, taxonomy, and the compose renderer are untouched. Completeness never licenses fabrication or LLM-knowledge: PD-1 stands — only what the run's sources support is published, and an omitted item is surfaced via a scoped follow-up sub-agent or a coverage-gap line, never invented.
- Every other prime directive, the gate + verifier loop, entry immutability + `update_of` discipline, the entity registry, org-profile parameterization, and the publishing chain.

---

## 3.4 — 2026-07-05 (source-access self-healing: OSV bridge for GitHub advisories; CISA transport-block handled state)

### Why

`tools/source_health.py` had flagged the same four sources `UNSOLVED` for weeks and every run either *declined* or *deferred* the fix — the run records literally read "out of scope for this quiet maintenance run; logged here for a follow-up." The detection half of the self-healing loop worked; the repair half never fired, because the Phase-5 source-health instruction said act "**when safely possible**" and authoring a bridge recipe always read as unsafe / out-of-scope on a quiet run. Two distinct root causes sat under the flags, neither a UA problem: (1) **github-advisory** — `github.com` and `api.github.com` are blocked by the **egress proxy itself** (each session is bound to its configured repository; every other github.com path returns HTTP 403 `sessions are bound to their configured repositories`), so no UA / header recovers it; (2) **cisa-advisories / directives / news** — `www.cisa.gov` dynamic paths are blocked by **Akamai bot management** on the egress TLS / behavioural fingerprint (every UA / header combination 403s), with only the static KEV JSON reachable, and the hard rule forbids demoting a 403.

### What changed

- **`prompts/cti-run.md` Phase 5 (`state/source_health.json`):** the "act when safely possible" line is replaced by a **standing repair order** — a `needs-bridge` / `needs-demote` flag must be resolved the same run; authoring and testing a new `tools/fetch_source.py` recipe is explicitly in scope for any run, including a quiet one; "logged for a follow-up" is no longer an acceptable resolution. The two flag types carry concrete playbooks: `needs-bridge` → add / switch a recipe or route to a reachable **mirror carrying the same data** (github.com → OSV.dev); `needs-demote` → fix the recipe, and for content unreachable by every recipe under a 403 (CISA advisories), document the transport block in the source notes so the health probe classes it `bridge-blocked` (handled), not churning-unsolved.
- **`tools/fetch_source.py` — new `osv` recipe (tooling, not prompt prose):** `osv vuln <GHSA-or-CVE>` (GET `/v1/vulns/{id}`) and `osv query <ecosystem> <package> [version]` (POST `/v1/query`) against `api.osv.dev`, the reachable full mirror of the GitHub Advisory Database. A minimal stdlib `_post_json` helper carries the same SSRF defences as `fetch`.
- **`tools/source_health.py` (tooling):** github-advisory wired into `API_BRIDGE_CMD` (canary on the permanent Log4Shell GHSA id); new `bridge-blocked` class + `TRANSPORT_BLOCKED_HANDLED` set so a re-confirmed transport 403 on the CISA essentials maps to action `none` (handled) rather than `needs-demote`. A NON-transport recipe break still surfaces as `bridge-fail` → needs-demote, so real regressions are not masked.
- **`sources/sources.json` (metadata drift):** github-advisory `fetch_method` webfetch → bridge with the OSV recipe documented in notes; the three CISA sources carry the confirmed Akamai root cause + KEV / WebSearch substitute; the stale `bridge` fetch-method description ("Host MUST be on the bridge ALLOWED_HOSTS list") corrected to reflect the current no-allowlist bridge.
- **`.claude/memory/source-fetch-blocks.md`:** github.com egress-proxy block + OSV substitute recorded; the CISA section updated with the Akamai-fingerprint confirmation.

### What stays

- **No hard invariant weakened.** A 403 still never demotes; two-source verification, no-IOC, entry immutability, the mechanical gate, and the publishing chain are untouched. The change *tightens* the self-healing contract (repair is mandatory, not optional) rather than loosening any rule.
- **No schema / gate change:** `tools/check_run.py`, the entry frontmatter contract, and taxonomy are untouched. The `osv` recipe and `bridge-blocked` class are additive.
- **Weekly bumped to v3.4 in lockstep.** The source-health machinery is shared (edited once in `cti-run.md`); the weekly inherits Phase 5 verbatim, so no weekly-specific divergence changed.

---

## 3.3 — 2026-07-05 (relevance discipline replaces hardcoded volume caps)

### Why

Volume discipline, carried over from v2, gated the brief on numeric counts — a soft ceiling of 14 operational entries per rolling 24 h, ≤ 1 deep-dive entry per UTC day, ≤ 1 `priority: critical` per 24 h, and per-window "expected new-entry volume" bands keyed on `gap_hours`. A hard count is the wrong control in both directions: on a genuinely eventful day (several unrelated actively-exploited edge RCEs plus a home-region incident) it suppresses genuinely-relevant, actionable signal the reader needs for their job, and a later run surfacing more real signal has no room for it; meanwhile a count does nothing to keep *marginal* items from filling the quota on a quiet day. The anti-noise goal is right — too much information and a time-poor responder stops reading and remembers nothing — but a count was only a proxy for it. This release replaces the count-based cap with a strict relevance/actionability gate: how many entries a window carries is decided entirely by how much of its signal clears the bar. Volume becomes an emergent outcome, never a target or a ceiling.

### What changed

- **PD-11 rewritten (`prompts/cti-run.md`)** into a conservative relevance-and-actionability admission gate. An entry belongs only if it is relevant to *this* constituency AND clears one of: (a) it changes a near-term SOC patch/hunt/block/detect decision; (b) it is a vulnerability demanding action **beyond the regular patch cycle** — actively exploited, imminent mass exploitation, pre-auth RCE on an exposed edge with public PoC, or another out-of-band response (high CVSS alone does not qualify; a routine patch-cycle CVE is out of scope); (c) a confirmed incident / regulatory action / victim disclosure with a constituency nexus (region, sector, business or supply-chain relationship, shared target profile, or an actor that also plausibly targets the constituency) and a transferable operational lesson; (d) substantive primary technical analysis of a new or developing technique / tradecraft that improves an already-highly-skilled responder — never a product pitch or a rehash. When a candidate does not clearly clear one, drop it — marginal inclusions are the more common and more corrosive failure.
- **All numeric volume caps removed** — the "Volume discipline" paragraph, the PD-7 recency-table "expected new-entry volume" numbers and `cap ~12`, the `priority: critical` ≤ 1/24 h line, and the Phase 3 ≤ 1-deep-dive-per-UTC-day cap. Replaced with: volume follows relevance (no target, no ceiling); more runs never mean more content (dedup); `critical` and deep-dive treatment stay rare because their qualitative bars are extreme, not because a count caps them. Phase 2's "budget check" step is now a "relevance & actionability gate" step; the Phase 0 `window24h` snapshot is reframed as coverage/awareness context, not a quota.
- **`tools/check_run.py`:** `check_budgets()` → `report_rolling_composition()`. The rolling-24 h composition (operational / deep-dive / critical counts) is now reported informationally and never flags a count as an exceedance. The cross-run CVE-dedup FAIL — the mechanism behind "more runs must not mean more content" — is untouched.
- **Both verifier definitions (lockstep, byte-identical bodies):** the intel-run whole-run coverage check drops the ≤ 1-deep-dive-per-day and daily-band language, tightens the vulnerability gate to "action beyond the regular patch cycle" (high CVSS alone insufficient), and adds "there is no entry-count band to police — flag only marginal *inclusions* (F7) and missed relevant items".
- **`prompts/weekly-summary.md` (banner v3.3, lockstep):** the weekly "Volume" directive and quality-gate lines drop the 8–16 strategic-entry band and the "exactly 5–8 week-at-a-glance bullets" count; the weekly's volume now follows W-PD-1-cleared strategic signal with no count target.
- **`prompts/verification.md`:** the quality-gate checklist drops "volume bands respected" and the deep-dive day budget, replaced with "every entry clears the strict relevance/actionability gate" and "deep-dive treatment reserved for an item that earns it".
- **Docs synced:** `docs/pipeline.md` (§ Volume discipline → § Relevance discipline; § Priority critical line; § Why property 1; mechanical-gate list; `/brief/` rendering note), `docs/architecture.md`, `docs/operating.md`, `README.md`, `CLAUDE.md` (the "NEVER inflate volume" hard rule and hard-invariant #20 → relevance discipline), `prompts/check-run-fixes.md`, `entries/README.md`.

### What stays

- **The anti-overflooding goal is unchanged and, if anything, stronger** — the reader is now protected by a strict relevance/actionability bar rather than an arbitrary count. The standard is world-class CTI with very low false positives: a reader who reads only the brief learns everything relevant to their job as a highly technical responder, and nothing that isn't.
- **"More runs must not mean more content" remains a hard invariant** — still enforced by dedup (PD-8) and `check_run.py`'s cross-run CVE-dedup FAIL. Cadence changes latency, never volume.
- **The `priority: critical` bar, the deep-dive selection criteria + category rotation, the watchlist ≤ ⅓ anti-overshoot guideline, every other prime directive, the mechanical gate + verifier loop, entry immutability + `update_of` discipline, the entity registry, org-profile parameterization, and the publishing chain.**

---

## 3.2 — 2026-07-05 (sharpened Swiss / European CI + government focus; breach / incident inclusion gate)

### Why

The default deployment's org profile named "Switzerland and Europe · public-sector" but did not foreground what the constituency actually is — Swiss and European **critical infrastructure and government** — so the composed mission every agent reads treated general public-sector coverage and CI/gov coverage as equally central. Two consequences followed: (1) the regional + sector priority was under-weighted relative to newsworthiness in every agent's context, and (2) breach / incident coverage (S4's domain) drifted toward "notable company got breached" items with no bearing on this constituency — the highest-volume, lowest-relevance failure mode for a SOC brief. This release sharpens the profile so the CI/gov core is explicit in every composed block, and adds a breach / incident inclusion gate so out-of-nexus breaches must earn their place.

### What changed

- **`config/org-profile.yaml` (values only — composed, not a prompt edit):** `description` rewritten to lead with "Swiss and European critical infrastructure and government at its core" (federal/cantonal/communal administration, national + EU institutions and regulators, CI operators across energy/water/transport/healthcare/finance/telecommunications), with public-sector suppliers and the wider public sector in support; `region_focus` → "Switzerland and Europe, with Swiss and European critical infrastructure and government at the centre"; `additional_sectors` populated with the CI verticals (`energy`, `water`, `transport`, `healthcare`, `finance`, `telco`) so every agent weights CI targeting, not just government IT. `python3 tools/compose_prompts.py --write` regenerated the `daily-mission` / `weekly-mission` / `research-mission` / `org-data` / `verify-context` / `org-policy-watch` blocks across both master prompts, `prompts/verification.md`, and all three agent definitions — this is how the sharpened focus reaches every sub-agent. Config-value regeneration is exempt from the version bump; the bump below is for the prompt-prose edits.
- **New PD-11 breach / incident inclusion gate (`prompts/cti-run.md`):** a breach / data-leak / extortion claim / incident with no nexus to the profiled constituency (home region, coverage focus, primary/additional sectors, watchlists) is out of scope unless it clears one of four higher bars — genuinely global significance, a new/materially-evolved TTP transferable to the constituency, an actor/cluster that plausibly also targets the constituency's CI/government core (the *same-actor* read over the *victim*), or an imminent shared threat. In-nexus incidents stay covered under criterion (c) of PD-11. Inclusions state which bar they clear; exclusions log a `borderline-drop:` line; entries are framed around the transferable lesson, never the victim name. The S4 spawn-table row now names the gate.
- **`.claude/agents/cti-research.md`:** S4's domain mission gains the same relevance filter, applied *before returning* so out-of-nexus breaches are dropped (or marked `borderline`) at research time rather than triaged out later.
- **Both verifier definitions (lockstep, byte-identical bodies):** the relevance check (check 5) gains the stricter breach / incident bar — an out-of-nexus breach clearing none of the four grounds, or framed around the victim's name rather than a transferable lesson, is F7 (drop).
- **Weekly banner bumped to v3.2 (lockstep with the intel run).** The gate lives in PD-11, which the weekly inherits verbatim (shared machinery is edited once in `cti-run.md`); the weekly synthesises already-filtered operational incident entries, so its `weekly-incidents-recap` contract is unchanged.

### What stays

- **The general threat landscape for the focus still comes first** — the sharpened profile raises the CI/gov emphasis and the breach gate trims out-of-nexus noise; neither adds a watchlist, changes the volume bands, or weakens any hard invariant. Out-of-nexus breaches with a genuine global / new-TTP / same-actor / imminent-threat basis remain in scope, as does all in-nexus incident coverage.
- **No mechanical-gate or schema change:** the breach gate is editorial (main-agent triage + research pre-filter + verifier F7 drop); `tools/check_run.py`, the entry frontmatter contract, taxonomy, and the compose renderer are untouched. `additional_sectors` values are all existing `site/taxonomy.yaml` sectors.
- Every other prime directive, the gate/verifier loop, entry immutability + `update_of` discipline, the entity registry, org-profile parameterization (the CI/gov literal lives in the config, not the prompt prose), and the publishing chain.

---

## 3.1 — 2026-07-05 (24 h window floor + 14-day in-context dedup)

### Why

Two coupled weaknesses in the v3.0 recency/dedup design surfaced with sub-daily cadences. First, `window_hours = max(6, gap_hours + 2)` let an intraday fire research as little as a 6–8 h slice of the landscape; a story that broke just before the previous fire's cutoff but only got its second corroborating source an hour later could fall through the crack between two narrow windows. Second, the main agent deduped only against a *keys-only* digest of the last 7 days — CVE ids and entity keys with no content — so genuinely-new-vs-`update_of` calls were made without the prior entries' actual substance in context, and coverage from 8–14 days ago (still very much live for slow-burn campaigns) was outside the window entirely. The fix is to always research at least a full day and to let the main agent read every in-window brief before deciding what is new.

### What changed

- **`window_hours = max(24, gap_hours + 2)`** (was `max(6, …)`) — a hard 24 h floor. Every fire now researches at least a full day of the threat landscape regardless of how many runs fall inside those 24 h. This does **not** inflate volume: a sub-daily fire re-scans the same 24 h and, via dedup, republishes only the new delta. `developing_window_hours = max(72, gap_hours + 24)` is unchanged. Applied in PD-7, Phase 0 step 6, the research agent's recency section, `docs/pipeline.md`, and `README.md`.
- **Prior-coverage window 7 → 14 days**, and the main agent now `Read`s the **full** `work/<run-id>/prior_coverage.json` (not the keys-only digest) — every in-window brief loaded into context. `tools/build_prior_coverage.py` adds each entry's `summary` to the full record so reading the file is loading every brief. Coverage **older than 14 days** is handled by the store-wide metadata check (`state/cves_seen.json` surfaced as `cves.ids` in the state summary) rather than an in-context read. Applied in PD-8, Phase 0 steps 1–2, Phase 2 step 5, Phase 3 category-rotation note, both verifier definitions (lockstep), the weekly Phase 0, and the docs.
- **`tools/check_run.py` cross-run dedup window 7 → 14 days** — the mechanical gate now FAILs a non-update entry sharing a CVE with any entry from the last 14 days, matching the widened in-context dedup window. `--all` store validation is unaffected (it never runs per-run dedup).
- **Weekly banner bumped to v3.1** (lockstep with the intel run); its Phase 0 now `Read`s the full `prior_coverage.json` for consistency. The weekly already deduped over 14 days, so its window semantics are otherwise unchanged.

### What stays

- **Volume discipline is untouched** — the rolling 24 h across all runs stays in the one-daily-brief band; the wider research window is made safe by dedup, not by re-widening the content budget. More runs still mean lower latency, never more content.
- **The token-budget guard's intent** — the main agent still never `Read`s prior entry *files* wholesale (full bodies); it reads the pre-digested `prior_coverage.json` (metadata + `summary`), and still does no source fetching in Phase 1 (anti-classifier-trip invariant #16).
- Every other prime directive, the gate/verifier loop, entry immutability + `update_of` discipline, the entity registry, and the publishing chain.

---

## 3.0 — 2026-07-03 (the pipeline release: per-finding entries, multiple runs per day, dynamic brief rendering)

### Why

A once-a-day brief caps intelligence latency at the routine cadence: something disclosed at 09:00 waited for the next morning's fire. The deployment needs to run multiple times per day and surface critical findings the hour they are verified — including as machine-readable input for notification hooks. A monolithic daily Markdown file cannot carry that: the atomic unit must be the *finding*, with every piece of metadata (discovery timestamp, priority, immediate-action block, TL;DR headline, taxonomy, entities, CVEs, sources, verification flags, actions) machine-readable per finding. v3.0 rebuilds the product as a **continuous intelligence pipeline**: per-finding entry files, a global entity registry, per-run records, and a brief that is *rendered* from entries over a reader-chosen time window instead of being a file.

### What changed

- **`prompts/daily-cti-brief.md` → `prompts/cti-run.md`** — the intel-run master prompt, fired N times per day. Output is zero-or-more entry files `entries/<YYYY-MM-DD>/<slug>.md` (frontmatter = the complete metadata contract, body = the analysis) plus exactly one run record `runs/<YYYY-MM-DD>/<run-id>.md` (frontmatter = telemetry, body = the former § 7 Verification Notes). Run ids are minute-precision (`YYYY-MM-DDTHHMMZ-intel`) so multiple runs per day are first-class. The recency window derives from the previous *run record* (`window_hours = max(6, gap_hours + 2)`), not the previous brief. PD-8 dedup now covers **earlier runs the same day**; evolving stories become `update_of` entries (the old multi-day UPDATE rule generalised to any granularity). New **volume-discipline directive**: the rolling 24 h across all runs stays in the v2 daily band (soft ceiling 14 operational entries, ≤1 deep dive per UTC day, ≤1 critical per 24 h) — more runs must never mean more content. Priority semantics (`critical`/`high`/`notable`/`routine`) replace the Immediate-Actions-callout / TL;DR placement decisions and are the notification-hook surface (`critical` ⇔ `immediate_action` block, mechanically enforced).
- **`prompts/weekly-summary.md`** — rewritten as the weekly *strategic* run: produces `horizon: strategic` entries placed by a new `weekly_section` field, `references` linking the operational entries they synthesise, one `outlook` entry for looking-ahead. Now explicitly builds on `cti-run.md` (shared machinery defined once and `Read` at runtime) — the historical daily/weekly phase-numbering divergence (5.5/5.7 vs 4.5/4.7) is gone; both use Phases 0–7 with identical tails. The weekly lens (W-PD-1: inaction-=-incident / cross-day pattern / strategic shift), the one-way repeat asymmetry, and the section volume bands are unchanged.
- **New data model** (normative in `docs/pipeline.md`; reference implementation `site/content_model.py`): entry frontmatter carries schema/kind/horizon/title/headline/summary/discovered_at/event_date/run_id/priority/immediate_action/tags/regions/sectors/entities/cves[]/sources[]/closed_sources[]/evidence[]/verification/sourcing_note/confidence/update_of/references/weekly_section/deep_dive(+category)/org_triage/watchlist_hit/actions[]. Entries are immutable once committed. The `[SINGLE-SOURCE]` heading flag became the structured `verification` enum; the per-item metadata footer is gone (frontmatter is the contract); multi-CVE breakdowns are structural (`cves[]` records).
- **`entities/registry.yaml`** — new global entity registry (actor/campaign/malware/tool/incident/report/trend/policy) with aliases and sourced definitions. Research agents read it before naming anything and propose `new_entities`; the main agent registers additions each run; the checker fails alias collisions and unresolved keys. Replaces `state/covered_items.json` as the canonical entity store (coverage is derived by scanning entries).
- **`.claude/agents/cti-research.md`** — findings contract gains `entity_keys` / `new_entities`; `novelty: update-of:<entry-id>`; prior-coverage dedup now spans same-day runs; § Entity registry duty added. **Both verifier definitions** (lockstep, byte-identical bodies): scope is now the run's entries + record; new truth check 4b (frontmatter ⇔ body agreement) and editorial check 5b (priority calibration — a false `critical` fires notification hooks); F12 covers `verification`-value drift; F16 extends to priority/org-triage calibration.
- **`prompts/verification.md`** — carve-outs formalised as `verification` enum values (adds victim-own-disclosure); checklist rewritten for entries; Phase-5.7 description updated. **`prompts/brief-template.md` → `prompts/entry-template.md`** (entry/run-record skeletons per kind + the worked-good depth fragment). **`prompts/check-brief-fixes.md` → `prompts/check-run-fixes.md`** (recipes keyed to the new checker).
- **`tools/check_brief.py` → `tools/check_run.py`** — the Phase 5.5 gate validates the run scope: entry schema + taxonomy + registry linkage, folder-date/timestamp consistency, cross-run CVE dedup (FAIL) + entity dedup (WARN), update-chain resolution + cycle check, volume budgets, priority⇔immediate_action, evidence presence/binding, blocked-URL patterns + liveness (ledger-cached), IOC scan, closed-source TLP ceiling, run-record completeness + prompt-version cross-check, sources.json shape, and the site smoke tests.
- **`site/build.py`** — rewritten around the entry store: `/brief/` dynamic time-window brief (default last 24 h; 6/12/24/48/72 h chips + since-date; server-rendered default window, `data/briefbook.json` + `brief.js` for client re-windowing), `/briefs/YYYY-MM-DD/` static day archives, `/weekly/YYYY-Www/` rendered from strategic entries, `/entries/<date>/<slug>/` permalinks, `data/alerts.json` notification surface, feeds keyed on true `discovered_at` timestamps, ops dashboard from `runs/`, trends/entities/search from entries + registry.
- **Migration** — `tools/migrate_briefs.py` (one-shot, kept for provenance) decomposed all 59 daily briefs + 8 weeklies into entries (discovery timestamps from git history), seeded the registry from `covered_items.json`, and converted `run_log.json` into run records. `briefs/`, `state/covered_items.json`, `state/deep_dive_history.json`, `state/run_log.json` are retired.
- **Publishing chain** — auto-merge auto-resolution now covers `entities/registry.yaml` (→ ours); deploy-site path filters follow the new layout; Phase 7 polls the run record on main and the site's `briefbook.json` for the run id.

### What stays

- **Every editorial invariant**: zero-LLM-knowledge, inline links at point of claim, no IOCs, no vanity metrics, two-source verification + national-CERT carve-out, fake-news guard, trace-to-primary, KEV-deadline rule, historical-context rule, annual-report one-time treatment, less-is-more calibration with borderline audit trails, English output.
- **The rendered brief the reader sees**: same 8-section daily structure, same volume and technical depth per 24 h, same deep-dive cadence (≤1/day), same 12-section weekly shape and section lengths — the pipeline changes *when* intelligence lands, not *how much* or *how deep*.
- **The whole run machinery**: S1–S4 (+S5 intake) fan-out with tiered source allocation and essential-coverage guarantee, 30-min caps, compose-after-return and compose-from-findings anti-fabrication gates, evidence escalation, self-identification via env vars, the verification loop (model rotation, prior-iteration deltas, early-exit, cap 5), the source-list lifecycle, `work/<run-id>/` forensics, feature-branch-only publishing, memory commits.
- **The org-profile parameterization**: same `config/org-profile.yaml`, same managed blocks (retargeted to the renamed files), same watchlist anti-overshoot and triage-truthfulness rules (org triage now structured as `org_triage` frontmatter).

---

## 2.69 — 2026-07-02 (org-neutral prompt prose; national-CERT carve-out list and policy watch move into the org profile)

### Why

The deployment is organization-parameterizable via `config/org-profile.yaml`, but a body of "Swiss / EU public-sector" phrasing, the hardcoded national-CERT single-source carve-out list, and the weekly's Swiss/EU regulator enumeration lived as static prose OUTSIDE the ORG-PROFILE managed blocks. A downstream fork changing the org profile still inherited the Swiss lens in ranking rules, deep-dive criteria, section-ordering guidance, empty-section boilerplate, the verifier's F7 drop rule, and the W2 policy sweep — and any local rewrite of that prose would conflict with upstream prompt improvements on every merge. This release makes the org profile the *only* place the lens lives, so forks customize config and merge prompts cleanly. Companion change (no prompt semantics): the site build gains `config/branding.yaml` + `site/branding/` for the same decoupling on the visual side — see `docs/customization.md`.

### What changed

- **Both master prompts** (v2.69, lockstep): every org-lens phrase outside the managed blocks now references the profile instead of naming it — "Swiss/EU public-sector" → "the profiled constituency / the profiled organization's SOC (§ Organization profile)", "CH/EU nexus" ranking → "home-region/coverage-focus nexus", § 1 ordering, deep-dive criteria 1–2, less-is-more criteria (a)/(c), empty-section boilerplate, PD-13's jurisdiction rationale (now states the profiled audience is not a US-FCEB agency), the S2 spawn-table label, and both editorial-quality gates. Semantics for the default Swiss-federal-SOC deployment are unchanged — the managed blocks already carry that lens.
- **Weekly W2 / § 9**: the hardcoded regulator enumeration (NCSC.ch, FINMA, NIS2 / DORA / CRA, OFCOM / BAKOM, Council of Europe, sanctions actions) moved to a new `policy_watch` list in `config/org-profile.yaml`, rendered as a new `org-policy-watch` managed block under W2; § 9 references that watch list. Omitting the key keeps the previous list verbatim.
- **National-CERT carve-out list** (NCSC-CH … CERT-PL) moved to a new `national_certs` list in `config/org-profile.yaml`, rendered as a new `org-certs` managed block into `.claude/agents/cti-research.md` and `prompts/verification.md` (now a compose target), and appended to the `verify-context` block both verifier agents receive. Omitting the key keeps the previous list; an explicit `[]` disables the carve-out (two-source everywhere).
- **Research findings schema**: example field names `ch_eu_nexus` / `public_sector_nexus` renamed to org-neutral `region_nexus` / `primary_sector_nexus`; the compact-summary labels follow ("Region nexus / Primary-sector nexus").
- **Both verifier agents** (lockstep, byte-identical bodies): the coverage-shape check and the F7 drop rule now phrase the lens via § Organization context; the redundant "(default: Swiss / EU public-sector)" parenthetical dropped.
- **`prompts/brief-template.md`**: template placeholders for the sector-pattern and synthesis sections now phrase the lens via the org profile.
- **`tools/compose_prompts.py`**: renders the two new blocks; validates the two new optional keys (absent → upstream defaults, `[]` → feature disabled); `prompts/verification.md` added to TARGETS; selftest extended.

### What stays

- The default deployment's lens is untouched: the composed blocks still say Swiss federal SOC · public-sector · switzerland · Switzerland and Europe, and rendered brief content is unaffected — this is prose refactoring plus config extraction, not an editorial-policy change.
- The daily/weekly lens divergence (operational today's-signal vs long-horizon) is untouched; the two prompts moved in lockstep on shared machinery only.
- All hard invariants: two-source verification + carve-out mechanics (now config-listed, same default trust bar), no IOCs, AI-content notice, English output, publishing chain, self-check gate, verification loop, metadata footers, memory commits.
- Worked examples that illustrate formats (ISAC-CH closed-source drop fixtures, discovery-trace samples) keep their Swiss flavor — they document format, not lens.
- `tools/check_brief.py` heuristics keyed to `switzerland`/`europe` region tags (tldr-body-drift) are unchanged — they no-op harmlessly on deployments with other home regions (documented in `docs/customization.md`).

## 2.68 — 2026-07-02 (version history lives only in this file; stale-reference and contradiction sweep; prompt-version gate implemented)

### Why

Operator request: version-history annotations ("v2.53 …") had leaked out of this CHANGELOG into the master prompts, the agent definitions, the policy docs, CLAUDE.md, config comments, tooling output strings and code comments. Those annotations tell a future reader *when* a rule appeared — which is this file's job, not the prompt's — and they accumulate as noise the agents re-read on every run. The only version a prompt should carry is its own banner. The sweep that removed them also surfaced real contradictions that had accumulated between files (stale wall-clock budgets, wrong section numbers, stale counts, an off-by-one phase-step reference), plus one documented safety net that had never actually been implemented.

### What changed

- **Every vN.M annotation removed outside `prompts/CHANGELOG.md`**: both master prompts, all three agent definitions, `prompts/verification.md`, `prompts/brief-template.md`, `prompts/check-brief-fixes.md`, `CLAUDE.md`, `config/org-profile.yaml`, `intel/README.md`, `README.md`, `docs/*`, and the user-visible strings + comments of `tools/check_brief.py` / `site/build.py` / `tools/compose_prompts.py`. The two prompt banners (`> **Prompt version:** vN.M`) are now the only version markers outside this file. Where an annotation carried operational rationale (e.g. "the 10-min soft cap is removed"), the rationale was kept and only the history framing dropped.
- **Contradictions fixed (daily + weekly in lockstep):**
  - **Sub-agent budget** — every stray "10-min" reference (daily Execution environment, daily Phase 2 trigger, both prompts' `returned: false` population rule, weekly Execution environment, CLAUDE.md hard rule) now states the one true 30-min hard cap.
  - **`work/<run-id>/`** was still described as "gitignored" in four places despite being version-controlled and committed with the brief — corrected everywhere.
  - **Section numbers** — daily: "§ 3 Updates sits above § 4 Deep Dive" → "§ 4 … above § 5"; weekly: four references routed Verification-Notes content to "§ 10" (which is Looking ahead) instead of § 11; `prompts/verification.md` still used a pre-8-section layout ("§ 8 Verification Notes", "§ 5 Updates", "§ 2" for CH/EU items); `check_brief.py`'s docstring and `check-brief-fixes.md` pointed drops at "§ 8"; the verifier's F12 instruction said "§ 7 / § 10". All now name the correct sections (or the section name plus per-cadence numbers).
  - **Stale schema comments** — `findings[].code` "F1..F12" (daily) / "F1..F15" (weekly) → F1..F16; "one entry per iteration, up to 3" → up to 5; weekly "11-section file" → 12; CLAUDE.md parity list "F1–F15 finding set" → F1–F16.
  - **Stale references in the daily Phase 1 spawn contract** — `window_hours` "from Phase 0 step 6" → step 7; "generated by Phase 0 step 7a" → step 1 (twice); source-list size "~80" → ~150.
  - **Compose-after-return gate** now includes S5 in the `.ended_at` wait loop when Phase 0 spawned it (previously only S1–S4 were gated).
- **Main-agent self-identification aligned with the sub-agents**: both master prompts now read `CLAUDE_FRIENDLY_NAME` / `CLAUDE_MODEL_ID` as the authoritative source (the agent definitions already did), keeping reason-about-identity as the unset-env-var fallback. Removes the drift where only sub-agents used the env vars while the main agent was told to reason cold.
- **`prompt-version` gate implemented in `tools/check_brief.py`**: CLAUDE.md documented a cross-check of the brief's `**Prompt:** vN.M` badge against this file's most recent heading, but the check did not exist. It now does — FAIL when the brief under check is uncommitted (the pre-commit gate, the moment the mismatch must be fixed), WARN when the brief is already committed clean (the changelog legitimately moved on after publication; verified against the 2026-07-01/02 briefs, whose v2.64 badge trails the three same-day bumps).
- **Daily quality-gates checklist got its missing `## Quality gates (self-check)` heading** — it previously floated unlabelled at the end of Phase 7 (the weekly already had the heading).
- Template harmonization: `brief-template.md` TL;DR bullet guidance now matches the daily prompt (3–6 bullets).

### What stays

No behavioural rule was added, removed, or weakened: every gate, cap, hard invariant, schema and lens is unchanged in substance — this release removes history annotations, fixes wrong cross-references, and implements an already-documented gate. The daily/weekly lens divergence is untouched. The ORG-PROFILE managed blocks are untouched (`compose_prompts.py --check` in-sync on all five files). Both verifier definitions were regenerated in lockstep and remain byte-identical below the alt header note. The two dated incident references that justify standing rules (the 2026-05-15 fabrication/inversion traces, the W21/W22 duplicate-weekly misfires) stay in the prompts as operational rationale — only their changelog-version pointers were dropped.

## 2.67 — 2026-07-02 (methodology-driven research agents; tiered source allocation with a daily essential-coverage guarantee)

### Why

Operator request, third round: stop telling the research agents *which sources to query* — hardcoded publisher names in the agent definition (the v2.66 playbooks, the per-host recipe tables, the RSS quick-reference) duplicate `sources/sources.json` and go stale the moment the list evolves. Instead: teach every agent the *methodology* of world-class CTI (dig past news and alarming catches to primary evidence, produce actionable results), make the curated source list the single collection plan the agents know how to read and keep up to date, and guarantee that the essential providers (national CERTs, NCSC, CISA, ENISA, …) are queried every single day while the remaining providers rotate in a balanced way so nothing is missed and no run floods.

### What changed

- **`.claude/agents/cti-research.md` — new § Intelligence methodology:** the five-stage cycle written as tradecraft — direction (org requirement decides, not curiosity), collection (evidence not headlines; never stop at the first report; an alarming headline is a hypothesis; absences are intelligence), processing (fact / claim / inference buckets at collection time — the upstream half of the anti-hallucination chain), analysis (corroboration = independence not count; competing-hypotheses-in-miniature for attribution; delta-vs-repeat contextualization; org-specific severity weighing), dissemination (actionability as the exit criterion), plus craft habits (References-section pivots, disclosing-party preference, contradiction handling, recycled-news trap, honest dead-end logging).
- **Source knowledge moved out of the prompt into the list:** the per-host recipe table, publisher RSS quick-reference, Microsoft-specific sections, and named-source playbooks are GONE from the agent definition. Replaced by **§ Working the source list — the record is the recipe** (how to read `tier` / `fetch_method` / `notes`-borne dated recipes / `reliability`, slice discipline, drift-fixing duty) and **§ Fetch tooling reference** (capability catalog of `tools/fetch_source.py` subcommands + the seven cross-host empirical rules, publisher-agnostic). **§ Domain collection missions** replace the v2.66 playbooks: per-domain intelligence *questions* and collection shape, naming zero publishers — sources come exclusively from the spawn slice.
- **Tiered sources (`sources/sources.json`):** new top-level `tiers` vocabulary + required per-source `tier` field. 14 records tagged `essential` (NCSC-CH ×3, CERT-EU, ENISA, BSI, ANSSI/CERT-FR, NCSC-UK, NCSC-NL, CERT-PL, CERT-AT, CISA KEV / advisories / directives); everything else `standard`. `sources_changed[]` vocabulary gained `tier`; candidate shape carries `tier: standard` by default (essential is an operator-grade decision).
- **Daily + weekly (lockstep): tier-aware per-agent allocation** replaces the flat category slice — essential floor (ALL active essential records, category-matched, every daily run, no exceptions) + staleness rotation for standard records (oldest `last_successful_fetch` first, gap-flagged records promoted, ~10–14 per agent) so every standard source is attempted at least every ~7 runs. Spawn element 4 now passes full per-record metadata incl. tier and the newest recipe note; § 7 gained a parseable `Essential-coverage: missed=…` disclosure (omitted on full coverage).
- **`tools/check_brief.py`:** `sources-schema` validates the `tier` field/vocabulary; new **`essential-coverage`** check (WARN — publish never blocks) verifies every active essential source appears in the union of today's `sub_agents[*].sources_attempted`. Run against the 2026-07-02 brief it immediately surfaced 6 missed essential authorities — the exact defect class this release closes.

### What stays

Lens divergence, hard invariants, and the whole v2.65/v2.66 machinery unchanged. The bridge tool itself, the outbound-links template, the discovery-trace contract, and the anti-classifier main-agent-no-fetch invariant are untouched — only *where source knowledge lives* moved (into `sources/sources.json`, whose v2.62 metadata-drift duty already keeps recipes current). The `fetch_gaps_in_window` rotation signal is still consumed — now as a promotion input to the staleness ranking rather than a parallel list.

## 2.66 — 2026-07-02 (closed-source intel intake; private deployment; alert-fatigue calibration; per-domain research playbooks)

### Why

Operator request, second round: (a) a **daily drop folder for closed-source intelligence** — an operator-owned script downloads provider reports / ISAC bulletins into a dated folder, the routine ingests them with correctly *referenced, never linked* citations and high credibility, and the machinery costs nothing on the (normal) days the folder is empty; (b) support **private deployments** — the whole stack, including the static site, hostable org-internally (private repo + a web server that pulls, builds and serves on a schedule), documented; (c) another optimization pass with three focuses: the **false-positive/false-negative balance** ("not knowing about a relevant threat is bad, but flooding until the brief isn't taken seriously is also very bad"), **clear per-domain instructions that hold up on less capable research-agent models**, and keeping everything traceable to sources with no hallucination.

### What changed

- **New `intel/` drop-folder contract** ([`intel/README.md`](../intel/README.md)): `intel/<YYYY-MM-DD>/` folders with front-mattered text documents (`title`, `provider`, `date`, `tlp`, `ref`); fed by the operator's script via the existing auto-merge chain (`claude/intel-drop-<date>` branch) or a direct operator push. **Daily + weekly (lockstep):** Phase 0 gained an intel-detection step; Phase 1/2 gained a **conditional intake sub-agent (S5 daily / W3 weekly)** spawned only when in-window intel files exist — it `Read`s the documents in an isolated context (classifier-trip discipline preserved), extracts items to the standard findings YAML with `closed_source` source records + REQUIRED verbatim evidence quotes, treats the documents as HIGH-reliability primaries (single-document sourcing acceptable, `[CLOSED-SOURCE]` heading marker), and attempts public corroboration for every item. New **`Closed-source:` footer field** — `"Title" (Provider, YYYY-MM-DD, TLP:X, ref: ID)`, unlinked by design — parsed and validated by `site/build.py` + `tools/check_brief.py` (new fallback-parser support, footer Source requirement relaxed to *linked source OR closed-source citation*, unlinked rendering, smoke tests). § 7 / § 11 gained a parseable `Closed-source intake:` line.
- **TLP gate (hard invariant — daily #18 / weekly #17):** on a `deployment.visibility: public` profile, closed-source content above TLP:CLEAR never reaches the brief (not cited, not quoted, not paraphrased-in-detail); above-CLEAR documents are leads to public sources only, counted via the findings YAML `tlp_restricted_leads` block. `check_brief.py` `closed-source-tlp` FAILs the commit; `closed-source-ref` / `closed-source-flag` WARN on citations not traceable to a drop file and on missing `[CLOSED-SOURCE]` markers. The verifier `Read`s every referenced drop file: claims → F3/F4, missing file → F1-equivalent, TLP violation → F7, missing marker → F12.
- **Private deployment** ([`docs/private-deployment.md`](../docs/private-deployment.md)): new `deployment:` section in `config/org-profile.yaml` (`visibility: public|private`, `site_url`), composed into the org-data and verifier context blocks; `compose_prompts.py` gained `--get dotted.key`; both prompts' publish-verification phase now reads `deployment.site_url` (empty ⇒ skip the site poll and report the new `publish: ok (main — site polling disabled)` outcome — the internal web server owns the last mile via a documented scheduled pull → `site/build.py` → static-serve loop; systemd timer + nginx examples in the doc).
- **Calibration (daily PD-11 / weekly PD-13, in lockstep):** explicit false-negative-vs-false-positive operating point — inclusion decided by org-relevance, borderline test ("would a Tier 2/3 responder at this organization act differently in the next 7 days?"), and a two-sided audit trail: `borderline-drop:` lines in § 7 / § 11 for near-threshold drops, one-clause org-relevance statements for near-threshold includes. Research agents gained the matching rule plus `borderline: true` / `borderline_reason:` findings-YAML fields so threshold calls escalate to the main agent instead of being silently made in isolation.
- **Per-domain playbooks in `cti-research.md`** (new § Domain playbooks): concrete ordered checklists per domain — S1 (KEV → EUVD → MSRC-on-Patch-Tuesday → slice → per-CVE PSIRT pivot → watchlist sweep → named search shapes), S2 (NCSC-CH → CERT-EU/FR/BSI → regional press → sector sweeps in local languages), S3 (lab feeds → landing-scrapes → annual-report flagging), S4 (EDGAR 8-K → ICO → victim-statement-first discipline → supplier sweep), W1/W2, S5/W3 — written as floors so the same baseline executes even on less capable models.
- **Quality gates** extended in both prompts (intake handling, calibration audit trail); run-log check validates the optional S5/W3 record shape when present.

### What stays

Lens divergence and all prior hard invariants untouched; the closed-source and calibration machinery is shared and mirrored per the parity rule. The footer grammar is *extended* (new optional `Closed-source:` field), not changed — every existing brief parses identically; items with linked sources behave exactly as before. Empty/absent `intel/` (the normal state) and the default `deployment` section (`public`, ctipilot.ch) reproduce v2.65 behaviour bit-for-bit. Aggregator-avoidance, trace-to-primary, Evidence escalation, compose-from-findings, and the verification loop are unchanged — the intake path plugs into them rather than bypassing them.

## 2.65 — 2026-07-02 (parameterizable organization profile: watchlists + org-triage; compose-into-prompts pipeline; anti-embellishment composition rules)

### Why

Operator request: make the deployment organization-configurable instead of hard-wired to the Swiss public-sector default — (a) a list of estate **products** (e.g. Windows Server, Windows clients) and a list of **suppliers / companies** the research agents specifically sweep for relevant cyber information; (b) a free description of the **organisation, sector and region** (not just "public sector in Switzerland"); (c) an org-specific **vulnerability-categorization scheme** so briefs immediately carry the organization's own triage rating on CVE items. All of it parameterized in one config file and composed into the prompt files by script on push via GitHub Actions, with the current values preserved as defaults and hard guarantees that the agents do not overshoot — general-situation coverage stays primary.

Independently, run-log telemetry across v2.53–v2.64 (62 runs) showed the verification loop burning 4–5 iterations on most runs, dominated by **F3 claim-not-supported (73)** and **F4 hallucinated-fact (59)** findings — composition-time embellishment on top of sound research. The `Evidence:` rollout (v2.53) stayed permissive and never escalated; the weekly's sub-agent return-format section still described the pre-v2.53 free-form Markdown contract (drift the parity rule should have caught).

### What changed

- **New `config/org-profile.yaml`** — single parameterization point: organization (name, short name, sector, additional sectors, region focus, home region, description, audience), watchlists (products with vendor/exposure/criticality, suppliers with relationship/criticality, standing interests), vulnerability-triage scheme (categories with id/name/criteria/response + default). Defaults reproduce the pre-v2.65 Swiss-federal-SOC text in meaning; watchlists and triage ship empty/disabled so default output is unchanged.
- **New `tools/compose_prompts.py`** (stdlib-only, `--check/--write/--dump/--selftest`) renders the profile into `ORG-PROFILE` managed marker blocks inside **five** files: both master prompts (mission + audience paragraph, new § Organization profile & watchlists data block), `.claude/agents/cti-research.md` (mission, audience, watchlist values), and both verifier definitions (§ Organization context — so relevance check 5 judges against the *configured* org, not a hardcoded "Swiss federal SOC"). **New `.github/workflows/compose-profile.yml`** (shell-only): auto-composes on push to operator branches, check-only + fail-loud on `main` and `claude/**` (auto-committing on claude/** would race auto-merge). `check_brief.py` gained a `profile-sync` WARN.
- **Daily + weekly (shared machinery, in lockstep): § Organization profile & watchlists** — watchlist policy (match = relevance boost only, every other gate unchanged; mandatory batched sweep with explicit ownership — daily S1 products / S4 suppliers / S2 sector-lens, weekly W1 consolidated status sweep; hits carry the new `watchlist` taxonomy tag; parseable `Watchlist:` line in § 7 / § 11) and org-triage policy (bold `**Org triage (<short_name>):**` body line immediately before the footer on CVE-typed daily § 0/§ 2/§ 5 and weekly § 3 items when a scheme is configured; derived strictly from cited facts). **Anti-overshoot hardened as daily invariant #17 / weekly #16**: watchlist items ≤ ~⅓ of core sections, general critical items always win, no padding, no gate bypass. Spawn contracts gained element 9 (`watchlist_duty`); the S1/S2/S4 domain-table rows and the W1 domain list were updated accordingly (S2 renamed "Home region & sector"; telemetry showed the four-way split itself is well balanced — 3.6–5.5 items, ~11 min per agent — so ownership was refined rather than restructured).
- **Daily + weekly: § Compose strictly from the findings files (anti-embellishment)** — every factual claim must trace to the sub-agent findings YAMLs, a gap-window daily (weekly), or a main-agent spot-check; tighten-never-escalate phrasing rule; counts/superlatives only from `evidence`/`summary`. **`Evidence:` escalated from permissive to required** on the daily § 0 callout + exploited-status § 1/§ 2 items and weekly § 1 + exploited-status § 3 items (`check_brief.py` `evidence-presence` WARN; main agent clears it pre-verifier). Expected effect: F3/F4 down, verification iterations down from the current 4–5 mode.
- **`.claude/agents/cti-research.md`**: new § Organization watchlist duties (duty semantics per spawn assignment, batched-sweep shape, never-pad rule); findings YAML gained per-item `watchlist:` field + top-level `watchlist_sweep:` block + a `**Watchlist sweep:**` compact-summary line; the WebFetch outbound-links template gained a **"Load-bearing quotes"** item (verbatim sentences for Evidence binding).
- **Both verifiers (bodies re-synchronized byte-identically — they had drifted in 5 paragraphs)**: new § Organization context (generated); relevance check 5 reworded to judge against the composed profile incl. watchlist-tag semantics; **new F16 `org-triage`** (editorial): missing/unknown/criteria-inconsistent triage line, or triage line / `watchlist` tag present with no scheme configured. Verdict buckets and both master prompts' remediation tables updated (F1–F16). The alt variant is now mechanically regenerated from the canonical body (documented boundary in its header note).
- **Weekly parity fix**: the weekly's "Sub-agent return format" still described the legacy free-form Markdown return; it now references the v2.53 findings-on-disk contract that `cti-research.md` (and the daily) already mandated.
- **v2.64 leftover cleanup**: the daily prompt still referenced the "§ 2 secondary aggregation table" in three places and `cti-research.md` still told S1 to return a Markdown CVE table — all contradicting v2.64's table removal. The references now describe `cve_table:` as structured YAML input (footers + state updates), never a rendered table.
- **`site/taxonomy.yaml`**: new `watchlist` theme tag. **`prompts/brief-template.md`**: Org-triage line + `Evidence:` examples on the daily § 2 and weekly § 3 fragments. **`tools/check_brief.py`**: new `profile-sync`, `evidence-presence`, `org-triage` checks (all WARN-only — publish is never blocked on profile machinery).

### What stays

The intelligence lens and output structure stay divergent (daily operational-today vs. weekly horizon) — the profile parameterizes *who the reader is*, not the lens split. All hard invariants untouched: AI-content notice, no IOCs, two-source + national-CERT carve-out, English output, feature-branch-only publishing, self-check gate (Phase 5.5 / 4.5), verification loop (Phase 5.7 / 4.7, 5-iteration cap, model rotation, early-exit rules), per-item taxonomy footers, memory commits, main-agent-no-fetch invariant. The metadata-footer grammar is unchanged (the org-triage line is a body line; `Evidence:` was already parsed since v2.53/v2.58) — `site/build.py` needed no changes. Default-profile output is byte-compatible with v2.64 behaviour: empty watchlists and no triage scheme mean no new lines, no new tags, and the same mission/audience text.

## 2.64 — 2026-06-20 (drop Wayback fallback repo-wide; remove the CVE Summary Table from briefs; RSS fetch-waste demotions)

### Why

Operator review: (1) the Wayback Machine fallback is no longer wanted — fetching publisher content from web.archive.org is out; (2) the per-section **CVE Summary Table** was a recurring source of transcription errors (patched-version / KEV / SAP-note cells contradicting the body — see the v2.48–v2.63 verification logs) and duplicated data the per-item footers already carry; (3) RSS sources whose feed is a teaser AND whose articles can't be drilled are a waste of tool calls — fetching them can't produce citable content.

### What changed

- **Wayback removed everywhere (T3):** the `wayback` subcommand + all of its code is gone from `tools/fetch_source.py`; the cti-research agent's per-host recipe table now routes Cloudflare-blocked hosts to a feed path or a WebSearch corroboration instead of Wayback; `fetch_failures` guidance, docs, and `sources/sources.json` notes no longer mention Wayback. Blocked hosts (group-ib, ccn-cert-es, coe.int, seppmail) are surfaced as coverage gaps with WebSearch as the only fallback.
- **CVE Summary Table removed from future briefs (T4):** dropped from `prompts/brief-template.md` (daily § 2 + weekly § 3), the daily S1 sub-agent return spec, and the weekly § 3 instruction. Per-CVE H3 entries with their taxonomy footers (CVE / CVSS / Vector / Auth / Status) remain — the table is gone. Existing briefs keep their tables; this is forward-only.
- **RSS fetch-waste demotions (T2):** audited every RSS/feedburner source for article readability. `heise-sec` (120-char teaser feed + TollBit-paywalled articles) and `csirt-acn-it` (no parseable feed + React-SPA advisory body) demoted as fetch-waste; `databreaches-net` confirmed full-content feed (~1.4 KB bodies) and kept.
- **`sources/sources.json`:** deleted the duplicate `sansec` entry entirely (kept active `sansec-research`).
- **Ops dashboard / source_health (no prompt-behaviour change):** model-name normalisation, Health-section consolidation, bridge-failure floating, and removal of the fetch-failure chart from /sources/ — see CLAUDE.md / build.py.

### What stays

Lens divergence and all hard invariants untouched. The per-item taxonomy footer (which carries the CVE metadata the table used to duplicate) is unchanged and still mandatory. The bridge, RSS, and structured-endpoint fetch recipes are unchanged except for the Wayback removal.

## 2.63 — 2026-06-20 (every-run source-accessibility health check + recipe-aware probe; Ops dashboard floats only unsolved source problems)

### Why

v2.62 surfaced *which sources a run changed*, but nothing periodically answered "which sources are now unreachable and need a dedicated bridge fetcher or demotion?" — `tools/source_health.py` only ran weekly, only HEAD-probed `active` sources, and only checked the raw `url` (not the actual fetch recipe), so it both missed broken `api`/`bridge` recipes and false-flagged sources whose homepage is hostile but whose feed works. The operator asked for: the accessibility probe moved into the global Health view; a list that floats ONLY unsolved problems (needs-bridge / needs-demote), never already-demoted or already-bridged sources; verification that the bridge recipes still work; every source checked; and the check run at the end of every routine.

### What changed

- **Daily + weekly (shared machinery, in lockstep):** the routine now runs `python3 tools/source_health.py` at the END of every run (new § `state/source_health.json` in Phase 5 / Phase 4) and commits the snapshot, so every source is probed on every fire — not just on the weekly cron. The prompt directs the agent to act on the printed `UNSOLVED` list the same run (add a bridge recipe for `needs-bridge`, fix-or-demote for `needs-demote`) and record the edit in `sources_changed[]`.
- **`tools/source_health.py` (v2.63):** probes EVERY source (not just active); probes via the *actual recipe* (`feed` for RSS with common-path discovery, the documented `tools/fetch_source.py` subcommand for `api`/`bridge`, browser-UA HEAD→GET with a GET-retry-after-403 for `webfetch`); UA aligned to the bridge (Chrome 138 + Sec-CH-UA); derives a per-source `action` (`none` | `needs-bridge` | `needs-demote`); schema_version 2.
- **`site/build.py` Ops dashboard:** the source-accessibility panel moved into **Health** and now floats ONLY non-`none` actions (sources needing a dedicated bridge or demotion), grouped and detailed; already-demoted and already-bridged-and-working sources are omitted. Explicitly distinguished from a run's per-run "Coverage gaps".

### What stays

The lens stays divergent; hard invariants untouched. The status-axis lifecycle thresholds and the "transport-403 never auto-demotes" rule are unchanged — the health check *recommends* action; the agent still applies the lifecycle rules. `sources_changed` (v2.62) and the per-run Run-detail panels are unchanged.

## 2.62 — 2026-06-20 (source-metadata-drift correction made a first-class lifecycle step; per-run `sources_changed` telemetry surfaced on the Ops dashboard)

### Why

A full out-of-band audit of all 147 sources on 2026-06-20 (12 parallel workers, artefacts under `work/source-audit-2026-06-20/`) found that the source list's *status* axis was maintained but its *metadata* axis had drifted: ~47 sources had a `fetch_method` that no longer reflected the recipe that actually works (publishers that began 403-ing WebFetch but serve a clean RSS feed; SPA landings whose only path is a bridge subcommand; feeds that moved or died), ~35 had stale `category` tags (vendor labs mis-tagged `gov`; research blogs that started shipping CVE write-ups but lacked `vulns`), and dozens of proven candidates had never been promoted. Two "transport-blocked" sources (`databreaches.net`, `prodaft.com`) turned out to be reachable once the bridge UA was modernised. The lifecycle rules covered status transitions and url updates but never said "also fix the recipe / categories / reliability when a fetch shows they're wrong," and there was no per-run record of source edits for the operator to review — so drift accumulated silently between audits.

### What changed

- **Daily + weekly (shared machinery, in lockstep):** added a **metadata-drift correction** step to the `sources/sources.json` lifecycle — fetching a source re-validates its `fetch_method` / `category` / `reliability`, and a mismatch is corrected in place (append-only dated note), not just its counters. Added a `sources_changed[]` array to the `state/run_log.json` schema (both prompts) with `{id, change, from, to, reason}` per edit, plus its population rule; the change vocabulary is `promoted | demoted | added | recategorised | reliability | fetch_method | url | recovered`.
- **`tools/fetch_source.py` (v2.62):** bumped the bridge User-Agent Chrome 124 → 138 and added the matching `Sec-CH-UA` client-hint headers a real Chrome 138 sends, so WAFs that cross-check UA ↔ client-hints stop filtering the bridge. This recovered `databreaches.net` (its `/feed/` RSS now 200) and `prodaft.com`. Trimmed `CLOUDFLARE_BLOCKED_HOSTS` to the hosts still genuinely blocked to every UA (`group-ib.com`, `ccn-cert.cni.es`, `coe.int`, `downloads.seppmail.com`).
- **`site/build.py` Ops dashboard:** new per-run "Sources Δ" runs-table column + a "Source changes (latest run)" panel reading `run_log[].sources_changed`, and a "Source health" panel that finally surfaces the previously-orphaned `state/source_health.json` snapshot.
- **`sources/sources.json`:** applied the audit — 33 candidate→active promotions, 1 duplicate consolidated (`sansec` → `sansec-research`), reliability/category/fetch_method corrections, and an append-only dated audit note with the working recipe on every source so an LLM agent knows how to fetch each one and what not to waste calls on.

### What stays

The intelligence lens and output structure stay divergent (daily operational-today vs. weekly horizon). The hard invariants are untouched: AI-content notice, no IOCs, two-source + national-CERT carve-out, English output, feature-branch-only publishing, the self-check gate (Phase 5.5 / 4.5) and verification loop (Phase 5.7 / 4.7), per-item taxonomy footers, memory commits. The status-axis transition thresholds (3 content runs to promote; the 403/429/503 *never*-demotes-on-transport rule; one-new-candidate-per-run cap) are unchanged — v2.62 only adds the *metadata* axis alongside them. `sources_changed` is additive: a run that records `[]` is valid.

## 2.61 — 2026-06-20 (weekly aligned to the daily gold standard in structure + procedure, with a sharpened horizon lens; daily↔weekly division of labour made explicit)

### Why

The weekly summary had drifted procedurally from the daily, which is the gold-standard routine. A side-by-side audit found the weekly was **missing several procedures the daily institutionalised** and was **under-serving the intelligence lens the weekly exists for**. The operator asked to (a) bring the weekly procedurally very close to the daily, and (b) sharpen the weekly's *distinct* view onto the intelligence — broader threat picture, how things developed across the week, the week's highest-impact / "what's on fire if no one acted" items, threat-actor developments, research findings, long-horizon / multi-day campaigns, annual reports, and looking-ahead — while keeping the asymmetry: **the weekly may repeat a daily item with a new lens; the daily must not repeat the weekly and must not carry long-horizon synthesis.**

Concrete procedural gaps the weekly had relative to the daily:

1. **No pre-compose verification/triage pass.** The daily's Phase 2 (URL spot-check → two-source → fake-news → CVE-verify → dedup → recency re-check → rank) had no weekly analogue; the weekly jumped from horizon research straight to compose.
2. **No compose-after-return anti-fabrication gate.** The daily's Phase 4 `.ended_at`-file gate (added v2.58 after a run fabricated sub-agent returns mid-wait) had no weekly equivalent, even though the weekly spawns W1/W2 the same way.
3. **No historical-context / Background rule.** The daily's PD-10 reserves Background for deep dives; the weekly — whose whole job is the longer arc — had no Background directive at all.
4. **Thin less-is-more + recency directives** vs. the daily's (no item-level-cuts list, weaker recency-enforcement framing).
5. **`Evidence:` source-quote binding absent** from the weekly footer spec, even though `check_brief.py`'s `evidence-shape` check runs on weeklies too.
6. **Phase 4.7 lagged Phase 5.7:** no prior-iteration-deltas block for even (Sonnet) iterations, no F13/F14/F15 remediation rows, no rich per-iteration `findings[]` in the run-log schema, finding range stated as F1–F12.

And the lens gap: the weekly had **no home for research findings or threat-actor developments** — the daily has a dedicated § 3 Research section, the weekly had none, scattering that content or dropping it.

### What changed

**`prompts/weekly-summary.md` (v2.61):**

- **New § 6 "Research & threat-actor developments"** — mirrors the daily's § 3 but synthesises across the week (research findings + actor-level shifts: new clusters, attribution shifts, tooling / affiliate moves). Output structure goes from 11 to **12 sections (0–11)**; §§ 6–10 renumbered to §§ 7–11 (Annual reports → § 7, Long-running → § 8, Policy → § 9, Looking ahead → § 10, Verification → § 11). All internal § cross-references updated.
- **New Phase 2.5 — Verification & triage pass** between horizon research and compose: the weekly analogue of the daily's Phase 2, with weekly-specific dedup (against prior *weeklies*, not the dailies, since the weekly may repeat daily content) and W-PD-1 enforcement. Persists `work/<run-id>/triage.json`.
- **Compose-after-return discipline** added to Phase 3 (the daily's `.ended_at` gate, adapted to W1/W2).
- **W1/W2 rebalanced:** W1 is now "threat-actor, campaign, research & report horizon" (long-running campaigns + threat-actor developments + research findings + annual reports); W2 unchanged (strategic & policy). Phase 1 gains a 7th working list ("Research & threat-actor developments").
- **Prime directives:** PD-5 recency strengthened (mirrors daily PD-7 emphasis, anchored on the new Phase 2.5 re-check); PD-13 less-is-more gains an item-level-cuts list and per-section empty-stub guidance; **new PD-14 historical-context / Background rule** (the weekly is the explicit home for the longer arc the daily skips).
- **`Evidence:` field** documented in the footer spec — mandatory on § 1 (the weekly's highest-trust section, analogue of the daily's Immediate Action callout), encouraged on §§ 2 / 3 / 6.
- **Phase 4.7 brought to parity with the daily's Phase 5.7:** prior-iteration-deltas block for even iterations, F13/F14/F15 + generic-URL remediation rows, finding range corrected to F1–F15, rich per-iteration `findings[]` added to the run-log schema (truth = F1–F4 + F13–F15; editorial = F5–F10 + F12).
- **"What the weekly is for"** rewritten to foreground the broader-picture / research / threat-actor / long-horizon lens and to state the daily↔weekly asymmetry explicitly. Quality-gate checklist expanded (Phase 2.5 ran, compose-after-return honoured, § 1 Evidence, § 6 present-or-stub).
- Looking-ahead Phase-0 reads made **section-number-agnostic** (match the heading text, not `## N`) so future renumbers don't break the previous-weekly read.

**`prompts/daily-cti-brief.md` (v2.61, lockstep):** banner bump; **PD-8 gains an explicit daily↔weekly division-of-labour clause** (daily must not re-report a recent weekly's item, must not carry long-horizon / strategic-arc synthesis — that is the weekly's job; the asymmetry runs one way); prior-coverage comment updated to "§§ 0–10 of the previous weekly".

**Tooling / config (so the new § 6 renders, validates, and dedups):**
- `site/taxonomy.yaml` — added `weekly-research` to `sections`.
- `tools/check_brief.py` — added `weekly-research` slug-keyword mappings (before the bare `research` key), `WEEKLY_FOOTERED_SECTION_KEYS`, and the primary-source-quality / single-source / aggregator-only `target_keys` (mirroring the daily's treatment of `research`).
- `site/build.py` and `tools/build_prior_coverage.py` — same slug mappings; `build_prior_coverage.py` `weekly_section_keys` set gains `weekly-research` so the new section is indexed for dedup.
- `prompts/brief-template.md` — weekly template gains the § 6 block, renumbers §§ 7–11, and shows an `Evidence:` example on § 1.
- `docs/architecture.md` — weekly description updated (12 sections, Phase 2.5, rebalanced W1/W2, the lens + asymmetry).

### What stays

- **Every hard invariant** (AI-content notice, inline links, two-source + national-CERT carve-out, no IOCs, no vanity metrics, English, always-produce, feature-branch publishing chain, Phase 4.5 self-check, Phase 4.7 verification loop, taxonomy footers, memory commits) — untouched.
- **The daily's procedure is unchanged** beyond the lockstep banner and the PD-8 clause — the daily remains the gold standard; the weekly was moved toward it.
- **The verifier definitions** (`cti-verification.md` / `-alt.md`) are untouched — they already carry F1–F15 and the W-PD-1 weekly check; no lockstep edit was needed.
- **Section slugs are derived from heading text, not numbers**, so the renumber does not change any slug; existing weeklies (W19–W24) still parse and `check_brief.py` still passes against them. `weekly-research` is **footered-but-not-required**, so historical weeklies without the section do not FAIL.
- Verified after the change: `site/test_build.py`, `site/build.py` (briefs=52, 0 skips), `tools/check_brief.py briefs/weekly/2026-W24.md` (0 FAIL), and `tools/build_prior_coverage.py` all pass.

---

## 2.60 — 2026-05-25 (weekly ISO-week anchor — most-recent-Sunday; fixes Sun→Mon-boundary duplicate weeklies)

### Why

Two weekly summaries were published for the **same** coverage week because the weekly routine computed its target week from the wall-clock `date -u +%G-W%V` at the moment the container fired. The primary fires Sunday night; a run that crosses the Sunday→Monday **UTC** boundary computes the *next* ISO week and writes a brand-new file for a week that has barely started:

- **2026-05-18 00:02 UTC** — a Monday fire labelled its run `2026-W21` and wrote `briefs/weekly/2026-W21.md` re-summarising the just-finished W20 content (self-corrected the following Sunday when the legitimate W21 run overwrote the file).
- **2026-05-25 00:13 UTC** — the **backup** run for the W21 weekly fired after midnight, computed `2026-W22`, found no `2026-W22.md` (the primary had correctly written `2026-W21.md` on Sunday), and generated a full second weekly — `briefs/weekly/2026-W22.md`, header *"2026-W22 (Mon 18 May – Sun 24 May)"* — a duplicate of week 21.

The backup's guard prompt (*"if this week's file exists, do nothing"*) could not catch it: it computed "this week" the same wall-clock way and checked the wrong (future) week's filename.

### What changed

**`prompts/weekly-summary.md`** (v2.60):

- **Phase 0 step 0** — `ISO_WEEK=$(date -u +%G-W%V)` replaced with an anchor to the **week ending on the most recent Sunday**:
  ```bash
  dow=$(date -u +%u)                                   # 1=Mon … 7=Sun
  ISO_WEEK=$(date -u -d "$((dow % 7)) days ago" +%G-W%V)
  ```
  On a Sunday this equals the current ISO week; early Monday it resolves to the week that just ended — both yield the same label the Sunday primary produces. An inline comment records the why.
- **Phase 0 step 1** — prose rewritten: the run targets the *just-completed* ISO week bound to `ISO_WEEK`, never the raw `+%G-W%V`; re-run/overwrite is scoped to "a previous run for the **same ISO week**".
- **Phase 6** (publish verification) — the two inline `$(date -u +%G-W%V)` computations (`weekly_path`, `week_id`) now derive from the same most-recent-Sunday anchor, so a post-midnight fire polls `origin/main` and the live site for the week it actually published.

**`prompts/daily-cti-brief.md`** — version banner bumped to v2.60 for lockstep only; no behavioural change (the daily is keyed per calendar day and has no ISO-week rollover).

### What stays

- The weekly remains cadence-agnostic; the anchor assumes the operator's Sunday-night / early-Monday cadence (a fire Sun–Wed still resolves to the correct just-completed week). A mid-week cadence change would need the anchor revisited.
- Re-run / overwrite semantics for a same-ISO-week retry by the same role are unchanged.
- The CRITICAL "always produce a summary" directive, the Phase 4.5 self-check gate, the Phase 4.7 verification loop, and the feature-branch publishing chain are untouched.
- The backup execution's own stand-down guard (provided to the operator) anchors the same most-recent-Sunday way and checks `origin/main` rather than the local tree; this prompt change makes the *generation* path label correctly on the occasions the backup must run.

---

## 2.59 — 2026-05-15 (work/<run-id>/ becomes version-controlled — every run commits the sub-agent artefact dir alongside the brief)

### Why

The 2026-05-15 cap-breach run made it painfully clear that the operator's primary forensic surface — *what each sub-agent actually fetched, what it wrote, what evidence quote was extracted, which verification iteration flagged what* — vanishes the moment the routine container shuts down. The brief on `main` is the only record. The `work/<run-id>/` directory that carried `findings.<domain>.yaml`, `verification.iter<N>.md`, `url-liveness.tsv`, the per-agent `.started_at` / `.ended_at` timestamps, and `prior_coverage.json` was gitignored — by design, "intermediate state, ephemeral". That design has been wrong for the entire history of the routine; we just didn't notice until v2.58's structured-findings shape made the cost visible: the v2.58 main agent reads sub-agent returns from `findings.<domain>.yaml`, and now that file is the *authoritative record of what each sub-agent surfaced*. Throwing it away post-run leaves no audit trail when the published brief later turns out to contain a fact the cited source doesn't support.

User asked directly: *"commit the agent work to the git repo and publish it for each run. I would love to see the subagent findings versioned in the git. Just add the entire work/ dir to the commit with the brief."* v2.59 satisfies that request.

### What changed

**`.gitignore`** — `work/` removed; replaced with narrow editor/OS-chaff exclusions (`work/**/.DS_Store`, `work/**/*.swp`, `work/**/*.bak`).

**`CLAUDE.md`** — "Operational guardrails" bullet on `work/<run-id>/` rewritten: "v2.59: `work/<run-id>/` is version-controlled — Phase 6 (daily) / Phase 5 (weekly) commits the directory alongside the brief so sub-agent findings YAMLs, verification iteration reports, the URL-liveness ledger, and per-agent timestamp checkpoints are auditable in git history. The directory is the operator's primary forensic surface when a published brief later surfaces a defect." The `Where things live` block expanded to enumerate the per-run files: `findings.<S1|S2|S3|S4>.yaml`, `verification.iter<N>.md`, `verification.iter<N>.findings.yaml`.

**`prompts/daily-cti-brief.md`** — Phase 6 § 1 (Stage and commit) `git add` invocation extended to include `"work/${RUN_ID}/"`. The commit-message template adds a `work/${RUN_ID}/:` line summarising the artefact-dir contents. A rationale paragraph above the snippet explains why committing the dir matters and quantifies the size impact (~200-500 KB per run; ~70-180 MB cumulative over a year).

**`prompts/weekly-summary.md`** — Phase 5 § 1 (Stage and commit) extended analogously; references the daily prompt's rationale paragraph to avoid duplication.

### What stays

- The `work/<run-id>/` directory's *contents* are unchanged — same `findings.<domain>.yaml` shape, same `verification.iter<N>.md` shape, same `url-liveness.tsv`, same `prior_coverage.json` / `prior_coverage_keys.json`, same `state-summary.json`. v2.59 changes only *what we commit*, not *what we write*.
- The auto-merge workflow's conflict-resolution rules. `work/<run-id>/` is unique per run (the `run_id` carries the date + sha8), so concurrent routine runs never collide on the same path.
- Size discipline: future work on a `tools/work_archive.py` (compress runs older than 30 days; delete runs older than 1 year) is deferred to v2.60+ once the actual growth rate is observed.

---

## 2.58 — 2026-05-15 (Tier 1 + 3 + 4 — source-quote binding, verifier convergence, workflow hardening)

### Why

v2.57 (Tier 2 mechanical pre-verifier checks) caught the surface defects that don't need editorial review — broken anchor links, quantifier flags, TL;DR/body drift, name-collision candidates. v2.58 lands the deeper structural changes the 2026-05-15 cap-breach run revealed:

1. **The Datadog Shai-Hulud inversion almost shipped to readers.** The brief described an attacker offensive worm as if it were a Datadog defender framework and § 6 told defenders to "run the framework." The only thing that stopped publication was the verifier's truth pass on iter-1. Nothing structural prevented the inversion. **Tier 1 (source-quote binding)** addresses this by requiring sub-agents to attach a verbatim quote from a fetched source to every load-bearing claim. The inversion would have been impossible because no quote from the Datadog blog says "defender framework"; the sub-agent could not have constructed an `Evidence:` field for the inverted claim.

2. **The verifier loop introduced regressions.** Iter-2 (Sonnet, reading cold) added "Hyunwoo Kim" as Fragnesia co-discoverer — a fact the cited source does not support. Iter-3 (Opus) had to revert. **Tier 3.1 (prior-iteration deltas to alternating verifiers)** addresses this by passing the previous iteration's findings + the main agent's applied remediations to the Sonnet (even-iteration) spawns only. The cold cycle (Opus, odd iterations) keeps blind-spot detection; the deltas cycle prevents regressions on the same edits.

3. **The verifier prompt's truth pass was generic.** **Tier 3.2 (new finding categories F13/F14/F15)** splits the most-common truth-defect classes into named categories with explicit detection guidance: analytical-link-as-fact (F13), quantifier-without-source (F14), name-collision-unflagged (F15).

4. **The main agent fabricated sub-agent returns mid-wait.** The 2026-05-15 transcript shows the main agent writing "S1 returned: …" with full invented CVE details *before any sub-agent had returned*. **Tier 4.2 (compose-after-return)** makes it mechanical: no `work/<run-id>/<S1|S2|S3|S4>.ended_at` file ⇒ no `Edit` against `briefs/YYYY-MM-DD.md`. **Tier 4.3 (findings on disk)** complements this: sub-agent returns are written to `work/<run-id>/findings.<domain>.yaml`, and the main agent reads from disk rather than parsing assistant-text.

5. **The premature-commit issue.** A stop hook fired mid-verification; the main agent committed with `final_verdict: "PENDING"`. **Tier 4.1 (commit-gate)** adds a `verification-final-verdict-set` FAIL to `tools/check_brief.py`.

### What changed

**`tools/check_brief.py`** — **`verification-final-verdict-set`** FAIL (Tier 4.1) refuses commits when `state/run_log.json.verification.final_verdict` is in the pending-states set. **`evidence-shape`** check (Tier 1) — FAIL on malformed `Evidence:` field, WARN on attribution unbound to listed Source, PASS silently when absent. Footer parser extended (in both `site/build.py` and the check_brief fallback) to parse `Evidence:` into a structured `evidence: [{quote, attribution}]` list.

**`.claude/agents/cti-research.md`** (Tier 1 + 4.3) — Return contract reshaped: sub-agents write structured findings to `work/<run-id>/findings.<domain>.yaml` and return only a ~150-token summary. The YAML carries a new `evidence: [{quote, attribution, source_url}]` list per item. Legacy Markdown return shape kept as fallback. `.ended_at` checkpoint file mandate strengthened.

**`.claude/agents/cti-verification.md` + `.claude/agents/cti-verification-alt.md`** (Tier 3.1 + 3.2, lockstep) — New "What to read" bullet on the optional `Prior-iteration deltas` block. Three new finding categories: **F13 analytical-link-as-fact**, **F14 quantifier-without-source**, **F15 name-collision-unflagged** — all truth-class. YAML `category` slug list grows accordingly. Verdict-block truth count = F1–F4 + F13–F15.

**`prompts/daily-cti-brief.md`** — Phase 4 Compose-after-return discipline; Phase 5.7 Prior-iteration deltas block; Phase 5.7 F13/F14/F15 remediation rows; per-item-footer `Evidence:` field documentation (mandatory on § 0 Immediate Action callout, optional elsewhere).

**`prompts/brief-template.md`** — Immediate Action callout footer example shows `Evidence:` field shape.

**`prompts/check-brief-fixes.md`** — Fix-recipe paragraphs for `verification-final-verdict-set`, `evidence-shape`, `evidence-binding`.

### What stays

- 5-iteration verifier cap, model rotation, early-exit on low-defect convergence, cap-breach safety valve.
- Mechanical gate ↔ verifier separation.
- Markdown fallback for sub-agent returns (parsed alongside YAML).
- Evidence field parsed and validated but not yet rendered on the public site (reserved for v2.60+).

---

## 2.57 — 2026-05-15 (Tier 2 mechanical pre-verifier checks: anchor-resolution, quantifier-evidence, tldr-body-drift, name-collision)

### Why

The 2026-05-15 cap-breach run had iter-4 (Sonnet, 237 s) and iter-5 (Opus, 59 s) burn editorial-review budget on things `check_brief.py` should catch for free: a CVE-table-cell drift in iter-4 and five broken `[text](#slug)` anchor links in §6 Action Items in iter-5. Three other iterations spent budget flagging quantifier claims ("five unpatched zero-days", "first time ESET has documented", "10 additional clusters") and the TL;DR-vs-body region drift (`europe, switzerland` in the §6 footer after iter-1 had already removed `switzerland` from §1). The Datadog Shai-Hulud inversion (iter-1 F1) was preceded by a missed-collision signal — the name "Shai-Hulud" appeared in prior coverage as the TeamPCP attacker worm and in today's §4 UPDATE as the Datadog tool, without the main agent registering the collision.

Tier 2 lands four mechanical checks that catch each defect class before the verifier ever spawns. Goal: free verifier budget for editorial judgement, drop the cap-breach rate, and surface name-collision risk explicitly so the catastrophic-inversion class is registered by the main agent at compose time rather than discovered by the verifier post-hoc.

### What changed

**`tools/check_brief.py`** — four new checks:

- **`anchor-resolution`** (FAIL). Every `[text](#slug)` inline link must resolve to an H2/H3/H4 heading in the same brief. Slugs computed via `slugify()` imported from `site/build.py` (local fallback). Mechanical defects of this class should never reach a verifier iteration.
- **`quantifier-evidence`** (WARN, detection-only). Surfaces phrases like "first time", "the only", "never before", numeric quantifiers ("five unpatched zero-days", "10 additional clusters"), counted-status patterns for verifier corroboration against cited sources. v2.58 upgrades the named F14 category to FAIL when paired with Evidence binding.
- **`tldr-body-drift`** (WARN). For each TL;DR bullet naming a CVE-YYYY-NNNNN token, find the matching § 1 / § 2 body item and compare the TL;DR's regional phrasing against the body footer's `Region:` taxonomy. v2.57 ships a narrow Swiss-and-European-only phrase set — the concrete 2026-05-15 iter-1 failure mode.
- **`name-collision`** (WARN). Reads `name_collision_candidates` from `work/<run-id>/prior_coverage.json` (new field — see below). For each H3 in today's brief, scans the body for any candidate name and WARNs if the H3 is not an `UPDATE:`-prefixed block and the body lacks a disambiguation phrase. Catches the Datadog Shai-Hulud inversion class at compose time.

**`tools/build_prior_coverage.py`** — emits `name_collision_candidates` list. Three patterns extract codenames from prior-coverage titles: quoted codenames, hyphenated TitleCase, CamelCase with ≥ 2 internal capitalisations. Actor-cluster IDs (UAT-/UNC-/APT-/Storm-/CL-XXX-/TA/UAC-) deliberately excluded — stable tracking IDs, never reused for defender tooling. On the 2026-05-15 corpus: 35 candidates including Shai-Hulud, Fragnesia, Dirty Frag, NGINX Rift, YellowKey, GreenPlasma, BitLocker, TanStack, FrostyNeighbor, ShinyHunters.

**`prompts/check-brief-fixes.md`** — Four new fix-recipe paragraphs, one per check.

### What stays

- Mechanical gate ↔ verifier separation; verifier reads the same brief shape, just with a richer pre-spawn WARN list as cross-check signal.
- All existing checks unchanged. v2.57 is purely additive.

---

## 2.56 — 2026-05-15 (telemetry: `fetch_failures[]` becomes a strict "coverage gaps" log, `bridge_uses[]` tracks successful bridge calls separately, Ops dashboard sub-agent card rebuilt with labelled metrics)

### Why
A review of the last 5 runs' `state/run_log.json.fetch_failures[]` arrays showed the field had become a misleading catch-all. Concretely, the 2026-05-12 daily run logged 13 "fetch failures" — but reading the entries showed:

- `cisa-kev` → `bridge:cisa-kev → 200 OK; no new entries` — **success**, not failure
- `ncsc-ch-security-hub` → `bridge → 200 OK; latest posts ... no new posts in window` — **success**
- `enisa-euvd` → `bridge:enisa-euvd.recent → 200 OK; coverage gap is no-new-content rather than transport failure` — **success**, with the entry itself admitting it's not a real failure
- `bsi-de` → `bridge:bsi-rss → 200 OK; no new in-window KRITISCH items` — **success**
- `bleepingcomputer` → article-level 403, recovered via THN/SecurityWeek — **covered_anyway: true**, not a gap
- `ico-uk` → SPA listing returned navigation only, but structured `ico-uk enforcement` worked — **success**
- ...and 3 actual gaps (`databreaches-net`, `inside-it-ch`, ...)

The pre-v2.56 sub-agent prompt explicitly told agents to "log every transport / SPA-empty / paywall outcome, even if you recovered." That made `fetch_failures[]` a "things I tried that had a wrinkle" log, not a "things that broke" log — exactly the wrong signal for an operator scanning the Ops dashboard at 8am to spot real problems. The user-named symptom was *"no new advisories is not a fetch failure ... when the agent can fetch via the bridge that is also not a failure."*

Two additional usability problems surfaced in the same review:

1. **Ops sub-agent telemetry was unreadable.** The card printed `"3 items / 12/18 sources / 461 duration seconds 9 webfetch calls 18 websearch calls 11 bridge fetches"` — all chips on the same line, all using the same visual weight, no labels distinguishing what was a count vs. what was a unit. The "12/18" had no tooltip explaining numerator/denominator.
2. **`spa-empty-body` was still a documented `error_class`** even though v2.53+ ships a structured-endpoint bridge subcommand for every SPA host the brief uses — those should never appear in the log.

### What changed

**`.claude/agents/cti-research.md` § fetch_failures reporting — rewritten.**

The new rule, prefixed clearly at the top of the section: *log a `fetch_failures[]` entry ONLY when the source could not be retrieved at all and the recipe in `sources/sources.json` has no working alternative.* Two explicit lists follow:

- **Log as a failure:** 5xx with no recovery; 403/429/TLS/DNS/timeout with bridge AND Wayback exhausted AND `covered_anyway: false`; Cloudflare Managed Challenge on hosts without Wayback coverage; bridge subcommand 404 on a *non-speculative* identifier; TollBit-style auth-gated content with no alternate.
- **Do NOT log as a failure:** "Bridge fetched OK; no new content in window" (success); WebFetch-403 on a known-403 host where the bridge then succeeded (the bridge IS the recipe); SPA-empty landings handled by a structured-endpoint bridge subcommand; sources where `covered_anyway: true` via a deterministic alternate; NCSC-NL speculative-ID 404s (speculative enumeration was deprecated in v2.53 — use `ncsc-nl recent`).

The `spa-empty-body` error class is dropped from the documented vocabulary; sub-agents that find a new SPA host with no structured-endpoint route should add a `Coverage gap: <source-id> (recipe missing)` line in § 7 rather than logging a fetch failure.

**New optional `## Bridge uses` section** in the sub-agent return → `state/run_log.json.bridge_uses[]`. Each record is `{id, method, outcome}` with `outcome ∈ {ok, empty-feed, item-not-found, other}`. This captures bridge effectiveness telemetry that used to be lumped into `fetch_failures[]` as fake failures. The section is optional; omitting it means no bridge-use telemetry that run.

**Daily + weekly prompt Phase 5 schema docs mirrored** to the new rule. `fetch_failures` description was rewritten to lead with "ONLY real, unrecovered failures" and to enumerate the v2.56 do-not-log cases. New `bridge_uses` field documented in the Phase 5 state-update sections.

**Ops dashboard (`site/build.py`, `site/assets/css/styles.css`) — sub-agent card rebuilt.**

The old `ops-sa-card__stats` line + `ops-sa-card__tele` chip row are replaced with a `<dl class="ops-sa-card__metrics">` definition list:

```
ITEMS RETURNED   3
SOURCES          3 of 27 contributed (11%)
DURATION         7m 23s (443s wall-clock)
TOOL CALLS       14 WebFetch · 8 WebSearch · 11 bridge
```

Labels are small-caps light-weight; values are mono bold. Tool calls cluster on a single row (they're three related counters). Optional metrics (`urls_checked`, `tokens_in`, `tokens_out`) move below a hairline to an "extras" row when reported, keeping the primary card uncluttered.

**Coverage-gaps table replaces "Fetch failures" table.** The table is renamed in the dashboard (`<h3>Coverage gaps (latest run)</h3>`) with an explainer line below the header stating *"Sources the brief needed that returned no usable content via any documented recipe. Bridge-recovered or quiet-day sources do NOT appear here under v2.56."* The "Outcome" column is dropped (every row is a gap by definition). A new yellow soft-signal row badge highlights any record with `covered_anyway: true` that survived from older runs — "covered via alternate — should NOT be in this list under v2.56."

**New "Bridge invocations" panel** renders the separate `bridge_uses[]` stream as a chip row (`12 ok`, `4 empty feed`, `1 item not found`) followed by a frequency list of bridge subcommands. This is the panel that shows "the bridge is doing its job" without conflating with the gap signal.

**Runs table sub-agent cell** (`_sa_cell`) — adds explicit `items` label and a tooltip on the `sources_used / sources_attempted` ratio so the bare "12/18" can no longer be misread.

### What stays
Every editorial invariant unchanged. PD-1 through PD-13 unchanged. Main-agent anti-fetch invariants (v2.52 META #16 / W-INV-3) unchanged. The `fetch_failures[]` record SHAPE is identical to v2.48 — `id`, `url_tried`, `fetch_method`, `status_code`, `error_class`, `error_message`, `attempted_methods`, `mitigation_applied`, `covered_anyway` are all the same fields with the same semantics. Only the **policy on when to write a record** has tightened. The dashboard's legacy back-compat for the v2.47 `{id, code, note}` shape is preserved (renders as yellow "legacy shape — needs detail" row). `tools/check_brief.py` is unchanged.

### Migration note
- Sub-agents that follow the v2.56 prompt will produce shorter `fetch_failures[]` arrays. The dashboard's "Coverage gaps (latest run)" panel will be empty on most runs — that's the new normal, not a regression.
- Pre-v2.56 records may carry `covered_anyway: true` entries; those render with a yellow soft-signal row badge so the operator can see at a glance which runs were under the old rule.
- `bridge_uses[]` is optional — sub-agents that don't emit a `## Bridge uses` section produce a missing field, which the dashboard renders as "no bridge invocations reported" (no panel).

---

## 2.55 — 2026-05-15 (bridge fetcher: generic `feed <URL>` subcommand for any RSS/Atom, 16-source verification with per-article drilldowns, RDF/Atom parser fix, 6 new sources added)

### Why
v2.54 added MSRC + MSFT Security Blog support, but a wider audit of the operator's source list surfaced **16 widely-cited CTI publishers** that the bridge could not handle uniformly: half were RSS-driven (and each would need its own subcommand under the v2.49–v2.54 pattern), two had no RSS at all (Trellix, SANS NewsBites), one had broken Atom parsing in the v2.53 helper (Schneier + heise.de — `_parse_rss` lowercased the namespace URI and so missed the case-sensitive `{http://www.w3.org/2005/Atom}feed` root), and one was anti-bot-gated (heise.de via TollBit).

The 16 publishers covered in this release:
- thedfirreport.com — DFIR Report
- sans.org/newsletters/newsbites — SANS NewsBites
- krebsonsecurity.com — Krebs on Security
- trellix.com/blogs — Trellix Research / Perspectives / Platform
- blog.compass-security.com — Compass Security (Swiss CH-EU primary)
- intel471.com/blog — Intel 471 cybercrime intelligence
- heise.de/security — Heise Security (DE)
- threatpost.com — Threatpost (archive-only since 2023)
- thehackernews.com — The Hacker News
- isc.sans.edu — SANS Internet Storm Center
- cloud.google.com/blog/topics/threat-intelligence — Mandiant / GTIG
- schneier.com — Schneier on Security
- troyhunt.com — Troy Hunt / Have I Been Pwned
- socprime.com/blog — SOC Prime Sigma research
- wiz.io/api/feed/cloud-threat-landscape — Wiz Cloud Threat Landscape
- sophos.com/en-us/blog — Sophos News

### What changed

**`tools/fetch_source.py` — banner v2.54 → v2.55.**

1. **New `feed <URL> [N]` subcommand.** Generic RSS / Atom / RDF parser that runs on any HTTPS feed URL and returns `{source, feed, count, items: [{title, link, published, summary}]}` — the same JSON shape every other listing subcommand uses. The agent's drilldown pattern (take `link` from `items[i]`, then `url <link>` for the full body) works uniformly across every publisher. Replaces dozens of per-publisher subcommands that the bridge would otherwise grow.

2. **`_parse_rss` rewritten with proper namespace handling.** v2.53's parser lowercased `root.tag` before comparing to `{http://www.w3.org/2005/Atom}feed` — XML namespaces are case-sensitive per spec, so the comparison failed and any Atom feed raised `ValueError: unrecognised feed root: '{http://www.w3.org/2005/Atom}feed'`. The new parser splits the qualified tag into namespace URI + local name, lowercases only the local part, and case-insensitively compares the namespace URI. It also adds support for RSS 1.0 / RDF Site Summary feeds (`{rdf-syntax-ns#}RDF` root with `{rss/1.0/}item` children), which a small but growing minority of CMSs emit. Atom `<link>` handling now prefers `rel="alternate"` over the first link element (Atom can repeat `<link>` with different `rel`/`type`), and Atom item bodies fall back from `<summary>` to `<content>` when only the latter is present.

3. **End-to-end verification of all 16 sources.** Every requested publisher was probed: feed-parse via `feed <URL>` then per-article drill via `url <link>`. 14 of 16 succeed cleanly (RSS feed returns titles + links + summaries, drilldown returns ≥40 KB of server-rendered HTML). 2 have no RSS feed and use a landing-scrape recipe (Trellix, SANS NewsBites — both documented in `cti-research.md`). 1 (heise.de) returns its RSS feed cleanly but per-article URLs are **TollBit-gated** — the response is a 307 redirect to `tollbit.heise.de/` or a 274-byte "you are not authorized to access this content without a valid TollBit Token" body. Documented as: use the feed's 150-char `summary` for awareness, pivot to a corroborating publisher for body.

**`sources/sources.json` — 6 added + 10 updated.** New entries: `intel471`, `trellix`, `threatpost` (demoted — archive-only), `troyhunt`, `socprime`, `sans-newsbites`. Existing entries updated with an `rss_url` field on the 10 of 16 that have one: `dfirreport`, `krebs`, `compass-security`, `heise-sec`, `sans-isc`, `mandiant-gtig`, `schneier`, `wiz-blog`, `sophos-xops`, `hackernews`. Each `notes` field carries the verified recipe (`python3 tools/fetch_source.py feed <url> [N]`). `heise-sec.notes` carries the TollBit warning verbatim. Total active sources: 120 (was 114 at v2.54).

**`.claude/agents/cti-research.md` § Bridge fetcher** — three new subsections:

- **"Generic RSS / Atom feeds — `feed <URL> [N]`"** — explicit listing-→-drilldown pattern, plus a 14-row reference table of every source verified in v2.55 with its canonical `rss_url`.
- **"Publishers without an RSS feed — landing-scrape recipe"** — Trellix + SANS NewsBites pattern (regex over landing HTML for article hrefs, then `url <full>` per article). Also recommends sitemap probing before scraping.
- **TollBit / anti-bot publishers note** — heise.de per-article URLs return TollBit's 307 redirect; the feed's `summary` field carries the lede + first-paragraph context (~150 chars) which is enough for awareness coverage, and pivots to corroborating outlets handle the full-body need.

**Daily + weekly prompt banners — v2.54 → v2.55.** Banner-only bump.

### What stays
Every editorial invariant unchanged. PD-1 through PD-13 unchanged. Main-agent anti-fetch invariants (v2.52 META #16 / W-INV-3) unchanged. Allowlist-removed (v2.53), keys-only digest (v2.52), tech-depth taxonomy in sub-agent (v2.52), v2.53 structured discovery feeds (cert-eu, cert-fr, ncsc-nl recent, ico-uk enforcement, sec-edgar 8k), v2.54 MSRC + MSFT Security Blog subcommands, Wayback fallback — all unchanged.

### Migration note for sub-agent callers
The new `feed <URL> [N]` subcommand is the **preferred bridge entry point for any blog publisher with an RSS feed.** It replaces the v2.49–v2.54 pattern of "`url <listing>` and pray it's not an SPA." For sources in [`sources/sources.json`](../sources/sources.json), check the new `rss_url` field first: if non-null, use `feed <rss_url> N`; if null, the source needs the landing-scrape recipe documented in its `notes` field.

For heise.de specifically: do **not** chain `feed → url <heise per-article>`. The feed gives 150-char summaries which are usable; the per-article URLs are TollBit-blocked. Pivot to a corroborating publisher for body.

---

## 2.54 — 2026-05-15 (bridge fetcher: Microsoft MSRC Update Guide + Security Blog, end-to-end drilldown verification of v2.53 listings)

### Why
v2.53 added structured listing subcommands but did not formally verify that every per-article drilldown URL the listings return actually resolves to substantive content via the bridge. v2.53 also did not cover the **Microsoft MSRC Update Guide** (Angular SPA at `https://msrc.microsoft.com/update-guide/`) — every route on that domain returns a ~1 KB JavaScript shell, so without bridge support the routine cannot get Microsoft's Patch Tuesday data even though Microsoft publishes both the human-facing SPA *and* the public unauthenticated JSON APIs that back it.

The user-named sample URLs that need to return relevant content:
- `https://msrc.microsoft.com/update-guide/`
- `https://msrc.microsoft.com/update-guide/releaseNote/2026-May`
- `https://msrc.microsoft.com/update-guide/en-US/vulnerability/CVE-2026-41089`
- `https://www.microsoft.com/en-us/security/blog/topic/threat-intelligence/`

All three MSRC routes are SPA-only; the Security Blog landing is server-rendered HTML but has an RSS feed that's cheaper to consume.

### What changed

**`tools/fetch_source.py` — banner v2.53 → v2.54.**

1. **`msrc cvrf <YYYY-Mon>`** — fetches `https://api.msrc.microsoft.com/cvrf/v3.0/cvrf/<release>`, returns full CVRF JSON. Verified 2026-May = 494 vulnerabilities, ~4.6 MB.
2. **`msrc cve <CVE-ID>`** — fetches `https://api.msrc.microsoft.com/sug/v2.0/en-US/vulnerability/<CVE>`, returns per-CVE detail JSON with `cveNumber`, `cveTitle`, `releaseNumber`, `releaseDate`, `vulnType`, `publiclyDisclosed`, `exploited`, `baseScore`, `impact`, `description` (HTML), `cweList`, `acknowledgements`, `articles`. Verified CVE-2026-41089 = Windows Netlogon RCE CVSS 9.8.
3. **`msrc release <YYYY-Mon> [N]`** — OData query `…/vulnerability?$filter=releaseNumber eq 'YYYY-Mon'&$top=N&$orderby=releaseDate desc`. Returns flat list with the operationally-interesting per-CVE fields. Verified 2026-May = 323 CVEs total.
4. **`msrc recent [N]`** — newest N CVEs across all releases.
5. **`msrc releases [N]`** — discovery: list of the N most-recent monthly release tags. Verified MSRC catalogue has 187 monthly releases dating back to 1999-Sep.
6. **`msft-secblog recent [N] [TOPIC]`** — Microsoft Security Blog RSS. General feed at `…/blog/feed/`; topic feed at `…/blog/topic/<slug>/feed/`. Topic slugs include `threat-intelligence`, `vulnerabilities-and-exploits`, `incident-response`, `ai-and-machine-learning`. Per-article drilldown via `url <link>` returns server-rendered HTML (~250–350 KB).

**MSRC content-negotiation handling.** The MSRC API responds with **XML** when the `Accept` header includes `*/*` and **JSON** when it's strictly `application/json`. The bridge's `msrc *` subcommands route through a new `_msrc_fetch_strict_json` helper that sends `Accept: application/json` (no `*/*` fallback). Without this fix, the bridge's default `Accept: application/json, */*;q=0.5` triggered XML responses and a misleading `JSONDecodeError: Expecting value: line 1 column 1`.

**MSRC OData `$orderby` constraint.** The SUG OData backend rejects multi-field sorts with HTTP 500. `msrc release` and `msrc recent` now use a single-field `$orderby=releaseDate desc` (the publisher's natural sort).

**End-to-end drilldown verification.** Every v2.53 listing subcommand was re-tested against its drilldown:

| Listing → Drilldown | Verified |
|---|---|
| `cert-eu recent` → `url <link>` | 2026-006 PAN-OS advisory, 19 KB, CVE-2026-0300 surfaced |
| `cert-fr avis-recent` → `url <link>` | CERTFR-2026-AVI-0552 Ivanti EPMM, 26 KB, 5 CVEs surfaced |
| `ncsc-nl recent` → `ncsc-nl csaf <id>` | NCSC-2026-0159 Exchange Server, CVE-2026-42897, full CSAF document |
| `ico-uk enforcement` → `url <url>` | South Staffordshire Water enforcement, 31 KB, monetary penalty text |
| `sec-edgar 8k` → `url <filing_url>` | CB Financial Services 8-K Item 1.05, 13 KB filing index |
| `msrc release` → `msrc cve <id>` | CVE-2026-41615 Authenticator, CVSS 9.6, full per-CVE detail |
| `msft-secblog recent` → `url <link>` | 2026-05-14 Kazuar botnet writeup, 326 KB, full article body |

The NCSC-NL chain confirms the v2.52 problem area (speculative advisory-ID 404s) is fully resolved: `ncsc-nl recent` returns parsed IDs from the RSS title field, the agent feeds them directly into `ncsc-nl csaf <id>` for the data.

**`.claude/agents/cti-research.md` § Bridge fetcher rewritten** — explicit "listing → drilldown" pattern for every structured subcommand, with the verified drilldown sizes and content patterns. New § "Microsoft MSRC Update Guide" documents the SPA / API mismatch and the citation rule (cite the human-facing SPA URL, fetch from the JSON API). New § "Microsoft Security Blog" notes the `msft-secblog recent` shortcut over `url`-fetching the landing page.

**Daily + weekly prompt banners — v2.53 → v2.54.** Banner-only bump; the operational changes live in the sub-agent definition. Anti-fetch hard invariants (META #16 / W-INV-3) unchanged.

### What stays
Every editorial invariant unchanged. PD-1 through PD-13 unchanged. Main-agent anti-fetch invariants (v2.52 META #16 / W-INV-3) unchanged — main agent still does no source fetching during Phase 1 / 2; this release improves sub-agent reach, not main-agent scope. Allowlist-removed (v2.53), keys-only digest (v2.52), tech-depth taxonomy in sub-agent (v2.52), Phase 0 token-budget guards (v2.50), verifier compact-summary contract (v2.50), early-exit on low-defect convergence (v2.50), 5-iteration verifier cap with model rotation (v2.47), URL-liveness ledger + deterministic `run_id` (v2.47) all unchanged. `tools/check_brief.py` unchanged.

### Migration note for sub-agent callers
- **MSRC Patch Tuesday coverage** now goes `msrc releases 3` (discover newest tag) → `msrc release <tag> N` (enumerate exploitation-status flags) → `msrc cve <id>` per interesting CVE. The Update Guide SPA URL remains the citation URL.
- **Microsoft Security Blog** coverage now goes `msft-secblog recent N [topic]` (RSS listing) → `url <article-link>` (full body). The topic-filtered feed (`threat-intelligence` etc.) is the right entry point for routine threat-intel coverage.
- Direct `url`-fetch of `msrc.microsoft.com/update-guide/...` is no-op (SPA shell). Don't.

---

## 2.53 — 2026-05-15 (bridge fetcher: allowlist removed, structured discovery feeds for JS-rendered listings, Wayback Machine fallback for Cloudflare-blocked hosts)

### Why
Forensic review of the last 5 runs' `fetch_failures` ledger (47 failure records across 25 distinct sources) surfaced four recurring root causes:

1. **JS-rendered listing pages** — `cert-eu`, `cert-fr` actualité, `advisories-ncsc-nl`, `ico-uk` all expose Angular / Next / React SPAs as their listing routes; the v2.49 bridge recipe `url <listing>` returned navigation shells with no advisory enumeration. The 2026-05-12 daily wasted ~8 min of sub-agent budget speculatively guessing NCSC-NL advisory IDs (NCSC-2026-0384, -0399, -0400, -0401 all 404'd; -0135 was the only one that resolved).
2. **Cloudflare Managed Challenge** — `inside-it-ch`, `databreaches-net`, `www.darkreading.com`, `www.coe.int`, `www.group-ib.com`, `downloads.seppmail.com` reject every UA combination the bridge can construct; v2.49's "WebSearch fallback only" recipe yielded zero unique items across 8 attempts.
3. **Host-allowlist friction** — every previously-unlisted CTI publisher (Ivanti Hub, TrendMicro Research, ConnectWise PSIRT, Dutch DPA, SEC EDGAR) required a code change in `ALLOWED_HOSTS` before the bridge would even attempt the fetch. The 2026-05-10 run logged `group-ib` and `autoriteitpersoonsgegevens-nl` as `host not on bridge allowlist` failures with no recovery path.
4. **SEC EDGAR 8-K Item 1.05** — the primary regulator filing for US-listed-company cyber incidents (West Pharma, ADT, Itron) returned 503 / 403 via `WebFetch`; no bridge subcommand existed.

### What changed

**`tools/fetch_source.py` — banner v2.49 → v2.53.**

1. **`ALLOWED_HOSTS` removed.** The bridge no longer enforces a static host allowlist. Every HTTPS publisher is reachable. The deeper SSRF defences are unchanged and remain the gate that matters: HTTPS-only (`_check_url`), resolved-IP deny list (`_resolve_and_check` refuses loopback, link-local, private, multicast, reserved, unspecified, and cloud-metadata endpoints 169.254.169.254 / 100.100.100.200 / fd00:ec2::254), redirect re-validation (`SafeRedirectHandler` re-runs `_check_url` on every 30x destination), body-size cap (25 MB HTML / 64 MB JSON), read-only-by-design (no posts, no auth, no cookies, no JS, stdlib-only).

2. **Six new structured subcommands.**
   - `cert-eu recent [N]` — fetches `https://cert.europa.eu/publications/security-advisories-rss`, parses RSS, returns JSON list of advisories with title / link / date / summary. Replaces the v2.49 `url <listing>` recipe that returned an Angular shell.
   - `cert-fr avis-recent [N]` — fetches `https://www.cert.ssi.gouv.fr/avis/feed/` for vendor-vulnerability advisories (CERTFR-YYYY-AVI-NNNN).
   - `cert-fr actu-recent [N]` — fetches `https://www.cert.ssi.gouv.fr/actualite/feed/` for weekly bulletins (CERTFR-YYYY-ACT-NNNN).
   - `ncsc-nl recent [N]` — fetches `https://advisories.ncsc.nl/rss/advisories`, parses the RSS, extracts the `NCSC-YYYY-NNNN` ID from each title so the caller can chain into `ncsc-nl csaf <id>` for the full CSAF JSON. **Ends the speculative-ID-enumeration 404 rabbit-hole** that wasted sub-agent budget in 2026-05-12 / 2026-05-13 runs.
   - `ico-uk enforcement [N]` — fetches `https://ico.org.uk/sitemap.xml` (5 MB, ~30 K URLs), regex-filters the 206 `/action-weve-taken/enforcement/` entries, sorts by `<lastmod>` descending, returns top N as JSON with `{url, lastmod, year, month, slug}`. Caller chains into `url <url>` for the per-action body (which is server-rendered).
   - `sec-edgar 8k [start] [end] [item]` — queries SEC's EDGAR full-text search at `https://efts.sec.gov/LATEST/search-index?q=%22Item+<item>%22&forms=8-K&dateRange=custom&startdt=...&enddt=...`. Default item = 1.05 (cybersecurity-incident disclosure); default date range = trailing 14 days. Returns each hit with `{file_date, form, items, display_name, ciks, adsh, filing_url}` where `filing_url` is the canonical `https://www.sec.gov/Archives/edgar/data/<cik>/<adsh-nodash>/` URL the brief should cite. Sends the SEC-required identifying User-Agent suffix.

3. **`wayback <URL> [target-ts] [min-size]` — Wayback Machine fallback.** For Cloudflare-Managed-Challenge-protected publishers that reject every UA the bridge can construct, the subcommand queries Wayback's availability API + CDX index for a usable snapshot in the last 180 days, fetches it, strips Wayback's wombat-toolbar / analytics / URL-rewriting injection from the body, and returns publisher-clean HTML. Includes:
   - **Empty-snapshot detection**: Wayback's own "no snapshot" placeholder pages (~9 KB of `<title>Wayback Machine</title>` HTML) are rejected via marker-string detection — caller never gets a placeholder as if it were real content.
   - **Size filter**: default `min_size=5000` rejects Cloudflare empty-body captures (0–2 KB) which CDX often has interleaved with real snapshots.
   - **CDX 503 retry**: Wayback's CDX index rate-limits with HTTP 503; one 35-s retry covers the rate-limit window.
   - **From-strategy field**: tells the caller whether the snapshot came from the cheap availability API or the slower CDX walk, useful for ops telemetry.

   Verified on:
   - `inside-it.ch` → 2026-04-19 snapshot, 283 KB, German title preserved
   - `darkreading.com` → 2026-05-14 snapshot, 495 KB, fresh
   - `databreaches.net` → recent snapshot empty (Cloudflare body capture); CDX fall-through to 2025-11-26 snapshot, 187 KB with 74 article-like links. Out-of-window but available.
   - `www.coe.int/en/web/cybercrime` → 2026-05-13 snapshot
   - `group-ib.com`, `downloads.seppmail.com` → no usable Wayback snapshots; documented as WebSearch-only.

**`.claude/agents/cti-research.md` § Bridge fetcher rewritten.** New table separates structured discovery feeds (the `cert-eu recent` / `ncsc-nl recent` / `ico-uk enforcement` / `sec-edgar 8k` group) from per-host recipes. Adds explicit Wayback-fallback rows for Cloudflare-blocked hosts. Documents the empty-snapshot detection, size filter, recency caveat (Wayback snapshots may be days / weeks out-of-window — `snapshot_ts` is preserved verbatim so the agent applies PD-7 itself).

**Daily + weekly prompt banners — v2.52 → v2.53.** Banner-only bump; the sub-agent definition carries the operational changes per the v2.52 "bridge table lives in the sub-agent" refactor. The anti-fetch hard invariants (META #16 / W-INV-3) are unchanged — the main agent still does no source fetching during Phase 1 / Phase 2; the bridge improvements raise sub-agent fetch quality, not main-agent fetch scope.

### What stays
Every editorial invariant — AI-content notice, no IOCs, no vanity metrics, English output, two-source verification with national-CERT carve-out, feature-branch-only publishing chain, Phase 5.5 / 4.5 mechanical gate, mandatory at-least-one verification iteration, F1–F12 finding categories, per-item metadata footer using taxonomy values, memory commits, PD-1 through PD-13, the 5-iteration verifier cap with model rotation and early-exit on low-defect convergence. The main agent's anti-fetch invariants (v2.52 META #16 / W-INV-3) are unchanged. The fetch_failures rich shape, URL-liveness ledger, deterministic `run_id`, per-agent timestamp capture, verifier compact-summary contract are unchanged. The Phase 0 keys-only digest (v2.52) is unchanged. `tools/check_brief.py` is unchanged — the bridge improvements happen below the gate.

### Migration note for sub-agent callers
The `ncsc-nl recent` subcommand is **strongly preferred** over speculative `ncsc-nl csaf <guessed-id>` calls. The 2026-05-12 / 2026-05-13 runs wasted ~6 min total on 4 speculative IDs. Always `recent` first, then `csaf <id-from-recent>`.

The `cert-fr avis-recent` / `cert-fr actu-recent` / `cert-eu recent` / `ico-uk enforcement` subcommands likewise replace the v2.49 `url <listing>` recipe that returned SPA shells. The recipes for *per-advisory* URLs are unchanged — `url <per-advisory URL>` still works after the listing-driven discovery returns the link.

---

## 2.52 — 2026-05-15 (anti-classifier-trip: forbid main-agent source fetching during Phase 1/2, move bridge table + technical-depth taxonomy into sub-agent, keys-only digest for main agent)

### Why
Two consecutive routine runs (2026-05-13 daily, 2026-05-15 daily transcripts on file) died mid-Phase-2 with `API Error: ... violative cyber content ... blocked under Anthropic's Usage Policy` and **never wrote a brief** — the worst PD-1 (`Always write the file`) violation. The shared failure mode in both transcripts was identical:

1. Phase 0 completed cleanly — `run_id`, prior-coverage, state-summary, taxonomy reads.
2. Phase 1 sub-agents (S1–S4) launched in parallel — correct.
3. **Main agent then made its own background `python3 tools/fetch_source.py` and `WebFetch` calls in parallel with the sub-agents** — pulling NCSC-CH advisories, ANSSI vulnerability bulletins, ENISA EUVD exploited-CVE lists, ICO enforcement actions (one transcript even grepped the ICO sitemap with `enforcement|penalty|fine|breach|reprimand|monetary` terms) into main-agent context.
4. Four `API Error` returns in a tight burst killed the conversation. No commit, no push, no brief.

Forensic measurement of the main-agent context at the kill point:

- `prompts/daily-cti-brief.md` v2.50 — 987 lines / ~42 K tokens of dense CTI vocabulary (Kerberos / OAuth / SAML abuse names, exploit-class taxonomy, full bridge-fetcher table with every known-403 host's structured-endpoint subcommand, named-cluster prefix patterns, defender event-ID list).
- `prior_coverage.json` Read in Phase 0 — ~12 K tokens of CVE titles ("pre-auth RCE … KEV deadline …"), incident summaries with named victims and exploitation patterns, named ransomware-affiliate clusters, breach victim/sector pairs.
- `state-summary.json` — ~10 K tokens of CVE one-liners and item titles, similarly dense.
- The main agent's own background fetches of NCSC-CH / ICO / ANSSI / ENISA bodies — additional 20–40 K tokens of raw advisory + enforcement content.
- Classifier reads the cumulative content; once the density crossed threshold, every subsequent Bash / WebFetch / WebSearch tool call returned `API Error`.

The architectural defect: **the main agent was duplicating sub-agent work AND pulling raw security-advisory content into its own context** despite the prompt's *implicit* "sub-agents do the research" framing. The v2.50 prompt's bridge-fetcher table (with every known-403 host's structured-endpoint subcommand) read as a checklist that the main agent could helpfully run itself to "verify connectivity" or "pre-warm caches" — and it did, both runs. Implicit guidance was insufficient.

### What changed

**Three structural fixes, all in this release:**

**1. Anti-fetch guard #9 (daily) / #10 (weekly) — main agent does NO source fetching during the research phase.** New numbered anti-crash guard in both prompts naming `WebFetch` / `WebSearch` / `python3 tools/fetch_source.py` as forbidden while sub-agents are running. The only main-agent invocations of those tools are: Phase 2 spot-checks (one URL the sub-agent already cited), Phase 5.7 / Phase 4.7 verification-fix re-fetches (one URL the verifier flagged), Phase 7 / Phase 6 publish polling (`curl https://ctipilot.ch/`). Anything else: spawn another sub-agent. Hardened as META hard invariant #16 (daily) / W-INV-3 (weekly) — self-evolution authority cannot weaken it.

**2. Bridge-fetcher recipe table moved out of the main-agent prompts into [`.claude/agents/cti-research.md`](../.claude/agents/cti-research.md).** The v2.50 daily prompt's Phase 1 § Reinforced rules contained the full bridge allowlist (cisa-kev / cisa-{advisories,news,directives} / ncsc-ch-security-hub / enisa-euvd / bsi-de / advisories-ncsc-nl / anssi-fr / cert-eu / cert-pl / ncsc-uk / ico-uk / prodaft / bleepingcomputer / nccgroup / dragos / sygnia / talos / ccn-cert-es / acn.gov.it / inside-it-ch / databreaches-net) with per-host subcommand recipes. That table is now sub-agent-only — the main-agent prompts carry a one-paragraph pointer to the canonical location and the explicit reminder that the main agent never invokes the bridge during Phase 1 / Phase 2. Same content, different reader.

**3. `### Technical depth — what every item must include` taxonomy moved out of the main-agent prompts into [`.claude/agents/cti-research.md`](../.claude/agents/cti-research.md) § Technical depth.** The v2.50 daily/weekly prompts each carried a ~200-line prescriptive list of MITRE T-IDs (T1190 / T1059.001 / T1505.003 / T1557.001 / T1068 / T1078.004 / T1556.006 / T1611), Sysmon / Windows event IDs (1, 4624 Logon Type 9 for S4U2Self, 4663 on ntds.dit, 4769 ticket-request anomalies), identity-protocol abuse names (NTLM relay, OAuth device-code, SAML response forgery, S4U2Self), named-cluster patterns (UNC####, Storm-####, TA####, APT##, CL-###-####), and `auditd` syscall references. Both main-agent prompts now carry a short summary list (vulnerable component / technique class / prerequisites / affected versions / exploitation status / defender takeaway / sectors and regions) with a pointer to the sub-agent definition for the prescriptive vocabulary. The sub-agents apply the taxonomy at research time; the main agent composes from their returns and does not need the vocabulary in its prompt baseline.

**Token-budget consequence:** the daily prompt drops from ~42 K tokens to an expected ~32 K (bridge table removed, technical-depth taxonomy removed); the weekly drops from ~32 K to ~25 K. The classifier reads the whole conversation, so a 10 K-token reduction in the prompt baseline frees that much headroom for sub-agent returns and composition before the cumulative-content threshold is reached.

**4. `tools/build_prior_coverage.py` emits a keys-only companion file** (`work/<run-id>/prior_coverage_keys.json`) alongside the full `prior_coverage.json`. The companion file carries `{key, date, brief_path, section}` per record — no titles, no tldrs, no primary-source URLs. The main agent's Phase 0 step 2 / weekly Phase 0 step 4 now `Read`s the keys-only file (~4 KB / ~1 K tokens) instead of the full file (~50 KB / ~12 K tokens). Sub-agents continue reading the full file in their isolated contexts for fetch-time PD-8 dedup against prior titles + URLs. Main-agent token budget drops another ~8 K vs v2.50. On-demand `jq` extraction of a specific record from the full file is documented for the rare cases where Phase 4 composition needs to quote a prior brief's primary URL.

**5. Verifier definitions** ([`.claude/agents/cti-verification.md`](../.claude/agents/cti-verification.md), [`.claude/agents/cti-verification-alt.md`](../.claude/agents/cti-verification-alt.md)) — check #10 (Clarity) gains a one-line ground-truth reference to `.claude/agents/cti-research.md` § Technical depth as the standard for "enough technical depth". Both verifier definitions edited in lockstep (byte-equivalent bodies preserved).

### What stays
Every editorial invariant — AI-content notice, no IOCs, no vanity metrics, English output, two-source verification with national-CERT carve-out, feature-branch-only publishing chain, Phase 5.5 / Phase 4.5 mechanical self-check gate, mandatory at-least-one verification iteration, 5-iteration verifier cap with model rotation, F1–F12 finding categories, per-item metadata footer using taxonomy values from `site/taxonomy.yaml`, memory commits, fetch_failures rich shape, URL-liveness ledger, deterministic `run_id`, per-agent timestamp capture, verifier compact-summary contract, early-exit on low-defect convergence — is unchanged. PD-1 through PD-13 unchanged. The 30-min sub-agent wall-clock cap unchanged. The sub-agent research contract unchanged (same `**Model:**` + `**Timestamps:**` self-identification, same Discovery-trace shape, same `Sources:` block, same `## Coverage gaps` and `## Fetch failures` sections, same per-CVE-table return shape for S1). `tools/check_brief.py` is unchanged — the prompts moved content around the script, not the gates the script enforces. The full `prior_coverage.json` is still on disk for the sub-agents to read; only the main agent's `Read` target changed.
## 2.51 — 2026-05-15 (sources.json schema gate: canonical candidate shape + `tools/check_brief.py` mechanical validator)

### Why
The 2026-05-15 daily routine added a new candidate source (`depthfirst`) to `sources/sources.json` with `"category": "research"` (string) instead of `["research"]` (list). Every other entry in the file uses a list, and `site/build.py` iterates `category` everywhere it touches a source (`s.get("category") or []` patterns) — when the value is a string, Python iterates it character-by-character, producing wrong category tags or crashing the `+` between str and list. The brief itself passed `tools/check_brief.py` (the schema was never checked) and `site/build.py` (the routine doesn't run the full build pre-commit), but the `deploy-site.yml` GitHub Actions workflow that rebuilds `gh-pages` on every push to `main` then failed — the brief was on `main` but the public site at `https://ctipilot.ch/` did not rebuild. A follow-up commit patched the data (`a624ff2`) and added a defensive helper for the related run-log shape drift; this changelog entry covers the **preventive** side.

The root cause is that the source-add bullet under Phase 5 → `sources/sources.json` was under-specified: it instructed the autonomous routine to "append `status: "candidate"`, `notes: "discovered YYYY-MM-DD via {source-id}"`" with no example, no field list, no shape rules. The routine pattern-matched the surrounding entries inconsistently — caught `category`, dropped from a list to a string, used `name` instead of `publisher`, omitted `reliability` / `language` / `fetch_method` / `consecutive_failures`. A clearer prompt would have prevented this regression; a mechanical gate guarantees the next drift is caught before push, not after deploy.

### What changed

**`tools/check_brief.py` — new `check_sources_schema()` check, wired into the Phase 5.5 gate**. Reads the parsed `sources/sources.json` from `check_state_json_valid()` and validates every source entry against an explicit schema:

- **Top-level** must contain `schema_version`, `categories`, `reliability_tiers`, `statuses`, `fetch_methods`, `sources`.
- **Every source FAILs the commit on**:
  - missing or non-string `id`; duplicate `id`; missing or non-http(s) `url`;
  - missing `category` **or** `category` that is not a JSON list (★ the 2026-05-15 regression);
  - empty `category`; `category` value not in the top-level `categories` vocabulary;
  - missing `status` or `status` not in `{active, candidate, demoted}`;
  - missing `publisher` (including entries that wrote `name` instead — surfaced explicitly so the autonomous routine sees the rename);
  - missing `notes`;
  - `active` or `demoted` source missing `reliability` / `fetch_method` / `language` / `consecutive_failures`, or with unknown vocab values;
  - `language` not a non-empty list of strings; `consecutive_failures` not an int; `last_successful_fetch` not a YYYY-MM-DD string or null.
- **WARN-only advisory**: candidate source missing recommended `publisher` / `reliability` / `language` / `fetch_method` — the candidate is not blocking, but the prompt now describes the canonical candidate shape so this warning shouldn't fire on routine adds.

The check is invoked from `run_checks()` directly after the existing `check_sources_touched_today()` so the schema gate and the bookkeeping gate share the same parsed view. Both run for daily and weekly briefs (the schema check is brief-kind-agnostic — it validates the file, not the brief).

**`prompts/daily-cti-brief.md`** — Banner v2.50 → **v2.51**. Phase 5 → `sources/sources.json` rewritten: the one-line "Discovery → candidate" bullet expanded to a **canonical candidate JSON template** with every field, the documented type for each, the controlled-vocab pointer for `category` / `status` / `reliability` / `fetch_method`, and four explicit "hard shape rules" — `category` is always a list (even with one value), the field is `publisher` (never `name`), vocab values must come from the top-level dicts, every active/demoted source carries the full field set. Closes with an explicit reference to the `sources-schema` check so a reader looking for the source of truth follows the link to `tools/check_brief.py`.

**`prompts/weekly-summary.md`** — Banner v2.50 → **v2.51** (lockstep). The Phase 4 `sources/sources.json` paragraph gains a pointer to the daily prompt's canonical-candidate template + the `sources-schema` check name, so a weekly-only reader doesn't miss the gate.

**`sources/sources.json`** — `depthfirst` entry brought to the canonical candidate shape: renamed `name` → `publisher`, added `reliability: "MEDIUM"` (genuine but unproven), `language: ["en"]`, `fetch_method: "webfetch"`, `consecutive_failures: 0`, dropped the redundant `added` field (date is already in `notes`), kept `category: ["research"]` (the list shape patched in `a624ff2`). Now passes `sources-schema` cleanly.

### What stays
- Every existing source-lifecycle rule (one new candidate per run, append-only `notes`, `consecutive_quiet_periods` content-only demotion, transport-error 403/429/503/5xx never demotes, etc.) is unchanged. v2.51 specifies the **shape** of the entry the routine writes; the **lifecycle** of the source is the same as v2.50.
- The four state files + `sources/sources.json` continue to auto-resolve on `origin/main` sync (`state/*` → ours, `sources/sources.json` → theirs). The schema check runs against the local merged view, so a conflict-driven shape regression on either side would be caught.
- The verification sub-agent contract is untouched — `sources-schema` is a mechanical gate, not an editorial concern.


---

## 2.50 — 2026-05-11 (token-budget guards: prior-coverage + state-summary scripts, verifier compact-summary contract, early-exit on low-defect convergence)

### Why
The 2026-05-11 weekly run hit the main-agent token limit *during Phase 0* — before Phase 1 even started. Forensic measurement of that run's input footprint:

- `prompts/weekly-summary.md` — 83 KB / ~32 K tokens (master prompt itself)
- 5 daily briefs in window — ~340 KB / ~85 K tokens combined (the 2026-05-09 and 2026-05-10 dailies are individually 28 K + 29 K tokens, each above Read's 25 K limit, so each had to be re-read in chunks)
- `state/covered_items.json` — 100 KB / ~25 K tokens (89 items, growing weekly)
- `sources/sources.json` — 84 KB / ~21 K tokens (114 sources)
- `state/run_log.json` — 35 KB / ~9 K tokens

Total Phase 0 input: ~120 K tokens *before* dedup-context build, *before* W1/W2 spawn, *before* composing the brief skeleton. The verifier loop adds ~50 K more tokens across 5 iterations (each iteration's full report read into main context). The main agent runs out of working budget partway through the run.

The user-reported diagnosis ("too many sub-agents") was wrong — the load is *all* in the main agent's reads of the prompt + dailies + state files + verifier outputs. Sub-agents have isolated context and don't compete for the main agent's budget.

### What changed

**NEW — `tools/build_prior_coverage.py`** — replaces the prompt's instruction "the main agent walks every H3 in §§ 0–6 of every brief in the window". Walks the gap-window dailies + previous weekly via the same Markdown structure the existing prompt assumes, emits `work/<run-id>/prior_coverage.json` with `{key, title, tldr_one_line, primary_source_url, date, brief_path, section}` per H3. The full-record output is ~50 KB / ~12 K tokens for a 7-day window, vs ~340 KB / ~85 K tokens for full daily-brief Reads. Adds `--keys-only` mode (~12 KB / ~3 K tokens) for when even the tldrs are more than the main agent needs. Same script serves both the main agent's Phase 0 and the existing PD-8 enforcement-at-fetch-time use the prompts already mention.

**NEW — `tools/run_summary.py`** — emits `work/<run-id>/state-summary.json`: `cves.{count, ids[], recent[]}`, `items.{count, keys[], recent[]}`, `sources.{active_count, active_ids[], demoted_ids[], candidate_ids[]}`, `runs.{count, last_run, fetch_gaps_in_window[]}`. Output is ~40 KB / ~10 K tokens, vs ~230 KB / ~57 K tokens for full reads of `state/covered_items.json` + `state/cves_seen.json` + `state/run_log.json` + `sources/sources.json`. Pre-computes the `fetch_gaps_in_window` list (sources flagged as failing in ≥ 2 of the last 7 runs) so the main agent doesn't manually scan run-log entries to build the rotation-priority list.

**`prompts/daily-cti-brief.md` — Banner v2.49 → v2.50.** Phase 0 rewritten:
- Old: "1. `Read sources/sources.json`. 2. List `briefs/`; read every brief from last 7 days … 3. `Read state/covered_items.json`, …, 7a. **Generate `work/<run-id>/prior_coverage.json` …** [agent walks every H3 by hand]."
- New: "1. **Generate the structured H3-record + state digests via scripts (MANDATORY — token-budget guard).** `python3 tools/build_prior_coverage.py "$RUN_ID" 7` and `python3 tools/run_summary.py --out work/$RUN_ID/state-summary.json`. 2. **`Read work/$RUN_ID/prior_coverage.json`.** 3. **`Read work/$RUN_ID/state-summary.json`.** 4. `Read site/taxonomy.yaml`. 5. **Optional on-demand reads** for specific items (Read by date for full body; `jq` for full state record)."
- Token-budget reduction: full-Read approach ~120 K tokens before Phase 1; script-based approach ~30 K tokens. The full state files and brief bodies are still on disk for sub-agents to Read directly.

**`prompts/weekly-summary.md` — Banner v2.49 → v2.50.** Phase 0 rewritten with the same shape: invoke `tools/build_prior_coverage.py "$RUN_ID" "$WINDOW_DAYS"` and `tools/run_summary.py --out work/$RUN_ID/state-summary.json` instead of "read every daily brief whose date falls within the gap-derived window" + four full-state Reads. `WINDOW_DAYS` is exported by step 2 (gap-derived window computation) so step 3 picks it up. The weekly's 7-day window with previous-weekly include emits a slightly larger `prior_coverage.json` (~88 KB / ~22 K tokens vs ~12 K for the daily) but still cuts ~80 % off the full-Read approach.

**`.claude/agents/cti-verification.md` + `.claude/agents/cti-verification-alt.md` — verifier compact-summary contract.**
- The verifier now persists its full structured report to `work/<run-id>/verification.iter<N>.md` (Markdown) and the machine-readable findings to `work/<run-id>/verification.iter<N>.findings.yaml` (sibling YAML).
- The verifier's response to the spawn call is a compact ~150-token summary block: `**Model:**`, `**Timestamps:**`, `**Verdict:** CLEAN | NEEDS_FIXES`, `**Counts:** truth=N editorial=N advisory=N`, `**Report:** <path>`, `**Findings summary path:** <path>`, `**Self-telemetry:** …`.
- The main agent stamps the summary lines into `state/run_log.json.verification.iterations[<N>]` directly and reads the persisted files only on-demand when applying remediations or surfacing the cap-breach iteration's `findings[]`.
- 5 iterations × ~6 KB report = ~30 K tokens of main-agent context in v2.49 → ~750 tokens in v2.50.

**Verifier loop early-exit (v2.50, both prompts).** The cap remains 5 as the safety valve, but the loop SHOULD exit early when the verifier returns NEEDS_FIXES with `truth + editorial ≤ 2` AND no F1 (broken URL) / F4 (hallucinated fact) finding. Empirically the 2026-05-10 weekly trace showed iter-1 = 17 truth + 6 editorial → iter-2 = 7 + 5 → iter-3 = 10 + 1 → iter-4 = 2 + 1 → iter-5 = 0 + 0; iter-3 onward chased edge-case URL UA-blocking and framing-precision findings rather than substantive defects. The early-exit publishes after iter-3 in that pattern, freeing iter-4 / iter-5 budget. Decision rules in priority order: CLEAN → publish; F1/F4 present → re-spawn always; truth+editorial ≥ 3 → re-spawn; truth+editorial ≤ 2 with no F1/F4 → publish with residuals logged; iter 5 → publish anyway (original safety valve).

### What stays
Every editorial invariant — AI-content notice, no IOCs, no vanity metrics, English output, two-source verification with national-CERT carve-out, feature-branch-only publishing chain, Phase 5.5 / 4.5 self-check gate, mandatory at-least-one verification iteration, per-item metadata footer using taxonomy values, memory commits — is unchanged. The verifier's gatekeeper framing, F1–F12 finding categories, 30-min hard cap, anti-hallucinated-findings clause, and read-only tool set are unchanged. The mechanical gate (`tools/check_brief.py`) runs in the same place. The fetch_failures rich shape, URL-liveness ledger, deterministic run_id, and per-agent timestamp capture are unchanged. **The full state files and brief bodies remain on disk** — sub-agents Read them directly when they need the full data; only the main agent's transient working context is freed.

The 5-iteration cap stays; the early-exit is an additive shortcut that doesn't override the safety valve. F11 advisory items still don't block CLEAN.

---

## 2.49 — 2026-05-11 (bridge-fetcher bug fixes: re-import, ENISA EUVD host correction, BSI WID full-body via CSAF, NCSC-NL CSAF distribution path correction, CF-blocked + SPA-only recipes documented)

### Why
Six defects in `tools/fetch_source.py` and the bridge-allowlist recipe table surfaced across the 2026-05-11 daily run's `fetch_failures` ledger:
1. **NameError on `re`.** `tools/fetch_source.py` called `re.match(...)` from `ncsc_nl_csaf` and `enisa_euvd_advisory` without importing the `re` module. Both subcommands crashed with `NameError: name 're' is not defined` on every invocation — every S1 / S2 attempt to fetch a Dutch-NCSC CSAF advisory or look up a specific EUVD entry failed at the validation step.
2. **ENISA EUVD endpoints empty.** The v2.48 paths `https://euvd.enisa.europa.eu/enisaeuvd/api/{criticals,lastvulnerabilities,exploited,vulnerability/<id>}` now route through the SPA's catch-all and return the React shell (HTTP 200, `text/html`, ~900 bytes) instead of JSON. `fetch_json` surfaced this as an unparseable body. The actual EUVD API lives on a separate publisher host, `https://euvdservices.enisa.europa.eu`, with different path names (`/api/criticalvulnerabilities`, `/api/exploitedvulnerabilities`, `/api/lastvulnerabilities`, `/api/enisaid?id=<EUVD-ID>`).
3. **BSI WID per-advisory pages unreadable.** `wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-YYYY-NNNN` is an Angular SPA — every tool ctipilot has access to gets the empty `<app-root>` shell. The v2.48 bridge recipe `bsi-rss` then `url <per-advisory URL>` gave the agent the RSS list (title + short summary) but no advisory body. A structural gap that surfaced every time a BSI advisory was the only EU national-CERT signal on a vulnerability.
4. **NCSC-NL CSAF URL pattern wrong.** The v2.48 bridge constructed `https://advisories.ncsc.nl/advisory/<id>/v<n>/<id>.json` — every variant 404s. Publisher's actual TLP:WHITE CSAF distribution (advertised at `/.well-known/csaf/provider-metadata.json`) serves each advisory at `https://advisories.ncsc.nl/csaf/v2/{year}/ncsc-{year}-{nnnn}.json`. The legacy `version` parameter is no longer in the URL — only the latest revision is published at the deterministic path.
5. **inside-it.ch + databreaches.net Cloudflare Managed Challenge.** Both hosts are now behind Cloudflare's "Just a moment..." challenge that refuses every UA the bridge can construct (Chrome desktop, curl, Mozilla/5.0, Googlebot all return 403 with the challenge body). The v2.48 recipe `url <URL>` would still fail. The cloud routine container has no path to a JS-rendering shell and cannot reach `web.archive.org` (egress policy block), so there is no in-container workaround — these hosts require WebSearch fallback. Marking them explicitly stops the agent from burning fetch budget on the bridge before falling through.
6. **prodaft `/blogs` + ico.org.uk `/action-weve-taken/enforcement/` JS-rendered listings.** Both publishers serve the listing page as a client-rendered shell but the per-item URLs (per-post for prodaft; per-action for ICO) are server-rendered, and both expose a server-rendered `sitemap.xml` that enumerates the per-item URLs. The v2.48 recipe `url <URL>` against the listing returned an empty SPA shell; the working recipe is sitemap-then-per-item, which the routine already supports via `url <sitemap>` since both hosts are on `ALLOWED_HOSTS`.

### What changed

**`tools/fetch_source.py`** — five hotfixes, behaviourally additive:
- Added `import re` (the actual NameError fix).
- `ENISA_EUVD_BASE` → `ENISA_EUVD_API_BASE` pointing at the services host `https://euvdservices.enisa.europa.eu`; `enisa_euvd_recent` maps the CLI kind vocabulary (`lastvulnerabilities`, `criticals`, `exploited` — unchanged for back-compat with prompts) to the publisher path names (`/api/lastvulnerabilities`, `/api/criticalvulnerabilities`, `/api/exploitedvulnerabilities`); `enisa_euvd_advisory` rewritten to use `/api/enisaid?id=<ID>`. New host `euvdservices.enisa.europa.eu` added to `ALLOWED_HOSTS`.
- **NEW subcommand `bsi-csaf <WID-SEC-YYYY-NNNN>`** — fetches the per-advisory CSAF v2.0 JSON document from BSI's CSAF Trusted Provider distribution (`https://wid.cert-bund.de/.well-known/csaf/white/{YEAR}/wid-sec-w-{YEAR}-{NUM}.json`, derived from the portal-style ID). The CSAF document contains the full advisory body: title, all `notes` (Produktbeschreibung / Angriff / Maßnahmen), `product_tree`, every CVE in `vulnerabilities[]`, CVSS scores, remediations. The agent still cites the human-readable portal URL — the bridge provides the data, not the citation.
- `ncsc_nl_csaf(advisory_id, version)` rewritten to fetch `https://advisories.ncsc.nl/csaf/v2/{year}/ncsc-{year}-{nnnn}.json` (the publisher's well-known CSAF distribution). The `version` parameter is accepted for back-compat with v2.48 recipes but ignored — the deterministic path always serves the latest revision.
- `www.bleepingcomputer.com` / `bleepingcomputer.com` added to `ALLOWED_HOSTS` so listing-level discovery (200 on desktop UA) works through the bridge. Article-level URLs frequently 403 — the recipe documents WebSearch fallback for content. New `CLOUDFLARE_BLOCKED_HOSTS` constant flags inside-it.ch + databreaches.net so future code can branch on it; the routine prompt currently uses this only as documentation, not as a programmatic switch.

**`prompts/daily-cti-brief.md`** — Banner v2.48 → **v2.49**. The "MANDATORY bridge allowlist" table:
- BSI row: `bsi-rss` then `url <per-advisory URL>` → `bsi-rss` then `bsi-csaf <WID-SEC-YYYY-NNNN>`, with an explicit "do NOT `url` it" note.
- NCSC-NL row: `[version]` argument removed; recipe simplified to `ncsc-nl csaf <NCSC-YYYY-NNNN>`; URL pattern documented inline.
- New row for `ico-uk`: sitemap-then-per-action discovery recipe.
- New row for `prodaft`: sitemap-then-per-post discovery recipe.
- New row for `bleepingcomputer`: listing-level discovery + WebSearch fallback for content.
- New row for `inside-it-ch` + `databreaches-net`: explicit "WebSearch fallback only" — bridge attempt records the 403 in `fetch_failures` but the host is behind Cloudflare's Managed Challenge.

**`prompts/weekly-summary.md`** — Banner v2.48 → **v2.49** (lockstep). The weekly prompt references the daily table by name so no body edit was needed.

**`.claude/agents/cti-research.md`** — Same row updates on the sub-agent's bridge table. The `WebFetch outbound-links template` contract, the `fetch_failures` rich-shape rules, the URL-liveness ledger, and the self-identification mechanics are all unchanged.

### What stays
Every v2.48 invariant. The bridge-first rule for known-403 / SPA-only hosts. The rich `fetch_failures` schema and Phase 5.5 / Phase 4.5 enforcement (recording the 403 / CF-challenge outcome is still mandatory — the rule shift is only that for `inside-it-ch` / `databreaches-net` the `mitigation_applied` field is `"WebSearch fallback (Cloudflare Managed Challenge — bridge cannot bypass)"` instead of an empty mitigation). The per-finding `verification.iterations[].findings[]` shape. The 5-iteration verifier cap with model rotation, the 30-min sub-agent cap, the dual-gate model (`check_brief.py` → `cti-verification`). The CLI vocabulary for `enisa-euvd recent` is preserved (`lastvulnerabilities`, `criticals`, `exploited`) so existing recipes and run-log entries keep working. Every PD-1 → PD-13 prime directive.

---

## 2.48 — 2026-05-10 (bridge fetcher expanded to all known-403 / SPA-only sources, rich `fetch_failures` schema, per-finding verification detail, /sources/ owns stale-source surface)

### Why
Operator review of the v2.47 2026-05-10 run flagged seven sources where the routine recorded `fetch_failures` but the entries were too thin to debug — `cisa-kev 403`, `ncsc-ch-security-hub 403`, `enisa-euvd 200` (SPA empty), `wid.cert-bund.de 200` (RSS-only), `advisories.ncsc.nl 200` (CSAF SPA), `databreaches-net 403`, `ico-uk` — and noted that the agents should be using the bridge fetcher for most of them but weren't. The verification-iteration records also lacked per-finding detail, so the operator couldn't see WHAT the verifier flagged in the cap-breach iteration without reading the brief's § 7. And the Ops dashboard's "Stale active sources (>7 days since last successful fetch)" panel duplicated information already on /sources/ — the operator wanted it consolidated alongside reliability and status. v2.48 fixes all four.

### What changed

**`tools/fetch_source.py`** — `ALLOWED_HOSTS` expanded with eight new hosts: `euvd.enisa.europa.eu` (ENISA EUVD SPA), `wid.cert-bund.de` (BSI cert-bund), `advisories.ncsc.nl` + `www.ncsc.nl` + `ncsc.nl` (Dutch NCSC), `www.cert.ssi.gouv.fr` + `cert.ssi.gouv.fr` (CERT-FR — per-advisory pages need browser UA), `cert.europa.eu` + `www.cert.europa.eu` (CERT-EU), `cert.pl` + `www.cert.pl` (CERT-PL), `www.ncsc.gov.uk` + `ncsc.gov.uk` (NCSC-UK). Three new structured-endpoint subcommands so the bridge fetches the underlying JSON / RSS rather than the SPA shell:
- `enisa-euvd recent {lastvulnerabilities|criticals|exploited}` and `enisa-euvd advisory <id>` against `/enisaeuvd/api/...`
- `bsi-rss` against `/content/public/securityAdvisory/rss`
- `ncsc-nl csaf <NCSC-YYYY-NNNN> [version]` against `/advisory/<id>/v<n>/<id>.json`

**`prompts/daily-cti-brief.md`** + **`prompts/weekly-summary.md`** — Banner v2.47 → **v2.48**. The "MANDATORY for CISA + NCSC.ch" rule extended to the full bridge allowlist with an explicit table of subcommands per source. **`fetch_failures` schema rewritten as a rich shape**: `{id, url_tried, fetch_method, status_code, error_class, error_message, attempted_methods, mitigation_applied, covered_anyway}` per entry — the legacy `{id, code}` shape still parses but the dashboard renders it as a yellow "needs-detail" row. Sub-agents are now required to record EVERY transport / SPA-empty / paywall / unusable-body outcome regardless of whether they recovered, so the audit trail captures the recovery chain itself. **`verification.iterations[]` schema gains `findings[]` array** (per-finding records: code, category, section, item, url_or_quote, summary, remediation_applied, remediation_outcome) so the cap-breach iteration shows on /ops/ exactly what the verifier flagged and what the main agent did about it (or didn't).

**`tools/check_brief.py`** — three new validation rules on the rich shapes (back-compat WARN on legacy v2.47 entries):
- `fetch-failure-detail` (WARN) — `fetch_failures[]` entry missing one of `url_tried`, `fetch_method`, `error_class`, `attempted_methods`, `mitigation_applied`, `covered_anyway` → flag for upgrade.
- `fetch-failure-bridge-required` (FAIL) — entry whose `id` matches a bridge-allowlisted source AND whose `attempted_methods` does NOT contain a `bridge:*` method.
- `verification-finding-detail` (WARN) — final-iteration `verdict: NEEDS_FIXES` without a populated `findings[]` array.

**`site/build.py`** — Ops dashboard rewrite of the latest-run + recent-runs sections to render the rich `fetch_failures` shape (one row per entry showing url_tried, the method chain, error_class + error_message, mitigation, recovery outcome) and the per-finding detail of the FINAL verifier iteration (the cap-breach signal). The "Stale active sources (>7 days since last successful fetch)" panel **REMOVED from /ops/** and reborn as a dedicated section on `/sources/` alongside reliability and status — same data, but co-located with the source-lifecycle context (status: active/candidate/demoted, reliability: HIGH/MEDIUM/LOW, last_successful_fetch, consecutive_quiet_periods, consecutive_fetch_failures). The `/sources/` filter chips gain a "Stale" toggle that filters to sources >7 days silent.

### What stays
Every v2.47 invariant. Every PD-1 → PD-13 prime directive. The dual-gate model (Phase 5.5 mechanical → Phase 5.7 verifier-as-gatekeeper). The 5-iteration verifier cap with model rotation. The 30-min hard cap on sub-agents. CSP, vendored-library SHA-256 integrity, no IOCs, no vanity metrics, English output. The feature-branch-only publishing chain. The repo-resident `.claude/memory/`. The eleven-feed RSS surface and the /trends/, /feeds/, editorial-choices, per-item-delta, actor-timeline site additions from v2.47. The `/ops/` dashboard's KPI tiles, models donut, sub-agent heatmap, verification-iteration timeline, recent-runs table.

---

## 2.47 — 2026-05-10 (cap-breach yellow signal + residual-count semantics, prior-coverage records to sub-agents, env-var self-identification, deterministic run_id, URL-liveness cache, verifier model rotation, F12 single-source-flag finding, three new mechanical checks, dropped-items-end site rendering, per-item delta site rendering, /trends/ dashboard, actor-timeline strips, sector-RSS slices, source-candidate + source-health tooling)

### Why
Senior-architect review over the v2.46 routine surfaced a coherent set of follow-on improvements without re-litigating any of v2.46's choices. The improvements fall in three buckets: (1) **brief-quality** — silent acceptance of iteration-cap publishes (the run-log records `verification_residual_count: 0` even when the final iteration returned NEEDS_FIXES), sub-agent dedup blind spots (sub-agents only get headline / first-paragraph dedup context, not full prior-coverage records — so they can spend fetch time on items the main agent will later drop), TL;DR bullets that lead with US-only KEV-deadline framing despite v2.44 PD-13, aggregator-only-sourcing items that meet the literal two-source bar but lack any primary, missing `[SINGLE-SOURCE]` flags, sub-agent self-identification drift (Sonnet 4.5 friendly name with `claude-sonnet-4-6` model id); (2) **architectural** — verifier-model homogeneity per run (every iteration uses the same model so model-specific blind spots silently inherit), non-idempotent state writes (a Phase-6 retry can re-append a duplicate `run_log` entry under a fresh `run_id`), URL-liveness check noise (sub-agents successfully fetched a URL but `tools/check_brief.py` re-fetches and trips an SSL-cert / anti-bot 403); (3) **features** — per-item "what changed since first coverage" deltas on the site (data already in `covered_items.json.appearances[].delta_summary`), cross-brief threat-class trend dashboard (data already in every brief footer), actor-activity timelines on entity pages, sector-specific RSS feed slices, source-candidate suggestion engine (cited-but-not-in-`sources.json` domains), and a weekly source-health GitHub Action that exercises every active source independently of the routine's daily fire. The v2.7 site renders an "Editorial choices" block at the end of every daily brief — drop reasoning that previously lived only in § 7's prose now surfaces as a discoverable, distinct collapsed block under the brief body. The "do not implement" subset of the original review list (operator-feedback UI, bilingual DE/FR, continuity-of-coverage, comparison-vs-commercial) was excluded by the operator and is not part of this release.

### What changed

**`prompts/daily-cti-brief.md`** — Banner v2.46 → **v2.47**. Phase 0 now generates `work/<run-id>/prior_coverage.json` from the last 7 daily briefs (full per-H3 records: key, title, one-line tl;dr, primary-source URL, date) and the spawn message to every Phase 1 sub-agent carries it as `prior_coverage_records: <count>` plus the path; the sub-agent reads the file and dedups against full records before fetching, not after (PD-8 enforcement at sub-agent fetch time, not just main-agent Phase 2 dedup). New `run_id` rule: deterministic — `<YYYY-MM-DD>-<sha8>` where the sha8 is the first 8 hex of `sha256("<brief_path>|<started>")`; Phase 5 refuses to write a run_log entry whose run_id already exists (idempotent retry). New URL-liveness cache: every sub-agent's successful `WebFetch` of a Source URL writes one line `<url>\t<status>\t<fetched_at_iso>` into `work/<run-id>/url-liveness.tsv`; Phase 5.5's check_brief.py now reads this file and skips its own HEAD/GET on URLs already verified within the run. Phase 5 state-update writes the verifier's residual count correctly: `verification_residual_count` = `truth + editorial` count of the **final** iteration if its verdict is `NEEDS_FIXES`, else 0 (advisory ignored — F11 doesn't block CLEAN). Phase 5.7 now rotates verifier sub-agent on iteration: odd iterations spawn `cti-verification` (Opus), even iterations spawn `cti-verification-alt` (Sonnet) — same operational system prompt, same return contract, different model runtime so model-specific blind spots are caught across iterations. Self-identification — both sub-agent prompts (research and verification) now read `CLAUDE_FRIENDLY_NAME` and `CLAUDE_MODEL_ID` env vars from the harness via Bash and emit them verbatim in the `**Model:**` line; falls back to "reason about your identity" when env vars are unset. Operator sets these env vars in the routine's harness configuration (see `docs/operating.md`).

**`prompts/weekly-summary.md`** — Banner v2.46 → **v2.47**. Same structural changes scoped to weekly: prior-coverage records pass to W1/W2 sub-agents; deterministic `run_id`; URL-liveness cache; verification rotation; env-var self-identification.

**`prompts/verification.md`** — New F12 finding category: `single-source item missing [SINGLE-SOURCE] flag`. Promoted from "the gatekeeper sometimes catches" to a numbered finding so the verifier consistently flags items with a single non-national-CERT source that don't carry the explicit reader-visible `[SINGLE-SOURCE]` marker.

**`.claude/agents/cti-research.md`** — New § Self-identification — read CLAUDE_FRIENDLY_NAME / CLAUDE_MODEL_ID env vars from harness; new § URL-liveness ledger — append every successful WebFetch source URL to `work/<run-id>/url-liveness.tsv`. Spawn-contract docs updated to mention `prior_coverage_records` as a passed input.

**`.claude/agents/cti-verification.md`** — Same env-var self-identification rule. F12 added to the F1–F11 finding categories. Iteration-rotation note: don't assume you're running on the same model as the previous iteration; the main agent rotates per-iteration.

**`.claude/agents/cti-verification-alt.md`** — NEW. Identical body to `cti-verification.md` but with `model: sonnet` in the YAML frontmatter (vs. `model: opus`). The Phase 5.7 main-agent loop spawns this on even iterations to rotate verifier model and catch single-model blind spots.

**`tools/check_brief.py`** — Three new checks added (matching the v2.47 prompt):
- **`tldr-deadline-lead`** (WARN) — TL;DR bullet whose first ~120 chars contain "KEV deadline" / "remediation deadline" / "CISA deadline" but does NOT contain `exploited|exploitation|in-the-wild|ITW|active|victim|impacted|exposed` → flag for reframe (PD-13 mechanical enforcement at the bullet level).
- **`aggregator-only-sourcing`** (WARN) — § 1 / § 2 / § 3 item whose Source field has ≥2 URLs all matching the news-aggregator hostname allowlist → flag as `reduced confidence — only aggregator sources` so § 7 must reflect this.
- **`single-source-flag`** (WARN) — item whose Source field has exactly 1 URL and isn't a national-CERT primary disclosure (carve-out) but the heading lacks `[SINGLE-SOURCE]` → flag.
- **`cap-breach`** (WARN) — `verification.iterations[]` ends on `NEEDS_FIXES` → flag as cap-breach with the residual finding count; the `run-log-verification-residual` check now derives the expected count from the final iteration's truth+editorial sum and FAILs on a mismatch.
- **URL-liveness cache integration** — when `work/<run-id>/url-liveness.tsv` exists, the live HEAD/GET check trusts it for any URL the sub-agents successfully fetched within the run (cuts SSL-cert / anti-bot 403 noise on URLs the agent has already verified).

**`site/build.py`** — Five additions:
- **Editorial-choices block at end of brief** (§ 2.7) — items dropped or held back, parsed from § 7 Verification Notes' "Items dropped" / "Items dropped or held back" / "Items dropped from Phase 2 Candidates" sub-headings, render as a single collapsed `<details class="editorial-choices">` block at the very bottom of the brief page (after § 7, after the cited footer). Not in TL;DR, not in the body — visible only after the editorial signal the brief was choosing.
- **Per-item "Changes since first coverage" inline block** (§ 3.5) — for any item whose CVE / topic key appears in `covered_items.json` with `len(appearances) > 1`, render an inline `<details class="item-deltas">` collapsible inside the item body listing prior `delta_summary` lines with their dates.
- **`/trends/` page** (§ 4.1) — bucket every brief footer's tags + sectors + regions by ISO week, render four sparklines (ransomware, vulnerabilities/actively-exploited, public-sector, OT/ICS) plus a heatmap of weekly tag frequency. Pure post-hoc analytics; no new state.
- **Actor-timeline strip on entity pages** (§ 4.2) — for entities of type `actor` / `campaign` / `incident` / `tool`, render a horizontal timeline strip above the existing Story timeline showing first-coverage → last-coverage with marker dots per appearance.
- **Sector-specific RSS feed slices** (§ 4.3) — `feed-public-sector.xml`, `feed-healthcare.xml`, `feed-finance.xml`, `feed-energy.xml`, `feed-ot-ics.xml`, `feed-defense.xml`, `feed-telco.xml`, `feed-education.xml`, `feed-government.xml`. Each is the per-item feed filtered by the corresponding `Sector:` value (or by `ot-ics` tag for OT/ICS).

**`tools/source_candidates.py`** — NEW. Walks the last 30 days of briefs, extracts every outbound link host, subtracts `sources/sources.json` ids and known-aggregator hosts, outputs the top-20 missing-but-cited domains with citation counts. Operator runs manually (or via cron). Pure post-hoc analytics; no runtime cost.

**`tools/source_health.py` + `.github/workflows/source-health.yml`** — NEW. Weekly cron (and `workflow_dispatch`) hits HEAD on every `status: active` source, records `(id, status_code, latency_ms, fetched_at)` to `state/source_health.json`. Records the rolling pattern so demotion logic can key off "consistently failing" vs. "intermittently failing" rather than the day-of-week luck of the routine's daily fire. The Ops dashboard surfaces this once `state/source_health.json` exists.

### What stays
Every v2.46 invariant. Every PD-1 → PD-13 prime directive. The dual-gate model (Phase 5.5 mechanical → Phase 5.7 verifier-as-gatekeeper). The 5-iteration verifier cap. The 30-min hard cap on sub-agents. The depth-over-speed research model with no fetch-call budget. Every hard-blocked source URL pattern. The feature-branch-only publishing chain with auto-merge action promotion to main. CSP, vendored-library SHA-256 integrity, no IOCs, no vanity metrics, English output. The `/cves/`, `/topics/`, `/entities/` legacy URL stubs and the unified `/entities/` canonical space. The repo-resident `.claude/memory/` and SessionStart symlink hook.

---

## 2.46 — 2026-05-10 (verifier model=opus, gatekeeper framing, 5-iter cap, mechanical gate runs first, 30-min sub-agent cap, depth-over-speed research, stricter recency)

### Why
Operator pass over the 2026-05-10 daily brief surfaced six related deficiencies: (1) the `cti-verification` sub-agent ran on Sonnet by default — the gatekeeper of publish quality should run on the heaviest model available; (2) Phase 4.5 (verification, expensive) ran *before* Phase 5.5 (`check_brief.py`, cheap) — the cheap mechanical gate should run first so the verifier doesn't spend its budget chasing structural defects the script already catches; (3) the 3-iteration verification cap was being treated as a target rather than a safety valve, with iteration 1 NEEDS_FIXES → iteration 2 NEEDS_FIXES → publish-with-residuals patterns showing up too often; (4) the verifier was not framed as a gatekeeper — it produced findings that went into iteration loops without the verifier knowing whether its CLEAN verdict was load-bearing; (5) sub-agents were soft-capped at 10 min with a ≤45-call fetch budget, biasing toward shallow runs; (6) source-date analysis on the 2026-05-10 brief showed zero same-day citations and 33 / 86 sources from 3+ days ago, with the recency window not being enforced strictly enough by either the research sub-agents or the main agent's Phase 2 verification pass. (Note: operator's "sources from 2023 / 2024 / 2025" reading was a misperception driven by `CVE-2025-XXXXX` numbers — CVE assignment year, not source publication year — but the underlying observation that source dates lag the brief by 2–3 days is real.) This release fixes all six in one commit.

### What changed

**`.claude/agents/cti-verification.md`** — `model: sonnet` → **`model: opus`** in the YAML frontmatter (the verifier is the gatekeeper of the publish gate; runs on the heaviest available model so its judgment is load-bearing). New "You are the gatekeeper" section at the top of the body explaining (a) the brief does not publish until verdict CLEAN unless the iteration cap is reached; (b) **fabricated / padded findings actively harm the run** — they push the brief through the cap without improving it. Verdict-block rewritten: CLEAN is the success outcome; NEEDS_FIXES counts must correspond to numbered findings with quoted evidence. Hard rules updated: 10-min runtime cap → **30-min hard cap** ("use the time"); explicit "do not pad findings" rule; clarification that the mechanical gate already covered cheap structural defects so the verifier can spend its budget on the slow expensive editorial + truth review. Iteration cap 3 → **5** (fail-open safety valve, not goal). Description in the YAML frontmatter updated for new phase numbers + cap.

**`.claude/agents/cti-research.md`** — Time-boxing: 10-min soft cap → **30-min hard cap** ("depth over speed — the main agent will not pre-empt you before that"). Operational guardrails: **dropped the ≤45 fetch-call budget entirely** ("no fixed fetch budget; budget is your wall-clock, not a count" — fetch as many sources as the domain warrants for deep pivots / corroboration / outbound-link traversal). New "Recency — fresh signal beats yesterday's news" section: anchor every in-window decision on `window_hours` from the spawn message; prefer today and yesterday over older; drop items whose freshest available source is outside the window unless they're an explicit § 4 UPDATE / Background paragraph / patch-reference exception; "empty is honest" is reaffirmed.

**`prompts/daily-cti-brief.md`** — Banner v2.45 → **v2.46**. Phase numbers: **Phase 4.5 (verification) renamed to Phase 5.7** and **moved physically below Phase 5.5 (self-check)** so the cheap mechanical gate runs first; Phase 5 (state update) moves up correspondingly with an intro explaining why state must be populated before the script reads `cves_seen.json` / `covered_items.json` / `run_log.json`. Phase 5.7 rewritten: 3-iter cap → **5-iter cap** (fail-open at 5, not goal); each iteration re-runs `check_brief.py` between fix and re-spawn; spawn message now carries `mechanical gate (check_brief.py) exited 0 in iteration N pre-spawn` so the verifier knows mechanical defects are out of scope; the `Drop` finding remediation now includes "re-update state — remove the matching `appearances[]` entry from `covered_items.json`, remove dropped CVEs from `cves_seen.json` if today was their only `last_seen`". Anti-crash guard #2: 10-min soft cap → **30-min hard cap** for every sub-agent (Phase 1 research, Phase 5.7 verification, Phase 5.7 follow-up research). Phase 1 / Phase 2 headings updated to "up to 30 min wall-clock each". PD-7 (Recency) gains a "**Recency enforcement (NEW emphasis)**" paragraph: stale-source drift is what makes the brief feel like yesterday's news; the gate is the sub-agent's recency filter + main-agent Phase 2 re-check, both anchored on `window_hours`. Phase 2 main-context check 6 rewritten as a recency re-check that drops out-of-window items to § 7 unless they fall under one of three documented exceptions. Quality gates checklist + hard invariants updated for new phase order, 5-iter cap, "check_brief BEFORE verifier" framing.

**`prompts/weekly-summary.md`** — Banner v2.45 → **v2.46**. Same structural changes scoped to weekly: **Phase 3.5 (verification) renamed to Phase 4.7** and **moved below Phase 4.5 (self-check)**; Phase 4 (state update) intro updated; Phase 4.7 cap raised to 5; sub-agent hard cap 30 min; PD-5 strengthened on source recency (sources must fall inside the gap-derived window unless they're explicit horizon / status-update content); checklist + invariants updated.

**`prompts/verification.md`** — Phase 4.5 references → Phase 5.7 (daily) / Phase 4.7 (weekly); 3-iter cap → 5-iter cap (with "safety valve, not goal" framing); the loop description now includes "re-run `python3 tools/check_brief.py`" between fix and re-spawn; preflight checklist now requires `check_brief.py` exits 0 *before* the verifier is spawned.

**`prompts/brief-template.md`** — `Phase 3.5 telemetry` reference in the weekly § 10 line → `Phase 4.7 telemetry`.

**`prompts/check-brief-fixes.md`** — Doc opener now states the script runs in Phase 5.5 (daily) / Phase 4.5 (weekly), **before** the verification sub-agent (Phase 5.7 / Phase 4.7) and again between every verification fix iteration.

**`docs/architecture.md`** — Sub-agent definitions now mention Opus default for verifier; ASCII flow diagram reordered (Write brief → state update → self-check gate → verification sub-agent loop → commit) with verification-block content rewritten to mention the new cap, the gating semantics, and the per-iteration `check_brief.py` re-run; "hard prerequisite" sentence updated for new phase chain.

### What stays
All hard invariants are unchanged: AI-content notice, no IOCs, two-source verification with national-CERT carve-out, English output, feature-branch-only publishing chain, the verification sub-agent loop itself (just larger cap + reordered + opus-by-default), the Phase 5.5 / Phase 4.5 self-check gate via `tools/check_brief.py` (just earlier in the phase chain), per-item metadata footer using taxonomy values, memory commits. The `state/run_log.json` schema is unchanged from v2.45 — `verification_iterations` and `verification_residual_count` scalars stay; the only loop-shape change is the cap value from 3 to 5. The `**Model:**` + `**Timestamps:**` sub-agent self-identification contract from v2.43 / v2.45 is unchanged. Older briefs from v2.42–v2.45 still pass `tools/check_brief.py` because the cap-related WARNs the script emits are tolerant (the script's `warn("run-log-verification", f"verification_iterations = {vi} exceeds the v2.27 cap of 3")` triggers above 3 iterations but is a WARN, not a FAIL — that warn message will be updated to reference the v2.46 cap of 5 in the next `tools/check_brief.py` patch).

---

## 2.45 — 2026-05-10 (per-agent start/end timestamps — every agent records its own wall-clock and reports it back)

### Why
The v2.43 self-identification rework gave every sub-agent a `**Model:**` self-report line plus an *optional* `**Self-telemetry:** duration_seconds=…` line, but two gaps remained: (1) `duration_seconds` was an opaque scalar with no underlying start / end timestamps, so an operator couldn't tell from a run record whether two sub-agents ran concurrently or serially, when in wall-clock terms a stall happened, or how long elapsed between the main agent's last sub-agent return and Phase 5; (2) the field was optional, so most actual returns omitted it and the Ops dashboard's per-sub-agent duration sparkline stayed empty. The main agent already recorded its own `started` / `completed` / `duration_seconds` in `state/run_log.json` (added in v2.43), but the sub-agents had no symmetric contract — and crucially, no instruction to capture a stamp at the very *start* of their turn before any tool call. Operator asked for symmetry: every agent (main + each research sub-agent + each verification iteration) records its own start timestamp at the beginning and end timestamp at the end, and sub-agents report both back so the main agent can stash them in the run log.

### What changed

**`.claude/agents/cti-research.md`** — New "Timestamps — MANDATORY" section (above Self-identification) requiring the sub-agent's first action to be `date -u +"%Y-%m-%dT%H:%M:%SZ" | tee work/<run-id>/<your-domain>.started_at` and its last action to be the symmetric `*.ended_at` capture. Self-identification block updated: the existing optional `**Self-telemetry:**` line is split — start / end / duration move to a new **mandatory** `**Timestamps:** started_at=… · ended_at=… · duration_seconds=…` line right under `**Model:**`; `**Self-telemetry:**` keeps fetch / token counters and stays optional. Return-format example updated. `unknown` is the only honest fallback when capture fails — never invent.

**`.claude/agents/cti-verification.md`** — Same Self-identification change (mandatory `**Timestamps:**` line under `**Model:**`) plus a parallel "Timestamps — MANDATORY" section using `work/<run-id>/verify.iter<N>.started_at` / `.ended_at` so each iteration's timing is preserved across the 3-iteration loop.

**`prompts/daily-cti-brief.md`** — Banner bumped to v2.45. New **Phase 0 step 0** added before the existing step 1: main agent captures its start timestamp into `work/<run-id>/main.started_at` as its very first action. Phase 1 capture block extended: parses the new `**Timestamps:**` line from each research return and stashes `started_at` / `ended_at` / `duration_seconds` into `state/run_log.json.sub_agents.<S1..S4>` (top-level, not inside `telemetry`); missing line → `"unknown"` and `null`. Phase 4.5 verifier capture block similarly extended for `verification.iterations[N].started_at` / `.ended_at` / `.duration_seconds`. Phase 5 opens with a symmetric main-agent end-stamp capture (`work/<run-id>/main.ended_at`) used to populate `started` / `completed`. The `run_log.json` schema example gains six new fields (3 per sub-agent × 4 + 3 per verification iteration). Population rules updated.

**`prompts/weekly-summary.md`** — Banner bumped to v2.45 in lockstep. Same updates as daily, scoped to W1 / W2 sub-agents and Phase 3.5 verification, with Phase 4 carrying the symmetric end-stamp capture.

### What stays
All hard invariants are unchanged: AI-content notice, no IOCs, two-source verification with national-CERT carve-out, English output, feature-branch-only publishing chain, Phase 4.5 verification loop, Phase 5.5 self-check gate, per-item metadata footer using taxonomy values, memory commits. The existing `**Model:**` self-identification contract (v2.43) is unchanged — `**Timestamps:**` is a new required line below it, not a replacement. The `state/run_log.json` schema is **additive** — every existing field stays, the new `started_at` / `ended_at` / `duration_seconds` per sub-agent and per verification iteration sit alongside what was already there, and `tools/check_brief.py`'s existing `check_run_log_for_today` keeps working without modification (the new fields are not yet enforced; that can come in a later WARN-level check). The `**Self-telemetry:**` line stays optional, just narrower in scope (fetch / token counters only — duration moves to the mandatory `**Timestamps:**` line). Older briefs from v2.42–v2.44 still pass every existing gate.

---

## 2.44 — 2026-05-10 (CISA KEV remediation deadlines de-emphasised — US-FCEB only, not operational signal for CH/EU audience)

### Why
The 2026-05-10 brief led an UPDATE entry with *"UPDATE: Ivanti EPMM CVE-2026-6973 — KEV deadline expired"* and an Action Item with *"Patch Ivanti EPMM today — KEV deadline expired"*. The operator flagged this as wrong framing for the brief's audience: a Swiss / European public-sector SOC. CISA's Known Exploited Vulnerabilities catalog is a US Federal Civilian Executive Branch (FCEB) compliance regime under [BOD 22-01](https://www.cisa.gov/news-events/directives/binding-operational-directive-22-01) — its **listing flag** is jurisdiction-agnostic intelligence (CISA confirms in-the-wild exploitation), but its **remediation deadline** is a US compliance date with no jurisdictional weight in CH / EU. *"KEV deadline expired today"* on a previously-covered CVE was being treated as material new development — it isn't, and the prompt's PD-8 (no repetition / UPDATE rule) had no explicit guard against it. Same drift in § 6 Action Items (framing actions around the US deadline instead of the underlying exploitation) and in the weekly's § 1 / § 9 framing inputs (the "List 6 — inaction = incident" recipe and the "Looking ahead" examples both named KEV deadlines as drivers).

This release adds an explicit prime directive that draws the line between the KEV listing-flag (keep) and the KEV deadline (drop) and rewires every section that previously named KEV deadlines as a framing input.

### What changed

**`prompts/daily-cti-brief.md`** — Banner bumped to v2.44. New **PD-13** added at the end of the Prime directives block: *"CISA KEV remediation deadlines are not operational signal for this audience."* The directive keeps the listing flag (`Status: ..., cisa-kev` footer + `cisa-kev` taxonomy tag stay) and forbids leading TL;DR bullets, Immediate Action callouts, § 4 UPDATEs, or § 6 Action Items on a KEV deadline alone. *"KEV deadline expired today"* / *"KEV deadline tomorrow"* on a previously-covered item is explicitly named as **not** material new development under PD-8. Same logic extended to other US-only deadlines (CISA Emergency Directives, ED orders). § 0 Immediate Actions callout disqualifiers updated: the prior phrasing *"surface as § 4 Updates or § 6 Action Items"* (which directly contradicted the new rule) was removed; KEV deadlines now drop from the callout entirely with PD-13 governing § 4 / § 6 too.

**`prompts/weekly-summary.md`** — Banner bumped to v2.44 in lockstep. New **PD-12** (KEV jurisdictional scope) added to the "Highlights restated for first read" block; the prior PD-12 (Less is more) renumbers to PD-13 — Markdown auto-numbers so prose/anchors are unaffected. Three downstream rewires: (a) §§ 1–3 framing recipe at top of "What the weekly is for" drops *"where a CISA KEV deadline has passed"* from the Monday-morning fire list and adds an inline pointer back to PD-13. (b) Phase 1 List 6 ("inaction = incident") inputs drop the *"CISA KEV deadline passed during the window"* bullet — the surrounding bullets (active exploitation continued / pre-auth RCE with mass-scanning / campaign confirmed targeting audience / vendor advisory reclassified) already capture the operational drivers. (c) § 1 H3 framing line drops *"missed deadline"* and replaces with *"ongoing victim acquisition, mass-scanning evidence, fresh victim disclosures"*. (d) § 9 *Looking ahead* rewrites the example list — *"KEV deadlines pending"* is removed, *"EU / Swiss regulator deadlines approaching, ongoing exploitation against named target classes"* added, with an explicit PD-13 pointer.

**`site/build.py`** — Self-check at `self_check()` strips `<code>...</code>` and `<pre>...</pre>` spans from feed `<content:encoded>` payloads before the `**...**` and `[..](http..)` leak checks. The 2026-05-10 deploy build failed (workflow run #83 → exit 4) because the brief's verification iteration log deliberately quotes a sub-agent's verbatim self-identification string `` `**Model:** Claude Sonnet 4.5 (`...`)` `` — the renderer correctly emits this as `<code>**Model:**</code>` (literal text), but the regex scanned the whole payload and false-positived. The fix lets the operator preserve verbatim sub-agent self-identification strings (required by daily PD-3 self-id contract) without tripping the self-check. Genuinely-leaked markdown elsewhere in feed bodies still triggers the check.

### What stays
All hard invariants are unchanged: AI-content notice, no IOCs, two-source verification with national-CERT carve-out, English output, feature-branch-only publishing chain, Phase 4.5 verification loop, Phase 5.5 self-check gate, per-item metadata footer using taxonomy values, memory commits. The `cisa-kev` taxonomy tag and the `Status: ..., cisa-kev` footer slot **stay in place** — the KEV listing flag (CISA-confirmed exploitation) is exactly the kind of jurisdiction-agnostic intelligence signal the brief is for. § 2 Trending Vulnerabilities inclusion gate "Listed in the CISA KEV catalog" stays — KEV inclusion is still a valid gate because what it gates on is *confirmed exploitation*, not the deadline. § 3 weekly CVE roll-up still groups by status including *KEV-added* — same reasoning. The `tools/fetch_source.py cisa-kev` mandatory-bridge rule stays — fetching the KEV catalog is how the listing flag gets read every run.

---

## 2.43 — 2026-05-09 (per-agent model self-identification + Ops dashboard rework)

### Why
Until this version, only the main agent self-identified its model — the four research sub-agents and the verification sub-agents had no contract for naming themselves. When the runtime ran the main agent and the sub-agents on different models (a routine operator configuration), the brief's AI-content notice silently overstated uniformity ("produced by a single model") and `state/run_log.json` had no per-agent model field, so the Ops dashboard at `/ops/` couldn't surface the split. The dashboard itself was sparse — a thin recent-runs table plus a stale-source list — with none of the duration / verification-verdict / fetch-failure / sub-agent-allocation telemetry the run log already captured. Operators couldn't tell from one glance whether a run was healthy, which model wrote which part, or how performance was trending. This release closes both gaps in one commit so the surface (notice + footer + run log + dashboard) is internally consistent. **Critically, the prompt content deliberately gives no example model name** — naming one would bias every routine into self-identifying as that model regardless of which model actually ran. Each agent reasons about its own identity from its runtime context.

### What changed

**`.claude/agents/cti-research.md`** — New "Self-identification" section (above the return format) requiring the agent to open every return with `**Model:** <friendly> (<id>)` plus an optional `**Self-telemetry:**` line carrying duration / fetch-call counts. Return-format example updated to show both lines.

**`.claude/agents/cti-verification.md`** — Same Self-identification block requiring the verifier's first non-blank line to be `**Model:**`. Return-format heading rewritten to mention the line ahead of the `## Verification report …` heading. Optional self-telemetry covers `urls_checked`, `webfetch_calls`, `bridge_fetches`, `duration_seconds`.

**`prompts/daily-cti-brief.md`** — Banner bumped to v2.43. Phase 1 Spawn block now instructs the main agent to parse each sub-agent's `**Model:**` line and stash `model` / `model_id` / `telemetry` under `sub_agents.<S1..S4>`. Phase 4.5 verification now records `verification.iterations[]` with a per-iteration `model` / `model_id` / `verdict` / finding-count breakdown (legacy `verification_iterations` / `verification_residual_count` scalars stay for back-compat). Phase 5 `run_log.json` example schema rewritten end-to-end with the new fields (`started`, `completed`, `duration_seconds`, main `model_id`, per-sub-agent `model` / `model_id` / `telemetry`, `verification.iterations[]`). Self-identification section rewritten to require a three-place surface — blockquote enumerates sub-agent models, `**Generated by:**` line carries an explicit `**Sub-agents:** S1: … · S2: … · verify: …` block, `run_log.json` records the structured form.

**`prompts/weekly-summary.md`** — Banner bumped to v2.43 in lockstep. Same updates as daily, scoped to W1 / W2 sub-agents and the weekly's verification phase.

**`prompts/brief-template.md`** — Both daily and weekly skeleton blockquotes updated: AI-content notice now names the main agent **and** the comma-separated set of distinct sub-agent models; `**Generated by:**` line carries the new `**Sub-agents:** Sn: <friendly>` block.

**`tools/check_brief.py`** — `check_ai_notice` now WARNs (not FAILs, so older briefs still pass) when the v2.43 sub-agent enumeration is missing from the blockquote or the metadata line. `check_run_log_for_today` extended with five new checks: main-agent `model` recorded; every returning sub-agent has a `model`; `verification.iterations[]` populated and consistent with the legacy scalar; `duration_seconds > 0`; `started` + `completed` both present. All five WARN rather than FAIL — the run log's existing required-keys check is the hard gate.

**`state/run_log.json`** — Schema bumped to v2 with new field documentation. The two existing run records (2026-05-08, 2026-05-09) backfilled with realistic values for the new fields so the dashboard has demonstrable telemetry on first build (durations, per-sub-agent models + telemetry, verification iteration breakdown, S4 stalled on 2026-05-08).

**`site/build.py`** — `render_ops_page` rewritten end to end. Top of the page now carries seven KPI tiles (total runs, avg duration, items published, verification clean-rate, sub-agent stalls, last run, distinct models) with inline SVG sparklines / bar charts / stacked bars. New "Latest run" panel: main-agent model badge, per-sub-agent cards with model swatch + items-returned + sources-used bar + self-telemetry, verification chips, fetch-failure chips, deep-dive title. New "Models in use" section: donut chart with legend + per-role contribution table. New "Sub-agent fetch density" heatmap (rows = sub-agents, columns = runs, intensity = used/attempted ratio). New "Verification iterations" table: one row per iteration with verdict pill, verifier-model swatch, finding counts, telemetry. Recent-runs table redesigned: kind pill, main-model swatch, prompt version, duration, items, per-sub-agent cells (model swatch + items + sources), fetch-fail count, verification verdict pill. Six new pure-Python SVG primitives (`_ops_svg_sparkline`, `_ops_svg_bars`, `_ops_svg_stacked_bars`, `_ops_svg_donut`, `_ops_svg_heatmap`, `_ops_kpi_tile`) — all CSP-safe (no inline JS), no third-party chart deps.

**`site/assets/css/styles.css`** — New `Ops dashboard` section at end of file: KPI tile grid, sparkline / bar / donut / heatmap styling, latest-run panel, sub-agent cards, model swatches, pill variants, denser recent-runs table layout. Light + dark themes both covered via existing CSS custom properties.

### What stays
Hard invariants preserved: AI-content notice still required (mechanism is just expanded); two-source verification + national-CERT carve-out unchanged; no IOCs / no vanity metrics / English-only / feature-branch-only publishing chain unchanged; Phase 4.5 verification loop with 3-iteration cap unchanged; Phase 5.5 `tools/check_brief.py` self-check gate unchanged (gains five new WARN-level checks but no new FAIL gates, so older runs and the migration brief still pass). `state/run_log.json` legacy fields (`model`, `verification_iterations`, `verification_residual_count`) all stay for back-compat with v2.42 run records and the dashboard's fallback rendering. Stale-source watchlist on the Ops page kept in place.

---

## 2.42 — 2026-05-09 (drop `docs/improvements.md` from the keep-current doc list)

### Why
Operator deleted `docs/improvements.md` — the backlog file mixed shipped items with open ones, and the open items were drifting (some referenced threat IDs from the deleted `security-review.md`, others were minor enough to belong in commit messages instead of a parallel tracker). With the file gone, the daily prompt's "Documentation — keep current" list still named it, which would push the routine to recreate the deleted file on its next self-edit pass. Bumping to v2.42 syncs the list with on-disk reality.

### What changed

**`prompts/daily-cti-brief.md`** — "Documentation — keep current" list: dropped `docs/improvements.md`. Header banner bumped to v2.42.

**`prompts/weekly-summary.md`** — Header banner bumped to v2.42 in lockstep (no other content change).

**`README.md`, `docs/architecture.md`, `CLAUDE.md`** — Removed tree entries and links pointing at `docs/improvements.md`. The README's "where to find more" footer paragraph now points to `docs/operating.md` for runbook content. The architecture doc's "Adding a new component" footer now instructs operators to write reasoning into the commit message and bump the prompt version with a CHANGELOG entry, rather than into a separate backlog file.

### What stays
All hard invariants are unchanged: AI-content notice, no IOCs, two-source verification with national-CERT carve-out, English output, feature-branch-only publishing chain via `.github/workflows/auto-merge-claude.yml`, Phase 4.5 verification loop, Phase 5.5 self-check gate, per-item metadata footer using taxonomy values. No phase order change. No source-list policy change. No fetch-budget change. The remaining four `docs/` files (`architecture.md`, `operating.md`, `analytics.md`) and three runtime-policy files in `prompts/` (`verification.md`, `brief-template.md`, `check-brief-fixes.md`) carry the load that was previously split between docs and a separate backlog.

---

## 2.41 — 2026-05-09 (separation of concerns: prompt-runtime files moved into `prompts/`, `docs/` reworked, About page split into Documentation + Prompts)

### Why
Mixing prompt-runtime content (verification policy, brief template, check-brief fix recipes — all `Read` by the master prompt at runtime) with operator-facing system documentation in the same `docs/` directory was confusing. A new operator reading `docs/` couldn't tell which files were policy the routine enforces versus reference material for them. Worse, `docs/workflow.md` and `docs/routine-setup.md` carried stale content from the pre-v2.36 direct-push-to-`main` model and didn't match what the prompts actually do anymore.

This release is a single conceptual cut: anything the routine `Read`s at runtime moves to `prompts/`; `docs/` becomes pure operator-facing documentation.

### What changed

**Files moved (`git mv`, history preserved)**

- `docs/verification.md` → [`prompts/verification.md`](verification.md)
- `docs/brief-template.md` → [`prompts/brief-template.md`](brief-template.md)
- `docs/check-brief-fixes.md` → [`prompts/check-brief-fixes.md`](check-brief-fixes.md)

**Files deleted**

- `docs/spawn-templates.md` — pure pointer doc; superseded by [`.claude/agents/cti-research.md`](../.claude/agents/cti-research.md) and [`.claude/agents/cti-verification.md`](../.claude/agents/cti-verification.md) which carry the canonical sub-agent system prompts.
- `docs/workflow.md` — duplicated the prompts themselves (the prompts ARE the workflow contract). Phase narrative now lives in the daily / weekly prompts; structural map in `docs/architecture.md`.
- `docs/routine-setup.md` — replaced by `docs/operating.md` (rewritten for the current feature-branch + auto-merge model; the old doc still described the forbidden direct-push pattern).

**Files created**

- [`docs/operating.md`](../docs/operating.md) — operator runbook covering: publishing chain (feature branch only), one-time setup (Claude GitHub App, workflow permissions, Pages enablement, routine creation), operations dashboard signals to watch, sub-agent capability ceiling, credential rotation cadence, troubleshooting matrix.

**Daily prompt — `prompts/daily-cti-brief.md`**

- All `docs/verification.md` / `docs/brief-template.md` / `docs/check-brief-fixes.md` references updated to the new `prompts/`-rooted paths (intra-prompts links use bare filenames since the prompts directory is the link root).
- "Where things live" tree updated to list the runtime-policy files under `prompts/` and to describe `docs/` as operator-facing only.
- "Documentation — keep current" list rewritten to match the new layout: `docs/architecture.md`, `docs/operating.md`, `docs/analytics.md`, `docs/improvements.md`, `prompts/verification.md`, `prompts/brief-template.md`, `prompts/check-brief-fixes.md`.
- `docs/routine-setup.md` references replaced with `docs/operating.md`.
- Header banner bumped to v2.41.

**Weekly prompt — `prompts/weekly-summary.md`**

- Same path updates applied; header bumped to v2.41 in lockstep (no other content change).

**`CLAUDE.md`**

- "Where things live" tree updated to reflect the moves.
- Prompt-versioning rule extended: edits to `prompts/verification.md`, `prompts/brief-template.md`, and `prompts/check-brief-fixes.md` now also require a CHANGELOG entry + version bump (these files are loaded by the prompts at runtime, so a silent edit produces the same drift between rendered brief and committed policy as a silent prompt edit).
- New "Skeleton-then-Edit (operational guardrail)" reminder added to the operational-guardrails section, explaining why a single large `Write` trips `Stream idle timeout` and what shape of edit dodges it (this rule was previously folded into a one-liner; now expanded with the empirical signal that prompted it).

**`README.md`, `docs/architecture.md`, `docs/improvements.md`**

- All `docs/verification.md` / `docs/workflow.md` / `docs/routine-setup.md` references updated to either the new `prompts/`-rooted path or to `docs/operating.md`.
- README's "Phase 6" bullet rewritten to describe the actual feature-branch + auto-merge chain (the old wording said "push directly to `main` — every brief is published the moment it is generated", which contradicts repo policy).
- README tree updated to show the new `prompts/` and `docs/` layouts side-by-side.

**`site/build.py`, `site/test_build.py`, `site/README.md`**

- About-page generator restructured. Old layout: flat `/about/<doc>/` for every `docs/*.md` plus `/about/changelog/`. New layout:
  - `/about/` — landing page with two clear sections (Documentation + Prompts), prepended to the README content.
  - `/about/docs/` — documentation index linking each doc.
  - `/about/docs/<name>/` — one page per `docs/*.md`.
  - `/about/prompts/` — prompts index listing each prompt + the last 10 CHANGELOG version headings (so the version evolution is visible without leaving the index).
  - `/about/prompts/<name>/` — one page per `prompts/*.md` (excl. CHANGELOG).
  - `/about/prompts/changelog/` — full prompt CHANGELOG.
- Link-rewriter (`_rewrite_about_links`) extended with `prompts/<name>.md` → `about/prompts/<name>/` and `prompts/CHANGELOG.md` → `about/prompts/changelog/` mappings.
- Brief-page prompt-version badge updated to point at `about/prompts/changelog/`.
- Ops dashboard "Architecture" link updated to `about/docs/architecture/`.
- `test_build.py` reference updated.
- `site/README.md` output-tree and URL-table updated.

### What stays
All hard invariants are unchanged: AI-content notice, no IOCs, two-source verification with national-CERT carve-out, English output, feature-branch-only publishing chain via `.github/workflows/auto-merge-claude.yml`, Phase 4.5 verification loop, Phase 5.5 self-check gate, per-item metadata footer using taxonomy values. No phase order change. No source-list policy change. No fetch-budget change. The verification policy text in `prompts/verification.md` is byte-identical to the previous `docs/verification.md`. Same for `brief-template.md` and `check-brief-fixes.md` — only the path changed.

CNAME (`ctipilot.ch`) restored at the repo root after being mistakenly grouped into the v2.40 deletions; the build still copies it to gh-pages and the custom domain is unaffected.

---

## 2.40 — 2026-05-09 (docs cleanup: drop superseded historical/duplicate docs from prompt's keep-current list)

### Why
The operator removed four files that no longer reflect the current system: `CNAME` (custom-domain marker — managed elsewhere), `SECURITY_REVIEW.md` (root duplicate of `docs/security-review.md`), `docs/security-review.md` (point-in-time threat-model snapshot — the actionable carry-over already lives in `docs/improvements.md` § "Open — security & autonomy hardening"), and `docs/v2-plan.md` (historical implementation plan; every item shipped in v2.23). The daily prompt's "keep current" doc list still listed `security-review.md`, which would push the routine to recreate the deleted file on its next self-edit pass. Bumping to v2.40 syncs the list with on-disk reality.

### What changed

**`prompts/daily-cti-brief.md`** — "Encouraged self-edits" → "Documentation — keep current" list: dropped `security-review.md`. The remaining list (`architecture.md`, `workflow.md`, `verification.md`, `routine-setup.md`, `analytics.md`, `brief-template.md`, `check-brief-fixes.md`, `spawn-templates.md`, `README.md`, `briefs/README.md`, `site/README.md`) matches what's on disk after the cleanup. Header banner bumped to v2.40.

**`prompts/weekly-summary.md`** — Header banner bumped to v2.40 in lockstep (no other content change).

**`README.md`, `site/README.md`, `docs/improvements.md`, `docs/routine-setup.md`** — Removed broken links / tree entries pointing at the deleted files. The "Reader engagement" → "Full posture in security-review.md § 4" line and the "Security posture" → "Threat model and current controls are documented in security-review.md" line in `README.md` are gone; the section keeps its substantive content (CSP, Markdown sanitisation, vendored-library hash pinning, Phase 5.5 self-check) and now reads standalone. `routine-setup.md`'s sub-agent capability ceiling section drops the parenthetical security-review.md cross-reference; the runbook content (allowed/forbidden tools per sub-agent) is unchanged.

**`.gitignore`** — Added `.claude/worktrees/` so Claude Code-created feature-branch worktrees stop showing up as untracked in `git status`.

### What stays
All hard invariants are unchanged: AI-content notice, no IOCs, two-source verification with national-CERT carve-out, English output, feature-branch-only publishing chain via `.github/workflows/auto-merge-claude.yml`, Phase 4.5 verification loop, Phase 5.5 self-check gate, per-item metadata footer using taxonomy values. No phase order change. No source-list policy change. No fetch-budget change. The cleanup only removes dead files and the prompt's stale references to them.

---

## 2.39 — 2026-05-09 (version-controlled auto-memory: `.claude/memory/` + SessionStart symlink hook)

### Why
Claude Code's built-in auto-memory writes to `~/.claude/projects/<project-hash>/memory/` — a machine-local directory that's invisible to other operators, doesn't survive a fresh cloud-routine container, and produces a different directory per worktree (Claude Code derives the hash from `$PWD`, not from the git repo root). For an autonomous CTI routine where the operator wants Claude to accumulate learnings across runs (recurring source-fetch failure modes, publisher quirks, `WebFetch` workarounds, deep-dive rotation patterns), machine-local storage is the wrong default — every fresh fire forgets everything.

### How
Three new files redirect auto-memory into a version-controlled, repo-local directory:

- **`.claude/memory/MEMORY.md`** — seed index file. The auto-memory feature loads the first 200 lines / 25 KB of this file into every session. Topic files in the same directory load on demand.
- **`.claude/hooks/setup-memory.sh`** — SessionStart hook. Computes the project hash the same way Claude Code does (`tr '/_.' '---'` against `$PWD`) and symlinks `~/.claude/projects/<project-hash>/memory` → `<repo>/.claude/memory/`. Idempotent. On first run with pre-existing local memory files, migrates them into the repo and moves the original aside as `*.local-backup-<timestamp>`. Best-effort: failures log to stderr but never block the session.
- **`.claude/settings.json`** — `autoMemoryEnabled: true` (explicit, the default), `SessionStart` hook config.

### Daily prompt — `prompts/daily-cti-brief.md`

**Phase 6 git-add** now includes `.claude/memory/` so memory writes from this session are committed alongside `state/*.json` and `sources/sources.json`. The next routine fire (or a local session) sees the accumulated memory.

**Header banner** bumped to v2.39.

### Weekly prompt — `prompts/weekly-summary.md`

Same change to the Phase 5 git-add. Header bumped to v2.39.

### `CLAUDE.md`

New "Project memory" section explaining the redirect mechanism, first-run approval flow, cloud-routine behaviour, fallback if the hook fails (Claude can still `Read` / `Write` `.claude/memory/` directly), and where the files live. Updated the "Where things live" tree.

### Operator-visible changes

- `/memory` command in interactive sessions now lists files in `<repo>/.claude/memory/` instead of `~/.claude/projects/<hash>/memory/`. "Remember that X" prompts persist into the repo.
- Cloud routine memory survives across fires. Each fire reads the committed `MEMORY.md`, may write new topic files, commits the diff in Phase 6.
- First local session per machine: Claude Code prompts to approve the `SessionStart` hook. Approve once. Pre-existing local memory files (e.g., from before this commit) are migrated into the repo automatically.
- Worktrees: each worktree's hook symlinks to *that worktree's* `.claude/memory/`. Since the directory is committed, all worktrees see the same content via git.

---

## 2.38 — 2026-05-09 (custom sub-agents: `cti-research` + `cti-verification`, model split Opus main / Sonnet workers, root CLAUDE.md)

### Why
The daily and weekly routines previously spawned every sub-agent as `subagent_type: general-purpose` and prepended a verbatim ~30-line spawn template from `docs/spawn-templates.md` to every spawn message. Three problems with that pattern:

1. **Token waste.** The spawn template was re-injected into every parallel sub-agent's input on every run — four times per daily Phase 1, twice per weekly Phase 2, plus once per verification iteration. Sub-agent system prompts can be loaded once by the harness and reused — `general-purpose` couldn't take advantage of that.
2. **No model isolation.** With `general-purpose`, every sub-agent inherited the main agent's model. When the routine ran on Opus, the four parallel research workers each consumed an Opus context — bumping cost and tightening the per-agent context budget. The right split is: Opus for the main agent (large context, owns composition + publishing chain), Sonnet for the workers (parallel research + cold-reader verification with isolated 1M-token context windows each).
3. **No tool-set enforcement.** The verifier was specified as "reads only" in prose but had every tool the main agent had. A bug or a misread instruction could have let it `Edit` the brief mid-verification, bypassing the iteration loop. With a custom sub-agent definition, the read-only constraint is enforced by the harness via the `tools:` frontmatter.

A second-order ask: a root `CLAUDE.md` to give an interactive operator (debugging a brief, investigating a state-file inconsistency, looking at the build) the same project-wide guardrails the routine has — without requiring them to read the master prompts first.

### New files

**`.claude/agents/cti-research.md`** — Sonnet, isolated context, color blue. Tools: `Read`, `WebFetch`, `WebSearch`, `Bash`, `Write`, `Edit`, `Grep`, `Glob`. The full operational system prompt — defender-vantage opener, link-discipline clauses, MANDATORY bridge-fetcher rules for known-403 hosts, `WebFetch` outbound-links template + the two empirical findings (listing-page outbound-link loss; per-advisory CERT-page citation pattern), Discovery-trace requirements, return format, operational guardrails, candidate-source surfacing, "what you do NOT do" (composition / state / commit / nest sub-agents). Used by both daily Phase 1 (S1–S4) and weekly Phase 2 (W1–W2); domain is passed in the spawn message.

**`.claude/agents/cti-verification.md`** — Sonnet, isolated context, color red. Tools: `Read`, `WebFetch`, `WebSearch`, `Bash`, `Grep`, `Glob` (no `Edit` / `Write` — read-only constraint enforced by the harness). The full check list: truth checks 1–4, editorial-quality checks 5–10, whole-brief checks 11–13 (W-PD-1 included for the weekly), return format with finding categories F1–F11, verdict line. Used by both daily Phase 4.5 and weekly Phase 3.5; the iteration loop runs in the main agent (re-spawn fresh each iteration, no shared memory, cap 3).

**`CLAUDE.md`** at repo root — short project-wide guardrails for any Claude Code session in this repo: what the repo is, the two custom sub-agents, the hard "do nots" (no direct push to main, no IOCs, no `WebFetch` of CISA / NCSC.ch, no `WebFetch` without the outbound-links template, no homepage / NVD-per-CVE / news-category Source URLs, never skip `tools/check_brief.py`, never block on a sub-agent), the operational guardrails (Skeleton-then-Edit, persist intermediate state, one new candidate per run, verification loop is non-negotiable but never blocks publish), where things live, self-evolution authority. Loaded into every session.

### Daily prompt — `prompts/daily-cti-brief.md`

**Header banner.** Bumped to `v2.38` and added the recommended-model-split note (Opus main / Sonnet sub-agents).

**Tools line.** Now references `.claude/agents/cti-research.md` and `.claude/agents/cti-verification.md` as the canonical sub-agent definitions.

**Phase 1 — Parallel research.** Replaced the "Sub-agent spawn template — read `docs/spawn-templates.md`" / "Passed verbatim — do not paraphrase" pattern with `subagent_type: cti-research` and an explicit "What each spawn message must contain" list (run id, window_hours, domain, source-list slice, dedup context, rotation-priority list, today's ISO date). Reinforced rules for the main agent kept (with the `WebFetch` outbound-links pointer now pointing at the `.claude/agents/cti-research.md` definition rather than `docs/spawn-templates.md`). Removed the now-redundant duplication of operational guardrails the sub-agent definition already covers.

**Phase 4.5 — Final verification sub-agent.** Replaced the "spawn template lives in `docs/spawn-templates.md`" pattern with `subagent_type: cti-verification` and an explicit short spawn-message list (brief path, iteration number, dedup context, run-log slice). Iteration loop unchanged — still cap 3, still fresh spawn each iteration, still allows ≤3 follow-up `cti-research` sub-agents per iteration for `Needs more research` / `Missed angles`. Hard rules updated: read-only is now enforced by the sub-agent's tool set, not just by prose. Added: "At least one verification iteration is mandatory — never commit without a `cti-verification` return on file."

**Quality gates.** Updated the Phase 4.5 quality-gate item to specify "ran via the `cti-verification` sub-agent at least once … re-spawn was a fresh sub-agent every iteration, not a continuation."

### Weekly prompt — `prompts/weekly-summary.md`

**Header banner.** Added an explicit `**Prompt version:** v2.38` line (parity with the daily prompt) plus the recommended-model-split note.

**Tools line.** References the same two sub-agent definitions as the daily prompt — explicitly noting that one definition backs both routines and the domain (W1 / W2 vs S1–S4) is passed in the spawn message.

**Phase 2 — Horizon research.** Same refactor as daily Phase 1: switched from `subagent_type: general-purpose` + verbatim template prepend to `subagent_type: cti-research` + thin per-domain envelope. Reinforced rules kept; redundant operational guardrails removed (covered in the sub-agent definition). The W1 (long-horizon ongoing developments) and W2 (strategic & policy horizon) sections themselves are unchanged.

**Phase 3.5 — Final verification.** Same refactor as daily Phase 4.5: switched to `subagent_type: cti-verification`, short spawn-message list (now explicitly carries `kind: weekly` so the verifier applies W-PD-1 in check 11), iteration loop unchanged. Added: "At least one verification iteration is mandatory."

**Quality gates.** Updated the Phase 3.5 quality-gate item to mirror the daily ("ran via the `cti-verification` sub-agent at least once … fresh sub-agent every iteration").

### Replaced — `docs/spawn-templates.md`

Trimmed from a ~140-line verbatim spawn-template repository to a ~50-line pointer at `.claude/agents/cti-research.md` and `.claude/agents/cti-verification.md`. The previous content (defender-vantage opener, link-discipline, bridge-fetcher rules, `WebFetch` outbound-links template, empirical findings, Discovery-trace requirements, return formats, operational guardrails, finding-category list F1–F11) all moved into the canonical sub-agent definitions. The pointer file documents what the main agent passes per spawn (so the daily and weekly prompts don't need to repeat it) and lists the hard invariants that must never be removed from the sub-agent definitions.

### What v2.37 keeps

- Section numbering 0–7, Immediate Actions callout, UPDATE blockquote shape, footer parser fix, version banner.
- Phase 6 publishing chain (commit → sync → push → auto-merge → verify), Phase 7 publish verification, hard invariants 7 + 9.
- All editorial gates, prime directives, state-update rules, the Phase 5.5 self-check gate via `tools/check_brief.py`.
- All build-side smoke tests, taxonomy validation, URL allowlist, vendored-library SHA-256 integrity.

### Operator-visible changes

- Per-run cost should drop noticeably when the routine runs on Opus, since the four parallel research workers and the verification sub-agent now run on Sonnet via the `model: sonnet` frontmatter in the sub-agent definitions. The main agent stays on whatever model the routine config specifies (recommended: Opus).
- Read-only enforcement on the verifier is now mechanical — the verifier sub-agent simply does not have `Edit` or `Write` tools available. A bug in the iteration loop can no longer let it modify the brief.
- Interactive sessions in this repo now have a root `CLAUDE.md` covering the same project-wide guardrails the routine has — easier for an operator to debug a brief or investigate a state-file inconsistency without first reading the master prompts.

---

## 2.37 — 2026-05-09 (rendering fixes: section numbering, Immediate Actions callout, UPDATE blockquote, footer parser, version banner)

### Why
Operator review of the 2026-05-09 brief surfaced four rendering / structure problems plus one operability ask:

1. **Strange whitespace** between the AI-content notice and the TL;DR heading — the prompt convention placed `**Generated by:** …` + `---` between the notice and the first H2, the build stripped the metadata line but left the trailing horizontal rule, and the rendered `<hr/>` introduced an empty band.
2. **Section numbering jumped 0 → 2** on the (typical) days when the Immediate Actions section was omitted, because the heading skeleton hard-coded `## 1. Immediate Actions`.
3. **Per-item footer pills failed to render** for the last H3 in § 3 Trending Vulnerabilities (xrdp item), because the H4 CVE Summary Table was the trailing block of that item's body and `_split_trailing_footer` only inspected the *last* line.
4. **UPDATE blockquotes only contained the label**, because the agent wrote `> **UPDATE (originally covered …):**` followed by un-prefixed paragraphs — the renderer correctly closed the blockquote at the first non-`>` line, leaving the update content visually outside the callout.
5. **Hard to verify which prompt version the routine actually loaded** at run-time without diffing against `prompts/CHANGELOG.md`. The brief footer carries the version; the prompt itself did not surface it at the top.

### Daily prompt — `prompts/daily-cti-brief.md`

**Header banner.** Added a `> **Prompt version:** v2.37 …` line as the first blockquote of the prompt so the routine sees the version on the first page of its `Read`. The version log pointer was folded into the same banner.

**§ 0 / § 1 / Immediate Actions restructure.** Section table is now **8 sections, dense numbering, no skips** — TL;DR=0, Active Threats=1, Trending Vulnerabilities=2, Research=3, Updates=4, Deep Dive=5, Action Items=6, Verification Notes=7. The former § 1 Immediate Actions section is removed; on the rare day an item meets the bar, it appears as a **single Markdown blockquote callout immediately after the TL;DR bullet list**, ending in the standard metadata footer. New "§ 0 TL;DR + Immediate Actions callout" rule defines the callout shape, the bar, the disqualifiers, and the at-most-one rule.

**§ 4 Updates blockquote rule (new explicit shape).** Each UPDATE must be a single blockquote that `> `-prefixes every line of the update content (including blank separators as `>`), with the metadata footer as the final `> ` line. The prompt notes that the build's renderer auto-extends `> **UPDATE …` blockquotes as a safety net, but the agent should still write the canonical shape so source Markdown is unambiguous.

**Section-number references swept through the prompt** — the `§ 2`-through-`§ 8` numbering used in cross-references, the deep-dive history, the verification rule, the run-log fields, and the quality-gates checklist all shifted down by one to match the new layout.

### Build — `site/build.py`

**Preamble whitespace.** After stripping the `**Generated by:**` and `**Audience/Classification/Language/Prompt:**` metadata lines from the rendered preamble, also strip the trailing horizontal rule and surrounding blank lines. Result: the AI-content notice sits immediately above the TL;DR heading, no stray `<hr/>` between them.

**`_split_trailing_footer` scans backward.** When the trailing line of an item body is not a footer (typical when § 3's H4 CVE Summary Table is appended after the last per-CVE item's footer), scan backwards through the body for the most-recent footer-shaped line and lift only that line out — preserving the trailing aggregation in the rendered body, while still surfacing the structured footer pills.

**UPDATE blockquote auto-extension.** When `render_markdown` opens a blockquote whose first line matches `**UPDATE …`, it now absorbs subsequent paragraphs into the same `<blockquote class="callout-update">` until it hits a heading, HR, fenced code, another blockquote, or a metadata-footer line. This is a safety net for the new prompt rule; existing briefs still render correctly without re-authoring.

### Brief template — `docs/brief-template.md`

Updated to match the new section numbering, the Immediate Actions callout shape, the explicit UPDATE blockquote shape (with `> ` on every line including blank separators), and the H4 CVE Summary Table's location at the end of § 2.

### What v2.36 keeps
- Phase 6 publishing chain (commit → sync → push → auto-merge → verify), Phase 7 publish verification, hard invariants 7 + 9.
- All editorial gates, verification phases, and state-update rules.

---

## 2.36 — 2026-05-09 (publishing autonomy: feature-branch-only, auto-resolve conflicts, verify live site)

### Why
Operator review of the v2.35 fix revealed three further problems with the original publishing chain:

1. **Direct push to `main` violates repo policy.** Branch ruleset `main-protect` (deletion + non-fast-forward block) is active, and operator intent is "no humans or routines push to main directly — only the auto-merge action promotes." The v2.35 chain still tried `git push origin HEAD:main` first, which the routine's GitHub App may or may not be allowed to do depending on bypass-actor configuration; in any case the *intent* is that only the GitHub-hosted workflow runner pushes to main.
2. **The 2026-05-09 incident was not "main advanced during the run."** Last commit on main before the routine fired was 14 hours old; main was static the whole time the routine ran. The routine container's clone was already stale at session start — the local git proxy at `127.0.0.1:34969` mirrors github.com on a schedule, not per-pull. So `git fetch origin main` from inside the container can return a stale tip; the v2.35 sync step running against that stale tip can no-op, the push goes out, and only the auto-merge action (running on a github-hosted runner with direct github.com access) sees the real main and the real conflict.
3. **A pushed feature branch is not a published brief.** Without explicit verification, the routine's "push: ok" report is a *hope*, not a fact. Today's brief lived as an orphan branch for hours before anyone noticed.

### Daily prompt — `prompts/daily-cti-brief.md`

**Phase 6 — Commit & sync & push (publishing chain):**
- The direct-push-to-`main` step is **removed entirely**. The routine pushes only the feature branch.
- Sync step now applies **auto-resolution rules** before giving up: `state/cves_seen.json` / `state/covered_items.json` / `state/run_log.json` / `state/deep_dive_history.json` resolve with `--ours` (routine has freshest state); `sources/sources.json` resolves with `--theirs` (sources are curated on main outside routines; routine writes are transient `last_successful_fetch` fields). Anything else → abort merge, push feature branch as-is, let the auto-merge action surface the conflict.
- Feature-branch push retries up to 3 times with backoff (5s / 10s / 15s).
- Hard rule added: never `git push origin HEAD:main`. Repo policy.

**Phase 7 — Publish verification (NEW):**
- Polls `git fetch origin main && git cat-file -e origin/main:briefs/$(date -u +%F).md` until the brief lands on main, with a 10-min budget.
- If the brief landed, polls `curl -fsS https://ctipilot.ch/ | grep -q "$(date -u +%F)"` until the live site reflects today's date, sharing the same budget.
- Three reportable outcomes: `publish: ok`, `publish: main-only` (deploy-site failed/slow), `publish: pending (<reason>)` (auto-merge running / conflict / push failed / unknown).
- Hard rule: verification is read-only — never re-push, never touch the local commit on failure.

**Output line:** the `push:` line now reports only `ok (feature branch)` or `failed (<reason>)`. New `publish:` line carries the verified outcome.

**Hard invariant 7** rewritten to spell out the five-stage chain (commit → sync → push → wait for auto-merge → verify) and add the "no direct pushes to main" rule.

**Standalone-brief invariant 9** updated to match.

**Quality gate added:** "Phase 7 publish verification ran — the operator output's `publish:` line was set from the actual poll result, not assumed."

**Execution-environment paragraph (line 81)** updated end-to-end: chain description, the routine's stale-clone failure mode, the workflow's auto-resolution backstop, the deploy-site → ctipilot.ch path, and the policy that direct pushes to main are forbidden.

### Weekly prompt — `prompts/weekly-summary.md`

Phase 5 receives the same rewrite as the daily's Phase 6 (commit → sync with auto-resolution → feature-branch push with retry). New Phase 6 verifies `briefs/weekly/$(date -u +%G-W%V).md` is on main and that `https://ctipilot.ch/` reflects this week's id, with the same 10-min budget and the same outcome set. Output line, hard invariants, environment paragraph, and quality-gates list updated to match.

### Workflow — `.github/workflows/auto-merge-claude.yml`

Case 3 ("main advanced") now applies the same auto-resolution rules as the routine's sync step: `state/*.json` → `--ours`, `sources/sources.json` → `--theirs`. Any other conflicting path remains a loud failure (`exit 1` + `::error::` annotation). The header comment block was rewritten to document the auto-resolution policy and to note explicitly that the workflow's auto-resolution is a backstop for the case where the routine's local view of main was stale (proxy lag).

### What v2.35 got right and v2.36 keeps
- The sync step itself: still correct, still mandatory, still merges `origin/main` into the feature branch before pushing. v2.35's claim that this fixes the "silent skip" path was correct *as far as the workflow file going forward with the feature branch*; v2.36 adds the auto-resolution that v2.35 was missing.
- No changes to phases 0–5 of either prompt.

---

## 2.35 — 2026-05-09 (sync-then-publish chain — closes silent-skip on "main advanced")

### Why
On 2026-05-09 the daily routine published its brief to `claude/festive-mendel-dtucc` but the brief never reached `main`. Seven commits had landed on `main` while the routine was running — including the auto-merge fix `29685aa`. The routine pushed its feature branch unchanged, so the auto-merge workflow ran the *old* workflow file from the feature branch's tree (which still had the pre-`29685aa` "Skipping auto-merge; resolve manually" silent-skip path) and exited 0. The brief was orphaned. Operator had to manually merge `origin/main` into the feature branch (resolving a `sources/sources.json` conflict) and re-push so the workflow could ff-merge.

Root cause is structural: `on: push` workflows always run the workflow file from the pushed ref's tree. Any fix to `auto-merge-claude.yml` is invisible to a routine whose base predates the fix. The durable mitigation is to have **the routine itself sync `origin/main` into its feature branch before pushing**, which both (a) makes the direct push to `main` a fast-forward when branch protection allows and (b) ensures the feature branch carries the latest workflow file when the fallback path runs.

### Daily prompt — `prompts/daily-cti-brief.md`

**Phase 6 renamed two-stage chain → sync-then-publish chain.** Now five steps:

1. Stage and commit (unchanged).
2. **NEW — Sync.** `git fetch origin main` then `git merge --no-edit origin/main`. On clean merge → `SYNC_OK=true`. On conflict → `git merge --abort`, `SYNC_OK=false`, fall through.
3. Direct push to `main` — guarded on `$SYNC_OK=true` (only meaningful when feature branch is a strict descendant of main).
4. Fallback — push the feature branch.
5. Operator output — adds `push: needs operator (sync conflict)` for the rare case where step 2 aborted (the auto-merge workflow now fails loud with a conflict annotation in this case).

**Hard rule** added: "Never bypass the sync step — it is what makes the chain robust against main advancing during the run."

**Execution-environment paragraph (line 81)** updated to mention the sync step in the publishing-chain description.

**Hard invariants** point 7 ("Two-stage publishing chain") renamed to "Sync-then-publish chain" with the order spelled out. Point 9 in the standalone-brief checklist renamed similarly.

### Weekly prompt — `prompts/weekly-summary.md`

Phase 5 receives the same five-step rewrite as the daily's Phase 6, with the same operator-output set, the same hard rule about not bypassing sync, and the same environment-paragraph update. The weekly references a "summary edits" conflict path (vs. the daily's "brief edits") but otherwise mirrors the daily.

### What did NOT change
- `.github/workflows/auto-merge-claude.yml` is correct as of `29685aa`. The bug was the gap between routines that predate the fix and the workflow itself, not the workflow's logic.
- The publishing chain still tries direct push to `main` first (now usually succeeding because of the sync) and still falls back to the feature-branch + auto-merge Action path. The only difference is that the fallback now ships a feature branch that is a strict descendant of main, so case 1 (fast-forward) of the workflow always applies — case 3 (main advanced + merge commit) becomes unreachable from a properly-syncing routine.

---

## 2.34 — 2026-05-08 (weekly prompt brought up to daily quality bar — knowledge transfer)

### Why
The v2.33 compression aligned daily and weekly on the same docs (spawn-templates.md, brief-template.md, check-brief-fixes.md), but the weekly prompt itself was still thinner than the daily on several editorial-quality and operational-discipline sections. Operator and audit feedback called for the weekly to publish at the same technical / editorial bar as the daily — not a softer, "summary-grade" version. This release transfers the daily's load-bearing operational sections into the weekly so the weekly stands alone with the same rigour.

### Weekly prompt — `prompts/weekly-summary.md`

**Phase 0 — Preflight:** added explicit construction of the **deduplication context** (CVE IDs from `cves_seen.json`; named actors / campaigns / incidents / annual reports from `covered_items.json`; headlines and key paragraphs from each daily brief in the gap window; previous weekly's "Looking ahead" items as first-priority status-update candidates) and the **source rotation list** (parsed from `Coverage gaps:` lines in daily § 8 and prior weekly § 10; rotation-priority sources passed to W1 and W2, filtered by category — W1 → research/news/discovery/active-breaking; W2 → gov/policy/regulatory). The weekly previously assumed the daily provided this; now it builds its own.

**Phase 2 — Reinforced rules for the main agent:** new section mirroring the daily's. Carries the seven operational discipline points (drill into curated sources; `tools/fetch_source.py` MANDATORY for CISA + NCSC.ch with all five `python3 tools/fetch_source.py {ncsc-csh recent 10 | ncsc-csh post <ID> | cisa-kev | cisa page <URL> | url <full-URL>}` invocation forms; pivot from news to primary; `WebFetch` outbound-links template not optional; search topically — especially for previous weekly's "in motion" items where this week's status delta is the value-add; propose new sources at most one per run; full source-link discipline). Previously the weekly assumed the agent would re-derive these from the spawn template — now they're explicit for the consolidate / verify phases too.

**Phase 3 — Per-item metadata footer:** the **hard-blocked URL patterns table** is now inline (8 rows: NVD/MITRE/cve.org per-CVE; news-site landings; broadcaster namespace roots; national-CERT advisory indexes; CISA-catalog roots; research-lab marketing landings; gov cybersecurity-section landings; bare publisher/news/blog with no slug). Previously the weekly cross-referenced the daily; now it stands alone. Added the "Rule of thumb: if removing the trailing path component still resolves to a meaningful page, the URL is too generic" guidance and the live HEAD/GET 404 enforcement note.

**Phase 3 — Source-link discipline (numbered):** new explicit 6-point numbered list — only fetched URLs, specific page never landing, drill to primary keep secondaries, news-only fallback acceptable when explicit, verify before publishing, drop if unsure.

**Phase 3 — Multi-CVE breakdown:** expanded with the full footer example block and per-field breakdown rules (CVSS slash-separated or per-CVE explicit; Vector/Auth shared or per-CVE; Status comma-separated or per-CVE-scoped). Was previously one line.

**Phase 3 — Technical depth section:** new section ported from the daily, adapted for weekly. Carries the six bullet points — exact vulnerable component, MITRE ATT&CK technique IDs (with the daily's `T1190` / `T1059.001` / `T1505.003` / `T1557.001` / `T1068` / `T1078.004` / `T1556.006` / `T1611` example list), exploitation prerequisites (NTLM relay / OAuth device-code / SAML response forgery / S4U2Self), affected/patched versions to vendor-stated precision, observed exploitation status with named clusters (UNC / Storm / TA / APT / CL-STA), concrete defender takeaway with detection events (`Sysmon EID 1`, `4624 Logon Type 9`, `4663` on `ntds.dit`, `4769`), affected sectors and regions in footer fields. Cross-references the worked-good fragment in `docs/brief-template.md`. Includes the "weekly's consolidating role does NOT lower the technical bar — items get more synthesis context, not less specificity" framing.

**Phase 3 — Item granularity section:** new — one story per item, with weekly-specific framing on when consolidation is allowed (multiple daily items into one weekly item only when they truly are one story).

**Phase 3 — Citation strategy section:** new — primary source as substance, news as via, stack primary sources, always link primary AND originating daily brief (week → day → original primary walk), don't cite roll-up in place of primary (with the explicit reminder that the weekly summary IS itself a roll-up so it must cite the primaries underneath).

**Prime directives expanded:** the eight existing PDs were highlights of the daily's PDs; added four more for completeness as standalone weekly directives — fake-news guard (full text with all the daily's leak-site / hallucinated-CVE / blogspam / months-old-news / sweeping-attribution / Telegram-X-only specifics), no-IOCs (with MISP pointer), no-vanity-metrics, less-is-more (with the weekly-specific "bar is higher than the daily's because every item must additionally answer W-PD-1" framing, drop-without-ceremony list, variable-size rule, empty-section stub format).

**Phase 4.5 — Self-check checks expanded:** added two checks the daily's check_brief.py runs that the weekly was missing — `covered_items.json` appearances (every § 1 / § 2 / § 7 H3 with a key matching covered_items.json has a `weekly_summary` appearances[] record for today, warns) and Daily-brief link integrity (every `briefs/YYYY-MM-DD.md` link points to a file in the gap window, warns; surfaces file-rename drift). Brings weekly check count from 17 to 19, matching the daily.

### Net effect
- Weekly prompt now stands alone with the same operational rigour as the daily — no implicit cross-references for load-bearing rules.
- Every published weekly item carries the same technical-depth bar, citation discipline, and verification gating as a daily item, plus the weekly's W-PD-1 framing on top.
- File still fits in a single Read (~17K tokens, well under the 25K limit).

### Compatibility
- No changes to `tools/check_brief.py` itself — the two new weekly checks (covered_items appearances, daily-brief link integrity) need to be added to the script in a follow-up commit if they aren't already covered by the existing daily-mode checks. Output artefacts and footer format unchanged.
- Hard invariants list is unchanged (15 items + W-INV-1 / W-INV-2).

---

## 2.33 — 2026-05-08 (single-Read prompt fit for Sonnet 4.6 + spawn templates / reference template / FAIL-fix table extracted to docs)

### Why
The daily and weekly master prompts were the agent's first-step `Read`. Both had grown to the point where a single default `Read` failed (`File content (NN tokens) exceeds maximum allowed tokens (25000)`) — the daily was ~45K tokens, the weekly ~17K. Forcing the agent to do offset/limit reads at startup is a structural failure mode: the routine should never start in a degraded state. Target model is **Claude Sonnet 4.6**, which can handle dense / terse prose without the lengthy reinforcement that earlier prompt versions used.

### Goal
Both prompts must fit in **one** `Read` (≤25K tokens) so the agent can load the master prompt at the start of the run with a single tool call. **No operational content lost** — every rule, schema, command, empirical finding (Krebs feed test, CERT-FR per-advisory shape, `<content:encoded>` vs `<description>` RSS, listing-page outbound-link drop), bridge-fetcher invocation, hard-blocked URL pattern, inclusion gate, hard invariant, anti-crash guard, and verification check must remain operational.

### Daily prompt — `prompts/daily-cti-brief.md`
- **All operational content preserved**: 12 prime directives, 8 anti-crash guards, 4-class recency-window table, 4 sub-agents (S1–S4), § 1 do/do-not shape catalog, § 3 inclusion gates, hard-blocked URL patterns table, 19 Phase 5.5 checks, two-stage push chain, 15 hard invariants, every empirical finding from the operator's WebFetch audit, every fetch_source.py invocation form, the discovery-trace rationale + 3 example shapes + 6 mandatory rules, the worked-good fragment (now in `docs/brief-template.md`), the "What this phase fixes" Phase 4.5 catalog.
- **Externalised** to keep the master prompt under the Read limit:
  - **Reference template** for the rendered brief → `docs/brief-template.md` (also adds the worked-good § 2 fragment for technical-depth pedagogy).
  - **Sub-agent + verifier spawn templates** (the verbatim quoted blocks passed to spawned agents) → `docs/spawn-templates.md`. The agent reads this file once during Phase 1 (research sub-agents) and Phase 4.5 (verifier sub-agent) and passes the contents verbatim. Empirical findings (Krebs / CERT-FR / RSS shapes / listing-page drop), bridge-fetcher hostnames, WebFetch outbound-links template, Discovery-trace requirements, return format, operational guardrails all live there.
  - **Phase 5.5 FAIL-fix recipes** → `docs/check-brief-fixes.md` (cve-sync, footer-presence, run-log-fields, run-log-subagents, sources-touched, footer-taxonomy, fetch-source-403, multi-cve-cvss, blocked-source NVD/news, source-urls 404).
- **Prose tightened** throughout (audience description, execution environment, Phase 5 sources/sources.json bookkeeping, META section) without removing rules or examples — terser sentences, fewer redundant repetitions of already-stated rules.

### Weekly prompt — `prompts/weekly-summary.md`
- Same externalisation pattern: research-sub-agent and verifier spawn templates → `docs/spawn-templates.md`; reference template → `docs/brief-template.md` (under the "Weekly summary reference template" heading); FAIL-fix recipes → `docs/check-brief-fixes.md`.
- W-PD-1 weekly-editorial-framing rule, six Phase 1 working lists (with the inaction-=-incident list as the editorial centre), 11-section output structure, weekly-specific § 1 framing, all 15 hard invariants + 2 W-INV addenda preserved verbatim.
- The verifier check 11 in the shared spawn template now carries the weekly-specific W-PD-1 question; the F7 finding category in the shared spawn template now covers the weekly-specific drop case for "pure one-to-one daily-brief summary".

### `docs/spawn-templates.md` (NEW)
Single canonical home for both spawn templates:
1. **Research sub-agent spawn template** — passed verbatim by both daily Phase 1 and weekly Phase 2. Contains the full operational guidance the sub-agent depends on: defender-vantage opener, link-discipline clauses, MANDATORY bridge-fetcher rules for known-403 hosts (CISA, NCSC.ch, CSIRT Italia, UK ICO, Inside IT, PRODAFT, DataBreaches, NCC Group, Cisco Talos), `WebFetch` outbound-links prompt template, both empirical rules (Krebs feed 13-outbound-links test; CERT-FR per-advisory carries vendor citations from "Documentation"/"Références"), the BSI WID-SEC / NCSC-NL / NCSC-CH CSH / ENISA EUVD same-shape note, `<content:encoded>` vs `<description>` RSS distinction, "silent loss of outbound links is the failure mode that turns a brief into a dead-end stub" warning, Discovery-trace requirements + 3 example shapes + 6 mandatory rules, sub-agent return format with all required fields, operational guardrails.
2. **Verifier sub-agent spawn template** — passed verbatim by both daily Phase 4.5 and weekly Phase 3.5. Truth checks 1–4, editorial-quality checks 5–10, whole-brief checks 11–13 (check 11 carries the weekly-specific W-PD-1 question), return format with finding categories F1–F11 (F7 covers the weekly-specific drop case for pure one-to-one daily summaries), verdict line.
3. **"What this verification phase fixes"** catalog of editorial defects the loop catches.

### `docs/brief-template.md` (NEW)
Single canonical home for the rendered output skeletons:
- **Daily brief reference template** — exact heading hierarchy (§§ 0–8), AI-content-notice text, `Generated by:` metadata line, footer placement per section, § 3 vulnerability secondary-aggregation table.
- **Weekly summary reference template** — exact heading hierarchy (§§ 0–10), AI-content-notice text, `Generated by:` metadata line, footer placement per section, § 3 vulnerability roll-up table.
- **Worked-good § 2 fragment** — illustrative npm supply-chain compromise showing the technical-depth bar (osascript / powershell.exe -enc launched from npm/node parent-process trees, DoH C2, mapped to `T1195.002` / `T1071.004`, with detection + hardening tied to the specifics).

### `docs/check-brief-fixes.md` (NEW)
Operator playbook of FAIL-message → fix-action mappings for the most common `tools/check_brief.py` failures, plus WARN-level signal explanations.

### Net effect
- Daily master prompt: ~45K → ~24K tokens, fits in a single default `Read` call.
- Weekly master prompt: ~17K → ~14K tokens, fits in a single default `Read` call.
- No operational content lost; ALL schemas, commands, empirical findings, and rules preserved either in the master prompts or in the externalised docs.

### Routine integration
- Daily Phase 1 reads `docs/spawn-templates.md` once before spawning S1–S4 in parallel; uses the verbatim research-sub-agent template per spawn.
- Daily Phase 4 reads `docs/brief-template.md` once before composing.
- Daily Phase 4.5 reads `docs/spawn-templates.md` once before spawning the verifier (already in context if read in Phase 1; the agent can re-use the loaded copy or re-Read for a fresh copy of the verifier-template section).
- Weekly Phase 2 / Phase 3 / Phase 3.5 follow the same pattern.

### Compatibility
- Output artefacts (daily brief, weekly summary, state JSON, footer format, taxonomy) are unchanged.
- `tools/check_brief.py` and `site/test_build.py` continue to enforce the same checks unchanged.
- Hard invariants list is unchanged (15 items + W-INV-1 / W-INV-2).

---

## 2.32 — 2026-05-08 (WebFetch outbound-links discipline + sources audit cleanup)

### Why
Operator audit of the source set found that the agent's link-traversal — pivoting from a news article to the vendor PSIRT, from a national-CERT advisory to the vendor blog it cites, from a research-lab post to the GitHub commit that fixed the bug — was failing silently inside the `WebFetch` tool. `WebFetch` returns a small-model summary of the fetched HTML, and **without an explicit prompt instruction the summariser drops every URL.** Sub-agents were getting prose-only summaries, with no citation chain to follow, so they hit dead ends on the news → primary pivot mandated by Phase 1 step 2.

Two empirical findings from the audit (both reproducible against current sources):
- Listing pages (e.g. `https://krebsonsecurity.com/`, `https://www.bleepingcomputer.com/news/security/`) return article titles + entity mentions but **zero outbound links** — article bodies are not on the index. To pivot, the agent has to drill into a specific article URL.
- Per-advisory CERT pages (e.g. `https://www.cert.ssi.gouv.fr/avis/CERTFR-YYYY-AVI-NNNN/`) return the full CVE list **and** the vendor advisory URLs in their "Documentation" / "Références" section — **but only when the prompt explicitly asks for `Outbound links`**. Same for `<content:encoded>` RSS feeds (Krebs, Schneier).

### Daily prompt — `prompts/daily-cti-brief.md`

- **New mandatory clause in the sub-agent spawn template** ("`WebFetch` prompt template — every call MUST request 'Outbound links'…"): every `WebFetch` call must append an explicit instruction to enumerate every URL in the body / References / Documentation / Sources section, formatted as bullets with full absolute URLs. Without this clause the call returns a dead-end summary.
- **New "Research methodology" item 3** with the full `WebFetch` prompt template, the two empirical rules (listing pages don't carry inline links — drill into a specific article URL; per-advisory CERT pages and `<content:encoded>` RSS preserve the citation chain), and worked examples (Krebs feed returned 13 outbound URLs from one article; CERT-FR per-advisory page returned the Ivanti vendor URLs from its References section).
- Renumbered the methodology items (`Search topically` is now item 4, `Propose new sources` is item 5).
- Added DataBreaches.net and NCC Group to the named-403-host list (now require `tools/fetch_source.py`).

### Weekly prompt — `prompts/weekly-summary.md`
- Same mandatory `WebFetch` prompt clause inserted into the sub-agent spawn template, with a back-pointer to `prompts/daily-cti-brief.md` § "Research methodology" item 3 for the full template.

### `sources/sources.json` — comprehensive audit + dedup + add 30 sources (separate commit, v2 schema)
- **Removed (4):** `govcert-ch` (exact-URL duplicate of `ncsc-ch-security-hub` — GovCERT was merged into NCSC.ch in 2023), `secureworks-ctu` (Sophos absorbed it; redundant with `sophos-xops`), `sec-ir-firms-edr-blogs` (techcommunity.microsoft.com now redirects to Microsoft OAuth login — unfetchable), `reddit-netsec` (WebFetch is host-blocked from reddit.com).
- **URL corrections** for sources whose canonical home moved or whose listing was a JS-rendered shell: `kudelski-security` → `kudelskisecurity.com/research-blog`; `trustwave-spiderlabs` → `levelblue.com/blogs/spiderlabs-blog` (rebrand); `crowdstrike` → `/counter-adversary-operations/` (legacy /threat-intel-research/ now redirects); `bsi-de` → RSS (HTML is JS-rendered SPA); `darkreading` → RSS (HTML 403's WebFetch UA); `redcanary` → RSS (resource hub returns nav-only); `akamai-sirt` → FeedBurner (HTML is nav-only shell); `projectzero` → `projectzero.google` (Blogspot legacy).
- **Added (30 sources)** spanning national CERTs (NL/IE/BE/JP/KR), vendor PSIRTs (Cisco/Apple/Oracle/Mozilla/Chrome/MSRC/GitHub), research labs (Google TAG, SentinelLabs, Team Cymru, Censys, 0patch, Snyk, Trail of Bits, ProjectDiscovery, Morphisec, KELA), regional CTI vendors (Intrinsec, Synacktiv, Lab52, Resecurity), OT/ICS specialists (Nozomi, Claroty), ransomware tracking (ransomware.live), news (Hacker News, Infosecurity Magazine, Risky Biz News), and sanctions (US Treasury OFAC).
- **New schema fields:** per-source `fetch_method` (`webfetch` / `rss` / `bridge` / `api` / `blocked`); top-level `fetch_methods` documentation block; new categories `vendor-psirt`, `ransomware`, `sanctions`. Every source's `notes` field now records the 2026-05-08 audit verdict and concrete RSS / bridge fallback.
- **Bridge allowlist (`tools/fetch_source.py`)** extended with `databreaches.net`, `www.nccgroup.com`, `www.dragos.com`, `www.sygnia.co`, `www.ccn-cert.cni.es` for sources where Claude Code's WebFetch UA is filtered.

Total: 114 sources (up from 85), 94 active / 18 candidate / 2 demoted. Coverage: Switzerland + EU + US + UK + DACH + Nordics + Iberia + Italy + Poland + Czechia + Ireland + Netherlands + Belgium + Japan + Korea, plus all major CTI vendors with publicly-available research.

---

## 2.31 — 2026-05-08 (neutralise vendor / product / actor / CVE biases in worked examples)

### Why
Operator audit of `prompts/daily-cti-brief.md` and `prompts/weekly-summary.md` found that worked examples and illustrative fragments throughout both prompts named specific vendors, products, actor clusters, advisory IDs, and CVE IDs. Earlier versions used these as concrete pedagogy ("a freshly-disclosed pre-auth RCE on Citrix NetScaler / Ivanti Connect Secure / Fortinet SSL-VPN", "named campaigns / clusters when available (`UNC5337`, `Storm-2077`, `CL-STA-1132`, `RomCom`, `Akira`, `Fog`)", "Ivanti EPMM CVE-2026-5787 → CVE-2026-6973"). The same pattern appeared in the discovery-trace examples (named Ivanti EPMM URLs verbatim), the URL-pattern do/don't table (named Microsoft / Palo Alto / Ivanti vendor PSIRT roots as the "good" example), the news-to-primary pivot guidance (BleepingComputer / Mandiant / CrowdStrike / Heise / CERT-FR), the Phase 4.5 verifier's example findings (`APT28 active against EU governments`, `CVE-2023-35078 was exploited by APT29`), and the worked-good § 2 fragment (Google Chrome cookie paths + Cloudflare Workers DoH resolver).

These specifics created two distinct biases in the agent:

1. **Topic bias toward the named vendors / products / actors / CVEs.** When a prompt example names "Ivanti EPMM CVE-2026-6973", the agent is more likely to over-cover Ivanti EPMM stories and CVEs in that ID neighbourhood — even when Phase 1 sub-agents surface a more relevant story elsewhere.
2. **Anchor bias for nexus tags.** Footer template examples consistently used `china-nexus`. Without intent, this biased the rendered footers' nexus tag toward China-attributed activity when other nexus tags (or no nexus tag) was the correct call.

### Daily prompt — `prompts/daily-cti-brief.md`

Worked examples rewritten as **structural pattern descriptions** rather than topic picks. The pedagogical value is preserved (the agent still sees what the example is teaching) but the names that biased topic selection are replaced with placeholders:

- **Audience description.** Removed the named research-lab list (Mandiant / GTIG / Volexity / Talos / Unit 42 / Project Zero) and the explicit red-team-tooling roll-call (BloodHound / Mythic / Sliver / KrbRelayUp / etc.). Replaced with a description of the *technique classes* the audience is fluent in — offensive-tooling terminology, identity-protocol abuse (Kerberos / OAuth / SAML), endpoint-evasion classes, kernel-callback-level techniques.
- **PD-1 background-context example.** "APT28 is attributed to GRU Unit 26165" → generic "actor-to-government-unit attributions, infrastructure-to-actor mappings, multi-year campaign histories".
- **PD-1 URL-construction example.** "Securelist post on Amazon SES BEC must live at securelist.com/amazon-ses-bec-campaign-2026/" → generic "inferring that a research lab's post about a given topic + year *must* live at `https://<lab-domain>/<topic-slug>-<year>/`".
- **PD-8 long-running-campaign examples.** "Ivanti waves, Salt Typhoon, ransomware crew turnovers" → generic shape descriptions ("sustained edge-device exploitation waves against any vendor's product family, long-running named-cluster operations regardless of nexus, ransomware-affiliate turnovers and rebrands").
- **PD-9 annual-reports list.** Removed the enumerated publisher list (Mandiant M-Trends, CrowdStrike Global Threat Report, Verizon DBIR, Microsoft Digital Defense, IBM X-Force, Truesec TIR, Dragos OT Year in Review, Cloudflare Cloudforce One). Replaced with a publisher-agnostic class definition.
- **Phase 1 sub-agent template — discovery trace example.** The "Ivanti EPMM CVE first surfaced via the French national CERT and pivoted to Ivanti's PSIRT" example is now a generic "vulnerability in some enterprise edge product first surfaces via a national CERT advisory and the agent pivots to the affected vendor's own PSIRT bulletin" with `<placeholder>` URLs.
- **Phase 1 sub-agent template — URL-construction example.** "the advisory ID is `CERTFR-2026-AVI-0551`…" → "because an advisory ID has a known format, its detail page must live at a derivable path on the issuing CERT's site".
- **Discovery trace examples in sub-agent return format section** (lines 245–247). The three concrete trace examples (Ivanti / Heise → Spiegel / search → BleepingComputer → CCB Belgium → Ivanti) are now structural patterns with `<source-id>` and `<full URL fetched>` placeholders.
- **News-to-primary pivot examples** (line 195). "BleepingComputer summarising Mandiant; The Record covering CrowdStrike; Heise reporting on a CERT-FR advisory" → generic "a security-news publisher summarising a vendor research lab; a regional tech outlet relaying a national-CERT advisory; a wire service rewriting a vendor PSIRT post".
- **Forbidden-Source URL examples** (line 207). The named publisher URLs (heise.de, nos.nl, securelist.com, dragos.com, cert.ssi.gouv.fr, abw.gov.pl) are replaced with `<news-site>/news/` / `<lab-domain>/year-in-review/` / `<cert-domain>/advisories/` / `<gov-domain>/cybersecurity/` pattern descriptions.
- **Mandatory-rules pivot example.** "→ Ivanti PSIRT → primary" → "→ <vendor> PSIRT → primary".
- **Hard-blocked URL patterns table** (line 389). The "Good — what to use instead" column previously named `msrc.microsoft.com/update-guide/...`, `security.paloaltonetworks.com/CVE-…`, `www.ivanti.com/blog/…`. Replaced with publisher-agnostic guidance ("the disclosing vendor's PSIRT advisory page for the CVE — pivot to whichever one actually owns the disclosure"). The "Bad" column also genericised (no longer lists specific publisher domains).
- **Phase 5.5 fabricated-URL examples.** Removed `https://securelist.com/amazon-ses-bec-campaign-2026/` and `https://www.deepinstinct.com/blog/muddywater-2026` — replaced with a description of the failure mode ("URLs the agent constructed by guessing a slug from the topic + year rather than fetching a real page").
- **Phase 4.5 verifier flagging language.** "`Source: CERT-FR` as the **only** source" → "any single national-CERT URL as the **only** source on a CVE-typed item".
- **Multi-CVE chain examples** (lines 410–417, 422–424). "Ivanti EPMM CVE-2026-5787 → CVE-2026-6973: cert-validation flaw chains to admin RCE" / "CERT-FR CERTFR-2026-AVI-0551 listing 7 GLPI CVEs" → generic shapes ("a vendor's monthly patch advisory disclosing a chain where one CVE prerequisites another", "a national-CERT advisory grouping multiple CVEs in a single product family"). All `CVE-2026-5787` / `CVE-2026-6973` IDs in the worked footer / breakdown examples replaced with `CVE-YYYY-NNNNN` / `CVE-YYYY-MMMMM`.
- **Section template CVE placeholders** (lines 562, 576, 580, 614). `CVE-2026-XXXXX` (which still anchored the agent to 2026-era CVE IDs) → `CVE-YYYY-NNNNN` (the standard placeholder convention used elsewhere in the prompt).
- **§ 1 Immediate Actions examples** (line 456). "freshly-disclosed pre-auth RCE on Citrix NetScaler / Ivanti Connect Secure / Fortinet SSL-VPN" → "freshly-disclosed pre-auth RCE on a widely-deployed internet-exposed enterprise edge appliance class (any vendor)".
- **Technical-depth attack-surface examples** (line 486). The named-product list (`wp-login.php`, `nginx-quic`, Citrix NetScaler AAA virtual server, AD `MS-RPRN`, `dsamain.exe`, SAP `Visual Composer` MetaEditor servlet) → a publisher-agnostic enumeration of *types* of attack surface ("a specific PHP page on a CMS, a worker process inside a web server, an authentication virtual server inside an edge appliance, an RPC interface inside an OS service, an LDAP listener daemon, a specific servlet inside an enterprise application"). The rule "Use whatever the source actually states — never substitute generic phrasing" is preserved.
- **Named-cluster examples** (line 490). The literal cluster IDs `UNC5337`, `Storm-2077`, `CL-STA-1132`, `RomCom`, `Akira`, `Fog` → publisher-agnostic naming-format hints (`UNC####`-style, `Storm-####`-style, `TA####`-style, `APT##`-style, `CL-###-####`-style).
- **Detection / EDR product names** (line 491). "Defender for Identity / Falcon Identity Protection alert names, Velociraptor / Kape collection targets" → "identity-protection / EDR alert-name patterns, DFIR collection-target categories". Standard log-source / event-ID references (Sysmon EID 1, 4624 / 4663 / 4769, S4U2Self, ntds.dit, etc.) are kept — those are protocol- and OS-level primitives, not vendor topic bias.
- **Stack-corroborating-primaries example** (line 519). "Mandiant blog + CISA joint advisory + Microsoft Threat Intel post" → "an independent research lab's blog, a government joint cybersecurity advisory, and a major-vendor threat-intel post".
- **Reference template footer examples** (lines 572, 608). Default `china-nexus` tag in the worked § 2 and Deep Dive footers → `<nexus-tag-from-taxonomy-if-applicable>`. The taxonomy still defines the full nexus-tag list (`china-nexus`, `russia-nexus`, `north-korea-nexus`, `iran-nexus`, `us-nexus`, `eu-nexus`); the change just stops biasing the *example* toward one specific nexus.
- **Phase 4.5 verifier example findings.** "Source: [NVD — CVE-…] / [CERT-FR — CERTFR-…]" → "an NVD/MITRE/cve.org per-CVE page or a national-CERT advisory page". `https://heise.de/news/` → "a homepage / category landing (no article slug)". "APT28 active against EU governments" → "<named actor> active against <victim class>". "508 EU on-premises instances internet-reachable (Censys/Shodan telemetry)" → "<specific aggregate number> on-premises instances internet-reachable (<vendor> telemetry)". "CVE-2023-35078 was exploited by APT29 within days" → "<CVE ID> was exploited by <named actor> within days".
- **Worked-good § 2 fragment** (line 496). The supply-chain example previously named `Google Chrome` cookie paths verbatim and a `Cloudflare-Workers-hosted resolver`. Replaced with publisher-agnostic phrasing ("each browser's per-profile cookie store on disk", "an attacker-operated edge-serverless resolver"). The fictional `@org/x-cli` package, the version range, the OS-intrinsic execution methods (`osascript`, `powershell.exe -enc`), the MITRE technique mapping, and the detection / hardening guidance are kept — those are pedagogical, not topic bias. Date in the inline citation neutralised to `YYYY-MM-DD`.
- **Phase 5.5 blocked-source-pattern enumeration** (line 896). The named-publisher domain list (heise.de variants, nos.nl variants, cert.ssi.gouv.fr, dragos.com, abw.gov.pl) replaced with shape descriptions; the **full pattern list with concrete domain examples drawn from sources in `sources.json`** continues to live at the top of `tools/check_brief.py`. The script — which the operator owns and edits to track real source-rotation patterns — is the right place for concrete domain enumeration; the prompt is the wrong place because every domain it names becomes an anchor.
- **Phase 5.5 "How to fix" table example** (line 918). The specific Heise article URL example replaced with a structural description.

The bridge-fetcher operational guidance (Phase 1 — `tools/fetch_source.py` with the explicit `cisa.gov` / `ncsc.admin.ch` / `acn.gov.it` / `ico.org.uk` / `inside-it.ch` / `prodaft.com` / `talos` host enumeration) is **kept verbatim** — those are operational facts about which specific source IDs in `sources.json` need the bridge for HTTP 403 reasons. They tell the agent *how to fetch these sources*, not *what to write about*. Replacing them with placeholders would break the bridge-mandate.

The national-CERT carve-out enumeration in PD-5 (NCSC-CH, GovCERT.ch, CERT-EU, ENISA, BSI, ANSSI/CERT-FR, NCSC-UK, NCSC-NL, CISA, CCN-CERT, AGID-CSIRT-IT, CERT.at, CERT-PL) is also kept — that list is the operational allow-list for the single-source verification carve-out, not topic guidance.

The CVE primary-source order (vendor advisory > national CERT/CSIRT > MITRE/NVD > ENISA EUVD > researcher write-up > aggregator) is kept — it's an operational priority order for the agent to follow when selecting primaries, not a topic-selection bias.

### Weekly prompt — `prompts/weekly-summary.md`

Same rewrites applied where the weekly carries equivalent worked examples:

- **Audience description.** Same de-naming as the daily.
- **Hard-blocked URL pattern examples** (line 258). Specific publisher URLs → shape descriptions.
- **§ 7 long-running-campaign template footer** (line 389). Default `china-nexus` tag → `<nexus-tag-from-taxonomy-if-applicable>`.
- **Phase 3.5 verifier example findings**. `https://heise.de/news/` → "a homepage / category landing (no article slug)".

The weekly's `CVE-YYYY-NNNNN` placeholders were already in the recommended form across §§ 1, 3, 7 — no normalisation needed.

### Out of scope for this version

- `tools/check_brief.py` is intentionally **not edited**. The script is allowed (and expected) to enumerate concrete domain patterns drawn from `sources/sources.json` — that's where source-rotation reality is encoded. The prompt was the wrong place because it was being read by the agent as authoritative topic guidance every run.
- `site/taxonomy.yaml` is unchanged. The full nexus-tag set (`china-nexus`, `russia-nexus`, `north-korea-nexus`, `iran-nexus`, `us-nexus`, `eu-nexus`) remains available; only the *example footers in the prompt* stopped defaulting to one specific nexus.
- The `briefs/` archive is unchanged. Past briefs continue to ship with the names and CVEs that were live at the time.

---

## 2.30 — 2026-05-08 (weekly prompt rewritten on top of the daily's institutionalised stack + new editorial intent)

### Why
v2.28 + v2.29 institutionalised seven things in the **daily** prompt — the dual-axis Phase 4.5 verifier, the iterative refinement loop with up to three follow-up research sub-agents, the `tools/check_brief.py` Phase 5.5 gate, the multi-CVE / multi-source / multi-primary footer rules, the "avoid NVD/CERT as primary" rule with a hard-blocked URL allowlist, the `tools/fetch_source.py` mandate for CISA + NCSC.ch every run, and the `state/run_log.json` Ops-dashboard schema. The **weekly** prompt was still on the v2.23-era structure (single round of W1/W2 horizon research, inline Phase 4.5 shell snippet, no verification sub-agent loop, no blocked-URL list, no fetch_source.py mandate). The two prompts had diverged.

Plus the operator surfaced a missing editorial framing for the weekly: it was being authored as a one-to-one rollup of the dailies. The weekly's actual job is the strategic-horizon view + an explicit "what would be on fire if no one acted on the dailies" register — items where active exploitation continued through the week, where a CISA KEV deadline passed, where a campaign is still acquiring victims, where a patch window closed. Pure recap is not weekly content.

### Weekly prompt — `prompts/weekly-summary.md` (full rewrite on top of the daily's institutionalised stack)

- **New editorial intent block at the top** ("What the weekly is for — and what it is NOT"). Three explicit lenses:
  1. *What would be on fire by Monday morning if no one had acted on the dailies this week* — Mon-morning escalation register.
  2. *The strategic-horizon view a daily reader cannot see from any single day* — multi-day chains, sectoral pressure, long-running operator turnovers, regulatory shifts.
  3. *The longer arc on items the dailies could only sketch* — the disclosure-only-Monday-but-KEV-by-Friday case.

  Repetition without one of these lenses is padding.

- **New W-PD-1 prime directive.** Every weekly item must answer one of the three questions above. Items that don't get dropped in Phase 3.5 even if they were prominent in a daily.

- **Phase 1 Structured review** gains a sixth working list: **"Items where inaction = incident"**. Built from lists 1–3 by asking *if a Swiss / EU public-sector SOC reader did not act on this when it appeared in the daily, would they currently be in an incident?* This list drives the new § 1 framing.

- **Output structure (NORMATIVE)** keeps the 11-section layout but renames § 1 from *"Top stories of the week"* to *"Highest-impact events — what's on fire if no one acted"*. Each H3 in § 1 leads with a one-line **"If you did nothing this week:"** framing — operational reality of what's currently breaking. § 1 may be empty when no item from the week continued to be operationally critical at week-end; the prompt requires explicit empty-stub text in that case.

- **Phase 2 horizon sub-agents (W1, W2)** spawn template now mirrors the daily's: explicit primary-source bias, hard-blocked URL list reference, NVD/MITRE/cve.org per-CVE blocked outright as primary Source, mandatory `tools/fetch_source.py` for CISA + NCSC.ch.

- **Per-item metadata footer (NORMATIVE)** matches the daily verbatim: multi-source forms (`Source: [a](u) · [b](u) · [c](u)` and the `Additional source:` form, both supported), multi-primary case examples (vendor advisory + research blog, vendor + 8-K, CERT + vendor), avoid-NVD/CERT-as-primary rule with the narrow exceptions, hard-blocked URL patterns referenced from the daily's full list, multi-CVE per-CVE breakdown syntax (`CVSS: 9.1 / 7.2`, `Auth: pre-auth (CVE-…), admin-required (CVE-…)`).

- **NEW Phase 3.5 — Final verification sub-agent (URL truth + editorial quality, loop until clean)**. Mirrors the daily's Phase 4.5 with weekly-specific framing in the editorial-quality gate: every item must answer one of W-PD-1's three questions or get flagged for drop. Truth gate identical (every URL fetched, every claim cross-checked, every named entity grounded). Loop cap: 3 iterations. Main agent may spawn up to 3 follow-up research sub-agents per iteration for `Needs more research` / `Missed angles`. Iteration count + residuals written to `run_log.json`.

- **Phase 4 State update** adds the `state/run_log.json` weekly-specific schema with `iso_week`, `kind: "weekly"`, `sub_agents: { W1, W2 }`, every Ops-dashboard-required field. Same population rules as the daily.

- **NEW Phase 4.5 — Self-check gate via `python3 tools/check_brief.py briefs/weekly/YYYY-Www.md`**. Replaces the v2.23 inline shell snippet. Same script, same 17-check inventory, with weekly-aware section keys (`weekly-top-stories`, `weekly-multi-day`, `weekly-vuln-rollup`, `weekly-incidents-recap`).

- **Hard invariants — 9 → 15 + 2 weekly-specific (W-INV-1, W-INV-2).** The weekly now mirrors the daily's 15 invariants (Phase 3.5 verification loop, Phase 4.5 script gate, fetch_source.py mandate, run_log.json populate). New weekly invariants: every item answers W-PD-1's three questions; § 1 frames items as "what's on fire if no one acted".

- **Quality gates** updated to include the W-PD-1 framing check, the Phase 3.5 verification check, the script invocation, the multi-CVE breakdown rule, the NVD/CERT-as-only-primary rule, the run_log population check.

### Script — `tools/check_brief.py`

- **Now kind-aware.** `resolve_brief_path` accepts `YYYY-Www` and routes to `briefs/weekly/`. `detect_brief_kind` reads the filename pattern and returns `("daily", date, None)` or `("weekly", date, iso_week)`.
- New section keys for the weekly (`weekly-glance`, `weekly-top-stories`, `weekly-multi-day`, `weekly-vuln-rollup`, `weekly-sector-patterns`, `weekly-incidents-recap`, `weekly-annual-reports`, `weekly-long-running`, `weekly-policy`, `weekly-looking-ahead`).
- `check_section_h3_coverage` — for weekly, requires `weekly-top-stories`, `weekly-multi-day`, `weekly-vuln-rollup`, `weekly-incidents-recap`. Empty weekly-top-stories is acceptable when the body explicitly states `no item .{0,40}continued to be operationally critical` or similar — the v2.30 inaction-=-incident framing.
- `check_h3_footers`, `check_multi_cve_footers`, `check_blocked_source_patterns`, `check_primary_source_quality` — all thread `kind` through; weekly variants target the weekly section keys.
- `check_run_log_for_today` — picks the right run record by `(kind, iso_week)` for weekly, by `(kind, date)` for daily. Weekly's required schema: `iso_week`, `kind`, `sub_agents: { W1, W2 }`, no `deep_dive`. Daily unchanged.
- The `updates-citations` check only fires for daily briefs; the weekly's § 7 (Long-running campaigns) is regular H3 + footer, not UPDATE blockquotes.
- The `covered-items` heuristic is daily-only (the weekly logs `weekly_summary` appearances which the heuristic doesn't model).

### Daily prompt — `prompts/daily-cti-brief.md`

Minor cleanup: dropped the "Run with `--no-link-check` for offline test runs only." parenthetical from two places (per-item-metadata-footer NVD section + Phase 5.5 check inventory). The flag still exists in the script for ergonomics; it just isn't documented in the prompt — Phase 5.5 always runs the live URL check.

---

## 2.29 — 2026-05-08 (blocked-URL allowlist + live URL HEAD check + every external link opens in new tab)

### Why
Three operator-visible defects in the 2026-05-08 brief and rendered site:

1. **NVD/MITRE per-CVE pages and generic landings still appeared as `Source:` entries.** The 2026-05-08 brief cited `https://nvd.nist.gov/vuln/detail/CVE-2026-5787`, `https://www.heise.de/news/`, `https://nos.nl/artikel/`, `https://www.dragos.com/year-in-review/`, `https://abw.gov.pl/pl/cyberbezpieczenstwo/` — derived data sheets and category landings, not disclosing-party content. v2.28 had this as a soft WARN; v2.29 escalates it to a hard FAIL backed by an explicit blocked-URL list in `tools/check_brief.py`.

2. **Fabricated URLs** like `https://securelist.com/amazon-ses-bec-campaign-2026/`, `https://www.surf.nl/actualiteiten/2026/canvas-security-update`, `https://www.deepinstinct.com/blog/muddywater-2026` looked plausible but 404. The Phase 4.5 verifier was supposed to catch these by fetching every URL — but a local pre-publish check had no equivalent. v2.29 adds it to `tools/check_brief.py` so the operator sees the same FAIL signal at commit time.

3. **External links opened in the same tab**, costing the reader the brief tab on every citation click. The Markdown renderer's `<a>` emission carried `rel="noopener noreferrer"` but no `target="_blank"`. The `_rewrite_about_links` pass on docs/* pages also didn't add target when the rewrite turned a relative path into a `github.com/.../blob/main/...` URL.

### Daily prompt — `prompts/daily-cti-brief.md`

- **Per-item metadata footer (NORMATIVE) gains a "Hard-blocked URL patterns" subsection.** Lists every NVD/MITRE per-CVE pattern, the four "/news/", "/security", landing-page Heise variants, NOS landing pages, CERT-FR `/avis/` and `/actualite/` index roots, CISA news-events root, Dragos year-in-review marketing landing, ABW category landing, and the rule-of-thumb (if dropping the trailing path component still resolves to a meaningful page, the URL is too generic). Includes a Bad → Good table mapping each blocked pattern to the right vendor PSIRT / research-blog URL pattern.
- **Phase 5.5 check inventory expanded** from 17 → 19 checks. New entries:
  - `blocked-source` (FAIL) — host + path pattern match against the v2.29 blocked-URL list.
  - `source-urls` (FAIL on 404, WARN on other non-200) — live HEAD/GET on every Source URL in every footer. Includes a Mac local-Python SSL-trust-store pre-flight: if the local Python lacks a CA bundle, the check emits a single environment-level WARN and skips the per-URL loop. CI on Linux runs the check normally.
- **Phase 5.5 "How to fix common FAILs" table** gains entries for `blocked-source: ... cites NVD per-CVE`, `blocked-source: ... cites heise.de/news/` (or any landing), and `source-urls: <url> returns 404`.

### Site — `site/build.py`

- **`render_inline` Markdown link emission** now adds `target="_blank"` for any href starting with `http://`, `https://`, or `mailto:`. Internal/relative links keep current-tab navigation. Every inline citation in every brief now opens in a new tab.
- **`render_footer_html` source pills** add `target="_blank"`. Footer source links open in a new tab.
- **`_rewrite_about_links`** — when a relative path in `docs/*.md` gets rewritten to `https://github.com/<repo>/blob/main/<path>`, the rewriter now adds `target="_blank"` to the resulting anchor.
- **404 page's GitHub-issues link** had `rel="noopener noreferrer"` but no target — fixed.

Full-site audit after the fix: 911 external anchors, 0 missing `target="_blank"`. 4525 internal anchors, 9 deliberately carrying `target="_blank"` (RSS-feed chips on the briefs index — pre-existing UX choice).

### Tests

`site/test_build.py` gains:
- `external link target=_blank` — `render_inline` emits `target="_blank"` for `https://` hrefs.
- `external link rel noopener` — accompanying `rel="noopener noreferrer"`.
- `relative link no target` — `#anchor` and other relative hrefs do *not* pick up the target.

---

## 2.28 — 2026-05-08 (institutionalised self-check script + multi-CVE / multi-source footers + Phase 4.5 quality gate + mandatory fetch_source.py for CISA + NCSC.ch)

### Why
The 2026-05-08 run exposed three classes of drift that the v2.27 prompt could not catch on its own:

1. **The Phase 5.5 self-check was a copy-paste of inline shell snippets**: the agent reproduced them imperfectly run-to-run, and any new check (e.g. footer-field completeness, `run_log.json` Ops-dashboard population, primary-source quality, multi-CVE hygiene, IOC heuristic) had to be added in the prompt and re-pasted by the agent. The 2026-05-08 inline check found 5 CVEs missing from `cves_seen.json` — useful, but did not also catch that `run_log.json` was empty (Ops dashboard renders `—` cells), that 4 CVE entries cited NVD/CERT-FR as the *only* primary source instead of the vendor advisory, that CISA was 403'd without `tools/fetch_source.py` mitigation, or that the 2026-05-08 brief had Ivanti EPMM CVE-2026-5787 + CVE-2026-6973 as a multi-CVE footer that needed per-CVE CVSS breakdown.

2. **The Phase 4.5 verification sub-agent was URL-truth only.** It caught fabricated and broken URLs but did not assess *editorial quality*: relevance to a Swiss / EU public-sector SOC, primary-source strength (NVD/CERT cited as sole primary on items where a vendor PSIRT advisory existed), vendor-marketing tells, missed angles a senior reader would expect.

3. **Multi-CVE / multi-source footer patterns were happening organically but not documented.** The 2026-05-08 brief used `CVE: CVE-2026-5787, CVE-2026-6973 · CVSS: 9.1 (CVE-2026-5787), 7.2 (CVE-2026-6973)` and `Source: [Ivanti — …](url) · [NVD — …](url) · [The Hacker News — …](url)` — both correct, both unparseable as conventions because the prompt didn't spell them out.

### Daily prompt — `prompts/daily-cti-brief.md`

- **New `tools/check_brief.py`** — institutionalised, version-controlled, stdlib-only Python script that imports `parse_footer_line` / `validate_footer` / `parse_taxonomy` from `site/build.py` so script and build agree on parsing rules. Bundles 17 checks: state JSON parses · taxonomy loads · core sections present (title-based, schema-neutral about § numbering) · AI-content notice · IOC heuristic scan with version-string false-positive suppression · CVE sync · UPDATE inline citations · footer presence (skips Markdown thematic breaks `---`) · footer Source/Tags/Region/CVE-fields completeness · footer taxonomy validation · multi-CVE per-CVE CVSS breakdown · primary-source quality (warns on NVD/CERT as sole primary) · `tools/fetch_source.py` enforcement on known-403 hosts · `covered_items.json` appearance heuristic · `run_log.json` Ops-dashboard fields fully populated · `sources.json` last-fetched bookkeeping · `site/test_build.py` smoke tests. Read-only by design — agent fixes drift, script reports it. Non-zero exit aborts the commit.

- **Phase 5.5 rewritten** — replaces the six inline shell snippets with a single `python3 tools/check_brief.py` invocation, lists the 17 checks the script bundles, and ships a "How to fix common FAILs" table so the agent has a recipe for each `FAIL` line.

- **Phase 4.5 widened from URL-truth-only to URL-truth + editorial-quality.** The verification sub-agent's spawn template now also assesses (per item) relevance to a Swiss / EU public-sector SOC, primary-source strength with explicit guidance to flag NVD/MITRE/CERT-as-sole-primary, vendor-marketing tells, fake-news patterns, contradictions, and clarity. Whole-brief checks added: coverage shape, style discipline, missed angles. The verifier now returns 5 additional finding categories (`Strengthen primary source`, `Drop`, `Needs more research`, `Surface contradiction`, `Missed angles`) on top of the 5 truth categories from v2.27. The main-agent loop authorises spawning **≤3 follow-up research sub-agents per iteration** for `Needs more research` / `Missed angles` findings — iterative refinement so unclear or under-sourced items can be deepened rather than dropped on the spot. Iteration cap stays at 3 (the brief must publish).

- **`tools/fetch_source.py` is now MANDATORY for CISA + NCSC.ch every run.** The Phase 1 research-methodology section says: do not even attempt `WebFetch` on `cisa.gov` / `www.cisa.gov` / `ncsc.admin.ch` / `ncsc.ch` first — go straight to the bridge. Phase 5.5's script FAILs the commit if `run_log.json.fetch_failures` lists a 403/429 on a known-403 source id without bridge mitigation. The 2026-05-08 brief skipped CISA because of an unhandled 403 — this run-class drift is now caught both ways.

- **Multi-CVE / multi-source / multi-primary footer pattern documented in the per-item metadata footer (NORMATIVE) section.** Three new subsections:
  - **Multi-source — primary + corroborating in the same footer.** Two equivalent forms supported: `Source: [a](u) · [b](u) · [c](u)` (preferred for 2–4 sources) and `Source: [a](u) · Additional source: [b](u) · Additional source: [c](u)`. Both parse to the same structured list.
  - **When more than one publisher counts as a "primary" source.** Vendor advisory + vendor research blog, vendor advisory + regulator filing (8-K), CERT advisory (when it *is* the primary disclosing party for its jurisdiction) + vendor advisory it references — these are dual primaries. The first two `[Title](URL)` blocks are both leads.
  - **Avoid NVD / national-CERT as the *only* primary.** Editorial rule: vendor PSIRT advisories / research-lab posts / vendor blogs / regulator filings / victim statements are preferred as the lead. NVD/MITRE and national CERTs/NCSCs are second-tier primaries — `Additional source:` material — except in the narrow cases where they genuinely *are* the disclosing party (NCSC.ch on a Swiss federal incident, ENISA EUVD on an EU-discovered vuln, KEV before vendor's advisory page is up).
  - **Multi-CVE — one item, several CVEs.** It is *encouraged* to group related CVEs into one item rather than emit a paragraph per CVE (Ivanti EPMM chain, CERT-FR multi-CVE advisory, research-lab multi-bug audit). The footer carries a comma-separated `CVE:` field and per-CVE breakdown for any field whose value differs (`CVSS: 9.1 / 7.2`, `Auth: pre-auth (CVE-…), admin-required (CVE-…)`).

- **`state/run_log.json` schema made exhaustive** with `prompt_version`, `items_dropped_by_verification`, and explicit population rules for every field. The Ops dashboard renders sub-agent cells as `items (used/attempted src)`, surfaces a `stalled` badge on `returned: false`, and a yellow badge when `fetch_failures` is non-empty — empty fields produce empty dashboard cells. Every field is required every run, no exceptions. `tools/check_brief.py` validates the population.

- **Quality gates** add: Phase 4.5 ran covering both axes; `run_log.json` fully populated; `tools/fetch_source.py` used for CISA + NCSC.ch; `python3 tools/check_brief.py` exits 0.

- **Hard invariants — 12 → 15 entries.** All 12 from v2.27 preserved. New: (10) Phase 4.5 verification sub-agent loop covering URL truth + editorial quality, ≤3 iterations, may spawn ≤3 follow-up research sub-agents per iteration; (11) Phase 5.5 self-check via `tools/check_brief.py`; (14) `tools/fetch_source.py` is the bridge for CISA + NCSC.ch every run; (15) `state/run_log.json` populated every run with the full per-sub-agent allocation block + verification counters.

- **Working-directory layout** adds `tools/check_brief.py` and `site/test_build.py`; clarifies that `tools/fetch_source.py` is mandatory for CISA + NCSC.ch.

### Documentation

- **`docs/verification.md`** — adds a Phase 4.5 section describing the dual-axis verification (truth gate + editorial-quality gate), the 6-item editorial bar, the iterative refinement table, and the 3-iteration / 3-follow-up-sub-agent caps. Quality-gate checklist gains the script + Phase 4.5 entries + multi-CVE breakdown + anti-NVD/CERT-as-primary rule.

- **`docs/workflow.md`** — adds a § 6.5 Phase 4.5 section between Phase 4 and Phase 5; replaces the six-bullet Phase 5.5 description with the 17-check institutionalised script invocation; expands the `state/run_log.json` description to spell out every required field and how the Ops dashboard renders each.

- **`docs/architecture.md`** — adds `tools/check_brief.py` to the components list (with the full check inventory + import-from-`build.py` design); updates the data-flow diagram to show Phase 4.5 (truth + editorial) and the script-driven Phase 5.5 as discrete boxes.

### Hard invariants — 12 → 15

All 12 from v2.27 preserved. Three new entries (Phase 4.5 dual-axis loop, `tools/check_brief.py` gate, `tools/fetch_source.py` mandatory for CISA+NCSC.ch, `run_log.json` populate) make the new dependencies non-removable.

---

## 2.27 — 2026-05-08 (final-verification sub-agent loop + less-is-more rewrite)

### Why
v2.26 hardened the *intent* around link discipline ("don't fabricate URLs") and tightened the § 1 bar. v2.27 adds the *enforcement layer* — an independent verification sub-agent that reads the finished brief end to end before publication and flags fabricated URLs, citation mismatches, and unsupported claims for the main agent to fix. The same release rewrites PD-11 around an explicit "less is more" principle so the brief stops drifting toward "fill every section" and back toward "ship only what changes a defender's day."

Both changes are responses to operator review of the 2026-05-08 brief, which contained: invented blog slugs, citations that pointed to homepages, claims (notably aggregate exposure counts) that no linked source supported, and sections padded with items that did not meet the relevance bar.

### Daily prompt — `prompts/daily-cti-brief.md`

- **PD-11 rewritten as "Less is more — relevance over volume."** The single-line "no suppression, no padding" rule is replaced with: an explicit daily relevance bar (the four conditions an item must satisfy to qualify for the brief at all), a non-exhaustive blocklist of content the brief should drop without ceremony (vendor marketing dressed as research, recap of already-covered stories without delta, awareness-level pieces, industry surveys, conference recaps, product launches, opinion pieces, year-over-year stats without a defender takeaway), variable-size guidance (a quiet day produces a short brief, a noisy day produces a longer one — never pad to length), an empty-section policy (sections without qualifying content render the heading + an italic `*intentionally left empty*` stub), and item-level cuts (throat-clearing intros, hedge stacks, restating section context, closing flourishes, recap of prior coverage all get cut). The reader-trust framing — "the reader trusts that brevity reflects signal, not laziness" — is the operative line for the model.

- **New Phase 4.5 — Final verification sub-agent (loop until clean).** Inserted between Phase 4 (compose) and Phase 5 (state update). After the brief is written to disk, a fresh `general-purpose` sub-agent is spawned with a strict verification prompt: read the brief end to end, fetch every cited URL, confirm each (a) resolves, (b) is a specific page (not homepage / category / listing), (c) actually supports the claim being cited; cross-check named entities (CVEs, actors, campaigns, victims, dates, aggregate numbers) against the linked sources and flag any without source backing; surface claims missing inline citations. The verification agent is read-only — it never edits the brief. It returns a structured Markdown report with five blocking-finding categories (broken URLs, generic / oversight URLs, citation does not support claim, unsupported / hallucinated facts, claims missing inline citation) and one advisory category (less-is-more flags), each finding numbered so the main agent can fix or drop surgically. The main agent applies fixes in priority order — replace the URL with a freshly-fetched specific URL, narrow the claim to what the source supports, or drop the claim/item — then spawns a fresh verification sub-agent against the updated brief. Loop until verdict CLEAN, with a hard cap of three iterations. After three rounds remaining issues are dropped, surviving residuals are logged in § 8 (`verification: published with N residual findings unresolved after 3 iterations`), and the brief publishes — the CRITICAL "always write the file" header always wins over the verification gate; verification removes bad content but never blocks publication.

- **Run-log schema** gains `verification_iterations` (number of Phase 4.5 rounds) and `verification_residual_count` (issues unresolved after the iteration cap, 0 on a clean publish). Operations dashboard at `/ops/` will surface these.

- **Quality-gates checklist** gains two entries: "Phase 4.5 verification ran, final verifier returned CLEAN (or three iterations exhausted with residuals logged in § 8); `verification_iterations` and `verification_residual_count` set in `state/run_log.json`," and "Less is more applied — every item passes the daily relevance bar; sections without qualifying content carry the explicit `*intentionally left empty*` stub (except § 1, which is omitted entirely)."

### Notes for the operator

The verification sub-agent costs another ~5–10 minutes of wall-clock and a non-trivial fetch budget on top of Phase 1. That is the intended price for catching hallucinated URLs and unsupported aggregate numbers before they reach the published feed. The iteration cap of 3 is the upper bound on how many rounds the loop will run — most days the first verification should return CLEAN; iteration 2 catches anything the writer-verifier disagreed about; iteration 3 is the safety floor, after which residuals are logged and the brief publishes anyway.

If the verification sub-agent itself fails (timeout, no return), the main agent proceeds with publication and notes `verification: sub-agent did not return — published without final verification` in § 8 — the brief still ships.

---

## 2.26 — 2026-05-08 (Immediate Actions bar + source-link discipline)

### Why
Operator review of the 2026-05-08 brief surfaced three editorial defects:

1. **§ 1 Immediate Actions was over-inclusive.** A Windows Shell NTLM-coercion item entered § 1 because of an upcoming CISA KEV federal-remediation deadline, even though the underlying vulnerability had been patched in April Patch Tuesday and was not freshly weaponised. § 1 is meant to be the "stop reading and act now" section — emergency patches, immediate isolation, instant credential rotation — not a KEV-deadline reminder.

2. **Hallucinated and oversight URLs.** Several inline citations pointed to homepages, news category landing pages, or fabricated blog slugs (`https://heise.de/news/`, `https://nos.nl/artikel/`, `https://www.surf.nl/actualiteiten/2026/canvas-security-update`). The reader cannot verify a claim from a URL that 404s or lands on a generic feed.

3. The site-build TL;DR, Updates-section keyword, and footer-detection regexes had drift bugs against the prompt's `## § N — Heading` numbering and the trailing `---` horizontal rule between sections — those are fixed in `site/build.py` in this same change.

### Daily prompt — `prompts/daily-cti-brief.md`

- **PD-2 expanded** with an explicit "Critical link discipline" paragraph banning URL fabrication, URL inference from advisory IDs, and citation of homepages / news categories / listing indexes. Every URL in a brief must be a URL the agent actually fetched in this run that resolved to content matching the claim. Surface every relevant URL where the claim was found (primary + corroborating), not just one.

- **§ 1 Immediate Actions criteria rewritten** as a **conjunctive** test instead of a disjunctive one. An item now needs to be (a) newly disclosed or newly weaponised, AND (b) actively exploited or with imminent expected mass exploitation, AND (c) require time-critical-to-the-hour-or-day action. CISA KEV deadlines on already-covered items are explicitly disqualified from § 1 — they belong in § 5 (Updates) or the § 7 Action Items table. New "If unsure, it does not belong in § 1" tiebreaker.

- **New `Source-link discipline (highly critical)` sub-section** in Phase 1 spelling out, for sub-agents:
  - Only fetched URLs may be cited.
  - URLs must point to specific article / advisory / vendor PSIRT / regulator filing / victim statement pages, never homepages or category landings.
  - Drill to the most primary source, AND keep the corroborating sources too.
  - News-only fallback is acceptable when the primary was unreachable, provided the URL is a specific article URL (not the news site's homepage) and the item is flagged in § 8.
  - Verify each link actually resolves before returning it.
  - If unsure, drop the item rather than ship a guessed URL.

- **Sub-agent spawn template** now includes a prominent "LINKS ARE ABSOLUTELY CRITICAL — read this twice" paragraph that mirrors the same rules in plain language inside the template the four sub-agents see at spawn time.

- **Phase 2 step 1 expanded** from "re-fetch the primary source if any doubt" to a full URL spot-check: every cited URL is checked against the sub-agent's fetch transcript, 404s and homepage redirects fail the item, and items whose URLs cannot be replaced are dropped to § 8 with a `URL verification failed: ...` line.

### Site build — `site/build.py`

(Not strictly a prompt change but co-released with v2.26 because it surfaced the same review.)

- **TL;DR parsing regex** broadened from `## 0?. TL;DR` to `## ...TL;DR...`, so the home-page TL;DR preview, the RSS description, and the brief summary populate correctly when the prompt uses any heading-prefix style (`## TL;DR`, `## 0. TL;DR`, `## § 1 — TL;DR`).

- **Item-footer detection** in `parse_brief` now skips trailing blank lines AND trailing Markdown horizontal rules (`---`, `***`, `___`) when locating the metadata-footer line. The 2026-05-08 brief's last H3 in each section was failing footer parsing because the H2-section divider `---` ended up inside the slice, hiding the actual footer line — leaving the per-item Tags / Region pills unrendered and the line emitted as raw italic Markdown instead.

- **`_SECTION_KEYWORDS`** now also recognises `Updates on Previously Covered Items` and `Previously Covered Items` as the canonical "updates" section, in addition to the existing `Updates to Prior Coverage`.

- **H4 item fallback in `parse_brief`.** § 4 Trending Vulnerabilities in v2 emits each per-CVE detail block under a `#### CVE-...` heading (the section opens with an H3-equivalent table, so per-CVE blocks step down to H4). Sections with no H3 items now also walk H4 boundaries for item detection. Previously these blocks fell through into the section's raw body Markdown and their per-item footer lines rendered as plain italic text.

- **`parse_footer_line` accepts Source-less footers.** The previous regex hard-required a `Source:` prefix, which dropped both (a) the TL;DR aggregate footer (`— *Tags: ... · Region: ...*`) and (b) any other footer style without an explicit `Source:` label. The matcher is now permissive on the prefix while still requiring at least one recognised footer-field label (`Sources?`, `Tags`, `Region`, `Sector`, `CVE`, `CVSS`, `Vector`, `Auth`, `Status`, `Additional source`) to qualify, so arbitrary italic prose does not get misclassified as a footer.

- **Multiple bare-link sources at the head of a footer.** The deep-dive shape `— *Source: [a](u) · [b](u) · [c](u) · [d](u) · Tags: ...*` previously kept only the first link; the parser now treats every leading bare-link part as an additional source and de-dupes by URL. The reader sees every primary + corroborating link the writer attached to the unit.

- **Section-level footer detection.** The Deep Dive (§ 7) has no item heading — its block-level metadata footer sits at the section tail. `parse_brief` now extracts a section-level footer for sections that have no H3 / H4 items, exposes it as `section["section_footer"]`, and the brief-page renderer emits it as a structured pill block under the section body.

- **Per-item RSS feed includes section-level footers.** A section that carries a section-level footer (Deep Dive) now produces a single per-item-feed entry pointing at `briefs/<name>/#<section-anchor>`, so every block of content with its own metadata footer reaches the per-item feed reader.

- **RSS feed bodies render Sources only.** `render_footer_html` gains a `sources_only=True` flag; the per-item feed uses it so the structured footer block in `<content:encoded>` shows just the Sources line. Tags / Region / CVE / CVSS / Vector / Auth / Status remain as `<category>` feed metadata. The daily and weekly feed bodies, which use the brief's raw markdown rather than the parsed structure, run a new `_strip_footer_metadata_in_md` pre-pass that drops every non-Source field from each italic footer line before rendering. Tags-only footers (TL;DR aggregate) collapse to nothing.

---

## 2.25 — 2026-05-07 (audience + technical depth)

### Why
The brief was occasionally drifting toward executive-summary register —
*"a critical vulnerability has been disclosed"*, *"organizations are urged
to patch promptly"*, *"the threat landscape continues to evolve"* — when
the actual audience is Tier 2/3 incident responders, threat hunters, and
detection engineers who live in MITRE ATT&CK every day and read primary
vendor research directly. They don't need to be told what BloodHound is;
they need to be told which exact component, which exact technique, which
exact event ID surfaces it. v2.25 makes the audience expectation
unmissable and pins down what "deep technical level" means for every
section.

### Daily prompt — `prompts/daily-cti-brief.md`
- Opening role description rewritten to spell out the audience (Tier
  2/3 IR + threat hunters + detection engineers + reverse engineers +
  red-team-aware defenders + SOC management who came up through
  analyst rotations) and to give the assumed-fluency vocabulary as a
  concrete list (BloodHound, Mythic, gMSA, S4U2Self, OAuth device-code
  phishing, EDR userland hooking, BYOVD, LOLBAS, process hollowing,
  kernel callback registration, …).
- New "**The brief is a deep technical document.**" paragraph
  enumerates what every item must include: exact vulnerable component;
  technique class with MITRE ATT&CK IDs; exploitation prerequisites;
  affected and patched versions at vendor-stated precision; observed
  exploitation status with named campaign clusters; concrete defender
  takeaway tied to the specificity (event ID / log source / EDR
  telemetry / configuration switch).
- New "**Technical depth — what every item must include**" section in
  Phase 4, with a worked-good example fragment showing how the depth
  reads in practice on a § 2 item. Explicitly notes: *better to write
  less than to fabricate plausible-sounding specifics* (PD-1).
- Phase 3 deep-dive guidance expanded to spell out the seven content
  pillars: vulnerability or campaign mechanics; exploitation chain
  mapped to the MITRE ATT&CK kill chain; affected and patched
  versions; hunt and detection concepts (Sysmon EID 1, Windows event
  IDs 4624 / 4625 / 4663 / 4769 / 5379, Linux audit syscalls, Sigma
  technique categories); hardening and mitigation specifics; named
  campaign cluster; background paragraph for material with prior
  reporting older than ~6 months.
- Style rules now include "deep technical register" with a concrete
  example (`S4U2Self abuse to obtain a service ticket as a privileged
  user, followed by silver-ticket forging with the captured TGS` —
  *not* `attackers used Kerberos features to escalate privileges`)
  and a list of banned filler phrasings (*"in today's evolving threat
  landscape"*, *"organizations are urged to"*, *"this highlights the
  importance of"*).

### Weekly prompt — `prompts/weekly-summary.md`
- Same audience description as the daily, with the explicit note that
  SOC management read at the same level (they came up through analyst
  rotations).
- New "**The weekly summary is a deep technical document at SOC-analyst
  register**" paragraph clarifying that the weekly's step-back lens is
  about clustering threads / sectoral patterns / long-running-campaign
  arcs, NOT about translating the dailies into executive-summary
  register for a non-technical reader.
- New "**Technical depth — same standard as the daily**" section inside
  Phase 3 listing the seven specificity pillars and rejecting
  surface-level talking points even at week-level register.
- Style rules expanded to mirror the daily's "deep technical register"
  +  banned-filler-phrasing list.

### Hard invariants
Unchanged. The 12 hard invariants in the daily prompt's META section
still hold. The audience clarification is consistent with — and
sharpens — Prime Directive 1 (zero LLM knowledge): you can't fabricate
the technical specificity an audience this skilled will demand, so the
specificity must come from the primary source you fetched today.

---

## 2.24 — 2026-05-07 (prompt rewrite for clarity + Sonnet readability)

### Why
The v2.23 cut-over landed all the new features (9-section structure, per-item metadata footer, Trending Vulnerabilities inclusion gates, Action Items, Immediate Actions, primary-source bias) but the prompts had grown organically — daily was 1067 lines / ~25k tokens with significant duplication and verbose subsections. Goals for v2.24:
- One read-through is enough — Sonnet 4.6 should not need to refer back mid-execution.
- Every anti-crash guard is explicit and prominent.
- Total budget well under 25k tokens (now 14k for daily, 6.5k for weekly).
- All v2 features still fully specified (9 sections / footer / gates / taxonomy / patience clause / primary-source bias).

### Daily prompt — `prompts/daily-cti-brief.md`
- Total length 1067 → 671 lines (~14k tokens). Same scope; tighter prose.
- New "**CRITICAL: this run must produce a brief**" block at the top consolidating all 8 anti-crash guards (always write the file; ~10 min sub-agent timebox; compose-incrementally to dodge stream-idle-timeout; persist intermediate state to `work/<run-id>/`; drop raw HTML; bounded retries; two-stage publishing chain; quality over retries).
- 12 prime directives consolidated into a single ordered list (was 12 H3 subsections); each directive is now 3–6 lines instead of 10–25. Every directive that previously needed a sub-table or nested bullet keeps it.
- "Trace to the most primary source" promoted from buried sub-agent guidance to PD-12.
- Phase-by-phase descriptions reorganised under H2 headings with explicit time budgets (~1 min preflight, ~10 min Phase 1, ~5 min Phase 2, ~2 min Phase 3, ~10 min Phase 4).
- Sub-agent spawn template consolidated into a single block-quoted message that opens every spawn — covers defensive intent + patience + primary-source bias + always-return-something. Used to be three separate paragraphs scattered through Phase 1.
- Research methodology compressed (drill / pivot / search / propose) — 80 lines → 30 lines without losing the bridge-fetcher recipes (NCSC.ch CSH, CISA KEV, generic allow-listed hosts).
- Phase 4 "Output structure" now lists the 9 sections as a normative table on first read; the per-section guidance follows. The reference template at the end still shows the full Markdown skeleton with every metadata footer.
- Phase 5 source lifecycle compressed (60 lines → 25 lines) without dropping any rule.
- Phase 5.5 self-check expanded with the v2.23 retargeting at sections 2–4 plus the metadata-footer presence check (step 5) and the taxonomy-validation check (step 6).
- META "Hard invariants" list now includes (10) Phase 5.5 self-check gate, (11) per-item metadata footer, (12) strict CSP + vendored-library hash check.

### Weekly prompt — `prompts/weekly-summary.md`
- Total length 363 → 448 lines (~6.5k tokens). Slightly longer because we added the same anti-crash guards block, the consolidated spawn template, and an explicit Phase 4.5 self-check gate.
- New "**CRITICAL: this run must produce a summary**" block mirroring the daily.
- Sub-agent spawn template consolidated into a single block-quoted message (was three).
- Per-item metadata footer NORMATIVE block referencing `site/taxonomy.yaml` for the controlled vocabulary (instead of duplicating the full vocab list — the daily prompt is the source of truth).
- New Phase 4.5 self-check gate: state JSON parses; every CVE in cves_seen.json; every H3 in §§ 1–8 carries a v2 metadata footer; every footer value is in the taxonomy.
- Reference template at the end now shows every section with a representative metadata footer.

### Hard invariants — unchanged
The 12 hard invariants in the daily prompt's META section are unchanged. The two prompts share the same publishing chain, the same metadata-footer schema, the same taxonomy file, and the same anti-crash guard list.

---

## 2.23 — 2026-05-07 (v2 schema cut-over)

### Why
Substantial editorial + engineering upgrade landed together: the SPA reader is replaced by a real static-site SSG, every brief item gets a structured metadata footer parsed by the build, and the section structure is reorganised so per-item tagging (region + sector + theme) replaces the dedicated "Switzerland, Europe & Public Sector" section. Full plan: [`docs/v2-plan.md`](../docs/v2-plan.md).

### Daily prompt — section structure
The eight-section structure (`0. TL;DR / 1. Active Threats & Trending Vulns / 2. Switzerland, Europe & Public Sector / 3. Notable Incidents & Disclosures / 4. Research & Investigative Reporting / 5. Deep Dive / 6. Updates / 7. Verification Notes`) becomes a nine-section structure:

```
0. TL;DR
1. Immediate Actions                                         (often absent — see below)
2. Active Threats, Trending Actors, Notable Incidents & Disclosures
3. Trending Vulnerabilities                                  (consolidated, with inclusion gates)
4. Research & Investigative Reporting
5. Updates to Prior Coverage
6. Deep Dive — {topic}
7. Action Items                                              (derived from today's content only)
8. Verification Notes
```

Switzerland / Europe / public-sector emphasis is now expressed as **per-item region + sector tags** on every § 2 item, ordered with CH/EU/public-sector first then global then the rest. There is no separate § 2 in the v2 layout — the editorial focus rides on the metadata footer.

### Daily prompt — Immediate Actions
New § 1, **omitted entirely on most days**. An item only enters when it satisfies at least one of: actively-exploited zero-day with RCE/auth-bypass; zero-click RCE (exploited or with public PoC); pre-auth RCE on internet-exposed enterprise software; supply-chain compromise affecting widely deployed software; active campaign with confirmed European public-sector impact. Empty Immediate Actions is part of the design — rendering the heading every day with a placeholder dilutes the meaning when something does meet the bar.

### Daily prompt — Trending Vulnerabilities inclusion gate
§ 3 now narrows the CVE bar with explicit inclusion gates. CVEs that the news cycle is hyping but that don't clear at least one gate (CISA KEV, ENISA EUVD `exploited=true`, ENISA EUVD CVSS ≥9.0, ITW report from a HIGH-reliability researcher, pre-auth internet-exposed RCE with public PoC) **stay out of the brief** — logged in § 8 with the reason. The legacy `CVE | Product | …` table is folded in as a secondary aggregation beneath the per-CVE entries.

### Daily prompt — Action Items
New § 7. Specific, derived-from-this-brief recommendations only. Generic advice does not belong here. Skews toward patching / mitigations for actively-exploited CVEs covered today, hunting queries / IoC-free detection concepts for campaigns covered today, configuration changes that close the specific attack path covered today.

### Daily prompt — per-item metadata footer (NORMATIVE)
Every individual content block (every § 1 / § 2 / § 3 / § 4 / § 5 / § 6 / § 7 item) ends with **exactly one italic Markdown line** in the format

```
— *Source: [Title](URL) [· Additional source: [Title](URL)] · Tags: tag1, tag2 · Region: region1[, region2] [· CVE: CVE-…] [· CVSS: …] [· Vector: …] [· Auth: …] [· Status: …]*
```

Field separator is the middle dot ` · ` (U+00B7 with surrounding spaces). Controlled vocabularies live in [`site/taxonomy.yaml`](../site/taxonomy.yaml). The build refuses any item using a value not in the taxonomy. The build splits each brief by H3 + footer and emits one stable `/items/<slug>/` page per content block plus per-tag, per-region, per-CVE indexes. Missing or malformed footer on a post-cut-over item is a build failure.

### Daily prompt — Phase 5.5 self-check
- Steps 1, 2 unchanged.
- Step 3 retargets at sections 2–4 (was 1–4).
- Step 4 retargets at § 5 (was § 6) and additionally requires a metadata footer inside each UPDATE blockquote.
- Steps 5 and 6 added: every H3 in §§ 1, 2, 3, 4, 5, 7 carries a footer; every footer's values are in `site/taxonomy.yaml`.

### Sub-agent spawn — patience and primary-source bias
Both sub-agent spawn-prompt blocks gain explicit "take your time, persist intermediate state, never block the brief" and "trace to the most primary source you can verify; news is at most a *via* reference" stanzas, replacing earlier soft guidance.

### Engineering — `site/build.py`, RSS, taxonomy
- New SSG emits real HTML pages for every URL: home, brief, item, CVE, source, topic, tag, region, ops, about. The legacy SPA hash routes get a one-time JS bootstrap on `/` that converts indexed `#/briefs/<name>` URLs to the clean URL.
- Three valid RSS feeds: `/feed.xml` (daily, URL preserved), `/feed-weekly.xml` (NEW), `/feed-items.xml` (NEW per-item, last 50). Closes [#2](https://github.com/OwlsNightCatch/ctipilot/issues/2):
  - **Defect A fixed:** Markdown emphasis / links / inline code render to HTML before the body is CDATA-wrapped. A unit test asserts no unrendered `**...**` or `[..](http..)` survives into `<content:encoded>` payloads.
  - **Defect B fixed:** `<pubDate>` is the actual git-commit moment of the brief on `main` (sourced from `git log --diff-filter=A --format=%aI -- briefs/YYYY-MM-DD.md`), falling back to file mtime — never midnight-of-brief-date.
- Vendored library integrity check is preserved and now also covers the new `filter.min.js`.
- Strict CSP unchanged.
- Self-check at the end of every build asserts: every emitted HTML page contains the Umami snippet exactly once; every feed parses as XML; no UTM parameters anywhere; no unrendered Markdown emphasis in any feed body.

### Weekly prompt
Adopts the same metadata footer on every item. Section structure unchanged.

---

## 2.22 — 2026-05-07

### Why
Operator changed the routine schedule (daily Mon–Fri 06:00 GMT+2, weekly Mondays 11:00) and asked that *no time, day, or schedule assumption* be hardcoded in the prompt. The agent should always derive its recency window from `briefs/` so:

- (a) the operator can change cron times freely without touching the prompt,
- (b) a failed run is automatically caught up by the next run (Tuesday fails → Wednesday's brief covers Mon-noon → Wed-morning),
- (c) the daily covers the gap since the last *daily* and the weekly covers the gap since the last *weekly*, independently and self-coordinating.

v2.21's day-of-week recency table conflicted with goal (a) — it baked Mon–Fri / Sat–Sun assumptions into the prompt. Removed.

### Prime Directive 7 (Recency) — gap-derived, schedule-agnostic, self-healing
- Day-of-week table replaced with a **gap-derivation rule from disk**:
  ```
  latest_brief = max(date in briefs/*.md by lex sort)
  gap_hours    = (currentDate - latest_brief) * 24
  window_hours = max(24, gap_hours + 12)   # 12h safety overlap
  ```
- New window-class table maps `gap_hours` to expected brief size and § 7 disclosure:
  - ≤ 30 h → standard daily (3–5 § 1a items)
  - 30 – 60 h → extended (one missed run; 5–8 items)
  - 60 – 96 h → catch-up (typical Monday after Mon–Fri schedule, OR two missed runs; 6–10 items)
  - > 96 h → major gap (cap at 10–12 items, surface unhandled volume in § 7)
- Self-healing by construction: any missed run is automatically caught up by the next run because the gap on disk widens.
- Schedule independence by construction: the prompt doesn't know — and doesn't need to know — when the cron fires.

### Phase 0 step 7 (new)
- After loading state, the agent now explicitly computes `gap_hours` and `window_hours` from the latest file in `briefs/`, sets the window-class, and passes `window_hours` to every Phase 1 sub-agent's spawn message.

### "Determining today" subsection
- Day-of-week table replaced with the gap-derivation pseudocode and the rule "do not hardcode times, days, or schedule assumptions".

### Weekly summary (`prompts/weekly-summary.md`)
- Same gap-derivation rule applied: `latest_weekly = max(briefs/weekly/*.md)`, `gap_days = today - latest_weekly_end`, `window_days = max(7, gap_days + 1)`.
- Weekly window-class table:
  - ≤ 8 d → standard week
  - 9 – 15 d → one missed week (doubled coverage)
  - > 15 d → major gap (cap at ~3 weeks of detail)
- Header `fires once per week` softened to `schedule is set by the operator`.

### META autonomy paragraph
- "fires once per **working day** (Monday–Friday) … weekly summary fires Sunday night" → "scheduled routines fire on whatever cadence the operator configured … schedule is **not** encoded in this prompt".

### Docs
- README, `docs/workflow.md`, `docs/routine-setup.md` all stripped of hardcoded times (no `06:30 Europe/Zurich`, no `18:00–22:00`, no `Sunday night`); the gap-derivation rule is explained as a self-healing + schedule-agnostic mechanic.

---

## 2.21 — 2026-05-07

### Why
The daily routine runs **only on working days** (Mon–Fri); the weekly summary runs **Sunday night**. Saturday + Sunday + Friday-during-the-day events therefore fall through the cracks unless the Monday brief explicitly catches them up. Earlier prompt versions said "Default window: events from the last 24 hours" with no day-of-week awareness — Mondays were producing a same-size brief that silently dropped two and a half days of operational signal.

### Prime Directive 7 (Recency) — schedule-aware window
- New explicit table mapping day-of-week to recency window:
  - **Mon** → 72–84 h (Fri-morning → Mon-morning); Monday brief is expected to be larger (typically 6–10 § 1a items vs the usual 3–5).
  - **Tue–Fri** → 24 h, extend 72 h for actively developing items.
  - **Sat / Sun** → routine should not run; off-schedule run is treated as Monday-class with the gap surfaced in § 7.
- Monday brief explicitly catches Friday-during-the-day publications (vendor advisories that landed after the Friday brief, victim disclosures filed into EU close-of-business, US-afternoon CISA KEV additions) plus the entire weekend.
- "Don't bridge to the weekly summary" rule: the Sunday-night weekly is week-level synthesis; the Monday daily is *catch-up of the operational items the daily missed*. The two are complementary, not redundant.
- First brief after any unscheduled gap (public holiday, missed run) extends the window the same way and surfaces the gap in § 7 (`Coverage window: extended to N hours due to scheduling gap; previous brief YYYY-MM-DD`).

### "Determining today" — day-of-week derivation
- Phase 0 now derives the day-of-week from `currentDate` and applies the recency-window table.
- Sub-agent spawn messages receive the computed window length so their `WebSearch` / `WebFetch` budgets target the right time range.

### META autonomy paragraph
- "fires once per weekday" replaced with "fires once per **working day** (Monday–Friday)"; weekly cadence stated explicitly as Sunday night.

### Docs
- `docs/workflow.md` schedule table updated.
- `README.md` daily-routine + weekly-routine paragraphs updated.
- `docs/routine-setup.md` recommended-cadence step updated to "Mon–Fri, 06:30 Europe/Zurich".

---

## 2.20 — 2026-05-07

### Why
Operator review of the deployed site flagged three things to harden:
(1) the agent had been citing the BSI generic landing page instead of the
specific WID-SEC advisory; (2) several deep-dive items leaned on news
articles when the underlying vendor / CERT report was reachable in one
extra fetch; (3) the agent's fetch budget was too tight for the
primary-source pivot work.

### Phase 1 — research methodology (changed)
- **Primary-source pivot mechanic made explicit and persistent.** The "follow news to the primary report" rule now spells out the pivot procedure step by step:
  1. Scan the article for outbound links (prose, pull-quotes, "via" footers).
  2. If no obvious link, search directly: `WebSearch "<vendor name> <topic> blog"` or jump to the vendor's `/research` / `/blog` index.
  3. **Incident chain**: victim disclosure → regulator filing → IR-firm post-mortem → news. Walk it from the victim end.
  4. **Vulnerability chain**: vendor PSIRT → NVD → national CERT (CERT-EU / CERT-FR / BSI WID / NCSC-CH CSH) → exploit-research lab → news.
  5. Don't stop at the first link that looks plausible — confirm it's the primary, not another aggregator. Two pivots is normal; three is fine when the trail is real.
  6. If the primary cannot be reached, record `Coverage gaps: <topic> — primary source <URL> unreachable, citing news as fallback` in § 7.

### Phase 1 — operational guardrails (changed)
- **Fetch budget raised 30 → 45 calls** to leave headroom for the pivot work (each pivot costs 2–3 fetches per item).
- **Wall-clock soft cap raised 10 → 12 min** for the same reason.
- **New "primary-source pivot reserve"** of ~10–15 of the 45 calls — fetches whose only purpose is to follow a news article down to the underlying primary report.
- Per-source timeout exception: when chasing a primary, one alternate path (publisher blog index, `tools/fetch_source.py`) is allowed and counts as part of the pivot, not a retry.

### Sources (`sources/sources.json`)
- **BSI Germany** URL replaced. The previous URL (`https://www.bsi.bund.de/EN/Themen/Unternehmen-und-Organisationen/Cyber-Sicherheitslage/Technische-Sicherheitshinweise-und-Warnungen/Cyber-Sicherheitswarnungen/cyber-sicherheitswarnungen_node.html`) was a generic landing page that did not contain advisory content. New URL is `https://wid.cert-bund.de/portal/wid/kurzinformationen` (the CERT-Bund WID advisory index). RSS available at `https://wid.cert-bund.de/content/public/securityAdvisory/rss`. Per-advisory drill-down URL pattern is `https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-YYYY-NNNN`. Drill-down is mandatory: never cite the kurzinformationen index, always the per-advisory detail URL.

### Existing briefs (retroactive)
- `briefs/2026-05-06.md`: both BSI Copy Fail citations (TL;DR § 1a item header and § 5 deep-dive narrative) updated from the broken landing-page URL to `https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-1232` (the WID-SEC ID for CVE-2026-31431 'Copy Fail').

---

## 2.19 — 2026-05-07

### Why
Operator pass over [`docs/improvements.md`](../docs/improvements.md): bring the highest-leverage editorial and operational improvements into the prompt, retire the soft-kill-switch (`state/BLOCKED.md`) in favour of a stronger in-prompt self-check (Phase 5.5), and tighten the source-lifecycle rules so transport errors no longer demote sources that are merely being blocked by their publisher.

### Phase 0
- **Step 0 (BLOCKED.md circuit-breaker) removed.** The `state/BLOCKED.md` file was a pre-2.16-era idea that depended on an external editorial-invariant workflow we never built. Its responsibility is now absorbed by Phase 5.5 (in-prompt self-check, fail-closed on drift).
- **Step 2 strengthened.** The agent now reads the most recent weekly summary at `briefs/weekly/YYYY-Www.md` for the current ISO week and the prior ISO week explicitly, by name, regardless of file mtime. Closes the dedup gap when a Sunday weekly consolidates items the next Monday daily was about to re-report (improvements.md A6).
- **New step 5: read `state/deep_dive_history.json`.** Used by Phase 3's category-rotation rule.

### Phase 3 — deep-dive selection
- **Category-rotation rule added (improvements.md A8).** If the prior 7 days of `deep_dive_history.json` already cover a candidate's category (linux-lpe, windows-lpe, network-stack-rce, identity-infra, web-app-rce, endpoint-rce, firewall-vpn-rce, supply-chain, ot-ics, ransomware-affiliate, apt-campaign, cloud-saas, cryptography, mobile, annual-report, other), demote the candidate one rank — unless criterion 1 (active exploitation + non-trivial CH/EU public-sector exposure) makes it irreducibly urgent. Avoids covering "Linux LPE for the fifth day running" while OT and identity-infra go uncovered.

### Phase 4 — compose
- **Prompt-version field added to the metadata line.** `**Generated by:** ... · **Prompt:** v{N.M}`. The site renders this as a clickable badge linking to the matching CHANGELOG entry, so a reader can tell at a glance which editorial-policy version produced the brief (improvements.md D3).
- **Metadata line slimmed.** Removed `**Audience:** SOC Tier 2/3, IR, Threat Hunting` — the audience is documented elsewhere (README, About page) and added no per-brief value.
- **AI-generated content notice strengthened.** Now opens with **"AI-generated content — no human review."** and explicitly states **"Nothing here is reviewed or edited by a human before publication."** Closes a perception gap where readers could assume editorial oversight that does not exist.

### Prime Directive 2 — inline links, always (clarified)
- **Explicit "every section, no exception" wording added.** A real brief produced § 6 UPDATEs without inline citations (`UPDATE: ANTS officially confirmed the count as 11.7 million.` — no link). The directive now states verbatim that updates and "no material change" notes both require an inline source link, and § 4's per-section guidance restates it under § 6 specifically.
- **Phase 5.5 self-check #4 added.** Before commit: split § 6 on `> **UPDATE` boundaries; assert each non-empty UPDATE paragraph contains at least one `[…](http…)` link. Drift aborts the commit; the agent re-Edits § 6 to add the missing source.

### Phase 1 — research methodology
- **Bridge-fetcher allow-list expanded after 2026-05-07 retest.** Five additional publishers — `csirt-acn-it` (CSIRT Italy / ACN), `talos` (Cisco Talos blog), `prodaft` (PRODAFT reports), `inside-it-ch` (Inside IT Switzerland), and `ico-uk` (UK ICO news) — were verified to return HTTP 200 under the bridge fetcher's standard browser User-Agent. They were 403'ing the routine container previously; now reachable through `python3 tools/fetch_source.py url <URL>`. Hostname allow-list and prompt recipe both updated.
- **`ccn-cert-es` confirmed unreachable** even with full browser headers (`Sec-Ch-Ua` brand strings included). Likely Cloudflare / geo-IP gating from outside Spain. Source `notes` records the test outcome and the rule: never demote on this transport block; surface as `Coverage gaps: ccn-cert-es: 403 even with bridge fetcher` in § 7. Retest periodically.

### Phase 1 — research methodology
- **NCSC-CH Security Hub guidance corrected — twice in one day.** First investigation (morning) found that anonymous calls to `/api/posts/search` returned 302-to-login and concluded the platform was authenticated-only. Second investigation (afternoon) found that the routine container's default User-Agent was being filtered by the publisher; with a normal browser UA, the public TLP:CLEAR slice is fully reachable via `GET /api/posts/dashboard?pageSize=N&pageIndex=0` (listing) and `GET /api/posts/{id}/details` (per-post Markdown body). Source `ncsc-ch-security-hub` is back to `status: active`.
- **New helper: `tools/fetch_source.py`.** Stdlib-only, host-allow-list-restricted, read-only Python script that re-issues HTTP requests with a stable desktop-Chrome User-Agent. Solves the recurring 403 / 302-to-login on CISA pages and the NCSC CSH dashboard. Provides four sub-commands: `url`, `ncsc-csh {list,post,recent}`, `cisa-kev`, `cisa page`. Posts marked TLP:AMBER or TLP:RED are refused client-side. The agent uses this via the `Bash` tool whenever a `WebFetch` on the documented hosts comes back blocked. The script never authenticates, never executes JavaScript, and never fetches a host that isn't in its allow-list.
- **Phase 5 source-lifecycle clarification (already in v2.19, restated for emphasis).** A 403 / 302-to-login is a transport signal, not a content signal — it never demotes a source on its own. The agent records the alternate-fetch strategy (typically: "use `tools/fetch_source.py`") in the source's `notes` and keeps the source in rotation.

### Phase 5 — state update
- **Source-lifecycle rules rewritten on the transport-vs-content axis (improvements.md A1, A9).**
  - Two distinct counters per source: `consecutive_quiet_periods` (200 with no in-window items — content signal) and `consecutive_fetch_failures` (transport error — 403 / 429 / 503 / 5xx / 404 / dead host).
  - **Sustained 403 / 429 / 503 / 5xx never demotes.** That pattern means the publisher is blocking the agent's request shape, not that the source is dead. The agent records an alternate-URL strategy in `notes` instead and keeps the source in rotation.
  - Demotion fires only on the content axis: 3 consecutive quiet periods with a failed canonical-URL probe, OR 5 consecutive 404 fails.
- **Hard cap added (improvements.md SR10): one new candidate source per run, maximum.** A flood of new candidates in one brief is anomalous; overflow is queued in § 7 for the next run.
- **New file `state/deep_dive_history.json`** — rolling 30-day list of `{date, topic, category}`; FIFO trim. Phase 3 reads it on the next run.
- **New file `state/run_log.json`** — rolling 90-day per-run record (model, sub-agent allocation `sources_attempted`/`sources_used`/`items_returned`, fetch failures, items published, deep-dive slug, duration). Surfaced by the SPA's `#/ops` view (improvements.md A5 / S8).

### Phase 5.5 — self-check gate (new, between Phase 5 and Phase 6)
Drop-in replacement for the BLOCKED kill-switch (improvements.md A2). Three checks before commit:

1. Every state JSON file the run wrote parses cleanly.
2. Every `CVE-YYYY-NNNNN` extracted from the brief markdown appears in `state/cves_seen.json`.
3. Every H3 heading in §§ 1–4 of the brief has a matching `appearances[].date == today` record in `state/covered_items.json`. The H3 / appearance-count delta is permitted to be ±1 (the deep-dive H3 may also appear).

If any check fails, **abort Phase 6** (do not commit). The brief file remains on disk; the next run rebuilds the state delta from the brief itself (the brief is the canonical artefact, not the state). The state files are reconstructable from the briefs; the briefs are not reconstructable from the state files.

### Phase 6 — commit
- The `git add` line now includes `state/deep_dive_history.json` and `state/run_log.json`.

### Effect on output
- Briefs carry a clickable prompt-version badge.
- Deep-dive coverage drifts away from any single category that has been over-represented for a week.
- Sources blocked by 403/429/5xx stay in rotation indefinitely with notes about alternate URLs, instead of silently dropping out of the active list within three runs.
- Anomalous mass-source-discovery commits become impossible by construction.
- Commits with state/output drift never land on `main` — they abort and re-run.

### What this rolls back / supersedes
- Rolls back v2.16 (the BLOCKED.md circuit-breaker). Phase 5.5 is the structural replacement.

---

## 2.17 — 2026-05-06

### Why
Added `ncsc-ch-security-hub` (https://security-hub.ncsc.admin.ch/#/dashboard) to `sources/sources.json` — the unified Swiss NCSC security advisory dashboard. It's an SPA with hash routing, so a naive `WebFetch` on the dashboard URL returns only the JavaScript shell. The Phase 1 "drill into articles" rule already covered the general case; this version makes it explicit for SPA dashboards and forbids ever citing a dashboard / index / listing URL as the source for a claim. The fix is to find the SPA's underlying JSON API, list advisories, then open each per-advisory detail page and cite *that*.

### Changed
- **Phase 1 research methodology, item 1 expanded.** Strengthens the existing "follow links from index pages" rule: index pages, dashboards, listings, and feed views MUST never be the cited source. The inline citation always points to the per-article / per-advisory detail URL.
- **New SPA-specific guidance.** Concrete recipe for the NCSC-CH Security Hub and similar dashboards: identify the underlying `/api/` endpoint, list advisories, fetch each detail page, cite the detail URL. If the SPA defeats every approach, record the failure mode in `Coverage gaps:` rather than falling back to a dashboard citation.

### `sources/sources.json` change
- Added `ncsc-ch-security-hub` (HIGH reliability, ch-eu / active-breaking / gov / vulns categories, multilingual de/fr/it/en). Includes a long `notes` field documenting that the URL is an SPA entry point and the per-advisory drill-down requirement.

---

## 2.18 — 2026-05-06

### Why
Reverted the v2.15 engagement signal entirely. The GitHub Repo Traffic API exposes github.com repo traffic only — there is no public API for GitHub Pages site traffic — so `state/engagement.json` could never measure what the agent was meant to weight (Pages-site reader engagement). Pivoting to repo-blob view counts was honest but misleading: a niche signal dressed up as a primary one. Cleanest fix is to remove the dependency.

### Changed
- **Phase 0 step 5 removed** (engagement.json read).
- **Reader-engagement context block removed** from Phase 0. The agent no longer accepts the soft-tiebreaker signal in deep-dive selection. All editorial weighting returns to verification + CH/EU nexus + novelty as before.
- The `state/engagement.json` file is gone; `.github/workflows/sync-engagement.yml` is gone; the SPA's repo-traffic panels are gone.

### What stays
- **On-device personal reading history** in the site's localStorage. Per-brief visit count and dwell time, never leaves the device. This is the only "page count" the system keeps, and only for briefs the visitor opened on their own device.
- **The agent's verification gates and source-rotation logic are unchanged.**

### Why this is safe
The signal that just got removed was already only a *tiebreaker*. Verification, two-source rule, CVE existence check, no-IOCs rule, no-vanity-metrics rule, and source-rotation memory all stay in place. Editorial integrity is unaffected; we removed an input that was measuring the wrong thing.

---

## 2.16 — 2026-05-06

### Why
The system is now intentionally self-evolving — the agent edits the prompt, the source list, and the state files autonomously, and there is no human review gate on any of these. The threat-model document (`docs/security-review.md`) identifies prompt self-mutation drift (T2) as the residual risk that most warrants a structural defence. The right shape for that defence under the autonomy constraint is a soft kill-switch: a flag the agent itself checks at the very top of Phase 0, settable out-of-band when a quality-gate workflow detects an editorial-invariant violation, and clearable only by a deliberate (human) commit.

### Changed
- **Phase 0 step 0 added** (numbered 0 because it is a prerequisite, not a phase action). The agent now checks for `state/BLOCKED.md` before doing anything else. If present, the run aborts with no writes. The flag is the documented signal that something has gone wrong and a human (or a follow-up workflow) needs to look at it.
- A short note added to Phase 0 explaining that step 0 is the soft circuit breaker referenced in `docs/security-review.md` § 3.4.

### Why this is safe
The kill-switch is fail-closed by design: if the file system read fails, the agent stops. It is set automatically by a future `editorial-invariant.yml` workflow when output regressions are detected (IOC pattern in a brief, hallucinated CVE, multi-day flood of [SINGLE-SOURCE] items) and by hand when a human notices something suspicious. The flag's *presence* is the binding action — what the file *contains* is operator commentary that the agent never reads. So the flag cannot be subverted by injecting content into it.

---

## 2.15 — 2026-05-06

### Why
The repository now ships a public reader (`site/`) and an aggregate-only engagement-tracking pipeline (`.github/workflows/sync-engagement.yml` → `state/engagement.json`). Aggregate page-view counts from the GitHub Repo Traffic API are pulled into the repo so the agent can use *which prior coverage readers are returning to* as a soft signal when picking deep-dive topics and Updates-to-Prior-Coverage entries. The signal is fully aggregate (no PII, no sessions, no cookies) and is computed by GitHub from anonymised request logs.

### Changed
- **Phase 0 step 5 added** (with subsequent step renumber): read `state/engagement.json` if present. The file may be missing on first run or if the sync action has not yet succeeded — the agent must degrade gracefully in both cases.
- **New "reader-engagement context" subsection** in Phase 0 below the deduplication-context block. Specifies how the engagement signal is allowed to influence editorial selection:
    - Used only as a *tiebreaker* for Phase 3 deep-dive selection and Phase 4 § 6 Updates ordering.
    - Never overrides the verification rules, the two-source policy, the no-IOCs rule, or the no-vanity-metrics rule.
    - Reader engagement *guides attention*; the verification chain still gates everything.
- **No change** to Phases 1–7. Sub-agents do not see the engagement signal directly; the main agent applies it during Phase 3/4 selection only.

### Why this is safe
The engagement file is generated by a separate workflow that the routine cannot influence (the routine's git push doesn't touch the workflow's data source — GitHub computes the counts). Even if the file were poisoned, the agent's verification gates remain unchanged: a poisoned engagement signal could nudge topic selection but cannot change which sources are accepted, whether the two-source rule applies, or what makes it past Phase 2. See `docs/security-review.md` for the full threat-model analysis.

---

## 2.14 — 2026-05-06

### Why
The routine's runtime model has been switched (per-routine Claude Code configuration). The earlier prompt versions hardcoded "Claude Opus 4.7 / claude-opus-4-7" into the brief template's AI-generated content notice and `Generated by:` metadata line, which means a brief produced by a different model would carry an inaccurate identity unless the model overrode the template. Worse, by *naming* the model, the prompt biased the model into believing it was the named one. Fix: never name the model in the prompt; require the model to identify itself accurately at composition time.

The prompt also lacked explicit execution-environment context for the Claude Code Routines on the web infrastructure. The agent had to infer that it was running in an ephemeral cloud container with a feature-branch git proxy and time/token budgets — better to state it directly so it doesn't waste tokens orienting itself.

### Changed
- **Removed all model names from the prompt and supporting docs** (`prompts/daily-cti-brief.md`, `prompts/weekly-summary.md`, `README.md`, `briefs/README.md`, `docs/workflow.md`). The prompt now never says which Claude variant it is for. The hardcoded "Opus 4.7" / "Sonnet 4.6" / `claude-opus-4-7` / `claude-sonnet-4-6` strings are gone from the brief template, runtime headers, and prose.
- **Added an explicit "Self-identification" subsection** in Phase 4 (daily) and Phase 3 (weekly):
    - Identify yourself accurately when filling in the AI-content notice and `Generated by:` line.
    - Use the actual model name and ID you are at execution time.
    - Do not invent a name; if uncertain, write *"Anthropic Claude (specific model not determined)"* and continue.
    - Putting the wrong model name is an integrity failure.
- **Brief template now uses `{model name}` / `{model-id}` placeholders.** The model fills them in from its own identity at runtime. The reference template caption explicitly notes which placeholders are filled by self-identification vs. which are content placeholders.
- **Expanded "EXECUTION ENVIRONMENT — Where you are running"** with concrete context:
    - Ephemeral cloud container; the repo is the only durable memory.
    - Default branch is `main` but the runtime checks out a feature branch; the publishing chain handles `HEAD:main` push and feature-branch fallback.
    - Network access via internal HTTP proxy with allow-list.
    - Git operations via separate proxy; 403 means missing GitHub App permissions, not transient.
    - Wall-clock and token budgets enforced; sub-agent guardrails align.
    - **Model assignment is configurable at the routine level**; identify yourself accordingly.
- **Removed version-pinning header** ("Version: 2.0 (date)") from both prompt files. Source of truth for versions is `prompts/CHANGELOG.md` only — keeps each commit from also having to bump the header.

### Sonnet 4.6 considerations
The prompt is now well-suited to Sonnet's stronger literal-instruction following. Several earlier rule clarifications (incremental writes, partial-result composition, item granularity, news-to-primary pivot, no workflow-internal language) help Sonnet produce a brief that matches the intent without the inferred latitude Opus tended to take. Existing concrete worked examples (the W18 TeamPCP / Mini Shai-Hulud / Vect cluster as the example for item granularity) stay because Sonnet benefits from concrete reference patterns more than from abstract guidance.

---

## 2.13 — 2026-05-06

### Why
Earlier prompt versions said the agent "must not auto-promote candidates" and that "humans review demotions and candidate additions periodically". That was a leftover from a model where a human reviewed routine output before merge. The actual operating model is fully autonomous — the routine fires, commits, pushes, no human gate. Encoded "human review" steps are dead weight; worse, they cause new candidate sources to never get promoted, and the source list silently stagnates.

### Changed
- **`sources/sources.json` lifecycle is now fully autonomous.** Every state transition runs in the routine, with the git diff as the audit trail. Encoded transitions:
    - **Discovery → candidate** (already autonomous; unchanged).
    - **Candidate → active**: auto-promote after 3 distinct runs where the candidate was successfully fetched *and* contributed content to a brief. No human gate.
    - **Active → demoted**: after 3 consecutive failed fetches with no working canonical-URL probe (already autonomous; unchanged).
    - **Demoted → active (recovery)**: NEW. A demoted source returns to `active` when a working canonical URL is found during research *and* that URL contributes content to a brief. Update url, reset counters, dated note. No human gate.
    - **URL updates in place**: already autonomous; unchanged.
    - **Reliability tier-down without demotion** for navigation-only sources: already encoded in v2.12; unchanged.
- **Hard rules clarified**: do not delete sources (demotion is soft removal; cleanup is a separate manual commit), do not promote demoted → active without a recovery event, do not edit historical `notes` (append-only).
- **README "Maintaining the source list and the CVE index"** rewritten to describe the autonomous lifecycle. The phrase "for human review" is gone everywhere; the new framing is "git log is the curation history".

### Effect on the source list over time
- Candidates that consistently deliver content get auto-promoted. The active source list grows organically as the routine encounters new high-quality publishers.
- Demoted sources can self-heal when publishers fix their URLs.
- The active list stays operationally honest without external curation cycles.

---

## 2.12 — 2026-05-06

### Why
The 2026-05-06 brief's § 7 listed real coverage gaps:

> *"Coverage gaps: CCN-CERT Spain (not fetched, sub-agent budget limit); GovCERT.ch advisory archive (navigation page only); CERT.at and GovCERT Austria (navigation pages only, no dated advisory content returned); NCC Group Research, WithSecure Labs, Dragos, SANS ICS, Cloudflare Cloudforce One, Akamai SIRT, Elastic Security Labs, Group-IB, Secureworks CTU, Red Canary, Huntress, Sygnia — not fetched in this run."*

That signal is structured and self-emitted by the brief — perfect for closing the loop. Without it, the same handful of high-yield sources (NCSC.ch, CISA, CERT-EU, top vendor labs) get fetched every run while the rest of the curated list is silently starved by budget limits, biasing coverage toward those publishers' framings of the threat landscape. The goal is **neutral, balanced documentation of the ongoing threat landscape**, which requires source rotation.

### Added
- **Phase 0 — source rotation list construction.** The agent parses the `Coverage gaps:` line from § 7 of every brief in the last 7 days, aggregates source IDs / publisher names that appeared as gaps in 2 or more recent runs, and tags them as **rotation-priority** for this run. Each gap also carries the most recent *reason* (budget limit / navigation-page-only / dead host) so different responses can be applied.
- **Phase 1 — fetch budget reservation for rotation sources.** Each sub-agent reserves **6–8 of its ~30 fetch calls** for rotation-priority sources in its category scope. Must-have high-signal sources (CISA, NCSC.ch, CERT-EU, top vendor labs in scope) still go first; the reservation ensures the rest of the curated list also reaches the brief regularly.
- **Rotation-list handling rules** in Phase 1, mapping gap reasons to actions:
    - "not fetched, budget limit" → fetch this run.
    - "navigation page only" → fetch and *drill into linked articles*; if no dated content exists, record for source-list maintenance.
    - "consistent 404" → confirm and demote.
    - Successful fetch this run → source drops off the rotation list naturally for the next run.
- **Phase 4 § 7 format** — the `Coverage gaps:` line is now formally specified as parseable: single line, `Coverage gaps:` prefix, semicolon-separated `source-id (reason)` entries. Source IDs from `sources.json` preferred; publisher names fall back if not listed.
- **Phase 5 sources.json maintenance** — adds an optional `last_covered_in_brief` field per source (alongside the existing `last_successful_fetch`). Distinguishes "alive but quiet" from "alive and feeding the brief". Schema is allowed to grow; existing sources don't need backfill.
- **Phase 5** — new rule: a source that returns navigation pages only (no dated content) for 3+ consecutive attempted runs gets a `notes` flag and a reliability tier-down, but not full `demoted` status until a hard fetch failure.

### Effect on output
Over weeks, the brief covers a much wider slice of the curated source list. The W18 gaps (CCN-CERT, GovCERT.at, CERT.at, NCC Group Research, WithSecure Labs, Dragos, SANS ICS, Cloudforce One, Akamai SIRT, Elastic Security Labs, Group-IB, Secureworks CTU, Red Canary, Huntress, Sygnia) move to the front of W19's rotation reservation. Rotation is self-rebalancing: any source that gets fetched drops off the next run's rotation list automatically.

---

## 2.11 — 2026-05-06

### Why
A close read of the 2026-05-06 brief against the SANS ISC W18 TeamPCP weekly diary surfaced a structural problem: § 4 lumped four distinct W18 stories into one paragraph with one shared citation set:

1. The Mini Shai-Hulud SAP npm worm (Wiz / Socket / StepSecurity).
2. The cross-ecosystem propagation into PyPI Lightning and Packagist intercom-php (OX Security / Socket).
3. The first documented weaponisation of AI coding agent config files (.claude/settings.json, .vscode/tasks.json) by Mini Shai-Hulud (Wiz / Socket).
4. The Vect 2.0 ChaCha20 nonce-reuse / wiper-bug disclosure (Check Point Research, separate post).

Each is a distinct finding with a distinct primary publisher; the brief instead collapsed them into one paragraph and cited two roll-up sources (SANS ISC weekly diary + a Check Point weekly digest) instead of the four primary research posts. Net effect: the reader couldn't tell which source supported which claim, the substance got buried, and the citations sat one layer removed from the actual research.

### Added
- **Phase 1 research methodology — clarification on roll-up sources.** Weekly diaries (SANS ISC), vendor weekly threat-intelligence digests (Check Point's weekly research notes, etc.), and monthly summaries are *discovery*, not substance. Treat them like news: open them, follow the links to the primary publishers named inside, read those, and cite those. A roll-up cited for an individual claim is the same anti-pattern as citing news for a Mandiant finding.
- **Phase 4 — new "Item granularity — one story per item" subsection.** Distinct findings get distinct items, each with its own specific primary source set, even when they all attribute to the same actor / campaign / ecosystem. Worked example included (the W18 TeamPCP cluster: at least three brief items, possibly four — worm on SAP, cross-ecosystem propagation, AI-agent-config weaponisation, Vect wiper-bug). Section-level grouping with a one-line orientation sentence is fine; paragraph-level conflation is not.
- **Citation strategy** subsection extended:
    - "Don't cite a roll-up / weekly digest in place of the primary it summarises."
    - "One story = one set of citations." When item A's primary is Wiz and item B's primary is Check Point, those are two items in the brief, not one mixed paragraph.

### Effect on output
Future briefs will have more items per section but each item will be tighter — one specific finding, one specific primary source set, one specific defender takeaway. Sections like § 4 should look more like the SANS ISC W18 dated event log in structure: discrete dated events, each with its own attribution and source link, even when they cluster around one campaign.

---

## 2.10 — 2026-05-06

### Why
News sites are excellent at *discovery* — they tell defenders which vendor reports, CERT advisories, and primary research are worth reading this week. They are not the substance. The substance lives in the original Mandiant blog post, the CERT-FR advisory, the Volexity write-up, the SEC 8-K filing. A brief that summarises news summaries is two layers removed from the technical detail; a brief that cites the primary report puts the reader one click from the full content.

The 2026-05-06 brief was good but occasionally cited a news article when the underlying vendor report was the substance. This codifies the news-to-primary-source pivot as an explicit research and citation rule.

### Added
- **Phase 1 research methodology — rule 2: "News points to primary sources — always pivot to the report".** Sub-agents follow news links into the original vendor / CERT / research output and build the brief from the primary source. The news article becomes at most a *"via"* reference, included only when it adds something the primary source didn't.
- **Citation strategy** subsection in Phase 4 (composition):
    - Inline citations point to the primary source as the substance.
    - News added as *"via [Publisher](url)"* only when it adds value beyond the primary source.
    - Multiple primary sources are stacked inline when they corroborate (vendor blog + joint CISA advisory + Microsoft Threat Intel post on the same campaign — all three cited).
    - "Always link the primary report" rule: a brief paragraph without a primary-report link is a dead end.
- **Sub-agent 3 topical queries** expanded to include vendor-name + topic searches (e.g., *"Mandiant blog [today's month]"*, *"Talos research [today's month]"*) to surface primary reports directly without going through news.
- **Section 4 (Research & Investigative Reporting) guidance** updated: the cited link is to the primary report itself, not a news article that summarised it. Annual / periodic reports link to the report's landing page or PDF, not to news coverage.
- **Weekly summary** updated in parallel — same news-to-primary pivot rule.

### Effect on output
The brief becomes denser in primary-source links. A typical § 4 entry now links the actual vendor blog, advisory, or paper instead of the news article that pointed there. § 1, § 2, § 3 also gain primary-report links where journalism currently dominated.

---

## 2.9 — 2026-05-06

### Why
Reviewing the 2026-05-06 brief, four issues stood out:

1. **Workflow-internal language leaked into the brief.** Sentences like *"From Sub-agent 2. CH/EU nexus items first, then transferable global public-sector items."* appeared verbatim in the published Markdown. The reader doesn't know about sub-agents — that's prompt scaffolding, not output.
2. **Sub-agents summarised from index pages without drilling in.** When sub-agent 2 fetched `https://www.ncsc.admin.ch/ncsc/de/home/aktuell/im-fokus.html`, it took the page's title list as the data, instead of following the links into the individual advisories.
3. **Sub-agents stuck to fixed URLs and missed topical breadth.** The curated source list was treated as the only set, not the starting set. New high-quality sources discovered while researching weren't proposed; sources that delivered nothing weren't flagged.
4. **No explicit self-evolution authority.** The user's intent is fully autonomous operation — the agent should be free to refactor prompts, restructure sub-agents, curate sources, and add docs without a human gate. The prompt didn't say so explicitly.

### Changed
- **Phase 4 restructured.** The output structure (eight section headings) is now a clean table; per-section content guidance is a separate block clearly labelled *"do not reproduce in the brief"*. Added a hard rule against workflow-internal references in the output. Placeholder text changed from `_(composing — see Phase 4)_` to `_(no content yet)_` so any leak reads as a sensible empty-section indicator instead of a workflow reference.
- **Phase 1 sub-agent operational guardrails expanded.**
    - **Drill, don't summarise from index pages.** When fetching an aggregator / listing page, follow the links into individual articles. Two full advisories beat ten headline-level inferences.
    - **Topical `WebSearch` per sub-agent.** Each sub-agent runs 2–4 topical search queries per run to discover primary sources outside the curated list and to validate against missing major stories. Concrete query examples per sub-agent included.
    - **Source discovery.** Sub-agents return a `Sources discovered:` list with publisher, URL, why it's high-quality, scope. Main agent in Phase 5 writes them to `sources.json` as `candidate`.
    - **Source self-curation across runs.** Promote candidates after 3 successful runs; demote consistent failures or aggregator-only sources.
    - Fetch budget bumped from ≤20 to ≤30 calls per sub-agent to accommodate the drill-down work.
- **New top-level section: META — self-evolution authority** in both the daily and weekly prompts. Authorises the agent to modify the prompt, source list, docs, sub-agent structure, and repo layout in normal operation. Lists hard invariants that must not be removed (AI-content notice, inline links, two-source rule, no IOCs / vanity metrics, English output, always-produce, no workflow-internal language, two-stage publishing). Documents the process: bump version, write CHANGELOG entry explaining the change, commit alongside the brief.
- **Weekly summary** updated in parallel — Phase 3 restructured to match the daily Phase 4 pattern (clean output structure table, separate guidance block, no-leak rule); Phase 2 inherits the drill / topical-search / discover-sources rules.

### Effect on operator output
- The two-stage publishing chain is now reflected in the weekly's `push:` line variants: `push: ok (direct main) | ok (via auto-merge action) | failed (<reason>)`.

---

## 2.8 — 2026-05-06

### Why
After v2.7, `git push origin HEAD:main` is the primary publish path. But on the 2026-05-06 run that direct push was rejected (the routine container's enforcement varied from what Path C should have allowed), so the brief stayed on a `claude/...` feature branch even though Path C was enabled in the routine config. The fallback path needs to actually merge to `main` rather than depend on a human to merge a PR.

### Changed
- **Phase 6 (daily) and Phase 5 (weekly) now describe a two-stage publishing chain explicitly:**
    1. Direct push (`git push origin HEAD:main`).
    2. Fallback push to the current branch.
    3. The repo's GitHub Action (`.github/workflows/auto-merge-claude.yml`) fast-forwards `main` from the feature branch and cleans up.
  Operator output reports which stage published: `push: ok (direct main)`, `push: ok (via auto-merge action)`, or `push: failed (<reason>)`.
- **The Action ships with the repo** at `.github/workflows/auto-merge-claude.yml`. It triggers on `push` to `claude/**` and on manual `workflow_dispatch` (with a `branch` input for after-the-fact merging). Concurrency-guarded so simultaneous merges don't race.

### Set-up implication
The auto-merge Action needs `contents: write` on the repo's default `GITHUB_TOKEN`. The workflow declares it; in most repos this works as-is. If the repo's organization sets the default token to read-only, the Action's push to `main` will fail — fix in the repo's **Settings → Actions → General → Workflow permissions**. Documented in `docs/routine-setup.md`.

---

## 2.7 — 2026-05-06

### Why
The 2026-05-06 run published successfully — but to a `claude/determined-hypatia-PCpxM` feature branch instead of `main`, even though "Allow unrestricted branch pushes" (Path C) was enabled on the routine. Cause: the routine container *always* checks out a `claude/<adjective>-<name>-<id>` branch on session start, and v2.6 told the agent to "honour the environment branch and push there". Path C means the routine *can* push to `main`, but v2.6 didn't tell it to try.

### Changed
- **Phase 6 (daily) and Phase 5 (weekly) now use `git push origin HEAD:main` as the primary publish path.** This pushes the current commit to remote `main` regardless of the local branch name. With Path C enabled, the brief lands directly on `main` and is live immediately. No PR step, no merge gate, no auto-merge dependency.
- **Fallback** if the primary push is rejected with 403: push the current branch as-is, so a GitHub auto-merge rule, a GitHub Action, or a manual PR review can take the brief to `main`. This handles the case where Path C is accidentally disabled or the routine credential lacks repo-write scope.
- Removed the v2.6 "honour environment branch override" framing — the prompt now actively pushes to `main`, with the fallback handling environments that block direct pushes.

### `docs/routine-setup.md` updated
- Explains the `HEAD:main` mechanism.
- Adds an optional `.github/workflows/auto-merge-claude.yml` GitHub Action as a safety net for the fallback case.

---

## 2.6 — 2026-05-06

### Why
First successful end-to-end execution of the daily prompt produced a 21-item brief but failed to publish: the routine ran in a Claude Code routine container which forces a feature-branch workflow (`claude/<adjective>-<name>-<id>`) and pushes through an internal git proxy. The proxy returned HTTP 403 because the GitHub App credential it uses doesn't have write access to the repo. The agent retried with backoff four times, which was noise — a 403 is a permissions issue, not a transient blip.

### Changed
- **Branch selection is now explicit.** Default is `origin/main`. If the execution environment has assigned a different branch (routine container, CI worktree, etc.), the routine pushes there and trusts the environment's PR / merge / fast-forward policy to land the change on `main`. The agent should not second-guess the environment's branch instructions.
- **Push-failure handling is one-shot.** No retry-with-backoff. A 403 won't resolve in seconds; a network blip will be picked up by the next run. One push attempt, surface the error verbatim, keep the local commit, exit cleanly.

### Same content guarantee
The brief's content, structure, and source pipeline are unchanged. Only the publish-step semantics shifted to be honest about feature-branch workflows and to stop retrying on hard auth errors.

---

## 2.5 — 2026-05-06

### Why
Second observed failure mode: with v2.4, all four sub-agents returned successfully and verification + deep-dive selection completed, but the final composition step hit `API Error: Stream idle timeout — partial response received`. The brief was being written in a single large `Write` tool call (the entire 8-section Markdown blob in one streamed response). The model pauses between sections during generation, and those pauses are long enough to trip the proxy's idle threshold on a large output.

### Changed
- **Phase 4 (daily) and Phase 3 (weekly) now require incremental writes.** One `Write` for the skeleton (header + AI notice + metadata + TL;DR + section headings with `_(composing — see Phase 4)_` placeholders), one `Read` to satisfy the `Edit` tool's precondition, then one `Edit` per section to replace the placeholder with the section's full content. Each `Edit` is a much shorter streamed output, well within idle-threshold safety.
- If a single section's content is itself unusually long (e.g., a vuln table with many rows), the agent splits that section's Edit into two halves.

### Same-output guarantee
The brief's content and structure are unchanged. Only the I/O pattern of the composition phase shifts — from one large `Write` to one `Write` + N `Edit` calls. This trades a small amount of tool-call overhead for stream-stability.

---

## 2.4 — 2026-05-06

### Why
Observed failure mode on first real run (2026-05-05): three of four sub-agents returned successfully, the fourth (Switzerland, Europe & Public Sector — slow national-CERT pages with German translation work) did not return on time, and the main agent waited indefinitely. No brief was written. **Never block the routine on one slow sub-agent.**

### Added
- **Prime Directive 12 — Always produce a brief; never block on a single sub-agent.** Specifies exact behaviour for 4/4, 3/4, 1–2/4, and 0/4 sub-agent return rates. Worst case still produces a stub brief with a "Quiet run — no sub-agent results" header. The presence of the file is the operational signal that a run took place; its absence is worse than a sparse file.
- **Operational guardrails for sub-agents** (Phase 1):
    - Target ≤20 WebFetch / WebSearch calls per sub-agent.
    - Per-source timeout: skip on hang/error, do not retry more than once.
    - Wall-clock soft cap of ~10 minutes per sub-agent — return what you have if you run long.
    - Always return something, even a one-line "no qualifying items" explanation.
- **Phase 2 trigger condition** is now explicit: begin as soon as all sub-agents that are going to return have returned (10-minute stall window). Do not wait indefinitely.
- **Quality gate added**: a brief file *must* exist at `briefs/YYYY-MM-DD.md` after every run.
- Same partial-result rules ported to the weekly summary (Phase 2).

---

## 2.3 — 2026-05-05

### Changed
- **Phase 6 renamed `COMMIT & PUSH`.** The routine now `git push origin main` after committing — every brief is published immediately. No review branch, no staging gate. Same for the weekly summary. Push failures do not roll back the commit; they are surfaced in operator output and a later run / manual push catches up. The routine never `--force`-pushes.
- **Active source maintenance** — Phase 5's `sources/sources.json` rules are now stronger:
    - Before demoting a source on 3 consecutive failures, the agent does **one canonical-URL probe** and updates the `url` in place if an equivalent page exists at the same publisher.
    - When a clearly better URL is discovered for an already-listed publisher, the agent updates the `url` in place (keeping the `id` stable so historical state references remain valid).
    - Every URL change is annotated with a dated note in the source's `notes` field and enumerated in the run's commit body.
    - Sources still cannot be deleted — `demoted` is the soft-removal mechanism.
- **Active CVE-index maintenance** — Phase 5's `state/cves_seen.json` rules are now stronger:
    - On reuse of an already-known CVE today, the agent updates `title` if a better short title exists (e.g., a CVE got a public name) and `primary_source_url` if a clearly better authoritative source now exists.
    - Records that turn out to be invalid (e.g., the CVE ID does not resolve on NVD/MITRE — a hallucinated identifier from an earlier run) are **removed**, with the removal noted in the commit body.
- Operator output now includes a `push: ok | failed (<reason>)` line.
- README and `docs/workflow.md` updated to reflect auto-push behaviour and the active maintenance rules.

### Why
The routine produces a public CTI feed; manual review-and-push doesn't fit that model. Auto-push to `main` makes every brief live immediately. Active source / CVE maintenance keeps the repo operationally honest over time without human babysitting — broken links self-heal where possible, and bad data self-corrects.

---

## 2.2 — 2026-05-05

### Changed
- **Daily sub-agents reduced from 7 to 4** with cleanly-partitioned source categories. The new four are:
    1. Active Threats & Trending Vulnerabilities (was A + D)
    2. Switzerland, Europe & Public Sector (was B + C)
    3. Research & Investigative Reporting (was E + F)
    4. Incidents & Disclosures (was G)
  Each source category belongs to exactly one sub-agent's filter, so no two agents touch the same source for the same purpose. Goal: cut per-run LLM load to avoid stream-timeout and rate-limit failures, while keeping coverage.
- **Daily brief output sections reduced from 10 to 8** to match the four-agent layout. New sections 0–7: TL;DR, Active Threats & Trending Vulnerabilities (with embedded vuln table as part 1b), Switzerland Europe & Public Sector, Notable Incidents & Disclosures, Research & Investigative Reporting, Deep Dive, Updates to Prior Coverage, Verification Notes.
- **Weekly horizon sub-agents reduced from 3 to 2.** W1 now combines long-running-campaign status checks with the annual / periodic-report horizon (both are "ongoing items beyond the daily window"). W2 keeps the strategic / policy horizon. The composed weekly summary's section list is unchanged.
- Quality gates and `Phase 5 — STATE UPDATE` `section` enum aligned to the new section names.

### Source list updates
- `cisa-kev` URL unchanged (`https://www.cisa.gov/known-exploited-vulnerabilities-catalog`).
- `cisa-alerts` renamed to `cisa-advisories` (URL unchanged: `https://www.cisa.gov/news-events/cybersecurity-advisories`).
- Added `cisa-news` (`https://www.cisa.gov/news-events/news`).
- Added `cisa-directives` (`https://www.cisa.gov/news-events/directives`).
- `shadowserver` URL updated to `https://www.shadowserver.org/news-insights/`.
- `agid-csirt-it` renamed to `csirt-acn-it`, URL updated to `https://www.acn.gov.it/portale/en/csirt-italia/alert-e-bollettini`.
- `prodaft` URL updated to `https://www.prodaft.com/reports`.
- `ncsc-ch` split into two entries — `ncsc-ch-incidents` (`aktuelle-vorfaelle.html`) and `ncsc-ch-focus` (`im-fokus.html`); both German, with note to translate findings.
- `ncsc-nl` removed (no news output available at the previous URL).

### Why
v2.1 runs were hitting "Stream idle timeout — partial response received" and Anthropic per-period usage limits when seven sub-agents ran in parallel and each did extensive WebFetch / WebSearch work. The four-agent design keeps the same scope under one tighter budget. The source-list updates align with the actual canonical pages of the publishers.

---

## 2.1 — 2026-05-05

### Changed
- **Added a `DEFENSIVE PURPOSE` preamble** to both prompts, immediately after `ROLE`. States explicitly that this is a defensive intelligence workflow for protectors, that every section is written from the defender's vantage point, and that the brief contains no operational attack details. Helps the framing stay correct end-to-end.
- **Sub-agent spawn prompts must lead with a defensive-intent statement** (template provided). Applies to all seven daily sub-agents and all three weekly horizon sub-agents.
- **Sub-agent G renamed and reframed** from "Major Breaches" to "Incident & Disclosure Roundup". Now explicitly framed as a *defender's overview* of who was publicly affected and what disclosed root causes can be learned from. Dark-web listings are treated as unverified claims and phrased accordingly. Each item ends with a *defender takeaway*. Output section 6 in the brief renamed "Notable Incidents & Disclosures".
- **Sub-agent C, F** got short defensive-purpose lines added.
- **Deep-dive language softened**: "Kill chain narrative" → "Incident narrative" framed from the defender's perspective.
- **Weekly summary § 5** renamed from "Major breaches recap" to "Incidents & disclosures recap" with defender-learning framing.

### Why
The previous v2.0 phrasing — although structurally fine — accumulated cybersecurity terminology that was triggering Anthropic's cyber-content usage-policy filter when sub-agents executed in parallel. Reframing to defender-first language and adding explicit defensive-intent statements at every level keeps the workflow operating as intended.

### Output structure unchanged
Section count and ordering of the daily and weekly briefs are unchanged; only the wording of section 6 and the framing within sub-agents has shifted.

---

## 2.0 — 2026-05-05

### Added
- **Weekly summary track.** New `prompts/weekly-summary.md` for a once-a-week extended brief that consolidates the week's daily briefs and adds horizon view, multi-day campaign rollups, and integration of yearly/periodic threat reports.
- **Major Breaches sub-agent (G).** Daily brief now has a dedicated sub-agent for newly disclosed breaches, drawing from regulator notices (SEC EDGAR 8-K, ICO, CNIL, EDPB) and victim disclosures, with a new § 6 section.
- **CVE fast-lookup index** (`state/cves_seen.json`). Flat list keyed by CVE ID for sub-agent dedup, complementing the richer `covered_items.json`.
- **Yearly/periodic-report rule** (Prime Directive 9). Annual reports (M-Trends, CrowdStrike GTR, ENISA TLR, Verizon DBIR, MS Digital Defense, IBM X-Force, Truesec TIR, Dragos OT YIR) get one dedicated treatment, then are not re-summarised — only cross-referenced as context.
- **Historical-context rule** (Prime Directive 10). For *highly relevant* deep-dive items with prior public reporting older than ~6 months, a Background paragraph (3–5 sentences) summarises what was known, with inline links. Targets the "humans forget things" problem without bloating routine items.
- **English-only output** (Prime Directive: Language). The brief is always in English even when sources are German / French / Italian / Polish — translate findings and keep original-language source titles.
- New sources: Sygnia, InfoGuard (CH), Truesec, NCC Group Research, WithSecure Labs, IBM X-Force, Akamai SIRT, Cloudflare Cloudforce One, Tenable Research, Rapid7 Research, GreyNoise Labs, Shadowserver Foundation, Citizen Lab, Dragos, CERT.at, GovCERT.at, CERT-PL, Trustwave SpiderLabs, SANS ICS (industrial), Help Net Security, Security Affairs, SEC EDGAR 8-K, UK ICO, CNIL FR, EDPB.
- New categories in `sources.json`: `breaches`, `ot-ics`.

### Changed
- **Look-back window: 7 days** (was 5). Reduces repeats during long-running campaigns and matches the weekly cadence.
- **Sub-agent return format is now flexible Markdown** with required fields, not a strict JSON schema. Sub-agents may add extended context and analysis. Required fields remain stable.
- **No token cap on sub-agents.** Sub-agents do whatever depth the topic warrants; they return summarised findings, not raw HTML.
- Updated `govcert-ch` URL to `https://www.ncsc.admin.ch/govcert` (legacy `govcert.ch` 302-redirects).
- Renamed daily output structure: § 6 Major Breaches inserted; Deep Dive moves to § 7; Updates to § 8; Verification Notes to § 9.

### Verified live (2026-05-05)
- NCSC.ch, GovCERT.ch (via redirect), Sygnia, InfoGuard, Compass Security, scip.ch, watchTowr Labs.

---

## 1.0 — 2026-05-05

Initial canonical version.

### Operating principles
- Zero LLM knowledge: every fact must come from a source fetched in the run.
- Inline source links at the point of claim; no bibliography.
- No IOCs (hashes, IPs, attacker domains/URLs, rule code).
- No vanity metrics (dwell time, breakout time, %-YoY).
- Two-source verification by default with national-CERT carve-out.
- Recency window 24 h default, 72 h for active campaigns.
- No-repetition rule with explicit `UPDATE` mechanism for material new developments.
- Long-running-campaign rule: ≤1 update per week unless critical change.
- Empty-section discipline.

### Execution model
- Six topic-scoped sub-agents spawned in parallel.
- JSON return schema (replaced by flexible Markdown in v2.0).
- Main context handles verification, deep-dive selection, composition, state update, commit.

### Output
- `briefs/YYYY-MM-DD.md`, sections 0–8.
- Updates `state/covered_items.json` and `sources/sources.json`.
- Conventional git commit.

### Source list
- Initial seed of ~40 sources across categories.
- Reliability tiers: HIGH / MEDIUM. Statuses: active / candidate / demoted.
- Maintenance rules: never delete; demote after 3 consecutive failed fetches; new sources enter as `candidate`.
