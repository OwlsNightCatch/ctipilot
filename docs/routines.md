# Routines and prompts

Every text that tells an agent what to do: the one-line prompts of the two
routines, the prompts in [`prompts/`](../prompts/), and the two sub-agent
definitions in [`.claude/agents/`](../.claude/agents/). How to create the routines
stands in [operating.md](operating.md#4-set-up-the-routines), what one run does step
by step in [architecture.md](architecture.md#one-intel-run-step-by-step).

## 1. The two routines

A routine is configured at <https://claude.ai/code/routines>, outside this
repository. Its prompt is one line, and the line stands here so that a correct copy
is always in git. Keep the two the same.

### 1a. Intel run: you choose the cadence

```
Read prompts/cti-run.md and execute it.
```

Several runs a day and one a day work the same. Each run takes the time since the
last run that swept, so a missed run is caught up by the next one, and you can change
the schedule without touching the prompt. More runs mean news sooner, never more
findings. A backup routine is not needed. A run that starts twice does no harm,
because covered findings are recognised: it adds what is new and nothing else.

### 1b. Quality audit: you choose the cadence, weekly is typical

```
Read prompts/quality-audit.md and execute it.
```

It reads again what the runs since the last full audit published, at most the last
seven days. An older remainder is named in the report and not read. What it does
stands in [architecture.md](architecture.md#the-quality-audit). Good to know when
you schedule it:

- **Two audits never collide.** It stops when the last full audit is younger than 72
  hours, and a claim file on `main` keeps a second one from starting beside it.
- **It has a budget**: at most 20 sub-agents for research and truth checks, and a
  limit of its own for the closing verifier.
- **Once a month** it also checks whether the priorities still mean the same. The
  first audit of a calendar month does this.
- **A clean audit is a good result** and is reported as one.
- **A partial audit** is one you order for a single task, such as a search for
  duplicates in the whole store. It never replaces the scheduled one.

## 2. The prompts in the repository

They are the source for how the pipeline behaves. To edit one, follow
[`.claude/rules/prompt-editing.md`](../.claude/rules/prompt-editing.md): new version in
the banner, an entry in [`prompts/CHANGELOG.md`](../prompts/CHANGELOG.md) and the edit
in one commit. The gate compares the version of a run record with the changelog.

| Prompt | What it is for | Read by |
|---|---|---|
| [`cti-run.md`](../prompts/cti-run.md) | The intel run: guards, relevance rules, how an entry is written and changed, the gate, the verifier loop, publishing | Main agent of a run. The audit reads it too |
| [`quality-audit.md`](../prompts/quality-audit.md) | The audit. It holds only what differs from the intel run and reads `cti-run.md` for the rest, so the two cannot drift apart | Main agent of an audit |
| [`verification.md`](../prompts/verification.md) | When a claim counts as confirmed: two sources, and the exceptions | Main agents, sub-agents |
| [`entry-template.md`](../prompts/entry-template.md) | The skeleton of an entry and of a run record, with an example of a changelog record | Main agent, when it writes |
| [`research-missions.md`](../prompts/research-missions.md) | What each of the four research domains looks for | `tools/plan_sweep.py`, which puts it at the top of each work list |
| [`rule-admitted.md`](../prompts/rule-admitted.md) | How to write an entry about a flaw that a vulnerability rule admitted | Main agent, when there is one |
| [`computed-advisory.md`](../prompts/computed-advisory.md) | How to write an advisory about one of the organization's own products | Main agent, when there is one |
| [`check-run-fixes.md`](../prompts/check-run-fixes.md) | How to repair a failure of the gate, and what to do by hand when a tool breaks | Main agent, when the gate fails |
| [`platform-review.md`](../prompts/platform-review.md) | A review of the platform itself. No routine, you start it in a session | A commander session |
| [`architecture-challenge.md`](../prompts/architecture-challenge.md) | Asks whether the platform is built to do the right thing. It proposes and changes nothing. You start it in a session | A commander session |
| [`CHANGELOG.md`](../prompts/CHANGELOG.md) | What changed in which version, and why | People, the gate, the audit |

What depends on the organization stands in blocks marked `ORG-PROFILE`. They are
generated from [`config/org-profile.yaml`](../config/org-profile.yaml) with
`python3 tools/compose_prompts.py --write`. Never edit a block by hand.

## 3. The two sub-agents

Both have a context of their own and see only their brief. The versioning rule holds
for them too. Both name the model family `sonnet` and no version, and a run record
says which model ran. The main agent's model is set in the routine.

| Definition | What it does |
|---|---|
| [`cti-research.md`](../.claude/agents/cti-research.md) | Reads one domain and returns findings with their quotes. It checks each candidate against what is covered and marks a development on an old finding as such. It never writes an entry. The names S1 to S9, G1 to G3 and DR are briefs of this one definition ([who reads what](architecture.md#one-intel-run-step-by-step)) |
| [`cti-verification.md`](../.claude/agents/cti-verification.md) | Reads what a run wrote as a stranger would, claim by claim against the cited pages. It has no tool to edit files and reports findings of the types F1 to F18. Each pass is a new agent, and `tools/claim_ledger.py` writes which claims it answers for. The audit uses it for its truth checks as well |

Never use `general-purpose` for research or verification. What each definition may do,
and why the tools of the routine have to match it:
[operating.md](operating.md#sub-agent-capability-ceiling).

## Keep this page true

- You add, remove or rename a routine: change section 1 here and
  [the setup](operating.md#4-set-up-the-routines) in the same commit.
- You add a prompt or a sub-agent: give it a line here.
- You change how an audit names its run or its report: read Phase 0 of
  `prompts/quality-audit.md` first. It finds the last audit by the ending `-audit` and
  the monthly check by the heading `## Priority calibration`.
