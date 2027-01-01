# 0088. Remotes, branches and the publish mode are deployment settings, and the launcher may merge after the session

- **Status:** accepted
- **Date:** 2026-12-31
- **Deciders:** operator (briefs of 2026-12-28: "git endpoints and CI steps are configuration", and the answer "The runner may merge into main itself"), session local_b3baec8d (design)

## Context

The publish chain named one host. `origin`, `main` and `claude/` stood in `tools/publish_run.py`, in five other tools and in four prompts. The four pipeline steps (merge a fire branch, watch CVEs, watch for a missed fire, build the site) existed only as bash inside GitHub workflow files. An organization that keeps its instance on another git host, or runs its fires from its own scheduler, had to rewrite both. [0003](0003-feature-branch-and-auto-merge.md) says that the workflow `auto-merge-claude.yml` is the only thing that writes to `main`. A host without that workflow then has nothing that merges.

## Decision

Where a fire reads and pushes is a deployment setting. `deployment` in `config/org-profile.yaml` holds `pull_remote`, `push_remote`, `main_branch`, `branch_prefix`, `commit_name`, `commit_email` and `publish`. A variable `CTIPILOT_<KEY>` of the environment wins over each. Every key ships empty, and empty means what stood in the code before: `origin`, `main`, `claude/`, the identity git is configured with, `branch`. `tools/gitconf.py` is the one place that resolves them. A credential comes from the environment only (`CTIPILOT_GIT_TOKEN`), is handed to git for the hosts of the two configured remotes and is never written or printed.

Each pipeline step is one command of `tools/ci.py` with its own exit codes (`sync`, `prepare`, `merge <branch>`, `cve-watch`, `fire-watch`, `site`). A step that can change the main branch prints `main_changed=true` or `false` as its last line when it ends with exit 0. No tool reads a `GITHUB_*` or `CI_*` variable to decide what it does, with two exceptions that hold only where the deployment's repository is on GitHub and that keep the unpatched workflows working: the advisory feed takes `GITHUB_TOKEN` or `GH_TOKEN` when `CTIPILOT_GITHUB_TOKEN` is empty, and the CVE watch prints a failure as a warning of the job when `GITHUB_ACTIONS` is set. Prompts and `CLAUDE.md` call these commands and name no remote.

`deployment.publish` says who brings a fire's branch to the main branch. `branch`, the default: the fire pushes its branch and a merge job merges it, as 0003 decided. `merge`: the launcher `tools/fire.sh` runs `python3 tools/ci.py merge --local <branch>` after the agent's process has ended. This is the part of 0003 that changes: the merge workflow is no longer the only writer, the command it stands for is. What stays in force: an agent session works on a fire branch and never pushes the main branch, a state conflict is merged by its records and never by taking one side, and a fire reports as published only what a poll saw.

## Consequences

The same repository runs on GitHub, on another host or from a timer without an edit to a tool or a prompt. The cloud routine keeps its prompts, its gate and its publish chain, and with every key empty the tools give git the same remote and branch names as before. Its Phase 0 differs in four points, all wanted: a fetch names its refspec, so a runner's single-branch clone moves its remote-tracking ref too. A conflict in a shared state file at the first sync is merged by its records and committed, where the old line gave the merge up. The message of that merge commit is the one `CLAUDE.md` names. And the audit pushes its claim through `tools/ci.py git`. On paired clones, nine of eleven starting states ended the same as with the old lines. The two others are the state conflict, and a start on the main branch with a remote that does not answer, where the fire now also ends on a fire branch (tested).

`ci.py merge` is tested against the bash of the workflow on identical repositories (six cases, same tree, parents, message and branches left). The workflows themselves are not changed by this record: the patch that reduces them to the command calls is item 11 of [operator-patches.md](../operator-patches.md), for the operator to apply.

In publish mode `merge` the job that ran the agent also holds the right to push the main branch. The launcher merges after the session has ended and takes the branch from its own clone. Whether the session itself could have pushed the main branch depends on the tokens: with `CTIPILOT_MERGE_TOKEN` the launcher keeps the token for the main branch to itself, and the session's token needs fire branches only. With one token for both, the rule alone keeps an agent off the main branch. A fire that was taken over could still leave a hook or a changed tool for the launcher to run, as it could leave one for the merge job ([0038](0038-the-trust-boundary-of-a-fire.md), [0059](0059-the-ruleset-of-main-stops-deletion-and-force-pushes-the-rest.md)). `merge --gate` runs the store gate on the merged tree and pushes nothing when it is red. It is off by default, because 0059 found that a gate at the merge leaves orphan branches. An operator who merges by launcher may turn it on.

Not proven: a real push with a token over https, the reduced workflows in a GitHub job, and the time a large shallow clone needs to complete.

## Alternatives rejected

- A second set of tools or prompts for other hosts: two texts drift, and the gate would check only one.
- Read the host's own variables (`GITHUB_REF_NAME`, `CI_COMMIT_BRANCH`): each host needs its own branch in the code, and a variable that is set by accident steers a tool.
- Let the agent push the main branch where no merge job exists: it gives every fire the right 0003 withholds, during the session, with approvals off.
- Write the token into the remote address or `.git/config`: it would stand in a file and in every error line git prints.
- A `.gitlab-ci.yml` in the repository: a second pipeline definition to keep in step. `docs/deploy-examples/` shows the commands instead.

## Reopen when

A deployment on another host shows a step that no command covers, a fire in publish mode `merge` pushes the main branch during its session, or a token appears in a tracked file, an output line or a commit.

## Links

CHANGELOG v4.174 · `tools/gitconf.py`, `tools/ci.py`, `tools/publish_run.py` · `tools/test_gitconf.py`, `tools/test_ci.py` · `docs/local-runner.md` § Another host or CI · amends [0003](0003-feature-branch-and-auto-merge.md) · related [0038](0038-the-trust-boundary-of-a-fire.md), [0052](0052-a-computed-run-between-two-fires-commits-its-state-to-main.md), [0059](0059-the-ruleset-of-main-stops-deletion-and-force-pushes-the-rest.md)
