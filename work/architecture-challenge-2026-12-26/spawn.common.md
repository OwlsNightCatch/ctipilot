# Architecture challenge 2026-12-26: common brief for every lane

You are one lane of a read-only architecture challenge of ctipilot.ch. Your lane file names your questions. This file holds what every lane shares. Read both fully before you start.

## What this is and why

ctipilot.ch is an autonomous threat-intelligence pipeline in this repository (`/home/user/ctipilot`). A scheduled agent run (a "fire", `prompts/cti-run.md`) researches the public threat landscape for the organization in `config/org-profile.yaml` and publishes each verified finding as one entry file under `entries/`. A weekly audit (`prompts/quality-audit.md`) corrects and improves. A static site renders the entries.

A platform review ran yesterday (`docs/audits/2026-12-25-platform-review.md`). It asked whether the platform does well what it was built to do. This program asks the question before that one: **is it built to do the right thing, in the right way?** The commander collects the lanes into one report for the operator. Nothing is changed here. The operator decides afterwards.

The bar is a world-class intelligence platform, useful to a Tier 2/3 responder, a threat hunter, a detection engineer and a SOC agent. Three words decide every judgment:

- **Relevant.** What is published concerns the organization in the profile. What concerns it at critical or high severity is not missed.
- **Fast.** Short time from the first public signal to a published entry, and short time for a reader to understand it.
- **Actionable.** A reader knows what to do, what to look for, and how to tell a true hit from a false one.

Accuracy stands under all three. A fast wrong statement is worse than none.

Start from a clean slate. A decision record (`docs/adr/`) is a claim with reasons, not a fact. Test the reasons against what the store shows today. A design that holds under the challenge is a result. Say so with the evidence. Do not invent a finding to have one.

## Where to orient (read only what your lane needs)

- `CLAUDE.md`: what the repo is, the hard rules, the key commands table. Read it first.
- `docs/goals.md` (60 lines): purpose, readers, goals, non-goals, hard invariants.
- `docs/architecture.md`: what reads and writes what. `docs/pipeline.md`: the data model (long, read by section with grep).
- `docs/adr/README.md`: the index of decision records. Read the record before you judge what it covers.
- `prompts/cti-run.md`, `prompts/quality-audit.md`: read sections with `python3 tools/prompt_section.py cti-run "<heading>"` (`--list` names the headings).
- `work/architecture-challenge-2026-12-26/lanes/steps.md`: the information step ledger (every step from the profile to the reader, with marks where evidence is "none", where information is lost without a record, and where two components do the same step). Read the rows of your area and use the marks.
- `docs/audits/2026-12-25-platform-review.md` and `work/platform-review-2026-12-25/lanes/`: yesterday's findings and numbers. Use them as evidence. Do not repeat them as your own findings. Version v4.157 to v4.162 shipped fixes that few or no fires have run on yet.
- The store: `entries/`, `runs/`, `retros/`, `work/<run-id>/`, `state/`, `threat-model/`, `entities/registry.yaml`, `sources/sources.json`.
- Measuring tools (each has `--help`): `python3 tools/fire_review.py --since YYYY-MM-DD`, `tools/window_review.py --since`, `tools/retro.py digest --since YYYY-MM-DD --prompt`, `tools/run_summary.py --unconfirmed-since`, `tools/vuln.py stream --review --since`, `tools/vuln.py history <CVE>`, `tools/threat_model.py digest`, `tools/lookup.py "<query>"`.

## Rules that bind you

1. **Read-only.** You write only under `work/architecture-challenge-2026-12-26/`. You edit no tool, prompt, rule, entry, state file or doc. You do not commit, push or touch `CLAUDE.md`. Before you finish, run `git status --short` and restore any tracked file a tool regenerated (`git checkout -- <path>`). Delete scratch files you made outside the work folder.
2. **Trials run in a scratch root.** A trial of a tool uses fixtures (`VULN_ROOT=<scratch dir>`, `tools/fixtures/filled-profile.yaml`, `tools/fixtures/vuln/`), never the real state files. Put scratch under `/tmp/ac-<lane>/`.
3. **Blank the reader keys** on every command that could fetch: prefix with `JINA_API_KEYS= JINA_API_KEY=`. The reader spends metered credit.
4. **Evidence, not taste.** Every finding carries a `path:line`, a command with its output line, or a number from a replay of past fires. A finding that rests on "a good platform would" is cut.
5. **Measure before you judge.** Where a claim can be tested against the store, test it. Say how you measured and what the limits are (sample size, how sampled).
6. **Standards from the source text.** Name the standard or practice you measure against and read its public source text (WebFetch, WebSearch, or `python3 tools/fetch_source.py extract <URL>`). Do not judge from memory of what a standard says. If a text cannot be reached, say so and mark that judgment "from memory, not verified".
7. **Outside research reads public pages only.** Search by standard, product class or CVE id. Never send the organization's name, the operator's name, an email address or a configured product list to a search or a service. Nobody scans, probes or enumerates any organization or supplier.
8. **Hard invariants and standing orders may be questioned, never changed.** The list is in `CLAUDE.md` § Self-evolution and § Hard rules. If your evidence speaks against one, write it as a question to the operator with the evidence and the cost of both answers. Three orders are not open at all: no scanning or probing, nothing about the operator or a real organization goes to an outside service, and the platform does not become a copy of a CVE database.
9. **Operator decisions in force, do not re-raise:** the 306 legacy entries stay labelled with no repair. The org watchlist stays empty. The critical bar for exploited edge flaws (ADR 0027). Push notifications only for a critical finding or a broken pipeline.
10. **Every proposal names what it replaces or removes.** A proposal that only adds a step, field, rule or page is incomplete. Fires read the prompts on every run and readers are overloaded fast.
11. **Every proposal names its cost and its test.** Tokens or calls per fire, work to build, what it could break, and the one fire or replay that would show whether it works.
12. **No rework of past content.** Old entries are evidence. They are not corrected here.
13. **No IOCs** in anything you write.

## Output contract

- Full report: `work/architecture-challenge-2026-12-26/lanes/<your lane>.md`, at most 220 lines. Plain short sentences, English, active voice, no em dashes, no semicolons. Sections: the standard measured against (with the URL you read), the answers to each question with evidence, findings ranked by effect on a reader, proposals (what is, evidence, alternative, what it replaces, cost, what it breaks, the one test), what you could not test, and a one-line verdict for your area: **holds**, **holds with changes**, or **should be rebuilt**, with the reason.
- Mark each statement in the report as measured (with the number and method) or judged. Do not blur the two.
- Return message to the commander: at most 25 lines. The verdict, the measured numbers, then findings ranked by impact, each with its evidence (`path:line` or command plus output line), the proposal with what it replaces and its cost, and a confidence word. What you leave out of the return is lost to the commander.

## Working style

Keep each tool output small. Use narrow search terms and print only the few lines or the one section you need. Widen only if the first look misses.

Treat warnings from other agents, notes and your own earlier plans as things to check, not rules. Finish what you were asked for, and report minor side effects instead of stopping.

When several tool calls do not depend on each other, make them in one message.

You may spawn `sonnet` sub-agents for mechanical counting or sampling if it saves your context. Give them these same rules. Never spawn a `fable` sub-agent.
