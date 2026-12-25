# Set T: the organization threat model

Read `work/platform-review-2026-12-25/wave2/common.md`. Then `lanes/L10.md` (design and measurements of the threat map), `impl/B.md` (what was built), and the code: `tools/threat_map.py`, `site/threat_map_model.py`, `site/product_classes.yaml`, the map parts of `tools/plan_sweep.py`.

## Goal

Turn the threat map into the organization's **threat model**: one living artifact that says what threatens this organization, what the organization wants to know, and what is coming up. Agents and operators both add to it. Every fire reads it and collects against it. The weekly audit checks and improves it. It is accurate (every statement traces to an entry or an operator record), precise (no row claims more than its evidence) and relevant (weighted by the organization's own configuration).

## Design the commander decided (refine it, do not replace it without a reason you write down)

The threat model has five parts:

1. **Organization.** From `config/org-profile.yaml` only: sectors, regions, `attack_surface`, services, suppliers, `scope_exclusions`. Nothing scans.
2. **Intelligence requirements.** Standing priority intelligence requirements (PIR, each with essential elements of information as sub-questions) and time-bound requests for information (RFI: requester, question, background, priority, the latest time the information is of value, status open, answered, closed or expired, and the response).
3. **Events.** Upcoming or running events that change the threat for this organization (a vote, an election, a summit, a large public event, a migration, a legal deadline): dates, why it matters, threat hypotheses, watch terms, a lead window, optional preparatory actions.
4. **Scenarios.** Custom threat models: who (an actor class or a named registry key), why, how (vector, techniques as ATT&CK ids in metadata), against what (product class, service, supplier), impact, evidence (entry ids), optional actions, status.
5. **Landscape.** What exists today as the map: ranked actors, techniques, product classes and sectors derived from the entry store.

Records of parts 2 to 4 live as one file each under a new top-level directory `threat-model/` (`requirements/`, `events/`, `scenarios/`), markdown with YAML frontmatter like entries. Common fields: `id` (`PIR-001`, `RFI-2026-003`, `EVT-2027-<slug>`, `SCN-<slug>`), `type`, `title`, `status`, `origin` (`operator` or `agent`), `created_at`, `created_by` (a run id or `operator`), `review_by`, `priority`, `publish` (default true, false keeps it off the site), `sources[]` for agent records, and an append-only `changes[]` list (`at`, `by`, `summary`). Write `threat-model/README.md` as the operator contract: how to add each record type by hand, with one commented example each. Ship no operator record: the public example stays empty. Agent records are written by fires and audits, not by you.

Rules of the model:
- An agent adds an event, a scenario or evidence when a cited source supports it, with `origin: agent`. An agent never deletes or rewrites an operator record. It appends evidence, answers and `changes[]`. The audit confirms, corrects or retires agent records.
- An RFI response is built from entries: links to the entries that answer it and a short summary that says only what those entries say, plus an honest "nothing found" with what was searched. A finding that answers an RFI and does not clear the inclusion gate PD-11 is listed as a lead (title and URL, no claims). This keeps every published claim inside the verifier loop. Do not build a second verification path.
- Entries get an optional frontmatter list `requirements` with the ids of the requirements they answer.
- The model ranks, explains and directs collection. A match is an argument the composer may cite. It never by itself admits an item, and it never excludes or lowers one. PD-11 is a hard invariant and stays as it is.
- Lifecycle by date, never by fire count: an event past its end becomes `past`, an RFI past its latest time of value becomes `expired`, a record past `review_by` warns. The tool does this, the fire only runs it.
- Events and scenarios may carry `actions[]`. They hold to the do-now bar and show on the threat model page and in the fire's digest while the event is in its lead window. They do not enter the brief's Action Items.

## What to build (your exclusive files)

- `git mv tools/threat_map.py tools/threat_model.py` and its test. Choose a name for `site/threat_map_model.py` that cannot clash on import, and move it. `site/product_classes.yaml` stays yours. New `threat-model/README.md` and the three empty directories (a `.gitkeep` each).
- `tools/threat_model.py` commands: keep what exists (`build`, `digest`, `names`, `snapshot`, `review`, `pin`, `unpin`) and add record handling: `add` (an agent record from a file, validated), `answer` (an RFI response), `evidence` (append entry ids to a scenario or event), `status`/`retire`, `sweep` (date lifecycle), `check` (validate every record), `tasks <run-id>` (the collection tasks a fire's research domains get: open RFI questions, PIR sub-questions due, event watch terms inside their lead window, each tagged with the domain S1 to S4 it belongs to). Renames: the fire's digest file becomes `work/<run-id>/threat-model.md`, the audit snapshot `state/threat_model.json`, the site data `data/threat-model.json`.
- **Accuracy, precision, relevance of the landscape.** L10 measured that the map names few of the actors that hit next. Improve what the model says about this organization, and measure it on the store: weight by sector, region and (when configured) attack surface class, bind every row to its entry ids, add a confidence per row from the count and recency of its evidence, decay rows without fresh evidence by elapsed time, and prefer rows that generalize (vector by product class, technique by sector) over actor names. Define one hit-rate measure the audit can track: of the critical and high entries and constituency incidents of a period, the share whose vector, product class or actor an active scenario or a landscape row already carried. Report it for the last four weeks, with and without your changes.
- `tools/plan_sweep.py` (yours, with its test): the digest and names calls move to the new tool, the slices get the `tasks` lines for their domain, the headline watch takes event watch terms.
- Tests first. Every new command has a test. A test proves an operator record survives every agent command unchanged except for appended evidence, answers and changes.

## Requests you will need (write them, do not edit)

- Site: page `/threat-model/` with the five parts, a redirect from `/threat-map/`, `data/threat-model.json`, the `requirements` field on entry pages, `publish: false` honoured.
- Core tools: gate checks for the record schema and the `requirements` ids, the renamed state file in `publish_run.py`, the staging of `threat-model/`, any renamed message.
- Prompts: Phase 0 (read the digest, run `sweep`), research (collect against `tasks`), Phase 2 and 4 (tag `requirements`, add an event or scenario evidence when a source supports it, answer an RFI), the audit's model review (replace item 17's map text). State each as a principle in one or two sentences with the command line.

## Also report

The digest's size in tokens with a realistic set of records (make a fixture under your scratch directory: two PIRs, two RFIs, three events, three scenarios), what `tasks` prints for it, and what an agent would have added over the fires of 12-18 to 12-25 (dry run over their findings, listed in your report, written nowhere else).
