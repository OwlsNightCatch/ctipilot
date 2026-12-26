# Wave 5: the computed vulnerability layer, step two

Repo root `/home/user/ctipilot`, branch `claude/adoring-knuth-h0bxac`, on top of commit `a7d8adf9` (v4.159, on `main` and live). Step one of the layer shipped there: `tools/vuln.py`, `tools/vuln_engine.py`, `tools/vuln_sources.py`, `tools/vuln_readback.py`, `config/product-names.yaml`, `docs/vulnerability-layer.md`, records `docs/adr/0044` and `0045`. Read `work/platform-review-2026-12-25/wave4/rulings.md` (rulings 1 to 10) before anything else: they stay binding unless this wave's rulings (`wave5/rulings.md`) say otherwise.

## The operator's order, verbatim (2026-12-25)

"How is now OpenCVE integrated into this? I want to have in addition to the agents searching the web, determinism way of how relevant vulnerabilities are found and identified. Even sometimes before news sources pick it up, for this the vendor advisories are relevant, but also the sources for OpenCVE and their database or knowledge base. I want to have determinism c rules for which the output is analysed by an agent for relevance or similar or possile exploitatin, includng doing further research and fnding the details. But also a certain queries that allow for advisories creation without agent judgment (e.g. CVSS > 9 and a product on the external attack surface) for this it is essential that we have a uniform way on how products and vendor's are named."

The earlier order of wave 4 stands in `work/platform-review-2026-12-25/wave4/common.md`.

## What the order asks for, in parts

1. A deterministic way to find and identify relevant vulnerabilities, beside the agents that search the web.
2. Early: sometimes before news sources. Vendor advisories, the sources of OpenCVE (the CVE list, CISA's enrichment, NVD, Red Hat) and its knowledge base are inputs.
3. Deterministic rules whose output an agent analyses for relevance and possible exploitation, with further research for the details.
4. Queries that create an advisory without an agent's judgment, for example CVSS above 9 and a product on the external attack surface.
5. One uniform way to name vendors and products, across all of it.

## Constraints that bind every agent of this wave

- Never scan, probe or enumerate an organization or its suppliers. Products, versions and exposure come only from `config/org-profile.yaml`. Every new profile key ships empty in the public example, and an empty value means the default. The site shows everything the repository holds: there is no visibility switch.
- Nothing about an organization leaves the container: no product list, version or name in a request to an outside service. A source is read in bulk (a whole public file or feed) or by CVE id. A vendor's own public feed may be read when the profile names one of its products, anonymously.
- Tests and proofs run only with the made-up profile `tools/fixtures/filled-profile.yaml` or fixtures. Blank `JINA_API_KEYS` and `JINA_API_KEY` in every command.
- The layer has no model in the loop. Its output is marked computed and not reviewed. A computed row never becomes an entry by itself. An entry still passes research, the gate and the verifier. A version comparison never says "not affected" (ruling 10).
- Nothing of a source with unsettled terms is republished: from the OpenCVE knowledge base and NVD only the CVE id, the fact that the source names a product, and values that also stand in the CVE record may be shown. Caches stay out of git (`.cache/vuln/`).
- Never claim that no vulnerability is missed. Every hole the layer knows is shown.
- No rework of published content under `entries/`, `runs/`, `retros/`. Records under `threat-model/` are not written by this session. Never touch `.github/`, `.claude/settings.json`, `CLAUDE.md` (the commander edits that one).
- Hard invariants of `CLAUDE.md` are never weakened. The inclusion gate PD-11 is not widened: a candidate from the layer is a lead, it publishes only if it passes the same gate as any other.
- Container safety: 16 GB shared with other agents. Every git and network command under `timeout`. Never two site builds or two `python3 tools/check_run.py --all` at once (check `pgrep -f` first). Never `cp -r` a git worktree, never fetch between scratch repositories. A large clone or download goes to `/tmp/<your lane>/`, is measured (size, time) and deleted at the end.
- Writing: English, plain short sentences, no em dashes, no semicolons, no model names in any file. Commit nothing, push nothing, never `git add`.
- Write your report as you go (a restart of the container is possible).

## The operator's addition, verbatim (2026-12-25, about 23:50Z)

"We do not want to duplicate OpenCVE into this, but some essential deterministic funcionality and also another stream of incoming vulnerabilities and CVEs to not only rely on vendors and news"

What follows from it: the essential minimum only. No CVE browser, no subscriptions, no per-CVE history, no mirror of the knowledge base. Three things: a deterministic stream of new and changed CVEs that reaches the fires as leads (it must also work when the profile names no product), a small set of rules with computed advisories, and uniform product names.
