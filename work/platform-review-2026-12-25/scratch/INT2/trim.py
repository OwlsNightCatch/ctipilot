"""Build CLAUDE.md from HEAD's text, the operator proposal's blocks and the v4.158 additions."""
import re, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[4]
src = subprocess.run(["git", "show", "HEAD:CLAUDE.md"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split("\n")
prop = (ROOT / "work/platform-review-2026-12-25/operator-claude-md.proposal.md").read_text()
blocks = re.findall(r"^## [^\n]*?replace lines? (\d+)(?: (?:to|and) (\d+))?[^\n]*\n\n````markdown\n(.*?)\n````", prop, re.S | re.M)
assert len(blocks) == 8, len(blocks)
new = {}
for a, b, body in blocks:
    a, b = int(a), int(b or a)
    new[a] = body
    for n in range(a + 1, b + 1):
        new[n] = None

def sub(text, old, repl):
    assert text.count(old) == 1, (text.count(old), old)
    return text.replace(old, repl)

L = {i + 1: t for i, t in enumerate(src)}
# --- additions on top of the proposal
L[7] = sub(L[7], "for its whole life (v4.0):**", "for its whole life:**")
L[7] = sub(L[7], "is retired (v4.0, 2026-08-27)", "is retired (2026-08-27)")
L[7] = sub(L[7], "the window is always derived from the gap to the last run)", "the window is always derived from the gap to the last run, so a missed fire is caught up by the next one)")
L[11] += ("\n\n**Goals and reasons.** What the platform is for: [docs/goals.md](docs/goals.md). Why its rules are what they are: [docs/adr/](docs/adr/README.md), "
          "one record per decision with the alternatives it rejected. Read the record before you change what it covers. A change that creates or reverses such a decision "
          "writes a new record in the same commit.\n\n"
          "**An organization's own instance** is a copy with a `config/instance.yaml` ([docs/private-deployment.md](docs/private-deployment.md)). There, platform files change upstream and arrive with "
          "`python3 tools/fork_sync.py pull`. An instance never bumps a prompt banner or writes `prompts/CHANGELOG.md` or `docs/adr/`. Its own decisions go to `docs/decisions/`, its session rules to "
          "`.claude/rules/instance-<topic>.md`, its tools to `tools/instance/`. A local edit of a platform file is merged by each pull and may conflict. A new path elsewhere, or a platform file replaced for good, is named in `own_paths`.\n\n"
          "**Open work** stands in `state/coverage_backlog.md` (intel) and in the latest report under `docs/audits/` (platform).")
L[54] = sub(L[54], "**Zero-warning discipline (v3.28): ", "**Zero-warning discipline: ")
L[61] = sub(L[61], "From v4.30 every intel fire", "Every intel fire")
L[62] = sub(L[62], "(last 14 days by activity, INCLUDING earlier runs today)", "(last 14 days by activity, longer after a pause, INCLUDING earlier runs today)")
L[69] += ("\n- **ALWAYS give a new top-level path a line in `config/fork-manifest.yaml`.** It says whether the path flows to an organization's own instance, "
          "and the gate FAILs without it. A new config key ships empty, and an empty value means the default.")
L[91] = sub(L[91], "(`omitClaudeMd: true`, v4.43: it was", "(`omitClaudeMd: true`: it was")
a = L[91].index("The intel fires run on Claude Sonnet 5.5")
L[91] = L[91][:a] + ("The intel fires run on the Sonnet family and the quality audit on the Opus family (routine configuration, outside the repo: `model_id` on the newest run record names the generation that served). "
          "The sub-agent pins are model-explicit, so they never follow the main agent. There is one verifier definition: the double-CLEAN publish gate is two consecutive CLEAN verdicts from independent cold passes of it.")
L[106] = sub(L[106], "`entities/registry.yaml`, `sources/sources.json`)", "`entities/registry.yaml`, `sources/sources.json`, `state/threat_model.json`, the records under `threat-model/`)")
L[110] = sub(L[110], "push` (v4.44).", "push`.")
L[114] = sub(L[114], "A pushed feature branch is not a published run.**", "A pushed feature branch is not a published run.** `deployment.confirm` in `config/org-profile.yaml` sets what is polled: this deployment polls `main` and the site, an instance may poll `main` only or nothing.")

def patch(line, old, repl):
    new[line] = sub(new[line], old, repl)

patch(60, "Only a non-internal `update` moves `updated_at`.", "The frontmatter moves to the current state, and a wrong earlier statement is fixed where it stands. Only a non-internal `update` moves `updated_at`.")
patch(72, "(cisa.gov pages without a recipe)", "(cisa.gov pages without a recipe, records marked `webfetch-only`, a page where `extract` and the raw bridge both fail)")
T = 13
patch(T, "| Gate on one run / the whole store | `python3 tools/check_run.py <run-id>` (`--fast` inside fix loops) / `python3 tools/check_run.py --all` |",
      "| Gate on one run / the whole store | `python3 tools/check_run.py <run-id>` (`--fast` inside fix loops, the full gate before each verifier spawn and before commit) / `python3 tools/check_run.py --all` |")
patch(T, "| Is a CVE, name or URL covered | `python3 tools/coverage_lookup.py check <run-id> <CVE…> \"<name>\" <url>` · `entity \"<name>\"` (needs `python3 tools/build_prior_coverage.py <run-id> 14` first) |",
      "| What the store says about a CVE, product, actor, technique or words | `python3 tools/lookup.py \"<query>\" [--limit N] [--json]` (no run id. `--since` takes a day. No match is no all-clear) |\n"
      "| Is a candidate covered (in a fire) | `python3 tools/coverage_lookup.py check <run-id> <CVE…> \"<name>\" <url>` · `entity \"<name>\"` (needs `python3 tools/build_prior_coverage.py <run-id> 14` first, an index read through lookups, never whole) |\n"
      "| The window the next fire takes, and why | `python3 tools/cadence.py` |\n"
      "| Plan a fire's sweep | `python3 tools/plan_sweep.py <run-id>` (window from the clock, threat model questions and headline names, scope marks) · `python3 tools/revision_watch.py check <run-id>` (cited advisories that changed, vendor pages of active critical and high entries included) |\n"
      "| The threat model (records under `threat-model/`, landscape from the store) | `python3 tools/threat_model.py {digest \\| tasks \\| match \\| add \\| evidence \\| answer \\| check} …` · audit only: `{review \\| confirm \\| pin \\| snapshot} …` |\n"
      "| Scope exclusions and attack surface of the profile | `python3 tools/scope_rules.py {check \\| match \\| replay} …` |")
patch(T, "`python3 tools/entry_record.py {outline \\| add \\| amend \\| diff \\| apply \\| review \\| kev-tag \\| path} …` · `python3 tools/fold_entries.py --run <run-id> --into <survivor> <dup-id>…` |",
      "`python3 tools/entry_record.py {outline \\| add \\| amend \\| diff \\| apply \\| review \\| kev-tag \\| path} …` (`add` takes a public record's summary from its section's first sentence) · `python3 tools/fold_entries.py --run <run-id> --into <survivor> <dup-id>…` (after this fire's record stands on the survivor) |")
patch(T, "| Edit CVE and source state |",
      "| Verifier scope, restating sheet, settled claims | `python3 tools/claim_ledger.py <run-id> --iteration N --role first\\|post-fix\\|confirmation\\|fix-check` · `--sheet` (read once before the first verifier spawn) · `--settled-rate` (audit) |\n"
      "| Run-record plumbing (never type counts, clocks or the verification block) | `python3 tools/run_record.py {init \\| facts \\| fill \\| restamp \\| subagent \\| keys \\| publish \\| verification} <run-id> …` |\n"
      "| Edit CVE and source state |")
patch(T, "| KEV additions against coverage | `python3 tools/kev_window_diff.py --window-hours N` |",
      "| KEV additions against coverage | `python3 tools/kev_window_diff.py --run-id <run-id>` (window from the clock) |")
patch(T, "| Org profile into the prompts |",
      "| Audit queues | `python3 tools/legacy_review.py --unaudited --next 15` (high and critical entries no audit has read claim by claim) · `python3 tools/run_summary.py --unconfirmed-since YYYY-MM-DD` (fires without a confirmed CLEAN, claims no pass has read since) |\n"
      "| Org profile into the prompts |")
patch(T, "| What fires cost and what they suggest | `python3 tools/retro.py digest --since YYYY-MM-DD --prompt` · `python3 tools/fire_review.py --since YYYY-MM-DD` · `python3 tools/window_review.py --since YYYY-MM-DD` |",
      "| What fires cost and what they suggest | `python3 tools/retro.py digest --since YYYY-MM-DD --prompt` · `python3 tools/fire_review.py --since YYYY-MM-DD` (verifier yield by scope reason, the restating sheet's trial line, latency, first drops) · `python3 tools/window_review.py --since YYYY-MM-DD` |")
patch(T, "| Publish a fire | `python3 tools/publish_run.py <run-id> {close \\| push \\| live}` |",
      "| Publish a fire | `python3 tools/publish_run.py <run-id> {close \\| push \\| live}` (`push` builds the site before it commits, so give the call `timeout: 600000`. It stops on a key value in the staged diff) |")
patch(T, "| One prompt section |",
      "| Decision records | `python3 tools/adr.py {new \"<title>\" \\| index \\| check}` |\n"
      "| An organization's own instance | `python3 tools/fork_sync.py {init \\| status \\| pull \\| check}` |\n"
      "| One prompt section |")
L[67] = sub(L[67], "not a downstream filter.", "not a downstream filter. The threat model page and the fires get everything the organization configured, so an instance with real values stays private.")
L[133] = sub(L[133], "`site/taxonomy.yaml`, and `tools/`", "`site/taxonomy.yaml`, `threat-model/` (through `tools/threat_model.py`, never an operator's record), and `tools/`")
out = []
for n in sorted(L):
    if n in new:
        if new[n] is not None:
            out.append(new[n])
    else:
        out.append(L[n])
(ROOT / "CLAUDE.md").write_text("\n".join(out))
