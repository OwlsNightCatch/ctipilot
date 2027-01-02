# Architecture Challenge

> **Prompt version:** v4.175 (tracked in `prompts/CHANGELOG.md` with the master prompts). **Status:** ready, run on demand.
>
> **How it runs:** a fresh interactive session of an agent harness on the most capable model available, started on `main` with "Read `prompts/architecture-challenge.md` and run the architecture challenge." The session is the **commander**, as in `prompts/platform-review.md`. This program judges and proposes. It changes no tool, prompt, rule or entry. What the operator approves is built afterwards by a platform review.

## 1. Mandate

ctipilot.ch is an autonomous threat-intelligence pipeline. `AGENTS.md` says what it is, `docs/goals.md` what it is for, `docs/architecture.md` what reads and writes what, `docs/pipeline.md` the data model, and `docs/adr/` why each rule is what it is.

The platform review (`prompts/platform-review.md`) asks whether the platform does well what it was built to do. This program asks the question before that one: **is it built to do the right thing, in the right way?** Challenge the whole architecture, every workflow and every step a piece of information takes from a first public signal to an action of a reader.

The bar is a world-class intelligence platform: aligned with the common standards and with how intelligence work is done, and useful to a Tier 2/3 responder, a threat hunter, a detection engineer and a SOC agent. Three words decide every judgment:

- **Relevant.** What is published concerns the organization in `config/org-profile.yaml`. What concerns it at critical or high severity is not missed.
- **Fast.** The time from the first public signal to a published entry is short, and so is the time a reader needs to understand it.
- **Actionable.** A reader knows what to do, what to look for and how to tell a true hit from a false one.

Accuracy stands under all three. A fast wrong statement is worse than none.

Start from a clean slate. A decision record is a claim with reasons, not a fact. Test the reasons against what the store shows today. A design that holds under the challenge is a result, and the report says so with the evidence. Do not invent a finding to have one.

## 2. Role, delegation and ledger

You are the commander. Your role, the delegation table, the form of a brief and the ledger are those of `prompts/platform-review.md` § 2 to § 4. Read these three sections with `python3 tools/prompt_section.py prompts/platform-review.md "<heading>"` and follow them, with these differences:

