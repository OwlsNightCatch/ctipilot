# Wave 6: common ground for every agent

## The operator's order (2026-12-26, verbatim)

> Implement step three, I will review and add all patches for workflows later. Doument to me exactly where they are and what to do.
>
> Advisories without triage should also go to an agent that researches them further and writes a text. The task of that agent is to compose this and not triage this vulnerability.
>
> The leads are good I like this. Ensure the leads are also included into the page and themstream of parsed CVEs is somewhere. Also that it is clear which CVEs have been triaged and why. Also sometimes a CVE may be triaged as not relevant and later become relevant, this timeline should also be visible. This should be normal CVE entities, sometimes years later something gets exploited.
>
> Ensure the naming is compatible with industrie standards.
>
> Review with a agents all prompts and similar. Also search alls tools if they make sense and work. Same for all docs. Check that nothing is arround and not used. Document everything in detail and ensure everything is up to date.
>
> Review with multiple agents the UI, look at every detail and visually, search for anything that can be improved.
>
> Implement the solutions and push to main. Review everything and fix it. It must be a world classlthreat intel plattform. It must be usable for mobile and desktop. Ensure best quality.

## Where the platform stands

v4.160 is on `main` and live (commit `6f5dc844`). The fire `2026-12-26T0355Z-intel` ran on it: 8 entries, 8 updates, the CVE stream read with status ok and 0 leads. What v4.159 and v4.160 built and why: `work/platform-review-2026-12-25/wave4/rulings.md`, `wave5/rulings.md`, `wave5/V5.md` (measurements), `docs/vulnerability-layer.md`, decision records `docs/adr/0042` to `0048`. "Step three" is the list in `wave5/rulings.md` under "Not now": Red Hat's own list for RHEL, the Atlassian, Palo Alto and Microsoft files, other vendor feeds as an alarm bell, a computed run between fires (a workflow, which only the operator can add).

## Constraints that bind every agent

- Never scan, probe or enumerate an organization or its suppliers. Products, versions and exposure come only from `config/org-profile.yaml`. The public example ships empty. Every new config key ships empty, and empty means the default.
- Nothing about the operator or a real organization goes to an outside service. Public sources are read in bulk or by CVE id. Tests and trials of the layer use fixtures or `tools/fixtures/filled-profile.yaml`.
- No visibility switch: the site shows everything the repository holds.
- Do not duplicate OpenCVE. No CVE browser of all records, no subscriptions, no dashboards, no mirror.
- A version comparison never says "not affected". Never write "safe", "not exploited" or "no vulnerability missed" from computed data.
- Hard invariants of `CLAUDE.md` § Self-evolution are never weakened.
- No rework of past content under `entries/`, `runs/`, `retros/`. Agent records under `threat-model/` are not written. Never touch `.github/` or `.claude/settings.json` (a workflow change is written as a patch file for the operator). Sub-agents never edit `CLAUDE.md` (propose a patch).
- Git: commit nothing, never `git add`, never push, never check out another branch. Every git and network command under `timeout`.
- Container: 16 GB shared with other agents. Never two site builds at once (`pgrep -f site/build.py`), never two `python3 tools/check_run.py --all`, never `cp -r` a git worktree, never fetch between scratch repositories. Scratch goes to `/tmp/<your lane>/`, removed at the end.
- Blank `JINA_API_KEYS` and `JINA_API_KEY` for every command.
- Writing in files: English, plain short sentences, no em dashes, no semicolons, no model names, no release tag inside prompt text.
- Report into your `wave6/<lane>.md` as you go, so a restart loses nothing.
