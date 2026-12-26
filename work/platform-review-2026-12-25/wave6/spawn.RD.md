# Lane RD: review of all documentation (read-only)

Read `work/platform-review-2026-12-25/wave6/common.md` first. You write only `wave6/RD.md` and scratch under `/tmp/RD/`. About 45 minutes.

Scope: `README.md`, every file under `docs/` (the reports under `docs/audits/` and the decision records under `docs/adr/` are history: check only that the newest report's open items are current and that `python3 tools/adr.py check` passes), `site/README.md`, `intel/README.md`, `entries/README.md`, every other `README.md`, the comments in `config/*.yaml`, and the public "About" and "How this works" text the site builds (find its source under `site/`).

1. Every statement about a tool, flag, path, count, phase, version or behavior: true today? Check against the code and the prompts, not against other docs. List each false or stale statement with file, line, the truth and the fixed sentence.
2. Dead links and anchors inside the repository (script it), and links to paths that moved.
3. Missing: a tool, config key, state file, page of the site or decision that exists and no doc explains. Compare `ls tools/*.py`, the keys of `config/org-profile.yaml` and `config/product-names.yaml`, the files under `state/`, and the pages `site/build.py` writes, against `docs/architecture.md`, `docs/pipeline.md`, `docs/operating.md`, `docs/customization.md`, `docs/private-deployment.md`, `docs/vulnerability-layer.md`.
4. Two docs that say the same thing with different words, and where one should point to the other.
5. Can a new operator run this from the docs alone: follow `docs/operating.md` and `docs/private-deployment.md` step by step on paper and name each step that is missing, out of order or assumes knowledge. The operator patches under `work/platform-review-2026-12-25/operator-*.patch.md`: is there one place that tells the operator exactly where each patch is and what to do.
6. Can a new agent learn the platform from the docs: is `docs/goals.md` plus `docs/adr/README.md` plus `docs/architecture.md` enough to know what exists and why.
7. Language: sentences nobody outside this project can follow, em dashes and semicolons in docs written since v4.150 (older text is not rewritten for style).

For each finding: file and line, the proof, the replacement text. Class them major (misleads an operator or agent) or minor. Return at most 15 lines, counts first.