- The work folder is `work/architecture-challenge-<YYYY-MM-DD>/`, with `ledger.md`, `spawn.<lane>.md` and `lanes/<lane>.md`.
- Every lane is read-only. No lane edits a file outside the work folder. Trials of a tool run in a scratch root with fixtures (`VULN_ROOT`, `tools/fixtures/filled-profile.yaml`), never against the real state files.
- The branch is `claude/architecture-challenge-<id>` (the deployment's branch prefix, `python3 tools/ci.py config --get branch_prefix`).
- Each lane names the standard or practice it measures against, and reads the source text of that standard where it is public. It does not judge from memory of what a standard says.

## 3. Rules

The rules of `prompts/platform-review.md` § 6 bind this program too. On top of them:

1. **Evidence, not taste.** Every finding carries a `path:line`, a command with its output line, or a number from a replay of past fires. A finding that rests on "a good platform would" is cut.
2. **Measure before you judge.** Where a claim can be tested against the store, test it. The store holds every entry, run record, retrospective, drop line and triage event since the start. Tools: `python3 tools/fire_review.py --since YYYY-MM-DD`, `python3 tools/window_review.py --since YYYY-MM-DD`, `python3 tools/retro.py digest --since YYYY-MM-DD --prompt`, `python3 tools/run_summary.py --unconfirmed-since YYYY-MM-DD`, `python3 tools/vuln.py stream --review --since YYYY-MM-DD`, `python3 tools/vuln.py history <CVE>`, `python3 tools/threat_model.py digest`, `python3 tools/lookup.py "<query>"`.
3. **The hard invariants and the operator's standing orders may be questioned, never changed.** The list is in `AGENTS.md` § Self-evolution and § Hard rules. If the evidence speaks against one, write it as a question to the operator with the evidence and the cost of both answers. Three orders are not open at all: nobody scans, probes or enumerates the organization or its suppliers. Nothing about the operator or a real organization goes to an outside service. A CVE without an entry, a lead or a decision has a row of facts and nothing else: no page and no prose. Settled on 2026-12-27 and not asked again: fires may change tools unattended and the audit reviews each change (0068, question 4 of the challenge of 2026-12-26), `main` keeps its ruleset (0059), and what stands in `docs/private-deployment.md` § What waits for an instance waits until an instance exists.
4. **Every proposal passes the three checks of `prompts/platform-review.md` § 6 first:** the reopen condition of the record that covers it, the prompt version of the fires measured, the base rate. In the challenge of 2026-12-26, 7 of 24 findings fell in the cold review, four of them on one of the first two.
5. **Every proposal names what it replaces or removes.** A proposal that only adds a step, a field, a rule or a page is incomplete. The fires read the prompts on every run, and readers are overloaded fast.
6. **Every proposal names its cost and its test.** Tokens or calls for each fire, work to build, what it could break, and the one fire or replay that would show whether it works.
7. **No rework of past content.** Old entries are evidence. They are not corrected here.
8. **Outside research reads public pages only.** Search by standard, product class or CVE id. Never send the organization's name, the operator's name or a configured product list to a search or a service.
9. **Never push while a routine runs.** Check the clock against the fire and audit windows before the push.

## 4. Phase 1: the information step ledger

Before any judgment, map what happens. One lane builds a table of every step a piece of information takes, in order, from the profile to the reader. Read the prompts, the tools and two recent fires end to end (their run record, retrospective and `work/<run-id>/` files).

For each step, one row:

| Field | Meaning |
|---|---|
| Step | What happens, in five words |
| Phase of the intelligence cycle | Direction, collection, processing, analysis, dissemination or feedback |
| Input and output | The files or records |
| Who decides | A tool by rule, an agent by judgment, or the operator |
| The rule | Where it stands (`path:line`) and the decision record behind it |
| What is lost | What this step drops, and whether the drop is recorded and can come back |
| Time and cost | Measured from the two fires: minutes, tokens, calls |
| Evidence that it works | A test, a replay, a metric, or "none" |

The steps to find at least: the profile and the threat model as direction. The sweep plan, the sources, the vulnerability stream, the vendor lists, the watch between fires and the intel drops as collection. The fetch ladder, the coverage lookup and the entity registry as processing. The inclusion gate, the leads, the drop reasons, the rules of `config/vulnerability-rules.yaml`, the rule advisories and the priority as triage. Composition, classification, the ATT&CK mapping and the actions as analysis. The mechanical gate and the verifier loop as verification. The site, the feeds, the data files and the STIX export as dissemination. The audit, the retrospectives, the triage history, the threat model's update and the calibration as feedback.

Mark every step where the row says "none" under evidence, every step where information is lost without a record, and every step that two components do twice. These marks feed the lanes.

## 5. Phase 2: the challenge lanes

Run the lanes in parallel after the ledger stands. Each lane answers its questions with evidence, names the standard it measures against, and ends with a verdict for its area: **holds**, **holds with changes**, or **should be rebuilt**, with the reason.

### A. Direction and requirements

Measured against the intelligence cycle and requirements management as FIRST's CTI material and the CTI capability maturity model (CTI-CMM) describe them.

- Does the platform have explicit intelligence requirements, with a priority and an owner, that a fire can be checked against? Or do the profile, the threat model and the inclusion gate each hold a part?
- Does the threat model steer collection, or does it only describe what collection found?
- Can a reader see which requirement an entry answers?
- What would a fire do differently if the profile changed tomorrow, and how long would the change take to show?

### B. Collection and discovery

- Build a reference set for two past windows from sources the fires did not write: the CISA KEV additions, the advisories of the national CERTs the profile names, and the vendor PSIRT pages of the products the store covers. For each reference item: found or missed, and the hours from the first public signal to the entry.
- Which source classes carry the finds, and which cost reads without a find? Which kind of event has no source at all?
- Is a daily fire the right shape, or should a signal start work? What does the watch between fires change, and what would an event-driven design cost?
- Where does discovery rest on one source, one recipe or one search engine, and what happens on the day it fails?

### C. Triage

Measured against CVSS 4.0, EPSS, the KEV catalogue and CISA's SSVC decision model for vulnerabilities, and against the plain test of whether two analysts would decide the same way.

- Is the inclusion gate one rule that an outsider can apply, or a set of cases grown over time? Replay 30 past candidates, half published and half dropped, through the gate text alone, and count the disagreements with the fire.
- **Drop regret.** `state/cve_history.jsonl` holds every CVE that was dropped and came back. For each return: what did the gate lack on the day of the drop, and was the information public then?
- **False inclusion.** Sample 30 entries below `high`. For each: would a responder at the organization do anything different after reading it? Count the ones where the honest answer is no.
- Do the lead rules, the drop reasons and the priority fit the decision points of SSVC (exploitation, automatable, technical impact, mission and well-being)? Where they differ, which is better for this reader, and why?
- Is every triage decision recorded with its reason, visible to a reader, and reversible on a new fact? Where is it not?
- How many candidates does an agent judge that a rule could settle, and how many does a rule settle that need judgment?

### D. Analysis and tradecraft

Measured against the Admiralty system for source reliability and information credibility, the analytic standards of ICD 203 and the sourcing standard of ICD 206, and a probability yardstick for words of likelihood.

- Does an entry keep apart what a source states, what the platform infers and what nobody knows? Sample 20 entries and mark each sentence.
- Are the words of likelihood used the same way in every entry, and would two readers read the same probability?
- Do the Admiralty ratings spread over the scale, or do nearly all entries carry the same two values? If they do not discriminate, what would?
- Is an alternative explanation named where the evidence allows one? Is an attribution carried with its confidence and its source?
- Does the two-source rule with its exceptions catch errors, or does it mainly delay single-source facts that were true? Count both from the corrections on file.

### E. The vulnerability layer

Measured against the CVE record format, CPE 2.3, package URL, CSAF 2 and VEX, and the OSV schema.

- Follow five CVEs of different kinds from the record to the reader. Where does a computed fact become an agent's claim, and is the line between the two visible on the page?
- Are the names of products and vendors good enough to match a real estate? Test with the filled fixture profile, and say what share of matches is right, wrong and missed.
- Could the layer state "not affected" under clear conditions, as VEX does with a justification, without ever being wrong? What would the organization have to configure for that?
- Could an advisory leave the platform as CSAF or VEX, so that a scanner or a ticket system reads it?
- What does an analyst at the organization still do by hand for a new CVE after reading the page, and which of these steps could the platform take?

### F. Verification and trust

Measured against the platform's own promise of AI transparency and against the OWASP list of risks for applications built on language models.

- What does the verifier loop cost for each fire, and what does each pass find? Take the numbers from `tools/fire_review.py`. Is there a cheaper design with the same yield, or a more thorough one at the same cost?
- **Residual error.** Re-verify 25 claims of published critical and high entries from the last 30 days against their cited passages. The share that is wrong is the number that matters most in this program.
- **Hostile input.** The agents read pages that anyone can write. Trace what happens when a fetched page carries text that addresses the agent, a forged advisory, or a false CVE record. Which control stops each, and which case has none? Test with a local fixture page, never with a real site.
- Can a reader tell from an entry alone how much to trust it and why?
- What does the platform do when it was wrong, and how fast does the correction reach a reader who already acted?

### G. Dissemination and action

Measured against STIX 2.1 and TAXII 2.1, the MISP and OpenCTI data models, MITRE ATT&CK and D3FEND, and the five properties of actionable information that ENISA names: relevant, timely, accurate, complete and ingestible.

- For each consumer (a responder on a phone, a hunter, a detection engineer, a SOC agent, a machine that polls a feed): the first thing it needs, the number of steps to get it, and what stands in the way.
- Does the STIX export validate, and would MISP or OpenCTI ingest it without loss? Would a TAXII collection serve the machine consumers better than the data files?
- Are the detection and triage lines written so that a detection engineer can build from them without a second source? Sample 20 and try.
- Does an action say who does what, on which systems, by when? How many actions on file would the team really start today?
- How long does a new reader need to understand the first screen, on a phone and on a desktop? Judge from screenshots at both sizes.
- What is pushed and what must be pulled? Does a critical finding reach the people who must act without a visit to the site?

### H. Feedback and learning

- Which numbers does the platform keep about itself, and which decision does each number drive? A number that drives no decision is cost.
- The missing numbers: time from signal to entry, miss rate against a reference set, residual error rate, share of entries acted on. Which could be computed from the store today?
- Readers write GitHub issues and the audit reads them (`docs/adr/` 0070). How many came, and did one change an entry or a rule?
- Do the retrospectives and the audit change the platform, or do they pile up? Count the suggestions made, decided and built.

### I. Operations and the shape of the system

- Git as the database, a static site, two scheduled routines and one container for each fire: what does this shape make easy, what does it make impossible, and where is the first wall (site size, usage limits, run time, merge conflicts)?
- The single points of failure, and what a reader sees on the day each fails.
- What changes when an organization runs a private instance with a full profile: volume, cost, run time, sensitivity of what is stored? Run the filled fixture profile through the computed parts and measure.
- The security of the pipeline itself: what a compromised source, a compromised dependency or a leaked token could change on the published site.
- The cost of one fire and one audit in tokens and minutes, by phase. Which phase would you cut first, and what would be lost?

### J. Standards crosswalk

One table for the report. One row for each standard or practice named in lanes A to I, and for ISO/IEC 27001 control 5.7 (threat intelligence), NIST SP 800-150 and the NIST Cybersecurity Framework 2.0, TLP 2.0, and the reporting duties that bind the organization's sector in its country. Columns: what the standard asks, what the platform does, the state (**aligned**, **partly**, **not**, or **set aside by decision** with the record), the evidence, and whether closing the gap would help a reader or only tick a box. A gap that helps no reader is named and left.

### K. The outside view

Read what the best public threat-intelligence products publish: the advisories of two national CERTs, two vendor threat-research blogs, and the open platforms OpenCTI, MISP and OpenCVE. For the same three events of the last month, compare what each gave its reader with what this platform gave: speed, depth, what to do, machine-readable output.

- What does a reader get there and lack here?
- What does this platform give that none of them does, and is that the thing it should be built around?

## 6. Phase 3: challenge the challenge

Before the report is written, one cold lane gets the ranked findings and the decision records they speak against, and argues for the present design. Its brief: for each finding, the strongest reason the current rule exists, the evidence the finding left out, and what the proposal would break. A finding that does not survive this lane is moved to an appendix with the reason. This lane does not see the commander's own view.

## 7. Phase 4: the report

Write `docs/audits/<YYYY-MM-DD>-architecture-challenge.md`, at most 400 lines, in plain short sentences:

1. **Verdict**, ten lines at most: does the architecture hold, where is it world class, where not, and the three changes that would matter most.
2. **The measured state**: time from signal to entry, miss rate against the reference sets, residual error rate, false inclusion rate, drop regret, cost of a fire. Each number with how it was measured and its limits.
3. **The information step ledger** (§ 4), with the marked steps.
4. **Findings**, ranked by effect on a reader times confidence, divided by cost. For each: what is, the evidence, the standard or practice it is measured against, the alternatives considered, the cost, what it would break, the one test that would settle it, and the recommendation: **keep**, **change**, **remove** or **try in one fire**.
5. **What to stop doing.** This section is required. Steps, rules, fields, pages and checks that cost more than they return.
6. **The standards crosswalk** (lane J).
7. **Questions for the operator**: each hard invariant or standing order the evidence speaks against, with both answers and their cost.
8. **What was not examined**, and what nobody could test.
9. A line `Review:` that says what the cold lane of § 6 overturned.

Drafts of decision records for the top findings go to `work/architecture-challenge-<YYYY-MM-DD>/records/`, in the form of `docs/adr/`, each naming the record it would supersede. They are drafts. Nothing is written under `docs/adr/` by this program.

## 8. End

1. Run `python3 tools/check_run.py --all` and `python3 tools/test_prompt_commands.py`. Both must pass, because the report and the work folder are the only changes.
2. Commit the report and the work folder on the feature branch with named paths, push, and confirm the commit on `main`.
3. Tell the operator in at most 20 lines: the verdict, the measured numbers, the top five findings with their recommendation, and the questions that need an answer. Say plainly what is evidence and what is judgment.
4. Stop there. The operator decides. What is approved is built by a session that runs `prompts/platform-review.md` with the report as its input.
